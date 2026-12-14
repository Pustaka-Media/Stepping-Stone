<h1>Kriptografi Pasca-Kuantum Berbasis Kisi: SIS, LWE, dan Kandidat Modern</h1>

<h2>Daftar Bab Buku 37</h2>

<details>
<summary><h2>Bab 1: Kisi Euklides sebagai Rentang Bilangan Bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kisi Euklides berperingkat penuh di ℝⁿ sebagai himpunan kombinasi linear berkoefisien bilangan bulat dari vektor-vektor basis yang bebas linear, terpisah dari kisi aljabar terurut pada Buku 33.</p>
<details>
<summary><h3>A. Koefisien bilangan bulat dalam kombinasi linear</h3></summary>
<p><strong>Catatan:</strong> Pembatasan koefisien ke ℤ menghasilkan titik-titik diskret di ℝⁿ alih-alih subruang kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan kombinasi linear berkoefisien bilangan bulat dan menguji apakah suatu vektor merupakan titik kisi.</p>
<h4>Poin bahasan</h4>
<p>Membedakan skalar z ∈ ℤⁿ dari skalar real r ∈ ℝⁿ. • Menghitung v = Bz untuk matriks basis B. • Memverifikasi sifat diskret himpunan hasil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis b₁, ..., bₙ ∈ ℝⁿ, kombinasi bilangan bulat berbentuk v = ∑ᵢ zᵢbᵢ = Bz dengan z ∈ ℤⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Susun vektor basis sebagai kolom matriks B. 2. Kalikan B dengan vektor bilangan bulat z ∈ ℤⁿ. 3. Periksa bahwa setiap komponen z berupa bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = [[2, 1], [0, 1]] dan z = [1, 1]ᵀ, diperoleh Bz = [3, 1]ᵀ. Latihan: Hitung Bz untuk z = [2, -1]ᵀ. Kunci: [3, -1]ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada kisi berperingkat penuh di ℝⁿ dengan norma Euklides; tidak membahas kisi aljabar terurut pada Buku 33.</p>
<h4>Keterkaitan</h4>
<p>Dasar awal bab ini. Dipakai pada B37-01B, B37-01C, B37-01D. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1; Micciancio &amp; Regev (2009) hlm. 148.</p>
</details>
<details>
<summary><h3>B. Matriks basis B dan kebebasan linear</h3></summary>
<p><strong>Catatan:</strong> Matriks basis penuh-peringkat mensyaratkan kolom-kolomnya bebas linear atas ℝ sehingga B invertible di ℝⁿˣⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun matriks basis B dan memverifikasi kebebasan linear kolom-kolomnya melalui determinan atau eliminasi.</p>
<h4>Poin bahasan</h4>
<p>Menyusun kolom-kolom basis ke dalam B ∈ ℝⁿˣᵐ. • Menguji kebebasan linear melalui det(B) ≠ 0 untuk kasus persegi. • Mengaitkan peringkat matriks dengan dimensi kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi berperingkat penuh Λ(B) = {Bz : z ∈ ℤⁿ} memerlukan B ∈ ℝⁿˣⁿ dengan det(B) ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tempatkan n vektor pembangkit sebagai kolom B. 2. Hitung det(B) (atau reduksi baris jika m &lt; n). 3. Pastikan det(B) ≠ 0 agar B membentuk basis sah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Matriks B = [[3, 1], [1, 2]] memiliki det(B) = 3(2) - 1(1) = 5 ≠ 0, sehingga bebas linear. Latihan: Uji kebebasan linear B' = [[2, 4], [1, 2]]. Kunci: det(B') = 0, tidak bebas linear.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada verifikasi kebebasan linear basis atas ℝ; transformasi antar-basis dibahas di Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01A. Dipakai pada B37-01C, B37-02A. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.</p>
</details>
<details>
<summary><h3>C. Uji keanggotaan titik kisi</h3></summary>
<p><strong>Catatan:</strong> Suatu vektor y ∈ ℝⁿ berada di Λ(B) jika dan hanya jika sistem Bz = y memiliki solusi z ∈ ℤⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan apakah suatu vektor target y ∈ ℝⁿ merupakan anggota kisi Λ(B) melalui penyelesaian sistem linear.</p>
<h4>Poin bahasan</h4>
<p>Menyelesaikan z = B⁻¹y di ℝⁿ. • Memeriksa apakah setiap entri z adalah bilangan bulat. • Memberikan saksi ketakanggotaan saat ada entri pecahan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor y ∈ Λ(B) jika dan hanya jika B⁻¹y ∈ ℤⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung B⁻¹y. 2. Periksa tiap koordinat hasil zᵢ. 3. Jika semua zᵢ ∈ ℤ, y ∈ Λ(B); jika ada pecahan, y ∉ Λ(B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan B = [[2, 1], [0, 1]], uji y = [5, 3]ᵀ: z₂ = 3, z₁ = (5 - 3)/2 = 1 ∈ ℤ, jadi y ∈ Λ(B). Latihan: Uji y' = [4, 3]ᵀ pada B yang sama. Kunci: z = [0.5, 3]ᵀ ∉ ℤ², jadi y' ∉ Λ(B).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengujian keanggotaan eksak untuk B persegi yang diketahui; masalah vektor terdekat (CVP) dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01A, B37-01B. Dipakai pada B37-01D, B37-02B. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.1.</p>
</details>
<details>
<summary><h3>D. Perbedaan rentang bilangan bulat dan rentang real</h3></summary>
<p><strong>Catatan:</strong> Rentang real span_ℝ(B) mengisi seluruh ℝⁿ (kontinu), sedangkan Λ(B) hanya membentuk himpunan titik diskret.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan Λ(B) sebagai subgrup aditif diskret dari span_ℝ(B) sebagai ruang vektor kontinu.</p>
<h4>Poin bahasan</h4>
<p>Membandingkan syarat z ∈ ℤⁿ dengan r ∈ ℝⁿ. • Menunjukkan sifat penjumlahan tertutup pada Λ(B). • Menunjukkan kegagalan perkalian skalar pecahan.</p>
<h4>Definisi &amp; notasi</h4>
<p>span_ℝ(B) = {Br : r ∈ ℝⁿ} = ℝⁿ untuk B tak singular, sedangkan Λ(B) = {Bz : z ∈ ℤⁿ} ⊂ ℝⁿ bersifat diskret.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil sembarang vektor u, v ∈ Λ(B) dan pastikan u - v ∈ Λ(B) (subgrup aditif). 2. Uji perkalian skalar ½v dan periksa apakah B⁻¹(½v) ∈ ℤⁿ. 3. Simpulkan Λ(B) bukan subruang vektor atas ℝ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Λ = ℤ², (1, 0) ∈ Λ, tetapi ½(1, 0) = (0.5, 0) ∉ ℤ² meskipun berada di span_ℝ(I₂) = ℝ². Latihan: Apakah (1/3)·(3, 6) berada di ℤ²? Kunci: Ya, hasilnya (1, 2) ∈ ℤ².</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembedaan konseptual antara subgrup diskret dan ruang vektor kontinu tanpa membahas topologi abstrak umum.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01A, B37-01C. Dipakai pada B37-01E, B37-03B. Sumber: Micciancio &amp; Regev (2009) hlm. 148–149.</p>
</details>
<details>
<summary><h3>E. Contoh konkret pada ℤ² dan subkisi</h3></summary>
<p><strong>Catatan:</strong> Kisi standar ℤ² dan subkisi berindeks hingga menyediakan ilustrasi geometri paling sederhana sebelum dimensi tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengonstruksi subkisi Λ(B) ⊂ ℤ² dan menghitung vektor kisi serta determinannya.</p>
<h4>Poin bahasan</h4>
<p>Memilih basis integer pada ℤ². • Menggambarkan pola titik kisi subkisi. • Menghitung determinan dan norma kuadrat contoh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subkisi ℤ² dibentuk oleh matriks B ∈ ℤ²ˣ² dengan det(B) ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih B ∈ ℤ²ˣ². 2. Hitung |det(B)| sebagai indeks [ℤ² : Λ(B)]. 3. Hitung beberapa titik Bz untuk z ∈ {-1, 0, 1}² dan norma kuadratnya ||Bz||₂².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = [[2, 0], [0, 3]] dan z = [1, 1]ᵀ, diperoleh Bz = [2, 3]ᵀ, |det(B)| = 6, dan ||Bz||₂² = 13. Latihan: Hitung Bz dan ||Bz||₂² untuk z = [2, -1]ᵀ. Kunci: Bz = [4, -3]ᵀ, ||Bz||₂² = 25.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kisi dua dimensi sebagai model pengantar; generalisasi dimensi tinggi dibahas pada Bab 3 dan Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01D. Penutup bab ini; hasilnya dipakai pada B37-02A. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Basis dan Representasi Kisi</h2></summary>
<p><strong>Catatan:</strong> Satu kisi memiliki tak hingga banyaknya basis; bab ini membahas representasi matriks basis dan perubahan basis lewat matriks unimodular.</p>
<details>
<summary><h3>A. Konvensi kolom basis vs baris basis</h3></summary>
<p><strong>Catatan:</strong> Literatur kriptografi kisi menggunakan dua konvensi: basis sebagai kolom (v = Bz) atau sebagai baris (v = zᵀB); konvensi harus konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan konvensi kolom basis v = Bz dan mengonversinya ke konvensi baris vᵀ = zᵀBᵀ tanpa kekeliruan dimensi.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan B ∈ ℝⁿˣᵐ dengan kolom-kolom sebagai vektor basis. • Memeriksa dimensi perkalian Bz. • Mengonversi antar-konvensi melalui transposisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam konvensi kolom, Λ(B) = {Bz : z ∈ ℤᵐ}; dalam konvensi baris, Λ_baris(Bᵀ) = {zᵀBᵀ : z ∈ ℤᵐ}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan setiap vektor basis bᵢ sebagai vektor kolom di ℝⁿ. 2. Pastikan B berukuran n × m dan z berukuran m × 1. 3. Jika membandingkan sumber berkonvensi baris, transpos matriks basisnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Vektor b₁ = (2, 1)ᵀ dan b₂ = (1, 3)ᵀ membentuk B = [[2, 1], [1, 3]]; untuk z = [1, 2]ᵀ, Bz = [4, 7]ᵀ (atau [1, 2]·Bᵀ = [4, 7]). Latihan: Hitung zᵀBᵀ untuk z = [-1, 1]ᵀ. Kunci: [-1, 2].</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan konvensi kolom sebagai standar buku ini kecuali dinyatakan lain secara eksplisit pada modul q-ary.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01E. Dipakai pada B37-02B, B37-06E. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.</p>
</details>
<details>
<summary><h3>B. Koordinat bilangan bulat terhadap suatu basis</h3></summary>
<p><strong>Catatan:</strong> Karena kolom-kolom basis bebas linear, setiap titik kisi memiliki koordinat bilangan bulat yang tunggal terhadap basis tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan ketunggalan koordinat bilangan bulat z untuk setiap titik v ∈ Λ(B) dan menghitungnya.</p>
<h4>Poin bahasan</h4>
<p>Menggunakan kebebasan linear untuk membuktikan keunikan z. • Menghitung z = B⁻¹v. • Membandingkan koordinat titik yang sama pada dua basis berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Bz₁ = Bz₂ dengan B penuh-peringkat, maka B(z₁ - z₂) = 0 memaksa z₁ = z₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Diberikan v ∈ Λ(B), selesaikan sistem linear Bz = v. 2. Gunakan invers atau eliminasi Gauss untuk memperoleh z tunggal. 3. Verifikasi bahwa seluruh komponen z ∈ ℤ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan B = [[1, 2], [0, 3]] dan v = [5, 6]ᵀ, diperoleh z₂ = 2 dan z₁ = 5 - 2(2) = 1, sehingga z = [1, 2]ᵀ tunggal. Latihan: Cari koordinat v' = [1, -3]ᵀ terhadap B. Kunci: z = [3, -1]ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk basis yang kolomnya bebas linear; himpunan pembangkit berlebih tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-02A. Dipakai pada B37-02C, B37-03D. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.1.</p>
</details>
<details>
<summary><h3>C. Transformasi unimodular antar-basis</h3></summary>
<p><strong>Catatan:</strong> Dua matriks basis B₁ dan B₂ membangkitkan kisi yang sama jika dan hanya jika B₂ = B₁U untuk suatu matriks unimodular U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji apakah dua basis membangkitkan kisi yang sama dengan memeriksa eksistensi U = B₁⁻¹B₂ ∈ GLₙ(ℤ).</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan matriks unimodular U ∈ ℤⁿˣⁿ. • Menghitung U = B₁⁻¹B₂. • Memeriksa syarat entri bulat pada U dan U⁻¹.</p>
<h4>Definisi &amp; notasi</h4>
<p>Λ(B₁) = Λ(B₂) jika dan hanya jika terdapat U ∈ ℤⁿˣⁿ dengan det(U) = ±1 sehingga B₂ = B₁U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung U = B₁⁻¹B₂. 2. Pastikan semua entri U adalah bilangan bulat. 3. Pastikan |det(U)| = 1 agar U⁻¹ juga berentri bulat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B₁ = I₂ dan B₂ = [[1, 1], [1, 2]], U = B₂ berentri bulat dengan det(U) = 2 - 1 = 1, jadi Λ(B₁) = Λ(B₂) = ℤ². Latihan: Apakah B₃ = [[2, 0], [0, 1]] menghasilkan ℤ²? Kunci: Tidak, det(U) = 2 ≠ ±1.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kisi berperingkat penuh di ℝⁿ; reduksi basis algoritmik (LLL/BKZ) tidak diturunkan lengkap di sini.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-02B. Dipakai pada B37-02D, B37-03D. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.1.</p>
</details>
<details>
<summary><h3>D. Kriteria determinan ±1 pada matriks unimodular</h3></summary>
<p><strong>Catatan:</strong> Syarat entri bulat saja belum cukup; invers U⁻¹ = adj(U)/det(U) bulat untuk sembarang U bulat jika dan hanya jika det(U) = ±1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa det(U) = ±1 menjadi syarat perlu dan cukup bagi U ∈ ℤⁿˣⁿ agar memiliki invers di ℤⁿˣⁿ.</p>
<h4>Poin bahasan</h4>
<p>Mengaitkan U⁻¹ = (1/det(U))·adj(U). • Menunjukkan 1 = det(U)·det(U⁻¹) ∈ ℤ. • Menguji matriks kandidat unimodular.</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup unimodular GLₙ(ℤ) = {U ∈ ℤⁿˣⁿ : det(U) = ±1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung det(U) untuk U ∈ ℤⁿˣⁿ. 2. Jika det(U) ∈ {1, -1}, hitung U⁻¹ = ±adj(U) ∈ ℤⁿˣⁿ. 3. Jika |det(U)| &gt; 1, tunjukkan U⁻¹ memiliki entri pecahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: U = [[3, 2], [4, 3]] memiliki det(U) = 9 - 8 = 1 dan U⁻¹ = [[3, -2], [-4, 3]] ∈ ℤ²ˣ². Latihan: Hitung det(V) dan V⁻¹ untuk V = [[2, 1], [3, 1]]. Kunci: det(V) = -1, V⁻¹ = [[-1, 1], [3, -2]].</p>
<h4>Batas Cakupan</h4>
<p>Membahas sifat aljabar GLₙ(ℤ) untuk perubahan basis kisi; struktur grup umum dibahas di aljabar abstrak.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-02C. Dipakai pada B37-02E, B37-03C. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.1.</p>
</details>
<details>
<summary><h3>E. Basis baik (hampir ortogonal) vs basis buruk</h3></summary>
<p><strong>Catatan:</strong> Dalam kriptografi kisi, basis yang panjang dan hampir sejajar (basis buruk) menjadi kunci publik, sedangkan basis pendek dan hampir ortogonal (basis baik) menjadi kunci rahasia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan kualitas geometri dua basis untuk kisi yang sama melalui panjang vektor basis dan rasio Hadamard.</p>
<h4>Poin bahasan</h4>
<p>Mengukur panjang vektor kolom basis. • Menghitung rasio ortogonalitas Hadamard H(B). • Menghubungkan kualitas basis dengan kemudahan pemecahan CVP.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio Hadamard didefinisikan sebagai H(B) = (|det(B)| / ∏ᵢ ||bᵢ||₂)^(1/n) ∈ (0, 1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung ||bᵢ||₂ untuk tiap kolom B. 2. Hitung |det(B)|. 3. Hitung H(B); nilai mendekati 1 menunjukkan basis hampir ortogonal (baik), sedangkan mendekati 0 menunjukkan basis buruk.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ², B_baik = I₂ memiliki ||b₁||₂=1, ||b₂||₂=1, H = 1; basis buruk B_buruk = [[1, 10], [0, 1]] memiliki det = 1, ||b₂||₂ = √101 ≈ 10,05, H ≈ 0,315. Latihan: Hitung H untuk B = [[2, 0], [0, 2]]. Kunci: det=4, produk norm=4, H = (4/4)^(1/2) = 1.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan ukuran kualitas basis untuk analisis CVP/GGH; algoritma reduksi LLL lengkap berada di luar cakupan pengantar ini.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-02D. Penutup bab ini; hasilnya dipakai pada B37-05E. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.5–7.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Rank, Determinan, dan Kovolume</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas invarian geometri kisi yaitu peringkat, paralelopipedum fundamental, determinan kisi, serta batas Minkowski.</p>
<details>
<summary><h3>A. Peringkat (rank) dan dimensi ambien kisi</h3></summary>
<p><strong>Catatan:</strong> Kisi berperingkat penuh memiliki jumlah vektor basis m sama dengan dimensi ruang ambien n, sedangkan kisi berperingkat parsial memiliki m &lt; n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan peringkat m dan dimensi ambien n dari matriks pembangkit B ∈ ℝⁿˣᵐ.</p>
<h4>Poin bahasan</h4>
<p>Membedakan dimensi ruang ambien n dari peringkat kisi m. • Memeriksa peringkat matriks B. • Menghitung Gramian BᵀB untuk m ≤ n.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk B ∈ ℝⁿˣᵐ berkolom bebas linear, rank(Λ) = m ≤ n, dengan matriks Gram G = BᵀB ∈ ℝᵐˣᵐ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan jumlah baris n (dimensi ambien) dan jumlah kolom bebas linear m (rank). 2. Jika m = n, kisi berperingkat penuh. 3. Jika m &lt; n, gunakan √det(BᵀB) untuk menghitung determinan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: B = [[1, 0], [0, 2], [0, 0]] ∈ ℝ³ˣ² memiliki n = 3 dan rank m = 2; BᵀB = [[1, 0], [0, 4]], det(Λ) = √4 = 2. Latihan: Tentukan n dan rank untuk B = [[1], [2], [2]]. Kunci: n = 3, rank = 1, det = 3.</p>
<h4>Batas Cakupan</h4>
<p>Untuk bab selanjutnya, fokus utama kembali ke kisi berperingkat penuh kecuali disebutkan secara khusus.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01B. Dipakai pada B37-03B, B37-03C. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.1.</p>
</details>
<details>
<summary><h3>B. Paralelopipedum fundamental P(B)</h3></summary>
<p><strong>Catatan:</strong> Paralelopipedum fundamental P(B) adalah sel satuan yang mengubin (tiling) seluruh ruang rentang kisi saat digeser oleh titik-titik kisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan P(B) secara aljabar dan menguji apakah suatu titik berada di dalamnya.</p>
<h4>Poin bahasan</h4>
<p>Menuliskan P(B) = {Bx : x ∈ [0, 1)ⁿ}. • Menggeser titik sembarang ke P(B) modulo basis. • Mengaitkan volume P(B) dengan kerapatan titik kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Paralelopipedum fundamental terhadap basis B adalah P(B) = {∑ᵢ xᵢbᵢ : 0 ≤ xᵢ &lt; 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk y ∈ ℝⁿ, hitung x = B⁻¹y. 2. Ambil bagian pecahan f = x - ⌊x⌋ ∈ [0, 1)ⁿ. 3. Titik Bf ∈ P(B) adalah wakil tunggal y modulo Λ(B).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B = [[2, 0], [0, 3]] dan y = [5, 7]ᵀ, x = [2.5, 2.333...]ᵀ, sehingga f = [0.5, 0.333...]ᵀ dan wakil di P(B) adalah Bf = [1, 1]ᵀ. Latihan: Cari wakil y' = [-1, 4]ᵀ di P(B). Kunci: f = [0.5, 1/3]ᵀ, Bf = [1, 1]ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Membahas bentuk setengah-terbuka [0, 1)ⁿ untuk partisi ruang yang saling lepas; varian terpusat [-½, ½)ⁿ dibahas pada algoritma Babai.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-03A. Dipakai pada B37-03C, B37-05D. Sumber: Micciancio &amp; Regev (2009) hlm. 149.</p>
</details>
<details>
<summary><h3>C. Nilai determinan dan kovolume kisi</h3></summary>
<p><strong>Catatan:</strong> Determinan kisi det(Λ) adalah volume dari paralelopipedum fundamental P(B), yang berbanding terbalik dengan kerapatan titik kisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung det(Λ) = √det(BᵀB) atau |det(B)| untuk kasus berperingkat penuh.</p>
<h4>Poin bahasan</h4>
<p>Menghitung |det(B)| untuk kisi penuh-peringkat. • Menggunakan √det(BᵀB) untuk kisi berperingkat parsial. • Menginterpretasikan det(Λ) sebagai kovolume.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kisi berperingkat penuh Λ(B), det(Λ) = vol(P(B)) = |det(B)|; secara umum det(Λ) = √det(BᵀB).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika B persegi, hitung |det(B)|. 2. Jika B tidak persegi (n × m), bentuk G = BᵀB dan hitung √det(G). 3. Nyatakan hasilnya selalu positif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Basis B = [[4, 2], [1, 3]] memiliki det(B) = 4(3) - 2(1) = 10, sehingga kovolume P(B) adalah 10. Latihan: Hitung kovolume untuk B = [[2, -1], [1, 3]]. Kunci: |2(3) - (-1)(1)| = 7.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perhitungan determinan kisi berdimensi hingga dengan metrik Euklides.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-03A, B37-03B. Dipakai pada B37-03D, B37-03E. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.1.</p>
</details>
<details>
<summary><h3>D. Invariansi determinan terhadap perubahan basis</h3></summary>
<p><strong>Catatan:</strong> Meskipun satu kisi memiliki banyak basis, nilai det(Λ) tetap sama karena setiap perubahan basis menggunakan matriks unimodular.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan secara aljabar bahwa |det(BU)| = |det(B)| untuk setiap matriks unimodular U.</p>
<h4>Poin bahasan</h4>
<p>Menerapkan sifat multiplikatif determinan det(BU) = det(B)det(U). • Menggunakan |det(U)| = 1. • Memverifikasi invariansi pada contoh dua basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika B₂ = B₁U dengan U ∈ GLₙ(ℤ), maka |det(B₂)| = |det(B₁)| · |det(U)| = |det(B₁)|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan B₂ = B₁U. 2. Hitung |det(B₂)| = |det(B₁)|·|det(U)|. 3. Karena det(U) = ±1, diperoleh |det(B₂)| = |det(B₁)|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: B₁ = [[2, 1], [0, 3]] (det = 6) dikali U = [[1, 2], [1, 1]] (det = -1) memberi B₂ = [[3, 5], [3, 3]] dengan |det(B₂)| = |9 - 15| = 6. Latihan: Verifikasi |det(B₁U')| untuk U' = [[2, 1], [1, 1]]. Kunci: det(U')=1, |det(B₁U')| = 6.</p>
<h4>Batas Cakupan</h4>
<p>Bukti dibatasi pada kasus penuh-peringkat; untuk peringkat parsial berlaku det(UᵀBᵀBU) = det(BᵀB)det(U)² = det(BᵀB).</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-02C, B37-03C. Dipakai pada B37-03E. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.1.</p>
</details>
<details>
<summary><h3>E. Hubungan kovolume dan batas Minkowski untuk vektor terpendek</h3></summary>
<p><strong>Catatan:</strong> Teorema Minkowski menjamin keberadaan vektor tak nol yang cukup pendek berdasarkan kovolume det(Λ), tetapi kovolume kecil tidak selalu menentukan panjang persis λ₁(Λ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung batas atas Minkowski λ₁(Λ) ≤ √n · det(Λ)^(1/n) dan membedakan kovolume dari panjang vektor terpendek.</p>
<h4>Poin bahasan</h4>
<p>Menghitung batas atas Minkowski pada norma Euklides. • Membandingkan kisi berkovolume sama tetapi λ₁ berbeda. • Mengaitkan kovolume dengan kepadatan kisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Pertama Minkowski (norma Euklides): λ₁(Λ) ≤ √n · det(Λ)^(1/n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung det(Λ)^(1/n). 2. Kalikan dengan √n untuk memperoleh batas atas Minkowski bagi λ₁(Λ). 3. Bandingkan dengan panjang vektor terpendek aktual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kisi dengan B₁ = [[1, 0], [0, 4]] dan B₂ = [[2, 0], [0, 2]] sama-sama berkovolume 4 (batas Minkowski √2·2 ≈ 2,83), namun λ₁(Λ₁) = 1 sedangkan λ₁(Λ₂) = 2. Latihan: Hitung batas Minkowski untuk n = 4 dan det(Λ) = 16. Kunci: √4 · 16^(1/4) = 2 · 2 = 4.</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas Minkowski untuk bola Euklides tanpa membuktikan teorema volume cembung Minkowski secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-03C, B37-03D. Penutup bab ini; hasilnya dipakai pada B37-04C, B37-05A. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Norma dan Vektor Pendek</h2></summary>
<p><strong>Catatan:</strong> Kriptografi kisi mengkuantifikasi 'pendek' dan 'dekat' menggunakan norma Euklides (ℓ₂) atau norma maksimum (ℓ∞) serta batas β.</p>
<details>
<summary><h3>A. Norma Euklides (ℓ₂) dan kuadrat norma</h3></summary>
<p><strong>Catatan:</strong> Norma ℓ₂ mengukur jarak geometri standar dan sering dihitung dalam bentuk kuadratnya ||v||₂² agar tetap berupa bilangan bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung norma Euklides dan kuadrat norma bilangan bulat untuk vektor kisi.</p>
<h4>Poin bahasan</h4>
<p>Menghitung ||v||₂ = √(∑ vᵢ²). • Menghindari akar kuadrat dengan memakai ||v||₂² dalam verifikasi eksak. • Mengaitkan norma kuadrat dengan hasil kali dalam.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk v ∈ ℝⁿ, ||v||₂ = (∑ᵢ₌₁ⁿ vᵢ²)^(1/2) dan ||v||₂² = vᵀv.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Kuadratkan setiap komponen vᵢ. 2. Jumlahkan seluruh vᵢ² untuk memperoleh ||v||₂². 3. Ambil akar kuadrat hanya jika nilai panjang kontinu diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Vektor v = [3, -4, 12]ᵀ memiliki ||v||₂² = 9 + 16 + 144 = 169 dan ||v||₂ = 13. Latihan: Hitung ||w||₂² dan ||w||₂ untuk w = [1, -2, 2]ᵀ. Kunci: ||w||₂² = 9, ||w||₂ = 3.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada norma ℓ₂ standar di ℝⁿ; norma pada gelanggang polinomial koefisien dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-03E. Dipakai pada B37-04B, B37-04C. Sumber: Micciancio &amp; Regev (2009) hlm. 149.</p>
</details>
<details>
<summary><h3>B. Norma tak hingga (ℓ∞)</h3></summary>
<p><strong>Catatan:</strong> Norma ℓ∞ mengukur besarnya komponen maksimum suatu vektor dan sangat sering dipakai dalam batas derau LWE serta skema seperti Dilithium/ML-DSA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung norma ℓ∞ suatu vektor dan mengonversi batasnya ke batas norma ℓ₂.</p>
<h4>Poin bahasan</h4>
<p>Menghitung ||v||∞ = maxᵢ |vᵢ|. • Menggunakan pertidaksamaan ||v||∞ ≤ ||v||₂ ≤ √n ||v||∞. • Memilih norma yang sesuai dengan syarat skema.</p>
<h4>Definisi &amp; notasi</h4>
<p>||v||∞ = max₁≤ᵢ≤ₙ |vᵢ|, dengan hubungan ||v||∞ ≤ ||v||₂ ≤ √n · ||v||∞.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil nilai mutlak setiap komponen |vᵢ|. 2. Pilih nilai maksimumnya sebagai ||v||∞. 3. Jika perlu membandingkan dengan batas ℓ₂, gunakan ketaksamaan √n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk v = [2, -5, 3]ᵀ, ||v||∞ = 5, sedangkan ||v||₂ = √(4 + 25 + 9) = √38 ≈ 6,16 ≤ √3·5. Latihan: Hitung ||u||∞ untuk u = [-4, 4, -1, 3]ᵀ. Kunci: 4.</p>
<h4>Batas Cakupan</h4>
<p>Membahas norma ℓ∞ dan kaitannya dengan ℓ₂ di ℝⁿ; norma operator matriks tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04A. Dipakai pada B37-04C, B37-04E. Sumber: Peikert (2016) hlm. 288.</p>
</details>
<details>
<summary><h3>C. Batas norma β dan syarat keanggotaan saksi</h3></summary>
<p><strong>Catatan:</strong> Masalah kisi seperti SIS dan SVP berbatas mensyaratkan vektor solusi memiliki norma tidak melebihi ambang β tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi apakah suatu vektor v memenuhi syarat batas ||v||₂ ≤ β (atau ||v||₂ &lt; β sesuai definisi masalah).</p>
<h4>Poin bahasan</h4>
<p>Membandingkan ||v||₂² terhadap β² untuk ketepatan aritmetika. • Membedakan pertidaksamaan ketat (&lt;) dan tak ketat (≤). • Mengaitkan ukuran β dengan tingkat kesulitan masalah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat batas norma ℓ₂ berbentuk ||v||₂ ≤ β, yang setara dengan ||v||₂² ≤ β² untuk β ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung ||v||₂² secara eksak. 2. Hitung β². 3. Uji apakah ||v||₂² ≤ β² (tanpa kesalahan pembulatan titik mengambang).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk v = [2, 2, 1]ᵀ dan β = 3, ||v||₂² = 9 ≤ β² = 9, jadi memenuhi batas tak ketat (tetapi gagal batas ketat &lt; 3). Latihan: Uji v' = [1, 2, 2]ᵀ terhadap β = 2,8. Kunci: ||v'||₂² = 9 &gt; 7,84, tidak memenuhi.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menguji kondisi batas pada vektor yang sudah diberikan; pencarian vektor di bawah batas dibahas pada Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04A, B37-04B. Dipakai pada B37-04D, B37-07D. Sumber: Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
<details>
<summary><h3>D. Syarat saksi tak nol (nonzero witness)</h3></summary>
<p><strong>Catatan:</strong> Vektor nol 0 selalu berada di setiap kisi dan memiliki norma 0, sehingga setiap definisi masalah vektor pendek wajib mengecualikan v = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan alasan teknis pengecualian vektor nol dalam SVP dan SIS serta memeriksa syarat v ≠ 0.</p>
<h4>Poin bahasan</h4>
<p>Menguji keberadaan minimal satu komponen vᵢ ≠ 0. • Menunjukkan mengapa 0 ∈ Λ(B) bersifat trivial. • Menggabungkan syarat v ≠ 0 dengan ||v|| ≤ β.</p>
<h4>Definisi &amp; notasi</h4>
<p>Saksi sah vektor pendek mensyaratkan v ∈ Λ(B) \ {0}, yakni ∃i sehingga vᵢ ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa vektor kandidat v. 2. Pastikan tidak semua komponennya nol. 3. Gabungkan dengan uji keanggotaan kisi dan uji batas norma.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada kisi Λ(B), z = [0, 0]ᵀ menghasilkan Bz = [0, 0]ᵀ dengan norma 0, yang ditolak karena v = 0; z = [1, -1]ᵀ menghasilkan v ≠ 0. Latihan: Sebutkan dua syarat yang harus dipenuhi oleh suatu saksi SIS selain kongruensi. Kunci: x ≠ 0 dan ||x||₂ ≤ β.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan peran pengecualian vektor nol pada masalah homogen (SVP, SIS); pada masalah inhomogen (CVP, LWE) target bukan nol sehingga syarat ini tidak berlaku sama.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04C. Dipakai pada B37-05A, B37-07C. Sumber: Ajtai (1996); Micciancio &amp; Goldwasser (2002) Bab 1.</p>
</details>
<details>
<summary><h3>E. Perbandingan norma ℓ₂ dan ℓ∞ pada contoh</h3></summary>
<p><strong>Catatan:</strong> Pemilihan norma ℓ₂ versus ℓ∞ dapat mengubah apakah vektor yang sama lolos batas β, terutama saat energi terkonsentrasi pada satu koordinat vs tersebar merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan hasil uji batas β menggunakan norma ℓ₂ dan ℓ∞ pada vektor berenergi terpusat dan tersebar.</p>
<h4>Poin bahasan</h4>
<p>Membandingkan vektor [k, 0, ..., 0]ᵀ dan [1, 1, ..., 1]ᵀ. • Menghitung selisih rasio ||v||₂ / ||v||∞. • Menilai dampak pemilihan norma pada parameter skema.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk u = [t, 0, ..., 0]ᵀ, ||u||₂ = ||u||∞ = t; untuk w = [1, 1, ..., 1]ᵀ ∈ ℝⁿ, ||w||∞ = 1 sedangkan ||w||₂ = √n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung ||v||∞ dan ||v||₂ pada vektor kandidat. 2. Bandingkan keduanya terhadap ambang β = 3. 3. Identifikasi kasus di mana vektor lolos ℓ∞ namun gagal ℓ₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam ℝ⁹, u = [3, 0, ..., 0]ᵀ memiliki ||u||∞ = 3 dan ||u||₂ = 3; sebaliknya w = [2, 2, ..., 2]ᵀ memiliki ||w||∞ = 2 tetapi ||w||₂ = 6. Latihan: Untuk v = [2, 2, 1]ᵀ ∈ ℝ³, hitung ||v||∞ dan ||v||₂. Kunci: ||v||∞ = 2 dan ||v||₂ = 3.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan terbatas pada norma ℓ₂ dan ℓ∞ di ℝⁿ; norma ℓ₁ tidak menjadi fokus dalam standar ML-KEM.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04B. Penutup bab ini; hasilnya dipakai pada B37-05C, B37-07D. Sumber: Peikert (2016) hlm. 288.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: SVP dan CVP sebagai Masalah Geometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan dua masalah komputasi kisi fundamental, Shortest Vector Problem (SVP) dan Closest Vector Problem (CVP), beserta varian hampiran.</p>
<details>
<summary><h3>A. Masalah Vektor Terpendek (SVP) tak nol</h3></summary>
<p><strong>Catatan:</strong> SVP meminta pencarian vektor kisi tak nol dengan panjang minimum λ₁(Λ) = min_{v∈Λ\{0}} ||v||₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan SVP secara formal dan menentukan λ₁(Λ) pada kisi berdimensi kecil.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan minimum pertama λ₁(Λ). • Menunjukkan bahwa vektor terpendek muncul berpasangan ±v. • Membedakan SVP eksak dari varian pencarian vs keputusan.</p>
<h4>Definisi &amp; notasi</h4>
<p>λ₁(Λ) = min {||v||₂ : v ∈ Λ \ {0}}. Masalah SVP meminta pencarian v ∈ Λ \ {0} dengan ||v||₂ = λ₁(Λ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi kandidat kombinasi kecil Bz dengan z ∈ ℤⁿ \ {0}. 2. Hitung ||Bz||₂². 3. Tentukan nilai minimum tak nol sebagai λ₁(Λ)².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Λ dengan basis B = [[2, 1], [0, 2]], vektor (2, 0), (1, 2), (-1, 2) berkuadrat norma 4, 5, 5; tidak ada vektor tak nol dengan norma² &lt; 4, sehingga λ₁(Λ) = 2. Latihan: Tentukan λ₁ untuk kisi B' = [[3, 1], [0, 2]]. Kunci: √5 (dicapai oleh [1, 2]ᵀ dari z = [0, 1]ᵀ; vektor [0, 2]ᵀ bukan anggota kisi karena 3z₁ + 1 ≠ 0 untuk z₁ ∈ ℤ, sedangkan [3, 0]ᵀ bernorma 3 &gt; √5 dan [-2, 2]ᵀ bernorma √8 &gt; √5).</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas SVP eksak pada dimensi kecil sebagai ilustrasi; bukti NP-hardness SVP teracak tidak diturunkan lengkap di sini.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-03E, B37-04D. Dipakai pada B37-05C, B37-15A. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.2 &amp; Bab 2.</p>
</details>
<details>
<summary><h3>B. Vektor target pada Closest Vector Problem (CVP)</h3></summary>
<p><strong>Catatan:</strong> Berbeda dari SVP, CVP mengambil masukan tambahan berupa vektor target t ∈ ℝⁿ yang umumnya tidak berada di dalam kisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan masukan dan keluaran CVP dari SVP serta mendefinisikan jarak titik ke kisi dist(t, Λ).</p>
<h4>Poin bahasan</h4>
<p>Menentukan peran target t ∈ ℝⁿ. • Mendefinisikan dist(t, Λ) = min_{v∈Λ} ||v - t||₂. • Menjelaskan kasus khusus t ∈ Λ menghasilkan jarak 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan kisi Λ(B) dan target t ∈ ℝⁿ, jarak ke kisi adalah dist(t, Λ) = min {||v - t||₂ : v ∈ Λ}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa apakah t ∈ Λ(B); jika ya, vektor terdekat adalah t dengan jarak 0. 2. Jika t ∉ Λ(B), cari v = Bz ∈ Λ yang meminimalkan ||v - t||₂². 3. Laporkan v dan jaraknya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk Λ = 2ℤ × 2ℤ dan t = [1, 3]ᵀ, titik kisi terdekat antara lain [0, 2]ᵀ, [2, 2]ᵀ, [0, 4]ᵀ, [2, 4]ᵀ, semuanya berjarak √(1² + 1²) = √2. Latihan: Cari titik di ℤ² yang terdekat dengan t' = [2.3, -1.7]ᵀ. Kunci: [2, -2]ᵀ dengan jarak √(0.09+0.09) ≈ 0.424.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan definisi CVP untuk target sembarang t ∈ ℝⁿ; kasus khusus Bounded Distance Decoding (BDD) dibahas pada kaitannya dengan LWE.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-01C, B37-05A. Dipakai pada B37-05D, B37-05E. Sumber: Micciancio &amp; Goldwasser (2002) Bab 1.2 &amp; Bab 3.</p>
</details>
<details>
<summary><h3>C. Fungsi objektif dan varian hampiran γ-SVP</h3></summary>
<p><strong>Catatan:</strong> Dalam reduksi kriptografi, masalah yang relevan adalah mencari vektor berpanjang paling banyak γ(n)·λ₁(Λ) dengan faktor hampiran γ(n) polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan fungsi objektif γ-SVP dan menguji apakah suatu vektor memenuhi faktor hampiran γ.</p>
<h4>Poin bahasan</h4>
<p>Merumuskan pertidaksamaan ||v||₂ ≤ γ · λ₁(Λ). • Membedakan γ = 1 (eksak), γ = poly(n) (kriptografi), dan γ = 2^{O(n)} (LLL). • Menghitung rasio hampiran kandidat vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Masalah γ-SVP meminta v ∈ Λ \ {0} sehingga ||v||₂ ≤ γ(n) · λ₁(Λ) untuk faktor hampiran γ(n) ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan atau ketahui λ₁(Λ). 2. Hitung ||v||₂ untuk vektor kandidat v ≠ 0. 3. Hitung rasio ||v||₂ / λ₁(Λ) dan bandingkan dengan γ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika λ₁(Λ) = 2 dan kandidat v memiliki ||v||₂ = 5, maka v merupakan solusi sah untuk γ-SVP dengan γ = 2,5 (namun gagal untuk γ = 2). Latihan: Jika λ₁(Λ) = 3 dan γ = 1,5, berapa panjang maksimum solusi γ-SVP? Kunci: 4,5.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perumusan objektif γ-SVP dan SIVP secara ringkas tanpa membuktikan algoritma LLL atau BKZ.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-05A. Dipakai pada B37-15A. Sumber: Regev (2010) hlm. 5; Peikert (2016) hlm. 289.</p>
</details>
<details>
<summary><h3>D. Fungsi objektif γ-CVP dan pemetaan jarak</h3></summary>
<p><strong>Catatan:</strong> Varian hampiran γ-CVP mencari titik kisi v ∈ Λ yang jaraknya ke target t tidak lebih dari γ · dist(t, Λ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan γ-CVP dan membandingkan jarak titik kisi hasil pembulatan terhadap jarak minimum aktual.</p>
<h4>Poin bahasan</h4>
<p>Menuliskan syarat ||v - t||₂ ≤ γ · dist(t, Λ). • Menghitung galat pembulatan terhadap suatu basis. • Mengaitkan akurasi CVP dengan keortogonalan basis.</p>
<h4>Definisi &amp; notasi</h4>
<p>Masalah γ-CVP meminta v ∈ Λ sehingga ||v - t||₂ ≤ γ(n) · dist(t, Λ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung atau peroleh dist(t, Λ). 2. Untuk vektor kisi kandidat v, hitung ||v - t||₂. 3. Uji apakah ||v - t||₂ ≤ γ · dist(t, Λ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ℤ², t = [0.6, 0.4]ᵀ memiliki dist(t, ℤ²) = √(0.4² + 0.4²) = √0.32 ≈ 0,566 (titik terdekat [1, 0]ᵀ). Jika dipilih v = [0, 0]ᵀ, jaraknya √0,52 ≈ 0,721, memberi rasio ≈ 1,275. Latihan: Hitung ||v - t||₂ jika dipilih v = [1, 1]ᵀ. Kunci: √(0,16 + 0,36) = √0,52 ≈ 0,721.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada perumusan objektif CVP dan hubungannya dengan jarak minimum, bukan desain algoritma pembulatan Babai penuh.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-05B, B37-05C. Dipakai pada B37-05E. Sumber: Micciancio &amp; Goldwasser (2002) Bab 3.</p>
</details>
<details>
<summary><h3>E. Batas contoh dimensi kecil vs kekerasan dimensi tinggi</h3></summary>
<p><strong>Catatan:</strong> Pada dimensi kecil (n = 2 atau 3), SVP dan CVP dapat diselesaikan cepat dengan reduksi Gauss/LLL; kekerasan komputasi baru muncul pada dimensi ratusan hingga ribuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa contoh dimensi 2 hanyalah ilustrasi geometri dan bukan bukti keamanan kriptografi.</p>
<h4>Poin bahasan</h4>
<p>Mengontraskan n = 2 (reduksi Gauss polinomial) dengan n ≥ 500 (kompleksitas eksponensial). • Menjelaskan peran dimensi dalam serangan BKZ. • Menghindari klaim keamanan dari contoh mainan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada n = 2, reduksi basis Gauss menemukan λ₁(Λ) dalam waktu polinomial; algoritma terbaik untuk n umum berbiaya 2^{Ω(n)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi dimensi n dari contoh yang dibahas. 2. Pisahkan tujuan pedagogis (memahami definisi di n ≤ 3) dari parameter keamanan (n ≥ 512). 3. Nyatakan secara eksplisit bahwa contoh kecil mudah dipecahkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan basis buruk B = [[1, 10], [0, 1]] di ℝ², pengurangan 10·b₁ dari b₂ langsung menghasilkan basis ortogonal [[1, 0], [0, 1]] dengan λ₁ = 1. Latihan: Sederhanakan basis [[3, 7], [0, 1]] pada ℝ² dengan mengurangi kelipatan kolom pertama. Kunci: [[3, 1], [0, 1]] (kurangi 2·kolom pertama).</p>
<h4>Batas Cakupan</h4>
<p>Membatasi klaim keamanan hanya pada dimensi tinggi sesuai literatur analisis kripto kisi; tidak membahas estimasi biaya BKZ rinci.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-02E, B37-05D. Penutup bab ini; hasilnya dipakai pada B37-21B. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.4–7.5.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Kisi q-ary</h2></summary>
<p><strong>Catatan:</strong> Kisi q-ary adalah kisi periodik modulo q yang menjadi jembatan antara aljabar modular (ℤ_q) dan geometri kisi di ℝᵐ, mendasari masalah SIS dan LWE.</p>
<details>
<summary><h3>A. Matriks A modulo q dan konvensi ukuran</h3></summary>
<p><strong>Catatan:</strong> Matriks A ∈ ℤ_q^{n×m} dengan m &gt; n mendefinisikan pemetaan linear modulo q yang memiliki ruang nol nontrivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan matriks A ∈ ℤ_q^{n×m} dan menghitung hasil perkalian modular Ax mod q.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan parameter dimensi n, m, dan modulus q. • Menghitung produk Ax mod q. • Memastikan panjang m &gt; n agar solusi tak nol ada.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk bilangan bulat positif n, m, q dengan A ∈ ℤ_q^{n×m} dan x ∈ ℤᵐ, residu modularnya adalah (Ax mod q) ∈ ℤ_qⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Lakukan perkalian matriks-vektor Ax di ℤⁿ. 2. Ambil sisa pembagian setiap entri terhadap q. 3. Pastikan konvensi dimensi A (n × m) konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 7, A = [1, 2, 3] ∈ ℤ_7^{1×3}, dan x = [1, 1, -1]ᵀ, diperoleh Ax = 1 + 2 - 3 = 0 ≡ 0 (mod 7). Latihan: Hitung Ax mod 7 untuk x' = [2, 3, 1]ᵀ. Kunci: 2 + 6 + 3 = 11 ≡ 4 (mod 7).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada definisi A ∈ ℤ_q^{n×m} dan reduksi modulo q; pencarian saksi pendek dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-05E. Dipakai pada B37-06B, B37-07A. Sumber: Micciancio &amp; Regev (2009) hlm. 150.</p>
</details>
<details>
<summary><h3>B. Kisi kernel kongruensi Λ_q^⊥(A)</h3></summary>
<p><strong>Catatan:</strong> Kisi q-ary ortogonal Λ_q^⊥(A) adalah himpunan semua vektor bilangan bulat x ∈ ℤᵐ yang memenuhi Ax ≡ 0 (mod q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan Λ_q^⊥(A) dan membuktikan bahwa himpunan tersebut merupakan kisi berperingkat penuh di ℤᵐ.</p>
<h4>Poin bahasan</h4>
<p>Merumuskan Λ_q^⊥(A) = {x ∈ ℤᵐ : Ax ≡ 0 (mod q)}. • Membuktikan sifat subgrup aditif diskret. • Menunjukkan inklusi qℤᵐ ⊆ Λ_q^⊥(A) ⊆ ℤᵐ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Λ_q^⊥(A) = {x ∈ ℤᵐ : Ax ≡ 0 (mod q)} adalah kisi berperingkat penuh di ℝᵐ karena qℤᵐ ⊆ Λ_q^⊥(A) ⊆ ℤᵐ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji sifat tertutup penjumlahan: jika Ax ≡ 0 dan Ay ≡ 0 (mod q), maka A(x + y) ≡ 0 (mod q). 2. Uji ketertutupan invers: A(-x) ≡ 0 (mod q). 3. Pastikan qℤᵐ termuat di dalamnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 5 dan A = [1, 2] ∈ ℤ_5^{1×2}, x = [2, -1]ᵀ memenuhi 2 - 2 = 0 ≡ 0 (mod 5), dan q·e₁ = [5, 0]ᵀ juga memenuhi 5 ≡ 0 (mod 5). Latihan: Uji apakah [3, 1]ᵀ ∈ Λ_5^⊥([1, 2]). Kunci: 3 + 2 = 5 ≡ 0 (mod 5), ya anggota.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kisi q-ary jenis kernel Λ_q^⊥(A); kisi q-ary dual Λ_q(A) = {Aᵀs + qz} dibahas pada konteks LWE di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06A. Dipakai pada B37-06C, B37-07B. Sumber: Micciancio &amp; Regev (2009) hlm. 150–151.</p>
</details>
<details>
<summary><h3>C. Pengangkatan bilangan bulat (integer lift) vs kelas residu</h3></summary>
<p><strong>Catatan:</strong> Solusi kongruensi modulo q berada di kelas residu ℤ_qᵐ, sedangkan vektor kisi memerlukan wakil bilangan bulat (integer lift) di ℤᵐ dengan norma kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan wakil residu di ℤ_qᵐ dari integer lift di ℤᵐ serta memilih lift ber-norma minimum.</p>
<h4>Poin bahasan</h4>
<p>Memetakan kelas residu [x] mod q ke wakil di ℤᵐ. • Membandingkan norma wakil baku [0, q-1] vs wakil terpusat [-q/2, q/2]. • Menunjukkan dampak pilihan lift pada norma vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika x ≡ y (mod q), keduanya mewakili kelas yang sama di ℤ_qᵐ, namun dapat memiliki norma ||x||₂ ≠ ||y||₂ di ℤᵐ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil vektor kelas residu modulo q. 2. Pilih wakil integer x ∈ ℤᵐ dengan entri di (-q/2, q/2] untuk meminimalkan norma. 3. Hitung ||x||₂² dari integer lift terpilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modulo q = 7, kelas residu [6] dapat diangkat sebagai 6 (kuadrat norma 36) atau -1 (kuadrat norma 1); untuk x = [1, 1, 6]ᵀ mod 7, lift terbaik adalah [1, 1, -1]ᵀ dengan ||x||₂² = 3. Latihan: Tentukan lift bernorma minimum bagi [5, 6]ᵀ mod 7. Kunci: [-2, -1]ᵀ (norma² = 5).</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pembahasan pada pemilihan lift untuk meminimalkan norma dalam konteks q-ary; representasi bertanda pada LWE dibahas rinci di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06B. Dipakai pada B37-06D, B37-08B. Sumber: Peikert (2016) hlm. 291.</p>
</details>
<details>
<summary><h3>D. Vektor trivial q·eᵢ dan peringkat penuh</h3></summary>
<p><strong>Catatan:</strong> Setiap vektor kelipatan q dari vektor basis standar, yaitu q·eᵢ, selalu berada di Λ_q^⊥(A) tanpa memandang isi matriks A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa q·eᵢ ∈ Λ_q^⊥(A) untuk setiap i = 1, ..., m dan menentukan normanya.</p>
<h4>Poin bahasan</h4>
<p>Mensubstitusikan x = q·eᵢ ke dalam Ax mod q. • Menghitung norma ||q·eᵢ||₂ = q. • Menjelaskan mengapa qℤᵐ menjamin kisi q-ary berperingkat penuh.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap i ∈ {1, ..., m}, A(q·eᵢ) = q·aᵢ ≡ 0 (mod q), sehingga q·eᵢ ∈ Λ_q^⊥(A) dengan ||q·eᵢ||₂ = q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Bentuk vektor q·eᵢ yang bernilai q di posisi i dan 0 di posisi lain. 2. Kalikan A(q·eᵢ) = q·(kolom ke-i dari A), yang setiap entrinya habis dibagi q. 3. Simpulkan m vektor bebas linear ini berada di Λ_q^⊥(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 11 dan m = 3, q·e₂ = [0, 11, 0]ᵀ selalu menjadi solusi Ax ≡ 0 (mod 11) dengan ||q·e₂||₂ = 11 dan ||q·e₂||₂² = 121. Latihan: Tentukan ||13·e₁||₂ pada m = 4. Kunci: 13.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti keberadaan m vektor bebas linear di Λ_q^⊥(A); implikasi vektor trivial ini terhadap batas SIS β dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06C. Dipakai pada B37-09A, B37-09B. Sumber: Micciancio &amp; Regev (2009) hlm. 150.</p>
</details>
<details>
<summary><h3>E. Orientasi baris dan kolom pada kisi q-ary</h3></summary>
<p><strong>Catatan:</strong> Perbedaan penulisan antara Ax ≡ 0 (mod q) dan xᵀA ≡ 0 (mod q) menentukan mana dimensi n (baris kendala) dan m (jumlah variabel).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali orientasi matriks A dan mengecek konsistensi dimensi kendala versus panjang saksi x.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa dimensi A ∈ ℤ_q^{n×m} terhadap x ∈ ℤᵐ. • Membedakan jumlah persamaan n dari jumlah variabel m. • Menghindari kesalahan transpos dalam penulisan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada orientasi Ax ≡ 0 (mod q), A berukuran n × m, x berukuran m × 1, dan hasil reduksi berukuran n × 1 dengan syarat m &gt; n log₂ q untuk menjamin solusi kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi ukuran matriks A (n baris, m kolom). 2. Pastikan panjang vektor solusi x sama dengan m (banyaknya kolom A). 3. Jika sumber lain memakai Aᵀs + e, pastikan ukuran A konsisten.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika A ∈ ℤ_5^{2×4}, terdapat n = 2 persamaan modulo 5 dan m = 4 variabel pada x ∈ ℤ⁴. Latihan: Jika A berukuran 3 × 8, berapakah dimensi vektor saksi SIS x? Kunci: 8.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konvensi dimensi untuk SIS dan kisi q-ary; tidak membahas struktur aljabar modul atas gelanggang.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06A. Penutup bab ini; hasilnya dipakai pada B37-07A. Sumber: Peikert (2016) hlm. 291–292.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Definisi Short Integer Solution (SIS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan masalah rata-rata fundamental Short Integer Solution (SIS) yang diperkenalkan Ajtai (1996) beserta seluruh parameternya.</p>
<details>
<summary><h3>A. Domain matriks seragam A ∈ ℤ_q^{n×m}</h3></summary>
<p><strong>Catatan:</strong> Dalam instance rata-rata SIS_{n,m,q,β}, matriks A dipilih secara acak seragam dari ℤ_q^{n×m}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menetapkan domain distribusi masukan A dalam definisi masalah SIS rata-rata.</p>
<h4>Poin bahasan</h4>
<p>Menentukan distribusi seragam U(ℤ_q^{n×m}). • Menjelaskan peran dimensi n (parameter keamanan) dan m (jumlah vektor). • Memastikan m &gt; n agar solusi nontrivial berlimpah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Masukan instance SIS_{n,m,q,β} adalah matriks acak seragam A ← U(ℤ_q^{n×m}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan parameter n, m, dan q. 2. Ambil setiap entri Aᵢⱼ secara independen dan seragam dari {0, 1, ..., q - 1}. 3. Pastikan m cukup besar dibanding n log₂ q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 2, m = 4, q = 7, satu sampel A dari U(ℤ_7^{2×4}) adalah [[1, 3, 5, 2], [4, 0, 6, 1]]. Latihan: Berapa banyak matriks berbeda di ℤ_5^{2×3}? Kunci: 5⁶ = 15.625 matriks.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pada SIS biasa atas ℤ_q; varian Ring-SIS dan Module-SIS atas gelanggang polinomial dibahas pada bab struktur aljabar.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06E. Dipakai pada B37-07B, B37-07E. Sumber: Ajtai (1996); Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
<details>
<summary><h3>B. Syarat kongruensi Ax ≡ 0 (mod q)</h3></summary>
<p><strong>Catatan:</strong> Solusi SIS harus berada di kisi kernel Λ_q^⊥(A), artinya kombinasi linear kolom-kolom A dengan koefisien x habis dibagi q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji syarat kongruensi Ax ≡ 0 (mod q) sebagai kondisi aljabar pertama pada saksi SIS.</p>
<h4>Poin bahasan</h4>
<p>Menghitung perkalian matriks Ax di ℤⁿ. • Mereduksi setiap baris hasil modulo q. • Memverifikasi bahwa seluruh sisa pembagian bernilai 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor x ∈ ℤᵐ memenuhi syarat kongruensi SIS jika (Ax)ᵢ ≡ 0 (mod q) untuk setiap baris i = 1, ..., n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung b = Ax secara eksak di ℤⁿ. 2. Hitung bᵢ mod q untuk setiap i = 1, ..., n. 3. Pastikan semua bᵢ mod q = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 7, A = [[1, 2, 3, 1], [2, 1, 0, 4]], dan x = [1, 1, -1, 0]ᵀ, baris 1 memberi 1+2-3+0 = 0 ≡ 0 (mod 7) dan baris 2 memberi 2+1+0+0 = 3 ≢ 0 (mod 7), sehingga gagal. Latihan: Uji x' = [1, -2, 1, 0]ᵀ pada A yang sama. Kunci: Baris 1 = 0, baris 2 = 0 (mod 7), memenuhi kongruensi.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memeriksa kongruensi; syarat tak nol dan batas norma diperiksa pada subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06B, B37-07A. Dipakai pada B37-07C, B37-08A. Sumber: Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
<details>
<summary><h3>C. Syarat tak nol x ≠ 0 pada SIS</h3></summary>
<p><strong>Catatan:</strong> Tanpa syarat x ≠ 0, vektor nol selalu memenuhi Ax = 0 dan memiliki norma 0, sehingga masalah menjadi trivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan syarat x ≠ 0 dan menjelaskan konsekuensi jika syarat ini dihilangkan dalam fungsi hash berbasis SIS.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa bahwa minimal satu entri xᵢ ≠ 0. • Menghubungkan x ≠ 0 dengan pencarian kolisi h_A(y₁) = h_A(y₂). • Mengambil x = y₁ - y₂ ≠ 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi hash Ajtai h_A(y) = Ay mod q untuk y ∈ {0, 1}ᵐ menghasilkan kolisi h_A(y₁) = h_A(y₂) dengan y₁ ≠ y₂ tepat jika x = y₁ - y₂ ∈ {-1, 0, 1}ᵐ \ {0} memenuhi Ax ≡ 0 (mod q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Diberikan dua prapeta berbeda y₁ ≠ y₂ dengan Ay₁ ≡ Ay₂ (mod q). 2. Bentuk selisih x = y₁ - y₂. 3. Verifikasi x ≠ 0 dan ||x||₂ ≤ √m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika y₁ = [1, 0, 1]ᵀ dan y₂ = [0, 1, 0]ᵀ memiliki hash sama modulo q, maka x = y₁ - y₂ = [1, -1, 1]ᵀ ≠ 0 dengan ||x||₂ = √3 adalah saksi SIS. Latihan: Jika y₁ = [1, 1, 0]ᵀ dan y₂ = [1, 0, 1]ᵀ, tentukan x dan ||x||₂². Kunci: x = [0, 1, -1]ᵀ ≠ 0, ||x||₂² = 2.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan kaitan x ≠ 0 dengan ketahanan kolisi fungsi hash; skema tanda tangan berbasis SIS dibahas secara terpisah.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04D, B37-07B. Dipakai pada B37-07D, B37-08C. Sumber: Ajtai (1996); Peikert (2016) hlm. 292.</p>
</details>
<details>
<summary><h3>D. Batas norma β dan syarat nontrivial β &lt; q</h3></summary>
<p><strong>Catatan:</strong> Solusi SIS harus memiliki norma paling banyak β, dengan syarat penting β &lt; q agar solusi trivial q·eᵢ tertolak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menetapkan dan memeriksa batas norma ||x||₂ ≤ β serta menjelaskan syarat β &lt; q.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa ||x||₂ ≤ β. • Menjamin β &lt; q untuk menghindari solusi q·eᵢ. • Menghitung batas eksistensi √(m)·q^{n/m} melalui prinsip rumah merpati.</p>
<h4>Definisi &amp; notasi</h4>
<p>Saksi SIS_{n,m,q,β} wajib memenuhi 0 &lt; ||x||₂ ≤ β dengan syarat desain β &lt; q (serta m &gt; n log₂ q agar solusi dijamin ada).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung ||x||₂² dari vektor kandidat x. 2. Bandingkan dengan β². 3. Verifikasi bahwa β &lt; q agar vektor q·eᵢ bernorma q tidak menjadi saksi sah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17, β = 4 &lt; 17, vektor x = [1, -2, 1, 1]ᵀ memiliki ||x||₂² = 7 ≤ 16, sehingga memenuhi batas norma; sebaliknya 17·e₁ berkuadrat norma 289 &gt; 16. Latihan: Jika m = 64, tentukan ||x||₂ maksimum untuk x ∈ {-1, 0, 1}^64. Kunci: √64 = 8.</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas norma ℓ₂; varian SIS dalam norma ℓ∞ (seperti pada beberapa tanda tangan) mengikuti penyesuaian serupa.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04C, B37-07C. Dipakai pada B37-07E, B37-09D. Sumber: Micciancio &amp; Regev (2009) hlm. 151–152.</p>
</details>
<details>
<summary><h3>E. Empat parameter lengkap masalah SIS_{n,m,q,β}</h3></summary>
<p><strong>Catatan:</strong> Kekerasan masalah SIS bergantung pada kombinasi keempat parameter (n, m, q, β) secara bersamaan, bukan satu angka tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan arti keempat parameter SIS_{n,m,q,β} dan menguji konsistensi suatu tuple parameter.</p>
<h4>Poin bahasan</h4>
<p>Menguraikan peran n, m, q, dan β. • Menunjukkan hubungan q &gt; β dan m &gt; n log₂ q. • Mengaitkan parameter dengan jaminan reduksi SIVP_γ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tuple SIS_{n,m,q,β} mensyaratkan n, m ∈ ℕ, q ≥ 2, β &lt; q, dan umumnya q ≥ β·√n untuk reduksi terburuk-ke-rata-rata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa dimensi kisi n dan jumlah kolom m. 2. Pastikan β &lt; q agar tidak trivial. 3. Pastikan kondisi eksistensi solusi (misalnya 2^m &gt; q^n untuk input biner, atau m &gt; n log₂ q).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tuple (n=256, m=4096, q=12289, β=1024) memenuhi β &lt; q (1024 &lt; 12289) dan m &gt; n log₂ q (4096 &gt; 256·13,59 ≈ 3479, sehingga solusi pendek terjamin ada). Latihan: Untuk n = 4, q = 16, berapa m minimal agar 2^m &gt; q^n? Kunci: 2^m &gt; 16⁴ = 2¹⁶, jadi m ≥ 17.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konsistensi parameter definisional SIS; pemilihan parameter aman terhadap serangan BKZ dibahas di Bab 21.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-07A, B37-07D. Penutup bab ini; hasilnya dipakai pada B37-08A. Sumber: Peikert (2016) hlm. 292–294.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Saksi SIS dan Sertifikat Eksak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur verifikasi deterministik untuk menguji apakah suatu vektor kandidat merupakan saksi sah bagi instance SIS.</p>
<details>
<summary><h3>A. Evaluasi residu modulo q secara eksak</h3></summary>
<p><strong>Catatan:</strong> Verifikasi saksi SIS dimulai dari perhitungan perkalian matriks Ax di atas bilangan bulat sebelum reduksi modulo q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengevaluasi Ax mod q tanpa kesalahan pembulatan dan menguji kesamaannya dengan vektor nol.</p>
<h4>Poin bahasan</h4>
<p>Menghitung setiap baris ∑ⱼ Aᵢⱼ xⱼ dalam aritmetika bilangan bulat. • Mereduksi hasil mod q ke {0, ..., q-1}. • Menolak kandidat jika ada satu baris pun bukan nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Residu r = (Ax) mod q ∈ {0, ..., q-1}ⁿ; syarat kongruensi terpenuhi tepat jika r = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung yᵢ = ∑ⱼ₌₁ᵐ Aᵢⱼ xⱼ secara eksak. 2. Hitung rᵢ = yᵢ mod q. 3. Pastikan rᵢ = 0 untuk seluruh i = 1, ..., n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 11, A = [[2, 5, 1], [3, 1, 4]], dan x = [2, 1, 2]ᵀ, diperoleh y = [11, 15]ᵀ sehingga r = [0, 4]ᵀ ≠ [0, 0]ᵀ (ditolak). Latihan: Uji x' = [2, 1, -2]ᵀ pada A yang sama. Kunci: y = [7, -1]ᵀ, r = [7, 10]ᵀ ≠ 0 (ditolak).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada evaluasi deterministik kongruensi linear modular; tidak membahas pencarian solusi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-07B, B37-07E. Dipakai pada B37-08B, B37-08E. Sumber: Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
<details>
<summary><h3>B. Verifikasi kuadrat norma secara eksak</h3></summary>
<p><strong>Catatan:</strong> Menggunakan ||x||₂² ≤ ⌊β²⌋ menghindari penggunaan akar kuadrat dan menjaga verifikasi tetap dalam aritmetika bilangan bulat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji batas norma saksi SIS menggunakan perbandingan kuadrat bilangan bulat eksak.</p>
<h4>Poin bahasan</h4>
<p>Menghitung ∑ xⱼ² dalam bilangan bulat. • Membandingkan ||x||₂² terhadap β². • Menghindari kekeliruan tipe data titik mengambang.</p>
<h4>Definisi &amp; notasi</h4>
<p>||x||₂ ≤ β jika dan hanya jika ∑ⱼ₌₁ᵐ xⱼ² ≤ β² (untuk β ≥ 0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung S = ∑ⱼ₌₁ᵐ xⱼ². 2. Hitung atau peroleh β². 3. Periksa kondisi S ≤ β².</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x = [1, -2, 1, 1]ᵀ dan β = √7, dihitung S = 1 + 4 + 1 + 1 = 7 ≤ 7 (lolos). Untuk x' = [2, 2, 0, 0]ᵀ, S = 8 &gt; 7 (ditolak). Latihan: Uji x'' = [1, 1, -1, 2]ᵀ terhadap β = 2,6. Kunci: S = 7 &gt; 6,76 (ditolak).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengujian batas norma ℓ₂ secara eksak untuk vektor bilangan bulat.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-04A, B37-08A. Dipakai pada B37-08C, B37-08D. Sumber: Peikert (2016) hlm. 288–292.</p>
</details>
<details>
<summary><h3>C. Kriteria saksi tak nol pada implementasi</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan x ≠ 0 wajib dijalankan secara eksplisit agar vektor nol tidak lolos sebagai saksi palsu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan dan menguji kondisi ketaknolan vektor kandidat pada verifikator SIS.</p>
<h4>Poin bahasan</h4>
<p>Menguji apakah terdapat minimal satu j dengan xⱼ ≠ 0. • Memeriksa ekivalensi ||x||₂² &gt; 0. • Mencegah bug implementasi akibat vektor nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>x ≠ 0 setara dengan ||x||₂² ≥ 1 karena x ∈ ℤᵐ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa apakah semua entri x bernilai 0, atau periksa S = ||x||₂² &gt; 0. 2. Tolak segera jika S = 0. 3. Lanjutkan pemeriksaan kongruensi hanya bila S ≥ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 7 dan x = [0, 0, 0]ᵀ, residu Ax mod 7 = 0 dan ||x||₂² = 0 ≤ β², namun S = 0 menggagalkan kriteria tak nol; sebaliknya q·e₁ = [7, 0, 0]ᵀ memiliki ||q·e₁||₂ = 7 &gt; 0 sehingga lolos uji tak nol tetapi harus diuji terhadap batas β. Latihan: Untuk q = 5 dan m = 3, berapa ||q·e₁||₂²? Kunci: 25.</p>
<h4>Batas Cakupan</h4>
<p>Membahas uji ketaknolan pada tingkat verifikator; tidak membahas pembangkitan acak x.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-07C, B37-08B. Dipakai pada B37-08D, B37-08E. Sumber: Ajtai (1996); Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
<details>
<summary><h3>D. Inklusivitas batas ||x||₂ ≤ β vs ||x||₂ &lt; β</h3></summary>
<p><strong>Catatan:</strong> Perbedaan antara batas tak ketat (≤ β) dan ketat (&lt; β) menentukan status vektor yang panjangnya tepat sama dengan β.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan spesifikasi batas inklusif dari batas ketat serta menerapkannya konsisten pada kasus batas.</p>
<h4>Poin bahasan</h4>
<p>Menguji kasus kesamaan ||x||₂ = β. • Memeriksa konvensi teks sumber (≤ atau &lt;). • Mencegah penolakan atau penerimaan keliru pada nilai batas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada batas inklusif ||x||₂ ≤ β, vektor dengan ||x||₂ = β diterima; pada batas ketat ||x||₂ &lt; β, vektor tersebut ditolak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi operator batas dalam definisi masalah (≤ atau &lt;). 2. Hitung ||x||₂² dan β². 3. Terapkan operator yang sama persis pada perbandingan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk x = [3, 4]ᵀ (||x||₂ = 5) dan β = 5, x diterima oleh batas inklusif ||x||₂ ≤ 5, tetapi ditolak oleh batas ketat ||x||₂ &lt; 5. Latihan: Untuk x' = [1, 2, 2]ᵀ dan β = 3, tentukan statusnya pada batas inklusif dan ketat. Kunci: ||x'||₂ = 3; diterima pada ≤ 3, ditolak pada &lt; 3.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada presisi ketidaksamaan batas norma dalam verifikasi saksi SIS.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-08B, B37-08C. Dipakai pada B37-08E, B37-09D. Sumber: Peikert (2016) hlm. 292.</p>
</details>
<details>
<summary><h3>E. Menyusun sertifikat witness SIS yang lengkap</h3></summary>
<p><strong>Catatan:</strong> Sertifikat saksi SIS yang sah merupakan bukti ringkas yang memuat empat verifikasi: keanggotaan ℤᵐ, x ≠ 0, ||x||₂² ≤ β², dan Ax ≡ 0 (mod q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun dan mengaudit sertifikat verifikasi lengkap untuk sebuah instance SIS dan kandidat x.</p>
<h4>Poin bahasan</h4>
<p>Menggabungkan keempat cek verifikasi dalam satu alur. • Mencatat nilai antara Ax, Ax mod q, dan ||x||₂². • Menyatakan putusan sah atau tidak sah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sertifikat saksi SIS(A, q, β, x) sah jika dan hanya jika x ∈ ℤᵐ, x ≠ 0, ||x||₂² ≤ β², dan Ax ≡ 0 (mod q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi x ∈ ℤᵐ dan x ≠ 0. 2. Hitung ||x||₂² dan uji ≤ β². 3. Hitung Ax mod q dan uji = 0. 4. Terbitkan status sah hanya jika semua cek lulus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Instance q = 7, β = 3, A = [1, 2, 4, 1], x = [1, -1, 0, 1]ᵀ: x ∈ ℤ⁴ \ {0}, ||x||₂² = 3 ≤ 9, Ax = 1 - 2 + 0 + 1 = 0 ≡ 0 (mod 7); maka x adalah saksi sah. Latihan: Uji x' = [2, -1, 0, 0]ᵀ pada instance yang sama. Kunci: ||x'||₂² = 5 ≤ 9, dan Ax' = 2 - 2 = 0 ≡ 0 (mod 7), jadi x' juga saksi sah.</p>
<h4>Batas Cakupan</h4>
<p>Sertifikat hanya memverifikasi satu saksi yang diberikan; tidak membuktikan kekerasan masalah instance tersebut.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-08A, B37-08D. Penutup bab ini; hasilnya dipakai pada B37-09D. Sumber: Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Solusi Trivial q-Vektor dan Batas β</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa batas norma β wajib lebih kecil dari modulus q agar vektor trivial q·eᵢ tidak menghancurkan kekerasan SIS.</p>
<details>
<summary><h3>A. Vektor basis standar eᵢ dan perannya</h3></summary>
<p><strong>Catatan:</strong> Vektor basis standar eᵢ ∈ ℤᵐ memiliki nilai 1 di posisi ke-i dan 0 di posisi lain, dengan panjang Euklides tepat 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan vektor basis standar eᵢ di ℤᵐ dan menggunakannya untuk mengekstrak kolom ke-i dari matriks A.</p>
<h4>Poin bahasan</h4>
<p>Menuliskan eᵢ di ℤᵐ. • Menghitung produk A·eᵢ = kolom ke-i dari A. • Memeriksa norma ||eᵢ||₂ = 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk i ∈ {1, ..., m}, (eᵢ)ⱼ = δᵢⱼ (1 jika j = i, 0 jika j ≠ i), sehingga A·eᵢ = aᵢ (kolom ke-i dari A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan dimensi m dan indeks i. 2. Bentuk vektor eᵢ. 3. Verifikasi A·eᵢ menghasilkan kolom ke-i matriks A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = [[3, 5, 2], [1, 4, 6]] dan i = 2, A·e₂ = A·[0, 1, 0]ᵀ = [5, 4]ᵀ. Latihan: Tentukan A·e₃ untuk matriks A tersebut. Kunci: [2, 6]ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pada vektor basis kanonik di ℤᵐ sebagai pembangun vektor trivial q·eᵢ.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06D. Dipakai pada B37-09B, B37-09C. Sumber: Micciancio &amp; Regev (2009) hlm. 150.</p>
</details>
<details>
<summary><h3>B. Sifat kongruensi A(q·eᵢ) ≡ 0 (mod q)</h3></summary>
<p><strong>Catatan:</strong> Mengalikan eᵢ dengan q menghasilkan q·eᵢ yang secara otomatis memenuhi Ax ≡ 0 (mod q) untuk matriks A apa pun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa x = q·eᵢ selalu memenuhi kongruensi SIS tanpa bergantung pada isi matriks A.</p>
<h4>Poin bahasan</h4>
<p>Menghitung A(q·eᵢ) = q·aᵢ. • Mereduksi q·aᵢ modulo q menjadi 0. • Menunjukkan vektor ini ditemukan secara trivial tanpa usaha komputasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap A ∈ ℤ_q^{n×m} dan setiap i ∈ {1, ..., m}, A(q·eᵢ) = q·aᵢ ≡ 0 (mod q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil vektor x = q·eᵢ ≠ 0. 2. Hitung Ax = q·aᵢ. 3. Karena setiap entri q·aᵢ kelipatan q, residu modulo q adalah 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 13 dan A = [[4, 9], [7, 2]], x = [13, 0]ᵀ memberi Ax = [52, 91]ᵀ ≡ [0, 0]ᵀ (mod 13). Latihan: Verifikasi A(q·e₂) mod 13 untuk A yang sama. Kunci: [117, 26]ᵀ ≡ [0, 0]ᵀ (mod 13).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat kongruensi vektor q·eᵢ; syarat batas norma β dibahas di subbab berikut.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-09A. Dipakai pada B37-09C, B37-09D. Sumber: Micciancio &amp; Regev (2009) hlm. 150–151.</p>
</details>
<details>
<summary><h3>C. Norma vektor trivial q·eᵢ</h3></summary>
<p><strong>Catatan:</strong> Norma Euklides maupun norma maksimum dari q·eᵢ keduanya bernilai tepat q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung ||q·eᵢ||₂ dan ||q·eᵢ||∞ untuk melihat ambang batas di mana solusi trivial mulai masuk.</p>
<h4>Poin bahasan</h4>
<p>Menghitung ||q·eᵢ||₂ = √(q²) = q. • Menghitung ||q·eᵢ||∞ = q. • Membandingkan panjang ini dengan batas β.</p>
<h4>Definisi &amp; notasi</h4>
<p>||q·eᵢ||₂ = ||q·eᵢ||∞ = q untuk q &gt; 0 dan setiap i = 1, ..., m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Substitusikan vektor q·eᵢ ke rumus norma ℓ₂ dan ℓ∞. 2. Diperoleh ||q·eᵢ||₂² = q² sehingga ||q·eᵢ||₂ = q. 3. Catat kesamaan nilai pada kedua norma tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17 dan m = 5, vektor 17·e₄ = [0, 0, 0, 17, 0]ᵀ memiliki ||17·e₄||₂² = 289 dan ||17·e₄||₂ = ||17·e₄||∞ = 17. Latihan: Tentukan ||23·e₁||₂ pada m = 6. Kunci: 23.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada norma vektor trivial q·eᵢ; vektor kombinasi q·eᵢ + q·eⱼ memiliki norma √2·q ≥ q.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-09B. Dipakai pada B37-09D, B37-09E. Sumber: Peikert (2016) hlm. 292.</p>
</details>
<details>
<summary><h3>D. Keruntuhan keamanan pada kasus β ≥ q</h3></summary>
<p><strong>Catatan:</strong> Jika β ≥ q, maka x = q·e₁ langsung menjadi saksi sah SIS yang ditemukan dalam waktu O(1), sehingga instance SIS menjadi mudah sepenuhnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa SIS_{n,m,q,β} dapat dipecahkan secara trivial dalam waktu konstan apabila β ≥ q.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa keempat syarat saksi SIS pada x = q·e₁ saat β ≥ q. • Menunjukkan algoritma trivial hanya mencetak [q, 0, ..., 0]ᵀ. • Menyimpulkan syarat wajib β &lt; q.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika β ≥ q, maka x = q·e₁ memenuhi x ≠ 0, Ax ≡ 0 (mod q), dan ||x||₂ = q ≤ β.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji kondisi β ≥ q. 2. Kembalikan x = q·e₁ tanpa membaca A. 3. Verifikasi bahwa x lulus seluruh syarat saksi SIS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada q = 11 dan β = 11, untuk sembarang A ∈ ℤ_11^{3×5}, vektor x = [11, 0, 0, 0, 0]ᵀ memberi Ax ≡ 0 (mod 11) dan ||x||₂ = 11 ≤ β, memecahkan SIS seketika. Latihan: Jika q = 19, berapa nilai β bulat terbesar yang menolak q·e₁? Kunci: β = 18.</p>
<h4>Batas Cakupan</h4>
<p>Membahas keruntuhan definisional akibat β ≥ q; bukan serangan reduksi basis pada parameter nontrivial.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-07D, B37-09C. Dipakai pada B37-09E. Sumber: Micciancio &amp; Regev (2009) hlm. 151.</p>
</details>
<details>
<summary><h3>E. Arti batas β yang ketat namun tetap menjamin solusi</h3></summary>
<p><strong>Catatan:</strong> Desain parameter SIS harus menjaga jendela sempit: β &lt; q agar solusi trivial tertolak, tetapi m dan β cukup besar agar solusi nontrivial tetap eksis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan keseimbangan dua arah antara syarat nontrivialitas (β &lt; q) dan syarat eksistensi solusi (√(m)·q^{n/m} ≤ β).</p>
<h4>Poin bahasan</h4>
<p>Menetapkan batas atas β &lt; q. • Menetapkan batas bawah dari prinsip rumah merpati / Minkowski. • Mengevaluasi contoh jendela parameter yang layak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk menjamin keberadaan solusi nontrivial dalam SIS_{n,m,q,β}, dibutuhkan √n · q^{n/m} ≤ β &lt; q (atau 2^m &gt; q^n untuk solusi biner dengan ||x||₂ ≤ √m &lt; q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan β &lt; q. 2. Untuk saksi selisih biner x ∈ {-1, 0, 1}ᵐ, pastikan √m &lt; q dan 2^m &gt; q^n (yaitu m &gt; n log₂ q). 3. Verifikasi kedua ketaksamaan terpenuhi serentak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 4, q = 31 (log₂ 31 ≈ 4,95), ambil m = 25 &gt; 4(4,95) = 19,8; solusi biner memberi ||x||₂ ≤ √25 = 5 &lt; 31 = q, sehingga jendela 5 ≤ β &lt; 31 sah dan nontrivial. Latihan: Untuk q = 17 dan n = 3, cari m minimal agar 2^m &gt; 17³. Kunci: 17³ = 4913 &lt; 2¹³ = 8192, jadi m ≥ 13.</p>
<h4>Batas Cakupan</h4>
<p>Membahas keseimbangan eksistensi dan nontrivialitas parameter SIS secara teoretis; analisis serangan BKZ dibahas di Bab 21.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-09C, B37-09D. Penutup bab ini; hasilnya dipakai pada B37-15A. Sumber: Micciancio &amp; Regev (2009) hlm. 151–152; Peikert (2016) hlm. 292.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Model Learning With Errors (LWE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan masalah dual dari SIS yaitu Learning With Errors (LWE) oleh Regev (2005), yang mendasari hampir seluruh skema enkripsi dan KEM modern.</p>
<details>
<summary><h3>A. Sampel publik aᵢ ∈ ℤ_qⁿ</h3></summary>
<p><strong>Catatan:</strong> Setiap sampel LWE memuat vektor koefisien publik aᵢ yang ditarik secara acak seragam dari ℤ_qⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan distribusi vektor publik aᵢ dan membentuk matriks publik A dari m sampel.</p>
<h4>Poin bahasan</h4>
<p>Menarik aᵢ ← U(ℤ_qⁿ) secara independen. • Menyusun a₁ᵀ, ..., a_mᵀ sebagai baris matriks A ∈ ℤ_q^{m×n}. • Membedakan dimensi A pada LWE (m × n) dari SIS (n × m).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam LWE_{n,m,q,χ}, setiap baris ke-i matriks publik A ∈ ℤ_q^{m×n} adalah sampel seragam independen aᵢ ← U(ℤ_qⁿ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan dimensi rahasia n dan jumlah sampel m. 2. Ambil m vektor aᵢ ∈ ℤ_qⁿ secara seragam. 3. Susun menjadi matriks A berukuran m × n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 3, m = 4, q = 17, sampel publik membentuk A ∈ ℤ_17^{4×3}, misalnya baris pertama a₁ᵀ = [4, 11, 2]. Latihan: Berapa ukuran matriks A pada LWE dengan dimensi rahasia n = 4 dan m = 6 sampel? Kunci: 6 × 4.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pada konvensi baris A ∈ ℤ_q^{m×n} sehingga b = As + e mod q memiliki panjang m.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-06E. Dipakai pada B37-10B, B37-10E. Sumber: Regev (2005); Regev (2010) hlm. 1–2.</p>
</details>
<details>
<summary><h3>B. Vektor rahasia s ∈ ℤ_qⁿ</h3></summary>
<p><strong>Catatan:</strong> Vektor rahasia s adalah kunci privat berdimensi n yang ingin dipulihkan pada Search-LWE atau dilindungi pada Decision-LWE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan ruang vektor rahasia s ∈ ℤ_qⁿ dan menghitung hasil kali dalam ⟨aᵢ, s⟩ mod q.</p>
<h4>Poin bahasan</h4>
<p>Menentukan s ∈ ℤ_qⁿ (seragam atau dari distribusi kecil pada bentuk normal). • Menghitung ⟨aᵢ, s⟩ = ∑ⱼ aᵢⱼ sⱼ mod q. • Membedakan rahasia seragam dari rahasia kecil (normal form LWE).</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor rahasia s ∈ ℤ_qⁿ menghasilkan bagian linear tanpa derau ⟨aᵢ, s⟩ mod q untuk tiap sampel aᵢ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan s ∈ ℤ_qⁿ. 2. Untuk tiap aᵢ, hitung produk skalar ∑ⱼ₌₁ⁿ aᵢⱼ sⱼ. 3. Reduksi hasilnya modulo q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan q = 13, a₁ = [5, 2, 9]ᵀ, dan s = [3, 4, 1]ᵀ, ⟨a₁, s⟩ = 15 + 8 + 9 = 32 ≡ 6 (mod 13). Latihan: Hitung ⟨a₂, s⟩ mod 13 untuk a₂ = [2, 7, 10]ᵀ dan s yang sama. Kunci: 6 + 28 + 10 = 44 ≡ 5 (mod 13).</p>
<h4>Batas Cakupan</h4>
<p>Membahas peran vektor rahasia s pada LWE standar; distribusi spesifik rahasia dibahas rinci di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10A. Dipakai pada B37-10C, B37-10E. Sumber: Regev (2010) hlm. 2; Peikert (2016) hlm. 295.</p>
</details>
<details>
<summary><h3>C. Derau kecil eᵢ dari distribusi galat χ</h3></summary>
<p><strong>Catatan:</strong> Penambahan galat kecil eᵢ ← χ merusak struktur linear murni sehingga eliminasi Gauss langsung gagal memulihkan s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan peran eᵢ ← χ dan menghitung sampel LWE bᵢ = ⟨aᵢ, s⟩ + eᵢ mod q.</p>
<h4>Poin bahasan</h4>
<p>Membedakan ukuran |eᵢ| ≪ q dari besaran seragam di ℤ_q. • Menghitung bᵢ = (⟨aᵢ, s⟩ + eᵢ) mod q. • Menjelaskan mengapa derau kecil mencegah eliminasi Gauss.</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat eᵢ diambil dari distribusi χ pada ℤ (berpusat di 0 dengan simpangan baku σ ≪ q), dan ditambahkan modulo q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung bagian linear tᵢ = ⟨aᵢ, s⟩ mod q. 2. Ambil derau kecil eᵢ ← χ. 3. Hitung bᵢ = (tᵢ + eᵢ) mod q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan q = 17, ⟨a₁, s⟩ ≡ 15 (mod 17), dan e₁ = -2, diperoleh b₁ = (15 - 2) mod 17 = 13. Latihan: Jika ⟨a₂, s⟩ ≡ 16 (mod 17) dan e₂ = 2, hitung b₂. Kunci: (16 + 2) mod 17 = 1.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penambahan derau skalar pada LWE; konvensi wakil terpusat eᵢ ∈ (-q/2, q/2] dibahas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10B. Dipakai pada B37-10D, B37-11B. Sumber: Regev (2005); Regev (2010) hlm. 2.</p>
</details>
<details>
<summary><h3>D. Peran modulus q dan syarat ukuran terhadap derau</h3></summary>
<p><strong>Catatan:</strong> Modulus q mendefinisikan aritmetika ℤ_q dan menentukan ruang sisa bagi dekripsi yang benar; jika q terlalu kecil relatif terhadap derau, pesan tidak dapat dipulihkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan syarat modulus q terhadap lebar derau α·q (misalnya α·q &gt; 2√n) dan dampak pemilihan q pada aritmetika.</p>
<h4>Poin bahasan</h4>
<p>Memastikan q cukup besar dibanding √n untuk reduksi Regev. • Menunjukkan bungkus (wrap-around) modulo q saat eᵢ melewati batas. • Membedakan modulus prima umum dari q = 3329 ramah-NTT.</p>
<h4>Definisi &amp; notasi</h4>
<p>Reduksi klasik Regev mensyaratkan parameter derau α ∈ (0, 1) dengan α·q &gt; 2√n agar distribusi Gaussian diskret melampaui parameter pemulusan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tentukan modulus q dan simpangan derau α·q. 2. Uji apakah α·q &gt; 2√n (syarat reduksi teoretis). 3. Periksa rasio q / |e| agar dekripsi dapat memisahkan sinyal dari derau.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 256, 2√n = 32; jika q = 3329 dan α·q ≈ 2, maka kondisi reduksi kuantum asli α·q &gt; 2√n tidak lagi dipenuhi secara langsung oleh parameter praktis ML-KEM, yang bertumpu pada kekerasan langsung MLWE. Latihan: Hitung 2√n untuk n = 100. Kunci: 20.</p>
<h4>Batas Cakupan</h4>
<p>Membahas peran q pada definisi LWE dan batas reduksi teoretis; optimasi NTT modulo q dibahas secara ringkas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10C. Dipakai pada B37-10E, B37-19C. Sumber: Regev (2010) hlm. 3–6; Peikert (2016) hlm. 295.</p>
</details>
<details>
<summary><h3>E. Persamaan vektor LWE b ≡ As + e (mod q)</h3></summary>
<p><strong>Catatan:</strong> Seluruh m sampel (aᵢ, bᵢ) digabungkan ke dalam satu persamaan vektor b = As + e mod q dengan e berukuran kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun dan menghitung persamaan vektor b = (As + e) mod q serta memulihkan residu e dari pasangan (A, b, s).</p>
<h4>Poin bahasan</h4>
<p>Menyusun matriks A ∈ ℤ_q^{m×n} dan vektor b, e ∈ ℤ_qᵐ. • Menghitung b = (As + e) mod q. • Memverifikasi bahwa (b - As) mod q menghasilkan derau kecil e.</p>
<h4>Definisi &amp; notasi</h4>
<p>Distribusi LWE_{n,χ} mengeluarkan pasangan (A, b) ∈ ℤ_q^{m×n} × ℤ_qᵐ dengan b ≡ As + e (mod q) dan e ← χᵐ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung produk matriks-vektor As. 2. Tambahkan vektor derau kecil e. 3. Reduksi setiap komponen modulo q untuk memperoleh b; sebaliknya, uji kandidat s dengan mengecek apakah (b - As) mod q bernorma kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17, A = [[1, 2], [3, 4], [5, 1]], s = [2, 3]ᵀ, dan e = [1, -1, 0]ᵀ, diperoleh As = [8, 18, 13]ᵀ ≡ [8, 1, 13]ᵀ, lalu b = [9, 0, 13]ᵀ (mod 17). Latihan: Jika A dan b diketahui serta kandidat s' = [2, 3]ᵀ diuji, berapa (b - As') mod 17? Kunci: [1, 16, 0]ᵀ ≡ [1, -1, 0]ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Menetapkan formulasi matriks LWE sebagai fondasi bab-bab reduksi dan enkripsi; analisis kasus e = 0 dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10A, B37-10D. Penutup bab ini; hasilnya dipakai pada B37-11A, B37-12A. Sumber: Regev (2010) hlm. 2; Peikert (2016) hlm. 295.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Galat Terpusat Modulo q</h2></summary>
<p><strong>Catatan:</strong> Untuk mengukur besarnya derau e = b - As mod q, kelas residu di {0, ..., q-1} wajib dipetakan ke wakil terpusat di sekitar 0.</p>
<details>
<summary><h3>A. Kelas residu standar bᵢ ∈ {0, ..., q-1}</h3></summary>
<p><strong>Catatan:</strong> Operasi modular komputer menghasilkan bilangan bulat tak negatif di [0, q-1], yang menyamarkan derau negatif kecil seperti -1 sebagai q - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan bilangan bulat sembarang ke wakil kanonik {0, ..., q-1} menggunakan operasi modulo standar.</p>
<h4>Poin bahasan</h4>
<p>Menghitung x mod q dalam rentang [0, q-1]. • Menjelaskan mengapa nilai seperti q - 1 tampak besar padahal berjarak 1 dari 0. • Membedakan wakil standar dari wakil terpusat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Wakil residu tak negatif dari x mod q adalah r ∈ {0, 1, ..., q - 1} sehingga x - r habis dibagi q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Bagi x dengan q sehingga x = kq + r dengan 0 ≤ r &lt; q. 2. Ambil r sebagai wakil standar. 3. Untuk bilangan negatif, pastikan r ≥ 0 (misal -1 mod 17 = 16).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Modulo q = 17, bilangan 16 dan -1 berada pada kelas residu yang sama; wakil standar tak negatifnya adalah 16. Latihan: Tentukan wakil standar dari -4 mod 17. Kunci: 13.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemetaan ke wakil kanonik {0, ..., q-1} sebelum pemusatan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10E. Dipakai pada B37-11B, B37-11C. Sumber: Peikert (2016) hlm. 288.</p>
</details>
<details>
<summary><h3>B. Wakil terpusat (centered representative) mod± q</h3></summary>
<p><strong>Catatan:</strong> Pemusatan modulo q memetakan setiap residu ke interval (-q/2, q/2] sehingga ukuran |e| mencerminkan jarak terpendek ke kelipatan q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung wakil terpusat r_c = x mod± q pada rentang (-q/2, q/2].</p>
<h4>Poin bahasan</h4>
<p>Menerapkan aturan pengurangan q jika r &gt; ⌊q/2⌋. • Memastikan rentang hasil (-q/2, q/2] untuk q ganjil maupun genap. • Menghitung magnitudo |r_c| sebagai jarak Lee ke nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Wakil terpusat r_c = x mod± q didefinisikan sebagai satu-satunya r_c ∈ (-q/2, q/2] yang kongruen dengan x modulo q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung r = x mod q ∈ [0, q - 1]. 2. Jika r &gt; q/2, tetapkan r_c = r - q; jika tidak, tetapkan r_c = r. 3. Verifikasi -q/2 &lt; r_c ≤ q/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17 (⌊17/2⌋ = 8), r = 15 &gt; 8 dipetakan ke 15 - 17 = -2, sedangkan r = 8 tetap 8. Latihan: Tentukan wakil terpusat dari 11 dan 5 modulo 17. Kunci: -6 dan 5.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konvensi interval setengah-terbuka (-q/2, q/2]; untuk q genap, nilai q/2 dan -q/2 sama jaraknya sehingga konvensi memilih +q/2.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-11A. Dipakai pada B37-11C, B37-11D. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.10; Peikert (2016) hlm. 288.</p>
</details>
<details>
<summary><h3>C. Menginterpretasikan galat negatif kecil</h3></summary>
<p><strong>Catatan:</strong> Dalam sampel LWE, galat eᵢ = -1 atau -2 muncul sebagai q - 1 atau q - 2 dalam aritmetika tak negatif; tanpa pemusatan, residu tampak sebesar q - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memulihkan galat bertanda negatif yang benar dari residu (b - As) mod q dengan wakil terpusat.</p>
<h4>Poin bahasan</h4>
<p>Menghitung r = (bᵢ - ⟨aᵢ, s⟩) mod q. • Mengonversi r ke r_c = r mod± q. • Mengukur norma derau aktual |r_c|.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika bᵢ ≡ ⟨aᵢ, s⟩ + eᵢ (mod q) dengan |eᵢ| &lt; q/2, maka ((bᵢ - ⟨aᵢ, s⟩) mod± q) = eᵢ secara eksak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung selisih r = (bᵢ - ⟨aᵢ, s⟩) mod q ∈ [0, q - 1]. 2. Terapkan pemusatan r_c = r mod± q. 3. Baca r_c sebagai galat eᵢ bertanda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17, ⟨a, s⟩ = 4, dan b = 2, r = (2 - 4) mod 17 = 15. Tanpa pemusatan, galat tampak 15; setelah pemusatan diperoleh e = 15 - 17 = -2. Latihan: Jika q = 19, ⟨a, s⟩ = 1, dan b = 17, tentukan galat terpusatnya. Kunci: r = 16, r_c = 16 - 19 = -3.</p>
<h4>Batas Cakupan</h4>
<p>Mensyaratkan |eᵢ| &lt; q/2 agar tidak terjadi ambiguitas tanda akibat pembungkusan modulo q.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-11B. Dipakai pada B37-11D, B37-20A. Sumber: Regev (2010) hlm. 2.</p>
</details>
<details>
<summary><h3>D. Pemetaan balik dari wakil terpusat ke modulo q</h3></summary>
<p><strong>Catatan:</strong> Ketika mengenkripsi atau memverifikasi dari sisi pengirim, galat bertanda negatif dikembalikan ke ℤ_q melalui penambahan q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan wakil terpusat e ∈ (-q/2, q/2] kembali ke residu standar di {0, ..., q-1} untuk implementasi modular.</p>
<h4>Poin bahasan</h4>
<p>Menambahkan q jika e &lt; 0. • Mempertahankan e jika e ≥ 0. • Memverifikasi sifat bijeksi antara (-q/2, q/2] dan {0, ..., q-1}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta balik dari (-q/2, q/2] ke {0, ..., q-1} adalah φ⁻¹(e) = e jika e ≥ 0, dan φ⁻¹(e) = e + q jika e &lt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa tanda dari galat terpusat e. 2. Jika e ≥ 0, simpan nilai e. 3. Jika e &lt; 0, hitung e + q agar berada di [0, q - 1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 3329 dan vektor galat terpusat e = [2, -3, 0, -1]ᵀ, representasi tak negatifnya di ℤ_3329 adalah [2, 3326, 0, 3328]ᵀ. Latihan: Konversikan e' = [-2, 1, -1]ᵀ ke wakil tak negatif modulo 3329. Kunci: [3327, 1, 3328]ᵀ.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada konversi representasi bilangan bulat antara rentang terpusat dan tak negatif.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-11B, B37-11C. Dipakai pada B37-11E. Sumber: NIST FIPS 203 (2024) Bagian 2.3.</p>
</details>
<details>
<summary><h3>E. Batas konvensi representasi dan bahaya wrap-around</h3></summary>
<p><strong>Catatan:</strong> Pemulihan galat terpusat gagal bila besarnya galat melampaui q/2, karena e dan e ± q menjadi tidak terbedakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan ambang batas wrap-around |e| &lt; q/2 serta menganalisis kegagalan dekripsi akibat derau berlebih.</p>
<h4>Poin bahasan</h4>
<p>Menentukan batas aman |e| &lt; q/2. • Menunjukkan contoh kesalahan tanda saat e = ⌈q/2⌉ + 1. • Menghubungkan batas ini dengan kebenaran dekripsi pada Bab 20.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan terpusat mod± q hanya mengembalikan e secara tepat jika -q/2 &lt; e ≤ q/2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung batas setengah modulus ⌊q/2⌋. 2. Periksa apakah total galat |e_total| &lt; q/2. 3. Jika |e_total| ≥ q/2, tunjukkan bahwa wakil terpusat berbalik tanda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada q = 17 (batas ≤ 8), jika derau aktual e = 10, maka 10 mod± 17 = -7 ≠ 10, menyebabkan kesalahan pemulihan. Latihan: Pada q = 11, apa wakil terpusat dari derau aktual e = 7? Kunci: 7 - 11 = -4 (terjadi wrap-around).</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas konvensi untuk satu skalar modulo q; analisis akumulasi derau ciphertext dibahas pada Bab 20.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-11D. Penutup bab ini; hasilnya dipakai pada B37-20A, B37-20B. Sumber: Peikert (2016) hlm. 288.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Sistem Eksak versus Sampel Berderau</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa sistem linear murni modulo q (e = 0) mudah dipecahkan oleh eliminasi Gauss, sedangkan penambahan derau kecil membuat sistem menjadi sulit.</p>
<details>
<summary><h3>A. Kasus e = 0 dan keruntuhan ke aljabar linear</h3></summary>
<p><strong>Catatan:</strong> Tanpa derau (e = 0), n persamaan bebas linear modulo q cukup untuk memulihkan vektor rahasia s secara persis dalam waktu polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memecahkan sistem b ≡ As (mod q) saat e = 0 menggunakan eliminasi Gauss modulo q.</p>
<h4>Poin bahasan</h4>
<p>Menyusun matriks lengkap [A | b] di ℤ_q. • Melakukan eliminasi Gauss dengan invers perkalian modulo q. • Menyimpulkan mengapa derau wajib ada.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk e = 0, sistem b ≡ As (mod q) dengan rank_q(A) = n memiliki solusi tunggal s = A₀⁻¹b₀ mod q untuk submatriks A₀ ∈ ℤ_q^{n×n} yang dapat dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih n baris bebas linear dari A sehingga det(A₀) ≢ 0 (mod q). 2. Hitung A₀⁻¹ mod q. 3. Kalikan s = A₀⁻¹b₀ mod q dalam waktu O(n³).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 11, A = [[1, 2], [3, 1]], b = [5, 4]ᵀ (e = 0): det(A) = 1 - 6 = -5 ≡ 6 (mod 11), 6⁻¹ ≡ 2 (mod 11), sehingga s = 2·[[1, -2], [-3, 1]]·[5, 4]ᵀ = 2·[-3, -11]ᵀ ≡ [5, 0]ᵀ (mod 11). Latihan: Verifikasi As mod 11 untuk s = [5, 0]ᵀ. Kunci: [5, 15]ᵀ ≡ [5, 4]ᵀ (mod 11).</p>
<h4>Batas Cakupan</h4>
<p>Membahas keruntuhan LWE tanpa derau pada q prima (atau koprima dengan det); aritmetika invers modular dibahas di aljabar dasar.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10E. Dipakai pada B37-12B, B37-12D. Sumber: Regev (2010) hlm. 2.</p>
</details>
<details>
<summary><h3>B. Menentukan jumlah baris bebas untuk menyelesaikan sistem</h3></summary>
<p><strong>Catatan:</strong> Pada sistem acak di ℤ_q^{m×n}, dengan m ≥ n + O(1), peluang menemukan n baris yang bebas linear modulo q sangat tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memilih n baris bebas linear dari m sampel dan memverifikasi keterbalikan submatriks A₀ modulo q.</p>
<h4>Poin bahasan</h4>
<p>Memeriksa det(A₀) mod q ≠ 0 (untuk q prima). • Memisahkan fase pemilihan baris dari fase substitusi. • Menjelaskan kegagalan jika seluruh baris bergantung linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Submatriks A₀ ∈ ℤ_q^{n×n} dapat dibalik di ℤ_q (untuk q prima) jika dan hanya jika det(A₀) ≢ 0 (mod q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih n baris kandidat dari A. 2. Hitung det(A₀) mod q. 3. Jika 0, ganti salah satu baris dengan baris tersisa dari m sampel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari A = [[1, 2], [2, 4], [1, 3]] mod 7, baris 1 dan 2 memberi det = 4 - 4 = 0, sehingga gagal; memilih baris 1 dan 3 memberi det = 3 - 2 = 1 ≠ 0 (mod 7), berhasil. Latihan: Tentukan A₀⁻¹ mod 7 untuk baris 1 dan 3 tersebut. Kunci: [[3, -2], [-1, 1]] ≡ [[3, 5], [6, 1]] (mod 7).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengujian keterbalikan submatriks berdimensi kecil atas medan hingga ℤ_q (q prima).</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-12A. Dipakai pada B37-12C. Sumber: Hoffstein, Pipher, &amp; Silverman (2014) Bab 7.</p>
</details>
<details>
<summary><h3>C. Uji residu pada baris tambahan (overdetermined check)</h3></summary>
<p><strong>Catatan:</strong> Ketika m &gt; n, kandidat s yang diperoleh dari n baris pertama akan mencocokkan semua m - n baris sisanya tepat jika e = 0, tetapi menghasilkan residu tak nol saat e ≠ 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung residu pada baris sisa (b_sisa - A_sisa·ŝ) mod± q untuk membedakan sistem eksak dari sistem berderau.</p>
<h4>Poin bahasan</h4>
<p>Menghitung kandidat ŝ dari n baris awal. • Mengevaluasi residu terpusat pada m - n baris sisa. • Memisahkan kasus konsisten (residu 0) dari berderau.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kandidat ŝ dari submatriks A₀, residu baris ke-k (k &gt; n) adalah r_k = (b_k - ⟨a_k, ŝ⟩) mod± q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Selesaikan A₀ŝ ≡ b₀ (mod q) pada n baris awal. 2. Substitusikan ŝ ke baris ke-k &gt; n. 3. Jika r_k ≠ 0 untuk baris sisa, sistem bukan eksak atau ŝ terganggu oleh derau.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada q = 11 dengan ŝ = [5, 0]ᵀ dari dua baris awal, baris ketiga a₃ = [2, 3]ᵀ, b₃ = 1 memberi r₃ = (1 - 10) mod± 11 = 2 ≠ 0, menunjukkan adanya derau pada baris tersebut. Latihan: Jika a₄ = [4, 1]ᵀ dan b₄ = 9, hitung r₄ terhadap ŝ = [5, 0]ᵀ mod 11. Kunci: (9 - 20) mod± 11 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas uji residu pada sistem linear lebih-tertentu; tidak membahas algoritma dekoding Arora-Ge.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-12B. Dipakai pada B37-12D. Sumber: Regev (2010) hlm. 2.</p>
</details>
<details>
<summary><h3>D. Peran krusial derau dalam menghancurkan eliminasi Gauss</h3></summary>
<p><strong>Catatan:</strong> Jika eliminasi Gauss tetap dipaksakan pada sistem berderau b = As + e, setiap kombinasi baris akan memperbesar derau sehingga informasi tentang s hilang dalam keacakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan secara aljabar bagaimana kombinasi linear baris menggandakan dan membesarkan galat hingga melampaui batas mod q.</p>
<h4>Poin bahasan</h4>
<p>Menuliskan b' = cᵀb = cᵀAs + cᵀe. • Menunjukkan bahwa koefisien eliminasi cᵢ di ℤ_q berukuran O(q), bukan kecil. • Menjelaskan mengapa cᵀe menjadi seragam di ℤ_q.</p>
<h4>Definisi &amp; notasi</h4>
<p>Mengalikan persamaan dengan skalar acak c ∈ ℤ_qᵐ mengubah galat menjadi ∑ᵢ cᵢeᵢ mod q, yang bervariansi sebesar ~||c||₂·σ ≈ O(q·σ) dan membungkus ℤ_q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Lakukan langkah eliminasi antara dua sampel dengan pengali c ∈ ℤ_q. 2. Hitung galat baru e' = (e₂ - c·e₁) mod± q. 3. Tunjukkan bahwa untuk c besar, |e'| tidak lagi kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan q = 17, e₁ = 1, e₂ = -1, dan pengali eliminasi c = 7, galat gabungan menjadi (-1 - 7·1) mod± 17 = -8; satu langkah eliminasi lagi dengan pengali 3 menghasilkan -24 ≡ -7, mengaburkan struktur kecil e. Latihan: Hitung (e₂ - 6·e₁) mod± 17 untuk e₁ = 2, e₂ = 1. Kunci: (1 - 12) = -11 ≡ 6 (mod± 17).</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan secara aljabar mengapa eliminasi Gauss biasa gagal pada LWE; serangan kombinatorial BKW untuk sampel eksponensial tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-12A, B37-12C. Dipakai pada B37-12E. Sumber: Regev (2010) hlm. 2; Peikert (2016) hlm. 295.</p>
</details>
<details>
<summary><h3>E. Batas contoh berdimensi kecil pada LWE</h3></summary>
<p><strong>Catatan:</strong> Pada dimensi sangat kecil (n ≤ 3) dan modulus kecil, pencarian menyeluruh (brute-force) atas s ∈ ℤ_qⁿ dapat mencoba semua qⁿ kandidat meskipun ada derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kompleksitas pencarian menyeluruh qⁿ dan membedakan ukuran ilustrasi kelas dari parameter aman.</p>
<h4>Poin bahasan</h4>
<p>Menghitung ukuran ruang kunci |ℤ_qⁿ| = qⁿ. • Menunjukkan mengapa n = 2, q = 17 hanya memiliki 289 kunci. • Menetapkan batas bahwa contoh kecil hanya untuk verifikasi aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pencarian menyeluruh pada Search-LWE membutuhkan waktu O(qⁿ · m), yang polinomial jika n konstan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung qⁿ untuk contoh yang diberikan. 2. Bandingkan dengan ambang keamanan minimal 2¹²⁸. 3. Nyatakan batas validitas contoh kecil hanya sebagai demonstrasi konsep.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 2 dan q = 17, terdapat 17² = 289 kandidat rahasia s sehingga seluruh ruang dapat diuji dalam milidetik; sebaliknya untuk ML-KEM-512, n_eff = k·n = 512 dengan entri rahasia kecil berjumlah &gt; 2⁵¹² kandidat. Latihan: Berapa banyak kandidat s ∈ ℤ_13³? Kunci: 13³ = 2.197.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi klaim keamanan hanya pada dimensi besar; estimasi serangan primal dan dual dibahas di Bab 21.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-12D. Penutup bab ini; hasilnya dipakai pada B37-13A, B37-21B. Sumber: Peikert (2016) hlm. 295–296.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Search-LWE dan Decision-LWE</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan dua varian utama masalah LWE: Search-LWE (memulihkan rahasia s) dan Decision-LWE (membedakan sampel LWE dari sampel seragam).</p>
<details>
<summary><h3>A. Tujuan pemulihan rahasia pada Search-LWE</h3></summary>
<p><strong>Catatan:</strong> Search-LWE menantang penyerang yang diberi m sampel (aᵢ, bᵢ) untuk memulihkan vektor rahasia s ∈ ℤ_qⁿ secara persis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan definisi Search-LWE dan menguji apakah kandidat ŝ yang ditemukan memulihkan galat kecil.</p>
<h4>Poin bahasan</h4>
<p>Merumuskan masukan (A, b = As + e mod q) dan keluaran s. • Memeriksa syarat ||(b - Aŝ) mod± q||∞ kecil. • Menjelaskan ketunggalan s jika m cukup besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Search-LWE_{n,m,q,χ}: diberikan (A, b) dengan A ← U(ℤ_q^{m×n}), s ← U(ℤ_qⁿ), dan b ≡ As + e (mod q), temukan s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Terima pasangan (A, b). 2. Jika algoritma mengembalikan kandidat ŝ, hitung ê = (b - Aŝ) mod± q. 3. Verifikasi bahwa seluruh komponen ê berada dalam dukungan khas distribusi χ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan q = 17, A = [[1, 3], [2, 1], [4, 2]], dan b = [10, 5, 11]ᵀ. Jika kandidat ŝ = [1, 3]ᵀ, maka Aŝ = [10, 5, 10]ᵀ dan ê = [0, 0, 1]ᵀ (kecil). Latihan: Uji kandidat s' = [2, 1]ᵀ pada A, b yang sama. Kunci: As' = [5, 5, 10]ᵀ, e' = [5, 0, 1]ᵀ (galat 5 jauh lebih besar).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada formulasi Search-LWE dan verifikasi kandidatnya; reduksi ke Decision-LWE dibahas di B37-13E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-12E. Dipakai pada B37-13B, B37-13E. Sumber: Regev (2005); Regev (2010) hlm. 2–3.</p>
</details>
<details>
<summary><h3>B. Tujuan pembedaan (distinguishing) pada Decision-LWE</h3></summary>
<p><strong>Catatan:</strong> Decision-LWE meminta penyerang membedakan distribusi sampel LWE (A, As + e) dari distribusi seragam murni (A, u) dengan keunggulan non-terabaikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan permainan pembedaan Decision-LWE dan menghitung keunggulan pembeda (distinguishing advantage).</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan dua distribusi D_LWE dan D_unif. • Menuliskan keunggulan Adv = |Pr[A(D_LWE)=1] - Pr[A(D_unif)=1]|. • Menjelaskan mengapa Decision-LWE langsung menghasilkan keacakan semu untuk enkripsi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keunggulan pembeda D terhadap Decision-LWE adalah Adv(D) = |Pr[D(A, As + e) = 1] - Pr[D(A, u) = 1]|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jalankan pembeda D pada distribusi LWE dan catat probabilitas keluaran 1 (p₁). 2. Jalankan D pada distribusi seragam dan catat probabilitas keluaran 1 (p₀). 3. Hitung Adv = |p₁ - p₀| dan uji apakah non-terabaikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika suatu pembeda mengeluarkan 1 dengan peluang 0,78 pada sampel LWE dan 0,50 pada sampel seragam, keunggulannya adalah |0,78 - 0,50| = 0,28 (signifikan). Latihan: Hitung keunggulan jika p₁ = 0,51 dan p₀ = 0,49. Kunci: |0,51 - 0,49| = 0,02.</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi keunggulan pembeda standar pada Decision-LWE tanpa membahas pengurangan faktor jumlah sampel secara rinci.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-13A. Dipakai pada B37-13C, B37-13D. Sumber: Regev (2010) hlm. 3; Peikert (2016) hlm. 295.</p>
</details>
<details>
<summary><h3>C. Distribusi pembanding seragam U(ℤ_q^{m×n} × ℤ_qᵐ)</h3></summary>
<p><strong>Catatan:</strong> Dalam Decision-LWE, dunia ideal pembanding memiliki vektor b = u yang ditarik seragam independen tanpa bergantung pada A maupun s.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengontraskan perilaku komponen (b - As) pada dunia LWE dengan dunia seragam murni.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan u ← U(ℤ_qᵐ). • Membandingkan distribusi bersyarat b|A pada LWE (berpusat di As) vs seragam (merata di ℤ_qᵐ). • Menjelaskan mengapa pembeda naif gagal jika A dan s tak diketahui.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada dunia seragam, setiap komponen uᵢ independen terhadap aᵢ dengan Pr[uᵢ = v] = 1/q untuk semua v ∈ ℤ_q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk pasangan (aᵢ, uᵢ) dari dunia seragam, setiap nilai residu uᵢ - ⟨aᵢ, s⟩ tetap seragam di ℤ_q untuk sembarang s tetap. 2. Bandingkan peluang suatu vektor berada dalam bola kecil [-B, B]ᵐ: (2B+1)ᵐ / qᵐ untuk seragam vs ~1 untuk LWE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17, B = 1, dan m = 4, peluang sebuah vektor acak seragam u ∈ ℤ_17⁴ memiliki semua komponen terpusat di {-1, 0, 1} hanyalah (3/17)⁴ ≈ 0,00097, berbeda drastis dari LWE jika s diketahui. Latihan: Hitung (3/17)² untuk m = 2. Kunci: 9/289 ≈ 0,0311.</p>
<h4>Batas Cakupan</h4>
<p>Menekankan sifat statistik distribusi pembanding seragam pada eksperimen Decision-LWE.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-13B. Dipakai pada B37-13D. Sumber: Regev (2010) hlm. 3.</p>
</details>
<details>
<summary><h3>D. Parameterisasi permainan keamanan LWE</h3></summary>
<p><strong>Catatan:</strong> Permainan keamanan Decision-LWE harus menentukan secara eksplisit (n, m, q, χ), distribusi rahasia s, serta batas sumber daya penyerang (waktu dan kueri).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyusun spesifikasi lengkap permainan Decision-LWE beserta seluruh parameternya.</p>
<h4>Poin bahasan</h4>
<p>Menetapkan tuple parameter (n, m, q, χ, D_s). • Menentukan batas jumlah sampel m yang diberikan ke pembeda. • Membedakan varian sampel terbatas (m tetap) dari oracle polinomial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Permainan Exp^{dlwe}_{n,m,q,χ}(A): tantangan memilih b_bit ← {0, 1}; jika b_bit = 1 berikan (A, As + e), jika b_bit = 0 berikan (A, u); A menebak b'_bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan distribusi s dan χ serta jumlah sampel m. 2. Definisikan oracle atau tuple masukan permainan. 3. Nyatakan keunggulan Adv = |Pr[b'_bit = b_bit] - ½| · 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika penyerang menebak benar b'_bit = b_bit dengan peluang 0,65 pada permainan seimbang (½ peluang masing-masing dunia), maka keunggulannya |2(0,65) - 1| = 0,30. Latihan: Jika peluang tebakan benar adalah 0,50, berapa keunggulannya? Kunci: 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas perumusan permainan Decision-LWE standar; hubungan ke keamanan IND-CPA KEM dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-13B, B37-13C. Dipakai pada B37-13E, B37-18A. Sumber: Peikert (2016) hlm. 295–296.</p>
</details>
<details>
<summary><h3>E. Batas reduksi Search-LWE dan Decision-LWE</h3></summary>
<p><strong>Catatan:</strong> Reduksi standar dari Search-LWE ke Decision-LWE menebak koordinat sᵢ satu per satu; hal ini mensyaratkan q berukuran polinomial atau berfaktor prima kecil agar tebakan efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan ide reduksi Search-to-Decision LWE dan kondisi berlakunya terhadap modulus q.</p>
<h4>Poin bahasan</h4>
<p>Menguraikan teknik menggeser sampel (a + r·eᵢ, b + r·g) untuk menguji tebakan sᵢ = g. • Menjelaskan syarat q = poly(n) pada reduksi dasar Regev. • Menyebutkan perluasan Micciancio-Mol untuk q umum.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika sᵢ = g ∈ ℤ_q, menambahkan kelipatan acak r·eᵢ ke a dan r·g ke b menghasilkan (a + r·eᵢ, ⟨a, s⟩ + e + r·g) = (a', ⟨a', s⟩ + e) tetap berdistribusi LWE; jika g ≠ sᵢ, derau tercemar oleh r(g - sᵢ) yang seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk indeks koordinat i dan tebakan g ∈ ℤ_q, transformasikan setiap sampel (a_k, b_k) menjadi (a_k + r_k·eᵢ, b_k + r_k·g) mod q dengan r_k ← U(ℤ_q). 2. Jalankan pembeda Decision-LWE pada sampel tertransformasi. 3. Jika keluaran mendekati distribusi LWE, terima g = sᵢ; ulangi untuk setiap i = 1, ..., n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 17 dan n = 4, reduksi menguji paling banyak 4 × 17 = 68 tebakan nilai g alih-alih 17⁴ = 83.521 kombinasi sekaligus. Latihan: Untuk q = 3329 dan n = 256, berapa total panggilan uji maksimal untuk memulihkan seluruh n koordinat dalam skema naif? Kunci: 256 × 3329 = 852.224 uji.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan batas syarat q prima kecil pada reduksi dasar Regev (2005); bukti lengkap reduksi modulus komposit berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-13A, B37-13D. Penutup bab ini; hasilnya dipakai pada B37-15C. Sumber: Regev (2005); Regev (2010) Lemma 3.1, hlm. 11.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Distribusi Rahasia dan Derau</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan berbagai pilihan distribusi untuk vektor rahasia s dan galat e, mulai dari Gaussian diskret hingga binomial terpusat pada implementasi modern.</p>
<details>
<summary><h3>A. Distribusi vektor rahasia s (seragam vs kecil)</h3></summary>
<p><strong>Catatan:</strong> Definisi awal Regev mengambil s seragam di ℤ_qⁿ, sedangkan bentuk normal (normal form) mengambil s dari distribusi derau χ yang sama tanpa kehilangan keamanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan LWE rahasia seragam dari LWE bentuk normal dan menjelaskan alasan efisiensi rahasia kecil.</p>
<h4>Poin bahasan</h4>
<p>Membandingkan s ← U(ℤ_qⁿ) dengan s ← χⁿ. • Menyebutkan reduksi Applebaum dkk. (2009) untuk bentuk normal LWE. • Mengukur penghematan ukuran kunci privat dan batas derau saat s kecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam bentuk normal LWE, A = [A₁ | A₂] dan sampel pertama diubah untuk memecahkan s secara modular sehingga s' mengikuti distribusi derau χⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi apakah s diambil seragam dari ℤ_qⁿ atau kecil dari χⁿ. 2. Pada bentuk normal, pastikan jumlah sampel cukup (m ≥ n + m') untuk mereduksi ke rahasia seragam. 3. Catat bahwa s kecil menurunkan pertumbuhan derau saat perkalian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada q = 3329, jika s seragam maka setiap komponen bernilai di [0, 3328]; pada ML-KEM, s ditarik dari distribusi binomial terpusat CBD_η sehingga setiap koefisien hanya di {-η, ..., η}. Latihan: Pada CBD_2, berapa banyak nilai berbeda yang mungkin dimiliki setiap koefisien s? Kunci: 5 nilai ({-2, -1, 0, 1, 2}).</p>
<h4>Batas Cakupan</h4>
<p>Membahas bentuk normal dan rahasia kecil pada LWE; varian rahasia biner/terner sangat jarang membutuhkan analisis parameter khusus.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10B. Dipakai pada B37-14B, B37-14E. Sumber: Peikert (2016) hlm. 296–297.</p>
</details>
<details>
<summary><h3>B. Distribusi galat χ (Gaussian diskret dan CBD)</h3></summary>
<p><strong>Catatan:</strong> Teori reduksi memakai distribusi Gaussian diskret D_{ℤ,σ}, sementara standar praktis seperti ML-KEM memakai distribusi binomial terpusat (CBD) yang lebih mudah diimplementasikan secara waktu-konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan Gaussian diskret dari distribusi binomial terpusat CBD_η serta menghitung variansinya.</p>
<h4>Poin bahasan</h4>
<p>Mendefinisikan bobot Gaussian diskret ρ_s(x) = exp(-πx²/s²). • Mendefinisikan CBD_η sebagai ∑(aᵢ - bᵢ) untuk bit acak aᵢ, bᵢ. • Menghitung variansi CBD_η bernilai η/2.</p>
<h4>Definisi &amp; notasi</h4>
<p>CBD_η mengambil 2η bit acak independen (a₁, ..., a_η, b₁, ..., b_η) ∈ {0, 1}^{2η} dan menghasilkan e = ∑ᵢ₌₁^η (aᵢ - bᵢ) dengan E[e] = 0 dan Var(e) = η/2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk menentukan sampel CBD_η, tarik η bit positif dan η bit negatif. 2. Hitung selisih jumlahnya sebagai nilai galat di [-η, η]. 3. Hitung variansi teoretis η/2 untuk dibandingkan dengan Gaussian diskret.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada CBD₂ (dipakai pada ML-KEM-768), nilai e ∈ {-2, -1, 0, 1, 2} dengan probabilitas masing-masing 1/16, 4/16, 6/16, 4/16, 1/16 dan variansi 2/2 = 1. Latihan: Hitung probabilitas memperoleh e = 3 pada CBD₃ (ML-KEM-512 η₁ = 3). Kunci: (1/2)⁶ = 1/64.</p>
<h4>Batas Cakupan</h4>
<p>Membahas distribusi Gaussian diskret secara konseptual dan CBD_η secara eksak; algoritma sampler Gaussian waktu-konstan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14A. Dipakai pada B37-14C, B37-19C. Sumber: NIST FIPS 203 (2024) Bagian 4.2.2; Peikert (2016) hlm. 295.</p>
</details>
<details>
<summary><h3>C. Independensi antarsampel dan syarat keamanan</h3></summary>
<p><strong>Catatan:</strong> Setiap sampel galat eᵢ wajib ditarik secara independen; penggunaan ulang atau korelasi derau antar-sampel dapat membocorkan rahasia secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan syarat independensi e₁, ..., e_m serta akibat fatal bila derau digunakan ulang (nonce/error reuse).</p>
<h4>Poin bahasan</h4>
<p>Memeriksa syarat i.i.d. (independen dan berdistribusi identik) pada vektor e ← χᵐ. • Menunjukkan bagaimana e₁ = e₂ menghilangkan rahasia lewat pengurangan (b₁ - b₂) = (a₁ - a₂)ᵀs. • Mengaitkan independensi dengan keamanan PRNG.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika dua sampel memiliki galat sama e₁ = e₂, maka (b₁ - b₂) ≡ ⟨a₁ - a₂, s⟩ (mod q) menjadi persamaan linear eksak tanpa derau.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan setiap eᵢ ditarik dari pemanggilan sampler independen (dengan nonce/penghitung berbeda pada PRF). 2. Uji skenario kebocoran: kurangkan dua sampel ber-derau sama untuk menghilangkan e. 3. Verifikasi bahwa seluruh entri e harus independen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika pengirim secara keliru memakai galat yang sama e₁ = e₂ pada dua sampel (a₁, b₁) dan (a₂, b₂), maka b₁ - b₂ ≡ (a₁ - a₂)ᵀs (mod q) langsung memberi satu persamaan linear bebas derau bagi s. Latihan: Dengan q = 13, a₁ = [2, 1]ᵀ, b₁ = 7, a₂ = [1, 3]ᵀ, b₂ = 5 jika e₁ = e₂, persamaan apa yang harus dipenuhi s? Kunci: [1, -2]·s ≡ 2 (mod 13).</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pada syarat independensi galat pada model LWE pasif; serangan reuse kunci pada skema aktif dibahas di Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14B. Dipakai pada B37-14D. Sumber: Regev (2010) hlm. 2.</p>
</details>
<details>
<summary><h3>D. Dukungan (support) distribusi terbatas vs tak terbatas</h3></summary>
<p><strong>Catatan:</strong> Gaussian diskret di atas ℤ memiliki dukungan tak terbatas meskipun berekor sangat tipis, sedangkan CBD_η memiliki dukungan berhingga [-η, η] yang memberi batas keras pada derau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan distribusi berdukungan berhingga (bounded support) dari distribusi berekor sub-Gaussian dan implikasinya terhadap kegagalan dekripsi.</p>
<h4>Poin bahasan</h4>
<p>Menentukan himpunan nilai berpeluang tak nol (support). • Membandingkan [-η, η] pada CBD dengan ℤ pada Gaussian diskret. • Menjelaskan mengapa dukungan berhingga mempermudah bukti batas derau deterministik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dukungan CBD_η adalah Supp(CBD_η) = {-η, -η+1, ..., η}, sehingga |e| ≤ η selalu berlaku dengan peluang 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi rentang nilai yang mungkin dihasilkan distribusi χ. 2. Jika berhingga [-B, B], gunakan B sebagai batas atas deterministik |e| ≤ B. 3. Jika tak terbatas (Gaussian), gunakan batas ekor (tail bound) seperti Pr[|e| &gt; t·σ] ≤ 2·exp(-πt²).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk CBD₃, dukungan adalah {-3, -2, -1, 0, 1, 2, 3}, sehingga simpangan tidak mungkin melebihi 3; sebaliknya Gaussian diskret dengan σ = 1,5 masih memiliki peluang sangat kecil menghasilkan nilai 10. Latihan: Tentukan dukungan dan rentang nilai mutlak maksimum untuk CBD₂. Kunci: {-2, -1, 0, 1, 2}, maks |e| = 2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat dukungan distribusi derau untuk analisis correctness dan sampling.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14C. Dipakai pada B37-14E, B37-20B. Sumber: NIST FIPS 203 (2024) Bagian 4.2.2.</p>
</details>
<details>
<summary><h3>E. Batas definisi distribusi pada analisis LWE</h3></summary>
<p><strong>Catatan:</strong> Memilih distribusi χ yang terlalu sempit (misalnya e ∈ {0, 1} tanpa lebar cukup terhadap q dan n) dapat membuka peluang serangan aljabar seperti Arora-Ge.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan risiko memilih distribusi derau yang terlalu sempit atau terlalu lebar terhadap keamanan dan kebenaran dekripsi.</p>
<h4>Poin bahasan</h4>
<p>Mengontraskan derau terlalu kecil (serangan Arora-Ge / eliminasi polinomial) vs terlalu besar (gagal dekripsi). • Menyebutkan syarat minimum entropi derau. • Menjaga agar klaim keamanan selalu mengikat pilihan χ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Serangan Arora-Ge memecahkan LWE dalam waktu subeksponensial/polinomial apabila dukungan galat terbatas pada himpunan sangat kecil |Supp(χ)| ≪ √n dan tersedia banyak sampel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa ukuran dukungan atau simpangan baku χ relatif terhadap n dan q. 2. Pastikan jumlah sampel yang tersedia bagi penyerang dibatasi (misalnya m ≈ O(n) pada KEM). 3. Dokumentasikan pilihan χ pada setiap klaim kekerasan LWE.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika e hanya diambil dari {0, 1} untuk setiap sampel, polinomial derajat-2 eᵢ(eᵢ - 1) = 0 berlaku untuk setiap baris, memungkinkan linearisasi jika tersedia sekitar n²/2 sampel; pada ML-KEM jumlah sampel dibatasi oleh dimensi matriks k×k sehingga serangan Arora-Ge tidak berlaku. Latihan: Mengapa membatasi m sampel pada PKE/KEM mencegah serangan Arora-Ge berderajat tinggi? Kunci: Karena serangan tersebut membutuhkan jumlah sampel polinomial berderajat besar (misalnya Ω(nᵈ)) melebihi yang tersedia dari kunci publik.</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas keamanan pilihan distribusi derau secara konseptual tanpa menurunkan kompleksitas Gröbner serangan Arora-Ge (lihat Buku 38).</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14A, B37-14D. Penutup bab ini; hasilnya dipakai pada B37-15B, B37-20B. Sumber: Peikert (2016) hlm. 296–297.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Reduksi Terburuk-ke-Rata-Rata (Worst-Case to Average-Case)</h2></summary>
<p><strong>Catatan:</strong> Kekerasan kriptografis SIS dan LWE bertumpu pada teorema reduksi: jika algoritma mampu memecahkan instans acak rata-rata, maka ia dapat dipakai memecahkan masalah kisi terburuk pada dimensi n.</p>
<details>
<summary><h3>A. Masalah sumber terburuk (SIVP_γ dan GapSVP_γ)</h3></summary>
<p><strong>Catatan:</strong> Masalah sumber dalam reduksi kisi bukanlah sembarang instans, melainkan masalah keputusan GapSVP_γ atau pencarian basis pendek SIVP_γ pada kisi sembarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan masalah sumber terburuk GapSVP_γ dan SIVP_γ beserta peran faktor hampiran γ.</p>
<h4>Poin bahasan</h4>
<p>Definisi SIVP_γ: mencari n vektor bebas linear dengan panjang maksimum γ·λ_n(L). • Definisi GapSVP_γ: membedakan λ₁(L) ≤ d vs λ₁(L) &gt; γ·d. • Arti faktor hampiran γ = poly(n).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kisi L berperingkat n, λ₁(L) adalah panjang vektor tak nol terpendek dan λ_n(L) adalah jari-jari terkecil bola yang memuat n vektor bebas linear di L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi masalah sumber (GapSVP_γ atau SIVP_γ). 2. Catat faktor hampiran γ(n) sebagai fungsi polinomial dari n. 3. Pastikan semua kisi berperingkat n termasuk dalam domain masukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika λ₁(L) = 3 dan λ₂(L) = 5 pada kisi berperingkat 2, maka untuk γ = 2 pada GapSVP_2 dengan d = 3, instans termasuk YA karena λ₁(L) ≤ 3; jika λ₁(L) = 7 &gt; 2·3, termasuk TIDAK. Latihan: Untuk kisi dengan λ₂(L) = 4 dan γ = 3, berapa batas panjang maksimum vektor pada keluaran SIVP_3? Kunci: γ·λ₂(L) = 3·4 = 12.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mendefinisikan masalah sumber terburuk; arah reduksi dan model komputasi dibahas pada subbab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14E, B37-05C. Dipakai pada B37-15B, B37-15C. Sumber: Micciancio &amp; Regev (2009) hlm. 150–152; Peikert (2016) hlm. 288–291.</p>
</details>
<details>
<summary><h3>B. Distribusi target rata-rata (SIS dan LWE seragam)</h3></summary>
<p><strong>Catatan:</strong> Distribusi target adalah instans acak yang benar-benar muncul dalam protokol kriptografi: matriks A seragam pada SIS atau pasangan (A, As + e) pada LWE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa distribusi target harus seragam atas parameter publik agar jaminan keamanan berlaku bagi semua kunci yang dibangkitkan secara acak.</p>
<h4>Poin bahasan</h4>
<p>Distribusi seragam matriks A ∈ ℤ_q^{n×m}. • Probabilitas keberhasilan ε oleh pemecah rata-rata. • Perbedaan rata-rata acak vs instans khusus yang lemah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Distribusi target rata-rata adalah keluarga distribusi D_{n,m,q} di mana A dipilih seragam dari ℤ_q^{n×m} dan (untuk LWE) s, e dipilih dari distribusi yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan distribusi pembangkitan A (seragam). 2. Tetapkan probabilitas sukses minimum ε yang diasumsikan dimiliki penyerang. 3. Hubungkan ε dengan waktu jalan reduksi polinomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika A ∈ ℤ_7^{2×4} dipilih seragam, total matriks yang mungkin adalah 7⁸ = 5.764.801; pemecah rata-rata dengan keunggulan ε = 1/100 harus bekerja pada fraksi tak terabaikan dari ruang ini, bukan hanya pada satu matriks terstruktur. Latihan: Jika suatu pemecah LWE rata-rata hanya berhasil pada fraksi ε = 1/100 dari seluruh ruang matriks ℤ_7^{2×3}, berapa banyak matriks unik yang berhasil dipecahkannya? Kunci: (1/100) × 7⁶ = 117.649 / 100 ≈ 1.176 matriks.</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur distribusi target; mekanisme pemanggilan oracle dibahas pada B37-15C.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15A, B37-13C. Dipakai pada B37-15C, B37-15E. Sumber: Regev (2005); Peikert (2016) hlm. 292–296.</p>
</details>
<details>
<summary><h3>C. Arah transformasi reduksi (oracle LWE/SIS memecahkan masalah kisi terburuk)</h3></summary>
<p><strong>Catatan:</strong> Kesalahan paling fatal dalam membaca teorema reduksi adalah membalik arahnya: reduksi berjalan dari masalah terburuk ke masalah rata-rata melalui oracle pemecah rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menuliskan arah implikasi logis reduksi dan membuktikan kontraposisinya untuk keamanan.</p>
<h4>Poin bahasan</h4>
<p>Arah algoritmik: Pemecah rata-rata ⇒ Pemecah terburuk. • Kontraposisi keamanan: Kekerasan terburuk ⇒ Kekerasan rata-rata. • Peran oracle sampling Gaussian diskret.</p>
<h4>Definisi &amp; notasi</h4>
<p>Reduksi A ≤_p B berarti adanya algoritma polinomial untuk A yang memanggil oracle B; jika LWE_avg dapat dipecahkan secara efisien, maka GapSVP_γ juga dapat dipecahkan secara efisien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Asumsikan terdapat oracle O yang memecahkan SIS atau LWE rata-rata. 2. Gunakan O secara berulang untuk menyusutkan basis kisi masukan terburuk L (seperti pada langkah Regev/Ajtai). 3. Simpulkan kontraposisi: selama SIVP_γ sulit pada kasus terburuk, LWE/SIS sulit pada kasus rata-rata.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan reduksi membutuhkan T = 40n pemanggilan oracle LWE rata-rata untuk menurunkan panjang vektor basis sebesar faktor 2; untuk n = 256, jumlah pemanggilan tetap polinomial (40·256 = 10.240). Latihan: Jika ada algoritma klasik efisien untuk LWE dengan q = 2n², masalah apa yang ikut pecah menurut reduksi Regev (kuantum) atau Brakerski dkk. (klasik)? Kunci: GapSVP_γ / SIVP_γ pada dimensi terkait dalam model komputasi masing-masing.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada logika arah reduksi; pembedaan model kuantum dan klasik dibahas pada B37-15D.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15A, B37-15B. Dipakai pada B37-15D, B37-15F. Sumber: Ajtai (1996); Regev (2005); Peikert (2016) hlm. 294–300.</p>
</details>
<details>
<summary><h3>D. Model reduksi kuantum (Regev 2005) vs klasik (Peikert 2009 / Brakerski dkk. 2013)</h3></summary>
<p><strong>Catatan:</strong> Reduksi asli Regev (2005) bersifat kuantum untuk langkah penciptaan sampel LWE, sedangkan reduksi klasik memerlukan modulus eksponensial (Peikert 2009) atau reduksi dimensi (Brakerski dkk. 2013).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan asumsi model komputasi dalam reduksi LWE kuantum dan klasik.</p>
<h4>Poin bahasan</h4>
<p>Langkah kuantum pada reduksi Regev (pembangkitan superposisi vektor pendek). • Reduksi klasik Peikert (2009) untuk GapSVP dengan q eksponensial. • Reduksi klasik Brakerski dkk. (2013) dengan q polinomial dan dimensi turun.</p>
<h4>Definisi &amp; notasi</h4>
<p>Reduksi kuantum membolehkan algoritma reduksi memakai sirkuit kuantum polinomial, sedangkan reduksi klasik hanya memakai mesin Turing probabilistik polinomial (PPT).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Periksa apakah teorema reduksi memakai langkah kuantum atau klasik murni. 2. Pada model klasik dengan q polinomial (Brakerski dkk. 2013), catat bahwa dimensi kisi sumber terburuk lebih kecil (sekitar √n atau n/log n) dibanding dimensi LWE. 3. Pastikan jenis masalah sumber cocok (GapSVP vs SIVP).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada reduksi Regev (2005), jika n = 512 dan αq &gt; 2√n, maka LWE tereduksi secara kuantum dari GapSVP_{Õ(n/α)} dan SIVP_{Õ(n/α)} pada dimensi yang sama n = 512. Latihan: Mengapa reduksi Regev (2005) tidak otomatis berarti LWE aman terhadap komputer kuantum semata dari SIVP klasik? Kunci: Karena reduksi kuantum membuktikan jika LWE mudah (bahkan secara klasik), maka GapSVP/SIVP mudah secara kuantum; jadi keamanan bertumpu pada asumsi kekerasan kuantum GapSVP/SIVP.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan perbedaan model komputasi pada literatur LWE; rincian parameter pemulusan dibahas di B37-15E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15C. Dipakai pada B37-15E, B37-15F. Sumber: Regev (2005/2009); Peikert (2009); Brakerski dkk. (2013); Peikert (2016) hlm. 297–300.</p>
</details>
<details>
<summary><h3>E. Kondisi kuantitatif modulus q dan parameter pemulusan Gaussian</h3></summary>
<p><strong>Catatan:</strong> Reduksi terburuk-ke-rata-rata hanya sah apabila modulus q dan lebar galat αq melampaui ambang batas parameter pemulusan kisi (smoothing parameter η_ε(L)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji apakah suatu himpunan parameter memenuhi syarat kuantitatif teorema reduksi Regev atau Ajtai.</p>
<h4>Poin bahasan</h4>
<p>Syarat galat LWE Regev: αq &gt; 2√n. • Syarat modulus SIS Ajtai/Micciancio–Regev: q ≥ β·√(n log n) atau varian ketat q &gt; β·√n. • Peran parameter pemulusan η_ε(L).</p>
<h4>Definisi &amp; notasi</h4>
<p>Parameter pemulusan η_ε(L) adalah ambang lebar Gaussian s sehingga distribusi Gaussian diskret D_{L,s} mod P(B) berjarak statistik paling banyak ε dari seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung 2√n untuk LWE dan bandingkan dengan standar deviasi galat σ = αq. 2. Untuk SIS, periksa rasio q / (β·√n). 3. Catat apakah parameter terapan melonggarkan syarat asimtotik demi efisiensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk n = 256, syarat Regev mensyaratkan αq &gt; 2√256 = 32. Pada skema praktis seperti ML-KEM dengan n = 256 dan q = 3329, galat CBD memiliki standar deviasi sekitar √(η/2) ≤ 1,22 yang jauh di bawah 32, sehingga keamanan ML-KEM tidak diturunkan langsung dari teorema asimtotik Regev tanpa analisis konkret. Latihan: Untuk n = 400, berapa ambang minimum αq agar syarat αq &gt; 2√n terpenuhi? Kunci: αq &gt; 2·20 = 40.</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan jurang antara syarat teorema asimtotik dan parameter konkret; daftar periksa klaim dibahas di B37-15F.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15D. Dipakai pada B37-15F, B37-16E. Sumber: Micciancio &amp; Regev (2007/2009); Regev (2009) hlm. 3–6.</p>
</details>
<details>
<summary><h3>F. Daftar periksa hipotesis sebelum menerima klaim reduksi keamanan</h3></summary>
<p><strong>Catatan:</strong> Banyak klaim pemasaran kriptografi menyebut 'terbukti aman oleh reduksi kisi' padahal satu atau lebih hipotesis teorema dilanggar oleh parameter nyatanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat melakukan audit cepat atas klaim reduksi keamanan berdasarkan empat syarat wajib hipotesis.</p>
<h4>Poin bahasan</h4>
<p>Cek 1: Jenis masalah terburuk (SIVP vs GapSVP) dan faktor γ. • Cek 2: Model komputasi (kuantum vs klasik). • Cek 3: Struktur aljabar (Plain vs Ring vs Module). • Cek 4: Ketat vs asimtotik (syarat q dan αq).</p>
<h4>Definisi &amp; notasi</h4>
<p>Klaim reduksi dinyatakan valid secara penuh hanya jika instans konkret memenuhi seluruh hipotesis kuantitatif teorema rujukan, atau dinyatakan sebagai justifikasi heuristik/asimtotik bila ada pelonggaran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi teorema rujukan eksak. 2. Cocokkan struktur gelanggang/modul. 3. Uji syarat q dan αq terhadap dimensi n. 4. Pisahkan bukti asimtotik dari estimasi keamanan konkret.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sebuah protokol memakai Ring-LWE dengan q = 3329, n = 256, dan galat σ = 1, maka checklist mencatat: (1) struktur ideal/ring bukan Plain LWE, (2) αq = 1 &lt; 2√256 = 32, sehingga keamanan konkretnya harus dievaluasi lewat estimator serangan (BKZ), bukan sekadar mengutip Regev (2005). Latihan: Sebutkan dua hal yang wajib diperiksa jika klaim hanya menyebut 'aman karena LWE terbukti setara SVP'. Kunci: Faktor hampiran γ pada SVP dan pemenuhan syarat parameter αq &gt; 2√n (serta apakah strukturnya terstruktur/Ring/Module).</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembahasan reduksi teoretis sebelum beralih ke struktur aljabar Ring-LWE di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15C, B37-15E. Dipakai pada B37-16E, B37-17E, B37-21C. Sumber: Peikert (2016) hlm. 288–302.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Ring-LWE dan Struktur Polinomial</h2></summary>
<p><strong>Catatan:</strong> Ring-LWE mengganti matriks tak terstruktur dengan perkalian polinomial pada gelanggang kuosien R_q = ℤ_q[x]/(x^n + 1), memangkas ukuran kunci dan waktu komputasi secara drastis.</p>
<details>
<summary><h3>A. Gelanggang polinomial kuosien R_q = ℤ_q[x]/(x^n + 1)</h3></summary>
<p><strong>Catatan:</strong> Dalam kriptografi berbasis kisi terstruktur, polinomial berderajat &lt; n dengan koefisien modulo q membentuk gelanggang kuosien komutatif dengan pangkat n berupa bilangan pangkat dua (n = 2^k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan elemen R_q dan menjelaskan mengapa polinomial siklotomik Φ_{2n}(x) = x^n + 1 dipilih saat n = 2^k.</p>
<h4>Poin bahasan</h4>
<p>Definisi R = ℤ[x]/(x^n + 1) dan R_q = R / qR. • Representasi vektor koefisien berdimensi n. • Kondisi x^n ≡ -1 pada reduksi derajat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk n = 2^k dan bilangan bulat q ≥ 2, R_q = ℤ_q[x]/(x^n + 1) adalah himpunan semua polinomial a(x) = ∑_{i=0}^{n-1} a_i x^i dengan a_i ∈ ℤ_q dan relasi x^n = -1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan n adalah pangkat dua (misalnya 4, 256, 512). 2. Representasikan elemen sebagai daftar n koefisien di {0, ..., q-1}. 3. Reduksi setiap pangkat x^j dengan j ≥ n memakai x^n ≡ -1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R_{17} = ℤ_{17}[x]/(x⁴ + 1), elemen f(x) = 3 + 5x + 12x² + 2x³ memiliki vektor koefisien [3, 5, 12, 2]; pangkat x⁴ tereduksi menjadi -1 ≡ 16 (mod 17). Latihan: Sederhanakan x⁵ + 2x⁴ + 3 di ℤ_7[x]/(x⁴ + 1). Kunci: x⁵ = -x dan 2x⁴ = -2, sehingga hasilnya -x - 2 + 3 = 1 - x ≡ 1 + 6x (mod 7).</p>
<h4>Batas Cakupan</h4>
<p>Membahas definisi gelanggang kuosien; operasi perkalian penuh dibahas pada B37-16B.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-10A, B37-15F. Dipakai pada B37-16B, B37-17A, B37-19A. Sumber: Lyubashevsky, Peikert, &amp; Regev (2010/2013) bagian 1–2; NIST FIPS 203 bagian 2.4.</p>
</details>
<details>
<summary><h3>B. Perkalian polinomial di R_q dan konvolusi negasiklik</h3></summary>
<p><strong>Catatan:</strong> Perkalian dua polinomial di ℤ_q[x]/(x^n + 1) bukan sekadar konvolusi siklik biasa, melainkan konvolusi negasiklik: suku yang melampaui derajat n-1 berubah tanda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung hasil kali dua polinomial di R_q secara eksak dan memetakan matriks Toeplitz negasikliknya.</p>
<h4>Poin bahasan</h4>
<p>Perkalian polinomial langsung diikuti reduksi x^n ≡ -1. • Matriks negasiklik rot(a) berukuran n×n. • Penghematan memori dari n² menjadi n koefisien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a, b ∈ R_q, koefisien ke-k dari c = a·b mod (x^n + 1, q) memenuhi c_k ≡ (∑_{i+j=k} a_i b_j - ∑_{i+j=k+n} a_i b_j) (mod q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung hasil kali polinomial biasa a(x)·b(x) hingga derajat 2n-2. 2. Untuk setiap suku derajat n+r (0 ≤ r ≤ n-2), ganti x^{n+r} dengan -x^r. 3. Reduksi seluruh koefisien modulo q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ_{11}[x]/(x² + 1), kalikan a(x) = 2 + 3x dan b(x) = 4 + 5x. Hasil biasa: 8 + 22x + 15x². Karena x² ≡ -1, diperoleh (8 - 15) + 22x = -7 + 22x ≡ 4 + 0x = 4 (mod 11). Latihan: Hitung (1 + 2x)(3 + 4x) di ℤ_7[x]/(x² + 1). Kunci: 3 + 10x + 8x² ≡ (3 - 8) + 10x = -5 + 10x ≡ 2 + 3x (mod 7).</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan definisi aljabar konvolusi negasiklik; percepatan NTT dibahas pada buku algoritma simbolik atau implementasi.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-16A. Dipakai pada B37-16D, B37-17B. Sumber: Lyubashevsky, Peikert, &amp; Regev (2013) bagian 2; Peikert (2016) hlm. 302–305.</p>
</details>
<details>
<summary><h3>C. Polinomial rahasia dan galat berkoefisien kecil</h3></summary>
<p><strong>Catatan:</strong> Pada Ring-LWE, rahasia s dan galat e keduanya merupakan elemen R dengan koefisien bilangan bulat kecil, yang sering dipilih dalam bentuk normal (Normal Form Ring-LWE).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan koefisien kecil pada polinomial R dari koefisien acak seragam modulo q.</p>
<h4>Poin bahasan</h4>
<p>Polinomial a dipilih seragam di R_q. • Rahasia s dan galat e memiliki koefisien kecil (misalnya dari CBD atau Gaussian diskret). • Bentuk Normal Form vs Uniform Secret.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah polinomial e ∈ R dikatakan berkoefisien kecil terhadap batas η jika ||e||_∞ = max_i |e_i| ≤ η dengan η ≪ q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Sampel koefisien s_i dan e_i secara independen (atau melalui basis kanonik pada kasus umum) dengan lebar kecil. 2. Pastikan ||s||_∞, ||e||_∞ ≪ q. 3. Jangan campurkan representasi koefisien dengan representasi NTT tanpa transformasi balik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R_{3329} (n=4 contoh kecil), misalkan s(x) = 1 - x + x³ (koefisien [1, -1, 0, 1]) dan e(x) = -1 + 2x² (koefisien [-1, 0, 2, 0]). Keduanya memenuhi ||s||_∞ = 1 dan ||e||_∞ = 2, jauh lebih kecil dari q/2 = 1664. Latihan: Jika s(x) = 2 - x + 3x² - 2x³, tentukan ||s||_∞ dan ||s||₂². Kunci: ||s||_∞ = 3 dan ||s||₂² = 4 + 1 + 9 + 4 = 18.</p>
<h4>Batas Cakupan</h4>
<p>Membahas bentuk koefisien kecil pada Ring-LWE; pemilihan distribusi CBD pada ML-KEM dibahas di Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14A, B37-16A. Dipakai pada B37-16D, B37-20A. Sumber: Lyubashevsky, Peikert, &amp; Regev (2013) bagian 3–4.</p>
</details>
<details>
<summary><h3>D. Bentuk sampel Ring-LWE (a, b = a·s + e mod q)</h3></summary>
<p><strong>Catatan:</strong> Satu sampel Ring-LWE (a, b) ∈ R_q × R_q mengemas n buah persamaan LWE yang saling berkorelasi melalui matriks negasiklik rot(a).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk dan memverifikasi sampel Ring-LWE serta mengekstrak koefisien galatnya saat s diketahui.</p>
<h4>Poin bahasan</h4>
<p>Pasangan (a, b) ∈ R_q × R_q. • Persamaan b ≡ a·s + e (mod x^n + 1, q). • Pemulihan galat terpusat e = mod±_q(b - a·s).</p>
<h4>Definisi &amp; notasi</h4>
<p>Sampel Ring-LWE untuk rahasia tetap s ∈ R_q adalah pasangan (a, b) dengan a ← U(R_q), e ← χ_R, dan b = (a·s + e) mod (x^n + 1, q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung produk polinomial a·s di R_q. 2. Tambahkan polinomial galat e koefisien demi koefisien modulo q untuk memperoleh b. 3. Untuk verifikasi, hitung r = (b - a·s) mod q lalu petakan tiap koefisien ke wakil terpusat (-q/2, q/2].</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di ℤ_{11}[x]/(x² + 1), ambil a = 2 + 3x, s = 1 - x ≡ 1 + 10x, dan e = -1 + x ≡ 10 + x. Produk a·s = (2+3x)(1-x) = 2 + x - 3x² ≡ 5 + x (mod 11). Lalu b = (5 + x) + (-1 + x) = 4 + 2x. Cek balik: b - a·s = (4+2x) - (5+x) = -1 + x (terpusat mod 11). Latihan: Dengan a = 3 + x, s = 1 + x di ℤ_{11}[x]/(x² + 1), dan b = 3 + 5x, tentukan polinomial galat terpusat e. Kunci: a·s = 3 + 4x + x² ≡ 2 + 4x, jadi e = b - a·s = 1 + x.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada satu hingga beberapa sampel Ring-LWE; perluasan ke vektor modul dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-16B, B37-16C. Dipakai pada B37-17A, B37-20A. Sumber: Lyubashevsky, Peikert, &amp; Regev (2010) bagian 3; Peikert (2016) hlm. 304–306.</p>
</details>
<details>
<summary><h3>E. Batas transfer teorema keamanan dari LWE umum ke Ring-LWE</h3></summary>
<p><strong>Catatan:</strong> Kekerasan Plain LWE tidak otomatis membuktikan kekerasan Ring-LWE; Ring-LWE memiliki reduksi terburuk-ke-rata-rata sendiri dari masalah kisi ideal (Ideal-SVP/SIVP).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan perbedaan asumsi kekerasan antara Plain LWE dan Ring-LWE beserta batas transfer jaminannya.</p>
<h4>Poin bahasan</h4>
<p>Kisi umum vs kisi ideal (ideal lattices). • Status kekerasan kuantum Ideal-SVP untuk faktor polinomial vs subeksponensial. • Mengapa struktur aljabar menambah efisiensi sekaligus potensi permukaan serangan aljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Reduksi Lyubashevsky–Peikert–Regev (2010) menghubungkan Ring-LWE dengan Ideal-SIVP_γ atas gelanggang bilangan bulat siklotomik, bukan SIVP_γ pada kisi umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi bahwa kisi ideal hanyalah subkelas sangat kecil dari semua kisi berdimensi n. 2. Catat bahwa serangan kuantum pada Principal Ideal Problem (faktor hampiran besar) tidak memecahkan Ring-LWE secara langsung, tetapi tetap menuntut kewaspadaan. 3. Jangan menyamakan keamanan Ideal-SVP dengan General-SVP.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada dimensi n = 512, banyaknya kisi ideal yang berasal dari ideal di ℤ[x]/(x^{512} + 1) jauh lebih terstruktur daripada ruang kontinu semua matriks basis 512×512. Latihan: Mengapa kita tidak boleh menulis 'Ring-LWE aman karena General-SVP sulit'? Kunci: Karena reduksi Ring-LWE bertumpu pada masalah kisi ideal (Ideal-SIVP/SVP), bukan General-SVP pada sembarang kisi.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan batas transfer keamanan Ring-LWE dan membuka motivasi peralihan ke Module-LWE di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15F, B37-16D. Dipakai pada B37-17E. Sumber: Lyubashevsky, Peikert, &amp; Regev (2010/2013) bagian 1; Peikert (2016) hlm. 305–308.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Module-LWE sebagai Struktur Perantara</h2></summary>
<p><strong>Catatan:</strong> Module-LWE menempati posisi tengah antara Plain LWE dan Ring-LWE dengan menggunakan matriks berukuran k×k yang entri-entrinya adalah polinomial di R_q.</p>
<details>
<summary><h3>A. Koordinat modul dan vektor polinomial R_q^k</h3></summary>
<p><strong>Catatan:</strong> Alih-alih satu polinomial berderajat sangat tinggi, Module-LWE bekerja di atas modul bebas R_q^k berperingkat k, yaitu vektor yang berisi k polinomial di R_q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merepresentasikan vektor elemen R_q^k beserta dimensi skalar ekuivalennya k·n atas ℤ_q.</p>
<h4>Poin bahasan</h4>
<p>Elemen s ∈ R_q^k sebagai daftar k polinomial (s₁, ..., s_k). • Dimensi ekuivalen atas ℤ_q sebesar N = k·n. • Contoh pada n = 256 dan k ∈ {2, 3, 4}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk gelanggang R_q = ℤ_q[x]/(x^n + 1) dan peringkat modul k ≥ 1, R_q^k adalah himpunan k-tupel polinomial v = (v₁, ..., v_k)^T dengan setiap v_i ∈ R_q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan derajat polinomial tetap n (misalnya 256). 2. Pilih peringkat modul k sesuai tingkat keamanan. 3. Hitung dimensi kisi total N = k·n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika n = 256 dan k = 3, maka satu vektor s ∈ R_q³ terdiri atas 3 polinomial berderajat &lt; 256, sehingga dimensi total atas ℤ_q adalah N = 3·256 = 768. Latihan: Jika n = 256 dan kita menginginkan dimensi kisi total N = 1024, berapakah peringkat modul k yang diperlukan? Kunci: k = 1024 / 256 = 4.</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur ruang vektor modul R_q^k; operasi perkalian matriks modul dibahas di B37-17B.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-16A, B37-16D. Dipakai pada B37-17B, B37-17C, B37-19C. Sumber: Langlois &amp; Stehlé (2015) bagian 2; NIST FIPS 203 bagian 2.4.</p>
</details>
<details>
<summary><h3>B. Aksi gelanggang R_q dan perkalian matriks-vektor modul A·s</h3></summary>
<p><strong>Catatan:</strong> Persamaan Module-LWE memadukan aljabar linear matriks berukuran k×k dengan aritmetika polinomial R_q pada tiap entri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung hasil kali matriks polinomial A ∈ R_q^{k×k} dengan vektor polinomial s ∈ R_q^k dan menambahkan galat e ∈ R_q^k.</p>
<h4>Poin bahasan</h4>
<p>Matriks A = [a_{i,j}] ∈ R_q^{k×k}. • Rumus komponen b_i = ∑_{j=1}^k a_{i,j}·s_j + e_i di R_q. • Penggunaan kembali unit aritmetika NTT R_q untuk berbagai k.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ R_q^{k×k} dan s, e ∈ R_q^k, sampel Module-LWE memenuhi b = A·s + e ∈ R_q^k, dengan perkalian dan penjumlahan entri dilakukan di R_q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk setiap baris i ∈ {1, ..., k}, kalikan masing-masing polinomial a_{i,j} dengan s_j di R_q. 2. Jumlahkan k hasil kali polinomial tersebut di R_q. 3. Tambahkan polinomial galat e_i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di R_7 = ℤ_7[x]/(x² + 1) dengan k = 2, ambil A = [[1, x], [2, 1+x]], s = [1+x, 2]^T, dan e = [1, 0]^T. Baris 1: 1·(1+x) + x·2 + 1 = 2 + 3x. Baris 2: 2·(1+x) + (1+x)·2 + 0 = 4 + 4x. Jadi b = [2+3x, 4+4x]^T. Latihan: Hitung baris 1 dari A·s + e jika baris 1 matriks A adalah [x, 1], s = [x, 3]^T di ℤ_7[x]/(x² + 1), dan e₁ = 1. Kunci: x·x + 1·3 + 1 = x² + 4 ≡ -1 + 4 = 3 (mod 7).</p>
<h4>Batas Cakupan</h4>
<p>Membahas aritmetika modul dasar; penskalaan k dan dampak keamanannya dibahas di B37-17C.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-16B, B37-17A. Dipakai pada B37-17C, B37-19C. Sumber: Langlois &amp; Stehlé (2015) bagian 2–3; Bos dkk. (2018) Kyber.</p>
</details>
<details>
<summary><h3>C. Peran peringkat (rank) modul k dalam penskalaan keamanan</h3></summary>
<p><strong>Catatan:</strong> Keunggulan rekayasa utama Module-LWE adalah kemampuan menaikkan atau menurunkan tingkat keamanan hanya dengan mengubah k, tanpa mengganti derajat polinomial n atau modulus q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan bagaimana perubahan peringkat modul k mengubah dimensi kisi dan ukuran kunci pada implementasi nyata.</p>
<h4>Poin bahasan</h4>
<p>Penskalaan dimensi N = k·n dengan n, q tetap. • Dampak pada ukuran A (k² polinomial, sering dibangkitkan dari seed) dan vektor s, b (k polinomial). • Keuntungan pemakaian ulang kode NTT berderajat tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada keluarga skema Module-LWE dengan (n, q) tetap, perubahan peringkat k mengubah dimensi masalah kisi secara linear menjadi k·n dan ukuran matriks penuh secara kuadratik menjadi k² polinomial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pertahankan n, q, dan rutinitas perkalian R_q yang sama. 2. Naikkan k (misalnya dari 2 ke 3 lalu 4) untuk menaikkan tingkat keamanan. 3. Bangkitkan A secara deterministik dari seed pendek 32 byte agar ukuran kunci publik hanya tumbuh linear terhadap k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan n = 256 dan q = 3329 tetap, mengubah k dari 2 menjadi 3 lalu 4 menaikkan dimensi kisi dari 512 ke 768 lalu 1024; matriks A yang sebenarnya berisi k² = 4, 9, atau 16 polinomial cukup dikirim sebagai satu seed 32-byte ρ, sehingga kunci publik hanya memuat vektor t ∈ R_q^k dan ρ. Latihan: Jika satu polinomial terkompresi di R_q berukuran 384 byte, berapa selisih ukuran vektor t antara k = 2 dan k = 4? Kunci: (4 - 2)·384 = 768 byte.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan keuntungan penskalaan rekayasa dari k; perbandingan dengan Ring-LWE dan Plain LWE dibahas di B37-17D.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-17A, B37-17B. Dipakai pada B37-17D, B37-19C. Sumber: Bos dkk. (2018); NIST FIPS 203 bagian 3.</p>
</details>
<details>
<summary><h3>D. Perbedaan struktural Ring-LWE, Module-LWE, dan Plain LWE</h3></summary>
<p><strong>Catatan:</strong> Ketiga varian LWE tersebut sebenarnya membentuk satu spektrum yang dapat dipersatukan oleh dua parameter: peringkat modul k dan derajat gelanggang n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan Plain LWE, Ring-LWE, dan Module-LWE ke dalam spektrum (n, k) beserta implikasi strukturnya.</p>
<h4>Poin bahasan</h4>
<p>Plain LWE: n = 1, k besar (kisi tak terstruktur). • Ring-LWE: k = 1, n besar (kisi ideal tunggal). • Module-LWE: n sedang (misalnya 256), k kecil (2, 3, 4).</p>
<h4>Definisi &amp; notasi</h4>
<p>Plain LWE bersesuaian dengan gelanggang trivial ℤ_q (derajat n = 1) dan dimensi k; Ring-LWE bersesuaian dengan peringkat k = 1 dan derajat n; Module-LWE menggabungkan n &gt; 1 dan k &gt; 1 dengan N = k·n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi nilai n dan k pada suatu skema. 2. Jika n = 1, skema adalah Plain LWE (seperti FrodoKEM). 3. Jika k = 1, skema adalah Ring-LWE (seperti NewHope). 4. Jika keduanya &gt; 1, skema adalah Module-LWE (seperti ML-KEM/Kyber).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Membandingkan dua skema berdimensi kisi total N = 768: skema Plain LWE (n=1, k=768) memerlukan sekitar 768² = 589.824 elemen untuk matriks publik penuh (atau 294.912 untuk setengahnya bila simetris), sedangkan Module-LWE (n=256, k=3) memiliki k² = 9 polinomial (hanya 2.304 koefisien) dan cukup dibangkitkan dari seed 32 byte. Latihan: Pada spektrum (n, k), klasifikasikan skema dengan n = 1024 dan k = 1. Kunci: Ring-LWE dengan dimensi total N = 1024.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada taksonomi struktural; klaim keamanan reduksi modul dibahas di B37-17E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-16E, B37-17C. Dipakai pada B37-17E, B37-19A. Sumber: Langlois &amp; Stehlé (2015) bagian 1; Peikert (2016) hlm. 308–310.</p>
</details>
<details>
<summary><h3>E. Batas klaim keamanan dan alasan adopsi di standar modern</h3></summary>
<p><strong>Catatan:</strong> Module-LWE didukung oleh reduksi terburuk-ke-rata-rata dari masalah kisi modul (Module-SIVP) oleh Langlois dan Stehlé (2015), namun bukan berarti bebas struktur aljabar sepenuhnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat merumuskan batas klaim keamanan Module-LWE secara akurat tanpa melebih-lebihkan jaminan reduksinya.</p>
<h4>Poin bahasan</h4>
<p>Reduksi Langlois–Stehlé (2015) dari Module-SIVP. • Keseimbangan risiko struktur aljabar vs efisiensi komputasi. • Alasan NIST memilih Module-LWE/Module-SIS (ML-KEM, ML-DSA).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kekerasan asimtotik Module-LWE tereduksi dari masalah Module-SIVP_γ pada kisi modul berperingkat k, yang berada di antara tingkat keumuman General-SIVP (k besar, n=1) dan keterbatasan Ideal-SIVP (k=1, n besar).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Nyatakan masalah sumber Module-SIVP secara spesifik saat mengutip reduksi. 2. Jelaskan bahwa untuk parameter konkret (n=256, k∈{2,3,4}), serangan terbaik yang diketahui saat ini memperlakukan kisi modul hampir sama sulitnya dengan kisi umum berdimensi k·n. 3. Hindari klaim bahwa struktur modul sepenuhnya kebal terhadap serangan aljabar di masa depan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Standar NIST FIPS 203 (ML-KEM) dan FIPS 204 (ML-DSA) keduanya mengadopsi paradigma modul (Module-LWE dan Module-SIS) atas R_{3329} atau R_{8380417} karena menawarkan kompromi terbaik antara ukuran kunci ringkas, kecepatan NTT, dan penyebaran risiko struktur ideal. Latihan: Apa nama masalah kisi terburuk yang menjadi dasar reduksi Module-LWE pada makalah Langlois &amp; Stehlé (2015)? Kunci: Module-SIVP (dan masalah celah pada kisi modul).</p>
<h4>Batas Cakupan</h4>
<p>Menutup landasan aljabar LWE terstruktur dan mengantar ke antarmuka kriptografi KEM pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-17D, B37-15F. Dipakai pada B37-19A, B37-21C. Sumber: Langlois &amp; Stehlé (2015) bagian 1 &amp; 4; NIST FIPS 203 bagian 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Key Encapsulation Mechanism (KEM) sebagai Antarmuka Kriptografi</h2></summary>
<p><strong>Catatan:</strong> Kriptografi kunci publik modern tidak mengenkripsi pesan panjang secara langsung; ia menggunakan KEM untuk membangun kunci simetris bersama secara aman (IND-CCA2).</p>
<details>
<summary><h3>A. Pasangan kunci publik (ek/pk) dan kunci rahasia (dk/sk)</h3></summary>
<p><strong>Catatan:</strong> Sebuah KEM dimulai dengan algoritma pembangkitan kunci KeyGen() yang menghasilkan kunci enkapsulasi publik (ek atau pk) dan kunci dekapsulasi rahasia (dk atau sk).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan fungsi kunci publik dan kunci rahasia dalam antarmuka KEM modern.</p>
<h4>Poin bahasan</h4>
<p>Sintaks KeyGen() → (ek, dk). • Mengapa FIPS 203 memakai istilah ek (encapsulation key) dan dk (decapsulation key). • Pemisahan komponen publik dan rahasia.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam spesifikasi NIST FIPS 203, ek (encapsulation key, atau pk pada literatur umum) adalah kunci publik untuk membungkus kunci bersama, sedangkan dk (decapsulation key, atau sk) adalah kunci rahasia untuk membukanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jalankan KeyGen() di sisi penerima (misalnya Alice). 2. Publikasikan ek secara autentik kepada pengirim (Bob). 3. Simpan dk secara rahasia dan jangan pernah mengirimkannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skema KEM standar, Alice menjalankan (ek, dk) ← KeyGen(), lalu mengirim ek ke Bob. Ukuran ek umumnya ratusan hingga seribuan byte, sedangkan dk menyimpan kunci rahasia internal ditambah nilai hash kunci publik untuk pemeriksaan Fujisaki–Okamoto. Latihan: Pada antarmuka FIPS 203, kunci mana yang digunakan oleh pihak pengirim saat memanggil Encaps? Kunci: ek (encapsulation key / kunci publik).</p>
<h4>Batas Cakupan</h4>
<p>Membahas fase pembangkitan kunci; operasi enkapsulasi dibahas pada B37-18B.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-17E. Dipakai pada B37-18B, B37-19B. Sumber: NIST FIPS 203 bagian 3.1 &amp; 7.</p>
</details>
<details>
<summary><h3>B. Keluaran enkapsulasi: ciphertext (c) dan kunci bersama (K)</h3></summary>
<p><strong>Catatan:</strong> Berbeda dari enkripsi kunci publik biasa yang menerima pesan m dari pengguna, algoritma Encaps(ek) menghasilkan sendiri rahasia acak, lalu mengeluarkan pasangan (K, c).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan mengapa Encaps tidak menerima pesan bebas dan bagaimana (K, c) dipakai bersama enkripsi simetris (DEM).</p>
<h4>Poin bahasan</h4>
<p>Sintaks Encaps(ek) → (K, c). • Kunci bersama K berpanjang tetap (misalnya 32 byte = 256 bit). • Pola hibrida KEM-DEM.</p>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Encaps(ek) adalah fungsi probabilistik yang mengambil kunci publik ek dan menghasilkan shared secret key K ∈ {0,1}^{256} beserta ciphertext c yang membungkusnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pengirim memanggil (K, c) ← Encaps(ek). 2. Pengirim mengirim hanya ciphertext c melalui saluran publik. 3. Pengirim memakai K (biasanya lewat KDF) untuk mengenkripsi data aplikasi menggunakan AEAD seperti AES-GCM atau ChaCha20-Poly1305.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bob ingin mengirim berkas terenkripsi ke Alice. Bob memanggil (K, c) ← Encaps(ek_Alice), memperoleh K sepanjang 32 byte dan c sepanjang 1088 byte, mengirim c, lalu memakai K untuk AES-256-GCM. Latihan: Apa akibat fatal jika pengirim mengirimkan K bersama c melalui saluran terbuka? Kunci: Penyerang pasif langsung membaca K dan mendekripsi seluruh sesi.</p>
<h4>Batas Cakupan</h4>
<p>Membahas antarmuka enkapsulasi; proses pemulihan di sisi penerima dibahas di B37-18C.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-18A. Dipakai pada B37-18C, B37-18D. Sumber: Shoup (2001) ISO KEM-DEM; NIST FIPS 203 bagian 3.2 &amp; 7.2.</p>
</details>
<details>
<summary><h3>C. Mekanisme dekapsulasi dan pemulihan kunci bersama K</h3></summary>
<p><strong>Catatan:</strong> Penerima menggunakan kunci rahasia dk dan ciphertext yang diterima c untuk memulihkan kunci bersama yang identik: Decaps(dk, c) → K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menelusuri alur Decaps(dk, c) dan memverifikasi syarat kebenaran K_encaps = K_decaps.</p>
<h4>Poin bahasan</h4>
<p>Sintaks Decaps(dk, c) → K'. • Syarat kebenaran fungsional: jika (K, c) ← Encaps(ek), maka Decaps(dk, c) = K dengan probabilitas mendekati 1. • Peran K untuk membentuk kanal aman.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dekapsulasi adalah algoritma deterministik Decaps(dk, c) yang memulihkan kunci bersama K' ∈ {0,1}^{256} dari c menggunakan dk.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Penerima menerima c dari saluran publik. 2. Penerima menjalankan K' ← Decaps(dk, c). 3. Bila c sah dan tidak terjadi galat dekripsi kisi, K' = K sehingga kedua pihak berbagi kunci simetris yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Alice menerima c = 1088 byte dari Bob, memanggil K' ← Decaps(dk_Alice, c), dan memperoleh kunci 256-bit K' yang sama persis dengan K milik Bob. Keduanya kini dapat bertukar pesan AEAD. Latihan: Apakah Decaps memerlukan keacakan baru saat dijalankan? Kunci: Tidak, Decaps bersifat deterministik terhadap pasangan (dk, c).</p>
<h4>Batas Cakupan</h4>
<p>Membahas alur normal dekapsulasi; penanganan ciphertext cacat atau dimanipulasi dibahas di B37-18D.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-18B. Dipakai pada B37-18D, B37-20C. Sumber: NIST FIPS 203 bagian 3.3 &amp; 7.3.</p>
</details>
<details>
<summary><h3>D. Pemeriksaan integritas dan penolakan implisit (FO transform)</h3></summary>
<p><strong>Catatan:</strong> Skema LWE dasar (K-PKE) hanya aman terhadap serangan pasif (IND-CPA); untuk mencapai keamanan aktif IND-CCA2 di dunia nyata, KEM membungkusnya dengan transformasi Fujisaki–Okamoto (FO).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan cara kerja enkripsi ulang (re-encryption) pada transformasi FO dan konsep penolakan implisit (implicit rejection).</p>
<h4>Poin bahasan</h4>
<p>Kelemahan IND-CPA tanpa pemeriksaan ciphertext. • Langkah re-enkripsi deterministik pada Decaps. • Penolakan implisit: mengembalikan kunci pseudorandom dari z dan c alih-alih pesan error eksplisit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam transformasi FO dengan penolakan implisit (seperti di ML-KEM), Decaps mendekripsi pesan m', menjalankan ulang enkripsi K-PKE dengan koin deterministik dari (m', H(ek)), dan membandingkan c' == c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Dekripsi c memakai komponen rahasia PKE untuk mendapat kandidat pesan m'. 2. Hitung ulang (K̄, r') = G(m' || H(ek)) dan enkripsi ulang c' = Enc(ek_PKE, m', r'). 3. Jika c' = c, kembalikan K = K̄ (atau H-turunannya); jika c' ≠ c, kembalikan kunci pseudorandom J(z || c) tanpa membocorkan kegagalan lewat waktu eksekusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika penyerang memodifikasi 1 bit pada c menjadi c_bad, dekripsi menghasilkan m' palsu sehingga enkripsi ulang c' ≠ c_bad; Decaps tetap berjalan dalam waktu konstan dan mengembalikan J(z || c_bad) yang tak berkaitan dengan rahasia apa pun. Latihan: Mengapa Decaps tetap mengembalikan kunci pseudorandom alih-alih melempar exception saat c' ≠ c? Kunci: Untuk mencegah serangan oracle dekripsi dan kebocoran saluran samping (timing side-channel) dalam model IND-CCA2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada antarmuka keamanan FO; analisis kebocoran sisi implementasi dibahas di B37-19E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-18C. Dipakai pada B37-19B, B37-19E. Sumber: Hofheinz, Hövelmanns, &amp; Kiltz (2017) FO transform; NIST FIPS 203 bagian 6 &amp; 7.3.</p>
</details>
<details>
<summary><h3>E. Perbedaan mendasar KEM dan skema tanda tangan digital</h3></summary>
<p><strong>Catatan:</strong> Meski sama-sama memakai kisi modul, KEM (seperti ML-KEM) dan tanda tangan digital (seperti ML-DSA) memecahkan masalah keamanan yang sama sekali berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan fungsi, arah kepemilikan kunci, dan tujuan keamanan antara KEM dan skema tanda tangan digital.</p>
<h4>Poin bahasan</h4>
<p>KEM: kerahasiaan/pertukaran kunci (siapa pun ber-ek mengenkapsulasi untuk pemilik dk). • Signature: autentikasi/integritas (pemilik sk menandatangani, siapa pun ber-pk memverifikasi). • Kesalahan umum mencampuradukkan keduanya.</p>
<h4>Definisi &amp; notasi</h4>
<p>KEM menyediakan kerahasiaan pertukaran kunci (key establishment), sedangkan tanda tangan digital menyediakan autentikasi asal pesan dan nir-sangkal (non-repudiation).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tanyakan kebutuhan protokol: pertukaran kunci rahasia atau bukti keaslian pengirim? 2. Gunakan KEM untuk menyepakati kunci sesi rahasia. 3. Gunakan tanda tangan digital (misalnya FIPS 204 ML-DSA) untuk mengautentikasi kunci ek agar terhindar dari serangan man-in-the-middle.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam TLS 1.3 pasca-kuantum, ML-KEM dipakai pada fase key exchange (menggantikan ECDHE) untuk menyepakati kunci sesi, sementara sertifikat server tetap diverifikasi memakai tanda tangan digital (seperti ML-DSA atau ECDSA). Latihan: Dapatkah ML-KEM saja membuktikan identitas pengirim ciphertext c kepada Alice? Kunci: Tidak, karena siapa pun yang memiliki kunci publik ek dapat memanggil Encaps(ek); autentikasi pengirim memerlukan tanda tangan atau mekanisme autentikasi tambahan.</p>
<h4>Batas Cakupan</h4>
<p>Menutup pengenalan antarmuka KEM sebelum membahas standar resmi ML-KEM di Bab 19.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-18D. Dipakai pada B37-19A, B37-19E. Sumber: NIST FIPS 203 bagian 1; NIST FIPS 204 bagian 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: ML-KEM dan Identitas Standar NIST FIPS 203</h2></summary>
<p><strong>Catatan:</strong> NIST FIPS 203 (terbit dan berlaku efektif 13 Agustus 2024) menetapkan Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM) sebagai standar federal pertukaran kunci pasca-kuantum.</p>
<details>
<summary><h3>A. Penamaan resmi ML-KEM dan akar rancangan CRYSTALS-Kyber</h3></summary>
<p><strong>Catatan:</strong> ML-KEM berakar dari kandidat CRYSTALS-Kyber, namun terdapat penyesuaian spesifikasi antara draf Kyber Round 3 dan teks final FIPS 203.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan penamaan CRYSTALS-Kyber dan ML-KEM serta memahami bahwa keduanya tidak identik 100% pada tingkat bit.</p>
<h4>Poin bahasan</h4>
<p>Akar rancangan CRYSTALS-Kyber. • Perubahan nama menjadi ML-KEM di FIPS 203. • Penyesuaian penting: penambahan domain separation / pengubahan urutan hash pada transformasi FO.</p>
<h4>Definisi &amp; notasi</h4>
<p>ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism) adalah standar final NIST FIPS 203 yang diadaptasi dari skema CRYSTALS-Kyber dengan penyesuaian keamanan dan format antarmuka.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan nama ML-KEM saat merujuk standar resmi FIPS 203. 2. Jangan mengasumsikan ciphertext atau kunci Kyber Round 3 interoperabel langsung dengan ML-KEM FIPS 203.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di FIPS 203, kunci bersama K diturunkan bersama pengacakan dan hash kunci publik H(ek) melalui transformasi FO yang diperketat (dan pengecekan modulus pada ek serta dekapsulasi yang diselaraskan), sehingga implementasi Kyber v3.02 tidak dapat langsung didekapsulasi oleh implementasi ML-KEM FIPS 203. Latihan: Mengapa pustaka produksi modern memisahkan label 'Kyber-768' (draf) dari 'ML-KEM-768' (FIPS 203)? Kunci: Karena penyesuaian spesifikasi FIPS 203 membuat keduanya tidak kompatibel secara kawat (wire-incompatible).</p>
<h4>Batas Cakupan</h4>
<p>Membahas penamaan dan silsilah standar; tanggal resmi dan status dokumen dibahas di B37-19B.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-17E, B37-18E. Dipakai pada B37-19B, B37-19C. Sumber: NIST FIPS 203 (13 Agustus 2024) bagian 1 &amp; Appendix C.</p>
</details>
<details>
<summary><h3>B. Identitas standar NIST FIPS 203 (terbit dan berlaku 13 Agustus 2024)</h3></summary>
<p><strong>Catatan:</strong> Dokumen normatif untuk ML-KEM adalah Federal Information Processing Standards Publication 203 (FIPS 203) yang diterbitkan oleh NIST pada 13 Agustus 2024.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengutip identitas dokumen resmi NIST FIPS 203 dan membedakannya dari draf awal (Draft FIPS 203 Agustus 2023).</p>
<h4>Poin bahasan</h4>
<p>Nomor standar: NIST FIPS 203. • Tanggal terbit dan berlaku: 13 Agustus 2024. • Gelanggang dasar tetap: R_q = ℤ_q[x]/(x^n + 1) dengan n = 256 dan q = 3329.</p>
<h4>Definisi &amp; notasi</h4>
<p>NIST FIPS 203 menetapkan dua konstanta global untuk semua himpunan parameter ML-KEM: derajat polinomial n = 256 dan modulus prima q = 3329 (di mana q - 1 = 3328 = 13 × 256, mendukung NTT).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi bahwa modulus yang dipakai adalah q = 3329 dan derajat n = 256. 2. Periksa tanggal rilis standar final (13 Agustus 2024) agar tidak tertukar dengan draf konsultasi publik. 3. Rujuk bagian normatif (Section 4–7) untuk algoritma resmi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Karena q = 3329 ≡ 1 (mod 256), gelanggang ℤ_{3329}[x]/(x^{256} + 1) memecah menjadi 128 faktor kuadratik sehingga perkalian dapat dipercepat dengan Number Theoretic Transform (NTT) 128-titik. Latihan: Hitung sisa pembagian 3329 oleh 256 dan jelaskan maknanya bagi faktorisasi x^{256} + 1 mod 3329. Kunci: 3329 = 13·256 + 1, sehingga 3329 ≡ 1 (mod 256) dan x^{256} + 1 terfaktor menjadi 128 polinomial berderajat 2 di ℤ_{3329}[x].</p>
<h4>Batas Cakupan</h4>
<p>Membahas identitas standar dan konstanta global; rincian tiga himpunan parameter dibahas di B37-19C.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-19A. Dipakai pada B37-19C, B37-19D. Sumber: NIST FIPS 203 (https://csrc.nist.gov/pubs/fips/203/final), Section 2.4 &amp; Table 2.</p>
</details>
<details>
<summary><h3>C. Tiga himpunan parameter resmi: ML-KEM-512, ML-KEM-768, dan ML-KEM-1024</h3></summary>
<p><strong>Catatan:</strong> FIPS 203 menetapkan tepat tiga himpunan parameter dengan peringkat modul k = 2, 3, dan 4 serta parameter CBD dan kompresi yang terdefinisi eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyebutkan parameter eksak (k, η₁, η₂, d_u, d_v) dan ukuran kunci/ciphertext untuk ML-KEM-512, ML-KEM-768, dan ML-KEM-1024.</p>
<h4>Poin bahasan</h4>
<p>ML-KEM-512 (Kategori 1): k=2, η₁=3, η₂=2, d_u=10, d_v=4. • ML-KEM-768 (Kategori 3): k=3, η₁=2, η₂=2, d_u=10, d_v=4. • ML-KEM-1024 (Kategori 5): k=4, η₁=2, η₂=2, d_u=11, d_v=5.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada setiap himpunan parameter ML-KEM, ukuran kunci publik adalah 384k + 32 byte, ukuran kunci rahasia 768k + 96 byte, ukuran ciphertext 32(d_u·k + d_v) byte, dan kunci bersama 32 byte.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk ML-KEM-512 (k=2): ek = 800 byte, dk = 1632 byte, c = 768 byte. 2. Untuk ML-KEM-768 (k=3): ek = 1184 byte, dk = 2400 byte, c = 1088 byte. 3. Untuk ML-KEM-1024 (k=4): ek = 1568 byte, dk = 3168 byte, c = 1568 byte.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Mari verifikasi rumus ukuran ciphertext ML-KEM-768: 32·(d_u·k + d_v) = 32·(10·3 + 4) = 32·34 = 1088 byte, dan ukuran ek = 384·3 + 32 = 1152 + 32 = 1184 byte. Latihan: Hitung ukuran kunci publik ek dan ciphertext c untuk ML-KEM-1024 (k=4, d_u=11, d_v=5) memakai rumus FIPS 203. Kunci: ek = 384·4 + 32 = 1568 byte; c = 32·(11·4 + 5) = 32·49 = 1568 byte.</p>
<h4>Batas Cakupan</h4>
<p>Menyajikan tabel parameter normatif FIPS 203; perbedaan dokumen standar dan vektor ACVP dibahas di B37-19D.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-17C, B37-19B. Dipakai pada B37-20D, B37-20E, B37-21D. Sumber: NIST FIPS 203 Table 2 &amp; Table 3.</p>
</details>
<details>
<summary><h3>D. Perbedaan spesifikasi normatif FIPS 203 vs vektor uji validasi ACVP</h3></summary>
<p><strong>Catatan:</strong> Teks standar FIPS 203 mendefinisikan algoritma dan syarat keamanan secara normatif, sedangkan Automated Cryptographic Validation Protocol (ACVP) menyediakan vektor uji JSON untuk menguji kesesuaian implementasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan fungsi teks standar FIPS 203 dari metadata dan vektor uji ACVP.</p>
<h4>Poin bahasan</h4>
<p>Teks FIPS 203 sebagai sumber kebenaran definisi algoritma. • Spesifikasi ACVP untuk uji KAT (Known Answer Test) dan validasi modul kriptografis (CMVP). • Bahaya menganggap lulus ACVP berarti bebas bug side-channel.</p>
<h4>Definisi &amp; notasi</h4>
<p>ACVP (Automated Cryptographic Validation Protocol) adalah kerangka pengujian kesesuaian fungsional terhadap vektor uji deterministik (derand-KeyGen, Encaps, Decaps), bukan bukti keamanan fisik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Rujuk FIPS 203 untuk logika matematika, validasi masukan (Section 7.1–7.3), dan syarat keamanan. 2. Gunakan vektor uji ACVP untuk memastikan keluaran byte-demi-byte implementasi Anda cocok dengan spesifikasi. 3. Jangan menyamakan sertifikasi uji fungsional ACVP dengan audit waktu-konstan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Suatu implementasi bisa lolos 100% vektor uji ACVP ML-KEM-768 tetapi masih memiliki cabang kondisional bergantung pada nilai rahasia pada langkah perbandingan ciphertext (c' == c), yang rentan terhadap serangan timing. Latihan: Jika ada perbedaan interpretasi format antara catatan komunitas dan vektor ACVP, dokumen mana yang menjadi rujukan normatif utama? Kunci: Teks resmi standar NIST FIPS 203 (diikuti konfirmasi ralat resmi NIST bila ada).</p>
<h4>Batas Cakupan</h4>
<p>Membahas tata kelola standar dan pengujian; klaim kepatuhan implementasi dibahas di B37-19E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-19B, B37-19C. Dipakai pada B37-19E, B37-21E. Sumber: NIST FIPS 203; NIST ACVP ML-KEM Specification.</p>
</details>
<details>
<summary><h3>E. Batas klaim kepatuhan standar dan keamanan implementasi (side-channel)</h3></summary>
<p><strong>Catatan:</strong> Memilih ML-KEM-768 tidak serta-merta membuat sistem aman di produksi; implementasi tetap wajib memenuhi pemeriksaan validasi kunci dan ketahanan waktu-konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi batas klaim kepatuhan FIPS 203 dan risiko implementasi praktis.</p>
<h4>Poin bahasan</h4>
<p>Pemeriksaan validasi masukan FIPS 203 (encapsulation key check dan decapsulation key check). • Risiko kebocoran timing, power analysis, dan fault injection pada NTT/CBD/FO. • Mengapa klaim keamanan selalu bersyarat pada implementasi bersih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kepatuhan penuh terhadap FIPS 203 mensyaratkan pelaksanaan seluruh pemeriksaan validasi (seperti memastikan setiap koefisien byte-decoded pada ek bernilai &lt; q) serta eksekusi bebas cabang rahasia.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Terapkan Modulus Check (ByteDecode₁₂ menghasilkan koefisien di [0, q-1]) sebelum memakai ek. 2. Terapkan Hash Check H(ek) pada dk sebelum memakai dk. 3. Pastikan perbandingan c' == c dan penolakan implisit dieksekusi dalam waktu konstan (constant-time).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam pengkodean 12-bit pada ek, rentang 12-bit adalah 0 hingga 4095, padahal q = 3329; tanpa Modulus Check, nilai 3329 hingga 4095 akan diterima secara ilegal dan dapat memicu perilaku di luar spesifikasi. Latihan: Sebutkan dua pemeriksaan validasi wajib pada FIPS 203 sebelum Encaps atau Decaps dijalankan. Kunci: Pemeriksaan rentang koefisien (&lt; q) pada encapsulation key ek dan pemeriksaan kecocokan hash H(ek) (serta panjang byte) pada decapsulation key dk.</p>
<h4>Batas Cakupan</h4>
<p>Menutup pembahasan identitas FIPS 203 sebelum menganalisis matematika kebenaran dekripsi di Bab 20.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-18D, B37-19D. Dipakai pada B37-20E, B37-21E. Sumber: NIST FIPS 203 Section 7.1–7.3.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Kebenaran Dekripsi dan Batas Derau</h2></summary>
<p><strong>Catatan:</strong> Berbeda dengan RSA atau ECC yang deterministik sempurna, dekripsi LWE/ML-KEM bekerja dengan cara membulatkan derau; dekripsi berhasil tepat ketika total galat tetap lebih kecil dari ambang q/4.</p>
<details>
<summary><h3>A. Suku galat gabungan dalam dekapsulasi K-PKE</h3></summary>
<p><strong>Catatan:</strong> Saat ciphertext (u, v) didekripsi memakai rahasia s pada K-PKE (inti pembangun ML-KEM), pesan termodulasi (q/2)·m tercemar oleh kombinasi hasil kali beberapa suku rahasia, galat, dan galat kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan ekspresi aljabar suku galat gabungan v - s^T u sebelum pembulatan pesan.</p>
<h4>Poin bahasan</h4>
<p>Bentuk ciphertext K-PKE: u = Compress(A^T r + e₁, d_u) dan v = Compress(t^T r + e₂ + ⌊q/2⌉·m, d_v). • Model galat kompresi c_u dan c_v. • Ekspresi total derau gabungan Δ = e^T r + e₂ + c_v - s^T (e₁ + c_u).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada skema LWE/K-PKE dengan t = A·s + e, selisih dekripsi sebelum pembulatan memenuhi v - s^T u = ⌊q/2⌉·m + Δ, di mana Δ = e^T r + e₂ + c_v - s^T e₁ - s^T c_u.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Substitusikan t = A·s + e ke dalam persamaan v. 2. Kurangkan s^T u sehingga suku utama s^T A^T r = (A s)^T r saling meniadakan. 3. Kumpulkan seluruh suku kecil ke dalam polinomial galat gabungan Δ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada skema skalar mainan (n=1, q=17, ⌊17/2⌉=9) dengan s=1, e=1, r=1, e₁=-1, e₂=1 dan tanpa kompresi (c_u=c_v=0): Δ = e·r + e₂ - s·e₁ = 1·1 + 1 - 1·(-1) = 3. Untuk pesan m=1, v - s·u ≡ 9 + 3 = 12 (mod 17). Latihan: Dengan data yang sama kecuali e₁ = 2, hitung nilai suku galat gabungan Δ. Kunci: Δ = 1·1 + 1 - 1·2 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas penurunan suku galat gabungan; syarat batas atas |Δ_i| agar bit m pulih dibahas di B37-20B.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-16D, B37-18C. Dipakai pada B37-20B, B37-20C. Sumber: Bos dkk. (2018) Kyber; NIST FIPS 203 Section 5.</p>
</details>
<details>
<summary><h3>B. Batas noise yang dibutuhkan (< q/4) agar dekripsi berhasil</h3></summary>
<p><strong>Catatan:</strong> Bit pesan m_i ∈ {0, 1} dikodekan menjadi 0 atau ⌊q/2⌉; pembulatan balik memilih 1 bila nilai terpusat lebih dekat ke q/2 daripada ke 0, yang terjadi tepat ketika |Δ_i| &lt; q/4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan mengapa ambang q/4 menjadi batas ketat keberhasilan dekripsi satu bit pesan.</p>
<h4>Poin bahasan</h4>
<p>Jarak antara pengkodean 0 dan q/2. • Daerah keputusan untuk m=0 adalah (-q/4, q/4) dan untuk m=1 adalah (q/4, 3q/4). • Simetri pembulatan modulo q.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dekripsi bit ke-i pada pesan m berhasil secara pasti apabila wakil terpusat dari koefisien ke-i pada Δ memenuhi |Δ_i| &lt; ⌊q/4⌋ (atau |Δ_i| &lt; q/4 dalam aproksimasi kontinu).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung nilai ⌊q/2⌉ dan ambang batas q/4. 2. Bandingkan nilai absolut koefisien galat |Δ_i| dengan q/4. 3. Jika |Δ_i| ≥ q/4, bit hasil pembulatan terbalik (decryption error).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk q = 3329 pada ML-KEM, ⌊3329/2⌉ = 1665 dan ambang batas q/4 = 832,25. Jika suatu koefisien Δ_i = 510 &lt; 832,25, maka bit m=0 terbaca sebagai 510 (dekat ke 0 → 0) dan bit m=1 terbaca sebagai 1665 + 510 = 2175 (dekat ke 1665 → 1). Jika Δ_i = 900 &gt; 832,25, bit m=0 terbaca 900 (lebih dekat ke 1665 daripada 0, sehingga salah terbaca menjadi 1). Latihan: Untuk modulus q = 97, berapa nilai pengkodean m=1 dan batas atas |Δ_i|? Kunci: ⌊97/2⌉ = 49 (atau 48) dan batas galat &lt; 97/4 = 24,25 (jadi |Δ_i| ≤ 24).</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas deterministik per koefisien; probabilitas pelampauan batas secara stokastik dibahas di B37-20C.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-20A. Dipakai pada B37-20C, B37-20D. Sumber: Regev (2009); NIST FIPS 203 Section 4.2.</p>
</details>
<details>
<summary><h3>C. Pertidaksamaan kebenaran dan probabilitas kegagalan dekripsi (DFR)</h3></summary>
<p><strong>Catatan:</strong> Karena komponen s, e, r, e₁, e₂ bersifat acak (misalnya dari CBD), terdapat peluang sangat kecil bahwa ekor distribusinya melampaui q/4, yang diukur sebagai Decryption Failure Rate (DFR).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memaknai pertidaksamaan kebenaran dan alasan mengapa DFR pada ML-KEM dibuat sangat kecil (≤ 2^{-138}).</p>
<h4>Poin bahasan</h4>
<p>Definisi DFR = Pr[||Δ||_∞ ≥ q/4]. • Union bound atas seluruh n = 256 koefisien. • Hubungan DFR rendah dengan keamanan IND-CCA2 FO (serangan kegagalan dekripsi).</p>
<h4>Definisi &amp; notasi</h4>
<p>Decryption Failure Rate (DFR) adalah probabilitas terjadinya setidaknya satu koefisien j ∈ {0, ..., n-1} dengan |Δ_j| ≥ q/4 pada satu siklus enkapsulasi-dekapsulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung distribusi variansi satu koefisien Δ_j sebagai jumlah variabel acak kecil. 2. Gunakan konvolusi distribusi atau batas ekor (Chernoff/Hoeffding) untuk mencari p₁ = Pr[|Δ_j| ≥ q/4]. 3. Terapkan batas gabungan DFR ≤ n·p₁ (256·p₁).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ML-KEM-768, DFR dihitung sekitar 2^{-164,8} (dan pada ML-KEM-512 sekitar 2^{-138,8}). Angka 2^{-138} jauh lebih kecil daripada 2^{-128}, sehingga penyerang tidak dapat memanen kegagalan dekripsi untuk membocorkan rahasia s dalam model IND-CCA2. Latihan: Jika probabilitas satu koefisien gagal adalah p₁ = 2^{-146} pada n = 256 koefisien, berapa batas atas DFR menurut union bound? Kunci: DFR ≤ 256 · 2^{-146} = 2⁸ · 2^{-146} = 2^{-138}.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan konsep DFR dan union bound; pemisahan contoh mainan dari parameter penuh dibahas di B37-20D.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-20B, B37-18D. Dipakai pada B37-20D, B37-21D. Sumber: Bos dkk. (2018) Section 2.3; NIST FIPS 203 Table 2.</p>
</details>
<details>
<summary><h3>D. Pemisahan contoh mainan deterministik vs parameter penuh ML-KEM</h3></summary>
<p><strong>Catatan:</strong> Contoh perhitungan tangan dengan n kecil (n=2 atau n=4) dan q kecil (q=17 atau q=97) sangat berguna untuk memahami aljabar, namun tidak boleh dipakai untuk menilai DFR atau keamanan ML-KEM.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memisahkan pelajaran aljabar dari contoh mainan terhadap sifat statistik parameter penuh ML-KEM.</p>
<h4>Poin bahasan</h4>
<p>Mengapa contoh mainan memakai batas deterministik ||·||_∞. • Mengapa parameter penuh (n=256, k∈{2,3,4}) bergantung pada penjumlahan banyak suku acak (Teorema Limit Pusat / ekor distribusi). • Kesalahan ekstrapolasi dari n=4 ke n=256.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada contoh mainan berdimensi kecil, batas terburuk ||Δ||_∞ ≤ 2k·n·η² sering melebihi q/4 jika tidak dipilih sangat kecil, sedangkan pada ML-KEM penuh, probabilitas semua k·n suku sejajar secara ekstrem hampir nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gunakan contoh mainan hanya untuk memeriksa aljabar perkalian, pengurangan, dan pembulatan. 2. Jangan menghitung keamanan atau DFR ML-KEM dari batas terburuk deterministik (worst-case triangle inequality). 3. Rujuk hasil konvolusi distribusi eksak untuk n = 256.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ML-KEM-512 (n=256, k=2, η₁=3), batas terburuk mutlak |e^T r|_max bisa mencapai 2·256·3·3 = 4608 &gt; 832,25, yang terkesan 'pasti gagal' jika dihitung secara deterministik! Namun karena e dan r acak simetris berpusat di 0, variansi tiap suku kecil dan peluang mencapai ≥ 832 hanya ~2^{-138,8}. Latihan: Jelaskan mengapa ketidaksamaan segitiga terburuk memberi kesimpulan keliru tentang kebenaran dekripsi ML-KEM. Kunci: Ketidaksamaan segitiga menganggap semua 2·256 suku memiliki tanda yang sama dan nilai maksimum sekaligus, padahal pada CBD nilai acak saling meniadakan dengan probabilitas sangat tinggi.</p>
<h4>Batas Cakupan</h4>
<p>Menghindari salah kaprah analisis derau; verifikasi parameter kompresi dibahas di B37-20E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-20C, B37-19C. Dipakai pada B37-20E, B37-21C. Sumber: Bos dkk. (2018); Peikert (2016).</p>
</details>
<details>
<summary><h3>E. Verifikasi parameter kompresi (d_u, d_v) terhadap teks standar FIPS 203</h3></summary>
<p><strong>Catatan:</strong> Kompresi ciphertext pada ML-KEM membuang bit-bit rendah koefisien polinomial untuk mengecilkan ukuran transmisi, yang secara langsung menyumbang suku galat c_u dan c_v ke dalam Δ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memverifikasi rumus Compress_d(x) dan Decompress_d(y) serta batas galat pembulatan maksimum dari d_u dan d_v.</p>
<h4>Poin bahasan</h4>
<p>Definisi Compress_d(x) = ⌊(2^d / q)·x⌉ mod 2^d. • Definisi Decompress_d(y) = ⌊(q / 2^d)·y⌉. • Batas galat kompresi sekitar q / 2^{d+1}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk parameter kompresi d &lt; ⌈log₂ q⌉, fungsi Compress_d memetakan ℤ_q ke {0, ..., 2^d - 1} dan Decompress_d mengembalikannya ke ℤ_q dengan galat |Decompress_d(Compress_d(x)) - x| ≤ ⌊q / 2^{d+1}⌉.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil d_u dan d_v dari Tabel 2 FIPS 203 (misalnya d_u=10, d_v=4 untuk ML-KEM-512/768; d_u=11, d_v=5 untuk ML-KEM-1024). 2. Hitung batas galat kompresi per koefisien: q / 2^{d+1}. 3. Pastikan d_v cukup besar agar c_v tidak mendominasi ambang q/4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ML-KEM-768 dengan q = 3329 dan d_v = 4, kompresi v memetakan ℤ_{3329} ke 4 bit ({0, ..., 15}), dengan batas galat maksimum |c_v| ≤ ⌊3329 / 2⁵⌉ = ⌊3329 / 32⌉ = 104, yang masih memberi ruang lebar (sisa ~728) untuk suku galat lain agar di bawah 832,25. Latihan: Hitung batas galat maksimum satu koefisien u pada ML-KEM-768 yang memakai d_u = 10 dan q = 3329. Kunci: ⌊3329 / 2¹¹⌉ = ⌊3329 / 2048⌉ ≈ 2 (tepatnya paling banyak 2).</p>
<h4>Batas Cakupan</h4>
<p>Menutup analisis kebenaran dekripsi dan derau sebelum masuk ke bab penutup tentang estimasi keamanan konkret.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-19C, B37-20D. Dipakai pada B37-21A, B37-21D. Sumber: NIST FIPS 203 Section 4.2.1 &amp; Table 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Batas Keamanan, Estimator, dan Pemilihan Parameter</h2></summary>
<p><strong>Catatan:</strong> Penentuan tingkat keamanan konkret (128, 192, atau 256 bit) pada skema berbasis kisi tidak dihitung dari satu rumus tertutup tunggal, melainkan melalui perangkat lunak Lattice Estimator terhadap serangan terbaik.</p>
<details>
<summary><h3>A. Masukan utama Lattice Estimator (n, k, q, distribusi s dan e)</h3></summary>
<p><strong>Catatan:</strong> Untuk memperkirakan biaya serangan terhadap suatu instans LWE atau Module-LWE, analis memasukkan seluruh spesifikasi matematis instans tersebut ke dalam Lattice Estimator (Albrecht dkk.).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi masukan wajib Lattice Estimator untuk mengevaluasi instans ML-KEM atau LWE kustom.</p>
<h4>Poin bahasan</h4>
<p>Dimensi total N = k·n dan modulus q. • Distribusi rahasia χ_s dan distribusi galat χ_e (beserta standar deviasinya). • Jumlah sampel m yang tersedia bagi penyerang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lattice Estimator memodelkan instans Module-LWE sebagai instans LWE berdimensi N = k·n dengan m sampel, rahasia berdistribusi χ_s, dan galat berdistribusi χ_e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Konversikan parameter modul (n, k) menjadi dimensi total N = k·n. 2. Nyatakan distribusi CBD_η melalui variansi σ² = η / 2. 3. Tetapkan jumlah sampel m (pada ML-KEM, m = k·n untuk ek dan m = (k+1)·n untuk ciphertext).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk ML-KEM-768, masukan estimator adalah dimensi N = 3·256 = 768, q = 3329, serta distribusi rahasia dan galat CBD(η=2) yang memiliki variansi σ² = 2/2 = 1 (standar deviasi σ = 1). Latihan: Berapakah dimensi N dan variansi σ² yang dimasukkan ke estimator untuk ML-KEM-512 (k=2, η₁=3)? Kunci: N = 2·256 = 512 dan σ² = 3/2 = 1,5 (untuk kunci rahasia).</p>
<h4>Batas Cakupan</h4>
<p>Membahas parameter masukan estimator; model serangan yang dijalankan oleh estimator dibahas di B37-21B.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-14B, B37-20E. Dipakai pada B37-21B, B37-21C. Sumber: Albrecht, Player, &amp; Scott (2015) / Lattice Estimator; NIST FIPS 203.</p>
</details>
<details>
<summary><h3>B. Model attack utama: primal attack, dual attack, dan algoritma BKZ</h3></summary>
<p><strong>Catatan:</strong> Serangan terbaik yang diketahui terhadap ML-KEM saat ini mereduksi masalah LWE ke masalah vektor pendek kisi melalui algoritma reduksi blok BKZ (Block Korkine–Zolotarev).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan cara kerja primal attack (uSVP) dan dual attack serta arti ukuran blok β pada BKZ.</p>
<h4>Poin bahasan</h4>
<p>Primal attack (menyematkan LWE ke masalah unique-SVP melalui konstruksi Kannan). • Dual attack (mencari vektor pendek di kisi dual untuk membedakan b dengan seragam). • Ukuran blok BKZ β dan kompleksitas waktu Core-SVP.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam serangan BKZ dengan ukuran blok β, algoritma berulang kali memanggil oracle SVP pada sub-kisi berdimensi β; biaya serangan sering diukur dalam model Core-SVP klasik (~2^{0,292β}) atau kuantum (~2^{0,265β}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pada primal attack, cari β terkecil sehingga panjang vektor galat tersemat dapat ditemukan oleh BKZ-β (kondisi σ√β ≲ δ_0^{2β - d - 1} · Vol^{1/d}). 2. Pada dual attack, cari β untuk mendapatkan vektor dual cukup pendek agar keunggulan pembedaan tak terabaikan. 3. Hitung biaya operasi berdasarkan β terendah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika suatu skema memerlukan blok BKZ berukuran β = 440 untuk primal attack, maka estimasi Core-SVP klasik adalah 2^{0,292 · 440} ≈ 2^{128,48} operasi, dan model Core-SVP kuantum (dengan faktor 0,265) memberi 2^{0,265 · 440} ≈ 2^{116,6} operasi (sebelum biaya memori dan overhead polinomial). Latihan: Dalam model Core-SVP klasik 2^{0,292β}, berapa perkiraan ukuran blok β minimum agar biaya menembus 2^{128}? Kunci: β ≥ 128 / 0,292 ≈ 439.</p>
<h4>Batas Cakupan</h4>
<p>Membahas model serangan BKZ utama; status heuristik model biaya dibahas di B37-21C.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-21A. Dipakai pada B37-21C, B37-21D. Sumber: Alkim dkk. (2016) NewHope; Albrecht dkk. (2015); NIST FIPS 203.</p>
</details>
<details>
<summary><h3>C. Jaminan bukti asimtotik vs estimasi kekerasan konkret heuristik</h3></summary>
<p><strong>Catatan:</strong> Tidak ada bukti matematis ketat bahwa 2^{0,292β} adalah batas bawah mutlak; angka bit keamanan konkret selalu bergantung pada asumsi heuristik atas algoritma pemecah SVP terbaik saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memisahkan apa yang dijamin secara teoretis oleh reduksi asimtotik dari apa yang diestimasi secara heuristik untuk ukuran parameter nyata.</p>
<h4>Poin bahasan</h4>
<p>Bukti reduksi: berlaku asimtotik saat n → ∞ untuk syarat parameter teoretis. • Estimasi konkret: memakai asumsi heuristik Gaussian (Gaussian Heuristic) pada BKZ. • Kewaspadaan terhadap perkembangan algoritma dual attack maupun algoritma kuantum baru.</p>
<h4>Definisi &amp; notasi</h4>
<p>Estimasi keamanan konkret mengasumsikan perilaku rata-rata vektor pendek mengikuti Gaussian Heuristic dan mengukur biaya menggunakan model memori/gerbang (Core-SVP, gate-count, atau RAM model) yang dapat bergeser seiring riset baru.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pisahkan dengan tegas: reduksi terburuk-ke-rata-rata memotivasi rancangan, sedangkan estimator konkret menetapkan ukuran angka (n=256, k, q). 2. Perbarui evaluasi bila ada perbaikan konstanta BKZ atau dual sieve. 3. Hindari menyatakan 'terbukti aman 192-bit secara matematis mutlak'.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Antara tahun 2016 dan 2023, beberapa varian dual attack (seperti MATZOV) dan analisis ulang biaya memori menggeser perkiraan bit keamanan beberapa skema sebesar 5–15 bit tanpa mematahkan reduksi asimtotik apa pun; karena itulah ML-KEM mempertahankan margin keamanan di atas batas minimum kategori NIST. Latihan: Mengapa perbaikan algoritma dual attack dapat menurunkan estimasi bit keamanan konkret suatu parameter set meskipun teorema reduksi asimtotiknya tidak berubah? Kunci: Karena teorema reduksi bersifat asimtotik (polinomial dalam n), sedangkan estimasi bit keamanan konkret mengukur konstanta dan eksponen algoritma serangan terbaik untuk ukuran parameter tetap.</p>
<h4>Batas Cakupan</h4>
<p>Menjelaskan batas epistemik estimator; perbandingan Kategori 1, 3, dan 5 dibahas di B37-21D.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-15F, B37-17E, B37-21B. Dipakai pada B37-21D, B37-21E. Sumber: Peikert (2016); NIST Status Report on the Third Round (NISTIR 8413).</p>
</details>
<details>
<summary><h3>D. Trade-off ukuran kunci, lebar pita, dan tingkat keamanan (Kategori 1, 3, 5)</h3></summary>
<p><strong>Catatan:</strong> Pemilihan antara ML-KEM-512, ML-KEM-768, dan ML-KEM-1024 menukar ukuran paket jaringan dan siklus CPU dengan kategori keamanan NIST.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan biaya lebar pita (ek + c) dan tingkat keamanan NIST antara ketiga varian ML-KEM.</p>
<h4>Poin bahasan</h4>
<p>Kategori 1 (ML-KEM-512, setara AES-128): ek+c = 1.568 byte. • Kategori 3 (ML-KEM-768, setara AES-192): ek+c = 2.272 byte (rekomendasi bawaan umum). • Kategori 5 (ML-KEM-1024, setara AES-256): ek+c = 3.136 byte.</p>
<h4>Definisi &amp; notasi</h4>
<p>Total lalu lintas kunci publik dan ciphertext dalam satu jabat tangan KEM adalah |ek| + |c|, yang bertambah sekitar 700–860 byte di setiap kenaikan kategori keamanan ML-KEM.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung total muatan jaringan |ek| + |c| untuk setiap varian. 2. Bandingkan dengan batas MTU jaringan (misalnya ~1500 byte untuk satu paket Ethernet/TCP) dan kebutuhan kebijakan keamanan (Kategori 1 vs 3 vs 5). 3. Pilih ML-KEM-768 sebagai titik keseimbangan standar jika tidak ada mandat Kategori 5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada ML-KEM-512, |ek| + |c| = 800 + 768 = 1.568 byte; pada ML-KEM-768, 1.184 + 1.088 = 2.272 byte; pada ML-KEM-1024, 1.568 + 1.568 = 3.136 byte. Kenaikan dari ML-KEM-512 ke ML-KEM-768 menambah 704 byte di jaringan sambil menaikkan margin keamanan secara signifikan ke Kategori 3. Latihan: Berapa persentase pertambahan total lebar pita |ek| + |c| saat beralih dari ML-KEM-768 ke ML-KEM-1024? Kunci: (3136 - 2272) / 2272 = 864 / 2272 ≈ 38,0%.</p>
<h4>Batas Cakupan</h4>
<p>Membahas pertimbangan pemilihan parameter di sistem; kesalahan klaim produksi yang harus dihindari dirangkum di B37-21E.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-19C, B37-20E, B37-21C. Dipakai pada B37-21E. Sumber: NIST FIPS 203 Section 8 &amp; Table 3.</p>
</details>
<details>
<summary><h3>E. Klaim produksi yang harus dihindari dalam perancangan sistem pasca-kuantum</h3></summary>
<p><strong>Catatan:</strong> Transisi pasca-kuantum sering gagal bukan karena matematika LWE lemah, melainkan karena salah klaim arsitektural, pemakaian ulang kunci sementara, atau pengabaian kerahasiaan keacakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengidentifikasi dan menghindari lima klaim keliru dalam penerapan kriptografi berbasis kisi di produksi.</p>
<h4>Poin bahasan</h4>
<p>Klaim keliru 1: 'Kunci publik kecil berarti aman'. • Klaim keliru 2: 'Tidak perlu keacakan baik (CSPRNG) karena KEM deterministik'. • Klaim keliru 3: 'ML-KEM menggantikan sertifikat tanda tangan'. • Klaim keliru 4: 'Implementasi acuan non-constant-time siap produksi'. • Klaim keliru 5: 'K-PKE mentah aman dipakai langsung tanpa transformasi FO'.</p>
<h4>Definisi &amp; notasi</h4>
<p>Keamanan sistem pasca-kuantum merupakan sifat gabungan dari himpunan parameter FIPS 203 yang sah, pembangkit bilangan acak kriptografis (RBG) berentropi cukup, implementasi waktu-konstan, dan autentikasi kunci publik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Wajibkan RBG yang sesuai (FIPS 203 Section 3.3 mensyaratkan entropi minimal 128/192/256 bit sesuai kategori). 2. Jangan pernah memakai skema K-PKE mentah tanpa pembungkus FO (ML-KEM). 3. Gabungkan ML-KEM dengan autentikasi (tanda tangan digital atau PSK) serta mode hibrida bila masa transisi mensyaratkannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika sebuah perangkat IoT membangkitkan benih acak 32 byte untuk Encaps dari pewaktu lemah yang hanya memiliki 32 bit entropi, penyerang dapat menebak semua 2³² kemungkinan dan memulihkan kunci bersama K tanpa pernah memecahkan Module-LWE berdimensi 768. Latihan: Mengapa K-PKE mentah tidak boleh diekspos langsung sebagai protokol pertukaran kunci jangka panjang tanpa transformasi FO? Kunci: Karena K-PKE mentah hanya aman IND-CPA (rentan terhadap serangan ciphertext terpilih aktif / adaptive chosen-ciphertext attack).</p>
<h4>Batas Cakupan</h4>
<p>Menutup seluruh rangkaian Buku 37 tentang kriptografi pasca-kuantum berbasis kisi dari fondasi Euclidean hingga standar ML-KEM FIPS 203.</p>
<h4>Keterkaitan</h4>
<p>Lanjutan B37-19E, B37-21D. Penutup Buku 37; terhubung ke buku kriptografi tanda tangan berbasis kisi atau algoritma simbolik (Buku 38). Sumber: NIST FIPS 203 Section 3.3 &amp; 8.</p>
</details>
</details>
