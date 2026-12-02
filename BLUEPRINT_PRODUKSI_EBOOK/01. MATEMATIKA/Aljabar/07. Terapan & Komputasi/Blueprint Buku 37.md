<h1>Kriptografi Pasca-Kuantum Berbasis Kisi: SIS, LWE, dan Kandidat Modern</h1>

<h2>Daftar Bab Buku 37</h2>

<details>
<summary><h2>Bab 1: Lattice Euclidean sebagai integer span</h2></summary>
<p><strong>Catatan:</strong> Lattice penuh-rank di R^n adalah himpunan kombinasi integer dari basis vektor yang bebas linear. Batas bab: Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Rujukan: R07-S08, R07-S17.</p>
<details>
<summary><h3>A. Integer coefficients</h3></summary>
<p><strong>Catatan:</strong> B37-01A — Integer coefficients: contoh exact terikat pada B37-01A-EX; fokusnya Lattice penuh-rank di R^n adalah himpunan kombinasi integer dari basis vektor yang bebas linear. Batas kasus: Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Integer coefficients.</p>
<h4>Poin bahasan</h4>
  <p>• Integer coefficients; • besaran yang diperiksa pada data bab: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Integer coefficients adalah subbab yang memeriksa integer coefficients dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Integer coefficients; besaran keluaran yang diamati ialah det_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: B=[[2,1],[0,1]], z=[1, 1]: Bz=[3, 1], |det B|=2, ||Bz||_2^2=10. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean norm. [Bukti lokal terikat teks: B37-01A-EX]. Latihan terhitung: untuk B yang sama pada contoh, ambil z=(2,1); hitung Bz dan norma kuadratnya. Kunci: Bz=(5,1), ||Bz||²=26. Latihan terhitung: untuk B yang sama pada contoh, ambil z=(2,1); hitung Bz dan norma kuadratnya. Kunci: Bz=(5,1), ||Bz||²=26. Besaran kedua yang diperiksa pada bab ini ialah Bz, bernilai [3, 1] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [3, 1].</p>
<h4>Batas Cakupan</h4>
  <p>Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Jangan menganggap kombinasi berkoefisien real sama dengan integer span; koefisien real menghasilkan span real.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B37-01B; bekal khas: Integer coefficients.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Basis matrix B</h3></summary>
<p><strong>Catatan:</strong> B37-01B — Basis matrix B: contoh exact terikat pada B37-01B-EX; fokusnya Lattice penuh-rank di R^n adalah himpunan kombinasi integer dari basis vektor yang bebas linear. Batas kasus: Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Basis matrix B.</p>
<h4>Poin bahasan</h4>
  <p>• Basis matrix B; • keluaran data bab yang ditanyakan: Bz.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji basis matrix B memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Basis matrix B, relasi bab menghasilkan besaran Bz yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, Bz bernilai [3, 1]. Sebagai latihan, hitunglah Bz dari data itu; kunci [3, 1]. Fokusnya ialah Basis matrix B. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[1, 1]: Bz=[3, 1], |det B|=2, ||Bz||_2^2=10. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Terakhir, hitung pula norm_squared dari data bab; hasilnya 10 dan berfungsi sebagai kunci pembeda subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Basis matrix B; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-01A; Pemakai: B37-01C; bekal: Basis matrix B. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Titik lattice</h3></summary>
<p><strong>Catatan:</strong> B37-01C — Titik lattice: contoh exact terikat pada B37-01C-EX; fokusnya Lattice penuh-rank di R^n adalah himpunan kombinasi integer dari basis vektor yang bebas linear. Batas kasus: Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Titik lattice.</p>
<h4>Poin bahasan</h4>
  <p>• Titik lattice; • besaran terhitung yang diamati: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah titik lattice; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Titik lattice; besaran keluaran yang diamati ialah det_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran det_B pada data bab adalah 2. Hitung sebagai latihan dan cocokkan dengan kunci 2; subbab ini membacanya dari sudut Titik lattice. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[1, 1]: Bz=[3, 1], |det B|=2, ||Bz||_2^2=10. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Titik lattice; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-01B; Pemakai: B37-01D; bekal: Titik lattice. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Pembedaan span real</h3></summary>
<p><strong>Catatan:</strong> B37-01D — Pembedaan span real: contoh exact terikat pada B37-01D-EX; fokusnya Lattice penuh-rank di R^n adalah himpunan kombinasi integer dari basis vektor yang bebas linear. Batas kasus: Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pembedaan span real.</p>
<h4>Poin bahasan</h4>
  <p>• Pembedaan span real; • besaran yang diperiksa pada data bab: norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji pembedaan span real memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Pembedaan span real; besaran keluaran yang diamati ialah norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan norm_squared pada data contoh bab. Kunci: 10. Penekanannya terletak pada Pembedaan span real, bukan pada penggantian data. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[1, 1]: Bz=[3, 1], |det B|=2, ||Bz||_2^2=10. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Pembedaan span real.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-01C; Pemakai: B37-01E; bekal: Pembedaan span real. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Contoh Z^2</h3></summary>
<p><strong>Catatan:</strong> B37-01E — Contoh Z^2: contoh exact terikat pada B37-01E-EX; fokusnya Lattice penuh-rank di R^n adalah himpunan kombinasi integer dari basis vektor yang bebas linear. Batas kasus: Objek ini memakai integer span dan norm Euclidean; bukan lattice terurut Buku 33. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Contoh Z^2.</p>
<h4>Poin bahasan</h4>
  <p>• Contoh Z^2; • besaran yang diperiksa pada data bab: z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji contoh Z^2 memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Contoh Z^2, relasi bab diamati keluarannya melalui z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: z. Pada contoh bab nilainya [1, 1] — hitunglah sebagai latihan, kunci [1, 1]. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[1, 1]: Bz=[3, 1], |det B|=2, ||Bz||_2^2=10. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Pertanyaan khas penutup subbab ini menyangkut det_B, terhitung 2 pada data bab — kunci: 2.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Contoh Z^2; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-01D; Pemakai: B37-02A; bekal: Contoh Z^2. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Basis dan representasi lattice</h2></summary>
<p><strong>Catatan:</strong> Basis berbeda dapat menghasilkan lattice yang sama bila perubahan basisnya unimodular pada basis integer. Batas bab: Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Rujukan: R07-S08, R07-S14, R07-S17.</p>
<details>
<summary><h3>A. Kolom basis</h3></summary>
<p><strong>Catatan:</strong> B37-02A — Kolom basis: contoh exact terikat pada B37-02A-EX; fokusnya Basis berbeda dapat menghasilkan lattice yang sama bila perubahan basisnya unimodular pada basis integer. Batas kasus: Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Rujukan: R07-S08, R07-S14, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kolom basis.</p>
<h4>Poin bahasan</h4>
  <p>• Kolom basis; • besaran yang diperiksa pada data bab: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kolom basis adalah subbab yang memeriksa kolom basis dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Kolom basis; besaran keluaran yang diamati ialah det_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Soal pembuka bab "Basis dan representasi lattice": pada data terhitung bab ini diketahui z=[2, 1]. Tentukan norm_squared. Jawaban: 26. Soal ini menjadi pintu masuk Kolom basis dan data lengkapnya dikerjakan pada subbab-subbab berikutnya.</p>
<h4>Batas Cakupan</h4>
  <p>Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Jangan menyimpulkan Determinant bukan ±1 pada perubahan integer umum dapat mengubah sublattice. (S1 , S2 , S3 )</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-01E; Pemakai: B37-02B; bekal khas: Kolom basis.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Koordinat integer</h3></summary>
<p><strong>Catatan:</strong> B37-02B — Koordinat integer: contoh exact terikat pada B37-02B-EX; fokusnya Basis berbeda dapat menghasilkan lattice yang sama bila perubahan basisnya unimodular pada basis integer. Batas kasus: Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Rujukan: R07-S08, R07-S14, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Koordinat integer.</p>
<h4>Poin bahasan</h4>
  <p>• Koordinat integer; • pada data bab, yang diperiksa ialah Bz.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Koordinat integer adalah subbab yang memeriksa koordinat integer dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Koordinat integer; besaran keluaran yang diamati ialah Bz.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui Bz, yang bernilai [5, 1]; latihan meminta pembaca memverifikasi angka itu dari data, kunci [5, 1]. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[2, 1]: Bz=[5, 1], |det B|=2, ||Bz||_2^2=26. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Satu hal lagi yang hanya ditanyakan di sini: nilai det_B pada data bab, yaitu 2 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Koordinat integer: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-02A; Pemakai: B37-02C; bekal: Koordinat integer. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Transformasi unimodular</h3></summary>
<p><strong>Catatan:</strong> B37-02C — Transformasi unimodular: contoh exact terikat pada B37-02C-EX; fokusnya Basis berbeda dapat menghasilkan lattice yang sama bila perubahan basisnya unimodular pada basis integer. Batas kasus: Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Rujukan: R07-S08, R07-S14, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Transformasi unimodular.</p>
<h4>Poin bahasan</h4>
  <p>• Transformasi unimodular; • besaran yang diperiksa pada data bab: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: transformasi unimodular, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: det_B, dalam rangka Transformasi unimodular.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, det_B bernilai 2. Sebagai latihan, hitunglah det_B dari data itu; kunci 2. Fokusnya ialah Transformasi unimodular. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[2, 1]: Bz=[5, 1], |det B|=2, ||Bz||_2^2=26. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Transformasi unimodular.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-02B; Pemakai: B37-02D; bekal: Transformasi unimodular. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Determinant ±1</h3></summary>
<p><strong>Catatan:</strong> B37-02D — Determinant ±1: contoh exact terikat pada B37-02D-EX; fokusnya Basis berbeda dapat menghasilkan lattice yang sama bila perubahan basisnya unimodular pada basis integer. Batas kasus: Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Rujukan: R07-S08, R07-S14, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Determinant ±1.</p>
<h4>Poin bahasan</h4>
  <p>• Determinant ±1; • pada data bab, yang diperiksa ialah norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah determinant ±1; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Determinant ±1, relasi bab diamati keluarannya melalui norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran norm_squared pada data bab adalah 26. Hitung sebagai latihan dan cocokkan dengan kunci 26; subbab ini membacanya dari sudut Determinant ±1. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[2, 1]: Bz=[5, 1], |det B|=2, ||Bz||_2^2=26. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Determinant ±1 dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-02C; Pemakai: B37-02E; bekal: Determinant ±1. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Basis buruk dan baik</h3></summary>
<p><strong>Catatan:</strong> B37-02E — Basis buruk dan baik: contoh exact terikat pada B37-02E-EX; fokusnya Basis berbeda dapat menghasilkan lattice yang sama bila perubahan basisnya unimodular pada basis integer. Batas kasus: Kesamaan lattice memerlukan transformasi integer invertible, bukan sembarang matriks invertible real. Rujukan: R07-S08, R07-S14, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Basis buruk dan baik.</p>
<h4>Poin bahasan</h4>
  <p>• Basis buruk dan baik; • pada data bab, yang diperiksa ialah z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: basis buruk dan baik, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Basis buruk dan baik, relasi bab diamati keluarannya melalui z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan z pada data contoh bab. Kunci: [2, 1]. Penekanannya terletak pada Basis buruk dan baik, bukan pada penggantian data. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[2, 1]: Bz=[5, 1], |det B|=2, ||Bz||_2^2=26. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Pembaca juga diminta memeriksa norm_squared; pada data bab hasilnya 26, dan angka itu menjadi kunci kedua subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Basis buruk dan baik: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-02D; Pemakai: B37-03A; bekal: Basis buruk dan baik. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Rank, determinant, dan covolume</h2></summary>
<p><strong>Catatan:</strong> Untuk basis persegi full-rank, nilai absolut determinant mengukur covolume fundamental parallelepiped lattice. Batas bab: Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Rujukan: R07-S08, R07-S17.</p>
<details>
<summary><h3>A. Rank basis</h3></summary>
<p><strong>Catatan:</strong> B37-03A — Rank basis: contoh exact terikat pada B37-03A-EX; fokusnya Untuk basis persegi full-rank, nilai absolut determinant mengukur covolume fundamental parallelepiped lattice. Batas kasus: Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Rank basis.</p>
<h4>Poin bahasan</h4>
  <p>• Rank basis; • besaran yang diperiksa pada data bab: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Rank basis adalah subbab yang memeriksa rank basis dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Rank basis; besaran keluaran yang diamati ialah det_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Soal pembuka bab "Rank, determinant, dan covolume": pada data terhitung bab ini diketahui z=[3, 1]. Tentukan norm_squared. Jawaban: 50. Soal ini menjadi pintu masuk Rank basis dan data lengkapnya dikerjakan pada subbab-subbab berikutnya.</p>
<h4>Batas Cakupan</h4>
  <p>Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Jangan menyimpulkan Volume satu cell tidak menyatakan panjang shortest vector secara sendiri.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-02E; Pemakai: B37-03B; bekal khas: Rank basis.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Fundamental parallelepiped</h3></summary>
<p><strong>Catatan:</strong> B37-03B — Fundamental parallelepiped: contoh exact terikat pada B37-03B-EX; fokusnya Untuk basis persegi full-rank, nilai absolut determinant mengukur covolume fundamental parallelepiped lattice. Batas kasus: Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Fundamental parallelepiped.</p>
<h4>Poin bahasan</h4>
  <p>• Fundamental parallelepiped; • pada data bab, yang diperiksa ialah Bz.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: fundamental parallelepiped, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: Bz, dalam rangka Fundamental parallelepiped.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui Bz=[7, 1]. Latihan: peroleh kembali Bz dari data. Kunci: [7, 1]. Yang dibedakan di sini adalah Fundamental parallelepiped. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[3, 1]: Bz=[7, 1], |det B|=2, ||Bz||_2^2=50. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Fundamental parallelepiped: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-03A; Pemakai: B37-03C; bekal: Fundamental parallelepiped. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Nilai determinant</h3></summary>
<p><strong>Catatan:</strong> B37-03C — Nilai determinant: contoh exact terikat pada B37-03C-EX; fokusnya Untuk basis persegi full-rank, nilai absolut determinant mengukur covolume fundamental parallelepiped lattice. Batas kasus: Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Nilai determinant.</p>
<h4>Poin bahasan</h4>
  <p>• Nilai determinant; • keluaran data bab yang ditanyakan: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini nilai determinant diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Nilai determinant dan mengamati det_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui det_B, yang bernilai 2; latihan meminta pembaca memverifikasi angka itu dari data, kunci 2. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[3, 1]: Bz=[7, 1], |det B|=2, ||Bz||_2^2=50. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Sebagai pembeda dari subbab pasangannya, subbab ini menanyakan norm_squared yang bernilai 50 pada data bab (kunci: 50). Satu hal lagi yang hanya ditanyakan di sini: kuadrat dari det_B pada data bab, yaitu 2²=4 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Nilai determinant.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-03B; Pemakai: B37-03D; bekal: Nilai determinant. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Invariansi basis</h3></summary>
<p><strong>Catatan:</strong> B37-03D — Invariansi basis: contoh exact terikat pada B37-03D-EX; fokusnya Untuk basis persegi full-rank, nilai absolut determinant mengukur covolume fundamental parallelepiped lattice. Batas kasus: Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Invariansi basis.</p>
<h4>Poin bahasan</h4>
  <p>• Invariansi basis; • keluaran data bab yang ditanyakan: norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini invariansi basis diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Invariansi basis, relasi bab diamati keluarannya melalui norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, norm_squared bernilai 50. Sebagai latihan, hitunglah norm_squared dari data itu; kunci 50. Fokusnya ialah Invariansi basis. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[3, 1]: Bz=[7, 1], |det B|=2, ||Bz||_2^2=50. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Ciri latihan subbab ini terletak pada det_B: data bab memberi 2; kunci yang dicocokkan ialah 2. Pembeda latihan subbab ini: dua kali norm_squared pada data bab, terhitung 2×50=100 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Invariansi basis.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-03C; Pemakai: B37-03E; bekal: Invariansi basis. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Beda volume dan shortest vector</h3></summary>
