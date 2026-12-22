<h1>Kompleks Simplicial dan Triangulasi</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> simpleks geometris dan independensi afine, kompleks simplicial geometris dan abstrak, realisasi geometris, subkompleks, rangka-k, bintang dan tautan, peta simplicial dan aproksimasi simplicial, triangulasi ruang topologis (lingkaran, bola, torus, pita Möbius, RP², dan botol Klein), karakteristik Euler kombinatoris, subdivisi barisentrik, kondisi link manifold, triangulasi minimum dan batas Heawood, kajian kasus T²_7, vektor-f, serta pengantar struktur data dan kompleks Čech/Vietoris–Rips. Homologi simplicial sebagai teori perhitungan berada di Buku 31; kompleks sel dan ruang CW berada di Buku 36; definisi manifold topologis umum berada di Buku 34; dan triangulasi diskrit pada bidang berada di cabang Geometri Buku 23.</p>

<p><strong>Daftar Pustaka Terverifikasi:</strong> (1) Munkres, J. R. (1984). <em>Elements of Algebraic Topology</em>. Addison-Wesley. ISBN 978-0-201-04586-4. (2) Hatcher, A. (2001). <em>Algebraic Topology</em>. Cambridge University Press. ISBN 978-0-521-79540-1. (3) Armstrong, M. A. (1983). <em>Basic Topology</em> (Undergraduate Texts in Mathematics). Springer-Verlag New York. ISBN 978-1-4419-2819-1. (4) Edelsbrunner, H. &amp; Harer, J. (2010). <em>Computational Topology: An Introduction</em>. American Mathematical Society. ISBN 978-0-8218-4925-5.</p>