<p><strong>Catatan:</strong> B37-03E — Beda volume dan shortest vector: contoh exact terikat pada B37-03E-EX; fokusnya Untuk basis persegi full-rank, nilai absolut determinant mengukur covolume fundamental parallelepiped lattice. Batas kasus: Interpretasi ini memerlukan basis full-rank pada ruang yang dinyatakan. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Beda volume dan shortest vector.</p>
<h4>Poin bahasan</h4>
  <p>• Beda volume dan shortest vector; • besaran terhitung yang diamati: z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji beda volume dan shortest vector memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Beda volume dan shortest vector, relasi bab diamati keluarannya melalui z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran z pada data bab adalah [3, 1]. Hitung sebagai latihan dan cocokkan dengan kunci [3, 1]; subbab ini membacanya dari sudut Beda volume dan shortest vector. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[3, 1]: Bz=[7, 1], |det B|=2, ||Bz||_2^2=50. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Beda volume dan shortest vector dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-03D; Pemakai: B37-04A; bekal: Beda volume dan shortest vector. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Norm dan vektor pendek</h2></summary>
<p><strong>Catatan:</strong> Norm mengukur panjang vektor; SIS menyatakan batas norm secara eksplisit agar solusi nol atau q-vector trivial tidak disamakan dengan witness bermakna. Batas bab: Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Rujukan: R07-S08, R07-S17.</p>
<details>
<summary><h3>A. Norm Euclidean</h3></summary>
<p><strong>Catatan:</strong> B37-04A — Norm Euclidean: contoh exact terikat pada B37-04A-EX; fokusnya Norm mengukur panjang vektor; SIS menyatakan batas norm secara eksplisit agar solusi nol atau q-vector trivial tidak disamakan dengan witness bermakna. Batas kasus: Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Norm Euclidean.</p>
<h4>Poin bahasan</h4>
  <p>• Norm Euclidean; • besaran yang diperiksa pada data bab: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Norm Euclidean adalah subbab yang memeriksa norm Euclidean dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Norm Euclidean; besaran keluaran yang diamati ialah det_B.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Soal pembuka bab "Norm dan vektor pendek": pada data terhitung bab ini diketahui z=[4, 1]. Tentukan norm_squared. Jawaban: 82. Soal ini menjadi pintu masuk Norm Euclidean dan data lengkapnya dikerjakan pada subbab-subbab berikutnya.</p>
<h4>Batas Cakupan</h4>
  <p>Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Jangan menyimpulkan Menghilangkan syarat nonzero atau bound β mengubah problem SIS.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-03E; Pemakai: B37-04B; bekal khas: Norm Euclidean.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Norm infinity</h3></summary>
<p><strong>Catatan:</strong> B37-04B — Norm infinity: contoh exact terikat pada B37-04B-EX; fokusnya Norm mengukur panjang vektor; SIS menyatakan batas norm secara eksplisit agar solusi nol atau q-vector trivial tidak disamakan dengan witness bermakna. Batas kasus: Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Norm infinity.</p>
<h4>Poin bahasan</h4>
  <p>• Norm infinity; • besaran yang diperiksa pada data bab: Bz.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini norm infinity diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Norm infinity dan mengamati Bz.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: Bz=[9, 1], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan Bz sendiri, dengan perhatian khusus pada Norm infinity. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[4, 1]: Bz=[9, 1], |det B|=2, ||Bz||_2^2=82. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Tidak ditanyakan di tempat lain dalam pasangan ini: det_B pada data bab, yang nilainya 2 (kunci 2).</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Norm infinity; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-04A; Pemakai: B37-04C; bekal: Norm infinity. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Bound β</h3></summary>
<p><strong>Catatan:</strong> B37-04C — Bound β: contoh exact terikat pada B37-04C-EX; fokusnya Norm mengukur panjang vektor; SIS menyatakan batas norm secara eksplisit agar solusi nol atau q-vector trivial tidak disamakan dengan witness bermakna. Batas kasus: Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Bound β.</p>
<h4>Poin bahasan</h4>
  <p>• Bound β; • keluaran data bab yang ditanyakan: det_B.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Bound β adalah subbab yang memeriksa bound β dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: det_B, dalam rangka Bound β.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui det_B=2. Latihan: peroleh kembali det_B dari data. Kunci: 2. Yang dibedakan di sini adalah Bound β. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[4, 1]: Bz=[9, 1], |det B|=2, ||Bz||_2^2=82. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Bound β; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-04B; Pemakai: B37-04D; bekal: Bound β. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Nonzero witness</h3></summary>
<p><strong>Catatan:</strong> B37-04D — Nonzero witness: contoh exact terikat pada B37-04D-EX; fokusnya Norm mengukur panjang vektor; SIS menyatakan batas norm secara eksplisit agar solusi nol atau q-vector trivial tidak disamakan dengan witness bermakna. Batas kasus: Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Nonzero witness.</p>
<h4>Poin bahasan</h4>
  <p>• Nonzero witness; • besaran yang diperiksa pada data bab: norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini nonzero witness diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: norm_squared, dalam rangka Nonzero witness.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui norm_squared, yang bernilai 82; latihan meminta pembaca memverifikasi angka itu dari data, kunci 82. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[4, 1]: Bz=[9, 1], |det B|=2, ||Bz||_2^2=82. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean. Terakhir, hitung pula det_B dari data bab; hasilnya 2 dan berfungsi sebagai kunci pembeda subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Nonzero witness: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-04C; Pemakai: B37-04E; bekal: Nonzero witness. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Perbandingan norm pada contoh</h3></summary>
<p><strong>Catatan:</strong> B37-04E — Perbandingan norm pada contoh: contoh exact terikat pada B37-04E-EX; fokusnya Norm mengukur panjang vektor; SIS menyatakan batas norm secara eksplisit agar solusi nol atau q-vector trivial tidak disamakan dengan witness bermakna. Batas kasus: Syarat β, nonzero dan pilihan norm adalah bagian definisi problem. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Perbandingan norm pada contoh.</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan norm pada contoh; • besaran terhitung yang diamati: z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Perbandingan norm pada contoh adalah subbab yang memeriksa perbandingan norm pada contoh dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Perbandingan norm pada contoh; besaran keluaran yang diamati ialah z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, z bernilai [4, 1]. Sebagai latihan, hitunglah z dari data itu; kunci [4, 1]. Fokusnya ialah Perbandingan norm pada contoh. Data bab yang dirujuk: Contoh: B=[[2,1],[0,1]], z=[4, 1]: Bz=[9, 1], |det B|=2, ||Bz||_2^2=82. Pemeriksaan eksak: Integer matrix multiplication, determinant and squared Euclidean.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Perbandingan norm pada contoh dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-04D; Pemakai: B37-05A; bekal: Perbandingan norm pada contoh. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: SVP dan CVP sebagai problem geometri</h2></summary>
<p><strong>Catatan:</strong> SVP mencari vektor lattice nonzero terpendek; CVP mencari titik lattice terdekat terhadap target yang diberikan. Batas bab: Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Rujukan: R07-S08, R07-S17.</p>
<details>
<summary><h3>A. Short vector nonzero</h3></summary>
<p><strong>Catatan:</strong> B37-05A — Short vector nonzero: contoh exact terikat pada B37-05A-EX; fokusnya SVP mencari vektor lattice nonzero terpendek; CVP mencari titik lattice terdekat terhadap target yang diberikan. Batas kasus: Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Short vector nonzero.</p>
<h4>Poin bahasan</h4>
  <p>• Short vector nonzero; • besaran yang diperiksa pada data bab: svp_min_norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Short vector nonzero adalah subbab yang memeriksa short vector nonzero dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Short vector nonzero; besaran keluaran yang diamati ialah svp_min_norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For L=&lt; (2,0),(1,1) &gt; and target [1, 0], the bounded exact search finds shortest norm²=2 and CVP distance²=1 with nearest points [[0, 0], [1, -1], [1, 1], [2, 0]]. Pemeriksaan eksak: Enumerate integer coordinates in the displayed finite search box; this is a toy search, not a general SVP/CVP algorithm. [Bukti lokal terikat teks: B37-05A-EX]. Latihan: pada data contoh di atas, tentukan nilai svp_min_norm_squared. Kunci: 2. Besaran kedua yang diperiksa pada bab ini ialah svp_min_norm_squared, bernilai 2 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 2.</p>
<h4>Batas Cakupan</h4>
  <p>Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Jangan menyimpulkan Mencari titik terdekat ke target tidak identik dengan mencari shortest vector.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-04E; Pemakai: B37-05B; bekal khas: Short vector nonzero.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Target CVP</h3></summary>
<p><strong>Catatan:</strong> B37-05B — Target CVP: contoh exact terikat pada B37-05B-EX; fokusnya SVP mencari vektor lattice nonzero terpendek; CVP mencari titik lattice terdekat terhadap target yang diberikan. Batas kasus: Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Target CVP.</p>
<h4>Poin bahasan</h4>
  <p>• Target CVP; • besaran terhitung yang diamati: svp_min_norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji target CVP memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Target CVP, relasi bab menghasilkan besaran svp_min_norm_squared yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, svp_min_norm_squared terhitung 2. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Target CVP. Data bab yang dirujuk: Contoh: For L=&lt; (2,0),(1,1) &gt; and target [1, 0], the bounded exact search finds shortest norm²=2 and CVP.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Target CVP dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-05A; Pemakai: B37-05C; bekal: Target CVP. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Objective SVP</h3></summary>
<p><strong>Catatan:</strong> B37-05C — Objective SVP: contoh exact terikat pada B37-05C-EX; fokusnya SVP mencari vektor lattice nonzero terpendek; CVP mencari titik lattice terdekat terhadap target yang diberikan. Batas kasus: Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Objective SVP.</p>
<h4>Poin bahasan</h4>
  <p>• Objective SVP; • keluaran data bab yang ditanyakan: cvp_target.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Objective SVP adalah subbab yang memeriksa objective SVP dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Objective SVP, relasi bab diamati keluarannya melalui cvp_target.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: cvp_target=[1, 0], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan cvp_target sendiri, dengan perhatian khusus pada Objective SVP. Data bab yang dirujuk: Contoh: For L=&lt; (2,0),(1,1) &gt; and target [1, 0], the bounded exact search finds shortest norm²=2 and CVP.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Objective SVP; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-05B; Pemakai: B37-05D; bekal: Objective SVP. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Objective CVP</h3></summary>
<p><strong>Catatan:</strong> B37-05D — Objective CVP: contoh exact terikat pada B37-05D-EX; fokusnya SVP mencari vektor lattice nonzero terpendek; CVP mencari titik lattice terdekat terhadap target yang diberikan. Batas kasus: Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Objective CVP.</p>
<h4>Poin bahasan</h4>
  <p>• Objective CVP; • besaran yang diperiksa pada data bab: cvp_min_distance_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: objective CVP, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Objective CVP dan mengamati cvp_min_distance_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui cvp_min_distance_squared=1. Latihan: peroleh kembali cvp_min_distance_squared dari data. Kunci: 1. Yang dibedakan di sini adalah Objective CVP. Data bab yang dirujuk: Contoh: For L=&lt; (2,0),(1,1) &gt; and target [1, 0], the bounded exact search finds shortest norm²=2 and CVP.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Objective CVP.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-05C; Pemakai: B37-05E; bekal: Objective CVP. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas contoh dimensi kecil</h3></summary>
<p><strong>Catatan:</strong> B37-05E — Batas contoh dimensi kecil: contoh exact terikat pada B37-05E-EX; fokusnya SVP mencari vektor lattice nonzero terpendek; CVP mencari titik lattice terdekat terhadap target yang diberikan. Batas kasus: Definisi problem tidak menyatakan tingkat kesulitan untuk semua dimensi atau parameter. Rujukan: R07-S08, R07-S17.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas contoh dimensi kecil.</p>
<h4>Poin bahasan</h4>
  <p>• Batas contoh dimensi kecil; • besaran yang diperiksa pada data bab: search_box_z.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas contoh dimensi kecil; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas contoh dimensi kecil dan mengamati search_box_z.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui search_box_z, yang bernilai [-4, 4]; latihan meminta pembaca memverifikasi angka itu dari data, kunci [-4, 4]. Data bab yang dirujuk: Contoh: For L=&lt; (2,0),(1,1) &gt; and target [1, 0], the bounded exact search finds shortest norm²=2 and CVP.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Batas contoh dimensi kecil; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-05D; Pemakai: B37-06A; bekal: Batas contoh dimensi kecil. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Lattice q-ary</h2></summary>
<p><strong>Catatan:</strong> Kernel modulo q dan qZ^m menghasilkan keluarga lattice q-ary; representasi integer harus dipisahkan dari kelas residu. Batas bab: Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Rujukan: R07-S07, R07-S08.</p>
<details>
<summary><h3>A. Matriks A modulo q</h3></summary>
<p><strong>Catatan:</strong> B37-06A — Matriks A modulo q: contoh exact terikat pada B37-06A-EX; fokusnya Kernel modulo q dan qZ^m menghasilkan keluarga lattice q-ary; representasi integer harus dipisahkan dari kelas residu. Batas kasus: Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Matriks A modulo q.</p>
<h4>Poin bahasan</h4>
  <p>• Matriks A modulo q; • besaran yang diperiksa pada data bab: A_dot_x_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Matriks A modulo q adalah subbab yang memeriksa matriks A modulo q dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Matriks A modulo q; besaran keluaran yang diamati ialah A_dot_x_mod_q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: q=7, A=[1, 2, 3], x=[1, 1, -1]: Ax mod q=0, ||x||_2^2=3; q e_1 has ||q e_1||_2=7. Pemeriksaan eksak: Exact integer dot product, modular reduction and Euclidean norm calculation; no hardness claim. [Bukti lokal terikat teks: B37-06A-EX]. Latihan: pada data contoh di atas, tentukan nilai A_dot_x_mod_q. Kunci: 0. Besaran kedua yang diperiksa pada bab ini ialah x_nonzero, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Jangan menyimpulkan Solusi congruence adalah kelas residu; witness SIS memerlukan integer lift dengan norm yang memenuhi bound.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-05E; Pemakai: B37-06B; bekal khas: Matriks A modulo q.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Kernel kongruensi</h3></summary>
<p><strong>Catatan:</strong> B37-06B — Kernel kongruensi: contoh exact terikat pada B37-06B-EX; fokusnya Kernel modulo q dan qZ^m menghasilkan keluarga lattice q-ary; representasi integer harus dipisahkan dari kelas residu. Batas kasus: Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Kernel kongruensi.</p>
<h4>Poin bahasan</h4>
  <p>• Kernel kongruensi; • besaran terhitung yang diamati: x_nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kernel kongruensi; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Kernel kongruensi dan mengamati x_nonzero.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai x_nonzero yang sah pada contoh bab: ya. Pembaca menghitungnya sebagai latihan (kunci ya) sambil menelaah Kernel kongruensi. Data bab yang dirujuk: Contoh: q=7, A=[1, 2, 3], x=[1, 1, -1]: Ax mod q=0, ||x||_2^2=3; q e_1 has ||q e_1||_2=7. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Kernel kongruensi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-06A; Pemakai: B37-06C; bekal: Kernel kongruensi. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Integer lift x</h3></summary>
<p><strong>Catatan:</strong> B37-06C — Integer lift x: contoh exact terikat pada B37-06C-EX; fokusnya Kernel modulo q dan qZ^m menghasilkan keluarga lattice q-ary; representasi integer harus dipisahkan dari kelas residu. Batas kasus: Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Integer lift x.</p>
<h4>Poin bahasan</h4>
  <p>• Integer lift x; • pada data bab, yang diperiksa ialah norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah integer lift x; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: norm_squared, dalam rangka Integer lift x.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, norm_squared terhitung 3. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Integer lift x. Data bab yang dirujuk: Contoh: q=7, A=[1, 2, 3], x=[1, 1, -1]: Ax mod q=0, ||x||_2^2=3; q e_1 has ||q e_1||_2=7. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Integer lift x dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-06B; Pemakai: B37-06D; bekal: Integer lift x. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Vektor q e_i</h3></summary>
<p><strong>Catatan:</strong> B37-06D — Vektor q e_i: contoh exact terikat pada B37-06D-EX; fokusnya Kernel modulo q dan qZ^m menghasilkan keluarga lattice q-ary; representasi integer harus dipisahkan dari kelas residu. Batas kasus: Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Vektor q e_i.</p>
<h4>Poin bahasan</h4>
  <p>• Vektor q e_i; • besaran terhitung yang diamati: q_e1_norm.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah vektor q e_i; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Vektor q e_i, relasi bab menghasilkan besaran q_e1_norm yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: q_e1_norm=7, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan q_e1_norm sendiri, dengan perhatian khusus pada Vektor q e_i. Data bab yang dirujuk: Contoh: q=7, A=[1, 2, 3], x=[1, 1, -1]: Ax mod q=0, ||x||_2^2=3; q e_1 has ||q e_1||_2=7. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Vektor q e_i: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-06C; Pemakai: B37-06E; bekal: Vektor q e_i. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Orientasi row dan column</h3></summary>
<p><strong>Catatan:</strong> B37-06E — Orientasi row dan column: contoh exact terikat pada B37-06E-EX; fokusnya Kernel modulo q dan qZ^m menghasilkan keluarga lattice q-ary; representasi integer harus dipisahkan dari kelas residu. Batas kasus: Konvensi dimensi dan row/column orientation harus tertulis untuk setiap A. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Orientasi row dan column.</p>
<h4>Poin bahasan</h4>
  <p>• Orientasi row dan column; • besaran terhitung yang diamati: q_e1_norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini orientasi row dan column diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: q_e1_norm_squared, dalam rangka Orientasi row dan column.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui q_e1_norm_squared=49. Latihan: peroleh kembali q_e1_norm_squared dari data. Kunci: 49. Yang dibedakan di sini adalah Orientasi row dan column. Data bab yang dirujuk: Contoh: q=7, A=[1, 2, 3], x=[1, 1, -1]: Ax mod q=0, ||x||_2^2=3; q e_1 has ||q e_1||_2=7. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Orientasi row dan column; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-06D; Pemakai: B37-07A; bekal: Orientasi row dan column. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Definisi SIS</h2></summary>
<p><strong>Catatan:</strong> SIS meminta x∈Z^m nonzero dengan Ax≡0 mod q dan ||x||≤β pada parameter yang dinyatakan. Batas bab: Hardness reductions untuk SIS [PERLU VERIFIKASI]; definisi dan toy witness bukan bukti hardness. Rujukan: R07-S08.</p>
<details>
<summary><h3>A. Domain matriks A</h3></summary>
<p><strong>Catatan:</strong> B37-07A — Domain matriks A: contoh exact terikat pada B37-07A-EX; fokusnya SIS meminta x∈Z^m nonzero dengan Ax≡0 mod q dan ||x||≤β pada parameter yang dinyatakan. Batas kasus: Hardness reductions untuk SIS [PERLU VERIFIKASI]; definisi dan toy witness bukan bukti hardness. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Domain matriks A.</p>
<h4>Poin bahasan</h4>
  <p>• Domain matriks A; • besaran yang diperiksa pada data bab: A_dot_x_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Domain matriks A adalah subbab yang memeriksa domain matriks A dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Domain matriks A; besaran keluaran yang diamati ialah A_dot_x_mod_q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Data contoh tidak diganti dari Bab 6; yang baru ialah pertanyaan atas A_dot_x_mod_q. Latihan terhitung: tentukan A_dot_x_mod_q. Kunci: 0. Pembahasan diarahkan ke Domain matriks A. Besaran kedua yang diperiksa pada bab ini ialah x_nonzero, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Hardness reductions untuk SIS; definisi dan toy witness bukan bukti hardness. Jangan menyimpulkan Gaussian elimination modulo q tidak otomatis menghasilkan integer witness yang pendek.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-06E; Pemakai: B37-07B; bekal khas: Domain matriks A.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Kongruensi Ax=0</h3></summary>
<p><strong>Catatan:</strong> B37-07B — Kongruensi Ax=0: contoh exact terikat pada B37-07B-EX; fokusnya SIS meminta x∈Z^m nonzero dengan Ax≡0 mod q dan ||x||≤β pada parameter yang dinyatakan. Batas kasus: Hardness reductions untuk SIS [PERLU VERIFIKASI]; definisi dan toy witness bukan bukti hardness. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Kongruensi Ax=0.</p>
<h4>Poin bahasan</h4>
  <p>• Kongruensi Ax=0; • keluaran data bab yang ditanyakan: x_nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini kongruensi Ax=0 diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: x_nonzero, dalam rangka Kongruensi Ax=0.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan x_nonzero senilai ya; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Kongruensi Ax=0. Data bab yang dirujuk: Data contoh tidak diganti dari Bab 6; yang baru ialah pertanyaan atas A_dot_x_mod_q. Latihan terhitung: tentukan A_dot_x_mod_q. Kunci:.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kongruensi Ax=0; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-07A; Pemakai: B37-07C; bekal: Kongruensi Ax=0. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Nonzero x</h3></summary>
<p><strong>Catatan:</strong> B37-07C — Nonzero x: contoh exact terikat pada B37-07C-EX; fokusnya SIS meminta x∈Z^m nonzero dengan Ax≡0 mod q dan ||x||≤β pada parameter yang dinyatakan. Batas kasus: Hardness reductions untuk SIS [PERLU VERIFIKASI]; definisi dan toy witness bukan bukti hardness. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Nonzero x.</p>
<h4>Poin bahasan</h4>
  <p>• Nonzero x; • besaran terhitung yang diamati: norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini nonzero x diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Nonzero x, relasi bab menghasilkan besaran norm_squared yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai norm_squared yang sah pada contoh bab: 3. Pembaca menghitungnya sebagai latihan (kunci 3) sambil menelaah Nonzero x. Data bab yang dirujuk: Data contoh tidak diganti dari Bab 6; yang baru ialah pertanyaan atas A_dot_x_mod_q. Latihan terhitung: tentukan A_dot_x_mod_q. Kunci:.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Nonzero x.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-07B; Pemakai: B37-07D; bekal: Nonzero x. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Norm bound β</h3></summary>
<p><strong>Catatan:</strong> B37-07D — Norm bound β: contoh exact terikat pada B37-07D-EX; fokusnya SIS meminta x∈Z^m nonzero dengan Ax≡0 mod q dan ||x||≤β pada parameter yang dinyatakan. Batas kasus: Hardness reductions untuk SIS [PERLU VERIFIKASI]; definisi dan toy witness bukan bukti hardness. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Norm bound β.</p>
<h4>Poin bahasan</h4>
  <p>• Norm bound β; • pada data bab, yang diperiksa ialah q_e1_norm.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Norm bound β adalah subbab yang memeriksa norm bound β dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: q_e1_norm, dalam rangka Norm bound β.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, q_e1_norm terhitung 7. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Norm bound β. Data bab yang dirujuk: Data contoh tidak diganti dari Bab 6; yang baru ialah pertanyaan atas A_dot_x_mod_q. Latihan terhitung: tentukan A_dot_x_mod_q. Kunci:.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Norm bound β: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-07C; Pemakai: B37-07E; bekal: Norm bound β. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Parameter problem SIS</h3></summary>
<p><strong>Catatan:</strong> B37-07E — Parameter problem SIS: contoh exact terikat pada B37-07E-EX; fokusnya SIS meminta x∈Z^m nonzero dengan Ax≡0 mod q dan ||x||≤β pada parameter yang dinyatakan. Batas kasus: Hardness reductions untuk SIS [PERLU VERIFIKASI]; definisi dan toy witness bukan bukti hardness. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Parameter problem SIS.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter problem SIS; • pada data bab, yang diperiksa ialah q_e1_norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji parameter problem SIS memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Parameter problem SIS, relasi bab diamati keluarannya melalui q_e1_norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: q_e1_norm_squared=49, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan q_e1_norm_squared sendiri, dengan perhatian khusus pada Parameter problem SIS. Data bab yang dirujuk: Data contoh tidak diganti dari Bab 6; yang baru ialah pertanyaan atas A_dot_x_mod_q. Latihan terhitung: tentukan A_dot_x_mod_q. Kunci:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Parameter problem SIS; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-07D; Pemakai: B37-08A; bekal: Parameter problem SIS. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Witness SIS dan sertifikat exact</h2></summary>
<p><strong>Catatan:</strong> Sebuah witness SIS dapat diverifikasi dengan dua cek terpisah: kongruensi dan norm terhadap bound. Batas bab: Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Rujukan: R07-S08.</p>
<details>
<summary><h3>A. Evaluasi residual modulo q</h3></summary>
<p><strong>Catatan:</strong> B37-08A — Evaluasi residual modulo q: contoh exact terikat pada B37-08A-EX; fokusnya Sebuah witness SIS dapat diverifikasi dengan dua cek terpisah: kongruensi dan norm terhadap bound. Batas kasus: Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Evaluasi residual modulo q.</p>
<h4>Poin bahasan</h4>
  <p>• Evaluasi residual modulo q; • besaran yang diperiksa pada data bab: A_dot_x_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Evaluasi residual modulo q adalah subbab yang memeriksa evaluasi residual modulo q dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Evaluasi residual modulo q; besaran keluaran yang diamati ialah A_dot_x_mod_q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Merujuk contoh Bab 6, subbab pertama bab ini menanyakan A_dot_x_mod_q pada data yang sama. Nilai benarnya 0; latihan meminta pembaca menurunkannya, kunci 0, dalam kerangka Evaluasi residual modulo q. Besaran kedua yang diperiksa pada bab ini ialah x_nonzero, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Jangan menyimpulkan Memeriksa Ax=0 saja melewatkan batas norm dan nonzero.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-07E; Pemakai: B37-08B; bekal khas: Evaluasi residual modulo q.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Norm squared exact</h3></summary>
<p><strong>Catatan:</strong> B37-08B — Norm squared exact: contoh exact terikat pada B37-08B-EX; fokusnya Sebuah witness SIS dapat diverifikasi dengan dua cek terpisah: kongruensi dan norm terhadap bound. Batas kasus: Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Norm squared exact.</p>
<h4>Poin bahasan</h4>
  <p>• Norm squared exact; • pada data bab, yang diperiksa ialah x_nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Norm squared exact adalah subbab yang memeriksa norm squared exact dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: x_nonzero, dalam rangka Norm squared exact.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: x_nonzero. Pada contoh bab nilainya ya — hitunglah sebagai latihan, kunci ya. Data bab yang dirujuk: Merujuk contoh Bab 6, subbab pertama bab ini menanyakan A_dot_x_mod_q pada data yang sama. Nilai benarnya 0; latihan.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Norm squared exact: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-08A; Pemakai: B37-08C; bekal: Norm squared exact. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Kriteria nonzero</h3></summary>
<p><strong>Catatan:</strong> B37-08C — Kriteria nonzero: contoh exact terikat pada B37-08C-EX; fokusnya Sebuah witness SIS dapat diverifikasi dengan dua cek terpisah: kongruensi dan norm terhadap bound. Batas kasus: Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Kriteria nonzero.</p>
<h4>Poin bahasan</h4>
  <p>• Kriteria nonzero; • keluaran data bab yang ditanyakan: norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kriteria nonzero; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Kriteria nonzero dan mengamati norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan norm_squared senilai 3; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Kriteria nonzero. Data bab yang dirujuk: Merujuk contoh Bab 6, subbab pertama bab ini menanyakan A_dot_x_mod_q pada data yang sama. Nilai benarnya 0; latihan. Pertanyaan khas penutup subbab ini menyangkut q_e1_norm, terhitung 7 pada data bab — kunci: 7.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kriteria nonzero; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-08B; Pemakai: B37-08D; bekal: Kriteria nonzero. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Bound inclusivity</h3></summary>
<p><strong>Catatan:</strong> B37-08D — Bound inclusivity: contoh exact terikat pada B37-08D-EX; fokusnya Sebuah witness SIS dapat diverifikasi dengan dua cek terpisah: kongruensi dan norm terhadap bound. Batas kasus: Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Bound inclusivity.</p>
<h4>Poin bahasan</h4>
  <p>• Bound inclusivity; • besaran yang diperiksa pada data bab: q_e1_norm.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah bound inclusivity; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Bound inclusivity dan mengamati q_e1_norm.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai q_e1_norm yang sah pada contoh bab: 7. Pembaca menghitungnya sebagai latihan (kunci 7) sambil menelaah Bound inclusivity. Data bab yang dirujuk: Merujuk contoh Bab 6, subbab pertama bab ini menanyakan A_dot_x_mod_q pada data yang sama. Nilai benarnya 0; latihan. Yang membuat latihan subbab ini berbeda ialah kehadiran q_e1_norm_squared bernilai 49 pada data bab (kunci 49).</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Bound inclusivity: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-08C; Pemakai: B37-08E; bekal: Bound inclusivity. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Sertifikat witness</h3></summary>
<p><strong>Catatan:</strong> B37-08E — Sertifikat witness: contoh exact terikat pada B37-08E-EX; fokusnya Sebuah witness SIS dapat diverifikasi dengan dua cek terpisah: kongruensi dan norm terhadap bound. Batas kasus: Satu witness membuktikan instance toy memiliki solusi, bukan klaim rata-rata atau keamanan. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Sertifikat witness.</p>
<h4>Poin bahasan</h4>
  <p>• Sertifikat witness; • pada data bab, yang diperiksa ialah q_e1_norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji sertifikat witness memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Sertifikat witness dan mengamati q_e1_norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, q_e1_norm_squared terhitung 49. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Sertifikat witness. Data bab yang dirujuk: Merujuk contoh Bab 6, subbab pertama bab ini menanyakan A_dot_x_mod_q pada data yang sama. Nilai benarnya 0; latihan.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Sertifikat witness.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-08D; Pemakai: B37-09A; bekal: Sertifikat witness. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Solusi trivial q-vector dan bound</h2></summary>
<p><strong>Catatan:</strong> q e_i selalu memenuhi A(qe_i)≡0 mod q; norm-nya menunjukkan mengapa parameter bound harus mengecualikan solusi trivial. Batas bab: Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Rujukan: R07-S08.</p>
<details>
<summary><h3>A. Vektor basis e_i</h3></summary>
<p><strong>Catatan:</strong> B37-09A — Vektor basis e_i: contoh exact terikat pada B37-09A-EX; fokusnya q e_i selalu memenuhi A(qe_i)≡0 mod q; norm-nya menunjukkan mengapa parameter bound harus mengecualikan solusi trivial. Batas kasus: Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Vektor basis e_i.</p>
<h4>Poin bahasan</h4>
  <p>• Vektor basis e_i; • besaran yang diperiksa pada data bab: A_dot_x_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Vektor basis e_i adalah subbab yang memeriksa vektor basis e_i dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Vektor basis e_i; besaran keluaran yang diamati ialah A_dot_x_mod_q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung bab ini sama dengan yang telah dikerjakan pada Bab 6 subbab pertama; di sini A_dot_x_mod_q adalah besaran yang ditanyakan, bernilai 0. Latihan: turunkan A_dot_x_mod_q dari data itu. Kunci: 0. Fokus bab ini: Vektor basis e_i. Besaran kedua yang diperiksa pada bab ini ialah x_nonzero, bernilai ya pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ya.</p>