<details>
<summary><h2>Bab 1: Gagasan Simpleks Geometris dan Independensi Afine</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan blok pembangun dasar topologi kombinatoris, yaitu simpleks-n di ruang Euclidean R^N, melalui independensi afine dan koordinat barisentrik.</p>

  <details>
  <summary><h3>A. Independensi afine dan posisi umum titik di R^N</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan himpunan titik independen secara afine {v_0, …, v_n} di R^N sebagai syarat agar rentang kombinasinya benar-benar berdimensi n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah sekumpulan titik di R^2 atau R^3 independen secara afine.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi vektor selisih v_1 − v_0, …, v_n − v_0 bebas linear; syarat maksimal n + 1 titik di R^n; perbandingan dengan bebas linear biasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik v_0, …, v_n ∈ R^N independen secara afine ⇔ {v_1 − v_0, …, v_n − v_0} bebas linear di R^N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pilih v_0 sebagai pangkal; (2) Bentuk vektor selisih u_i = v_i − v_0 untuk i = 1, …, n; (3) Susun sebagai kolom matriks M dan periksa apakah rank(M) = n (Munkres, 1984).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga titik v_0 = (0, 0), v_1 = (1, 0), dan v_2 = (0, 1) di R^2 independen secara afine karena u_1 = (1, 0) dan u_2 = (0, 1) memiliki determinan 1 ≠ 0. Sebaliknya, (0, 0), (1, 1), dan (2, 2) kolinear sehingga gagal independen afine. Latihan: uji independensi afine empat titik (1,0,0), (0,1,0), (0,0,1), dan (1,1,1) di R^3 (jawaban: ya, determinan matriks selisih bernilai −2 ≠ 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri proyektif atau ruang afine abstrak secara luas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak bagi definisi simpleks-n pada Subbab 1B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan independensi afine dengan bebas linear: titik (0, 0) membuat {v_0, v_1} selalu bergantung linear meski independen afine!</p>

  </details>

  <details>
  <summary><h3>B. Definisi simpleks-n geometris σ = [v_0, …, v_n]</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan simpleks-n sebagai selubung konveks dari n + 1 titik independen afine di R^N beserta dimensi dan verteksnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan definisi simpleks 0, 1, 2, dan 3 beserta jumlah verteks dan batasannya.</p>

  <h4>Poin bahasan</h4>
  <p>Simpleks-0 (titik), simpleks-1 (ruas garis), simpleks-2 (segitiga penuh), simpleks-3 (tetrahedron penuh); sifat kompak dan konveks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>σ = [v_0, …, v_n] = {∑_{i=0}^{n} t_i v_i : t_i ≥ 0, ∑_{i=0}^{n} t_i = 1} untuk {v_0, …, v_n} independen afine (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan ke-(n+1) verteks independen secara afine; (2) Tulis kombinasi konveks dengan bobot t_i ≥ 0 dan jumlah 1; (3) Verifikasi dim(σ) = n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk v_0 = (0, 0) dan v_1 = (2, 0), simpleks-1 adalah ruas garis {(2t_1, 0) : 0 ≤ t_1 ≤ 1}. Untuk n = 3, tetrahedron standar Δ^3 = [e_0, e_1, e_2, e_3] di R^4 memenuhi t_0 + t_1 + t_2 + t_3 = 1, t_i ≥ 0. Latihan: tentukan koordinat titik tengah segitiga standar [e_0, e_1, e_2] (jawaban: (1/3, 1/3, 1/3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada simpleks berdimensi hingga; tidak membahas simpleks berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat bagi definisi koordinat barisentrik (Subbab 1C) dan muka simpleks (Subbab 1D).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira segitiga kosong (keliling saja) adalah simpleks-2, padahal simpleks-2 adalah segitiga penuh beserta interiornya.</p>

  </details>

  <details>
  <summary><h3>C. Koordinat barisentrik dan sifat tunggalnya</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap titik x ∈ σ memiliki representasi koordinat barisentrik (t_0, …, t_n) yang tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung koordinat barisentrik suatu titik terhadap verteks segitiga atau tetrahedron.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti ketunggalan dari independensi afine; baricenter b(σ) = (1/(n+1)) ∑ v_i; pemetaan kontinu dari Δ^n ke σ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x = ∑_{i=0}^{n} t_i v_i dengan t_i ≥ 0, ∑_{i=0}^{n} t_i = 1; ketunggalan mengikuti ∑ (t_i − s_i)(v_i − v_0) = 0 ⇒ t_i = s_i (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Eliminasi t_0 = 1 − ∑_{i=1}^{n} t_i; (2) Selesaikan sistem linear ∑_{i=1}^{n} t_i (v_i − v_0) = x − v_0; (3) Periksa apakah semua t_i ≥ 0 untuk memastikan x ∈ σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga v_0 = (0, 0), v_1 = (3, 0), v_2 = (0, 3), titik x = (1, 1) memenuhi 3t_1 = 1 dan 3t_2 = 1, sehingga t_1 = 1/3, t_2 = 1/3, t_0 = 1/3 (baricenter). Latihan: tentukan koordinat barisentrik x = (1, 1/2) terhadap segitiga yang sama (jawaban: t_0 = 1/2, t_1 = 1/3, t_2 = 1/6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinat barisentrik umum untuk poligon tak berbentuk segitiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi teknis bagi subdivisi barisentrik di Bab 11 dan peta simplicial di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat t_i ≥ 0 sehingga menerima titik di luar segitiga sebagai anggota simpleks.</p>

  </details>

  <details>
  <summary><h3>D. Muka (face), muka sejati, interior terbuka, dan batas simpleks</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan muka-k dari simpleks-n sebagai selubung konveks subhimpunan tak kosong berukuran k + 1, serta menghitung jumlah total muka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung jumlah muka berdimensi k dari simpleks-n menggunakan koefisien binomial.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus jumlah muka-k adalah C(n + 1, k + 1); total muka tak kosong 2^{n+1} − 1; interior terbuka Int(σ) dengan semua t_i &gt; 0; batas ∂σ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah muka berdimensi k dari σ^n adalah C(n+1, k+1). Int(σ) = {∑ t_i v_i : t_i &gt; 0}; ∂σ = σ \ Int(σ) (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pilih k + 1 verteks dari n + 1 verteks yang tersedia; (2) Hitung C(n+1, k+1); (3) Verifikasi jumlah selang-seling ∑_{k=0}^{n} (−1)^k C(n+1, k+1) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tetrahedron σ^3 memiliki C(4, 1) = 4 verteks, C(4, 2) = 6 sisi, C(4, 3) = 4 muka segitiga, dan C(4, 4) = 1 sel-3; total 15 muka tak kosong. Batasnya ∂σ^3 adalah gabungan keempat segitiga muka (homeomorfik ke S²). Latihan: hitung jumlah muka-1 dan muka-2 dari 4-simpleks σ^4 (jawaban: C(5, 2) = 10 sisi dan C(5, 3) = 10 segitiga).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas muka dual pada politop Voronoi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk membangun definisi kompleks simplicial di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis C(n, k) alih-alih C(n + 1, k + 1) saat menghitung jumlah muka-k simpleks-n.</p>

  </details>

  <details>
  <summary><h3>E. Topologi standar pada simpleks dan sifat homeomorfik ke D^n</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa setiap simpleks-n yang diberi topologi subruang dari R^N bersifat kompak, terhubung, dan homeomorfik ke cakram tertutup D^n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memahami korespondensi antara Δ^n dengan D^n serta batas ∂Δ^n dengan bola S^{n-1}.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan radial dari baricenter b(Δ^n) ke batas ∂Δ^n; kekompakan sebagai subhimpunan tertutup dan terbatas di R^N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>σ^n ≅ Δ^n ≅ D^n dan ∂σ^n ≅ S^{n-1} untuk setiap n ≥ 1 (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Translasi titik pusat ke baricenter b = 0; (2) Gunakan norma Euclidean dan fungsi skala radial agar tiap sinar dari 0 memotong ∂σ^n tepat di satu titik; (3) Simpulkan bijeksi kontinu dari ruang kompak ke ruang Hausdorff adalah homeomorfisma.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga penuh σ^2 dengan topologi subruang R² kompak dan terbatas; tiap sinar dari baricenter (1/3, 1/3, 1/3) memotong keliling segitiga tepat sekali, memberikan homeomorfisma eksplisit σ^2 ≅ D^2 dan ∂σ^2 ≅ S^1. Latihan: sebutkan bentuk ∂σ^1 dan jelaskan mengapa ia homeomorfik ke S^0.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori umum homeomorfisma sudah dibahas di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari simpleks tunggal ke triangulasi bola dan manifold di Bab 6–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dua simpleks dengan dimensi berbeda (misal σ^1 dan σ^2) bisa homeomorfik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kompleks Simplicial Geometris dan Kompleks Abstrak</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan kedua sudut pandang utama: kompleks simplicial geometris di R^N dan kompleks simplicial abstrak berbasis teori himpunan.</p>

  <details>
  <summary><h3>A. Definisi dan dua aksioma kompleks simplicial geometris</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan koleksi K dari simpleks-simpleks di R^N yang memenuhi aksioma ketertutupan muka dan aksioma irisan bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah suatu gambar gabungan segitiga di R^2 merupakan kompleks simplicial yang sah.</p>

  <h4>Poin bahasan</h4>
  <p>Aksioma (1) jika σ ∈ K dan τ muka dari σ, maka τ ∈ K; Aksioma (2) jika σ_1, σ_2 ∈ K, maka σ_1 ∩ σ_2 = ∅ atau muka bersama keduanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K adalah kompleks simplicial geometris jika: (i) τ ≤ σ ∈ K ⇒ τ ∈ K; (ii) ∀ σ_1, σ_2 ∈ K, σ_1 ∩ σ_2 ∈ K ∪ {∅} (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cek apakah seluruh verteks dan sisi dari setiap segitiga sudah dimasukkan ke K; (2) Cek setiap pasangan simpleks di K: apakah irisannya kosong, satu titik verteks, satu sisi penuh, atau muka bersama; (3) Tolak jika ada titik-T atau tumpang tindih parsial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua segitiga yang bertemu di satu titik sudut membentuk kompleks sah (irisan adalah verteks bersama). Namun dua segitiga di mana titik sudut segitiga kedua jatuh di tengah sisi segitiga pertama (T-junction) GAGAL karena irisan bukan muka bersama! Latihan: tentukan apakah dua sisi berbeda yang memiliki kedua titik ujung yang sama sah dalam kompleks simplicial geometris (jawaban: tidak, karena irisannya dua titik terpisah bukan satu muka).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleks Δ (Delta-complexes) secara mendalam (hanya pembanding ringan di Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar sah/tidaknya setiap triangulasi di Bab 6–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima dua segitiga dengan T-junction atau dua sisi ganda (multigraf) sebagai kompleks simplicial.</p>

  </details>

  <details>
  <summary><h3>B. Ruang dasar (underlying space) |K| dan topologi lemah</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan polyhedron |K| = ⋃_{σ ∈ K} σ serta membandingkan topologi subruang R^N (saat K hingga) dengan topologi lemah (saat K tak hingga).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan kapan topologi subruang sama dengan topologi lemah pada |K|.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi topologi lemah: F tertutup di |K| ⇔ F ∩ σ tertutup di σ untuk semua σ ∈ K; kondisi lokal hingga (locally finite).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F ⊆ |K| tertutup dalam topologi lemah ⇔ ∀ σ ∈ K, F ∩ σ tertutup di σ. Jika K hingga (atau lokal hingga), topologi lemah = topologi subruang (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cek apakah K berhingga atau lokal hingga (tiap verteks hanya terlibat di hingga simpleks); (2) Bila hingga, gunakan langsung topologi subruang R^N; (3) Bila tak hingga dan tak lokal hingga, wajib gunakan topologi lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk buket tak terhitung ruas garis yang bertemu di satu titik asal 0 ∈ R², di topologi subruang R² barisan titik (1/n, 1/n^2) menuju 0, tetapi di topologi lemah himpunan satu titik per ruas bersifat tertutup! Jadi kedua topologi berbeda jika tidak lokal hingga. Latihan: buktikan bahwa jika K hingga, |K| kompak sebagai gabungan hingga himpunan kompak.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mendalam topologi CW lemah secara penuh menjadi milik Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar formal bagi definisi triangulasi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap kompleks simplicial tak hingga otomatis memiliki topologi subruang yang sama dengan topologi lemah.</p>

  </details>

  <details>
  <summary><h3>C. Dimensi kompleks dan kompleks murni (pure complex)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan dim(K) = max{dim(σ) : σ ∈ K} dan membedakan kompleks murni berdimensi n dari kompleks berdimensi campuran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan dimensi suatu kompleks dan mengidentifikasi simpleks maksimalnya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi dim(K); simpleks maksimal (facet); kompleks murni bila semua simpleks maksimal berdimensi sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>dim(K) = sup_{σ ∈ K} dim(σ); K murni berdimensi n jika ∀ σ ∈ K, ∃ τ ∈ K dengan dim(τ) = n dan σ ≤ τ (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Daftar semua simpleks maksimal yang tidak menjadi muka sejati simpleks lain; (2) Ambil dimensi terbesar sebagai dim(K); (3) Jika semua dimensi maksimal sama, K murni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tetrahedron kosong ∂Δ³ hanya terdiri atas 4 segitiga maksimal berdimensi 2, sehingga murni berdimensi 2. Sebaliknya, sebuah segitiga yang diberi satu 'ekor' ruas garis menempel pada satu sudutnya berdimensi 2 namun TIDAK murni karena ekor itu adalah simpleks maksimal berdimensi 1. Latihan: berikan contoh kompleks murni berdimensi 1 yang terhubung (jawaban: graf sederhana tanpa titik terpencil).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi politop konveks secara umum.</p>

  <h4>Keterkaitan</h4>
  <p>Penting saat mendefinisikan pseudomanifold murni di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kompleks murni berdimensi 2 harus berupa permukaan (padahal 3 segitiga yang bertemu di satu sisi bersama tetap murni berdimensi 2!).</p>

  </details>

  <details>
  <summary><h3>D. Kompleks simplicial abstrak (abstract simplicial complex)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kompleks simplicial abstrak 𝒦 sebagai keluarga subhimpunan tak kosong hingga dari himpunan verteks V yang tertutup di bawah pengambilan subhimpunan tak kosong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan kompleks simplicial dari data segitiga murni secara kombinatoris tanpa koordinat di R^N.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi 𝒦 ⊆ 𝒫_fin(V) \ {∅}; syarat τ ⊆ σ ∈ 𝒦 ∧ τ ≠ ∅ ⇒ τ ∈ 𝒦; konsep isomorfisma kombinatoris via bijeksi verteks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>𝒦 adalah kompleks simplicial abstrak pada V jika setiap σ ∈ 𝒦 hingga tak kosong, dan (∅ ≠ τ ⊆ σ ∈ 𝒦 ⇒ τ ∈ 𝒦) (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Daftarkan himpunan verteks V; (2) Tulis hanya simpleks maksimal (facet) untuk menghemat penulisan; (3) Ingat bahwa seluruh subhimpunan tak kosong dari tiap facet otomatis masuk ke 𝒦.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Batas segitiga ∂Δ² cukup ditulis lewat facetnya {{0,1}, {1,2}, {0,2}}, sehingga himpunan lengkapnya memiliki 3 verteks dan 3 sisi. Graf sederhana G = (V, E) otomatis adalah kompleks simplicial abstrak berdimensi ≤ 1! Latihan: tulis kompleks abstrak dari batas tetrahedron ∂Δ³ memakai keempat facetnya (jawaban: {{0,1,2}, {0,1,3}, {0,2,3}, {1,2,3}}).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hipergraf umum yang melanggar ketertutupan subhimpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan komputasi dan triangulasi torus/RP² tanpa koordinat Euclidean eksplisit.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa dalam kompleks abstrak tidak boleh ada dua sisi berbeda dengan pasangan verteks yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Skema verteks (vertex scheme) dan kesetaraan dengan kompleks geometris</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mengekstrak kompleks abstrak dari kompleks geometris K dengan hanya menyimpan himpunan verteks setiap simpleks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengonversi kompleks geometris menjadi abstrak dan memeriksa kapan dua kompleks abstrak isomorfik.</p>

  <h4>Poin bahasan</h4>
  <p>Konstruksi skema verteks 𝒦(K); definisi isomorfisma φ: V_1 → V_2 dengan σ ∈ 𝒦_1 ⇔ φ(σ) ∈ 𝒦_2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K_1 ≅ K_2 secara simplicial ⇔ skema verteks 𝒦(K_1) dan 𝒦(K_2) isomorfik (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Beri label unik tiap verteks K; (2) Ganti setiap simpleks [v_0, …, v_k] dengan himpunan {v_0, …, v_k}; (3) Untuk isomorfisma, cari bijeksi verteks yang memetakan facet ke facet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua segitiga penuh di R² maupun di R^10 memiliki skema verteks yang isomorfik dengan {{0, 1, 2}}, sehingga secara topologis sama. Latihan: tunjukkan bahwa graf lintasan P_3 ({0,1},{1,2}) tidak isomorfik dengan siklus C_3 ({0,1},{1,2},{0,2}) karena jumlah simpleksnya berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi arah balik (realisasi geometris) dibahas penuh di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 3 (Realisasi Geometris).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka dua kompleks yang punya jumlah verteks dan sisi sama pasti isomorfik (padahal struktur insidensinya bisa berbeda!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Realisasi Geometris dan Teorema Penyematan Standar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa setiap kompleks simplicial abstrak dapat diwujudkan secara geometris di ruang Euclidean R^N, termasuk batas dimensi klasik 2d + 1.</p>

  <details>
  <summary><h3>A. Konstruksi realisasi geometris |𝒦| di R^V</h3></summary>

  <p><strong>Catatan:</strong> Membangun realisasi geometris kanonik dari kompleks simplicial abstrak hingga 𝒦 berverteks n di dalam R^n dengan memetakan verteks ke basis baku e_i.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mewujudkan sembarang kompleks abstrak berverteks hingga sebagai subkompleks dari simpleks standar Δ^{n-1}.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan v_i ↦ e_i ∈ R^n; realisasi |𝒦| = ⋃_{σ ∈ 𝒦} conv{e_i : v_i ∈ σ}; ketunggalan hingga homeomorfisma.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika |V| = n, setiap 𝒦 pada V terealisasi sebagai subkompleks dari Δ^{n-1} ⊂ R^n (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Urutkan verteks V = {v_1, …, v_n}; (2) Petakan v_i ke vektor basis baku e_i ∈ R^n; (3) Untuk setiap simpleks σ ∈ 𝒦, bentuk selubung konveks dari {e_i : v_i ∈ σ}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kompleks abstrak siklus C_4 = {{1,2},{2,3},{3,4},{4,1}} memiliki 4 verteks, sehingga realisasi kanoniknya hidup di dalam Δ^3 ⊂ R^4 sebagai 4 dari 6 sisi tetrahedron. Tentu ia juga dapat digambar di R^2 sebagai keliling persegi. Latihan: berapa dimensi ruang Euclidean kanonik untuk realisasi torus minimum 7 verteks? (jawaban: R^7, atau di dalam hiperbidang Δ^6 berdimensi 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas realisasi geometris kompleks tak hingga secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi arah balik dari skema verteks (Bab 2E).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap kompleks abstrak 2-dimensi pasti bisa disematkan di R^2 atau R^3 tanpa perpotongan diri.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Penyematan Menger–Nöbeling / 2d + 1 (pernyataan)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan teorema klasik bahwa setiap kompleks simplicial abstrak berdimensi hingga d (dan terhitung) dapat direalisasikan secara geometris di dalam R^{2d+1}.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung dimensi Euclidean minimum yang dijamin cukup untuk merealisasikan kompleks berdimensi d.</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan batas 2d + 1; kasus d = 1 → R^3 (graf tak planar); kasus d = 2 → R^5 (bidang proyektif/botol Klein).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kompleks simplicial berdimensi d (terhitung) dapat disematkan secara linear sepotong-sepotong ke R^{2d+1} (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan dimensi d = dim(𝒦); (2) Hitung 2d + 1; (3) Letakkan verteks-verteks pada kurva momen t ↦ (t, t^2, …, t^{2d+1}) untuk menjamin posisi umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 1, setiap graf sederhana terhitung (termasuk K_5 dan K_{3,3} yang tidak planar!) dapat disematkan tanpa perpotongan di R^{2(1)+1} = R^3. Untuk d = 2, kompleks 2-dimensi dijamin bebas perpotongan diri di R^5 (bahkan RP^2 dan botol Klein tidak dapat disematkan di R^3, namun masuk di R^4 dan dijamin di R^5). Latihan: berapa dimensi R^N yang dijamin teorema ini untuk kompleks berdimensi d = 3? (jawaban: 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh teorema untuk d umum menggunakan aljabar determinan Vandermonde (dijelaskan singkat di Subbab 3C).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara konseptual mengapa ruang abstrak seperti RP² di Bab 9 perlu dibangun secara kombinatoris.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas 2d + 1 selalu merupakan dimensi *terkecil* yang mungkin (padahal torus 2-dimensi cukup disematkan di R^3!).</p>

  </details>

  <details>
  <summary><h3>C. Kurva momen dan posisi umum di R^N</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa titik-titik berbeda pada kurva momen γ(t) = (t, t^2, …, t^N) selalu memiliki sifat bahwa setiap N + 1 titik independen secara afine.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan posisi umum 4 titik berbeda pada kurva kubik (t, t^2, t^3) di R^3 memakai determinan Vandermonde.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi γ(t) = (t, t^2, …, t^N); determinan Vandermonde ∏_{i &lt; j} (t_j − t_i) ≠ 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk t_0 &lt; t_1 &lt; … &lt; t_N, titik γ(t_i) = (t_i, t_i^2, …, t_i^N) independen secara afine di R^N (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun matriks (N + 1) × (N + 1) dengan baris [1, t_i, t_i^2, …, t_i^N]; (2) Gunakan rumus determinan Vandermonde; (3) Karena semua t_i berbeda, determinan tak nol, jadi tidak ada N + 1 titik terletak pada satu hiperbidang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R^3, ambil 4 titik pada (t, t^2, t^3) untuk t = 0, 1, 2, 3: determinan Vandermonde-nya adalah (1−0)(2−0)(3−0)(2−1)(3−1)(3−2) = 1·2·3·1·2·1 = 12 ≠ 0, sehingga keempat titik membentuk tetrahedron non-degenerat! Latihan: hitung determinan Vandermonde untuk t = 0, 1, 2 di R^2 (jawaban: 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas stabilitas numerik matriks Vandermonde berorde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi metode konstruktif langsung untuk membuktikan Teorema Penyematan 2d + 1 (Subbab 3B) (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih titik-titik di kurva lingkaran datar di R^3 (yang semua koplanar sehingga gagal posisi umum).</p>

  </details>

  <details>
  <summary><h3>D. Realisasi non-planar: graf K_5 dan K_{3,3}</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa kompleks 1-dimensi K_5 dan K_{3,3} gagal disematkan di R^2 (planaritas) tetapi sah secara abstrak dan mudah disematkan di R^3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan kegagalan penyematan di R^2 dari keabsahan struktur kompleks simplicial abstrak.</p>

  <h4>Poin bahasan</h4>
  <p>K_5 (5 verteks, 10 sisi) dan K_{3,3} (6 verteks, 9 sisi); ketidaksamaan planar e ≤ 3v − 6; contoh koordinat di R^3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf planar sederhana terhubung dengan v ≥ 3: e ≤ 3v − 6 (dan bila tanpa segitiga, e ≤ 2v − 4) (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung v dan e; (2) Uji pertidaksamaan e ≤ 3v − 6 (atau 2v − 4 bila bipartit); (3) Bila dilanggar, graf tidak bisa disematkan di R^2 tanpa perpotongan sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada K_5, v = 5 dan e = 10, padahal 3v − 6 = 9 &lt; 10, sehingga K_5 tak planar. Pada K_{3,3} (bipartit, bebas segitiga), v = 6 dan e = 9, padahal 2v − 4 = 8 &lt; 9, sehingga K_{3,3} tak planar. Namun keduanya mudah diwujudkan di R^3 dengan kurva momen! Latihan: buktikan bahwa graf K_4 (v = 4, e = 6) planar dan gambarkan realisasi simplicial-nya di R^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Kuratowski berada di teori graf / Matematika Diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat intuitif sebelum menghitung karakteristik Euler di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa sebuah graf yang tak planar bukan merupakan kompleks simplicial yang sah.</p>

  </details>

  <details>
  <summary><h3>E. Realisasi geometris yang berbeda secara metrik namun homeomorfik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa satu kompleks abstrak 𝒦 dapat memiliki banyak realisasi geometris yang panjang sisinya berbeda, namun semuanya homeomorfik secara kanonik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan peta linear sepotong-sepotong yang menghubungkan dua realisasi dari kompleks abstrak yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Korespondensi x = ∑ t_i v_i ↦ ∑ t_i w_i; sifat bijektif, kontinu, dan invers kontinu (linear pada tiap simpleks).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika |K_1| dan |K_2| dua realisasi dari 𝒦 yang sama, maka φ: ∑ t_i v_i ↦ ∑ t_i w_i adalah homeomorfisma (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Identifikasi isomorfisma verteks v_i ↦ w_i; (2) Perluas secara linear pada koordinat barisentrik di setiap simpleks; (3) Gunakan Lema Penempelan (atau sifat topologi lemah) untuk menyimpulkan kontinuitas dua arah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga sama sisi dan segitiga siku-siku adalah dua realisasi berbeda dari {{0, 1, 2}}; keduanya terhubung oleh peta afine tunggal yang melestarikan koordinat barisentrik (t_0, t_1, t_2). Latihan: jelaskan mengapa dua kompleks abstrak isomorfik selalu menghasilkan polyhedron yang homeomorfik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi isometri atau geometri diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin bahwa invarian topologis seperti χ(|𝒦|) hanya bergantung pada 𝒦, bukan pilihan penyematannya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panjang sisi atau besar sudut mempengaruhi sifat topologis suatu realisasi simplicial.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Subkompleks, Rangka-k (k-Skeleton), Bintang, dan Tautan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas anatomi lokal di sekitar verteks dan simpleks di dalam suatu kompleks K: subkompleks, rangka-k, bintang (star), bintang tertutup, dan tautan (link).</p>

  <details>
  <summary><h3>A. Subkompleks dan subkompleks penuh (full subcomplex)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan subkompleks L ⊆ K serta subkompleks penuh yang terinduksi oleh himpunan verteks W ⊆ V(K).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah suatu subkoleksi L ⊆ K membentuk subkompleks dan menentukan subkompleks penuh dari W.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi subkompleks (tertutup di bawah muka); sifat |L| tertutup di |K|; definisi subkompleks penuh (σ ∈ L ⇔ semua verteks σ di W).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L ⊆ K subkompleks ⇔ (τ ≤ σ ∈ L ⇒ τ ∈ L). Subkompleks penuh atas W: K[W] = {σ ∈ K : V(σ) ⊆ W} (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa apakah semua muka setiap anggota L ada di L; (2) Untuk subkompleks penuh atas W, ambil semua simpleks K yang seluruh verteksnya berada di W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada batas tetrahedron ∂Δ³, himpunan semua sisi dan verteksnya membentuk subkompleks (rangka-1). Jika kita ambil W = {0, 1, 2}, subkompleks penuhnya adalah segitiga penuh [0, 1, 2], bukan sekadar kelilingnya. Latihan: berikan contoh subkompleks pada Δ² yang memuat ketiga verteks {0, 1, 2} tetapi BUKAN subkompleks penuh (jawaban: batas ∂Δ²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subkompleks asiklis untuk aljabar homologi.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat bagi rangka-k (Subbab 4B) dan definisi pasangan (K, L) di homologi relatif (Buku 31).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan verteks ujung ketika membentuk subkompleks dari sekumpulan sisi.</p>

  </details>

  <details>
  <summary><h3>B. Rangka-k (k-skeleton) K^(k)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan K^(k) = {σ ∈ K : dim(σ) ≤ k} dan menjelaskan peran K^(0) (verteks) serta K^(1) (graf dasar).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengekstrak K^(0), K^(1), dan K^(2) dari kompleks berdimensi lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Rantai inklusi K^(0) ⊆ K^(1) ⊆ … ⊆ K^(n) = K; K^(1) sebagai graf dasar dari kompleks; fakta K^(k) selalu subkompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K^(k) = {σ ∈ K : dim(σ) ≤ k} (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Saring semua simpleks dalam K yang berdimensi paling besar k; (2) Verifikasi ketertutupan muka otomatis terpenuhi karena muka berdimensi ≤ dimensi simpleks induknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tetrahedron penuh K = Δ³: K^(0) terdiri atas 4 titik, K^(1) adalah graf lengkap K_4 (4 verteks, 6 sisi), K^(2) = ∂Δ³ homeomorfik ke S², dan K^(3) = Δ³. Latihan: tentukan K^(1) untuk sebuah oktahedron berongga (jawaban: graf 6 verteks, 12 sisi di mana tiap verteks berderajat 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kerangka CW umum (Buku 36).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa baku untuk menjelaskan konstruksi berjenjang di Buku 36 (Ruang CW).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira K^(1) hanya berisi sisi tanpa memasukkan verteks K^(0).</p>

  </details>

  <details>
  <summary><h3>C. Bintang terbuka St(v) dan bintang tertutup St̄(v)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan bintang terbuka St(v) (gabungan interior terbuka semua simpleks yang memuat v) dan penutupnya St̄(v) sebagai subkompleks lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggambar dan menuliskan St(v) dan St̄(v) untuk verteks di permukaan segitiga maupun di batas.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan St(v) (terbuka di |K|, bukan subkompleks) vs St̄(v) (tertutup di |K|, selalu subkompleks); sifat {St(v)}_{v ∈ V} membentuk liputan terbuka |K|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>St(v) = ⋃ {Int(σ) : σ ∈ K, v ∈ σ}; St̄(v) = ⋃ {σ : σ ∈ K, v ∈ σ} (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Kumpulkan semua simpleks σ ∈ K yang memuat verteks v; (2) Gabungan interior terbukanya adalah St(v); (3) Gabungan simpleks penuh beserta semua mukanya adalah St̄(v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grid segitiga datar di sekitar verteks dalam v yang dikelilingi 6 segitiga, St̄(v) adalah heksagon penuh berisi 6 segitiga, 6 sisi radial, 6 sisi keliling, dan 7 verteks; sedangkan St(v) adalah heksagon itu tanpa sisi-sisi kelilingnya. Latihan: tentukan St̄(v) pada verteks sudut segitiga tunggal Δ² (jawaban: seluruh Δ²!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kontraktibilitas bintang melalui teori homotopi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama dalam pembuktian kondisi link manifold (Bab 12) dan Teorema Aproksimasi Simplicial (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan bintang terbuka St(v) dengan subkompleks tertutup St̄(v).</p>

  </details>

  <details>
  <summary><h3>D. Tautan (link) Lk(v) dan Lk(σ)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan tautan Lk(v) = {τ ∈ St̄(v) : v ∉ τ} dan perluasannya Lk(σ) untuk simpleks σ berdimensi positif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung Lk(v) pada batas, interior permukaan, dan simpul tunggal (non-manifold).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Lk(v) = Cl(St(v)) \ St(v); hubungan Lk(v) sebagai batas lokal; definisi join v * Lk(v) = St̄(v).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lk(σ) = {τ ∈ K : τ ∩ σ = ∅ dan τ ∪ σ ∈ K} (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil semua simpleks yang memuat σ; (2) Hapus semua verteks σ dari tiap simpleks tersebut; (3) Sisanya membentuk subkompleks Lk(σ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada verteks dalam v di bidang ber-triangulasi heksagonal, Lk(v) adalah siklus 6 verteks (≅ S¹). Pada verteks di batas cakram D², Lk(v) adalah lintasan (≅ [0, 1]). Pada simpul dua segitiga yang bertemu hanya di satu verteks v, Lk(v) adalah dua ruas garis terpisah (bukan S¹ maupun D¹!). Latihan: hitung Lk(v) untuk satu verteks pada batas tetrahedron ∂Δ³ (jawaban: batas segitiga ∂Δ² ≅ S¹).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas link dalam kategori PL-manifold tingkat riset.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan uji geometris utama pada Bab 12 (Triangulasi Manifold vs Non-Manifold).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap verteks pada kompleks murni 2-dimensi pasti memiliki Lk(v) homeomorfik ke S¹.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan anatomi lokal pada oktahedron ∂β³</h3></summary>

  <p><strong>Catatan:</strong> Mengintegrasikan subkompleks, rangka-k, St(v), St̄(v), dan Lk(v) dalam satu perhitungan utuh pada permukaan oktahedron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung seluruh besaran anatomi lokal secara konsisten tanpa kehilangan muka mana pun.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur 6 verteks (±e_1, ±e_2, ±e_3), 12 sisi, 8 segitiga; pengecekan Lk(e_1) = siklus 4 verteks (±e_2, ±e_3).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Oktahedron memiliki f_0 = 6, f_1 = 12, f_2 = 8; tiap verteks berderajat 4 dan tiap sisi berada di 2 segitiga (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Daftar semua simpleks yang memuat e_1; (2) Buang e_1 dari tiap simpleks untuk mendapatkan Lk(e_1); (3) Verifikasi jumlah simpleks pada St̄(e_1): 5 verteks, 8 sisi, 4 segitiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada oktahedron, untuk v = e_1: terdapat 4 segitiga yang memuat e_1 (yaitu [e_1, ±e_2, ±e_3]), sehingga St̄(e_1) terdiri atas 4 segitiga sisi miring piramida (4 sisi radial + 4 sisi alas = 8 sisi, 5 verteks). Tautannya Lk(e_1) adalah persegi kosong dengan 4 verteks (+e_2, +e_3, −e_2, −e_3) dan 4 sisi (≅ S¹)! Latihan: hitung Lk(s) untuk satu sisi s = [e_1, e_2] (jawaban: dua titik {+e_3, −e_3} ≅ S⁰).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simetri grup oktahedral.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi ruang S² sebelum masuk ke triangulasi bola di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi alas oktahedron seolah-olah ikut menjadi bagian dari interior bintang terbuka St(e_1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peta Simplicial dan Teorema Aproksimasi Simplicial (Ringkas)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan peta simplicial sebagai peta struktur alami antar kompleks serta menyajikan ringkasan konseptual Teorema Aproksimasi Simplicial.</p>

  <details>
  <summary><h3>A. Definisi peta verteks dan peta simplicial f: K → L</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan peta verteks φ: V(K) → V(L) yang mengirim himpunan verteks setiap simpleks K ke himpunan verteks suatu simpleks L, serta perluasan linearnya |φ|: |K| → |L|.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah suatu pemetaan verteks dapat diperluas menjadi peta simplicial.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat {v_0, …, v_k} ∈ K ⇒ φ({v_0, …, v_k}) ∈ L; perhatikan φ boleh tidak injektif (kolaps dimensi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: |K| → |L| simplicial ⇔ f dipicu oleh peta verteks φ: V(K) → V(L) dengan f(∑ t_i v_i) = ∑ t_i φ(v_i) (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa gambar himpunan verteks tiap simpleks maksimal K; (2) Pastikan himpunan gambar (setelah menghapus duplikat) merupakan simpleks valid di L; (3) Perluas secara linear pada koordinat barisentrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil K = Δ² berverteks {0, 1, 2} dan L = Δ¹ berverteks {a, b}. Peta φ(0) = a, φ(1) = a, φ(2) = b mengirim {0, 1, 2} ke {a, b} ∈ L, sehingga sah sebagai peta simplicial (mengempiskan segitiga menjadi ruas garis)! Sebaliknya, pada K = Δ² ke L = ∂Δ² (tanpa segitiga penuh), identitas pada {0, 1, 2} BUKAN peta simplicial karena {0, 1, 2} ∉ ∂Δ². Latihan: periksa apakah dua sisi bersebelahan di C_4 dapat dipetakan ke satu sisi C_3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homomorfisma rantai yang diinduksi peta simplicial (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan sifat struktur kompleks abstrak (Bab 2) dengan peta kontinu (Buku 09).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa peta verteks φ harus injektif agar sah sebagai peta simplicial.</p>

  </details>

  <details>
  <summary><h3>B. Kontinuitas dan sifat komposisi peta simplicial</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap peta simplicial |φ|: |K| → |L| selalu kontinu dan komposisi dua peta simplicial tetap simplicial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas |φ| pada tiap simpleks lalu menyatukannya lewat Lema Penempelan / topologi lemah.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas linear pada tiap simpleks σ; sifat |ψ ∘ φ| = |ψ| ∘ |φ|; isomorfisma simplicial sebagai homeomorfisma.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ: K → L dan ψ: L → M peta simplicial, maka ψ ∘ φ: K → M simplicial dan |ψ ∘ φ| = |ψ| ∘ |φ| (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pada tiap simpleks σ ∈ K, |φ| terbatas menjadi peta afine (jelas kontinu); (2) Karena K diberi topologi lemah (atau hingga), |φ| kontinu secara global; (3) Verifikasi komposisi langsung pada verteks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika K adalah Δ² dan L adalah Δ¹ dengan φ(0) = φ(1) = a, φ(2) = b, maka pada koordinat barisentrik |φ|(t_0, t_1, t_2) = (t_0 + t_1, t_2), yang jelas linear dan kontinu. Latihan: buktikan bahwa jika φ: K → L adalah bijeksi verteks yang mengirim σ ∈ K ⇔ φ(σ) ∈ L, maka |φ| adalah homeomorfisma.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur kategori formal sSet (himpunan simplicial).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa kompleks simplicial dan peta simplicial membentuk kerangka kerja diskrit yang selaras dengan topologi kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah ψ(φ(σ)) tetap valid di M saat menyusun argumen komposisi.</p>

  </details>

  <details>
  <summary><h3>C. Konsep aproksimasi simplicial g dari peta kontinu f</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kapan peta simplicial g: |K| → |L| menjadi aproksimasi simplicial bagi peta kontinu f: |K| → |L| melalui kondisi bintang f(St_K(v)) ⊆ St_L(g(v)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memeriksa kondisi bintang (star condition) untuk memvalidasi aproksimasi simplicial.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat bintang ∀ v ∈ V(K), f(St_K(v)) ⊆ St_L(g(v)); sifat pembawa (carrier): bila f(x) ∈ Int(τ), maka g(x) ∈ τ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>g simplicial adalah aproksimasi simplicial dari f kontinu ⇔ ∀ v ∈ V(K), f(St_K(v)) ⊆ St_L(g(v)) (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk setiap verteks v ∈ K, tentukan citra f(St_K(v)); (2) Cari verteks w ∈ L sedemikian sehingga f(St_K(v)) ⊆ St_L(w); (3) Tetapkan g(v) = w; (4) Verifikasi bahwa g benar-benar peta simplicial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau f: C_4 → C_4 sebagai rotasi kecil sebesar 10° berlawanan arah jarum jam pada siklus 4 verteks. Untuk tiap verteks v, f(St(v)) masih masuk ke dalam St(v) kecuali jika kita memutar cukup besar sehingga ujung busur keluar dari St(v); pada kasus tersebut, domain perlu dihaluskan (misalnya menjadi C_8) agar kondisi bintang terpenuhi. Latihan: buktikan bahwa jika f sudah berupa peta simplicial, maka f adalah aproksimasi simplicial dari dirinya sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti homotopi garis lurus f ≃ g hanya disinggung ringkas sebagai motivasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa subdivisi barisentrik (Bab 11) dibutuhkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa aproksimasi simplicial g selalu ada tanpa perlu menghaluskan domain K terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>D. Pernyataan Teorema Aproksimasi Simplicial</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan teorema fundamental: jika K hingga dan f: |K| → |L| kontinu, maka ada m ≥ 0 dan peta simplicial g: sd^m(K) → L yang merupakan aproksimasi simplicial dari f.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami syarat kekompakan (K hingga) dan peran iterasi subdivisi barisentrik sd^m(K) dalam teorema.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat liputan terbuka {f⁻¹(St_L(w))}; bilangan Lebesgue λ pada ruang metrik kompak |K|; pemilihan m sehingga mesh(sd^m(K)) &lt; λ/2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K hingga, f: |K| → |L| kontinu ⇒ ∃ m ∈ N dan g: sd^m(K) → L simplicial dengan g aproksimasi dari f (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bentuk liputan terbuka 𝒰 = {f⁻¹(St_L(w)) : w ∈ V(L)} pada |K|; (2) Cari bilangan Lebesgue λ &gt; 0 bagi 𝒰; (3) Pilih m sehingga diameter setiap simpleks di sd^m(K) kurang dari λ/2; (4) Terapkan kondisi bintang untuk menentukan g(v).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai ilustrasi konkret: untuk peta f: [0, 1] → [0, 1] dengan f(x) = x² (K = L = Δ¹), liputan terbuka bintangnya adalah St(0) = [0, 1) dan St(1) = (0, 1]. Cukup m = 1 subdivisi di titik 1/2: St(0) = [0, 1/2) memiliki citra [0, 1/4) ⊆ [0, 1) = St(0), St(1/2) = (0, 1) memiliki citra (0, 1) ⊆ St(0), dan St(1) = (1/2, 1] memiliki citra (1/4, 1] ⊆ St(1)! Latihan: sebutkan mengapa hipotesis K hingga (atau kompak) dipakai untuk menjamin adanya bilangan Lebesgue λ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan efek induksi homotopi pada homologi (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 dengan Bab 11 (Subdivisi Barisentrik).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa diameter bintang St(v) paling besar dua kali diameter simpleks (sehingga syaratnya mesh &lt; λ/2, bukan &lt; λ).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan batas peta simplicial vs peta kontinu umum</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan perbedaan antara sifat diskrit-kombinatoris peta simplicial dengan fleksibilitas peta kontinu umum serta mengapa keduanya saling melengkapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan minimal dua keunggulan dan dua keterbatasan metode simplicial dibanding metode topologi titik-himpunan.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan jumlah peta (hingga antara K, L hingga vs tak hingga peta kontinu); komputabilitas vs kebutuhan penghalusan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk K, L berhingga, himpunan peta simplicial K → L selalu berhingga (maksimal |V(L)|^{|V(K)|}).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung batas atas jumlah peta simplicial sebagai |V(L)|^{|V(K)|}; (2) Bandingkan dengan kardinalitas peta kontinu |K| → |L|; (3) Simpulkan peran aproksimasi simplicial sebagai jembatan dari kontinu ke hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Antara C_3 dan C_3 hanya ada paling banyak 3³ = 27 peta verteks (dan lebih sedikit lagi yang simplicial), padahal ada tak terhitung banyaknya peta kontinu S¹ → S¹! Inilah alasan utama kekuatan komputasional kompleks simplicial (Edelsbrunner &amp; Harer, 2010). Latihan: hitung batas atas jumlah peta verteks dari batas segitiga C_3 ke dirinya sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perspektif ringkas; tidak membahas grup homotopi π_n(S^n).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian fondasi simplicial sebelum beralih ke triangulasi ruang di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap peta kontinu f: S¹ → S¹ dapat langsung ditulis sebagai peta simplicial pada C_3 tanpa subdivisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Gagasan Triangulasi Ruang Topologis dan Polyhedron</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan triangulasi secara presisi sebagai pasangan (K, h) dengan h: |K| → X berupa homeomorfisma, serta membedakannya dari dekomposisi sel atau Δ-kompleks.</p>

  <details>
  <summary><h3>A. Definisi formal triangulasi (K, h) ruang topologi X</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan triangulasi ruang topologi X sebagai kompleks simplicial K beserta homeomorfisma h: |K| → X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan pasangan (K, h) untuk ruang sederhana dan menjelaskan syarat penuh h sebagai homeomorfisma.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi ruang triangulabel (triangulable); syarat K kompleks simplicial valid dan h: |K| → X homeomorfisma; ketidaktunggalan triangulasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi dari X adalah pasangan (K, h) dengan K kompleks simplicial dan h: |K| → X homeomorfisma (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bangun kompleks simplicial K yang memenuhi kedua aksioma Bab 2A; (2) Definisikan peta bijektif kontinu h: |K| → X; (3) Buktikan h⁻¹ kontinu (sering kali cukup pakai sifat kompak ke Hausdorff).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = S¹, ambil K = C_3 = ∂Δ² (3 verteks, 3 sisi) dan h memproyeksikan titik-titik keliling segitiga sama sisi secara radial ke lingkaran satuan S¹. Karena K kompak, S¹ Hausdorff, dan h bijektif kontinu, h adalah homeomorfisma! Latihan: jelaskan mengapa X = R dapat ditriangulasi dengan K tak hingga lokal hingga (verteks di Z, sisi [n, n+1]).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dugaan Hauptvermutung atau manifold tak triangulabel berdimensi 4 (Freedman/Casson).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi payung bagi seluruh kajian triangulasi di Bab 7, 8, dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar beberapa segitiga melengkung pada suatu permukaan tanpa memeriksa apakah skema verteksnya benar-benar kompleks simplicial valid.</p>

  </details>

  <details>
  <summary><h3>B. Polyhedron dan ketidaktunggalan triangulasi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa satu ruang X yang sama dapat memiliki tak hingga banyaknya triangulasi berbeda (C_3, C_4, C_5, … untuk S¹).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami bahwa triangulasi bukan bagian intrinsik dari X, melainkan struktur tambahan pada X.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan triangulasi berbeda dari [0, 1] dan S¹; pengenalan istilah 'polyhedron' bagi ruang yang triangulabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika (K, h) triangulasi X, maka untuk setiap subdivisi K' dari K, (K', h) juga triangulasi X (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Mulai dari satu triangulasi valid (K, h); (2) Tambahkan satu verteks baru di tengah salah satu sisi atau muka dan bagi ulang secara konsisten; (3) Pastikan jumlah verteks, sisi, dan muka berubah tetapi ruang topologinya tetap homeomorfik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selang tertutup [0, 1] dapat ditriangulasi dengan 1 sisi (2 verteks), 2 sisi (3 verteks), atau n sisi (n + 1 verteks). Demikian pula lingkaran S¹ dapat ditriangulasi oleh siklus C_n untuk setiap n ≥ 3. Latihan: tunjukkan bahwa tidak ada triangulasi S¹ yang hanya memiliki 2 verteks.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekuivalensi PL (piecewise-linear).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan subdivisi (Bab 11) dan triangulasi minimum (Bab 13–14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua triangulasi berbeda dari ruang yang sama harus memiliki jumlah verteks dan sisi yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan triangulasi simplicial dengan Δ-kompleks dan CW-kompleks</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan syarat ketat triangulasi simplicial (setiap simpleks ditentukan tunggal oleh himpunan verteksnya) dengan konstruksi lebih longgar Δ-kompleks dan CW-kompleks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa persegi torus 1 muka dengan sisi berlawanan diidentifikasi BUKAN triangulasi simplicial.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat identifikasi sisi pada Δ-kompleks dan CW-kompleks; contoh torus 1 verteks 2 sisi 1 muka (CW) vs torus 7 verteks (simplicial).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kompleks simplicial: (i) tidak boleh ada loop (1 verteks); (ii) tidak boleh ada dua sisi dengan pasangan verteks sama; (iii) dua segitiga berbagi paling banyak satu sisi penuh (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa apakah ada dua verteks dari satu segitiga yang teridentifikasi sama; (2) Periksa apakah ada dua sisi berbeda berbagi kedua titik ujung; (3) Jika ada, gambar itu adalah Δ-kompleks atau CW-kompleks, bukan triangulasi simplicial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Torus yang dibentuk dari satu persegi dengan identifikasi a b a⁻¹ b⁻¹ dan satu diagonal menjadi 2 segitiga hanya punya 1 verteks, 3 sisi, dan 2 segitiga — ini adalah Δ-kompleks yang sangat efisien (dipakai di homologi!), namun GAGAL menjadi triangulasi simplicial karena ketiga sisi berupa loop! Latihan: periksa apakah 1 segitiga dengan ketiga titik sudut diidentifikasi ke satu titik membentuk kompleks simplicial (jawaban: tidak).</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian penuh CW-kompleks berada di Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan paling umum saat mahasiswa mengerjakan Bab 8 (Torus) dan Bab 9 (RP²).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut dekomposisi torus 2 segitiga dari persegi tunggal sebagai 'triangulasi simplicial'.</p>

  </details>

  <details>
  <summary><h3>D. Contoh ruang yang tidak dapat ditriangulasi</h3></summary>

  <p><strong>Catatan:</strong> Menyebutkan contoh ruang topologi sederhana yang gagal memiliki triangulasi karena melanggar sifat lokal kompak atau keterhubungan lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengenali syarat perlu dasar agar suatu ruang dapat ditriangulasi (Hausdorff, terhubung lokal, dan sebagainya).</p>

  <h4>Poin bahasan</h4>
  <p>Ruang non-Hausdorff (garis dua asal); ruang Cantor (tidak terhubung lokal? tidak, diskrit lokal tapi bukan CW); kurva sinus topolog (gagal terhubung lokal).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap polyhedron |K| (topologi lemah) bersifat Hausdorff dan terhubung lokal (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uji sifat Hausdorff pada X; (2) Uji apakah tiap titik memiliki lingkungan terhubung lintasan lokal; (3) Jika salah satu gagal, X tidak mungkin triangulabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kurva sinus topolog T = {(x, sin(1/x)) : x &gt; 0} ∪ ({0} × [−1, 1]) di R² bersifat kompak dan terhubung, namun tidak terhubung lokal di titik (0, 0). Karena setiap |K| selalu terhubung lokal, T tidak dapat ditriangulasi! Latihan: jelaskan mengapa ruang Sierpiński {0, 1} tidak dapat ditriangulasi (petunjuk: bukan Hausdorff).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksistensi 4-manifold kompak tak triangulabel (tingkat riset).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas jangkauan metode triangulasi dalam topologi umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap subruang kompak dari R² pasti dapat ditriangulasi.</p>

  </details>

  <details>
  <summary><h3>E. Triangulasi ruang dengan batas (cakram D², silinder, annulus)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana ruang kompak berbatas ditriangulasi dengan cara memastikan batas ∂X berupa subkompleks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membangun triangulasi valid untuk D², silinder S¹ × [0, 1], dan annulus.</p>

  <h4>Poin bahasan</h4>
  <p>Batas ∂D² = S¹ sebagai siklus C_n; perbedaan jumlah verteks interior vs batas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi minimum cakram D² adalah segitiga tunggal Δ² (3 verteks, 3 sisi, 1 muka) (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bangun triangulasi pada batas ∂X terlebih dahulu; (2) Isi bagian dalam dengan segitiga tanpa melanggar aksioma irisan bersih; (3) Periksa bahwa setiap sisi batas hanya menempel pada tepat 1 segitiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk silinder S¹ × [0, 1], kita dapat memakai 1 lapisan vertikal 3 persegi yang masing-masing dibagi diagonal: 3 verteks di lingkaran bawah (0,1,2) dan 3 verteks di lingkaran atas (3,4,5) membentuk 6 verteks, 12 sisi (3 bawah + 3 atas + 3 vertikal + 3 diagonal), dan 6 segitiga — dan semua syarat simplicial terpenuhi! Latihan: hitung χ = V − E + F dari triangulasi silinder 6 verteks tersebut (jawaban: 6 − 12 + 6 = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema eksistensi triangulasi halus Cairns–Whitehead.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi triangulasi torus (Bab 8) dengan merekatkan kedua batas silinder.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa sisi pada batas hanya dimiliki oleh 1 segitiga, bukan 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Triangulasi Lingkaran S¹, Bola S², dan Bola Dimensi Tinggi S^n</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengonstruksi triangulasi standar dan minimum untuk keluarga bola S^n (n = 0, 1, 2, …) sebagai batas simpleks ∂Δ^{n+1} serta membandingkannya dengan bangun Platonis.</p>

  <details>
  <summary><h3>A. Triangulasi S^0 dan S¹ (siklus C_n)</h3></summary>

  <p><strong>Catatan:</strong> Membangun triangulasi minimum S^0 (dua verteks terpisah) dan S¹ (batas segitiga ∂Δ² = C_3), serta menunjukkan bahwa C_n valid untuk semua n ≥ 3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan kompleks abstrak untuk S^0 dan S¹ serta membuktikan syarat minimum 3 verteks bagi S¹.</p>

  <h4>Poin bahasan</h4>
  <p>S^0 = {{0}, {1}}; S¹ minimum = C_3 = {{0,1},{1,2},{0,2}}; alasan C_2 gagal simplicial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 3, siklus C_n memiliki V = n, E = n, χ = V − E = 0 dan |C_n| ≅ S¹ (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun n verteks berurutan secara siklis mod n; (2) Hubungkan v_i dengan v_{i+1}; (3) Buktikan homeomorfisma radial ke lingkaran satuan S¹.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Triangulasi minimum S¹ adalah ∂Δ² dengan 3 verteks dan 3 sisi. Jika hanya 2 verteks {0, 1}, maka hanya ada maksimal C(2, 2) = 1 sisi yang homeomorfik ke [0, 1] (bukan S¹). Latihan: tuliskan peta radial eksplisit h: |C_4| → S¹ dari keliling persegi bersudut (±1, 0), (0, ±1) (jawaban: h(x, y) = (x, y)/√(x² + y²)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelapisan universal R → S¹ (sudah di Buku 09/26).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar induksi bagi triangulasi S² dan S^n.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut dua busur yang menghubungkan 2 titik sebagai triangulasi simplicial S¹.</p>

  </details>

  <details>
  <summary><h3>B. Triangulasi minimum bola S²: batas tetrahedron ∂Δ³</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa batas tetrahedron ∂Δ³ (4 verteks, 6 sisi, 4 segitiga) adalah triangulasi simplicial valid dan minimum bagi bola S².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan keempat segitiga ∂Δ³ dan membuktikan bahwa |∂Δ³| ≅ S².</p>

  <h4>Poin bahasan</h4>
  <p>V = 4, E = 6, F = 4; karakteristik Euler 4 − 6 + 4 = 2; proyeksi radial dari titik pusat ke S².</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∂Δ³ = {{0,1,2}, {0,1,3}, {0,2,3}, {1,2,3}} adalah triangulasi minimum S² (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Verifikasi tiap sisi dimiliki tepat oleh 2 segitiga; (2) Verifikasi tautan Lk(v) tiap verteks adalah C_3 ≅ S¹; (3) Gunakan proyeksi radial dari titik interior (1/4, 1/4, 1/4, 1/4) menuju bola satuan S².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ∂Δ³, setiap verteks memiliki derajat 3 dan tautannya adalah segitiga kosong (misal Lk(0) = {{1,2},{1,3},{2,3}}). Karena sebuah kompleks 2-dimensi tertutup tanpa batas memerlukan minimal 4 verteks untuk memiliki 2 segitiga berbeda di sisi yang sama dan membentuk ruang tertutup, 4 adalah nilai minimum! Latihan: periksa apakah ada triangulasi S² dengan 3 verteks.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri bola diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola untuk triangulasi S^n umum pada Subbab 7D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tetrahedron *penuh* Δ³ adalah triangulasi S² (padahal itu triangulasi cakram 3-dimensi D³!).</p>

  </details>

  <details>
  <summary><h3>C. Triangulasi lain S² dari bangun Platonis: oktahedron dan ikosahedron</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan ketiga bangun Platonis bermuka segitiga (tetrahedron, oktahedron, ikosahedron) serta menjelaskan cara mentriangulasi kubus dan dodekahedron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung V, E, F untuk oktahedron dan ikosahedron serta memverifikasi V − E + F = 2 pada semuanya.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel V, E, F: tetrahedron (4,6,4), oktahedron (6,12,8), ikosahedron (12,30,20); pembagian diagonal kubus (8,18,12).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua triangulasi S² memenuhi V − E + F = 2 dan 2E = 3F ⇒ E = 3V − 6, F = 2V − 4 (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung jumlah muka segitiga F; (2) Gunakan relasi 3F = 2E (tiap muka 3 sisi, tiap sisi di 2 muka) untuk memperoleh E; (3) Hitung V dari V = E − F + 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ikosahedron, F = 20 ⇒ E = 3(20)/2 = 30 ⇒ V = 30 − 20 + 2 = 12 (dan tiap verteks berderajat 5 karena 12 × 5 / 2 = 30). Pada kubus (8 verteks, 12 sisi, 6 persegi), membagi setiap persegi dengan satu diagonal menambah 6 sisi dan mengubah 6 persegi menjadi 12 segitiga: V = 8, E = 18, F = 12, dan 8 − 18 + 12 = 2! Latihan: hitung V, E, F hasil triangulasi dodekahedron dengan menambahkan satu verteks pusat di setiap muka segi lima (jawaban: F = 12 × 5 = 60, E = 90, V = 32).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh bahwa hanya ada 5 bangun Platonis merujuk ke Geometri / Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih penggunaan persamaan ganda 3F = 2E dan V − E + F = 2 sebelum Bab 10 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan kubus (muka persegi) langsung ke daftar kompleks simplicial tanpa membagi diagonal mukanya terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>D. Triangulasi bola dimensi tinggi S^n = ∂Δ^{n+1}</h3></summary>

  <p><strong>Catatan:</strong> Memperumum konstruksi ke dimensi sebarang n: batas dari (n+1)-simpleks selalu merupakan triangulasi minimum bagi bola S^n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung jumlah simpleks-k pada ∂Δ^{n+1} dan memverifikasi karakteristik Euler S^n.</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah muka-k pada ∂Δ^{n+1} adalah C(n + 2, k + 1) untuk 0 ≤ k ≤ n; χ(S^n) = 1 + (−1)^n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∂Δ^{n+1} ≅ S^n memiliki f_k = C(n+2, k+1) untuk 0 ≤ k ≤ n, dan χ(S^n) = 1 + (−1)^n (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung jumlah muka-k dari Δ^{n+1} (kecuali muka-(n+1) sendiri); (2) Substitusikan ke jumlah selang-seling χ = ∑_{k=0}^{n} (−1)^k C(n+2, k+1); (3) Gunakan identitas binomial (1 − 1)^{n+2} = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S³ = ∂Δ⁴: f_0 = C(5,1) = 5 verteks, f_1 = C(5,2) = 10 sisi, f_2 = C(5,3) = 10 segitiga, f_3 = C(5,4) = 5 tetrahedron. Karakteristik Eulernya χ(S³) = 5 − 10 + 10 − 5 = 0 = 1 + (−1)³! Latihan: hitung vektor-f dan χ untuk S⁴ = ∂Δ⁵ (jawaban: f = (6, 15, 20, 15, 6), χ = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksistensi struktur diferensial eksotik pada S⁷ (Milnor).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1D (hitung muka) dengan Bab 10 (Euler) dan Bab 15 (vektor-f).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai k = n + 1 (sel utama Δ^{n+1}) ke dalam perhitungan χ(S^n).</p>

  </details>

  <details>
  <summary><h3>E. Suspensi simplicial dan pembangunan S^n secara induktif</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan operasi suspensi S(K) (menambahkan dua verteks kutub utara u dan selatan w yang disambungkan ke seluruh K) untuk menghasilkan S^{n+1} dari S^n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan suspensi simplicial pada C_4 untuk memperoleh oktahedron dan menghitung vektor-f suspensi.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi cone C(K) dan suspensi S(K) = {u, w} * K; fakta |S(K)| ≅ Σ|K|, khusus |S(S^n)| ≅ S^{n+1}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika K memiliki (f_0, f_1, …), maka S(K) memiliki f_0' = f_0 + 2 dan f_k' = f_k + 2f_{k-1} untuk k ≥ 1 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tambahkan dua verteks baru u, w ∉ V(K); (2) Untuk tiap σ ∈ K, masukkan σ, σ ∪ {u}, dan σ ∪ {w}; (3) Verifikasi χ(S(K)) = 2 − χ(K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suspensi dari S^0 (2 verteks) adalah C_4 (4 verteks, 4 sisi ≅ S¹). Suspensi dari C_4 adalah oktahedron (6 verteks, 12 sisi, 8 segitiga ≅ S²). Suspensi dari oktahedron adalah cross-polytope 4-dimensi ∂β⁴ (8 verteks, 24 sisi, 32 segitiga, 16 tetrahedron ≅ S³)! Latihan: verifikasi χ(S(C_4)) = 2 − χ(C_4) = 2 − 0 = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori homotopi suspensi Freudenthal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi konstruksi alternatif S^n selain ∂Δ^{n+1}.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan sisi [u, w] di antara kedua kutub saat melakukan suspensi (itu akan merusak ruang menjadi join dengan D¹, bukan S¹!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Triangulasi Torus T², Silinder, dan Pita Möbius</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun triangulasi simplicial yang sah untuk torus T² (mulai dari grid 3 × 3 = 9 verteks), silinder, dan pita Möbius — dengan menekankan syarat bebas duplikasi sisi.</p>

  <details>
  <summary><h3>A. Mengapa grid 2 × 2 pada persegi identifikasi gagal simplicial?</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa membagi persegi torus menjadi 2 × 2 = 4 kotak lalu membaginya dengan diagonal tetap melanggar aksioma kompleks simplicial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengidentifikasi dua sisi berbeda yang memiliki pasangan verteks yang sama pada grid 2 × 2 torus.</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi tepi atas-bawah dan kiri-kanan; pengecekan sisi ganda pada grid 1 × 1 dan 2 × 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada grid 2 × 2 torus (4 verteks), dua sisi horizontal pada baris pertama keduanya menghubungkan pasangan verteks yang sama (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Beri label verteks pada persegi dengan aturan periodik mod 2; (2) Daftarkan pasangan verteks tiap sisi horizontal/vertikal; (3) Temukan duplikasi pasangan verteks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada grid 2 × 2 dengan verteks (0,0), (0,1), (1,0), (1,1) (diidentifikasi mod 2): di baris bawah terdapat dua sisi horizontal berbeda yang keduanya berakhir di {(0,0), (1,0)}! Itu melanggar syarat 'paling banyak satu sisi antara dua verteks' (sehingga bukan kompleks simplicial). Latihan: periksa apakah grid 2 × 3 (6 verteks) juga melanggar (jawaban: ya, arah vertikal hanya 2 segmen sehingga ada sisi vertikal ganda).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Δ-kompleks torus 2 segitiga sebagai triangulasi simplicial.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi secara langsung penggunaan grid 3 × 3 pada Subbab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa grid 2 × 2 sudah cukup untuk membentuk kompleks simplicial torus.</p>

  </details>

  <details>
  <summary><h3>B. Triangulasi standar grid 3 × 3 torus (9 verteks, 27 sisi, 18 muka)</h3></summary>

  <p><strong>Catatan:</strong> Membangun triangulasi simplicial torus T² yang paling mudah dipahami dari persegi [0, 3] × [0, 3] dengan identifikasi sisi berlawanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggambar, melabeli, dan memverifikasi keabsahan triangulasi torus 9 verteks.</p>

  <h4>Poin bahasan</h4>
  <p>9 verteks (i, j) dengan i, j ∈ Z/3Z; 9 sisi horizontal, 9 sisi vertikal, 9 sisi diagonal; 18 segitiga; χ = 9 − 27 + 18 = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap (i, j) ∈ (Z/3Z)², masukkan dua segitiga: {(i,j), (i+1,j), (i+1,j+1)} dan {(i,j), (i,j+1), (i+1,j+1)} (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Label 9 verteks sebagai v_{ij} (i, j ∈ {0, 1, 2}); (2) Tambahkan sisi horizontal (i,j)−(i+1,j), vertikal (i,j)−(i,j+1), dan diagonal (i,j)−(i+1,j+1) mod 3; (3) Periksa bahwa tidak ada dua segitiga berbagi himpunan 3 verteks sama dan tidak ada dua sisi berbagi 2 verteks sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam grid 3 × 3, V = 9, E = 27 (setiap verteks terhubung ke 6 tetangga: kanan, kiri, atas, bawah, diagonal kanan-atas, diagonal kiri-bawah; sehingga E = 9 × 6 / 2 = 27), dan F = 18 (9 kotak × 2 segitiga). Karakteristik Eulernya χ = 9 − 27 + 18 = 0! Latihan: tulis tautan Lk(v_{11}) dan verifikasi ia berupa siklus C_6 (≅ S¹).</p>

  <h4>Batas Cakupan</h4>
  <p>Triangulasi minimum torus 7 verteks dibahas penuh pada kajian kasus Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi triangulasi torus referensi pertama sebelum optimasi ke 7 verteks.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyamakan orientasi diagonal antar kotak sehingga ada verteks berderajat 5 dan 7 — meski masih bisa valid, cek ulang sisi ganda dan Lk(v)!</p>

  </details>

  <details>
  <summary><h3>C. Triangulasi pita Möbius minimum (5 verteks, 10 sisi, 5 muka)</h3></summary>

  <p><strong>Catatan:</strong> Membangun triangulasi simplicial valid bagi pita Möbius dari strip segitiga dengan identifikasi tepi yang dibalik orientasinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan 5 segitiga pita Möbius dan membuktikan bahwa batasnya adalah satu siklus tunggal C_5.</p>

  <h4>Poin bahasan</h4>
  <p>Strip 5 segitiga; identifikasi sisi kiri-kanan terbalik; V = 5, E = 10, F = 5, χ = 0; batas tunggal C_5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita Möbius minimum 5 verteks: {{0,1,2}, {1,2,3}, {2,3,4}, {3,4,0}, {4,0,1}} (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis 5 segitiga berurutan modulo 5: {i, i+1, i+2}; (2) Hitung semua sisi: 5 sisi interior {i, i+1} (masing-masing di 2 segitiga) dan 5 sisi batas {i, i+2} (masing-masing di 1 segitiga); (3) Telusuri batasnya: 0 → 2 → 4 → 1 → 3 → 0 (satu siklus tunggal C_5!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Periksa: pada {{0,1,2}, {1,2,3}, {2,3,4}, {3,4,0}, {4,0,1}}, sisi {0,1} muncul di {4,0,1} dan {0,1,2} (2 segitiga); sisi {0,2} hanya muncul di {0,1,2} (1 segitiga). V = 5, E = 10 (yaitu C(5, 2) = 10, memuat seluruh graf lengkap K_5!), F = 5, dan χ = 5 − 10 + 5 = 0! Latihan: gambarkan strip datar 5 segitiga dan beri label kedua ujung agar cocok membentuk pita Möbius.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi non-orientabilitas lewat homologi (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh klasik triangulasi ruang berbatas non-orientabel dan menjadi bahan baku botol Klein (2 pita Möbius).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita Möbius membutuhkan minimal 6 verteks seperti silinder (padahal 5 cukup dan graf dasarnya tepat K_5!).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan topologis dan kombinatoris silinder vs pita Möbius</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan vektor-f dan struktur batas triangulasi silinder (V=6, E=12, F=6, batas C_3 ⊔ C_3) dengan pita Möbius (V=5, E=10, F=5, batas C_5).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan silinder dan pita Möbius murni dari data kombinatoris batas subkompleksnya.</p>

  <h4>Poin bahasan</h4>
  <p>Keduanya memiliki χ = 0, tetapi silinder punya 2 komponen batas dan pita Möbius hanya 1 komponen batas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas subkompleks ∂K = {σ : sisi berada di tepat 1 segitiga} (beserta verteksnya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk tiap sisi di K, hitung berapa banyak segitiga yang memuatnya; (2) Kumpulkan seluruh sisi berderajat insidensi 1; (3) Hitung banyaknya komponen siklus terhubung dari himpunan sisi batas tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Walaupun χ(silinder) = 0 = χ(Möbius), silinder memiliki dua lingkaran batas saling lepas (C_3 ⊔ C_3), sedangkan pita Möbius hanya memiliki satu lingkaran batas (C_5). Jadi dua ruang ini pasti tidak homeomorfik! Latihan: tunjukkan mengapa tidak ada pita Möbius berverteks 4 (petunjuk: dengan 4 verteks, hanya ada maksimal C(4, 3) = 4 segitiga = ∂Δ³).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi permukaan penuh (milik Buku 29).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa χ saja tidak cukup untuk membedakan ruang topologis (Armstrong, 1983).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan silinder dan pita Möbius sama secara topologis hanya karena karakteristik Eulernya sama-sama 0.</p>

  </details>

  <details>
  <summary><h3>E. Triangulasi produk K × Δ¹ (prisma)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prosedur baku mentriangulasi silinder/prisma |K| × [0, 1] dengan memberi urutan total pada verteks V(K) dan memecah tiap prisma menjadi n + 1 simpleks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan algoritma prisma pada siklus C_3 × [0, 1] untuk menghasilkan silinder 6 segitiga secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan verteks v_0 &lt; v_1 &lt; … &lt; v_m; dekomposisi σ × [0, 1] = [v_{i_0}, …, v_{i_k}] × [0, 1] menjadi simpleks [v_{i_0}, …, v_{i_r}, v'_{i_r}, …, v'_{i_k}].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k-simpleks [v_0, …, v_k] (terurut), prisma Δ^k × I terpecah menjadi k + 1 simpleks berdimensi k + 1 (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Beri nomor terurut pada semua verteks K; (2) Gandakan tiap verteks v menjadi v' (lapisan atas); (3) Untuk tiap k-simpleks [v_0, …, v_k] dengan v_0 &lt; … &lt; v_k, bentuk k + 1 buah (k+1)-simpleks dengan loncatan tunggal r = 0, …, k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu sisi [v_0, v_1] (k = 1), prisma adalah persegi yang terpecah menjadi 2 segitiga: [v_0, v'_0, v'_1] dan [v_0, v_1, v'_1]. Diterapkan pada C_3 dengan urutan 0 &lt; 1 &lt; 2, diperoleh 6 segitiga silinder valid tanpa sisi ganda! Latihan: berapa banyak tetrahedron hasil dekomposisi prisma segitiga Δ² × [0, 1]? (jawaban: k + 1 = 3 tetrahedron).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homologi produk Eilenberg–Zilber (Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Metode universal yang menjamin K × I selalu triangulabel jika K triangulabel.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih diagonal yang tidak konsisten pada sisi bersama dua prisma bertetangga sehingga melanggar aksioma irisan bersih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Triangulasi Bidang Proyektif RP² dan Botol Klein K</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun triangulasi simplicial untuk dua permukaan tertutup non-orientabel paling terkenal: bidang proyektif real RP² (minimum 6 verteks) dan botol Klein (minimum 8 verteks).</p>

  <details>
  <summary><h3>A. Triangulasi minimum RP²: hemi-ikosahedron (6 verteks, 15 sisi, 10 muka)</h3></summary>

  <p><strong>Catatan:</strong> Membangun triangulasi minimum RP² dengan mengidentifikasi pasangan titik antipodal pada ikosahedron (12 verteks, 30 sisi, 20 muka).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan 10 segitiga RP² berverteks {0, 1, 2, 3, 4, 5} dan memverifikasi bahwa ia memenuhi seluruh aksioma kompleks simplicial.</p>

  <h4>Poin bahasan</h4>
  <p>Aksi antipodal pada ikosahedron; pembagian V = 12/2 = 6, E = 30/2 = 15, F = 20/2 = 10; χ(RP²) = 6 − 15 + 10 = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>RP²_6 memiliki f_0 = 6, f_1 = 15 (graf lengkap K_6), f_2 = 10; setiap verteks berderajat 5 dan Lk(v) = C_5 (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pasangkan 12 verteks ikosahedron menjadi 6 pasangan antipodal {0, 0'}, …, {5, 5'}; (2) Ambil tepat satu segitiga dari tiap 10 pasangan segitiga antipodal; (3) Verifikasi tidak ada dua segitiga berbagi himpunan 3 verteks sama dan setiap sisi muncul tepat di 2 segitiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar klasik 10 segitiga RP²_6 pada {0,1,2,3,4,5}: {0,1,2}, {0,2,3}, {0,3,4}, {0,4,5}, {0,5,1}, {1,2,4}, {2,3,5}, {3,4,1}, {4,5,2}, {5,1,3}. Periksa: verteks 0 berada di 5 segitiga berurutan yang tautannya Lk(0) = C_5 (1−2−3−4−5−1). Jumlah sisi adalah C(6, 2) = 15 dan χ = 6 − 15 + 10 = 1! Latihan: hitung dan verifikasi tautan Lk(1) dari daftar 10 segitiga tersebut (jawaban: siklus 5 verteks 0−2−4−3−5−0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa RP² tidak dapat disematkan di R^3 (milik Buku 29/31).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi triangulasi permukaan tertutup non-orientabel paling ringkas di seluruh topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyalin cara serupa pada oktahedron (6/2 = 3 verteks) — gagal karena 3 verteks hanya bisa membentuk 1 segitiga!</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian bahwa 6 verteks adalah minimum untuk RP²</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara aljabar menggunakan V − E + F = 1, 2E = 3F, dan E ≤ C(V, 2) bahwa tidak ada triangulasi RP² dengan V ≤ 5.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan batas bawah Heawood V ≥ ⌈(7 + √(49 − 24χ))/2⌉ khusus untuk χ = 1.</p>

  <h4>Poin bahasan</h4>
  <p>Eliminasi E dan F menghasilkan E = 3V − 3; ketidaksamaan 3V − 3 ≤ V(V − 1)/2 ⇔ V² − 7V + 6 ≥ 0 ⇔ (V − 1)(V − 6) ≥ 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permukaan tertutup dengan χ = 1: 3V − 3 ≤ V(V − 1)/2 ⇒ V ≥ 6 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan V − E + F = 1 dan F = (2/3)E untuk mendapatkan E = 3V − 3; (2) Gunakan batas graf sederhana E ≤ V(V − 1)/2; (3) Selesaikan pertidaksamaan kuadrat V² − 7V + 6 ≥ 0 dengan V ≥ 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika V = 5, maka E = 3(5) − 3 = 12, padahal graf sederhana 5 verteks hanya memiliki paling banyak C(5, 2) = 10 sisi (12 &gt; 10, mustahil!). Pada V = 6, E = 15 tepat sama dengan C(6, 2) = 15 — sehingga RP²_6 mencapai batas ekstrem (vertex-minimal dan edge-complete)! Latihan: hitung batas bawah V untuk torus (χ = 0) dengan metode yang sama (jawaban: V ≥ 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum rumus Heawood untuk semua χ ≤ 2 berada di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan kombinasi aljabar sederhana dengan syarat kompleks simplicial.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa suatu kompleks simplicial melarang sisi ganda sehingga batas E ≤ C(V, 2) mutlak berlaku.</p>

  </details>

  <details>
  <summary><h3>C. Triangulasi botol Klein dari grid 3 × 3 (9 verteks)</h3></summary>

  <p><strong>Catatan:</strong> Membangun triangulasi botol Klein K yang sederhana dengan mengambil grid 3 × 3 seperti torus tetapi membalik arah identifikasi pada satu pasang sisi berlawanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memodifikasi daftar segitiga torus 3 × 3 menjadi botol Klein 3 × 3 yang valid tanpa sisi ganda.</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi (x, 0) ~ (x, 3) dan (0, y) ~ (3, 3 − y); pengecekan V = 9, E = 27, F = 18, χ = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada botol Klein grid 3 × 3: V = 9, E = 27, F = 18, dan χ(K) = 9 − 27 + 18 = 0 (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun grid 3 × 3 verteks (i, j) untuk i, j ∈ {0, 1, 2}; (2) Hubungkan batas kanan (3, j) ke (0, (3 − j) mod 3) dan batas atas (i, 3) ke (i, 0); (3) Bagi setiap 9 kotak menjadi 2 segitiga lalu periksa tidak ada dua sisi berbagi 2 verteks sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan hati-hati: pada baris tepi kanan (i = 2 → 3), sudut (2, 1) terhubung ke (0, 2) bukan (0, 1). Kita harus memastikan tidak ada sisi diagonal yang bertabrakan pasangan verteksnya dengan sisi tepi yang dibalik. Verifikasi akhir menunjukkan seluruh 27 sisi unik dan tautan tiap 9 verteks adalah C_6! Latihan: periksa apakah ada pasangan verteks yang bertabrakan pada kotak kanan atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemotongan botol Klein menjadi dua pita Möbius (disinggung di Bab 9D).</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap triangulasi torus 3 × 3 pada Bab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti arah panah tepi kanan tanpa mengecek ulang apakah dua sisi menjadi memiliki titik ujung sama.</p>

  </details>

  <details>
  <summary><h3>D. Triangulasi minimum botol Klein (8 verteks, 24 sisi, 16 muka)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fakta terkenal bahwa meskipun batas bawah Heawood untuk χ = 0 memberi V ≥ 7, botol Klein TIDAK dapat ditriangulasi dengan 7 verteks — minimumnya adalah 8 verteks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memahami mengapa 7 verteks hanya cukup untuk torus tetapi gagal untuk botol Klein.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus Heawood memberi V ≥ 7 untuk χ = 0; pada V = 7, E = 21 = C(7, 2) memaksa graf lengkap K_7 yang secara unik hanya memberi torus (CS_7).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V_min(Torus) = 7, tetapi V_min(Botol Klein) = 8 (f_0 = 8, f_1 = 24, f_2 = 16) (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan rumus Euler untuk χ = 0: E = 3V, F = 2V; (2) Untuk V = 7, E = 21 = C(7, 2), sehingga setiap verteks terhubung ke semua 6 lainnya; (3) Setiap embedding K_7 pada permukaan χ = 0 wajib orientabel (torus), menyisakan V = 8 sebagai minimum botol Klein.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V = 8, botol Klein memerlukan E = 24 sisi (kurang 4 sisi dari graf lengkap K_8 yang punya 28 sisi!) dan F = 16 segitiga. Jadi 4 pasangan verteks tidak terhubung oleh sisi. Latihan: hitung selisih C(V, 2) − 3V untuk V = 7, 8, dan 9 (jawaban: 0, 4, dan 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti kombinatoris penuh ketunggalan Császár/K_7 pada torus dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa batas Heawood bersifat perlu tetapi tidak selalu cukup!</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan botol Klein bisa ditriangulasi dengan 7 verteks hanya karena χ(K) = 0 sama dengan χ(T²).</p>

  </details>

  <details>
  <summary><h3>E. Tabel ringkas perbandingan triangulasi minimum permukaan klasik</h3></summary>

  <p><strong>Catatan:</strong> Merangkum S², RP², T², dan botol Klein dalam satu tabel karakteristik Euler, batas bawah Heawood, dan V_min aktual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membaca hubungan antara χ, batas bawah teoretis, dan jumlah verteks/sisi/muka minimum keempat permukaan klasik.</p>

  <h4>Poin bahasan</h4>
  <p>S²: χ=2, V=4, E=6, F=4; RP²: χ=1, V=6, E=15, F=10; T²: χ=0, V=7, E=21, F=14; Botol Klein: χ=0, V=8, E=24, F=16.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua permukaan tertutup triangulabel memenuhi E = 3(V − χ) dan F = 2(V − χ) (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Masukkan χ permukaan; (2) Hitung batas bawah V dari 3(V − χ) ≤ V(V − 1)/2; (3) Periksa pengecualian kasus (botol Klein V = 8, bukan 7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pola menarik: tiga dari empat permukaan klasik (S², RP², T²) tepat mencapai batas bawah graf lengkap (K_4, K_6, K_7)! Hanya botol Klein yang meleset +1 verteks dari batas bawah Heawood (yaitu V = 8 dengan 24 dari 28 sisi K_8). Latihan: hitung E dan F untuk permukaan genus 2 (χ = −2) bila V = 10 (jawaban: E = 36, F = 24).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi permukaan ber-genus tinggi (milik Buku 29).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup konstruksi permukaan dan menjadi pintu masuk ke Bab 10 (Karakteristik Euler) serta Bab 13 (Triangulasi Minimum).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa rumus batas bawah Heawood tidak pernah memiliki pengecualian pada χ ≤ 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Karakteristik Euler χ(K) dan Invarian Kombinatoris</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan karakteristik Euler χ(K) = ∑ (−1)^k f_k sebagai invarian kombinatoris utama dari kompleks simplicial hingga.</p>

  <details>
  <summary><h3>A. Definisi karakteristik Euler dan vektor-f</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan vektor-f = (f_0, f_1, …, f_d) dan karakteristik Euler χ(K) = ∑_{k=0}^{d} (−1)^k f_k untuk setiap kompleks simplicial hingga K.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung χ(K) secara tepat dari daftar simpleks berdimensi 0 sampai d.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi f_k = jumlah simpleks berdimensi k; kasus 2-dimensi χ = V − E + F; kasus 3-dimensi χ = V − E + F − T.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(K) = ∑_{k=0}^{d} (−1)^k f_k (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cacah f_k untuk tiap dimensi k = 0, 1, …, d; (2) Kalikan dengan tanda selang-seling (+, −, +, −, …); (3) Jumlahkan seluruh suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tetrahedron penuh Δ³, vektor-f adalah (4, 6, 4, 1) sehingga χ(Δ³) = 4 − 6 + 4 − 1 = 1. Untuk batasnya ∂Δ³ ≅ S², vektor-f adalah (4, 6, 4) sehingga χ(∂Δ³) = 4 − 6 + 4 = 2. Latihan: hitung χ untuk kompleks berbentuk 2 tetrahedron penuh yang berbagi satu muka segitiga (jawaban: f = (5, 9, 7, 2), χ = 5 − 9 + 7 − 2 = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh invariansi topologis χ melalui homologi berada di Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perhitungan simpleks Bab 7–9 dengan sifat invarian Bab 10B–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan jumlah tetrahedron f_3 pada kompleks berdimensi 3.</p>

  </details>

  <details>
  <summary><h3>B. Prinsip inklusi-eksklusi χ(K ∪ L) = χ(K) + χ(L) − χ(K ∩ L)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sifat aditif karakteristik Euler untuk dua subkompleks K, L dari suatu kompleks simplicial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung karakteristik Euler gabungan kompleks besar dengan memecahnya menjadi bagian yang lebih sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan f_k(K ∪ L) = f_k(K) + f_k(L) − f_k(K ∩ L); penjumlahan selang-seling menghasilkan rumus inklusi-eksklusi χ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(K ∪ L) = χ(K) + χ(L) − χ(K ∩ L) (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan K, L, dan K ∩ L adalah subkompleks yang valid; (2) Hitung χ(K), χ(L), dan χ(K ∩ L) secara terpisah; (3) Terapkan rumus χ(K) + χ(L) − χ(K ∩ L).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung χ permukaan hasil penempelan dua bola S² pada satu cakram D² (yaitu S² ∪_{D²} S²), kita peroleh χ(S²) = 2, χ(S²) = 2, dan χ(D²) = 1, sehingga χ(S² ∪_{D²} S²) = 2 + 2 − 1 = 3. Sebaliknya, pada Jumlah terhubung Σ_1 # Σ_2 membuang dua cakram terbuka lalu merekatkan lingkaran S¹ (χ = 0), sehingga χ(Σ_1 # Σ_2) = χ(Σ_1) + χ(Σ_2) − 2! Latihan: hitung χ(T² # T²) memakai rumus jumlah terhubung (jawaban: 0 + 0 − 2 = −2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deret Mayer–Vietoris formal (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Alat hitung paling efisien untuk permukaan genus tinggi g.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan inklusi-eksklusi ketika K ∩ L bukan merupakan subkompleks yang sah (terjadi tumpang tindih parsial).</p>

  </details>

  <details>
  <summary><h3>C. Invariansi χ terhadap pembagian tepi dan penghalusan segitiga</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa menyisipkan satu verteks baru di tengah sisi (stellar subdivision 1-simpleks) atau di tengah muka segitiga tidak mengubah nilai χ(K).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan perubahan ΔV, ΔE, ΔF pada tiga operasi penghalusan dasar dan memverifikasi Δχ = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi (1) bagi 1 sisi bebas (+1 V, +1 E); (2) bagi 1 sisi dalam permukaan (+1 V, +3 E, +2 F); (3) bagi 1 segitiga (+1 V, +3 E, +2 F).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembagian muka segitiga (1 → 3): ΔV = +1, ΔE = +3, ΔF = +2 ⇒ Δχ = 1 − 3 + 2 = 0 (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung jumlah verteks baru ΔV; (2) Hitung jumlah sisi baru ΔE (dan sisi lama yang hilang bila ada); (3) Hitung perubahan jumlah muka ΔF; (4) Verifikasi ΔV − ΔE + ΔF = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu segitiga pada bola S² dipecah menjadi 3 segitiga dengan menambah 1 verteks di tengah dan 3 sisi ke sudutnya: ΔV = +1, ΔE = +3, ΔF = 3 − 1 = +2, sehingga Δχ = 1 − 3 + 2 = 0! Jika satu sisi yang berbagi 2 segitiga dibelah menjadi 2 sisi (+1 V, +1 E neto) dan 2 segitiga masing-masing dibelah dua (+2 E diagonal baru, +2 F neto): ΔV = +1, ΔE = +3, ΔF = +2, sehingga Δχ = 0! Latihan: hitung Δχ bila 1 sisi batas cakram D² dibelah di tengahnya (jawaban: ΔV = +1, ΔE = +2, ΔF = +1 ⇒ Δχ = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh invariansi topologis terhadap homeomorfisma sebarang memerlukan homologi (Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa χ tetap sama di bawah subdivisi barisentrik Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi 1 sisi lama saat sebuah sisi dibelah menjadi dua sisi baru (total tambahan bersih +1, bukan +2).</p>

  </details>

  <details>
  <summary><h3>D. Karakteristik Euler untuk permukaan orientabel Σ_g dan non-orientabel N_k</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan rumus klasik χ(Σ_g) = 2 − 2g dan χ(N_k) = 2 − k serta mengaitkannya dengan jumlah terhubung torus dan bidang proyektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung χ dari genus g atau jumlah k cross-cap pada sebarang permukaan tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Σ_0 = S² (χ = 2), Σ_1 = T² (χ = 0), Σ_2 (χ = −2); N_1 = RP² (χ = 1), N_2 = Klein (χ = 0), N_3 (χ = −1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ(Σ_g) = 2 − 2g (g ≥ 0); χ(N_k) = 2 − k (k ≥ 1) (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan orientabilitas permukaan; (2) Gunakan rumus χ = 2 − 2g (orientabel) atau χ = 2 − k (non-orientabel); (3) Selesaikan untuk g atau k bila χ diketahui dari triangulasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah triangulasi permukaan tertutup orientabel memiliki V = 10, E = 36, F = 24. Maka χ = 10 − 36 + 24 = −2, sehingga 2 − 2g = −2 ⇒ g = 2 (torus berlombang dua lubang!). Latihan: tentukan nilai k jika permukaan tertutup non-orientabel memiliki V = 9, E = 30, F = 20 (jawaban: χ = −1 ⇒ k = 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti klasifikasi permukaan tertutup berada di Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan pembaca mengidentifikasi genus permukaan langsung dari file daftar segitiga.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan χ = 0 selalu berarti torus (padahal botol Klein juga memiliki χ = 0!).</p>

  </details>

  <details>
  <summary><h3>E. Karakteristik Euler dan batas-batas kombinatoris graf (Teorema Descartes–Euler)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan penerapan rumus Euler pada graf planar dan kaitannya dengan total cacat sudut pada polihedra konveks (Teorema Descartes).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung cacat sudut total 720° (4π) dari data triangulasi bola S².</p>

  <h4>Poin bahasan</h4>
  <p>Cacat sudut d(v) = 2π − ∑ θ_i; rumus ∑ d(v) = 2π χ(S) = 4π untuk S²; kaitan dengan ∑ (6 − deg(v)) = 6χ(S).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap triangulasi permukaan tertutup S: ∑_{v ∈ V} (6 − deg(v)) = 6χ(S) (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan identitas jabat tangan ∑ deg(v) = 2E; (2) Gunakan 3F = 2E ⇒ F = (2/3)E; (3) Substitusikan ke 6χ = 6V − 6E + 6F = 6V − 2E = ∑ (6 − deg(v)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada oktahedron (S², χ = 2), ada 6 verteks masing-masing berderajat 4: ∑ (6 − 4) = 6 × 2 = 12 = 6(2)! Pada ikosahedron, ada 12 verteks masing-masing berderajat 5: ∑ (6 − 5) = 12 = 6(2)! Pada setiap triangulasi torus (χ = 0), derajat rata-rata verteks tepat 6! Latihan: berapa banyak verteks berderajat 5 pada bola sepak (truncated icosahedron yang ditriangulasi di tiap muka) jika semua verteks lain berderajat 6?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Gauss–Bonnet diferensial (milik Geometri Riemann).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat bagi analisis triangulasi minimum di Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa derajat tiap verteks torus harus sama dengan 6 (yang wajib hanya rata-ratanya!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Subdivisi Barisentrik dan Penghalusan Triangulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas secara rinci subdivisi umum dan subdivisi barisentrik sd(K), termasuk rumus penurunan diameter simpleks (d/(d+1))^m.</p>

  <details>
  <summary><h3>A. Definisi umum subdivisi K' dari kompleks simplicial K</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kapan kompleks K' merupakan subdivisi dari K: setiap simpleks K' termuat dalam suatu simpleks K, dan tiap simpleks K adalah gabungan hingga simpleks K'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memverifikasi apakah suatu penghalusan segitiga adalah subdivisi yang sah (tanpa mengubah |K|).</p>

  <h4>Poin bahasan</h4>
  <p>Dua syarat subdivisi K' dari K; fakta |K'| = |K| sebagai ruang topologi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K' subdivisi K ⇔ (∀ σ' ∈ K', ∃ σ ∈ K dengan σ' ⊆ σ) dan (∀ σ ∈ K, σ adalah gabungan hingga simpleks K') (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa bahwa K' sendiri adalah kompleks simplicial valid; (2) Cek bahwa setiap segitiga kecil K' masuk utuh ke dalam satu segitiga K; (3) Cek tidak ada bagian K yang kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memecah sebuah persegi menjadi 2 segitiga adalah subdivisi dari kompleks sel, namun bukan subdivisi dari segitiga. Memecah satu segitiga menjadi 4 segitiga kongruen (subdivisi titik tengah/Loop) adalah subdivisi sah! Latihan: periksa apakah menghapus satu sisi diagonal lalu menggantinya dengan diagonal lain pada persegi adalah subdivisi dari triangulasi awal (jawaban: bukan, karena dua sisi baru berpotongan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subdivisi permukaan halus (Catmull–Clark) untuk grafika komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi payung bagi subdivisi barisentrik (Subbab 11B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan verteks di tengah sisi satu segitiga tanpa membelah segitiga tetangganya (melanggar syarat irisan bersih!).</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi subdivisi barisentrik sd(K)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan subdivisi barisentrik sd(K) sebagai kompleks bendera (flag complex) dari poset muka K: verteksnya adalah baricenter b(σ) dan simpleksnya adalah rantai muka σ_0 &lt; σ_1 &lt; … &lt; σ_k.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membangun sd(Δ¹) dan sd(Δ²) lengkap dengan jumlah verteks, sisi, dan mukanya.</p>

  <h4>Poin bahasan</h4>
  <p>Baricenter b(σ) = (1/(k+1)) ∑ v_i; rantai inklusi sejati σ_0 ⊂ σ_1 ⊂ … ⊂ σ_k; sd(Δ²) memiliki 7 verteks, 12 sisi, 6 segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpleks di sd(K) berkorespondensi 1-ke-1 dengan rantai tegas σ_0 ⊊ σ_1 ⊊ … ⊊ σ_k di K (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Letakkan satu verteks baru b(σ) di pusat tiap simpleks berdimensi ≥ 1; (2) Urutkan semua muka berdasarkan inklusi; (3) Hubungkan setiap rantai inklusi tegas menjadi simpleks di sd(K).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tunggal Δ²: ada 3 verteks (dim 0), 3 titik tengah sisi (dim 1), dan 1 titik pusat muka (dim 2) ⇒ V = 7. Jumlah rantai panjang 1 (sisi) adalah 6 (ke tepi) + 6 (dari pusat ke 6 titik tepi) = 12 sisi. Jumlah rantai panjang 2 (segitiga) adalah 3! = 6 segitiga! Cek Euler: 7 − 12 + 6 = 1! Latihan: hitung V, E, F, dan T dari subdivisi barisentrik tetrahedron penuh sd(Δ³) (jawaban: V = 15, T = 4! = 24).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator rantai subdivisi sd pada homologi singular (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi inti yang menjamin keberlakuan Teorema Aproksimasi Simplicial (Bab 5D).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa jumlah n-simpleks di sd(Δ^n) adalah (n + 1)!, bukan 2^n.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran mesh(K) dan lema penurunan diameter d/(d+1)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap simpleks σ berdimensi paling besar d, setiap simpleks τ di sd(σ) memiliki diameter ≤ (d/(d+1)) · diam(σ).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung batas atas mesh(sd^m(K)) setelah m iterasi subdivisi barisentrik.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi mesh(K) = max_{σ ∈ K} diam(σ); pembuktian memakai konveksitas jarak ||b(σ) − v_i|| ≤ (d/(d+1)) diam(σ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dim(K) = d, maka mesh(sd(K)) ≤ (d/(d+1)) mesh(K), sehingga mesh(sd^m(K)) ≤ (d/(d+1))^m mesh(K) → 0 (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung jarak dari baricenter b(σ) ke salah satu verteks v_0: ||b(σ) − v_0|| = (1/(k+1)) ||∑_{i=1}^{k} (v_i − v_0)|| ≤ (k/(k+1)) diam(σ); (2) Karena k ≤ d, nilai maksimumnya d/(d+1); (3) Iterasikan m kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga sama sisi bersisi 1 (d = 2, mesh(K) = 1), satu kali subdivisi barisentrik memberi mesh(sd(K)) ≤ 2/3 ≈ 0,667. Setelah m = 5 kali iterasi, mesh(sd⁵(K)) ≤ (2/3)⁵ = 32/243 ≈ 0,132! Untuk d = 3, rasionya 3/4 = 0,75. Latihan: berapa nilai m terkecil agar mesh(sd^m(K)) &lt; 0,1 untuk d = 2 dan mesh awal 1? (jawaban: m = 6 karena (2/3)^6 = 64/729 ≈ 0,0878 &lt; 0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kualitas sudut segitiga pada simulasi numerik (triangulasi Delaunay).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan hitungan eksplisit yang dibutuhkan Teorema Aproksimasi Simplicial Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah iterasi m untuk mengecilkan mesh bebas dari dimensi d.</p>

  </details>

  <details>
  <summary><h3>D. Subdivisi stellar dan operasi Pachner (bistellar flips)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas subdivisi stellar pada satu simpleks serta flip 2-ke-2 (diagonal flip) pada triangulasi permukaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu melakukan flip diagonal pada dua segitiga bersebelahan tanpa mengubah V, E, atau F.</p>

  <h4>Poin bahasan</h4>
  <p>Flip 2-ke-2 pada segiempat konveks; syarat tidak ada sisi duplikat setelah flip; sifat invariansi χ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan 2D, bistellar flip mencakup: (1-ke-3), (3-ke-1), dan (2-ke-2) (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil dua segitiga [a, b, c] dan [b, c, d] yang berbagi sisi [b, c]; (2) Periksa bahwa sisi [a, d] BELUM ada di K; (3) Ganti keduanya dengan [a, b, d] dan [a, c, d].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua segitiga yang membentuk persegi, flip 2-ke-2 menukar diagonal [b, c] dengan [a, d]; perubahan jumlah simpleks adalah ΔV = 0, ΔE = 0, ΔF = 0. Menurut Teorema Pachner, dua triangulasi PL dari manifold tertutup yang sama saling terhubung oleh barisan hingga flip bistellar! Latihan: jelaskan kapan flip 2-ke-2 dilarang pada torus 7 verteks (petunjuk: karena K_7 sudah lengkap, sisi [a, d] pasti sudah ada!).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Pachner berada di topologi PL tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk komputasi mesh dan triangulasi Delaunay di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan flip diagonal pada dua segitiga tanpa mengecek apakah sisi baru sudah ada di tempat lain pada kompleks.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan subdivisi barisentrik vs subdivisi titik tengah (4-segitiga)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan laju pertumbuhan jumlah segitiga dan kualitas sudut antara subdivisi barisentrik (1 → 6 segitiga) dengan subdivisi titik tengah (1 → 4 segitiga).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memilih metode subdivisi yang tepat sesuai tujuan (teoretis vs komputasional).</p>

  <h4>Poin bahasan</h4>
  <p>Barisentrik menghasilkan 6^m segitiga dan sudut makin lancip; titik tengah menghasilkan 4^m segitiga kongruen dan menjaga kualitas sudut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah m iterasi pada Δ²: F_barisentrik = 6^m, F_titik_tengah = 4^m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bandingkan faktor kali per iterasi (6 vs 4); (2) Bandingkan mesh (2/3 vs 1/2); (3) Pilih barisentrik untuk bukti umum dimensi tinggi dan titik tengah untuk grafika/FEM 2D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 3 kali subdivisi dari 1 segitiga: subdivisi barisentrik menghasilkan 6³ = 216 segitiga (banyak yang sangat lancip!), sedangkan subdivisi titik tengah hanya 4³ = 64 segitiga yang semuanya sebangun dengan segitiga awal (mesh = (1/2)³ = 0,125). Latihan: hitung rasio pertumbuhan jumlah segitiga barisentrik dibanding titik tengah pada m = 4 (jawaban: 1296/256 ≈ 5,06).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode elemen hingga (FEM) secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori Bab 11 ke aplikasi komputasi Bab 16 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap subdivisi barisentrik efisien untuk mesh komputasi 2D atau 3D.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pseudomanifold, Kondisi Link, dan Triangulasi Manifold</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan kriteria kombinatoris eksak untuk mengenali apakah suatu kompleks simplicial K benar-benar merealisasikan manifold topologis berdimensi n.</p>

  <details>
  <summary><h3>A. Definisi pseudomanifold berdimensi n</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan n-pseudomanifold melalui tiga syarat kombinatoris: murni berdimensi n, tak bercabang (tiap (n-1)-simpleks di paling banyak 2 n-simpleks), dan terhubung kuat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji ketiga syarat pseudomanifold pada kompleks 2-dimensi.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat (1) pure n; (2) non-branching (setiap (n-1)-face milik 1 atau 2 n-simplex); (3) strongly connected.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K adalah n-pseudomanifold tanpa batas jika: pure n, tiap (n−1)-simpleks di tepat 2 n-simpleks, dan graf dual facet terhubung (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan semua simpleks maksimal berdimensi n; (2) Periksa derajat insidensi tiap (n−1)-simpleks = 2 (atau 1 untuk batas); (3) Periksa bahwa kita dapat berjalan dari satu n-simpleks ke n-simpleks lain melewati (n−1)-simpleks bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Permukaan bola S², torus T², RP², dan botol Klein semuanya adalah 2-pseudomanifold tanpa batas. Namun dua bola S² yang bertemu di satu titik tunggal (pinched sphere) BUKAN pseudomanifold karena gagal terhubung kuat (tidak bisa berjalan melintasi satu titik saja tanpa melewati sisi bersama)! Latihan: apakah 3 segitiga yang berbagi satu sisi bersama merupakan pseudomanifold? (jawaban: tidak, melanggar syarat non-branching).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homologi orientasi pada pseudomanifold (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan langkah pertama sebelum syarat link manifold di Subbab 12B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap 2-pseudomanifold otomatis adalah 2-manifold (padahal kerucut ganda yang bertemu di 1 titik gagal!).</p>

  </details>

  <details>
  <summary><h3>B. Kondisi link untuk triangulasi 2-manifold (permukaan)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kompleks simplicial hingga murni 2-dimensi K adalah triangulasi permukaan tertutup ⇔ tautan Lk(v) tiap verteks v isomorfik ke siklus C_k (k ≥ 3).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan apakah suatu daftar segitiga abstrak merupakan permukaan tertutup atau berbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Permukaan tertutup: ∀ v ∈ V, Lk(v) ≅ C_k (k ≥ 3); permukaan berbatas: Lk(v) ≅ C_k (interior) atau lintasan P_k (batas).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K (hingga, 2D) adalah triangulasi 2-manifold tanpa batas ⇔ ∀ v ∈ V(K), |Lk(v)| ≅ S¹ (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk setiap verteks v, daftar semua sisi {u, w} sehingga {v, u, w} ∈ K; (2) Susun sisi-sisi tersebut menjadi graf Lk(v); (3) Pastikan Lk(v) berupa satu siklus tunggal terhubung (bukan dua siklus terpisah atau graf bercabang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 'torus terjepit' (pinched torus) atau dua bola yang bersentuhan di satu verteks v, setiap sisi masih dimiliki tepat 2 segitiga, tetapi Lk(v) adalah gabungan dua siklus saling lepas C_3 ⊔ C_3 (bukan satu siklus tunggal!), sehingga ruang itu bukan 2-manifold! Latihan: periksa Lk(0) pada RP²_6 (Bab 9A) dan pastikan berupa C_5 tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Kondisi link pada dimensi 3 dan lebih tinggi jauh lebih halus (Subbab 12C).</p>

  <h4>Keterkaitan</h4>
  <p>Uji verifikasi wajib untuk semua triangulasi permukaan pada Bab 8, 9, dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa derajat sisi = 2 lalu langsung menyimpulkan kompleks adalah 2-manifold tanpa memeriksa Lk(v).</p>

  </details>

  <details>
  <summary><h3>C. Kondisi link untuk triangulasi manifold berdimensi tinggi n ≥ 3</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan syarat cukup PL-manifold: setiap verteks memiliki |Lk(v)| ≅ S^{n-1} (PL-bola), sambil menyebut singkat adanya triangulasi non-PL (bola homologi Poincaré).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami perbedaan antara triangulasi kombinatoris (PL-manifold) dan triangulasi topologis umum pada dimensi ≥ 5.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat |Lk(v)| ≅ S^{n-1} (PL) untuk manifold tanpa batas, dan D^{n-1} untuk batas; catatan singkat Teorema Edwards–Cannon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∀ v ∈ V(K), Lk(v) adalah PL-homeomorfik ke S^{n-1}, maka |K| adalah manifold topologis berdimensi n (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk n = 3, periksa apakah Lk(v) setiap verteks adalah triangulasi S² (memenuhi V − E + F = 2 dan siklus link); (2) Untuk n ≥ 4, periksa secara bertahap dimensi tautannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada batas 4-simpleks ∂Δ⁴ (yang adalah S³), tautan setiap verteks v adalah batas tetrahedron ∂Δ³ ≅ S², sehingga ∂Δ⁴ jelas adalah manifold 3-dimensi! Latihan: tentukan Lk(v) untuk satu verteks pada triangulasi produk S¹ × S² (harus berupa S²).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori dalam tentang suspensi ganda bola homologi Poincaré (Cannon 1979) di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa pengujian manifold menjadi makin kompleks di dimensi n ≥ 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa hanya dengan memeriksa setiap (n−1)-simpleks punya 2 tetangga, kompleks 3D pasti berupa 3-manifold.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi fitur non-manifold pada data mesh 3D</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan kondisi pseudomanifold dan link menjadi tiga cek algoritma sederhana untuk mendeteksi cacat mesh (sisi-T, verteks-jepit, muka terbalik).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengidentifikasi ketiga jenis cacat non-manifold pada mesh segitiga komputer.</p>

  <h4>Poin bahasan</h4>
  <p>Sisi non-manifold (insidensi ≥ 3 segitiga); verteks non-manifold (Lk(v) &gt; 1 komponen); orientasi tak konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek lokal mesh: ∀ e, deg_F(e) ∈ {1, 2}; ∀ v, komponen_terhubung(Lk(v)) = 1 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Buat tabel hash sisi → daftar segitiga pemuatnya; (2) Tandai semua sisi dengan panjang daftar ≥ 3; (3) Untuk tiap verteks, bangun Lk(v) dan hitung komponen terhubungnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah balok yang dua sudutnya bersentuhan tepat di satu verteks memiliki deg_F(e) = 2 di semua sisi, namun pada verteks sentuh tersebut Lk(v) terbelah menjadi dua siklus terpisah — terdeteksi langsung oleh cek komponen terhubung! Latihan: jelaskan bagaimana mendeteksi lubang pada mesh tertutup (jawaban: cari sisi dengan deg_F(e) = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma perbaikan mesh (hole filling / remeshing).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Buku 35 ke aplikasi grafika komputer dan cetak 3D di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka semua file OBJ/STL yang hanya berisi segitiga pasti merupakan manifold valid.</p>

  </details>

  <details>
  <summary><h3>E. Orientabilitas kombinatoris pada 2-manifold triangulasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara memeriksa orientabilitas permukaan triangulasi dengan memberi orientasi siklis pada tiap segitiga sehingga setiap sisi bersama dilalui berlawanan arah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan apakah suatu daftar segitiga abstrak bersifat orientabel atau non-orientabel secara kombinatoris.</p>

  <h4>Poin bahasan</h4>
  <p>Orientasi siklis [a, b, c] = [b, c, a] = [c, a, b]; syarat konsistensi pada sisi bersama [b, c] dan [c, b].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>K orientabel ⇔ ada pilihan orientasi pada tiap 2-simpleks sehingga tiap sisi interior menerima tepat satu tanda + dan satu tanda − (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pilih satu segitiga awal dan tetapkan orientasi siklisnya; (2) Propagasi ke seluruh tetangga lewat syarat sisi bersama berlawanan arah (BFS); (3) Jika tidak pernah terjadi konflik, K orientabel; jika konflik, K non-orientabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pita Möbius 5 verteks (Bab 8C), mulai dari [0,1,2] → memaksa [2,1,3] → [2,3,4] → [4,3,0] → [4,0,1]; cek sisi {0,1}: di [0,1,2] terarah 0→1 dan di [4,0,1] juga 0→1 (KONFLIK!). Jadi pita Möbius non-orientabel! Latihan: lakukan propagasi yang sama pada ∂Δ³ untuk memverifikasi orientabilitas bola S².</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitannya dengan grup homologi puncak H_2(K; Z) berada di Buku 31.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju kelas fundamental dan homologi simplicial Buku 31.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal bahwa 'semua permukaan yang tidak dapat digambar di R³ adalah non-orientabel' (benar untuk permukaan tertutup, namun pita Möbius bisa digambar di R³ dan tetap non-orientabel!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kompleks Simplicial Minimal dan Batas Bawah Jumlah Verteks</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara sistematis batas bawah jumlah verteks V bagi triangulasi permukaan tertutup menggunakan rumus Euler dan batas graf sederhana (batas Heawood).</p>

  <details>
  <summary><h3>A. Penurunan umum batas bawah Heawood dari rumus Euler</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan pertidaksamaan kuadrat V² − 7V + 6χ ≥ 0 yang berlaku untuk semua triangulasi permukaan tertutup dengan karakteristik Euler χ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan rumus V ≥ ⌈(7 + √(49 − 24χ))/2⌉ dari V − E + F = χ, 3F = 2E, dan E ≤ C(V, 2).</p>

  <h4>Poin bahasan</h4>
  <p>Eliminasi F = (2/3)E dan E = 3(V − χ); batas graf lengkap E ≤ V(V − 1)/2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V ≥ ⌈(7 + √(49 − 24χ))/2⌉ untuk setiap triangulasi permukaan tertutup ber-karakteristik Euler χ (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis 3(V − χ) ≤ V(V − 1)/2; (2) Kalikan 2 dan rapikan menjadi V² − 7V + 6χ ≥ 0; (3) Cari akar positif V = (7 + √(49 − 24χ))/2; (4) Bulatkan ke atas karena V bilangan bulat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk χ = 2 (S²): (7 + √1)/2 = 4. Untuk χ = 1 (RP²): (7 + √25)/2 = 6. Untuk χ = 0 (T² &amp; Klein): (7 + √49)/2 = 7. Untuk χ = −2 (Σ_2): (7 + √97)/2 ≈ 8,42 ⇒ V ≥ 9 (kenyataannya minimum Σ_2 adalah 10!). Latihan: hitung batas bawah Heawood untuk permukaan genus g = 3 (χ = −4) (jawaban: ⌈(7 + √145)/2⌉ = 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti pencapaian batas (Teorema Ringel–Youngs) berada di teori graf topologis tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi perhitungan spesifik Bab 7B dan Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan ke atas (ceiling) ketika nilai akar kuadrat bukan bilangan bulat.</p>

  </details>

  <details>
  <summary><h3>B. Konsep triangulasi neighborly (K_V terbenam penuh)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan sebuah triangulasi mencapai kesamaan tepat E = C(V, 2), yaitu saat graf dasarnya K^(1) adalah graf lengkap K_V (triangulasi neighborly).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji syarat keterbagian V ≡ 0, 3, 4, atau 7 (mod 12) bagi permukaan orientabel neighborly.</p>

  <h4>Poin bahasan</h4>
  <p>Persamaan χ = V(7 − V)/6 ∈ Z ⇒ V(7 − V) ≡ 0 (mod 6); untuk orientabel χ genap ⇒ V ≡ 0, 3, 4, 7 (mod 12).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi neighborly dari permukaan tertutup memenuhi E = V(V − 1)/2 dan χ = V(7 − V)/6 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa apakah V(7 − V) habis dibagi 6 (atau 12 bila orientabel); (2) Hitung χ = V(7 − V)/6; (3) Cek apakah permukaan tersebut memiliki genus yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai-nilai kecil neighborly orientabel: V = 4 ⇒ χ = 2 (S², ∂Δ³); V = 7 ⇒ χ = 0 (T², Császár); V = 12 ⇒ χ = −10 (Σ_6). Untuk non-orientabel: V = 6 ⇒ χ = 1 (RP²_6); V = 9 ⇒ χ = −3 (N_5). Latihan: periksa apakah ada permukaan orientabel neighborly dengan V = 8 (jawaban: tidak, karena 8(−1)/6 = −4/3 bukan bilangan bulat).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi current graphs milik Ringel–Youngs.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan panggung bagi kajian bintang Bab 14 (torus 7 verteks neighborly).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap permukaan dengan genus g tertentu pasti memiliki triangulasi neighborly.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa beberapa permukaan gagal mencapai batas Heawood?</h3></summary>

  <p><strong>Catatan:</strong> Meninjau tiga pengecualian paling terkenal (Ringel–Youngs/Jungerman–Ringel) di mana V_min melampaui batas bawah Heawood sebesar +1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mengetahui secara akurat tiga pengecualian klasik: botol Klein (V=8 vs 7), Σ_2 (V=10 vs 9), dan N_3 (V=9 vs 8).</p>

  <h4>Poin bahasan</h4>
  <p>Tabel selisih V_min vs Heawood: Klein (χ=0: 8 vs 7), Σ_2 (χ=−2: 10 vs 9), N_3 (χ=−1: 9 vs 8).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Teorema Jungerman–Ringel (1980), untuk semua permukaan tertutup selain Σ_2, Klein, dan N_3, batas Heawood tercapai tepat (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung batas Heawood; (2) Periksa daftar pengecualian {Klein, Σ_2, N_3}; (3) Tambahkan +1 jika termasuk salah satu dari tiga pengecualian tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Σ_2 (genus 2, χ = −2), batas Heawood adalah 9; jika V = 9, maka E = 3(9 − (−2)) = 33, sedangkan K_9 memiliki 36 sisi — hanya 3 sisi yang kurang! Pemeriksaan kombinatoris ketat membuktikan graf komplemen 3 sisi pada 9 verteks tidak dapat ditriangulasi menjadi Σ_2, sehingga V_min(Σ_2) = 10. Latihan: hitung jumlah sisi yang 'kurang' dari K_V untuk botol Klein pada V = 8 dan Σ_2 pada V = 10 (jawaban: 4 dan 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh kasus Σ_2 dan N_3 dilakukan lewat pencarian kombinatoris lengkap di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa batas perlu Euler bukan cerita akhir dalam topologi kombinatoris.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas bawah Heawood selalu eksak tanpa satu pun pengecualian.</p>

  </details>

  <details>
  <summary><h3>D. Batas bawah triangulasi untuk bola dimensi tinggi S^n</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap dimensi n ≥ 1, triangulasi minimum S^n adalah ∂Δ^{n+1} yang memiliki tepat n + 2 verteks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa tidak mungkin mentriangulasi S^n dengan n + 1 verteks atau kurang.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat bahwa satu simpleks-n memiliki n + 1 verteks dan batasnya adalah S^{n-1}; untuk menutup S^n perlu minimal 1 verteks lagi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>V_min(S^n) = n + 2 (dicapai secara unik oleh ∂Δ^{n+1}) (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Misalkan K adalah triangulasi S^n dengan V ≤ n + 1; (2) Maka K adalah subkompleks dari Δ^n (simpleks penuh); (3) Subkompleks sejati dari Δ^n tidak mungkin memuat seluruh ∂Δ^n dan sekaligus tetap tertutup berdimensi n tanpa menjadi seluruh ∂Δ^n (≅ S^{n-1}).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S^0: V_min = 2. Untuk S¹: V_min = 3 (C_3). Untuk S²: V_min = 4 (∂Δ³). Untuk S³: V_min = 5 (∂Δ⁴). Pola linear V_min = n + 2 berlaku di semua dimensi! Latihan: berapa banyak n-simpleks dalam triangulasi minimum S^n? (jawaban: n + 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dugaan batas bawah umum bagi manifold dimensi n ≥ 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan Bab 7D dengan tema minimalitas Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis V_min(S^n) = n + 1 karena tertukar dengan jumlah verteks simpleks-n penuh Δ^n.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan antara V_min dengan bilangan pewarnaan peta (Heawood)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara singkat kaitan historis antara triangulasi neighborly permukaan tertutup dengan Teorema Warna Peta Heawood (misal 7 warna pada torus).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami mengapa graf K_7 pada torus membuktikan bahwa 7 warna memang diperlukan pada torus.</p>

  <h4>Poin bahasan</h4>
  <p>Dualitas antara pewarnaan negara peta dengan pewarnaan verteks triangulasi; 7 daerah saling bertetangga pada torus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permukaan tertutup dengan χ ≤ 1, bilangan kromatik maksimum adalah H(χ) = ⌊(7 + √(49 − 24χ))/2⌋ (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil triangulasi neighborly (K_V terbenam di permukaan); (2) Bentuk dekomposisi dual (tiap verteks menjadi 1 negara/wilayah); (3) Karena setiap dua verteks terhubung sisi, setiap dua negara berbagi batas sisi, sehingga perlu V warna berbeda!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada torus (χ = 0), triangulasi 7 verteks memuat K_7, sehingga dualnya membagi torus menjadi 7 daerah heksagonal yang setiap pasangnya saling bersentuhan di satu segmen batas — membuktikan 7 warna mutlak diperlukan di torus! (Bandingkan dengan bola/bidang datar yang hanya perlu 4 warna.) Latihan: berapa banyak negara saling bertetangga di RP² hasil dualisasi RP²_6? (jawaban: 6 negara, sesuai bilangan kromatik RP² = 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Empat Warna pada bidang datar (Appel–Haken).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi konteks geometris menarik bagi kajian kasus torus 7 verteks di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dual dari triangulasi neighborly memiliki jumlah warna kurang dari V.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kajian Kasus: Triangulasi Minimum Torus (7 Verteks, 21 Sisi, 14 Muka)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh bintang topologi kombinatoris: triangulasi minimum torus T²_7 (Császár / Möbius) dengan 7 verteks, 21 sisi, dan 14 muka segitiga.</p>

  <details>
  <summary><h3>A. Daftar eksplisit 14 segitiga T²_7 dengan simetri siklis Z/7Z</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan representasi siklis mod 7 yang paling ringkas untuk seluruh 14 segitiga T²_7 pada himpunan verteks {0, 1, 2, 3, 4, 5, 6}.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan seluruh 14 segitiga T²_7 hanya dari dua segitiga generator melalui pergeseran modulo 7.</p>

  <h4>Poin bahasan</h4>
  <p>Generator {i, i+1, i+3} dan {i, i+2, i+3} (mod 7) untuk i = 0, 1, …, 6; total 7 + 7 = 14 segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T²_7 = {{i, i+1, i+3}, {i, i+2, i+3} : i ∈ Z/7Z} (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung orbit pertama {i, i+1, i+3} mod 7 (7 segitiga); (2) Hitung orbit kedua {i, i+2, i+3} mod 7 (7 segitiga); (3) Periksa bahwa tidak ada dua segitiga sama (karena selisih siklisnya berbeda: (1, 2, 4) vs (2, 1, 4)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Orbit 1: {0,1,3}, {1,2,4}, {2,3,5}, {3,4,6}, {4,5,0}, {5,6,1}, {6,0,2}. Orbit 2: {0,2,3}, {1,3,4}, {2,4,5}, {3,5,6}, {4,6,0}, {5,0,1}, {6,1,2}. Perhatikan V = 7, dan selisih antar verteks mencakup ±1, ±2, ±3 mod 7 sehingga seluruh C(7, 2) = 21 sisi K_7 muncul! Latihan: periksa apakah segitiga {0, 1, 2} termasuk dalam T²_7 (jawaban: tidak).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma enumerasi seluruh triangulasi torus non-isomorfik.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan secara eksplisit batas Heawood V = 7 dari Bab 13A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis {i, i+1, i+2} sebagai generator (itu menghasilkan sisi ganda dan melanggar struktur torus!).</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi sisi ganda, derajat sisi, dan kelengkapan graf K_7</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi secara aljabar bahwa setiap satu dari 21 sisi {a, b} ⊂ Z/7Z muncul tepat dalam 2 segitiga berbeda di T²_7.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa ketiga kelas selisih (1, 2, 3 mod 7) masing-masing memiliki insidensi segitiga tepat 2.</p>

  <h4>Poin bahasan</h4>
  <p>Analisis selisih 1 ({0,1}), selisih 2 ({0,2}), dan selisih 3 ({0,3}) mod 7; simetri Z/7Z menyelesaikan seluruh 21 sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sisi e ∈ E(T²_7) dimuat oleh tepat 2 segitiga, sehingga E = 3F/2 = 21 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Karena simetri rotasi mod 7, cukup periksa 3 sisi wakil: {0, 1} (selisih 1), {0, 2} (selisih 2), dan {0, 3} (selisih 3); (2) Temukan semua segitiga di T²_7 yang memuat tiap wakil; (3) Pastikan jumlahnya masing-masing tepat 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Wakil {0, 1} ada di {0,1,3} dan {5,0,1} (2 segitiga). Wakil {0, 2} ada di {6,0,2} dan {0,2,3} (2 segitiga). Wakil {0, 3} ada di {0,1,3} dan {0,2,3} (2 segitiga). Karena 3 orbit × 7 sisi = 21 sisi unik, semua 21 sisi K_7 tercakup tepat dua kali! Latihan: periksa derajat segitiga sisi {2, 5} (selisih 3) secara langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa struktur kombinatoris; penyematan polihidron Császár di R³ dibahas di Subbab 14E.</p>

  <h4>Keterkaitan</h4>
  <p>Memenuhi syarat pseudomanifold tak bercabang (Bab 12A).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah 14 × 3 / 2 = 21 sisi saja sudah cukup tanpa memeriksa apakah ada sisi yang dipakai 3 atau 4 kali.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi tautan Lk(0) = C_6 dan orientabilitas T²_7</h3></summary>

  <p><strong>Catatan:</strong> Menghitung tautan verteks 0 secara eksplisit untuk membuktikan |Lk(0)| ≅ S¹ dan mengonfirmasi orientabilitas seluruh 14 segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyusun siklus 6 verteks Lk(0) dan menetapkan orientasi konsisten pada kedua orbit segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>6 segitiga yang memuat 0; siklus Lk(0): 1−3−2−6−4−5−1; orientasi [i, i+1, i+3] dan [i, i+3, i+2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lk(0) = C_6 = (1, 3, 2, 6, 4, 5) dan semua 14 segitiga terorientasi konsisten (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Daftar semua 6 segitiga yang memuat 0: {0,1,3}, {0,2,3}, {6,0,2}, {4,6,0}, {4,5,0}, {5,0,1}; (2) Hapus 0 untuk memperoleh sisi-sisi Lk(0): {1,3}, {2,3}, {2,6}, {4,6}, {4,5}, {1,5}; (3) Rangkai menjadi siklus tunggal 1−3−2−6−4−5−1!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji orientabilitas: beri orientasi + pada orbit 1 yaitu [i, i+1, i+3] dan orientasi pada orbit 2 yaitu [i, i+3, i+2]. Cek sisi bersama {0, 3}: di [0,1,3] terarah 3→0, sedangkan di [0,3,2] terarah 0→3 (berlawanan!). Cek {0, 1}: di [0,1,3] terarah 0→1, di [5,1,0] (dari [5,0,1]→[5,1,0]) terarah 1→0 (berlawanan!). Cek {0, 2}: di [0,3,2] terarah 2→0, di [6,0,2] terarah 0→2 (berlawanan!). Maka T²_7 orientabel! Latihan: hitung χ = 7 − 21 + 14 = 0 untuk menyimpulkan |T²_7| ≅ T².</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi permukaan penuh merujuk ke Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuktian lengkap dan tuntas bahwa kompleks abstrak T²_7 adalah triangulasi torus sejati!</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung orientasi orbit 2 sebagai [i, i+2, i+3] (yang justru berkonflik dengan orbit 1 pada sisi {i, i+3}).</p>

  </details>

  <details>
  <summary><h3>D. Menggambar jaring datar (unfolding) T²_7 di persegi torus</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan daftar 14 segitiga T²_7 kembali ke persegi datar dengan identifikasi tepi berlawanan agar terlihat secara visual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memetakan 14 segitiga pada kisi segitiga miring 7 kotak dan mengecek kecocokan semua tepi.</p>

  <h4>Poin bahasan</h4>
  <p>Representasi heksagonal / persegi 7 daerah Voronoi di sekitar tiap verteks; tata letak baris 0−1−2−3−0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap verteks 0–6 muncul di interior atau tepi yang teridentifikasi sesuai vektor translasi kisi Z².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Mulailah dari jajar genjang berbatas [0, 3] dengan dua baris segitiga; (2) Labelkan verteks menurut pergeseran horizontal +1 dan vertikal +2 (mod 7); (3) Pastikan sisi kiri-kanan dan atas-bawah cocok identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Susun barisan bawah: 0, 1, 2, 3, 4, 5, 6, 0 (7 segmen); susun baris atas tergeser sehingga membentuk 14 segitiga tepat tanpa satu pun duplikat. Jika kita mengarsir semua segitiga yang mengelilingi verteks 0, tampak persis 6 segitiga heksagon dengan urutan tetangga 1−3−2−6−4−5! Latihan: verifikasi bahwa 7 daerah dualnya mewarnai torus dengan tepat 7 warna.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas animasi 3D komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani aljabar mod 7 (Subbab 14A) dengan intuisi visual persegi torus (Bab 8B) (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menggeser indeks baris atas sehingga segitiga {0,1,3} dan {0,2,3} tidak bertemu pada sisi {0,3}.</p>

  </details>

  <details>
  <summary><h3>E. Polihedron Császár: realisasi geometris T²_7 di R³ tanpa perpotongan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara singkat polihedron Császár (1949) sebagai realisasi geometris luar biasa dari T²_7 di R³ tanpa satu pun diagonal interior.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami bahwa T²_7 tidak hanya ada secara abstrak, tetapi dapat dibangun dari kayu/kertas di ruang 3D nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Fakta Császár (1949): satu-satunya polihedron tak berlubang-lebih selain tetrahedron yang tidak memiliki diagonal internal (semua 21 pasang verteks terhubung sisi!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Polihedron Császár adalah penyematan linear sepotong-sepotong T²_7 ke R³ (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Catat bahwa tetrahedron memiliki 4 verteks, 6 sisi, 0 diagonal; (2) Polihedron Császár memiliki 7 verteks, 21 sisi, 14 muka, 0 diagonal; (3) Setiap dua titik sudut terhubung oleh satu tepi luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fakta menakjubkan: meskipun batas penyematan umum 2D adalah R⁵ (Bab 3B), T²_7 dapat disematkan dengan muka segitiga datar di R³ dengan koordinat simetris c_2 (sebagai contoh pasangan titik (±3, ∓3, 0), (±3, ±4, 4), (±1, ∓2, 8), (0, 0, 12) atau koordinat klasik Császár). Latihan: hitung jumlah diagonal ruang internal C(V, 2) − E untuk kubus (28 − 12 = 16) dan polihedron Császár (21 − 21 = 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan pembuktian ketiadaan perpotongan diri tiap segitiga secara koordinat penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus torus 7 verteks dengan hubungan nyata ke geometri ruang R³.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa satu-satunya polihedron tanpa diagonal internal di R³ hanyalah tetrahedron.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir Jumlah Simpleks dan Pertumbuhan Kombinatoris (vektor-f)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas batas atas dan batas bawah bagi komponen vektor-f = (f_0, f_1, …, f_d), termasuk relasi Dehn–Sommerville pada bola dan Teorema Batas Atas (ringkas).</p>

  <details>
  <summary><h3>A. Batas trivial f_k ≤ C(f_0, k + 1) dan ukuran total |K|</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan batas atas absolut bagi jumlah simpleks-k dan jumlah total seluruh simpleks dalam kompleks berverteks n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menaksir ukuran maksimum memori yang dibutuhkan untuk menyimpan kompleks simplicial dengan n verteks.</p>

  <h4>Poin bahasan</h4>
  <p>Ketidaksamaan 0 ≤ f_k ≤ C(n, k + 1); total simpleks ≤ 2^n − 1 (dicapai oleh simpleks penuh Δ^{n-1}).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f_0 = n, maka f_k ≤ C(n, k + 1) dan ∑_{k=0}^{d} f_k ≤ ∑_{k=0}^{d} C(n, k + 1) ≤ 2^n − 1 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung batas atas per dimensi C(n, k + 1); (2) Jumlahkan hanya sampai dimensi maksimum d yang relevan (O(n^{d+1}) bila d tetap); (3) Bandingkan dengan eksponensial 2^n − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan n = 10 verteks, jika dimensi tidak dibatasi, jumlah total simpleks bisa mencapai 2^{10} − 1 = 1.023. Namun bila kompleks adalah triangulasi 2-manifold tertutup (d = 2, χ = 2), E hanya 3(10) − 6 = 24 dan F hanya 2(10) − 4 = 16 (total hanya 50 simpleks, jauh di bawah C(10, 3) = 120!). Latihan: hitung batas atas f_2 untuk kompleks berdimensi 2 dengan 12 verteks (jawaban: C(12, 3) = 220).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kompresi struktur data simplex tree.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung sebelum batas ketat pada manifold di Subbab 15B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jumlah segitiga pada triangulasi permukaan selalu tumbuh seperti O(n³) (padahal linear O(n)!).</p>

  </details>

  <details>
  <summary><h3>B. Pertumbuhan linear E dan F pada triangulasi permukaan tetap χ</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap permukaan tertutup dengan χ tetap, E = 3V − 3χ = O(V) dan F = 2V − 2χ = O(V) tumbuh secara linear terhadap jumlah verteks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memprediksi tepat jumlah sisi dan segitiga dari suatu permukaan saat jumlah verteksnya dilipatgandakan.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus linier eksak E = 3(V − χ) dan F = 2(V − χ); rasio asimtotik V : E : F → 1 : 3 : 2 saat V → ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permukaan tertutup ber-triangulasi dengan χ tetap: E = 3V − 3χ, F = 2V − 2χ (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tetapkan χ permukaan; (2) Masukkan nilai V ke E = 3V − 3χ dan F = 2V − 2χ; (3) Hitung rasio E/V dan F/V saat V besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk triangulasi bola S² (χ = 2) dengan V = 1.000 verteks, pasti ada tepat E = 2.994 sisi dan F = 1.996 segitiga (rasio V:E:F ≈ 1 : 2,994 : 1,996). Pada torus (χ = 0) dengan V = 1.000, tepat E = 3.000 dan F = 2.000! Latihan: berapa tambahan sisi dan segitiga pada bola S² bila jumlah verteks dinaikkan dari 500 ke 600? (jawaban: +300 sisi dan +200 segitiga).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk triangulasi 2-manifold tertutup (bukan kompleks 2D umum).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa mesh permukaan 3D berskala jutaan verteks tetap efisien disimpan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus F = 2V − 4 pada permukaan dengan banyak lubang batas tanpa mengoreksi suku batas b.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi batas pada triangulasi 2-manifold dengan batas b sisi</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus eksak E dan F ketika permukaan 2-manifold memiliki b sisi batas (boundary edges) yang masing-masing hanya dimuat 1 segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung E dan F dari V, χ, dan jumlah sisi batas b pada cakram, silinder, atau pita Möbius.</p>

  <h4>Poin bahasan</h4>
  <p>Relasi ganda 3F = 2E_int + b = 2E − b; substitusi ke V − E + F = χ menghasilkan E = 3V − 3χ − b dan F = 2V − 2χ − b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada 2-manifold berbatas dengan b sisi batas: E = 3V − 3χ − b dan F = 2V − 2χ − b (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung b = jumlah sisi batas (sama dengan jumlah verteks batas karena batas berupa gabungan siklus); (2) Substitusi F = (2E − b)/3 ke rumus Euler; (3) Pecahkan untuk E lalu F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tunggal Δ² (cakram D², χ = 1, V = 3, b = 3): E = 3(3) − 3(1) − 3 = 3 dan F = 2(3) − 2(1) − 3 = 1 (cocok!). Uji pada pita Möbius 5 verteks (χ = 0, V = 5, b = 5): E = 15 − 0 − 5 = 10 dan F = 10 − 0 − 5 = 5 (cocok!). Latihan: hitung E dan F untuk silinder (χ = 0) dengan V = 100 dan dua siklus batas masing-masing 20 verteks (b = 40) (jawaban: E = 260, F = 160).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas permukaan berbatas non-manifold.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan rumus Bab 15B agar berlaku pada semua permukaan kompak (tertutup maupun berbatas).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan rumus 3F = 2E saat permukaan memiliki tepi batas terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Pertumbuhan kuadratik pada triangulasi 3-manifold (pengantar)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa berbeda dari dimensi 2 yang selalu linear, jumlah tetrahedron f_3 pada triangulasi 3-bola S³ dengan n verteks dapat tumbuh secara kuadratik O(n²)!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami perbedaan tajam sifat kombinatoris antara triangulasi 2D dan 3D.</p>

  <h4>Poin bahasan</h4>
  <p>Batas atas McMullen (Cyclic polytope): untuk S³ berverteks n, f_1 ≤ C(n, 2) dan f_3 ≤ O(n²); fakta χ(S³) = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada triangulasi S³ berverteks n, berlaku 2f_2 = 4f_3 ⇒ f_2 = 2f_3 dan f_3 = f_1 − f_0 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan sifat tiap segitiga di 2 tetrahedron (4f_3 = 2f_2 ⇒ f_2 = 2f_3); (2) Substitusi ke χ(S³) = f_0 − f_1 + f_2 − f_3 = 0; (3) Peroleh f_3 = f_1 − f_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada S³ = ∂Δ⁴ (f_0 = 5, f_1 = 10), rumus langsung memberi f_3 = 10 − 5 = 5 dan f_2 = 2(5) = 10 (cocok!). Namun karena politop siklis C_4(n) dapat membuat seluruh f_1 = C(n, 2) sisi muncul sekaligus di S³, untuk n = 100 bisa ada f_1 = 4.950 sisi dan f_3 = 4.850 tetrahedron (kuadratik O(n²)!). Latihan: hitung f_2 dan f_3 untuk ∂β⁴ (f_0 = 8, f_1 = 24) (jawaban: f_3 = 16, f_2 = 32).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Batas Atas McMullen berada di teori politop konveks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa mesh tetrahedral 3D jauh lebih berat daripada mesh segitiga 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jumlah tetrahedron pada triangulasi 3-bola selalu linear terhadap jumlah verteks.</p>

  </details>

  <details>
  <summary><h3>E. vektor-h dan persamaan Dehn–Sommerville pada triangulasi bola (ringkas)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas vektor-h sebagai transformasi linear dari vektor-f yang menunjukkan simetri indah h_k = h_{d-k} pada setiap bola simplicial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung vektor-h untuk bola S¹ dan S² serta memeriksa sifat simetrinya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi h_k = ∑_{i=0}^{k} (−1)^{k−i} C(d − i, k − i) f_{i-1} (dengan f_{-1} = 1); simetri Dehn–Sommerville h_k = h_{d-k}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap triangulasi bola S^{d-1}, berlaku h_k = h_{d-k} untuk semua 0 ≤ k ≤ d (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun (f_{-1}, f_0, …, f_{d-1}) dengan f_{-1} = 1; (2) Hitung h_k memakai jumlah binomial berseling tanda; (3) Periksa kesetangkupan h_0 = h_d, h_1 = h_{d-1}, dan seterusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada oktahedron S² (d = 3, f = (1, 6, 12, 8)): h_0 = 1; h_1 = 6 − 3(1) = 3; h_2 = 12 − 2(6) + 3(1) = 3; h_3 = 8 − 12 + 6 − 1 = 1! Diperoleh h = (1, 3, 3, 1) yang simetris sempurna! Latihan: hitung vektor-h untuk tetrahedron kosong ∂Δ³ (d = 3, f = (1, 4, 6, 4)) (jawaban: h = (1, 1, 1, 1)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema g bagi politop simplicial (Stanley–Billera–Lee).</p>

  <h4>Keterkaitan</h4>
  <p>Penutup analitis dari analisis kuantitatif jumlah simpleks Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku f_{-1} = 1 (simpleks kosong) ketika menghitung h_k.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Triangulasi dan Komputasi (Struktur Data, Kompleks Čech &amp; Vietoris–Rips)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana konsep klasik kompleks simplicial menjadi fondasi modern dalam algoritma geometri komputasional dan analisis data topologis (TDA).</p>

  <details>
  <summary><h3>A. Representasi data kompleks simplicial dalam komputer</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga cara baku menyimpan kompleks simplicial hingga di komputer: daftar facet, graf Hasse, dan simplex tree.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memilih struktur data yang paling ringkas untuk menyimpan dan melakukan kueri muka/kofase.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar facet (ringkas tapi kueri lambat); graf Hasse (node = simpleks, sisi = insidensi dim ±1); simplex tree (trie terurut berdasarkan label verteks).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam graf Hasse, jumlah simpul = ∑ f_k dan tiap k-simpleks memiliki tepat k + 1 sisi turun ke (k−1)-mukanya (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Beri indeks bilangan bulat 0, 1, …, n − 1 pada semua verteks; (2) Urutkan tiap simpleks secara menaik sebagai tupel; (3) Simpan sebagai daftar facet atau bangun graf Hasse/trie untuk kueri cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menyimpan tetrahedron penuh Δ³ (4 verteks), daftar facet hanya menyimpan satu entri [0, 1, 2, 3], sedangkan graf Hasse menyimpan 15 simpul (atau 16 bila menyertakan ∅) dan 28 sisi insidensi (6·2 + 4·3 + 1·4 = 28). Latihan: hitung jumlah sisi insidensi graf Hasse pada segitiga penuh Δ² (jawaban: 3·2 + 1·3 = 9 sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi kode C++/Python spesifik (hanya rancangan struktur data).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kompleks abstrak Bab 2D dengan pemrograman modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan dua kali lipat satu segitiga dengan urutan berbeda [0, 1, 2] dan [1, 0, 2] tanpa mengurutkan label.</p>

  </details>

  <details>
  <summary><h3>B. Kompleks saraf (Nerve) dari liputan himpunan</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kompleks simplicial abstrak Nrv(𝒰) dari sebarang keluarga himpunan 𝒰: suatu k-simpleks terbentuk bila irisan k + 1 himpunan tak kosong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membangun kompleks saraf Nrv(𝒰) dari liputan selang pada garis real atau cakram pada bidang.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Nrv(𝒰) = {𝒜 ⊆ 𝒰 : 𝒜 hingga, ⋂ 𝒜 ≠ ∅}; pernyataan ringkas Teorema Saraf (Nerve Theorem).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika 𝒰 adalah liputan terbuka baik (semua irisan hingga kontraktibel atau kosong), maka |Nrv(𝒰)| ekuivalen homotopi dengan ⋃ 𝒰 (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Beri label tiap himpunan U_i ∈ 𝒰 sebagai verteks; (2) Untuk tiap pasangan, triplet, dan seterusnya, uji apakah irisan ⋂ U_i tak kosong; (3) Masukkan seluruh subkoleksi beririsan tak kosong ke Nrv(𝒰).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tiga cakram terbuka di bidang saling beririsan dua-dua namun irisan ketiganya kosong, kompleks sarafnya adalah batas segitiga C_3 (≅ S¹) — dan memang gabungan ketiga cakram tersebut membentuk cincin berlubang (≅ S¹)! Bila irisan ketiganya tak kosong, Nrv(𝒰) menjadi segitiga penuh Δ² (kontraktibel). Latihan: bangun Nrv(𝒰) dari empat selang (0, 2), (1, 3), (2, 4), (3, 5) di R (jawaban: lintasan 4 verteks, 3 sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Saraf berada di teori homotopi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi Kompleks Čech pada Subbab 16C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila tiga himpunan beririsan dua-dua maka irisan ketiganya pasti tak kosong.</p>

  </details>

  <details>
  <summary><h3>C. Kompleks Čech dan Kompleks Vietoris–Rips dari awan titik</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kompleks Čech 𝒞_r(P) dan kompleks Vietoris–Rips 𝒱ℛ_r(P) dari awan titik berhingga P di ruang metrik pada skala radius r.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan kedua kompleks tersebut pada 3 titik membentuk segitiga sama sisi.</p>

  <h4>Poin bahasan</h4>
  <p>Čech: irisan bola tertutup ⋂ B(p_i, r) ≠ ∅; Vietoris–Rips: semua jarak berpasangan d(p_i, p_j) ≤ 2r; rantai inklusi 𝒞_r(P) ⊆ 𝒱ℛ_r(P) ⊆ 𝒞_{2r}(P).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>σ ∈ 𝒞_r(P) ⇔ ⋂_{p ∈ σ} B(p, r) ≠ ∅; σ ∈ 𝒱ℛ_r(P) ⇔ ∀ p, q ∈ σ, d(p, q) ≤ 2r (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung jarak berpasangan d(p_i, p_j) untuk titik-titik di P; (2) Untuk Vietoris–Rips, buat graf G dengan sisi bila d ≤ 2r lalu ambil semua klik (kompleks bendera!); (3) Untuk Čech, uji jari-jari bola pembungkus minimum tiap subset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil 3 titik segitiga sama sisi bersisi 2 di R²: diameter tiap pasangan 2, sedangkan jari-jari lingkaran luarnya R = 2/√3 ≈ 1,155. Pada radius r = 1: semua pasangan bola bersentuhan (d = 2 ≤ 2r), sehingga segitiga masuk ke 𝒱ℛ_1(P)! Namun titik pusat belum terjangkau oleh ketiga bola (1 &lt; 1,155), sehingga segitiga belum masuk ke 𝒞_1(P)! Latihan: pada radius r berapa segitiga masuk ke 𝒞_r(P)? (jawaban: r ≥ 2/√3 ≈ 1,155).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan homologi persisten secara penuh (milik analisis data topologis lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Contoh modern paling populer bagaimana kompleks simplicial abstrak digunakan dalam ilmu data.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kompleks Vietoris–Rips dengan kompleks Čech pada ruang Euclidean.</p>

  </details>

  <details>
  <summary><h3>D. Triangulasi Delaunay dan dualitas Voronoi di bidang (ringkas)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep triangulasi Delaunay Del(P) sebagai kompleks saraf dari diagram Voronoi Vor(P) yang memaksimalkan sudut minimum segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memeriksa sifat lingkaran kosong (empty circumcircle) pada dua segitiga bersebelahan.</p>

  <h4>Poin bahasan</h4>
  <p>Diagram Voronoi; dual Delaunay; syarat lingkaran luar tiap segitiga tidak memuat titik lain dari P di interiornya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk P dalam posisi umum di R², Del(P) = Nrv(Vor(P)) adalah triangulasi simplicial valid dari selubung konveks conv(P) (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil segitiga [a, b, c]; (2) Tentukan lingkaran luar yang melalui a, b, c; (3) Pastikan tidak ada titik lain p ∈ P di bagian dalam lingkaran tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat titik di R² membentuk segiempat konveks: hanya satu dari dua diagonalnya yang memenuhi syarat lingkaran kosong (yakni diagonal yang memaksimalkan sudut terkecil), sehingga jika ada diagonal yang melanggar, kita perbaiki dengan flip 2-ke-2 (Bab 11D)! Latihan: apa yang terjadi pada triangulasi Delaunay bila tepat 4 titik terletak pada satu lingkaran? (jawaban: tidak tunggal; kedua diagonal sama-sama sah).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian algoritma sweep-line Fortune / incremental insertion berada di Geometri Komputasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan triangulasi geometris (Bab 6) dengan flip bistellar (Bab 11D) dan saraf (Bab 16B).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa triangulasi Delaunay selalu tunggal meskipun terdapat 4 titik konsiklik.</p>

  </details>

  <details>
  <summary><h3>E. Filtrasi kompleks simplicial dan ide dasar homologi persisten (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan konsep filtrasi ∅ = K_0 ⊆ K_1 ⊆ … ⊆ K_m = K saat radius r ditingkatkan, sebagai pengantar singkat mengapa struktur berjenjang sangat berguna.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami definisi filtrasi simplicial dan bagaimana urutan penambahan simpleks melestarikan ketertutupan muka.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan K_0 ⊆ K_1 ⊆ … ⊆ K_m; aturan setiap simpleks ditambahkan sesudah seluruh mukanya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Filtrasi adalah barisan bersarang subkompleks ∅ = K_0 ⊆ K_1 ⊆ … ⊆ K_m = K (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Beri nilai bobot (misal radius kemunculan r_σ) pada setiap simpleks; (2) Urutkan menaik berdasarkan r_σ (bila sama, dimensi kecil lebih dulu); (3) Periksa bahwa tiap prefiks K_i tetap merupakan subkompleks valid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3 titik segitiga sama sisi bersisi 2: di r = 0 masuk 3 verteks (K_1); di r = 1 masuk 3 sisi membentuk siklus S¹ (K_2); di r = 2/√3 ≈ 1,155 masuk segitiga penuh menutup lubang (K_3). Siklus berdimensi 1 lahir di r = 1 dan mati di r ≈ 1,155! Latihan: susun filtrasi valid dari Δ² dengan urutan penambahan verteks → sisi → muka.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma reduksi matriks batas atau diagram persistensi formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan arah lanjut penerapan modern dari konsep sederhana Buku 35.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan segitiga ke dalam filtrasi sebelum ketiga sisinya dimasukkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Definisi Kompleks dan Triangulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit sepuluh kekeliruan paling sering muncul saat membangun, menggambar, atau memverifikasi kompleks simplicial dan triangulasi ruang.</p>

  <details>
  <summary><h3>A. Salah mengira Δ-kompleks atau CW-kompleks sebagai kompleks simplicial</h3></summary>

  <p><strong>Catatan:</strong> Mengulas kembali mengapa persegi torus 1 verteks atau bola 1 verteks 1 muka gagal memenuhi definisi ketat kompleks simplicial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengidentifikasi loop dan sisi paralel tersembunyi akibat identifikasi tepi.</p>

  <h4>Poin bahasan</h4>
  <p>Cek 3 pelanggaran klasik: verteks ganda dalam 1 simpleks, sisi paralel, dan dua segitiga berbagi 2 atau 3 sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap k-simpleks dalam kompleks simplicial ditentukan TUNGGAL oleh tepat k + 1 verteks BERBEDA (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ganti setiap label titik teridentifikasi dengan satu indeks unik; (2) Jika ada simpleks kehilangan verteks (duplikat), coret status simplicial; (3) Jika ada dua simpleks berbeda memiliki himpunan verteks sama, coret status simplicial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga persegi berurutan pada torus (grid 3 × 1) tampak rapi di kertas, tetapi pada arah vertikal semua verteks baris atas disamakan dengan baris bawah sehingga setiap sisi vertikal adalah loop! Baru pada grid 3 × 3 semua 27 sisi terbebas dari loop maupun sisi paralel. Latihan: periksa apakah 2 segitiga yang saling menempel pada ketiga titik sudutnya (membentuk bantal) sah sebagai kompleks simplicial (jawaban: tidak).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyalahkan penggunaan Δ-kompleks untuk tujuan homologi (Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan garis pemisah yang jelas antara Buku 35 dan Buku 36.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap gambar segitiga di atas kertas identifikasi sebagai 'triangulasi simplicial' tanpa melabeli ulang verteksnya.</p>

  </details>

  <details>
  <summary><h3>B. T-junction dan kegagalan ketertutupan muka</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dua cacat gambar paling sering pada mesh: T-junction (irisan bukan muka bersama) dan segitiga tanpa daftar sisi/verteks pendukung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memperbaiki T-junction dengan membelah segitiga tetangga secara konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh T-junction pada grid adaptif; perbaikan dengan satu sisi tambahan (fan triangulation).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran aksioma (ii) σ_1 ∩ σ_2 ∈ K ∪ {∅} terjadi setiap kali titik sudut σ_2 jatuh di interior sisi σ_1 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cari setiap verteks yang terletak pada interior ruas sisi lain; (2) Belah segitiga pemilik sisi tersebut menjadi dua segitiga menggunakan segmen ke sudut berhadapan; (3) Ulangi hingga semua irisan bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah persegi dengan satu segitiga besar di kiri dan dua segitiga kecil di kanan bertemu di titik tengah M sisi bersama: ini adalah T-junction. Untuk memperbaikinya, tarik satu sisi dari titik M ke sudut kiri-atas (atau kiri-bawah) agar sisi kiri juga terbelah di M! Latihan: hitung perubahan V, E, F setelah memperbaiki satu T-junction (jawaban: ΔV = 0, ΔE = +1, ΔF = +1).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas quadtree remeshing otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan kesalahan struktur data grafis pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa selama permukaan tertutup rapat secara visual di layar, mesh tersebut sudah memenuhi aksioma kompleks simplicial.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan χ saja untuk menyimpulkan jenis permukaan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pasangan ruang berbeda yang memiliki karakteristik Euler identik: torus vs botol Klein (χ = 0), silinder vs pita Möbius (χ = 0), dan bola S² vs dua bola terpisah yang direkatkan di satu titik?</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan dua informasi tambahan yang dibutuhkan selain χ (orientabilitas dan jumlah komponen batas).</p>

  <h4>Poin bahasan</h4>
  <p>Tabel pasangan ber-χ sama: (T², Klein) sama-sama χ = 0; (Silinder, Möbius) sama-sama χ = 0; (titik, cakram D²) sama-sama χ = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengidentifikasi permukaan kompak terhubung, dibutuhkan triplet (χ, orientabilitas, jumlah komponen batas b) (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung χ = V − E + F; (2) Tentukan jumlah komponen batas b dari sisi insidensi 1; (3) Lakukan propagasi orientasi untuk menguji orientabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baik T² maupun botol Klein memiliki χ = 0 dan b = 0 (tertutup), tetapi T² orientabel sementara botol Klein non-orientabel! Begitu pula silinder (b = 2, orientabel) dan pita Möbius (b = 1, non-orientabel) keduanya memiliki χ = 0. Latihan: cari satu permukaan tertutup non-orientabel dan satu permukaan tertutup orientabel yang sama-sama memiliki χ = −2 (jawaban: N_4 dan Σ_2).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Klasifikasi Permukaan berada di Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan penggunaan rumus Euler dari Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis 'χ = 0 ⇒ torus' pada soal klasifikasi permukaan.</p>

  </details>

  <details>
  <summary><h3>D. Salah mengecek kondisi manifold hanya dari derajat sisi</h3></summary>

  <p><strong>Catatan:</strong> Membahas mengapa memeriksa 'tiap sisi dimiliki 2 segitiga' gagal mendeteksi verteks jepit (pinched vertex) dan bagaimana pemeriksaan Lk(v) menyelesaikannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membangun contoh 2-pseudomanifold yang bukan 2-manifold dan menunjukkan tautan terpecahnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pinched sphere (dua ∂Δ³ bertemu di 1 verteks); verifikasi tiap sisi derajat 2 tetapi Lk(v) = C_3 ⊔ C_3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu &amp; cukup 2-manifold tertutup adalah ∀ v, Lk(v) ≅ C_k tunggal (bukan sekadar ∀ e, deg_F(e) = 2) (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bangun dua tetrahedron kosong pada {0,1,2,3} dan {0,4,5,6} yang bertemu hanya di {0}; (2) Cek setiap dari 12 sisi: semuanya di tepat 2 segitiga; (3) Cek Lk(0): terpecah menjadi {1,2,3} dan {4,5,6}!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinched sphere di atas, V = 7, E = 12, F = 8, sehingga χ = 7 − 12 + 8 = 3 — mustahil untuk permukaan tertutup terhubung (yang χ-nya selalu ≤ 2!). Latihan: buktikan bahwa jika sebuah kompleks memiliki 3 bola S² yang bertemu di satu titik tunggal, berapa nilai χ-nya? (jawaban: 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pseudomanifold normalisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman Bab 12A–B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa rumus χ ≤ 2 otomatis berlaku pada semua kompleks 2D tanpa batas bercabang.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan dimensi dan perhitungan binomial simpleks</h3></summary>

  <p><strong>Catatan:</strong> Merangkum kesalahan hitung kecil namun fatal: mencampur jumlah verteks n dengan dimensi n − 1, salah menghitung f_k pada ∂Δ^n, dan lupa suku f_3 pada 3-kompleks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengaudit setiap hitungan simpleks dan vektor-f dengan cek konsistensi cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Simpleks-n memiliki n + 1 verteks; ∂Δ^n berdimensi n − 1; cek χ(Δ^n) = 1 dan χ(∂Δ^n) = 1 + (−1)^{n-1}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah muka-k dari Δ^n adalah C(n + 1, k + 1) (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Selalu tulis daftar dimensi k = 0, 1, 2, … secara eksplisit di samping jumlah f_k; (2) Uji pada kasus n = 2 (segitiga) sebelum memakai rumus umum; (3) Pastikan sel utama n-simpleks tidak ikut terhitung pada batas ∂Δ^n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 4-simpleks Δ⁴ memiliki 5 verteks (bukan 4!), 10 sisi, 10 segitiga, 5 tetrahedron, dan 1 sel-4: cek Euler 5 − 10 + 10 − 5 + 1 = 1! Batasnya ∂Δ⁴ berdimensi 3 (≅ S³) dan memiliki 5 − 10 + 10 − 5 = 0! Latihan: hitung total muka tak kosong dari Δ⁵ (jawaban: 2⁶ − 1 = 63).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada audit kesalahan hitungan kombinatoris.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi persiapan sebelum latihan sintesis di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa batas bola 3D adalah ∂Δ³ (padahal ∂Δ³ adalah bola 2D S²!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Sintesis, Keterkaitan ke Buku 31/36, dan Penutup</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum posisi strategis Buku 35 terhadap Buku 31 (Homologi Simplicial) dan Buku 36 (Ruang CW), serta menyajikan paket latihan sintesis lengkap.</p>

  <details>
  <summary><h3>A. Peta keterkaitan ke Buku 31 (Homologi Simplicial)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara konkret bagaimana daftar simpleks dan orientasi dari Buku 35 langsung menjadi matriks batas ∂_k pada homologi simplicial di Buku 31.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu melihat kesinambungan langsung dari kompleks simplicial ke perhitungan grup homologi.</p>

  <h4>Poin bahasan</h4>
  <p>Grup rantai C_k(K) dibangkitkan oleh k-simpleks; operator batas ∂_k[v_0, …, v_k] = ∑ (−1)^i [v_0, …, v̂_i, …, v_k]; χ(K) = ∑ (−1)^k rank H_k(K).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>H_k(K) = ker(∂_k) / im(∂_{k+1}) dibangun langsung di atas data simpleks Buku 35 (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Urutkan semua verteks K; (2) Gunakan daftar simpleks berorientasi dari Buku 35; (3) Di Buku 31, susun matriks batas ∂_k dan hitung ker/im.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk batas segitiga C_3 = {{0,1}, {1,2}, {0,2}}: C_0 ≅ Z³ dan C_1 ≅ Z³ dengan ∂_1([0,1]) = [1]−[0], ∂_1([1,2]) = [2]−[1], ∂_1([0,2]) = [2]−[0]. Terlihat jelas ∂_1([0,1] + [1,2] − [0,2]) = 0, yang melahirkan generator siklus H_1(S¹) ≅ Z! Latihan: tulis batas ∂_2([0, 1, 2]) untuk satu segitiga tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan perhitungan penuh grup homologi di sini (milik Buku 31).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan agar Buku 35 dan Buku 31 saling menguatkan tanpa tumpang tindih.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira homologi simplicial dapat dihitung sebelum memverifikasi ketertutupan muka dan orientasi.</p>

  </details>

  <details>
  <summary><h3>B. Peta keterkaitan ke Buku 36 (Kompleks Sel dan Ruang CW)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan efisiensi kompleks simplicial (Buku 35) dengan fleksibilitas kompleks CW (Buku 36) pada ruang yang sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membandingkan jumlah sel minimum pada S², T², dan RP² dalam kedua kerangka kerja.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel perbandingan CW vs simplicial: S² (2 sel vs 14 simpleks), T² (4 sel vs 42 simpleks), RP² (3 sel vs 31 simpleks).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kompleks simplicial adalah CW-kompleks khusus di mana peta penempelan berupa inklusi linear batas ∂Δ^k (Hatcher, 2001).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Jumlahkan seluruh simpleks f_0 + f_1 + f_2 pada triangulasi minimum; (2) Bandingkan dengan jumlah sel CW minimum; (3) Catat bahwa simplicial unggul dalam komputasi, sedangkan CW unggul dalam perhitungan homologi manual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada torus T², triangulasi simplicial minimum T²_7 membutuhkan 7 + 21 + 14 = 42 simpleks, sedangkan dekomposisi CW minimum hanya membutuhkan 1 sel-0 + 2 sel-1 + 1 sel-2 = 4 sel! Meski demikian, kedua pendekatan selalu menghasilkan karakteristik Euler yang sama: χ(T²) = 0. Latihan: bandingkan total simpleks RP²_6 (6+15+10=31) dengan jumlah sel CW minimum RP² (1+1+1=3).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh ruang CW berada di Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke buku berikutnya dalam Rumpun 08.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang CW harus selalu dipecah menjadi segitiga.</p>

  </details>

  <details>
  <summary><h3>C. Latihan sintesis bagian 1: simpleks, kompleks, dan anatomi lokal</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan paket soal pembuktian dasar mengenai independensi afine, aksioma kompleks simplicial, St(v), St̄(v), dan Lk(v).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyelesaikan pembuktian dan perhitungan lokal kompleks dari Bab 1–4 tanpa petunjuk tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>Soal mencakup: uji independensi afine 4 titik di R³, ekstraksi subkompleks penuh, dan perhitungan Lk(e) pada bipyramid segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set 3 soal inti terpadu dari Bab 1–4 (Munkres, 1984).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan matriks selisih untuk independensi afine; (2) Periksa kedua aksioma Bab 2A; (3) Buang verteks σ dari semua simpleks pemuat σ untuk Lk(σ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: sebuah bipyramid segitiga (dua tetrahedron kosong ditempelkan di alas {1,2,3}, dengan kutub 0 dan 4) memiliki 6 segitiga muka. Hitung V, E, F, χ, dan tentukan Lk(0) serta Lk({1, 2}). Jawaban: V = 5, E = 9, F = 6, χ = 5 − 9 + 6 = 2 (≅ S²); Lk(0) = C_3 ({1,2,3}); Lk({1, 2}) = {0, 4} (≅ S⁰). Latihan: buktikan bahwa bipyramid segitiga adalah 2-manifold tertutup orientabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada soal sintesis terarah.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 1–4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa sisi alas segitiga {1,2,3} berada di batas dua segitiga luar sehingga muka segitiga {1,2,3} tidak ada pada bipyramid kosong.</p>

  </details>

  <details>
  <summary><h3>D. Latihan sintesis bagian 2: triangulasi, Euler, dan Heawood</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan paket soal triangulasi permukaan, perhitungan χ, pengecekan batas, dan analisis batas bawah Heawood.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan apakah suatu daftar segitiga merupakan triangulasi sah dari S², RP², T², atau botol Klein.</p>

  <h4>Poin bahasan</h4>
  <p>Soal mencakup: triangulasi cakram 5 verteks, verifikasi batas bawah Heawood untuk Σ_3 (χ = −4), dan identifikasi ruang dari triplet (χ, orientabilitas, b).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set 3 soal konstruktif dari Bab 6–10 dan Bab 13 (Armstrong, 1983).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cacah f_0, f_1, f_2; (2) Uji semua sisi (derajat 1 atau 2); (3) Hitung χ dan uji orientabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: sebuah triangulasi permukaan tertutup orientabel memenuhi E = 36 dan F = 24. Tentukan nilai V, χ, genus g, dan apakah ia mencapai batas bawah Heawood. Jawaban: dari 2E = 3F cocok; misal V = 10 ⇒ χ = 10 − 36 + 24 = −2 ⇒ 2 − 2g = −2 ⇒ g = 2 (Σ_2). Batas Heawood untuk χ = −2 adalah ⌈(7 + √97)/2⌉ = 9, dan V_min aktual Σ_2 adalah 10! Latihan: selesaikan kasus serupa untuk permukaan tertutup dengan V = 9, E = 33, F = 22 (petunjuk: χ = −2, namun tak mungkin orientabel!).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan tabel solusi penuh agar dapat dipakai sebagai evaluasi mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 6–10 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung genus hanya dari V tanpa memastikan apakah permukaan tersebut tertutup dan orientabel.</p>

  </details>

  <details>
  <summary><h3>E. Latihan sintesis bagian 3: subdivisi, kondisi link, dan T²_7</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan paket soal mengenai mesh subdivisi barisentrik, audit cacat non-manifold, dan verifikasi orbit T²_7.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung batas mesh sd^m(K), memperbaiki T-junction, dan memeriksa konsistensi orbit T²_7.</p>

  <h4>Poin bahasan</h4>
  <p>Soal mencakup: hitungan m untuk d = 3 (rasio 3/4), deteksi pinched vertex, dan verifikasi tautan Lk(3) pada T²_7.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set 3 soal terapan dari Bab 11–12 dan Bab 14 (Edelsbrunner &amp; Harer, 2010).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan mesh ≤ (d/(d+1))^m mesh_0; (2) Daftar segitiga pemuat verteks lalu rangkai Lk(v); (3) Periksa keunikan dan orientasi sisi bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: pada T²_7 (Bab 14A), tentukan keenam segitiga yang memuat verteks 3 dan rangkai siklus Lk(3). Jawaban: {0,1,3}, {0,2,3}, {1,3,4}, {2,3,5}, {3,4,6}, {3,5,6}; setelah menghapus 3 didapat sisi {0,1}, {0,2}, {1,4}, {2,5}, {4,6}, {5,6} yang membentuk siklus tunggal C_6: 0−1−4−6−5−2−0! Latihan: berapa iterasi subdivisi barisentrik m terkecil agar mesh sd^m(Δ³) ≤ 0,25 dari diameter awal? (jawaban: m = 5 karena (3/4)^5 ≈ 0,2373 &lt; 0,25).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma komputer paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi Bab 11–12 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru membaca urutan siklus Lk(3) dan menyimpulkannya dua segitiga terpisah.</p>

  </details>

  <details>
  <summary><h3>F. Latihan sintesis bagian 4: benar/salah dengan bukti atau contoh tandingan</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan 5 pernyataan uji komprehensif untuk melatih ketelitian membedakan fakta sahih dan mitos umum tentang kompleks simplicial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengevaluasi kebenaran pernyataan topologi kombinatoris secara cepat dan ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan uji mencakup: Čech vs Vietoris–Rips, topologi lemah vs subruang, Δ-kompleks, batas Heawood, dan invariansi χ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format evaluasi akhir: 5 pernyataan benar/salah dengan alasan berbasis teorema atau contoh tandingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cari contoh tandingan mini (Δ², ∂Δ³, C_3, T²_7, botol Klein); (2) Bila tidak ada, susun bukti singkat 2–3 baris merujuk bab sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pernyataan: (1) 'Setiap kompleks simplicial hingga memiliki ruang dasar kompak' — BENAR (gabungan hingga himpunan kompak, Bab 2B). (2) 'Setiap permukaan tertutup dengan χ = 0 dapat ditriangulasi dengan 7 verteks' — SALAH (botol Klein membutuhkan minimum 8 verteks, Bab 9D). (3) 'Pada subdivisi barisentrik segitiga, diameter maksimum berkurang paling sedikit faktor 2/3 setiap langkah' — BENAR (Bab 11C). Latihan: tentukan benar/salah untuk (4) 'Setiap 2-pseudomanifold tanpa batas adalah 2-manifold' (salah: pinched sphere!) dan (5) 'Pada radius sama, kompleks Čech selalu termuat di dalam kompleks Vietoris–Rips' (benar, Bab 16C).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup seluruh alur Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Mengakhiri buku secara utuh dengan kesiapan menuju Buku 31 (Homologi Simplicial) dan Buku 36 (Ruang CW) (Munkres, 1984).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab benar/salah tanpa menyertakan contoh tandingan eksplisit atau rujukan bukti.</p>

  </details>

</details>