<h4>Batas Cakupan</h4>
  <p>Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Jangan menyimpulkan Mengabaikan q-vector dapat salah mengkarakterisasi instance dengan β≥q.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-08E; Pemakai: B37-09B; bekal khas: Vektor basis e_i.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Kongruensi q e_i</h3></summary>
<p><strong>Catatan:</strong> B37-09B — Kongruensi q e_i: contoh exact terikat pada B37-09B-EX; fokusnya q e_i selalu memenuhi A(qe_i)≡0 mod q; norm-nya menunjukkan mengapa parameter bound harus mengecualikan solusi trivial. Batas kasus: Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Kongruensi q e_i.</p>
<h4>Poin bahasan</h4>
  <p>• Kongruensi q e_i; • pada data bab, yang diperiksa ialah x_nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini kongruensi q e_i diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Kongruensi q e_i, relasi bab diamati keluarannya melalui x_nonzero.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan x_nonzero pada data contoh bab. Kunci: ya. Penekanannya terletak pada Kongruensi q e_i, bukan pada penggantian data. Data bab yang dirujuk: Contoh terhitung bab ini sama dengan yang telah dikerjakan pada Bab 6 subbab pertama; di sini A_dot_x_mod_q adalah.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Kongruensi q e_i dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-09A; Pemakai: B37-09C; bekal: Kongruensi q e_i. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Norm q-vector</h3></summary>
<p><strong>Catatan:</strong> B37-09C — Norm q-vector: contoh exact terikat pada B37-09C-EX; fokusnya q e_i selalu memenuhi A(qe_i)≡0 mod q; norm-nya menunjukkan mengapa parameter bound harus mengecualikan solusi trivial. Batas kasus: Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Norm q-vector.</p>
<h4>Poin bahasan</h4>
  <p>• Norm q-vector; • besaran yang diperiksa pada data bab: norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini norm q-vector diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Norm q-vector, relasi bab diamati keluarannya melalui norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: norm_squared. Pada contoh bab nilainya 3 — hitunglah sebagai latihan, kunci 3. Data bab yang dirujuk: Contoh terhitung bab ini sama dengan yang telah dikerjakan pada Bab 6 subbab pertama; di sini A_dot_x_mod_q adalah.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Norm q-vector; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-09B; Pemakai: B37-09D; bekal: Norm q-vector. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Kasus β≥q</h3></summary>
<p><strong>Catatan:</strong> B37-09D — Kasus β≥q: contoh exact terikat pada B37-09D-EX; fokusnya q e_i selalu memenuhi A(qe_i)≡0 mod q; norm-nya menunjukkan mengapa parameter bound harus mengecualikan solusi trivial. Batas kasus: Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Kasus β≥q.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus β≥q; • besaran terhitung yang diamati: q_e1_norm.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: kasus β≥q, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Kasus β≥q; besaran keluaran yang diamati ialah q_e1_norm.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan q_e1_norm senilai 7; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Kasus β≥q. Data bab yang dirujuk: Contoh terhitung bab ini sama dengan yang telah dikerjakan pada Bab 6 subbab pertama; di sini A_dot_x_mod_q adalah.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kasus β≥q; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-09C; Pemakai: B37-09E; bekal: Kasus β≥q. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Arti bound yang ketat</h3></summary>
<p><strong>Catatan:</strong> B37-09E — Arti bound yang ketat: contoh exact terikat pada B37-09E-EX; fokusnya q e_i selalu memenuhi A(qe_i)≡0 mod q; norm-nya menunjukkan mengapa parameter bound harus mengecualikan solusi trivial. Batas kasus: Pernyataan memberi upper-bound witness, bukan estimasi hardness untuk semua β. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Arti bound yang ketat.</p>
<h4>Poin bahasan</h4>
  <p>• Arti bound yang ketat; • besaran terhitung yang diamati: q_e1_norm_squared.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji arti bound yang ketat memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Arti bound yang ketat; besaran keluaran yang diamati ialah q_e1_norm_squared.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai q_e1_norm_squared yang sah pada contoh bab: 49. Pembaca menghitungnya sebagai latihan (kunci 49) sambil menelaah Arti bound yang ketat. Data bab yang dirujuk: Contoh terhitung bab ini sama dengan yang telah dikerjakan pada Bab 6 subbab pertama; di sini A_dot_x_mod_q adalah.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Arti bound yang ketat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-09D; Pemakai: B37-10A; bekal: Arti bound yang ketat. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Model Learning With Errors</h2></summary>
<p><strong>Catatan:</strong> Sampel LWE berbentuk b_i=⟨a_i,s⟩+e_i mod q dengan secret s, vector a_i dan error dari distribusi yang ditetapkan. Batas bab: Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Rujukan: R07-S07.</p>
<details>
<summary><h3>A. Public sample a_i</h3></summary>
<p><strong>Catatan:</strong> B37-10A — Public sample a_i: contoh exact terikat pada B37-10A-EX; fokusnya Sampel LWE berbentuk b_i=⟨a_i,s⟩+e_i mod q dengan secret s, vector a_i dan error dari distribusi yang ditetapkan. Batas kasus: Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Public sample a_i.</p>
<h4>Poin bahasan</h4>
  <p>• Public sample a_i; • besaran yang diperiksa pada data bab: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Public sample a_i adalah subbab yang memeriksa public sample a_i dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Public sample a_i; besaran keluaran yang diamati ialah q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: q=17, A=[[1,2],[4,1],[2,3]], s=[3, 5], e=[1, -1, 0]: b=As+e mod q=[14, 16, 4]. Pemeriksaan eksak: Exact integer matrix-vector product, error addition and coordinatewise modular reduction; fixed toy input, not a sampler. [Bukti lokal terikat teks: B37-10A-EX]. Latihan: pada data contoh di atas, tentukan nilai q. Kunci: 17. Besaran kedua yang diperiksa pada bab ini ialah secret, bernilai [3, 5] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [3, 5].</p>
<h4>Batas Cakupan</h4>
  <p>Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Jangan menyamakan LWE dengan sistem tanpa error.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-09E; Pemakai: B37-10B; bekal khas: Public sample a_i.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Secret vector s</h3></summary>
<p><strong>Catatan:</strong> B37-10B — Secret vector s: contoh exact terikat pada B37-10B-EX; fokusnya Sampel LWE berbentuk b_i=⟨a_i,s⟩+e_i mod q dengan secret s, vector a_i dan error dari distribusi yang ditetapkan. Batas kasus: Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Secret vector s.</p>
<h4>Poin bahasan</h4>
  <p>• Secret vector s; • besaran yang diperiksa pada data bab: secret.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: secret vector s, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Secret vector s dan mengamati secret.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran secret pada data bab adalah [3, 5]. Hitung sebagai latihan dan cocokkan dengan kunci [3, 5]; subbab ini membacanya dari sudut Secret vector s. Data bab yang dirujuk: Contoh: q=17, A=[[1,2],[4,1],[2,3]], s=[3, 5], e=[1, -1, 0]: b=As+e mod q=[14, 16, 4]. Pemeriksaan eksak: Exact integer matrix-vector.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Secret vector s: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-10A; Pemakai: B37-10C; bekal: Secret vector s. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Error e_i</h3></summary>
<p><strong>Catatan:</strong> B37-10C — Error e_i: contoh exact terikat pada B37-10C-EX; fokusnya Sampel LWE berbentuk b_i=⟨a_i,s⟩+e_i mod q dengan secret s, vector a_i dan error dari distribusi yang ditetapkan. Batas kasus: Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Error e_i.</p>
<h4>Poin bahasan</h4>
  <p>• Error e_i; • pada data bab, yang diperiksa ialah error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: error e_i, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Error e_i, relasi bab diamati keluarannya melalui error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan error pada data contoh bab. Kunci: [1, -1, 0]. Penekanannya terletak pada Error e_i, bukan pada penggantian data. Data bab yang dirujuk: Contoh: q=17, A=[[1,2],[4,1],[2,3]], s=[3, 5], e=[1, -1, 0]: b=As+e mod q=[14, 16, 4]. Pemeriksaan eksak: Exact integer matrix-vector. Yang membuat latihan subbab ini berbeda ialah kehadiran b_mod_q bernilai [14, 16, 4] pada data bab (kunci [14, 16, 4]).</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Error e_i dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-10B; Pemakai: B37-10D; bekal: Error e_i. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Modulus q</h3></summary>
<p><strong>Catatan:</strong> B37-10D — Modulus q: contoh exact terikat pada B37-10D-EX; fokusnya Sampel LWE berbentuk b_i=⟨a_i,s⟩+e_i mod q dengan secret s, vector a_i dan error dari distribusi yang ditetapkan. Batas kasus: Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Modulus q.</p>
<h4>Poin bahasan</h4>
  <p>• Modulus q; • besaran yang diperiksa pada data bab: b_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji modulus q memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Modulus q, relasi bab diamati keluarannya melalui b_mod_q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: b_mod_q. Pada contoh bab nilainya [14, 16, 4] — hitunglah sebagai latihan, kunci [14, 16, 4]. Data bab yang dirujuk: Contoh: q=17, A=[[1,2],[4,1],[2,3]], s=[3, 5], e=[1, -1, 0]: b=As+e mod q=[14, 16, 4]. Pemeriksaan eksak: Exact integer matrix-vector.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Modulus q; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-10C; Pemakai: B37-10E; bekal: Modulus q. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Persamaan b=As+e</h3></summary>
<p><strong>Catatan:</strong> B37-10E — Persamaan b=As+e: contoh exact terikat pada B37-10E-EX; fokusnya Sampel LWE berbentuk b_i=⟨a_i,s⟩+e_i mod q dengan secret s, vector a_i dan error dari distribusi yang ditetapkan. Batas kasus: Distribusi secret/error, modulus dan jumlah sampel harus dinyatakan; contoh fixed error bukan sampler aman. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Persamaan b=As+e.</p>
<h4>Poin bahasan</h4>
  <p>• Persamaan b=As+e; • besaran terhitung yang diamati: equation.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini persamaan b=As+e diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Persamaan b=As+e, relasi bab diamati keluarannya melalui equation.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan equation senilai b=As+e mod q; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Persamaan b=As+e. Data bab yang dirujuk: Contoh: q=17, A=[[1,2],[4,1],[2,3]], s=[3, 5], e=[1, -1, 0]: b=As+e mod q=[14, 16, 4]. Pemeriksaan eksak: Exact integer matrix-vector. Satu hal lagi yang hanya ditanyakan di sini: nilai b_mod_q pada data bab, yaitu [14, 16, 4] (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Persamaan b=As+e dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-10D; Pemakai: B37-11A; bekal: Persamaan b=As+e. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Error centered modulo q</h2></summary>
<p><strong>Catatan:</strong> Residue error sering direpresentasikan sebagai centered small integer; representatif q−1 dapat berarti −1, bukan error besar. Batas bab: Centered convention mesti disebut dan interval boundary bergantung paritas q. Rujukan: R07-S07.</p>
<details>
<summary><h3>A. Kelas residu b_i</h3></summary>
<p><strong>Catatan:</strong> B37-11A — Kelas residu b_i: contoh exact terikat pada B37-11A-EX; fokusnya Residue error sering direpresentasikan sebagai centered small integer; representatif q−1 dapat berarti −1, bukan error besar. Batas kasus: Centered convention mesti disebut dan interval boundary bergantung paritas q. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kelas residu b_i.</p>
<h4>Poin bahasan</h4>
  <p>• Kelas residu b_i; • besaran yang diperiksa pada data bab: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kelas residu b_i adalah subbab yang memeriksa kelas residu b_i dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Kelas residu b_i; besaran keluaran yang diamati ialah q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For q=17, residue 16 has centered representative -1, which maps back to 16 modulo q. Pemeriksaan eksak: Exact representative selection under the stated odd-modulus convention. [Bukti lokal terikat teks: B37-11A-EX]. Latihan: pada data contoh di atas, tentukan nilai q. Kunci: 17. Besaran kedua yang diperiksa pada bab ini ialah residue, bernilai 16 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 16.</p>
<h4>Batas Cakupan</h4>
  <p>Centered convention mesti disebut dan interval boundary bergantung paritas q. Jangan menyimpulkan Membaca residue 16 mod 17 sebagai integer error +16 tanpa centering.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-10E; Pemakai: B37-11B; bekal khas: Kelas residu b_i.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Centered representative</h3></summary>
<p><strong>Catatan:</strong> B37-11B — Centered representative: contoh exact terikat pada B37-11B-EX; fokusnya Residue error sering direpresentasikan sebagai centered small integer; representatif q−1 dapat berarti −1, bukan error besar. Batas kasus: Centered convention mesti disebut dan interval boundary bergantung paritas q. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Centered representative.</p>
<h4>Poin bahasan</h4>
  <p>• Centered representative; • besaran yang diperiksa pada data bab: residue.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah centered representative; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: residue, dalam rangka Centered representative.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, residue bernilai 16. Sebagai latihan, hitunglah residue dari data itu; kunci 16. Fokusnya ialah Centered representative. Data bab yang dirujuk: Contoh: For q=17, residue 16 has centered representative -1, which maps back to 16 modulo q. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Centered representative; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-11A; Pemakai: B37-11C; bekal: Centered representative. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Error negatif</h3></summary>
<p><strong>Catatan:</strong> B37-11C — Error negatif: contoh exact terikat pada B37-11C-EX; fokusnya Residue error sering direpresentasikan sebagai centered small integer; representatif q−1 dapat berarti −1, bukan error besar. Batas kasus: Centered convention mesti disebut dan interval boundary bergantung paritas q. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Error negatif.</p>
<h4>Poin bahasan</h4>
  <p>• Error negatif; • pada data bab, yang diperiksa ialah centered_representative.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: error negatif, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Error negatif, relasi bab diamati keluarannya melalui centered_representative.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran centered_representative pada data bab adalah -1. Hitung sebagai latihan dan cocokkan dengan kunci -1; subbab ini membacanya dari sudut Error negatif. Data bab yang dirujuk: Contoh: For q=17, residue 16 has centered representative -1, which maps back to 16 modulo q. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Error negatif; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-11B; Pemakai: B37-11D; bekal: Error negatif. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Pemetaan kembali modulo q</h3></summary>
<p><strong>Catatan:</strong> B37-11D — Pemetaan kembali modulo q: contoh exact terikat pada B37-11D-EX; fokusnya Residue error sering direpresentasikan sebagai centered small integer; representatif q−1 dapat berarti −1, bukan error besar. Batas kasus: Centered convention mesti disebut dan interval boundary bergantung paritas q. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pemetaan kembali modulo q.</p>
<h4>Poin bahasan</h4>
  <p>• Pemetaan kembali modulo q; • pada data bab, yang diperiksa ialah round_trip_mod_q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemetaan kembali modulo q diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemetaan kembali modulo q, relasi bab menghasilkan besaran round_trip_mod_q yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan round_trip_mod_q pada data contoh bab. Kunci: 16. Penekanannya terletak pada Pemetaan kembali modulo q, bukan pada penggantian data. Data bab yang dirujuk: Contoh: For q=17, residue 16 has centered representative -1, which maps back to 16 modulo q. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pemetaan kembali modulo q dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-11C; Pemakai: B37-11E; bekal: Pemetaan kembali modulo q. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas konvensi representasi</h3></summary>
<p><strong>Catatan:</strong> B37-11E — Batas konvensi representasi: contoh exact terikat pada B37-11E-EX; fokusnya Residue error sering direpresentasikan sebagai centered small integer; representatif q−1 dapat berarti −1, bukan error besar. Batas kasus: Centered convention mesti disebut dan interval boundary bergantung paritas q. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas konvensi representasi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas konvensi representasi; • keluaran data bab yang ditanyakan: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas konvensi representasi memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: q, dalam rangka Batas konvensi representasi.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: q. Pada contoh bab nilainya 17 — hitunglah sebagai latihan, kunci 17. Data bab yang dirujuk: Contoh: For q=17, residue 16 has centered representative -1, which maps back to 16 modulo q. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas konvensi representasi dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-11D; Pemakai: B37-12A; bekal: Batas konvensi representasi. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Sistem exact versus noisy samples</h2></summary>
<p><strong>Catatan:</strong> Sistem As=b mod q tanpa error dapat dipulihkan dengan aljabar linear; menambah error mengubah model dan dapat membuat fit semua baris gagal. Batas bab: Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Rujukan: R07-S07.</p>
<details>
<summary><h3>A. Kasus e=0</h3></summary>
<p><strong>Catatan:</strong> B37-12A — Kasus e=0: contoh exact terikat pada B37-12A-EX; fokusnya Sistem As=b mod q tanpa error dapat dipulihkan dengan aljabar linear; menambah error mengubah model dan dapat membuat fit semua baris gagal. Batas kasus: Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kasus e=0.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus e=0; • besaran yang diperiksa pada data bab: third_row_fit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kasus e=0 adalah subbab yang memeriksa kasus e=0 dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Kasus e=0; besaran keluaran yang diamati ialah third_row_fit.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: q=17, s=[3, 5], errors=[1, -1, 0], b=[14, 16, 4]; first-two-row exact fit=[5, 13], predicted third row=15≠observed 4. Pemeriksaan eksak: Exact modular matrix arithmetic; one finite instance only. [Bukti lokal terikat teks: B37-12A-EX]. Latihan: pada data contoh di atas, tentukan nilai third_row_fit. Kunci: 15. Besaran kedua yang diperiksa pada bab ini ialah exact_fit_first_two, bernilai [5, 13] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [5, 13].</p>
<h4>Batas Cakupan</h4>
  <p>Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Jangan menyimpulkan Menyelesaikan beberapa baris exact lalu menganggap residu noise sebagai solusi LWE.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-11E; Pemakai: B37-12B; bekal khas: Kasus e=0.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Baris untuk solve</h3></summary>
<p><strong>Catatan:</strong> B37-12B — Baris untuk solve: contoh exact terikat pada B37-12B-EX; fokusnya Sistem As=b mod q tanpa error dapat dipulihkan dengan aljabar linear; menambah error mengubah model dan dapat membuat fit semua baris gagal. Batas kasus: Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Baris untuk solve.</p>
<h4>Poin bahasan</h4>
  <p>• Baris untuk solve; • pada data bab, yang diperiksa ialah exact_fit_first_two.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: baris untuk solve, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: exact_fit_first_two, dalam rangka Baris untuk solve.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui exact_fit_first_two, yang bernilai [5, 13]; latihan meminta pembaca memverifikasi angka itu dari data, kunci [5, 13]. Data bab yang dirujuk: Contoh: q=17, s=[3, 5], errors=[1, -1, 0], b=[14, 16, 4]; first-two-row exact fit=[5, 13], predicted third row=15≠observed 4..</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Baris untuk solve; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-12A; Pemakai: B37-12C; bekal: Baris untuk solve. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Residual baris tambahan</h3></summary>
<p><strong>Catatan:</strong> B37-12C — Residual baris tambahan: contoh exact terikat pada B37-12C-EX; fokusnya Sistem As=b mod q tanpa error dapat dipulihkan dengan aljabar linear; menambah error mengubah model dan dapat membuat fit semua baris gagal. Batas kasus: Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Residual baris tambahan.</p>
<h4>Poin bahasan</h4>
  <p>• Residual baris tambahan; • keluaran data bab yang ditanyakan: third_row_fit.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: residual baris tambahan, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Residual baris tambahan dan mengamati third_row_fit.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, third_row_fit bernilai 15. Sebagai latihan, hitunglah third_row_fit dari data itu; kunci 15. Fokusnya ialah Residual baris tambahan. Data bab yang dirujuk: Contoh: q=17, s=[3, 5], errors=[1, -1, 0], b=[14, 16, 4]; first-two-row exact fit=[5, 13], predicted third row=15≠observed 4..</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Residual baris tambahan: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-12B; Pemakai: B37-12D; bekal: Residual baris tambahan. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Peran noise</h3></summary>
<p><strong>Catatan:</strong> B37-12D — Peran noise: contoh exact terikat pada B37-12D-EX; fokusnya Sistem As=b mod q tanpa error dapat dipulihkan dengan aljabar linear; menambah error mengubah model dan dapat membuat fit semua baris gagal. Batas kasus: Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Peran noise.</p>
<h4>Poin bahasan</h4>
  <p>• Peran noise; • pada data bab, yang diperiksa ialah third_observed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Peran noise adalah subbab yang memeriksa peran noise dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Peran noise dan mengamati third_observed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran third_observed pada data bab adalah 4. Hitung sebagai latihan dan cocokkan dengan kunci 4; subbab ini membacanya dari sudut Peran noise. Data bab yang dirujuk: Contoh: q=17, s=[3, 5], errors=[1, -1, 0], b=[14, 16, 4]; first-two-row exact fit=[5, 13], predicted third row=15≠observed 4..</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Peran noise; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-12C; Pemakai: B37-12E; bekal: Peran noise. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas contoh berdimensi kecil</h3></summary>
<p><strong>Catatan:</strong> B37-12E — Batas contoh berdimensi kecil: contoh exact terikat pada B37-12E-EX; fokusnya Sistem As=b mod q tanpa error dapat dipulihkan dengan aljabar linear; menambah error mengubah model dan dapat membuat fit semua baris gagal. Batas kasus: Contoh kecil menunjukkan perbedaan model, bukan klaim kompleksitas atau hardness. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas contoh berdimensi kecil.</p>
<h4>Poin bahasan</h4>
  <p>• Batas contoh berdimensi kecil; • besaran yang diperiksa pada data bab: third_row_matches.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas contoh berdimensi kecil memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Batas contoh berdimensi kecil; besaran keluaran yang diamati ialah third_row_matches.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan third_row_matches pada data contoh bab. Kunci: tidak. Penekanannya terletak pada Batas contoh berdimensi kecil, bukan pada penggantian data. Data bab yang dirujuk: Contoh: q=17, s=[3, 5], errors=[1, -1, 0], b=[14, 16, 4]; first-two-row exact fit=[5, 13], predicted third row=15≠observed 4..</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Batas contoh berdimensi kecil.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-12D; Pemakai: B37-13A; bekal: Batas contoh berdimensi kecil. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Search-LWE dan Decision-LWE</h2></summary>
<p><strong>Catatan:</strong> Search form meminta secret yang menjelaskan sampel; decision form membedakan distribusi sampel LWE dari distribusi acak pada domain yang dinyatakan. Batas bab: Reduksi antarvarian bergantung parameter dan theorem yang tepat [PERLU VERIFIKASI]. Rujukan: R07-S07.</p>
<details>
<summary><h3>A. Tujuan recovery secret</h3></summary>
<p><strong>Catatan:</strong> B37-13A — Tujuan recovery secret: contoh exact terikat pada B37-13A-EX; fokusnya Search form meminta secret yang menjelaskan sampel; decision form membedakan distribusi sampel LWE dari distribusi acak pada domain yang dinyatakan. Batas kasus: Reduksi antarvarian bergantung parameter dan theorem yang tepat [PERLU VERIFIKASI]. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Tujuan recovery secret.</p>
<h4>Poin bahasan</h4>
  <p>• Tujuan recovery secret; • besaran yang diperiksa pada data bab: hasil pemeriksaan contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Tujuan recovery secret adalah subbab yang memeriksa tujuan recovery secret dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Tujuan recovery secret; besaran keluaran yang diamati ialah hasil pemeriksaan contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Problem-format example: search returns a candidate secret; decision returns a distinguishing decision. No reduction between variants is inferred here. Pemeriksaan eksak: Definition-level contrast; the relation between variants remains [PERLU VERIFIKASI]. [Bukti lokal terikat teks: B37-13A-EX]. Latihan: nyatakan kembali hasil pemeriksaan contoh dengan kata-kata sendiri dan sebutkan satu syarat yang membuatnya sah. Kunci: hasil harus sama dengan contoh, dengan syarat domain yang dinyatakan pada Definisi subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Reduksi antarvarian bergantung parameter dan theorem yang tepat. Jangan menyimpulkan Kemiripan nama tidak membuat kedua game identik tanpa reduksi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-12E; Pemakai: B37-13B; bekal khas: Tujuan recovery secret.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Tujuan distinguish</h3></summary>
<p><strong>Catatan:</strong> B37-13B — Tujuan distinguish: contoh exact terikat pada B37-13B-EX; fokusnya Search form meminta secret yang menjelaskan sampel; decision form membedakan distribusi sampel LWE dari distribusi acak pada domain yang dinyatakan. Batas kasus: Reduksi antarvarian bergantung parameter dan theorem yang tepat [PERLU VERIFIKASI]. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Tujuan distinguish.</p>
<h4>Poin bahasan</h4>
  <p>• Tujuan distinguish; • besaran yang diperiksa pada data bab: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini tujuan distinguish diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Tujuan distinguish, relasi bab diamati keluarannya melalui hasil contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui hasil pemeriksaan contoh=sesuai contoh bab. Latihan: peroleh kembali hasil pemeriksaan contoh dari data. Kunci: sesuai contoh bab. Yang dibedakan di sini adalah Tujuan distinguish. Data bab yang dirujuk: Contoh: Problem-format example: search returns a candidate secret; decision returns a distinguishing decision. No reduction between variants is.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Tujuan distinguish.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-13A; Pemakai: B37-13C; bekal: Tujuan distinguish. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Distribusi pembanding uniform</h3></summary>
<p><strong>Catatan:</strong> B37-13C — Distribusi pembanding uniform: contoh exact terikat pada B37-13C-EX; fokusnya Search form meminta secret yang menjelaskan sampel; decision form membedakan distribusi sampel LWE dari distribusi acak pada domain yang dinyatakan. Batas kasus: Reduksi antarvarian bergantung parameter dan theorem yang tepat [PERLU VERIFIKASI]. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Distribusi pembanding uniform.</p>
<h4>Poin bahasan</h4>
  <p>• Distribusi pembanding uniform; • pada data bab, yang diperiksa ialah hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji distribusi pembanding uniform memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Distribusi pembanding uniform, relasi bab diamati keluarannya melalui hasil contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui hasil pemeriksaan contoh, yang bernilai sesuai contoh bab; latihan meminta pembaca memverifikasi angka itu dari data, kunci sesuai contoh bab. Data bab yang dirujuk: Contoh: Problem-format example: search returns a candidate secret; decision returns a distinguishing decision. No reduction between variants is.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Distribusi pembanding uniform: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-13B; Pemakai: B37-13D; bekal: Distribusi pembanding uniform. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Parameter game</h3></summary>
<p><strong>Catatan:</strong> B37-13D — Parameter game: contoh exact terikat pada B37-13D-EX; fokusnya Search form meminta secret yang menjelaskan sampel; decision form membedakan distribusi sampel LWE dari distribusi acak pada domain yang dinyatakan. Batas kasus: Reduksi antarvarian bergantung parameter dan theorem yang tepat [PERLU VERIFIKASI]. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Parameter game.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter game; • besaran terhitung yang diamati: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini parameter game diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Parameter game; besaran keluaran yang diamati ialah hasil contoh.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, hasil pemeriksaan contoh bernilai sesuai contoh bab. Sebagai latihan, hitunglah hasil pemeriksaan contoh dari data itu; kunci sesuai contoh bab. Fokusnya ialah Parameter game. Data bab yang dirujuk: Contoh: Problem-format example: search returns a candidate secret; decision returns a distinguishing decision. No reduction between variants is.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Parameter game; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-13C; Pemakai: B37-13E; bekal: Parameter game. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas reduksi</h3></summary>
<p><strong>Catatan:</strong> B37-13E — Batas reduksi: contoh exact terikat pada B37-13E-EX; fokusnya Search form meminta secret yang menjelaskan sampel; decision form membedakan distribusi sampel LWE dari distribusi acak pada domain yang dinyatakan. Batas kasus: Reduksi antarvarian bergantung parameter dan theorem yang tepat [PERLU VERIFIKASI]. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas reduksi.</p>
<h4>Poin bahasan</h4>
  <p>• Batas reduksi; • besaran terhitung yang diamati: hasil contoh.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: batas reduksi, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Batas reduksi, relasi bab menghasilkan besaran hasil contoh yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran hasil pemeriksaan contoh pada data bab adalah sesuai contoh bab. Hitung sebagai latihan dan cocokkan dengan kunci sesuai contoh bab; subbab ini membacanya dari sudut Batas reduksi. Data bab yang dirujuk: Contoh: Problem-format example: search returns a candidate secret; decision returns a distinguishing decision. No reduction between variants is.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas reduksi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-13D; Pemakai: B37-14A; bekal: Batas reduksi. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Distribusi secret dan noise</h2></summary>
<p><strong>Catatan:</strong> LWE didefinisikan relatif terhadap distribusi secret dan error; bentuk distribusi mempengaruhi statement problem. Batas bab: Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Rujukan: R07-S07, R07-S08.</p>
<details>
<summary><h3>A. Distribusi secret</h3></summary>
<p><strong>Catatan:</strong> B37-14A — Distribusi secret: contoh exact terikat pada B37-14A-EX; fokusnya LWE didefinisikan relatif terhadap distribusi secret dan error; bentuk distribusi mempengaruhi statement problem. Batas kasus: Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Distribusi secret.</p>
<h4>Poin bahasan</h4>
  <p>• Distribusi secret; • besaran yang diperiksa pada data bab: sampler_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Distribusi secret adalah subbab yang memeriksa distribusi secret dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Distribusi secret; besaran keluaran yang diamati ialah sampler_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Boundary example: a fixed vector used in a hand calculation is not a sampled secret/error distribution; no distribution or sampler is chosen here. Pemeriksaan eksak: Methodological boundary consistent with S1 ; no parameter or hardness claim is added. [Bukti lokal terikat teks: B37-14A-EX]. Latihan terhitung: untuk P(0)=1/2, P(1)=1/2, kunci E[s]=1/2 dan E[s²]=1/2. Besaran kedua yang diperiksa pada bab ini ialah fixed_toy_vector_is_distribution, bernilai tidak pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci tidak.</p>
<h4>Batas Cakupan</h4>
  <p>Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Jangan menyimpulkan Noise arbitrary bukan sinonim distribusi LWE yang ditetapkan.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-13E; Pemakai: B37-14B; bekal khas: Distribusi secret.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Distribusi error</h3></summary>
<p><strong>Catatan:</strong> B37-14B — Distribusi error: contoh exact terikat pada B37-14B-EX; fokusnya LWE didefinisikan relatif terhadap distribusi secret dan error; bentuk distribusi mempengaruhi statement problem. Batas kasus: Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Distribusi error.</p>
<h4>Poin bahasan</h4>
  <p>• Distribusi error; • besaran yang diperiksa pada data bab: fixed_toy_vector_is_distribution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji distribusi error memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Distribusi error dan mengamati fixed_toy_vector_is_distribution.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: fixed_toy_vector_is_distribution=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan fixed_toy_vector_is_distribution sendiri, dengan perhatian khusus pada Distribusi error. Data bab yang dirujuk: Contoh: Boundary example: a fixed vector used in a hand calculation is not a sampled secret/error distribution; no.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Distribusi error: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-14A; Pemakai: B37-14C; bekal: Distribusi error. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Independensi sample bila disyaratkan</h3></summary>
<p><strong>Catatan:</strong> B37-14C — Independensi sample bila disyaratkan: contoh exact terikat pada B37-14C-EX; fokusnya LWE didefinisikan relatif terhadap distribusi secret dan error; bentuk distribusi mempengaruhi statement problem. Batas kasus: Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Independensi sample bila disyaratkan.</p>
<h4>Poin bahasan</h4>
  <p>• Independensi sample bila disyaratkan; • pada data bab, yang diperiksa ialah sampler_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: independensi sample bila disyaratkan, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Independensi sample bila disyaratkan, relasi bab diamati keluarannya melalui sampler_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui sampler_executed=tidak. Latihan: peroleh kembali sampler_executed dari data. Kunci: tidak. Yang dibedakan di sini adalah Independensi sample bila disyaratkan. Data bab yang dirujuk: Contoh: Boundary example: a fixed vector used in a hand calculation is not a sampled secret/error distribution; no.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Independensi sample bila disyaratkan; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-14B; Pemakai: B37-14D; bekal: Independensi sample bila disyaratkan. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Support distribution</h3></summary>
<p><strong>Catatan:</strong> B37-14D — Support distribution: contoh exact terikat pada B37-14D-EX; fokusnya LWE didefinisikan relatif terhadap distribusi secret dan error; bentuk distribusi mempengaruhi statement problem. Batas kasus: Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Support distribution.</p>
<h4>Poin bahasan</h4>
  <p>• Support distribution; • keluaran data bab yang ditanyakan: fixed_toy_vector_is_distribution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah support distribution; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Support distribution dan mengamati fixed_toy_vector_is_distribution.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui fixed_toy_vector_is_distribution, yang bernilai tidak; latihan meminta pembaca memverifikasi angka itu dari data, kunci tidak. Data bab yang dirujuk: Contoh: Boundary example: a fixed vector used in a hand calculation is not a sampled secret/error distribution; no.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Support distribution dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-14C; Pemakai: B37-14E; bekal: Support distribution. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas definisi yang dipakai</h3></summary>
<p><strong>Catatan:</strong> B37-14E — Batas definisi yang dipakai: contoh exact terikat pada B37-14E-EX; fokusnya LWE didefinisikan relatif terhadap distribusi secret dan error; bentuk distribusi mempengaruhi statement problem. Batas kasus: Gaussian/centered distributions dibahas hanya pada definisi yang dirujuk; parameter security tidak direkomendasikan. Rujukan: R07-S07, R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas definisi yang dipakai.</p>
<h4>Poin bahasan</h4>
  <p>• Batas definisi yang dipakai; • keluaran data bab yang ditanyakan: sampler_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini batas definisi yang dipakai diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Batas definisi yang dipakai dan mengamati sampler_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, sampler_executed bernilai tidak. Sebagai latihan, hitunglah sampler_executed dari data itu; kunci tidak. Fokusnya ialah Batas definisi yang dipakai. Data bab yang dirujuk: Contoh: Boundary example: a fixed vector used in a hand calculation is not a sampled secret/error distribution; no.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas definisi yang dipakai; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-14D; Pemakai: B37-15A; bekal: Batas definisi yang dipakai. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Worst-case dan average-case reductions</h2></summary>
<p><strong>Catatan:</strong> Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas bab: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<details>
<summary><h3>A. Worst-case source problem</h3></summary>
<p><strong>Catatan:</strong> B37-15A — Worst-case source problem: contoh exact terikat pada B37-15A-EX; fokusnya Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas kasus: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Worst-case source problem.</p>
<h4>Poin bahasan</h4>
  <p>• Worst-case source problem; • besaran yang diperiksa pada data bab: estimator_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Worst-case source problem adalah subbab yang memeriksa worst-case source problem dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Worst-case source problem; besaran keluaran yang diamati ialah estimator_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Soal pembuka bab "Worst-case dan average-case reductions": pada data terhitung bab ini diketahui estimator_executed=tidak. Tentukan production_parameter_recommended. Jawaban: tidak. Soal ini menjadi pintu masuk Worst-case source problem dan data lengkapnya dikerjakan pada subbab-subbab berikutnya.</p>
<h4>Batas Cakupan</h4>
  <p>Pernyataan reduksi SIS/LWE umum dan quantum; estimator heuristic bukan proof reduction. Jangan menyimpulkan Mengutip kata reduction tanpa arah atau hipotesis memberi klaim keamanan berlebih.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-14E; Pemakai: B37-15B; bekal khas: Worst-case source problem.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Average-case target distribution</h3></summary>
<p><strong>Catatan:</strong> B37-15B — Average-case target distribution: contoh exact terikat pada B37-15B-EX; fokusnya Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas kasus: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Average-case target distribution.</p>
<h4>Poin bahasan</h4>
  <p>• Average-case target distribution; • besaran terhitung yang diamati: security_bits_reported.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: average-case target distribution, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Average-case target distribution, relasi bab diamati keluarannya melalui security_bits_reported.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, security_bits_reported terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Average-case target distribution. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Average-case target distribution: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-15A; Pemakai: B37-15C; bekal: Average-case target distribution. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Arah transformasi</h3></summary>
<p><strong>Catatan:</strong> B37-15C — Arah transformasi: contoh exact terikat pada B37-15C-EX; fokusnya Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas kasus: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Arah transformasi.</p>
<h4>Poin bahasan</h4>
  <p>• Arah transformasi; • keluaran data bab yang ditanyakan: heuristic_model_is_a_proof.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: arah transformasi, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Arah transformasi, relasi bab diamati keluarannya melalui heuristic_model_is_a_proof.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: heuristic_model_is_a_proof=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan heuristic_model_is_a_proof sendiri, dengan perhatian khusus pada Arah transformasi. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Arah transformasi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-15B; Pemakai: B37-15D; bekal: Arah transformasi. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Classical versus quantum model</h3></summary>
<p><strong>Catatan:</strong> B37-15D — Classical versus quantum model: contoh exact terikat pada B37-15D-EX; fokusnya Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas kasus: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Classical versus quantum model.</p>
<h4>Poin bahasan</h4>
  <p>• Classical versus quantum model; • besaran yang diperiksa pada data bab: production_parameter_recommended.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini classical versus quantum model diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Classical versus quantum model, relasi bab menghasilkan besaran production_parameter_recommended yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui production_parameter_recommended=tidak. Latihan: peroleh kembali production_parameter_recommended dari data. Kunci: tidak. Yang dibedakan di sini adalah Classical versus quantum model. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Classical versus quantum model.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-15C; Pemakai: B37-15E; bekal: Classical versus quantum model. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Informasi theorem yang belum diverifikasi</h3></summary>
<p><strong>Catatan:</strong> B37-15E — Informasi theorem yang belum diverifikasi: contoh exact terikat pada B37-15E-EX; fokusnya Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas kasus: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Informasi theorem yang belum diverifikasi.</p>
<h4>Poin bahasan</h4>
  <p>• Informasi theorem yang belum diverifikasi; • besaran yang diperiksa pada data bab: estimator_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: informasi theorem yang belum diverifikasi, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Informasi theorem yang belum diverifikasi; besaran keluaran yang diamati ialah estimator_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui estimator_executed, yang bernilai tidak; latihan meminta pembaca memverifikasi angka itu dari data, kunci tidak. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Informasi theorem yang belum diverifikasi dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-15D; Pemakai: B37-15F; bekal: Informasi theorem yang belum diverifikasi. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>F. Checklist hipotesis sebelum menerima klaim reduksi</h3></summary>
<p><strong>Catatan:</strong> B37-15F — Checklist hipotesis sebelum menerima klaim reduksi: contoh exact terikat pada B37-15F-EX; fokusnya Reduksi worst-case/average-case adalah theorem yang menghubungkan jenis instance dan harus menyebut parameter, arah serta model komputasi. Batas kasus: Pernyataan reduksi SIS/LWE umum dan quantum [PERLU VERIFIKASI]; estimator heuristic bukan proof reduction. Rujukan: R07-S08.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji kondisi tepi dan tandingan untuk dalam lingkup Checklist hipotesis sebelum menerima klaim reduksi.</p>
<h4>Poin bahasan</h4>
  <p>• Checklist hipotesis sebelum menerima klaim reduksi; • pada data bab, yang diperiksa ialah security_bits_reported.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji checklist hipotesis sebelum menerima klaim reduksi memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Checklist hipotesis sebelum menerima klaim reduksi, relasi bab diamati keluarannya melalui security_bits_reported.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, security_bits_reported bernilai tidak. Sebagai latihan, hitunglah security_bits_reported dari data itu; kunci tidak. Fokusnya ialah Checklist hipotesis sebelum menerima klaim reduksi. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Checklist hipotesis sebelum menerima klaim reduksi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-15E; Pemakai: B37-16A; bekal: Checklist hipotesis sebelum menerima klaim reduksi. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Ring-LWE dan struktur polynomial</h2></summary>
<p><strong>Catatan:</strong> Ring-LWE mengganti vector space dengan ring polinomial quotient dan menambahkan struktur perkalian; definisi spesifik menentukan model. Batas bab: Reduction/security properties untuk Ring-LWE [PERLU VERIFIKASI]; tidak semua ring polynomial valid atau ekuivalen. Rujukan: R07-S07.</p>
<details>
<summary><h3>A. Quotient polynomial ring</h3></summary>
<p><strong>Catatan:</strong> B37-16A — Quotient polynomial ring: contoh exact terikat pada B37-16A-EX; fokusnya Ring-LWE mengganti vector space dengan ring polinomial quotient dan menambahkan struktur perkalian; definisi spesifik menentukan model. Batas kasus: Reduction/security properties untuk Ring-LWE [PERLU VERIFIKASI]; tidak semua ring polynomial valid atau ekuivalen. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Quotient polynomial ring.</p>
<h4>Poin bahasan</h4>
  <p>• Quotient polynomial ring; • besaran yang diperiksa pada data bab: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Quotient polynomial ring adalah subbab yang memeriksa quotient polynomial ring dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Quotient polynomial ring; besaran keluaran yang diamati ialah q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: In F_17[x]/(x^2+1), (1+2x)(3+4x) has coefficients [3, 10, 8] before reduction and [12, 10] after using x^2=−1. Pemeriksaan eksak: Exact polynomial convolution and reduction modulo 17 and x^2+1; no Ring-LWE hardness statement. [Bukti lokal terikat teks: B37-16A-EX]. Latihan: pada data contoh di atas, tentukan nilai q. Kunci: 17. Besaran kedua yang diperiksa pada bab ini ialah f_coeffs, bernilai [1, 2] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [1, 2].</p>
<h4>Batas Cakupan</h4>
  <p>Reduction/security properties untuk Ring-LWE; tidak semua ring polynomial valid atau ekuivalen. Jangan menyimpulkan Menganggap struktur ring hanya optimasi implementasi tanpa konsekuensi asumsi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-15F; Pemakai: B37-16B; bekal khas: Quotient polynomial ring.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Perkalian di R_q</h3></summary>
<p><strong>Catatan:</strong> B37-16B — Perkalian di R_q: contoh exact terikat pada B37-16B-EX; fokusnya Ring-LWE mengganti vector space dengan ring polinomial quotient dan menambahkan struktur perkalian; definisi spesifik menentukan model. Batas kasus: Reduction/security properties untuk Ring-LWE [PERLU VERIFIKASI]; tidak semua ring polynomial valid atau ekuivalen. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Perkalian di R_q.</p>
<h4>Poin bahasan</h4>
  <p>• Perkalian di R_q; • keluaran data bab yang ditanyakan: f_coeffs.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah perkalian di R_q; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Perkalian di R_q, relasi bab diamati keluarannya melalui f_coeffs.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai f_coeffs yang sah pada contoh bab: [1, 2]. Pembaca menghitungnya sebagai latihan (kunci [1, 2]) sambil menelaah Perkalian di R_q. Data bab yang dirujuk: Contoh: In F_17[x]/(x^2+1), (1+2x)(3+4x) has coefficients [3, 10, 8] before reduction and [12, 10] after using x^2=−1. Pemeriksaan.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Perkalian di R_q; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-16A; Pemakai: B37-16C; bekal: Perkalian di R_q. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Secret dan error polynomial</h3></summary>
<p><strong>Catatan:</strong> B37-16C — Secret dan error polynomial: contoh exact terikat pada B37-16C-EX; fokusnya Ring-LWE mengganti vector space dengan ring polinomial quotient dan menambahkan struktur perkalian; definisi spesifik menentukan model. Batas kasus: Reduction/security properties untuk Ring-LWE [PERLU VERIFIKASI]; tidak semua ring polynomial valid atau ekuivalen. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Secret dan error polynomial.</p>
<h4>Poin bahasan</h4>
  <p>• Secret dan error polynomial; • besaran terhitung yang diamati: g_coeffs.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini secret dan error polynomial diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: g_coeffs, dalam rangka Secret dan error polynomial.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, g_coeffs terhitung [3, 4]. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Secret dan error polynomial. Data bab yang dirujuk: Contoh: In F_17[x]/(x^2+1), (1+2x)(3+4x) has coefficients [3, 10, 8] before reduction and [12, 10] after using x^2=−1. Pemeriksaan. Sebagai pembeda dari subbab pasangannya, subbab ini menanyakan product_before_reduction yang bernilai [3, 10, 8] pada data bab (kunci: [3, 10, 8]).</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Secret dan error polynomial: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-16B; Pemakai: B37-16D; bekal: Secret dan error polynomial. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Bentuk sample ring</h3></summary>
<p><strong>Catatan:</strong> B37-16D — Bentuk sample ring: contoh exact terikat pada B37-16D-EX; fokusnya Ring-LWE mengganti vector space dengan ring polinomial quotient dan menambahkan struktur perkalian; definisi spesifik menentukan model. Batas kasus: Reduction/security properties untuk Ring-LWE [PERLU VERIFIKASI]; tidak semua ring polynomial valid atau ekuivalen. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Bentuk sample ring.</p>
<h4>Poin bahasan</h4>
  <p>• Bentuk sample ring; • besaran yang diperiksa pada data bab: product_before_reduction.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini bentuk sample ring diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: product_before_reduction, dalam rangka Bentuk sample ring.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: product_before_reduction=[3, 10, 8], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan product_before_reduction sendiri, dengan perhatian khusus pada Bentuk sample ring. Data bab yang dirujuk: Contoh: In F_17[x]/(x^2+1), (1+2x)(3+4x) has coefficients [3, 10, 8] before reduction and [12, 10] after using x^2=−1. Pemeriksaan. Ciri latihan subbab ini terletak pada product_in_quotient_ring: data bab memberi [12, 10]; kunci yang dicocokkan ialah [12, 10].</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Bentuk sample ring.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-16C; Pemakai: B37-16E; bekal: Bentuk sample ring. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas transfer theorem</h3></summary>
<p><strong>Catatan:</strong> B37-16E — Batas transfer theorem: contoh exact terikat pada B37-16E-EX; fokusnya Ring-LWE mengganti vector space dengan ring polinomial quotient dan menambahkan struktur perkalian; definisi spesifik menentukan model. Batas kasus: Reduction/security properties untuk Ring-LWE [PERLU VERIFIKASI]; tidak semua ring polynomial valid atau ekuivalen. Rujukan: R07-S07.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas transfer theorem.</p>
<h4>Poin bahasan</h4>
  <p>• Batas transfer theorem; • besaran yang diperiksa pada data bab: product_in_quotient_ring.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas transfer theorem memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas transfer theorem, relasi bab diamati keluarannya melalui product_in_quotient_ring.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui product_in_quotient_ring=[12, 10]. Latihan: peroleh kembali product_in_quotient_ring dari data. Kunci: [12, 10]. Yang dibedakan di sini adalah Batas transfer theorem. Data bab yang dirujuk: Contoh: In F_17[x]/(x^2+1), (1+2x)(3+4x) has coefficients [3, 10, 8] before reduction and [12, 10] after using x^2=−1. Pemeriksaan. Tidak ditanyakan di tempat lain dalam pasangan ini: f_coeffs pada data bab, yang nilainya [1, 2] (kunci [1, 2]).</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Batas transfer theorem.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-16D; Pemakai: B37-17A; bekal: Batas transfer theorem. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Module-LWE sebagai struktur antara</h2></summary>
<p><strong>Catatan:</strong> Module-LWE menggunakan module atas ring polinomial dan menggeneralisasi bentuk vector/ring pada parameter tertentu. Batas bab: Parameter module dan reduction full-text tidak dibaca [PERLU VERIFIKASI]. Rujukan: R07-S07, R07-S09.</p>
<details>
<summary><h3>A. Module coordinate</h3></summary>
<p><strong>Catatan:</strong> B37-17A — Module coordinate: contoh exact terikat pada B37-17A-EX; fokusnya Module-LWE menggunakan module atas ring polinomial dan menggeneralisasi bentuk vector/ring pada parameter tertentu. Batas kasus: Parameter module dan reduction full-text tidak dibaca [PERLU VERIFIKASI]. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Module coordinate.</p>
<h4>Poin bahasan</h4>
  <p>• Module coordinate; • besaran yang diperiksa pada data bab: module_rank.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Module coordinate adalah subbab yang memeriksa module coordinate dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Module coordinate; besaran keluaran yang diamati ialah module_rank.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy vector [(1, 2), (3, 4)] in R_q^2 flattens to [1, 2, 3, 4] in a chosen four-coordinate F_17 representation; no reduction or security claim is made. Pemeriksaan eksak: Explicit coordinate flattening for the stated degree-two quotient-ring basis. [Bukti lokal terikat teks: B37-17A-EX]. Latihan: pada data contoh di atas, tentukan nilai module_rank. Kunci: 2. Besaran kedua yang diperiksa pada bab ini ialah ring_degree, bernilai 2 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 2.</p>
<h4>Batas Cakupan</h4>
  <p>Parameter module dan reduction full-text tidak dibaca. Jangan menyimpulkan Module rank bukan label security level atau bukti keamanan sendiri.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-16E; Pemakai: B37-17B; bekal khas: Module coordinate.. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>B. Ring action</h3></summary>
<p><strong>Catatan:</strong> B37-17B — Ring action: contoh exact terikat pada B37-17B-EX; fokusnya Module-LWE menggunakan module atas ring polinomial dan menggeneralisasi bentuk vector/ring pada parameter tertentu. Batas kasus: Parameter module dan reduction full-text tidak dibaca [PERLU VERIFIKASI]. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Ring action.</p>
<h4>Poin bahasan</h4>
  <p>• Ring action; • besaran yang diperiksa pada data bab: ring_degree.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Ring action adalah subbab yang memeriksa ring action dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Ring action, relasi bab menghasilkan besaran ring_degree yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan ring_degree senilai 2; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Ring action. Data bab yang dirujuk: Contoh: Toy vector [(1, 2), (3, 4)] in R_q^2 flattens to [1, 2, 3, 4] in a chosen.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Ring action; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-17A; Pemakai: B37-17C; bekal: Ring action. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>C. Rank k</h3></summary>
<p><strong>Catatan:</strong> B37-17C — Rank k: contoh exact terikat pada B37-17C-EX; fokusnya Module-LWE menggunakan module atas ring polinomial dan menggeneralisasi bentuk vector/ring pada parameter tertentu. Batas kasus: Parameter module dan reduction full-text tidak dibaca [PERLU VERIFIKASI]. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Rank k.</p>
<h4>Poin bahasan</h4>
  <p>• Rank k; • besaran yang diperiksa pada data bab: coefficient_vector.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Rank k adalah subbab yang memeriksa rank k dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Rank k dan mengamati coefficient_vector.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai coefficient_vector yang sah pada contoh bab: [1, 2, 3, 4]. Pembaca menghitungnya sebagai latihan (kunci [1, 2, 3, 4]) sambil menelaah Rank k. Data bab yang dirujuk: Contoh: Toy vector [(1, 2), (3, 4)] in R_q^2 flattens to [1, 2, 3, 4] in a chosen.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Rank k.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-17B; Pemakai: B37-17D; bekal: Rank k. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>D. Perbedaan ring dan module</h3></summary>
<p><strong>Catatan:</strong> B37-17D — Perbedaan ring dan module: contoh exact terikat pada B37-17D-EX; fokusnya Module-LWE menggunakan module atas ring polinomial dan menggeneralisasi bentuk vector/ring pada parameter tertentu. Batas kasus: Parameter module dan reduction full-text tidak dibaca [PERLU VERIFIKASI]. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Perbedaan ring dan module.</p>
<h4>Poin bahasan</h4>
  <p>• Perbedaan ring dan module; • keluaran data bab yang ditanyakan: ambient_F17_dimension.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji perbedaan ring dan module memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Perbedaan ring dan module, relasi bab menghasilkan besaran ambient_F17_dimension yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, ambient_F17_dimension terhitung 4. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Perbedaan ring dan module. Data bab yang dirujuk: Contoh: Toy vector [(1, 2), (3, 4)] in R_q^2 flattens to [1, 2, 3, 4] in a chosen.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Perbedaan ring dan module; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-17C; Pemakai: B37-17E; bekal: Perbedaan ring dan module. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
<details>
<summary><h3>E. Batas klaim keamanan</h3></summary>
<p><strong>Catatan:</strong> B37-17E — Batas klaim keamanan: contoh exact terikat pada B37-17E-EX; fokusnya Module-LWE menggunakan module atas ring polinomial dan menggeneralisasi bentuk vector/ring pada parameter tertentu. Batas kasus: Parameter module dan reduction full-text tidak dibaca [PERLU VERIFIKASI]. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas klaim keamanan.</p>
<h4>Poin bahasan</h4>
  <p>• Batas klaim keamanan; • keluaran data bab yang ditanyakan: hardness_claimed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas klaim keamanan adalah subbab yang memeriksa batas klaim keamanan dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: hardness_claimed, dalam rangka Batas klaim keamanan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: hardness_claimed=tidak, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan hardness_claimed sendiri, dengan perhatian khusus pada Batas klaim keamanan. Data bab yang dirujuk: Contoh: Toy vector [(1, 2), (3, 4)] in R_q^2 flattens to [1, 2, 3, 4] in a chosen.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Batas klaim keamanan.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-17D; Pemakai: B37-18A; bekal: Batas klaim keamanan. Sumber: Micciancio &amp; Regev (2009), bagian masalah kisi, SIS, dan LWE.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: KEM sebagai antarmuka kriptografi</h2></summary>
<p><strong>Catatan:</strong> Key encapsulation menghasilkan ciphertext dan shared secret dari public key; decapsulation dengan secret key mengembalikan shared secret yang seharusnya cocok. Batas bab: KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Rujukan: R07-S09, R07-S11.</p>
<details>
<summary><h3>A. Pasangan pk dan sk</h3></summary>
<p><strong>Catatan:</strong> B37-18A — Pasangan pk dan sk: contoh exact terikat pada B37-18A-EX; fokusnya Key encapsulation menghasilkan ciphertext dan shared secret dari public key; decapsulation dengan secret key mengembalikan shared secret yang seharusnya cocok. Batas kasus: KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Rujukan: R07-S09, R07-S11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pasangan pk dan sk.</p>
<h4>Poin bahasan</h4>
  <p>• Pasangan pk dan sk; • besaran yang diperiksa pada data bab: cryptographic_execution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pasangan pk dan sk adalah subbab yang memeriksa pasangan pk dan sk dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pasangan pk dan sk; besaran keluaran yang diamati ialah cryptographic_execution.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interface trace: KeyGen returns (pk,sk), encapsulation returns (ct,ss), and decapsulation returns a candidate ss′; no KEM code or KAT is run. Pemeriksaan eksak: Static source-code example scope (S2 ); not an implementation test. [Bukti lokal terikat teks: B37-18A-EX]. Latihan: pada data contoh di atas, apakah cryptographic_execution bernilai benar? Kunci: tidak.</p>
<h4>Batas Cakupan</h4>
  <p>KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Jangan menyimpulkan Menyamakan shared secret dengan ciphertext atau message payload.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-17E; Pemakai: B37-18B; bekal khas: Pasangan pk dan sk.. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>B. Encapsulation output ct</h3></summary>
<p><strong>Catatan:</strong> B37-18B — Encapsulation output ct: contoh exact terikat pada B37-18B-EX; fokusnya Key encapsulation menghasilkan ciphertext dan shared secret dari public key; decapsulation dengan secret key mengembalikan shared secret yang seharusnya cocok. Batas kasus: KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Rujukan: R07-S09, R07-S11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Encapsulation output ct.</p>
<h4>Poin bahasan</h4>
  <p>• Encapsulation output ct; • pada data bab, yang diperiksa ialah cryptographic_execution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini encapsulation output ct diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Encapsulation output ct, relasi bab diamati keluarannya melalui cryptographic_execution.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: cryptographic_execution. Pada contoh bab nilainya tidak — hitunglah sebagai latihan, kunci tidak. Data bab yang dirujuk: Contoh: Interface trace: KeyGen returns (pk,sk), encapsulation returns (ct,ss), and decapsulation returns a candidate ss′; no KEM code.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Encapsulation output ct; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-18A; Pemakai: B37-18C; bekal: Encapsulation output ct. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>C. Shared secret ss</h3></summary>
<p><strong>Catatan:</strong> B37-18C — Shared secret ss: contoh exact terikat pada B37-18C-EX; fokusnya Key encapsulation menghasilkan ciphertext dan shared secret dari public key; decapsulation dengan secret key mengembalikan shared secret yang seharusnya cocok. Batas kasus: KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Rujukan: R07-S09, R07-S11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Shared secret ss.</p>
<h4>Poin bahasan</h4>
  <p>• Shared secret ss; • besaran terhitung yang diamati: cryptographic_execution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah shared secret ss; notasinya mengikuti penetapan bab pada subbab pertama. Shared secret adalah keluaran bersama yang disepakati kedua pihak lewat enkapsulasi dan dekapsulasi, sebelum diteruskan ke fungsi penyaluran kunci.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: cryptographic_execution, dalam rangka Shared secret ss.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan cryptographic_execution senilai tidak; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Shared secret ss. Data bab yang dirujuk: Contoh: Interface trace: KeyGen returns (pk,sk), encapsulation returns (ct,ss), and decapsulation returns a candidate ss′; no KEM code.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Shared secret ss; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-18B; Pemakai: B37-18D; bekal: Shared secret ss. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>D. Decapsulation check</h3></summary>
<p><strong>Catatan:</strong> B37-18D — Decapsulation check: contoh exact terikat pada B37-18D-EX; fokusnya Key encapsulation menghasilkan ciphertext dan shared secret dari public key; decapsulation dengan secret key mengembalikan shared secret yang seharusnya cocok. Batas kasus: KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Rujukan: R07-S09, R07-S11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Decapsulation check.</p>
<h4>Poin bahasan</h4>
  <p>• Decapsulation check; • besaran terhitung yang diamati: cryptographic_execution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji decapsulation check memakai notasi bab dari subbab pertama. Pemeriksaan dekapsulasi membandingkan hasil yang diperoleh dengan nilai yang diharapkan dari ciphertext; hasil yang tidak cocok tidak boleh dipakai sebagai rahasia yang sah.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: cryptographic_execution, dalam rangka Decapsulation check.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai cryptographic_execution yang sah pada contoh bab: tidak. Pembaca menghitungnya sebagai latihan (kunci tidak) sambil menelaah Decapsulation check. Data bab yang dirujuk: Contoh: Interface trace: KeyGen returns (pk,sk), encapsulation returns (ct,ss), and decapsulation returns a candidate ss′; no KEM code.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Decapsulation check; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-18C; Pemakai: B37-18E; bekal: Decapsulation check. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>E. Beda KEM dan signature</h3></summary>
<p><strong>Catatan:</strong> B37-18E — Beda KEM dan signature: contoh exact terikat pada B37-18E-EX; fokusnya Key encapsulation menghasilkan ciphertext dan shared secret dari public key; decapsulation dengan secret key mengembalikan shared secret yang seharusnya cocok. Batas kasus: KEM bukan digital signature dan tidak langsung mengenkripsi arbitrary file; AEAD/protokol berada di luar. Rujukan: R07-S09, R07-S11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Beda KEM dan signature.</p>
<h4>Poin bahasan</h4>
  <p>• Beda KEM dan signature; • besaran yang diperiksa pada data bab: cryptographic_execution.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini beda KEM dan signature diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Beda KEM dan signature; besaran keluaran yang diamati ialah cryptographic_execution.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, cryptographic_execution terhitung tidak. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Beda KEM dan signature. Data bab yang dirujuk: Contoh: Interface trace: KeyGen returns (pk,sk), encapsulation returns (ct,ss), and decapsulation returns a candidate ss′; no KEM code.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Beda KEM dan signature; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-18D; Pemakai: B37-19A; bekal: Beda KEM dan signature. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: ML-KEM dan identitas FIPS 203</h2></summary>
<p><strong>Catatan:</strong> Metadata NIST ACVP dan README upstream mengidentifikasi ML-KEM sebagai Module-Lattice-Based Key-Encapsulation Mechanism terkait FIPS 203 dan sets 512/768/1024. Batas bab: PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Rujukan: R07-S09, R07-S10.</p>
<details>
<summary><h3>A. Nama ML-KEM</h3></summary>
<p><strong>Catatan:</strong> B37-19A — Nama ML-KEM: contoh exact terikat pada B37-19A-EX; fokusnya Metadata NIST ACVP dan README upstream mengidentifikasi ML-KEM sebagai Module-Lattice-Based Key-Encapsulation Mechanism terkait FIPS 203 dan sets 512/768/1024. Batas kasus: PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Rujukan: R07-S09, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Nama ML-KEM.</p>
<h4>Poin bahasan</h4>
  <p>• Nama ML-KEM; • besaran yang diperiksa pada data bab: standard_identifier.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Nama ML-KEM adalah subbab yang memeriksa nama ML-KEM dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Nama ML-KEM; besaran keluaran yang diamati ialah standard_identifier.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: The selected ACVP metadata names ML-KEM under FIPS 203 with parameter-set labels ML-KEM-512/768/1024; the full standard is not reproduced here. Pemeriksaan eksak: Metadata cross-check (S2 ) and source limits ; no validation vector is executed. [Bukti lokal terikat teks: B37-19A-EX]. Latihan: pada data contoh di atas, apakah standard_pdf_read bernilai benar? Kunci: tidak. Besaran kedua yang diperiksa pada bab ini ialah algorithm_label, bernilai ML-KEM pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci ML-KEM.</p>
<h4>Batas Cakupan</h4>
  <p>PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Jangan menyimpulkan Tidak semua algorithm post-quantum masih sekadar kandidat; tidak pula menganggap standar menjamin aman selamanya.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-18E; Pemakai: B37-19B; bekal khas: Nama ML-KEM.. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>B. FIPS203 identifier</h3></summary>
<p><strong>Catatan:</strong> B37-19B — FIPS203 identifier: contoh exact terikat pada B37-19B-EX; fokusnya Metadata NIST ACVP dan README upstream mengidentifikasi ML-KEM sebagai Module-Lattice-Based Key-Encapsulation Mechanism terkait FIPS 203 dan sets 512/768/1024. Batas kasus: PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Rujukan: R07-S09, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup FIPS203 identifier.</p>
<h4>Poin bahasan</h4>
  <p>• FIPS203 identifier; • keluaran data bab yang ditanyakan: algorithm_label.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah fIPS203 identifier; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada FIPS203 identifier, relasi bab diamati keluarannya melalui algorithm_label.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan algorithm_label pada data contoh bab. Kunci: ML-KEM. Penekanannya terletak pada FIPS203 identifier, bukan pada penggantian data. Data bab yang dirujuk: Contoh: The selected ACVP metadata names ML-KEM under FIPS 203 with parameter-set labels ML-KEM-512/768/1024; the full standard is.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada FIPS203 identifier.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-19A; Pemakai: B37-19C; bekal: FIPS203 identifier. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>C. Parameter-set labels</h3></summary>
<p><strong>Catatan:</strong> B37-19C — Parameter-set labels: contoh exact terikat pada B37-19C-EX; fokusnya Metadata NIST ACVP dan README upstream mengidentifikasi ML-KEM sebagai Module-Lattice-Based Key-Encapsulation Mechanism terkait FIPS 203 dan sets 512/768/1024. Batas kasus: PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Rujukan: R07-S09, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Parameter-set labels.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter-set labels; • besaran yang diperiksa pada data bab: standard_pdf_read.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Parameter-set labels adalah subbab yang memeriksa parameter-set labels dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Parameter-set labels dan mengamati standard_pdf_read.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: standard_pdf_read. Pada contoh bab nilainya tidak — hitunglah sebagai latihan, kunci tidak. Data bab yang dirujuk: Contoh: The selected ACVP metadata names ML-KEM under FIPS 203 with parameter-set labels ML-KEM-512/768/1024; the full standard is.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Parameter-set labels dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-19B; Pemakai: B37-19D; bekal: Parameter-set labels. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>D. Metadata versus standard text</h3></summary>
<p><strong>Catatan:</strong> B37-19D — Metadata versus standard text: contoh exact terikat pada B37-19D-EX; fokusnya Metadata NIST ACVP dan README upstream mengidentifikasi ML-KEM sebagai Module-Lattice-Based Key-Encapsulation Mechanism terkait FIPS 203 dan sets 512/768/1024. Batas kasus: PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Rujukan: R07-S09, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Metadata versus standard text.</p>
<h4>Poin bahasan</h4>
  <p>• Metadata versus standard text; • keluaran data bab yang ditanyakan: security_proof_claimed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: metadata versus standard text, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Metadata versus standard text, relasi bab menghasilkan besaran security_proof_claimed yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan security_proof_claimed senilai tidak; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Metadata versus standard text. Data bab yang dirujuk: Contoh: The selected ACVP metadata names ML-KEM under FIPS 203 with parameter-set labels ML-KEM-512/768/1024; the full standard is.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Metadata versus standard text; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-19C; Pemakai: B37-19E; bekal: Metadata versus standard text. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>E. Batas klaim status</h3></summary>
<p><strong>Catatan:</strong> B37-19E — Batas klaim status: contoh exact terikat pada B37-19E-EX; fokusnya Metadata NIST ACVP dan README upstream mengidentifikasi ML-KEM sebagai Module-Lattice-Based Key-Encapsulation Mechanism terkait FIPS 203 dan sets 512/768/1024. Batas kasus: PDF FIPS203 final/errata tidak dibaca; status metadata bukan pembuktian keamanan atau tinjauan standar lengkap. Rujukan: R07-S09, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas klaim status.</p>
<h4>Poin bahasan</h4>
  <p>• Batas klaim status; • besaran yang diperiksa pada data bab: standard_identifier.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas klaim status memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas klaim status, relasi bab diamati keluarannya melalui standard_identifier.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai standard_identifier yang sah pada contoh bab: FIPS 203. Pembaca menghitungnya sebagai latihan (kunci FIPS 203) sambil menelaah Batas klaim status. Data bab yang dirujuk: Contoh: The selected ACVP metadata names ML-KEM under FIPS 203 with parameter-set labels ML-KEM-512/768/1024; the full standard is.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Batas klaim status; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-19D; Pemakai: B37-20A; bekal: Batas klaim status. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
</details>

<details>
<summary><h2>Bab 20: Kebenaran Dekripsi dan Batas Derau</h2></summary>
<p><strong>Catatan:</strong> Konstruksi lattice encryption biasanya memerlukan error/noise yang tetap dalam rentang agar decryption memulihkan pesan; formula standar khusus tidak dibaca di sini. Batas bab: Detail correctness ML-KEM/FIPS203 [PERLU VERIFIKASI]; tidak direkonstruksi dari toy LWE. Rujukan: R07-S07, R07-S09.</p>
<details>
<summary><h3>A. Error term dalam ciphertext</h3></summary>
<p><strong>Catatan:</strong> B37-20A — Error term dalam ciphertext: contoh exact terikat pada B37-20A-EX; fokusnya Konstruksi lattice encryption biasanya memerlukan error/noise yang tetap dalam rentang agar decryption memulihkan pesan; formula standar khusus tidak dibaca di sini. Batas kasus: Detail correctness ML-KEM/FIPS203 [PERLU VERIFIKASI]; tidak direkonstruksi dari toy LWE. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Error term dalam ciphertext.</p>
<h4>Poin bahasan</h4>
  <p>• Error term dalam ciphertext; • besaran yang diperiksa pada data bab: q.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Error term dalam ciphertext adalah subbab yang memeriksa error term dalam ciphertext dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Error term dalam ciphertext; besaran keluaran yang diamati ialah q.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toy Z_17 example only: centers 0 and 8; noise 3 gives distances [3,5], while noise 4 ties at [4,4]. This is not ML-KEM decryption. Pemeriksaan eksak: Exact cyclic-distance comparison on two residues; ML-KEM correctness details remain [PERLU VERIFIKASI]. [Bukti lokal terikat teks: B37-20A-EX]. Latihan: pada data contoh di atas, tentukan nilai q. Kunci: 17. Besaran kedua yang diperiksa pada bab ini ialah toy_centers, bernilai [0, 8] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [0, 8].</p>
<h4>Batas Cakupan</h4>
  <p>Detail correctness ML-KEM/FIPS203; tidak direkonstruksi dari toy LWE. Jangan menyimpulkan Keberhasilan toy modular example bukan bukti decryption failure probability suatu standar.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-19E; Pemakai: B37-20B; bekal khas: Error term dalam ciphertext.. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>B. Batas noise yang dibutuhkan</h3></summary>
<p><strong>Catatan:</strong> B37-20B — Batas noise yang dibutuhkan: contoh exact terikat pada B37-20B-EX; fokusnya Konstruksi lattice encryption biasanya memerlukan error/noise yang tetap dalam rentang agar decryption memulihkan pesan; formula standar khusus tidak dibaca di sini. Batas kasus: Detail correctness ML-KEM/FIPS203 [PERLU VERIFIKASI]; tidak direkonstruksi dari toy LWE. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Batas noise yang dibutuhkan.</p>
<h4>Poin bahasan</h4>
  <p>• Batas noise yang dibutuhkan; • keluaran data bab yang ditanyakan: toy_centers.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas noise yang dibutuhkan; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas noise yang dibutuhkan, relasi bab diamati keluarannya melalui toy_centers.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran toy_centers pada data bab adalah [0, 8]. Hitung sebagai latihan dan cocokkan dengan kunci [0, 8]; subbab ini membacanya dari sudut Batas noise yang dibutuhkan. Data bab yang dirujuk: Contoh: Toy Z_17 example only: centers 0 and 8; noise 3 gives distances [3,5], while noise 4 ties.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Batas noise yang dibutuhkan; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-20A; Pemakai: B37-20C; bekal: Batas noise yang dibutuhkan. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>C. Correctness inequality</h3></summary>
<p><strong>Catatan:</strong> B37-20C — Correctness inequality: contoh exact terikat pada B37-20C-EX; fokusnya Konstruksi lattice encryption biasanya memerlukan error/noise yang tetap dalam rentang agar decryption memulihkan pesan; formula standar khusus tidak dibaca di sini. Batas kasus: Detail correctness ML-KEM/FIPS203 [PERLU VERIFIKASI]; tidak direkonstruksi dari toy LWE. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Correctness inequality.</p>
<h4>Poin bahasan</h4>
  <p>• Correctness inequality; • keluaran data bab yang ditanyakan: noise_3_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Correctness inequality adalah subbab yang memeriksa correctness inequality dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Correctness inequality; besaran keluaran yang diamati ialah noise_3_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan noise_3_received pada data contoh bab. Kunci: 3. Penekanannya terletak pada Correctness inequality, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Toy Z_17 example only: centers 0 and 8; noise 3 gives distances [3,5], while noise 4 ties.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Correctness inequality; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-20B; Pemakai: B37-20D; bekal: Correctness inequality. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>D. Pemisahan toy dan ML-KEM</h3></summary>
<p><strong>Catatan:</strong> B37-20D — Pemisahan toy dan ML-KEM: contoh exact terikat pada B37-20D-EX; fokusnya Konstruksi lattice encryption biasanya memerlukan error/noise yang tetap dalam rentang agar decryption memulihkan pesan; formula standar khusus tidak dibaca di sini. Batas kasus: Detail correctness ML-KEM/FIPS203 [PERLU VERIFIKASI]; tidak direkonstruksi dari toy LWE. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Pemisahan toy dan ML-KEM.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan toy dan ML-KEM; • keluaran data bab yang ditanyakan: distances_noise_3.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pemisahan toy dan ML-KEM; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: distances_noise_3, dalam rangka Pemisahan toy dan ML-KEM.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: distances_noise_3. Pada contoh bab nilainya [3, 5] — hitunglah sebagai latihan, kunci [3, 5]. Data bab yang dirujuk: Contoh: Toy Z_17 example only: centers 0 and 8; noise 3 gives distances [3,5], while noise 4 ties.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Pemisahan toy dan ML-KEM; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-20C; Pemakai: B37-20E; bekal: Pemisahan toy dan ML-KEM. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>E. Perlunya verifikasi standar</h3></summary>
<p><strong>Catatan:</strong> B37-20E — Perlunya verifikasi standar: contoh exact terikat pada B37-20E-EX; fokusnya Konstruksi lattice encryption biasanya memerlukan error/noise yang tetap dalam rentang agar decryption memulihkan pesan; formula standar khusus tidak dibaca di sini. Batas kasus: Detail correctness ML-KEM/FIPS203 [PERLU VERIFIKASI]; tidak direkonstruksi dari toy LWE. Rujukan: R07-S07, R07-S09.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Perlunya verifikasi standar.</p>
<h4>Poin bahasan</h4>
  <p>• Perlunya verifikasi standar; • pada data bab, yang diperiksa ialah noise_3_unique_nearest.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: perlunya verifikasi standar, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Perlunya verifikasi standar, relasi bab menghasilkan besaran noise_3_unique_nearest yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan noise_3_unique_nearest senilai ya; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Perlunya verifikasi standar. Data bab yang dirujuk: Contoh: Toy Z_17 example only: centers 0 and 8; noise 3 gives distances [3,5], while noise 4 ties.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Perlunya verifikasi standar; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-20D; Pemakai: B37-21A; bekal: Perlunya verifikasi standar. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
</details>

<details>
<summary><h2>Bab 21: Batas keamanan dan parameter</h2></summary>
<p><strong>Catatan:</strong> Estimator lattice menghitung heuristic/model attacks dengan input dan scope tertentu; hasilnya bukan lower bound keamanan formal. Batas bab: Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Rujukan: R07-S08, R07-S10.</p>
<details>
<summary><h3>A. Input estimator</h3></summary>
<p><strong>Catatan:</strong> B37-21A — Input estimator: contoh exact terikat pada B37-21A-EX; fokusnya Estimator lattice menghitung heuristic/model attacks dengan input dan scope tertentu; hasilnya bukan lower bound keamanan formal. Batas kasus: Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Rujukan: R07-S08, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Input estimator.</p>
<h4>Poin bahasan</h4>
  <p>• Input estimator; • besaran yang diperiksa pada data bab: estimator_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Input estimator adalah subbab yang memeriksa input estimator dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Input estimator; besaran keluaran yang diamati ialah estimator_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Soal pembuka bab "Batas keamanan dan parameter": pada data terhitung bab ini diketahui estimator_executed=tidak. Tentukan production_parameter_recommended. Jawaban: tidak. Soal ini menjadi pintu masuk Input estimator dan data lengkapnya dikerjakan pada subbab-subbab berikutnya.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Jangan menyimpulkan Mengubah parameter set menjadi klaim hardness tanpa model attack, reduction dan margin.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-20E; Pemakai: B37-21B; bekal khas: Input estimator.. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>B. Model attack</h3></summary>
<p><strong>Catatan:</strong> B37-21B — Model attack: contoh exact terikat pada B37-21B-EX; fokusnya Estimator lattice menghitung heuristic/model attacks dengan input dan scope tertentu; hasilnya bukan lower bound keamanan formal. Batas kasus: Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Rujukan: R07-S08, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Model attack.</p>
<h4>Poin bahasan</h4>
  <p>• Model attack; • besaran yang diperiksa pada data bab: security_bits_reported.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini model attack diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: security_bits_reported, dalam rangka Model attack.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, security_bits_reported bernilai tidak. Sebagai latihan, hitunglah security_bits_reported dari data itu; kunci tidak. Fokusnya ialah Model attack. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Model attack: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-21A; Pemakai: B37-21C; bekal: Model attack. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>C. Heuristic versus proof</h3></summary>
<p><strong>Catatan:</strong> B37-21C — Heuristic versus proof: contoh exact terikat pada B37-21C-EX; fokusnya Estimator lattice menghitung heuristic/model attacks dengan input dan scope tertentu; hasilnya bukan lower bound keamanan formal. Batas kasus: Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Rujukan: R07-S08, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Heuristic versus proof.</p>
<h4>Poin bahasan</h4>
  <p>• Heuristic versus proof; • besaran terhitung yang diamati: heuristic_model_is_a_proof.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini heuristic versus proof diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Heuristic versus proof dan mengamati heuristic_model_is_a_proof.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran heuristic_model_is_a_proof pada data bab adalah tidak. Hitung sebagai latihan dan cocokkan dengan kunci tidak; subbab ini membacanya dari sudut Heuristic versus proof. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Heuristic versus proof.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-21B; Pemakai: B37-21D; bekal: Heuristic versus proof. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>D. Metadata parameter set</h3></summary>
<p><strong>Catatan:</strong> B37-21D — Metadata parameter set: contoh exact terikat pada B37-21D-EX; fokusnya Estimator lattice menghitung heuristic/model attacks dengan input dan scope tertentu; hasilnya bukan lower bound keamanan formal. Batas kasus: Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Rujukan: R07-S08, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Metadata parameter set.</p>
<h4>Poin bahasan</h4>
  <p>• Metadata parameter set; • pada data bab, yang diperiksa ialah production_parameter_recommended.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji metadata parameter set memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Metadata parameter set dan mengamati production_parameter_recommended.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan production_parameter_recommended pada data contoh bab. Kunci: tidak. Penekanannya terletak pada Metadata parameter set, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Metadata parameter set dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-21C; Pemakai: B37-21E; bekal: Metadata parameter set. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
<details>
<summary><h3>E. Klaim produksi yang dihindari</h3></summary>
<p><strong>Catatan:</strong> B37-21E — Klaim produksi yang dihindari: contoh exact terikat pada B37-21E-EX; fokusnya Estimator lattice menghitung heuristic/model attacks dengan input dan scope tertentu; hasilnya bukan lower bound keamanan formal. Batas kasus: Tidak menjalankan estimator; tidak memberi security bits atau rekomendasi parameter produksi. Rujukan: R07-S08, R07-S10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Klaim produksi yang dihindari.</p>
<h4>Poin bahasan</h4>
  <p>• Klaim produksi yang dihindari; • keluaran data bab yang ditanyakan: estimator_executed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah klaim produksi yang dihindari; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Klaim produksi yang dihindari dan mengamati estimator_executed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: estimator_executed. Pada contoh bab nilainya tidak — hitunglah sebagai latihan, kunci tidak. Data bab yang dirujuk: Contoh: Boundary: selected metadata names parameter sets, but no lattice estimator, attack model, cost output or production security.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Klaim produksi yang dihindari dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B37-21D; Pemakai: —; bekal: Klaim produksi yang dihindari. Sumber: FIPS 203 (2024), bagian ML-KEM.</p>
</details>
</details>
