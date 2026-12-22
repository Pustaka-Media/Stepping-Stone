<h1>Himpunan Terbuka dan Tertutup pada Ruang Metrik</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> sifat himpunan terbuka dan tertutup dalam ruang metrik — bola terbuka/tertutup, interior, titik limit, penutup, batas, keterpisahan, subruang, produk, ekuivalensi metrik, dan sifat pemisahan dasar. Pengenalan definisi metrik dasar menjadi milik Buku 01, kekompakan ruang metrik menjadi milik Buku 04, padanan pada ruang topologi umum menjadi milik Buku 09, dan fondasi teori himpunan menjadi milik cabang Logika Matematika Buku 19–25.</p>

<p><strong>Sumber Utama:</strong></p>
<ul>
  <li>Carothers, N. L. (2000). <em>Real Analysis</em>. Cambridge University Press. ISBN 0-521-49756-6.</li>
  <li>Copson, E. T. (1968). <em>Metric Spaces</em>. Cambridge University Press. ISBN 0-521-04722-6.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 0-13-181629-2.</li>
  <li>Ó Searcóid, M. (2006). <em>Metric Spaces</em>. Springer London. ISBN 1-84628-369-8.</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Intuisi Bola Terbuka dan Himpunan Terbuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pengertian himpunan terbuka dari bola-bola metrik dan memeriksa definisi tersebut melalui contoh dasar. Perhatian khusus diberikan pada radius lokal yang menjadi saksi keterbukaan.</p>

  <details>
  <summary><h3>A. Bola terbuka sebagai blok pembangun geometri metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menelaah bola terbuka sebagai lingkungan suatu titik yang ditentukan oleh metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan anggota bola terbuka dari pusat dan radius yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk pusat a dalam ruang metrik (X, d) dan radius r positif, bola terbuka berpusat di a memuat tepat titik-titik yang jaraknya dari a kurang dari r. Bola tersebut menjadi lingkungan dasar dalam pembentukan topologi metrik (Munkres, 2000, §20; Sutherland, 2009, Bab 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B(a,r) = {x ∈ X : d(a,x) kurang dari r}, dengan a ∈ X dan r bilangan real positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan pusat a dan radius r positif. (2) Hitung d(a,x) untuk setiap calon anggota x. (3) Masukkan x ke B(a,r) tepat ketika d(a,x) kurang dari r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, B(2,3) = {x ∈ R : |x − 2| kurang dari 3} = (−1, 5). Latihan: Tentukan apakah 1, 4, dan 6 termasuk B(3,2) pada R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik yang telah dipelajari di Buku 01, tidak membahas kekompakan Buku 04 atau topologi umum Buku 09, dan tidak mengembangkan teori himpunan formal dalam Logika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Pengertian bola terbuka ini menjadi landasan definisi himpunan terbuka pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah memasukkan titik berjarak tepat r, padahal syarat bola terbuka adalah jarak kurang dari r.</p>
  </details>

  <details>
  <summary><h3>B. Definisi formal himpunan terbuka dalam (X, d)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji keterbukaan melalui keberadaan bola kecil di sekitar setiap titik himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan definisi keterbukaan menjadi kuantor atas titik dan radius.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan U terbuka bila setiap titik x di dalam U memiliki radius positif yang bolanya seluruhnya termuat dalam U. Definisi ini menyatakan bahwa setiap titik U memiliki lingkungan metrik yang tidak keluar dari U (Sutherland, 2009, Bab 1; Ó Searcóid, 2006, Bab 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U ⊆ X terbuka dalam (X,d) jika dan hanya jika untuk setiap x ∈ U terdapat r positif sehingga B(x,r) ⊆ U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil sembarang x ∈ U. (2) Cari r positif dengan B(x,r) ⊆ U. (3) Jika langkah itu berhasil untuk setiap x ∈ U, simpulkan U terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk U = (0,1) dalam R, setiap x ∈ U memiliki radius r = min{x, 1−x}/2 yang positif dan memenuhi B(x,r) ⊆ U. Latihan: Untuk U = (2,6), tentukan radius yang memenuhi syarat definisi di titik x = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01, belum mengkaji kekompakan Buku 04 atau topologi umum Buku 09, dan tidak membahas teori himpunan Logika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini akan digunakan untuk mengenali himpunan terbuka dalam contoh kanonik pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah hanya menemukan satu titik yang memiliki bola di dalam U, meskipun definisi menuntut syarat itu bagi setiap titik U.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kanonik pada R, R^2, dan ruang diskrit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan bentuk bola dan himpunan terbuka pada tiga ruang metrik dasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memeriksa keterbukaan dengan menggunakan rumus metrik yang sesuai pada setiap ruang.</p>

  <h4>Poin bahasan</h4>
  <p>Pada R dengan metrik biasa, bola terbuka adalah interval terbuka; pada R² dengan metrik Euclid, bola terbuka adalah cakram tanpa lingkaran batasnya. Pada metrik diskrit, setiap singleton merupakan bola terbuka berjari-jari 1, sehingga setiap himpunan terbuka (Munkres, 2000, §20; Carothers, 2000, bab mengenai ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik biasa pada R adalah d(x,y)=|x−y|; metrik Euclid pada R² adalah d((x₁,x₂),(y₁,y₂))=√((x₁−y₁)²+(x₂−y₂)²); metrik diskrit adalah d(x,y)=0 jika x=y dan d(x,y)=1 jika x≠y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pada R, B(a,r)=(a−r,a+r). (2) Pada R², B(a,r)={x : d(a,x) kurang dari r}. (3) Pada ruang diskrit, B(a,1)={a}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R², B((0,0),1) tidak memuat (3/5,4/5) karena jaraknya dari (0,0) adalah 1; titik (0,1/2) termasuk karena jaraknya 1/2. Latihan: Tentukan apakah (1,1) termasuk B((0,0),2) dalam R².</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini bertumpu pada metrik dasar Buku 01, tidak membahas kekompakan Buku 04 atau topologi umum Buku 09, dan tidak mengembangkan teori himpunan Logika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini memperlihatkan bahwa definisi terbuka yang sama menghasilkan bentuk berbeda ketika metriknya berubah.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap bola di R² selalu berupa persegi, padahal untuk metrik Euclid bola terbukanya berbentuk cakram.</p>
  </details>

  <details>
  <summary><h3>D. Himpunan kosong dan seluruh ruang sebagai himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa keterbukaan himpunan kosong dan ruang metrik secara langsung dari definisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan keterbukaan kedua himpunan tersebut tanpa mengandalkan gambar atau intuisi geometris.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan kosong terbuka karena tidak ada titik di dalamnya yang harus memenuhi syarat lokal; seluruh ruang X terbuka karena setiap bola berpusat di titik X termuat dalam X. Kedua fakta ini berlaku pada setiap ruang metrik (Munkres, 2000, §20; Ó Searcóid, 2006, Bab 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap ruang metrik (X,d), ∅ ⊆ X dan X ⊆ X; keduanya memenuhi definisi himpunan terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk U=∅, tidak ada x ∈ U yang perlu diperiksa. (2) Untuk U=X, ambil sembarang x ∈ X dan radius r positif. (3) Karena B(x,r) ⊆ X, maka X terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ruang diskrit X={a,b,c}, ∅ dan X={a,b,c} keduanya terbuka; untuk X, misalnya B(a,1)={a} ⊆ X. Latihan: Pada X={0,1} dengan metrik diskrit, tuliskan kedua himpunan terbuka ekstrem dan verifikasi keterbukaannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsekuensi definisi dalam metrik dasar Buku 01, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Fakta ini menjadi kasus awal saat mempelajari operasi gabungan dan irisan himpunan terbuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menolak ∅ sebagai terbuka karena tidak memiliki titik, padahal syarat universal pada definisi berlaku secara vakum.</p>
  </details>

  <details>
  <summary><h3>E. Ketakbergantungan sifat terbuka terhadap pilihan radius lokal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji mengapa saksi radius lokal dapat diperkecil tanpa mengubah kesimpulan keterbukaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa setiap radius positif yang tidak melebihi radius saksi juga memenuhi syarat lokal.</p>

  <h4>Poin bahasan</h4>
  <p>Jika B(x,r) ⊆ U dan s positif dengan s ≤ r, maka B(x,s) ⊆ B(x,r) ⊆ U. Karena itu, keterbukaan tidak bergantung pada satu pilihan radius tertentu, melainkan pada keberadaan setidaknya satu radius positif di setiap titik (Carothers, 2000, bab mengenai ruang metrik; Sutherland, 2009, Bab 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk s dan r positif, s ≤ r mengakibatkan B(x,s) ⊆ B(x,r); radius r disebut saksi keterbukaan U di x jika B(x,r) ⊆ U.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Misalkan B(x,r) ⊆ U untuk r positif. (2) Pilih s positif dengan s ≤ r. (3) Gunakan B(x,s) ⊆ B(x,r) untuk memperoleh B(x,s) ⊆ U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk U=(0,10) dan x=4, radius r=3 memberi B(4,3)=(1,7) ⊆ U; radius s=1 juga memberi B(4,1)=(3,5) ⊆ U. Latihan: Untuk U=(0,8) dan x=3, periksa apakah radius 1 dan 2 sama-sama menjadi saksi keterbukaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini terbatas pada radius lokal dalam metrik dasar Buku 01, tidak mencakup kekompakan Buku 04 atau topologi umum Buku 09, dan tidak mengulas teori himpunan Logika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip pengecilan radius ini mendukung pembuktian lokal pada bab-bab berikutnya tentang himpunan terbuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan bahwa semua radius positif bekerja setelah menemukan satu radius saksi, padahal yang dijamin hanya radius positif yang tidak melebihi saksi tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Aksioma Keterbukaan dan Operasi Himpunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memeriksa perilaku himpunan terbuka terhadap operasi gabungan dan irisan, keterbukaan pada subruang, serta pengaruh pilihan metrik. Bab ditutup dengan prosedur praktis untuk menguji keterbukaan suatu himpunan.</p>

  <details>
  <summary><h3>A. Gabungan sebarang himpunan terbuka tetap terbuka</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa mengapa gabungan keluarga himpunan terbuka tetap terbuka, termasuk keluarga yang indeksnya tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbukaan gabungan dengan memilih lingkungan terbuka yang sesuai di sekitar setiap titik gabungan.</p>

  <h4>Poin bahasan</h4>
  <p>Jika setiap anggota keluarga terbuka, setiap titik dalam gabungannya berada pada salah satu anggota keluarga yang menyediakan bola terbuka di dalam gabungan itu. Sifat ini merupakan salah satu aksioma topologi yang diperoleh untuk topologi metrik dari definisi bola terbuka (Munkres, 2000, §20, “The Metric Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X,d) dan keluarga himpunan terbuka {Uᵢ : i ∈ I}, gabungan ⋃ᵢ∈I Uᵢ terbuka; jika I kosong, gabungan tersebut adalah ∅ dan tetap terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ ⋃ᵢ∈I Uᵢ. (2) Pilih j ∈ I sehingga x ∈ Uⱼ. (3) Karena Uⱼ terbuka, ada r lebih dari 0 dengan B_d(x,r) ⊆ Uⱼ ⊆ ⋃ᵢ∈I Uᵢ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ dengan metrik biasa, Uₙ = (−n,n) terbuka untuk setiap bilangan bulat positif n, dan ⋃ₙ≥1 Uₙ = ℝ, yang terbuka. Latihan: Tentukan gabungan ⋃ₙ≥1 (−n, n+1) dan jelaskan mengapa hasilnya terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai bola dan ruang metrik dari Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat ini menjadi pasangan bagi sifat irisan hingga pada Subbab B dan digunakan saat memeriksa topologi yang diinduksi metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gabungan hanya terbuka bila jumlah anggotanya hingga keliru karena pembuktian berlaku untuk keluarga indeks sebarang.</p>
  </details>

  <details>
  <summary><h3>B. Irisan hingga himpunan terbuka tetap terbuka</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa bagaimana bola-bola di sekitar satu titik dapat diperkecil agar berada dalam irisan hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbukaan irisan hingga dengan memilih jari-jari minimum dari lingkungan yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk titik dalam irisan hingga sejumlah himpunan terbuka, setiap himpunan menyediakan bola berpusat di titik itu. Bola dengan jari-jari minimum tetap positif dan termuat dalam semua himpunan tersebut, sesuai sifat keterbukaan metrik yang dibahas Munkres (2000, §20, “The Metric Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika U₁, U₂, …, Uₙ terbuka dalam (X,d) dan n bilangan bulat positif, maka ⋂ₖ₌₁ⁿ Uₖ terbuka; irisan kosong yang berindeks adalah X dan terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ ⋂ₖ₌₁ⁿ Uₖ. (2) Untuk setiap k, pilih rₖ lebih dari 0 dengan B_d(x,rₖ) ⊆ Uₖ. (3) Tetapkan r = min{r₁,…,rₙ}; maka r lebih dari 0 dan B_d(x,r) ⊆ ⋂ₖ₌₁ⁿ Uₖ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, irisan (−2,3) ∩ (0,5) = (0,3), yang terbuka. Latihan: Hitung irisan (−4,2), (−1,5), dan (−3,1), lalu tentukan apakah hasilnya terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi operasi irisan pada jumlah hingga, menggunakan metrik dasar Buku 01, tanpa membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat irisan hingga ini dibandingkan dengan contoh kegagalan irisan tak hingga pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan minimum jari-jari untuk keluarga tak hingga tanpa memastikan minimum itu positif dapat menggagalkan bukti.</p>
  </details>

  <details>
  <summary><h3>C. Contoh penyangkal irisan tak hingga himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa contoh konkret yang menunjukkan bahwa irisan tak hingga himpunan terbuka belum tentu terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung irisan tak hingga interval terbuka dan menguji keterbukaan hasilnya pada ℝ.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbukaan setiap anggota keluarga tidak menjamin keterbukaan irisannya jika keluarga itu tak hingga. Contoh interval berpusat di nol dengan jari-jari yang menuju nol memperlihatkan perbedaan antara sifat irisan hingga dan tak hingga (Munkres, 2000, §20, “The Metric Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat positif n, Uₙ = (−1/n,1/n) terbuka di ℝ, tetapi ⋂ₙ≥1 Uₙ = {0}, yang tidak terbuka dalam metrik biasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika x berada dalam setiap Uₙ, maka |x| kurang dari 1/n untuk setiap n ≥ 1. (2) Syarat itu hanya mungkin jika x = 0. (3) Karena setiap bola terbuka berpusat di 0 memuat titik selain 0, {0} tidak terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil Uₙ = (−1/n,1/n) untuk n ≥ 1; misalnya U₁ = (−1,1) dan U₄ = (−1/4,1/4), sedangkan irisan seluruhnya adalah {0}. Latihan: Tentukan ⋂ₙ≥1 (2−1/n, 2+1/n) dan uji keterbukaannya di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini memakai metrik biasa dari Buku 01 dan tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjelaskan mengapa aksioma keterbukaan hanya menjamin irisan hingga, bukan irisan tak hingga.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa irisan terbuka karena semua Uₙ terbuka mengabaikan bahwa sifat irisan yang dijamin hanya berlaku untuk keluarga hingga.</p>
  </details>

  <details>
  <summary><h3>D. Keterbukaan relatif terhadap subruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa hubungan antara keterbukaan pada ruang metrik induk dan keterbukaan pada subruangnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan dan menerapkan kriteria bahwa himpunan terbuka pada subruang merupakan irisan subruang dengan himpunan terbuka pada ruang induk.</p>

  <h4>Poin bahasan</h4>
  <p>Jika Y ⊆ X mewarisi metrik dari (X,d), bola pada Y memenuhi B_Y(y,r) = B_X(y,r) ∩ Y. Kriteria keterbukaan relatif ini merupakan bentuk metrik dari konstruksi topologi subruang yang dibahas Munkres (2000, §20, “The Metric Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Y ⊆ X dengan metrik terbatas d|Y×Y, himpunan V ⊆ Y terbuka relatif di Y jika dan hanya jika ada himpunan terbuka U ⊆ X sehingga V = U ∩ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil y ∈ V. (2) Cari r lebih dari 0 sehingga B_X(y,r) ∩ Y ⊆ V. (3) Jika syarat itu berlaku untuk setiap y ∈ V, maka V terbuka relatif di Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = ℝ dan Y = [0,2], himpunan V = [0,1) memenuhi V = (−1,1) ∩ Y, sehingga V terbuka relatif di Y meskipun tidak terbuka di ℝ. Latihan: Tunjukkan bahwa [1,2] terbuka relatif pada Y = [0,2] atau berikan alasan bahwa tidak demikian.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik terbatas dari Buku 01, bukan teori kekompakan Buku 04, kerangka topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25; pembuktian penuh pencirian subruang serta sifat penutup dan interior relatif diserahkan ke Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini digunakan dalam pembahasan subruang metrik dan membantu membedakan keterbukaan relatif dari keterbukaan pada ruang induk.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap himpunan yang terbuka relatif di Y harus terbuka di X mengabaikan peran irisan dengan Y.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan bola terbuka pada dua metrik berbeda</h3></summary>

  <p><strong>Catatan:</strong> Diperiksa bagaimana perubahan metrik dapat mengubah bola terbuka dan, dalam contoh tertentu, himpunan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung bola dari dua metrik pada himpunan yang sama dan membandingkan hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Bola terbuka ditentukan oleh metrik yang digunakan, sehingga metrik berbeda pada X dapat menghasilkan bola berbeda. Pada metrik diskret, bola berjari-jari paling besar 1 hanya berisi pusatnya, sedangkan bola berjari-jari lebih dari 1 mencakup seluruh ruang (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk metrik d pada X, B_d(x,r) = {y ∈ X : d(x,y) kurang dari r}, dengan r lebih dari 0; notasi B bergantung pada metrik yang dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan X = {a,b} dan r = 1/2. (2) Untuk metrik diskret δ, δ(a,b)=1, sehingga B_δ(a,r)={a}. (3) Untuk metrik e dengan e(a,b)=1/3, diperoleh B_e(a,r)={a,b}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a,b}, bola berpusat di a berjari-jari 1/2 adalah {a} untuk metrik diskret δ, tetapi {a,b} untuk metrik e dengan e(a,b)=1/3. Latihan: Pada metrik diskret di X = {a,b,c}, tentukan B(a,1) dan B(a,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini terbatas pada bola dan keterbukaan metrik dasar Buku 01, tanpa pembahasan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan bola menjadi langkah awal untuk menilai apakah dua metrik menghasilkan keluarga himpunan terbuka yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan subskrip metrik saat dua metrik sedang dibandingkan dapat membuat pernyataan tentang bola menjadi ambigu.</p>
  </details>

  <details>
  <summary><h3>F. Prosedur uji cepat keterbukaan sebuah himpunan bagian</h3></summary>

  <p><strong>Catatan:</strong> Disusun pemeriksaan langsung keterbukaan berdasarkan bola di sekitar setiap titik himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji keterbukaan suatu himpunan dengan mencari jari-jari positif di sekitar setiap titiknya.</p>

  <h4>Poin bahasan</h4>
  <p>Sebuah himpunan terbuka dalam ruang metrik jika setiap titiknya menjadi pusat suatu bola terbuka yang termuat dalam himpunan itu. Kriteria bola ini merupakan ciri dasar topologi metrik sebagaimana dibahas Munkres (2000, §20, “The Metric Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan A ⊆ X terbuka dalam (X,d) jika untuk setiap x ∈ A ada r lebih dari 0 sehingga B_d(x,r) ⊆ A; ∅ terbuka karena tidak memiliki titik yang harus diperiksa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan titik x sebarang dalam A. (2) Cari r lebih dari 0 yang menjaga setiap y dengan d(x,y) kurang dari r tetap berada di A. (3) Ulangi untuk setiap x ∈ A; jika ada satu titik yang gagal, A tidak terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = (1,4) di ℝ dengan metrik biasa, bagi setiap x ∈ A dapat dipilih r = min{x−1,4−x}/2, yang positif dan memenuhi B(x,r) ⊆ A. Latihan: Uji apakah [1,4) terbuka di ℝ dengan memeriksa titik 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur ini memakai definisi metrik dasar Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Uji bola ini menggabungkan pemahaman tentang metrik, operasi himpunan, dan keterbukaan relatif yang dibahas pada subbab sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya satu titik atau hanya titik batas tertentu tidak cukup untuk membuktikan bahwa semua titik himpunan memenuhi kriteria keterbukaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Himpunan Tertutup dan Komplemennya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan ketertutupan dengan keterbukaan komplemen dan menguji perilaku himpunan tertutup terhadap operasi irisan serta gabungan. Contoh pada ruang diskrit dan ruang terhubung memperlihatkan bahwa sifat buka-tutup bergantung pada ruang yang dibahas.</p>

  <details>
  <summary><h3>A. Definisi himpunan tertutup sebagai komplemen himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi ketertutupan melalui komplemen di dalam ruang metrik yang telah ditetapkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu himpunan tertutup dengan menguji keterbukaan komplemennya terhadap metrik yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik (X,d), himpunan F tertutup tepat ketika X\F terbuka, dengan komplemen selalu diambil relatif terhadap X. Kriteria komplemen ini merupakan definisi dasar himpunan tertutup dalam ruang topologi (Munkres, 2000, §17, “Closed Sets and Limit Points”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F ⊆ X tertutup jika dan hanya jika X\F terbuka; U ⊆ X terbuka jika untuk setiap x ∈ U terdapat r lebih dari 0 sehingga B(x,r) ⊆ U, dengan B(x,r) = {y ∈ X : d(x,y) kurang dari r}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk komplemen F: X\F. (2) Uji setiap x ∈ X\F: cari r lebih dari 0 dengan B(x,r) ⊆ X\F. (3) Jika semua titik memenuhi uji, simpulkan F tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam X = ℝ dengan metrik biasa, F = [0,1] memiliki komplemen ℝ\F = (-∞,0) ∪ (1,∞), yang terbuka; jadi F tertutup. Latihan: Untuk X = ℝ dan F = {2,4}, tentukan komplemen F dan putuskan apakah F tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan metrik dasar dari Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menjadi dasar bagi sifat operasi himpunan tertutup pada subbab C dan D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengambil komplemen terhadap ℝ ketika ruang dasarnya X merupakan subruang yang lebih kecil.</p>
  </details>

  <details>
  <summary><h3>B. Himpunan tunggal dan himpunan hingga dalam ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa ketertutupan himpunan satu titik dan himpunan hingga tanpa mengandaikan metrik tertentu selain metrik ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa setiap himpunan hingga dalam ruang metrik tertutup dengan memakai bola terbuka di sekitar titik luar.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, setiap himpunan satu titik {a} tertutup karena setiap x ≠ a mempunyai bola terbuka yang tidak memuat a. Himpunan hingga tertutup sebagai gabungan hingga himpunan satu titik, menggunakan hukum operasi himpunan tertutup (Munkres, 2000, §17, “Closed Sets and Limit Points”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan F ⊆ X disebut hingga jika F = ∅ atau F = {a₁,…,aₙ} untuk suatu bilangan bulat n ≥ 1; himpunan satu titik adalah {a} dengan a ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika x ∈ X\{a}, maka δ = d(x,a) lebih dari 0. (2) Bola B(x,δ/2) tidak memuat a. (3) Untuk F = {a₁,…,aₙ}, berlaku F = ⋃ᵢ₌₁ⁿ {aᵢ}, sehingga F tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℝ dengan metrik biasa, F = {−2,0,5} tertutup karena merupakan gabungan hingga tiga himpunan satu titik tertutup. Latihan: Buktikan bahwa {−3,1,4,8} tertutup di ℝ dengan menggunakan komplemennya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai konsep jarak dasar Buku 01, bukan kriteria kekompakan Buku 04, topologi umum Buku 09, atau fondasi teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menyediakan kasus khusus yang digunakan saat membangun contoh himpunan tertutup pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan bahwa setiap himpunan tak hingga tidak tertutup, padahal ketertutupan tidak ditentukan oleh banyaknya elemen saja.</p>
  </details>

  <details>
  <summary><h3>C. Irisan sebarang himpunan tertutup tetap tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa ketertutupan irisan keluarga himpunan tertutup, termasuk keluarga yang indeksnya tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketertutupan irisan sebarang keluarga himpunan tertutup dengan mengubah irisan komplemen menjadi gabungan himpunan terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Jika setiap Fᵢ tertutup, maka komplemennya X\Fᵢ terbuka. Hukum De Morgan memberi X\(⋂ᵢ Fᵢ) = ⋃ᵢ(X\Fᵢ), yang terbuka untuk keluarga sebarang himpunan terbuka (Munkres, 2000, §17, “Closed Sets and Limit Points”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keluarga {Fᵢ : i ∈ I} dengan Fᵢ ⊆ X, irisan ⋂ᵢ∈I Fᵢ = {x ∈ X : untuk setiap i ∈ I, x ∈ Fᵢ}; irisan keluarga kosong ditetapkan sama dengan X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil Fᵢ tertutup untuk setiap i ∈ I. (2) Tulis X\(⋂ᵢ∈I Fᵢ) = ⋃ᵢ∈I(X\Fᵢ). (3) Karena ruas kanan terbuka, irisan ⋂ᵢ∈I Fᵢ tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk setiap bilangan bulat n ≥ 1, Fₙ = [−1/n,1/n] tertutup di ℝ dan ⋂ₙ₌₁∞ Fₙ = {0}, sehingga irisannya tertutup. Latihan: Hitung ⋂ₙ₌₁⁴ [−1/n,1/n] di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini bertumpu pada metrik dasar Buku 01, tidak mengembangkan kekompakan Buku 04, topologi umum Buku 09, ataupun teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat irisan ini melengkapi sifat gabungan hingga pada subbab D dan menjadi alat untuk mengenali himpunan tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengira irisan tertutup harus berupa irisan hingga, padahal sifat tersebut berlaku untuk keluarga sebarang, termasuk keluarga tak hingga.</p>
  </details>

  <details>
  <summary><h3>D. Gabungan hingga himpunan tertutup dan contoh penyangkal tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan kestabilan ketertutupan pada gabungan hingga dengan kegagalannya pada gabungan tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketertutupan gabungan hingga dan mengonstruksi gabungan tak hingga himpunan tertutup yang tidak tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Komplemen gabungan hingga himpunan tertutup adalah irisan hingga komplemen terbuka, sehingga terbuka dan gabungannya tertutup. Kesimpulan tersebut tidak berlaku untuk gabungan tak hingga; sifat operasi himpunan ini dibahas dalam Munkres (2000, §17, “Closed Sets and Limit Points”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan keluarga {Fᵢ : i ∈ I} adalah ⋃ᵢ∈I Fᵢ = {x ∈ X : terdapat i ∈ I dengan x ∈ Fᵢ}; gabungan hingga berarti I berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk F₁,…,Fₙ tertutup, tulis X\(⋃ᵢ₌₁ⁿ Fᵢ) = ⋂ᵢ₌₁ⁿ(X\Fᵢ). (2) Setiap X\Fᵢ terbuka dan irisan hingga himpunan terbuka terbuka. (3) Maka ⋃ᵢ₌₁ⁿ Fᵢ tertutup; langkah ini tidak menjamin ketertutupan untuk gabungan tak hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℝ, setiap Fₙ = {1/n} tertutup, tetapi ⋃ₙ₌₁∞ Fₙ = {1,1/2,1/3,…} tidak tertutup karena 0 merupakan titik limitnya dan 0 tidak termasuk gabungan itu. Latihan: Tentukan gabungan F₁ ∪ F₂ untuk F₁ = {−1,0} dan F₂ = {0,3} di ℝ, lalu nyatakan apakah gabungan itu tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini menggunakan sifat ruang metrik Buku 01, bukan teori kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan antara gabungan hingga dan tak hingga ini menjadi pembanding penting bagi operasi irisan pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memperluas sifat gabungan hingga ke gabungan tak hingga tanpa memeriksa titik limit yang mungkin tertinggal.</p>
  </details>

  <details>
  <summary><h3>E. Himpunan buka-tutup (clopen) dalam ruang diskrit dan terhubung</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan himpunan clopen pada ruang diskrit dengan pembatasan yang berlaku di ruang terhubung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi semua himpunan clopen dalam ruang diskrit dan menjelaskan konsekuensi keterhubungan terhadap himpunan clopen.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang diskrit, setiap himpunan terbuka dan tertutup, sebab setiap himpunan dan komplemennya terbuka. Dalam ruang terhubung, hanya himpunan kosong dan seluruh ruang yang clopen; definisi keterhubungan melalui ketiadaan pemisahan oleh himpunan clopen dibahas dalam Munkres (2000, §23, “Connected Spaces”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan A ⊆ X disebut clopen jika A terbuka dan tertutup; ruang X disebut diskrit jika setiap himpunan bagian X terbuka, dan disebut terhubung jika tidak terdapat clopen A dengan A ≠ ∅ dan A ≠ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika X diskrit, A terbuka untuk setiap A ⊆ X. (2) Karena X\A juga terbuka, A tertutup; jadi setiap A clopen. (3) Jika X terhubung dan A clopen, maka A = ∅ atau A = X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = {0,1,2} dengan metrik diskrit d(x,y) = 0 jika x = y dan d(x,y) = 1 jika x ≠ y, himpunan A = {0,2} clopen. Latihan: Sebutkan semua himpunan clopen dalam X = {a,b} dengan metrik diskrit.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01 dan pengertian keterhubungan yang relevan, tanpa membahas kekompakan Buku 04, topologi umum Buku 09 secara luas, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria clopen menghubungkan pembahasan himpunan tertutup dengan konsep keterhubungan yang dikembangkan dalam topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap setiap ruang metrik memiliki hanya dua himpunan clopen, padahal ruang diskrit memiliki semua himpunan bagiannya sebagai clopen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Bola Tertutup dan Sfera Metrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan bola terbuka, bola tertutup, dan sfera melalui jarak terhadap pusat. Pembahasan juga mencakup ketertutupan, interior sfera di ruang Euclid, serta bentuk bola untuk beberapa metrik.</p>

  <details>
  <summary><h3>A. Perbedaan bola terbuka B(x, r), bola tertutup B_bar(x, r), dan sfera S(x, r)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan syarat jarak yang menentukan bola terbuka, bola tertutup, dan sfera.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan keanggotaan suatu titik pada ketiga himpunan tersebut berdasarkan jaraknya dari pusat.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik (X, d), bola terbuka memuat titik yang jaraknya kurang dari jari-jari, sedangkan bola tertutup memuat titik yang jaraknya kurang dari atau sama dengan jari-jari. Sfera memuat titik yang jaraknya tepat sama dengan jari-jari; pembedaan ini mengikuti pembahasan metrik dan topologi metrik dalam Munkres (2000, §20) dan Sutherland (2009, bab tentang ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ X dan r ≥ 0, B(x, r) = {y ∈ X : d(x, y) kurang dari r}, B_bar(x, r) = {y ∈ X : d(x, y) ≤ r}, dan S(x, r) = {y ∈ X : d(x, y) = r}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung d(x, y); (2) bandingkan hasilnya dengan r; (3) gunakan kurang dari r untuk B, ≤ r untuk B_bar, atau = r untuk S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, untuk x = 2 dan r = 3, titik 5 tidak termasuk B(2, 3), tetapi termasuk B_bar(2, 3) dan S(2, 3), sebab |5 − 2| = 3. Latihan: Untuk x = 1 dan r = 4 di R, tentukan keanggotaan titik −3 pada B(1, 4), B_bar(1, 4), dan S(1, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai konsep metrik dasar dari Buku 01, tidak membahas kekompakan Buku 04 atau topologi umum Buku 09, dan tidak mengembangkan teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan ketiga himpunan ini menjadi dasar untuk membahas ketertutupan bola dan sfera pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap titik dengan jarak tepat r termasuk bola terbuka B(x, r).</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian bola tertutup merupakan himpunan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan ketertutupan bola tertutup melalui keterbukaan komplemennya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa B_bar(x, r) tertutup dalam setiap ruang metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Jika y berada di luar B_bar(x, r), maka d(x, y) lebih dari r dan selisih d(x, y) − r memberi radius positif bagi suatu bola terbuka berpusat di y yang tetap berada di luar B_bar(x, r). Karena komplemen bola tertutup terbuka, bola tertutup merupakan himpunan tertutup; argumen ini menggunakan ketaksamaan segitiga dalam pembahasan ruang metrik Munkres (2000, §20) dan Ó Searcóid (2006, pembahasan bola dan himpunan tertutup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan F ⊆ X tertutup jika X \ F terbuka; bola tertutup berpusat x berjari-jari r ialah B_bar(x, r) = {z ∈ X : d(x, z) ≤ r}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil y ∈ X \ B_bar(x, r), sehingga d(x, y) − r = ε lebih dari 0; (2) jika d(y, z) kurang dari ε, maka d(x, z) ≥ d(x, y) − d(y, z) lebih dari r; (3) maka B(y, ε) ⊆ X \ B_bar(x, r), sehingga komplemen terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, B_bar(0, 2) = [−2, 2]; untuk y = 3, ε = 1 dan B(3, 1) = (2, 4), yang tidak beririsan dengan [−2, 2]. Latihan: Untuk B_bar(1, 3) di R, ambil y = 5 dan tentukan ε = d(1, 5) − 3 serta bola terbuka yang menunjukkan bahwa y berada di interior komplemennya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini menggunakan metrik dasar Buku 01, bukan kriteria kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi pembanding bagi subbab D, yang menunjukkan bahwa ketertutupan bola tidak menjamin kesamaan dengan penutup bola terbuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan ketertutupan hanya dari nama bola tertutup tanpa membuktikan bahwa komplemennya terbuka.</p>
  </details>

  <details>
  <summary><h3>C. Sfera sebagai himpunan tertutup dengan interior kosong di R^n</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa sfera Euclid tertutup dan, untuk n ≥ 1, tidak memuat bola terbuka yang tak kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan kontinuitas fungsi jarak dan geometri Euclid untuk memeriksa ketertutupan serta interior sfera.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi y ↦ ‖y − x‖ kontinu, sehingga sfera S(x, r), yang merupakan prapeta himpunan tertutup {r}, tertutup di R^n. Untuk n ≥ 1 dan r ≥ 0, setiap lingkungan terbuka dari titik sfera memuat titik dengan jarak dari x yang berbeda dari r, sehingga interior sfera kosong; sifat dasar ruang Euclid ini sejalan dengan pembahasan topologi metrik Munkres (2000, §20) dan Carothers (2000, pembahasan ruang metrik dalam analisis real).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 1, x ∈ R^n, dan r ≥ 0, S(x, r) = {y ∈ R^n : ‖y − x‖ = r}; interior S(x, r) adalah gabungan semua himpunan terbuka yang termuat di dalam S(x, r).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan f(y) = ‖y − x‖; (2) S(x, r) = f⁻¹({r}), sehingga S(x, r) tertutup; (3) untuk y ∈ S(x, r), setiap lingkungan y memuat titik pada arah radial dengan norma selisih dari x bukan r, sehingga interior S(x, r) = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R², S((0, 0), 2) adalah lingkaran berjari-jari 2; titik (2, 0) berada pada lingkaran, sedangkan (2, 1/10) berada dalam setiap bola berpusat (2, 0) dengan radius lebih dari 1/10 dan tidak berada pada sfera itu. Latihan: Tunjukkan bahwa titik (0, 3) pada S((0, 0), 3) bukan titik interior sfera tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi klaim interior kosong pada R^n dengan n ≥ 1, bukan pada ruang metrik sebarang; Buku 01 menyediakan metrik dasar, Buku 04 membahas kekompakan, Buku 09 membahas topologi umum, dan Logika Buku 19-25 membahas teori himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat sfera ini melengkapi pembahasan bola tertutup dan menjadi contoh penggunaan kontinuitas fungsi jarak dalam ruang Euclid.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap sfera sebagai bola tertutup, padahal bola tertutup memuat semua titik dengan jarak paling banyak r.</p>
  </details>

  <details>
  <summary><h3>D. Contoh bola tertutup tidak selalu sama dengan penutup bola terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memberikan contoh ruang metrik ketika bola tertutup berbeda dari penutup bola terbuka berjari-jari sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan B_bar(x, r) dari penutupan B(x, r) dengan memeriksa metrik dan operasi penutupan.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam setiap ruang metrik, B(x, r) ⊆ B_bar(x, r), sehingga penutupan B(x, r) termuat di dalam B_bar(x, r), tetapi kesamaan tidak berlaku secara umum. Metrik diskrit memberi contoh tegas karena bola terbuka berjari-jari 1 dapat berupa singleton yang tertutup, sedangkan bola tertutup berjari-jari 1 dapat memuat seluruh ruang; perbedaan bola dan penutupan ini terkait konsep ruang metrik dalam Sutherland (2009, bab tentang ruang metrik) dan Ó Searcóid (2006, pembahasan bola).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan A, ditulis cl(A), adalah irisan semua himpunan tertutup yang memuat A; pada metrik diskrit d(a, b) = 0 jika a = b dan d(a, b) = 1 jika a ≠ b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil X = {a, b} dengan a ≠ b dan metrik diskrit; (2) untuk x = a dan r = 1, B(a, 1) = {a}, sedangkan B_bar(a, 1) = X; (3) karena {a} tertutup, cl(B(a, 1)) = {a} ≠ X = B_bar(a, 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a, b} dengan metrik diskrit dan pusat a, untuk r = 1 diperoleh B(a, 1) = {a}, cl(B(a, 1)) = {a}, serta B_bar(a, 1) = {a, b}. Latihan: Pada ruang diskrit X = {p, q, s}, hitung B(p, 1), cl(B(p, 1)), dan B_bar(p, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini menggunakan metrik dasar Buku 01, tidak membahas kekompakan Buku 04 atau topologi umum Buku 09, dan tidak mengembangkan teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menegaskan bahwa sifat tertutup bola tidak mengidentikkan bola tertutup dengan penutupan bola terbuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyatakan cl(B(x, r)) = B_bar(x, r) untuk setiap ruang metrik tanpa memeriksa metrik yang digunakan.</p>
  </details>

  <details>
  <summary><h3>E. Bentuk bola tertutup pada metrik sup, taksi, dan diskrit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan bentuk geometris bola tertutup pada metrik sup, metrik taksi, dan metrik diskrit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggambarkan bola tertutup pada ketiga metrik tersebut berdasarkan rumus jaraknya.</p>

  <h4>Poin bahasan</h4>
  <p>Di R², metrik sup menghasilkan bola tertutup berbentuk persegi sejajar sumbu, sedangkan metrik taksi menghasilkan belah ketupat dengan pusat sebagai titik perpotongan diagonal. Pada metrik diskrit, bola tertutup berjari-jari kurang dari 1 hanya memuat pusat, sedangkan untuk jari-jari paling sedikit 1 bola itu adalah seluruh ruang; bentuk ini mengikuti definisi metrik dan bola dalam Munkres (2000, §20) serta Ó Searcóid (2006, pembahasan ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik sup pada R² ialah d∞((x₁, x₂), (y₁, y₂)) = max(|x₁ − y₁|, |x₂ − y₂|); metrik taksi ialah d₁((x₁, x₂), (y₁, y₂)) = |x₁ − y₁| + |x₂ − y₂|; metrik diskrit bernilai 0 untuk pasangan titik sama dan 1 untuk pasangan titik berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk pusat (0, 0) dan r ≥ 0, bola tertutup sup memenuhi |x₁| ≤ r dan |x₂| ≤ r; (2) bola tertutup taksi memenuhi |x₁| + |x₂| ≤ r; (3) dalam metrik diskrit, bola tertutup adalah {x} jika 0 ≤ r kurang dari 1 dan X jika r ≥ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 2 dan pusat (0, 0), bola sup memuat (2, 2), sedangkan bola taksi tidak memuatnya karena |2| + |2| = 4; bola taksi memuat (1, 1) karena jumlah nilai mutlaknya 2. Latihan: Tentukan apakah (1, 2) termasuk bola tertutup berjari-jari 3 berpusat (0, 0) untuk metrik sup dan metrik taksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk-bentuk ini memakai metrik dasar Buku 01, bukan teori kekompakan Buku 04 atau topologi umum Buku 09, dan tidak membahas teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan bentuk ini menunjukkan bahwa geometri bola bergantung pada metrik, meskipun konsep bola tertutup tetap ditentukan oleh batas jarak ≤ r.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menggambar bola taksi sebagai persegi atau bola sup sebagai belah ketupat karena tertukar antara rumus kedua metrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Titik Interior dan Operator Interior</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas titik interior melalui bola terbuka, sifat maksimal operator interior, dan perilaku interior terhadap operasi himpunan. Contoh pada garis real memperlihatkan perbedaan antara himpunan dan interiornya.</p>

  <details>
  <summary><h3>A. Definisi titik interior dan himpunan interior int(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa syarat suatu titik menjadi titik interior dalam ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah sebuah titik merupakan titik interior suatu himpunan dengan menguji bola terbuka di sekitarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik (X,d), titik x disebut titik interior A jika terdapat r lebih dari 0 sehingga B(x,r) termuat dalam A. Interior int(A) adalah himpunan semua titik interior A; definisi ini menggunakan bola terbuka sebagai lingkungan metrik (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B(x,r) = {y ∈ X : d(x,y) kurang dari r}; int(A) = {x ∈ X : terdapat r lebih dari 0 dengan B(x,r) ⊆ A}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Pilih x ∈ A; (2) cari r lebih dari 0; (3) periksa apakah setiap y dengan d(x,y) kurang dari r memenuhi y ∈ A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R dengan metrik biasa, untuk A = [0,2], titik 1 interior karena B(1,1) = (0,2) ⊆ A. Latihan: tentukan apakah 0,5 interior [0,1] dengan menguji bola berjari-jari 0,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dan bola terbuka sebagai prasyarat Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep titik interior menjadi dasar untuk menguji keterbukaan pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap x ∈ A sudah cukup untuk menyimpulkan x ∈ int(A), padahal harus ada bola terbuka berpusat di x yang termuat dalam A.</p>
  </details>

  <details>
  <summary><h3>B. Sifat dasar: int(A) adalah himpunan terbuka terbesar di dalam A</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa keterbukaan int(A), inklusinya dalam A, dan sifat maksimalnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa int(A) terbuka dan memuat setiap himpunan terbuka yang termuat dalam A.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap titik dalam int(A) memiliki bola terbuka yang termuat dalam A, dan bola-bola yang cukup kecil di sekitar titik tersebut juga termuat dalam int(A), sehingga int(A) terbuka. Jika U terbuka dan U ⊆ A, setiap titik U memiliki bola terbuka yang termuat dalam A, sehingga U ⊆ int(A) (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>int(A) ⊆ A, int(A) terbuka, dan untuk setiap U terbuka dengan U ⊆ A berlaku U ⊆ int(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ int(A) dan r lebih dari 0 dengan B(x,r) ⊆ A; (2) untuk setiap y ∈ B(x,r), pilih s = r − d(x,y), yang lebih dari 0; (3) B(y,s) ⊆ B(x,r) ⊆ A, sehingga y ∈ int(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, jika A = [0,2], maka int(A) = (0,2); himpunan U = (0,2) terbuka dan termuat dalam A, sedangkan setiap himpunan terbuka yang termuat dalam A juga termuat dalam (0,2). Latihan: tentukan himpunan terbuka terbesar yang termuat dalam [−1,3].</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi pembahasan pada ruang metrik, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat maksimal pada subbab ini digunakan untuk memperoleh kriteria keterbukaan di Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyebut A sendiri sebagai himpunan terbuka terbesar di dalam A tanpa memeriksa apakah A terbuka.</p>
  </details>

  <details>
  <summary><h3>C. Karakterisasi: A terbuka jika dan hanya jika A = int(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kriteria kesetaraan antara keterbukaan suatu himpunan dan interiornya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbukaan A dengan menunjukkan bahwa setiap titik A merupakan titik interior.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap A, berlaku int(A) ⊆ A; karena itu, kesetaraan A = int(A) tepat ketika setiap titik A memiliki bola terbuka yang termuat dalam A. Kriteria ini menyatakan keterbukaan melalui lingkungan metrik setiap titik (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A terbuka jika dan hanya jika A = int(A), dengan int(A) = {x ∈ X : terdapat r lebih dari 0 sehingga B(x,r) ⊆ A}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika A terbuka, setiap x ∈ A memiliki r lebih dari 0 dengan B(x,r) ⊆ A; (2) maka A ⊆ int(A); (3) bersama int(A) ⊆ A, diperoleh A = int(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, A = (2,5) memenuhi int(A) = (2,5), sehingga A terbuka; sebaliknya, untuk C = [2,5], int(C) = (2,5) ≠ C, sehingga C tidak terbuka. Latihan: hitung int((−3,4)) dan tentukan apakah himpunannya terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini dipakai dalam ruang metrik, bukan untuk membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini menghubungkan definisi titik interior pada Subbab A dengan definisi himpunan terbuka pada ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan A terbuka hanya karena int(A) tidak kosong, padahal syaratnya adalah A = int(A).</p>
  </details>

  <details>
  <summary><h3>D. Hubungan int(A ∩ B) dan ketaksamaan untuk int(A ∪ B)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kesetaraan interior irisan dan inklusi yang berlaku untuk interior gabungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan inklusi himpunan untuk membuktikan hubungan operator interior terhadap irisan dan gabungan.</p>

  <h4>Poin bahasan</h4>
  <p>Irisan int(A) ∩ int(B) sama dengan int(A ∩ B), sebab bola yang termuat sekaligus dalam A dan B termuat dalam irisannya. Untuk gabungan hanya berlaku int(A) ∪ int(B) ⊆ int(A ∪ B) secara umum, dan inklusi itu dapat ketat (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>int(A ∩ B) = int(A) ∩ int(B), sedangkan int(A) ∪ int(B) ⊆ int(A ∪ B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ int(A) ∩ int(B); (2) pilih jari-jari positif untuk masing-masing bola dan ambil nilai yang lebih kecil; (3) bola dengan jari-jari tersebut termuat dalam A ∩ B, sehingga x ∈ int(A ∩ B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, untuk A = [0,1] dan B = [1,2], int(A ∩ B) = int({1}) = ∅, dan int(A) ∩ int(B) = ∅; sementara int(A ∪ B) = (0,2), tetapi int(A) ∪ int(B) = (0,1) ∪ (1,2). Latihan: untuk A = [−2,0] dan B = [0,3], hitung kedua sisi kesetaraan irisan dan kedua sisi inklusi gabungan.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas operasi interior dalam ruang metrik, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan operator ini memberi cara menghitung interior himpunan yang dibangun dari irisan atau gabungan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengganti inklusi int(A) ∪ int(B) ⊆ int(A ∪ B) dengan kesetaraan, yang gagal pada A = [0,1] dan B = [1,2].</p>
  </details>

  <details>
  <summary><h3>E. Interior himpunan Q, Z, dan interval setengah terbuka di R</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghitung interior himpunan rasional, bilangan bulat, dan interval setengah terbuka pada garis real.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan keberadaan bilangan di sekitar titik untuk menentukan interior himpunan khusus dalam R.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap interval terbuka di R memuat bilangan irasional maupun rasional, sehingga tidak ada bola terbuka yang termuat dalam Q; akibatnya int(Q) = ∅. Setiap bilangan bulat memiliki bilangan real bukan bulat di setiap lingkungannya, sedangkan setiap titik interval setengah terbuka [a,b) dengan a kurang dari b memiliki lingkungan kecil yang termuat di dalam interval tepat ketika titik itu berada di (a,b) (Carothers, 2000; Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam R dengan metrik biasa, int(Q) = ∅, int(Z) = ∅, dan untuk a kurang dari b berlaku int([a,b)) = (a,b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk q ∈ Q dan r lebih dari 0, pilih bilangan irasional dalam (q−r,q+r); (2) untuk n ∈ Z, pilih bilangan real bukan bulat dalam setiap lingkungan positif n; (3) untuk a kurang dari b, bola kecil di sekitar x termuat dalam [a,b) jika dan hanya jika a kurang dari x dan x kurang dari b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, int(Q) = ∅, int(Z) = ∅, dan int([2,7)) = (2,7); misalnya 4,5 interior [2,7), sedangkan 2 bukan titik interior. Latihan: tentukan int([−1,4)) dan putuskan apakah 4 termasuk interiornya.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini terbatas pada R bermetrik biasa, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Perhitungan ini menerapkan karakterisasi keterbukaan dan titik interior pada Subbab A dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap bilangan rasional yang berada dalam Q otomatis interior Q, padahal setiap lingkungannya memuat bilangan irasional.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Titik Limit dan Himpunan Turunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas titik limit melalui lingkungan dan barisan, lalu mengembangkan pengertian himpunan turunan serta hubungannya dengan titik terisolasi. Sifat ketertutupan himpunan turunan dan kasus ketika himpunan itu kosong juga diperiksa.</p>

  <details>
  <summary><h3>A. Definisi titik limit (titik akumulasi) dalam ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi titik limit menggunakan bola terbuka yang titik pusatnya dihapus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu titik merupakan titik limit sebuah himpunan dengan menguji setiap lingkungan berlubangnya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A bagian dari ruang metrik X, titik x adalah titik limit A jika setiap bola terbuka berpusat di x memuat anggota A selain x. Definisi ini sejalan dengan pembahasan titik limit dan himpunan tertutup (Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik x ∈ X adalah titik limit A ⊆ X jika untuk setiap r lebih dari 0 berlaku B(x,r) ∩ (A \ {x}) ≠ ∅, dengan B(x,r) = {y ∈ X : d(x,y) kurang dari r}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>x adalah titik limit A ⇔ untuk setiap r lebih dari 0, B(x,r) ∩ (A \ {x}) ≠ ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R dengan metrik biasa, 0 adalah titik limit A = {1/n : n bilangan asli positif}, sebab untuk setiap r lebih dari 0 dapat dipilih n sehingga 1/n kurang dari r. Latihan: Tentukan apakah 2 merupakan titik limit A = {2 + 1/n : n bilangan asli positif}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengandaikan konsep jarak dari Buku 01 = metrik dasar, tidak membahas kekompakan Buku 04 atau topologi umum Buku 09, dan tidak mengembangkan teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar untuk menyatakan bahwa himpunan tertutup memuat semua titik limitnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharuskan titik limit menjadi anggota A keliru, sebab 0 adalah titik limit {1/n : n bilangan asli positif} tetapi tidak termasuk dalam himpunan tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi titik limit melalui barisan tanpa pengulangan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji kesetaraan definisi lingkungan dengan keberadaan barisan anggota himpunan yang konvergen ke titik limit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan sifat titik limit menggunakan barisan yang suku-sukunya merupakan anggota A dan berbeda satu sama lain.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, x merupakan titik limit A tepat ketika terdapat barisan anggota A yang suku-sukunya berbeda berpasangan dan konvergen ke x. Karakterisasi barisan ini mengikuti sifat ruang metrik dalam analisis dan pembahasan limit dalam Munkres, 2000, §17 (Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x adalah titik limit A ⊆ X jika dan hanya jika terdapat barisan (aₙ) di A dengan aₙ ≠ aₘ untuk n ≠ m dan limₙ→∞ d(aₙ,x) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap n pilih aₙ ∈ A dengan 0 kurang dari d(aₙ,x) kurang dari 1/n. (2) Pilihan tersebut dapat dibuat berbeda berpasangan karena setiap lingkungan berlubang x memuat tak hingga anggota A. (3) Maka d(aₙ,x) menuju 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = {1/n : n bilangan asli positif}, ambil aₙ = 1/n; suku-sukunya berbeda berpasangan dan aₙ menuju 0, sehingga 0 titik limit A. Latihan: Tuliskan tiga suku pertama barisan berbeda berpasangan dalam A = {3 + 1/n : n bilangan asli positif} yang konvergen ke 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai metrik dasar dari Buku 01, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini menghubungkan konsep titik limit dengan kriteria konvergensi barisan yang digunakan dalam bab analisis.</p>

  <h4>Kesalahan umum</h4>
  <p>Barisan konstan aₙ = x tidak membuktikan x titik limit A, karena suku-sukunya harus berasal dari A dan berbeda berpasangan.</p>
  </details>

  <details>
  <summary><h3>C. Himpunan turunan A' dan contoh pada deret 1/n</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan himpunan turunan sebagai kumpulan semua titik limit A dan menghitungnya untuk deret 1/n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan A' untuk himpunan sederhana dengan mengidentifikasi semua titik yang didekati oleh anggota-anggota A.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan turunan A' terdiri atas seluruh titik limit A, yang tidak harus merupakan anggota A. Untuk A = {1/n : n bilangan asli positif} di R, A' = {0}; definisi dan sifat titik limit dibahas dalam Munkres, 2000, §17 (Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A' = {x ∈ X : untuk setiap r lebih dari 0, B(x,r) ∩ (A \ {x}) ≠ ∅}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk A = {1/n : n bilangan asli positif} ⊆ R, berlaku A' = {0}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = {1, 1/2, 1/3, ...}, setiap lingkungan 0 memuat 1/n untuk n cukup besar, sedangkan setiap x ≠ 0 memiliki lingkungan yang memuat paling banyak sejumlah terbatas anggota A; jadi A' = {0}. Latihan: Tentukan turunan A = {2 + 1/n : n bilangan asli positif} di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab berfokus pada himpunan turunan dalam ruang bermetrik, dengan metrik dasar dari Buku 01; kekompakan Buku 04, topologi umum Buku 09, dan teori himpunan Logika Buku 19-25 berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Himpunan turunan akan digunakan untuk memisahkan anggota A yang terisolasi dari titik-titik yang didekati anggota lain A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan A' = A untuk deret {1/n} keliru, karena satu-satunya titik limitnya adalah 0 dan 0 tidak termasuk A.</p>
  </details>

  <details>
  <summary><h3>D. Titik terisolasi sebagai komplemen titik limit dalam A</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi titik terisolasi A sebagai anggota A yang bukan titik limit A.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji keterisolasian suatu anggota A dengan mencari bola yang tidak memuat anggota A lainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Anggota a ∈ A terisolasi dalam A jika terdapat r lebih dari 0 sehingga B(a,r) ∩ A = {a}. Karena titik limit A selalu didefinisikan dengan menghapus titik yang diuji, titik terisolasi dalam A tepat merupakan anggota A yang tidak berada di A'; pembahasan titik limit terdapat dalam Munkres, 2000, §17 (Copson, 1968).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan titik terisolasi A adalah A \ A'. Secara ekuivalen, a ∈ A terisolasi dalam A jika terdapat r lebih dari 0 dengan B(a,r) ∩ A = {a}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>a ∈ A \ A' ⇔ terdapat r lebih dari 0 sehingga B(a,r) ∩ A = {a}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = {1/n : n bilangan asli positif} di R, setiap 1/k terisolasi: ketika k lebih dari 1, jarak ke tetangga terdekat dalam A adalah nilai positif, dan untuk k = 1 jarak ke 1/2 adalah 1/2. Latihan: Cari radius r positif yang mengisolasi 1/3 dalam A = {1, 1/2, 1/3, ...}.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria keterisolasian dibahas dalam ruang bermetrik dengan prasyarat Buku 01 = metrik dasar; pembahasan tidak meluas ke kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Pemisahan A menjadi A ∩ A' dan A \ A' membantu membaca struktur titik limit dan titik terisolasi suatu himpunan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik yang tidak terisolasi harus menjadi anggota A keliru, sebab titik limit seperti 0 bagi {1/n} dapat berada di luar A.</p>
  </details>

  <details>
  <summary><h3>E. Sifat ketertutupan A' dan kasus khusus A' = himpunan kosong</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa A' tertutup dan menafsirkan kondisi ketika A tidak memiliki titik limit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan sifat ketertutupan himpunan turunan dan memberi contoh himpunan dengan turunan kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap A dalam ruang metrik X, himpunan turunannya A' tertutup di X. Jika A' kosong, tidak ada titik X yang menjadi titik limit A; kondisi ini tidak dengan sendirinya menyatakan bahwa A berhingga, sebagaimana pembahasan titik limit dan himpunan tertutup dalam Munkres, 2000, §17 (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A' tertutup jika X \ A' terbuka. A' = ∅ berarti tidak terdapat x ∈ X yang memenuhi definisi titik limit A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan A' tertutup, ambil x ∈ X \ A'. (1) Ada r lebih dari 0 sehingga B(x,r) ∩ (A \ {x}) = ∅. (2) Untuk setiap y ∈ B(x,r/2), pilih lingkungan y yang cukup kecil dan berada dalam B(x,r). (3) Lingkungan tersebut tidak memuat anggota A selain kemungkinan y, sehingga y ∉ A'; maka B(x,r/2) ⊆ X \ A'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = Z dengan metrik biasa dan A = Z, setiap bola beradius 1/2 berpusat di suatu bilangan bulat hanya memuat bilangan bulat itu sendiri; maka A' = ∅, meskipun A tak berhingga. Latihan: Pada R dengan metrik biasa, tentukan A' untuk A = {2, 4, 6}.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab membatasi diri pada sifat turunan di ruang bermetrik, menggunakan Buku 01 = metrik dasar, tanpa mengulas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Ketertutupan A' menyediakan hubungan langsung dengan kriteria bahwa himpunan tertutup memuat semua titik limitnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan A berhingga hanya dari A' = ∅ keliru, sebab Z dengan metrik biasa adalah himpunan tak berhingga yang turunannya kosong.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Penutup (Closure) dan Karakterisasinya</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji penutup suatu himpunan dalam ruang metrik, karakterisasi titik dan himpunan tertutup, serta hukum-hukum operasi penutup. Penerapan mencakup ruang barisan ℓᵖ untuk 1 ≤ p kurang dari tak hingga dan ruang fungsi kontinu C([0,1]) dengan norma supremum.</p>

  <details>
  <summary><h3>A. Definisi penutup cl(A) = A ∪ A' dan sifat sebagai tertutup terkecil</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hubungan penutup dengan himpunan titik limit dan sifat minimal penutup di antara himpunan tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan penutup himpunan dari titik-titiknya dan memverifikasi sifat tertutup terkecil.</p>

  <h4>Poin bahasan</h4>
  <p>Titik x berada dalam cl(A) tepat ketika setiap bola terbuka berpusat di x beririsan dengan A, sehingga cl(A) = A ∪ A', dengan A' himpunan titik limit A. Penutup merupakan himpunan tertutup terkecil yang memuat A (Munkres, 2000, §17; Sutherland, 2009, bab tentang ruang metrik dan penutup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X,d) dan A ⊆ X, A' = {x ∈ X: untuk setiap r lebih dari 0, B(x,r) ∩ (A \ {x}) ≠ ∅}; cl(A) = A ∪ A'. Secara ekuivalen, x ∈ cl(A) jika dan hanya jika untuk setiap r lebih dari 0 berlaku B(x,r) ∩ A ≠ ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk B(x,r) = {y ∈ X: d(x,y) kurang dari r}. (2) Uji apakah B(x,r) ∩ A ≠ ∅ untuk setiap r lebih dari 0. (3) Himpunan semua titik yang lolos uji tersebut adalah cl(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℝ dengan metrik biasa, untuk A = (0,1), titik 0 dan 1 memenuhi uji bola, sehingga cl(A) = [0,1]. Latihan: tentukan cl({1/n: n bilangan bulat positif}) di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengandaikan konsep bola dan metrik dari Buku 01; kekompakan dibahas di Buku 04, topologi umum di Buku 09, dan teori himpunan di Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat tertutup terkecil menjadi dasar karakterisasi tertutup pada subbab B dan hukum operasi pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap A' selalu memuat semua titik A, padahal titik terisolasi dalam A tidak termasuk A'.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi: A tertutup jika dan hanya jika A = cl(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan ketertutupan dengan kestabilan himpunan terhadap penambahan semua titik limitnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan ketertutupan suatu himpunan melalui kesamaan dengan penutupnya dan menggunakan kesamaan itu untuk menguji contoh.</p>

  <h4>Poin bahasan</h4>
  <p>Karena A ⊆ cl(A), kesamaan terjadi tepat ketika A memuat setiap titik limitnya. Dalam ruang metrik, kondisi ini ekuivalen dengan X \ A terbuka (Munkres, 2000, §17; Ó Searcóid, 2006, pembahasan himpunan tertutup dan titik limit).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X tertutup jika dan hanya jika cl(A) = A; secara ekuivalen, A tertutup jika dan hanya jika setiap titik limit A merupakan anggota A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tunjukkan A ⊆ cl(A). (2) Buktikan cl(A) ⊆ A dengan memeriksa semua titik limit A. (3) Simpulkan cl(A) = A dan bahwa A tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [0,1] di ℝ, setiap titik limit A berada di [0,1], sehingga cl(A) = [0,1] = A dan A tertutup. Latihan: tentukan apakah A = {1/n: n bilangan bulat positif} tertutup di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi ini memakai metrik dari Buku 01; kekompakan dibahas di Buku 04, topologi umum di Buku 09, dan teori himpunan di Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini memungkinkan hasil subbab A diterapkan untuk menguji himpunan tertutup tanpa menghitung komplemennya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan suatu himpunan tertutup hanya karena himpunan itu memuat sebagian titik limitnya.</p>
  </details>

  <details>
  <summary><h3>C. Jarak titik ke himpunan d(x, A) = 0 ekuivalen x ∈ cl(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menafsirkan keanggotaan penutup melalui infimum jarak dari suatu titik ke himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan jarak titik ke himpunan untuk menguji keanggotaan penutup, dengan memperhatikan syarat himpunan tidak kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A tidak kosong, d(x,A) = inf{d(x,a): a ∈ A} bernilai nol tepat ketika setiap lingkungan bola x beririsan dengan A. Hasil ini mengubah definisi penutup berbasis lingkungan menjadi kriteria berbasis infimum (Ó Searcóid, 2006, pembahasan jarak dan penutup; Carothers, 2000, pembahasan ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X tidak kosong, d(x,A) = inf{d(x,a): a ∈ A}. Berlaku d(x,A) = 0 jika dan hanya jika x ∈ cl(A); untuk A kosong, tetapkan d(x,∅) = +∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung atau taksir infimum d(x,a) untuk a ∈ A. (2) Jika infimum nol, untuk setiap r lebih dari 0 ada a ∈ A dengan d(x,a) kurang dari r. (3) Simpulkan x ∈ cl(A); jika infimum positif, x ∉ cl(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = (0,1) dan x = 0 di ℝ, d(0,A) = inf{a: 0 kurang dari a kurang dari 1} = 0, sehingga 0 ∈ cl(A). Latihan: hitung d(2,{0,5}) pada ℝ dan tentukan apakah 2 berada dalam penutup himpunan itu.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria jarak ini bertumpu pada metrik dasar Buku 01; kekompakan dibahas di Buku 04, topologi umum di Buku 09, dan teori himpunan di Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria ini melengkapi karakterisasi melalui titik limit pada subbab A dan B dengan alat kuantitatif berupa infimum.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap d(x,A) = 0 selalu berarti x ∈ A, padahal titik tersebut dapat berada di cl(A) \ A.</p>
  </details>

  <details>
  <summary><h3>D. Sifat idempoten, monoton, dan aljabar penutup terhadap gabungan/irisan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hukum dasar operator penutup dan membedakan perilakunya terhadap gabungan dan irisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menerapkan sifat idempoten dan monoton serta menentukan kapan penutup mempertahankan gabungan atau irisan.</p>

  <h4>Poin bahasan</h4>
  <p>Operator penutup memenuhi cl(cl(A)) = cl(A) dan A ⊆ B mengakibatkan cl(A) ⊆ cl(B). Untuk dua himpunan, penutup mempertahankan gabungan, sedangkan penutup irisan hanya selalu termuat dalam irisan penutup (Munkres, 2000, §17; Sutherland, 2009, pembahasan penutup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A,B ⊆ X, berlaku cl(cl(A)) = cl(A), A ⊆ B mengakibatkan cl(A) ⊆ cl(B), cl(A ∪ B) = cl(A) ∪ cl(B), dan cl(A ∩ B) ⊆ cl(A) ∩ cl(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Periksa inklusi A ⊆ B untuk memakai monotonisitas. (2) Gabungan berhingga memenuhi cl(A ∪ B) = cl(A) ∪ cl(B). (3) Untuk irisan, gunakan cl(A ∩ B) ⊆ cl(A) ∩ cl(B); kesamaan tidak selalu berlaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A = (0,1) dan B = (1,2) di ℝ. Maka cl(A ∩ B) = cl(∅) = ∅, sedangkan cl(A) ∩ cl(B) = [0,1] ∩ [1,2] = {1}. Latihan: hitung cl(A ∪ B) untuk A = (0,1) dan B = (2,3) di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum operator ini dikembangkan dalam ruang metrik Buku 01; kekompakan dibahas di Buku 04, topologi umum di Buku 09, dan teori himpunan di Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hukum-hukum ini menjadi perangkat untuk menyederhanakan perhitungan penutup sebelum diterapkan pada ruang fungsi dan ruang barisan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengganti inklusi cl(A ∩ B) ⊆ cl(A) ∩ cl(B) dengan kesamaan tanpa syarat.</p>
  </details>

  <details>
  <summary><h3>E. Dualitas De Morgan antara interior dan penutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan antara penutup suatu himpunan dan interior komplemennya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menggunakan komplemen relatif terhadap ruang semesta untuk mengubah pernyataan tentang penutup menjadi pernyataan tentang interior.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik X, komplemen diambil relatif terhadap X dan memenuhi cl(A) = X \ int(X \ A). Bentuk dualnya adalah int(A) = X \ cl(X \ A) (Munkres, 2000, §17; Ó Searcóid, 2006, pembahasan interior dan penutup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X, int(A) adalah gabungan semua himpunan terbuka yang termuat dalam A, dan X \ A adalah komplemen A relatif terhadap X. Dualitasnya: cl(A) = X \ int(X \ A) serta int(A) = X \ cl(X \ A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk komplemen X \ A. (2) Tentukan int(X \ A). (3) Ambil komplemennya relatif terhadap X untuk memperoleh cl(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di X = ℝ, untuk A = (0,1), komplemennya adalah (-∞,0] ∪ [1,∞), yang interiornya (-∞,0) ∪ (1,∞). Komplemen interior tersebut adalah [0,1] = cl(A). Latihan: gunakan dualitas De Morgan untuk mencari cl((1,2]) di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas ini memakai interior dan komplemen dalam ruang metrik Buku 01; kekompakan dibahas di Buku 04, topologi umum di Buku 09, dan teori himpunan di Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Dualitas ini menghubungkan hasil tentang penutup dalam bab ini dengan materi interior pada pembahasan himpunan terbuka dan tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengambil komplemen relatif terhadap ℝ ketika ruang semesta yang ditetapkan sebenarnya merupakan subruang lain.</p>
  </details>

  <details>
  <summary><h3>F. Menghitung penutup pada ruang barisan l^p dan C([0,1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghitung penutup himpunan barisan bersupport hingga dan polinomial dalam dua ruang bernorma yang umum dipakai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengenali himpunan padat melalui pendekatan norma dan menentukan penutupnya pada ruang ℓᵖ serta C([0,1]).</p>

  <h4>Poin bahasan</h4>
  <p>Untuk 1 ≤ p kurang dari tak hingga, barisan bersupport hingga padat di ℓᵖ karena pemotongan ekor barisan memiliki norma p yang menuju nol. Polinomial real padat di C([0,1]) dengan norma supremum berdasarkan teorema aproksimasi Weierstrass (Carothers, 2000, pembahasan ruang ℓᵖ; Ó Searcóid, 2006, pembahasan ruang fungsi dan kepadatan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ℓᵖ = {x = (xₙ): Σₙ₌₁∞ |xₙ|ᵖ bernilai hingga} dengan norma ‖x‖ₚ = (Σₙ₌₁∞ |xₙ|ᵖ)^(1/p). C([0,1]) memakai norma ‖f‖∞ = maxₜ∈[0,1] |f(t)|; c₀₀ adalah himpunan barisan bersupport hingga dan P adalah himpunan polinomial real yang dibatasi pada [0,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk x ∈ ℓᵖ, definisikan x^(N) dengan xₙ^(N) = xₙ jika n ≤ N dan xₙ^(N) = 0 jika n lebih dari N. (2) Berlaku ‖x − x^(N)‖ₚ = (Σₙ lebih dari N |xₙ|ᵖ)^(1/p) yang menuju nol, sehingga cl(c₀₀) = ℓᵖ. (3) Teorema Weierstrass memberi cl(P) = C([0,1]) dalam norma supremum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℓ², x = (1, 1/2, 1/3, ...) memiliki pemotongan x^(2) = (1, 1/2, 0, ...) dan ‖x − x^(2)‖₂ = (Σₙ₌₃∞ 1/n²)^(1/2), yang menuju nol saat panjang pemotongan bertambah; karena itu x ∈ cl(c₀₀). Latihan: hitung ‖(1, 1/2, 1/3, 0, ...) − (1, 1/2, 0, 0, ...)‖₂.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini memakai norma ruang yang menjadi bekal Buku 01; kekompakan dibahas di Buku 04, topologi umum di Buku 09, dan teori himpunan di Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan kriteria jarak subbab C dan sifat penutup subbab D pada ruang bernorma yang merupakan ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan barisan bersupport hingga padat di ℓ∞, padahal klaim kepadatan yang digunakan di sini hanya untuk 1 ≤ p kurang dari tak hingga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Titik Batas (Boundary) dan Dekomposisi Ruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji batas suatu himpunan dalam ruang metrik melalui penutupan, interior, dan perilaku bola terbuka. Sifat batas kemudian digunakan untuk mempartisi ruang serta menguji keterbukaan dan ketertutupan.</p>

  <details>
  <summary><h3>A. Definisi batas bd(A) = cl(A) \ int(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi batas sebagai bagian penutupan yang bukan bagian interior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan batas suatu himpunan dengan menghitung penutupan dan interiornya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A ⊆ X, batasnya adalah bd(A) = cl(A) \ int(A), dengan cl(A) penutupan dan int(A) interior relatif terhadap X. Definisi ini sejalan dengan pembahasan himpunan tertutup dan titik limit dalam Munkres (2000, §17).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>bd(A) = cl(A) \ int(A), dengan cl(A) = A ∪ A′ dan A′ himpunan titik limit A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tentukan int(A). (2) Tentukan cl(A). (3) Ambil cl(A) \ int(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R dengan metrik biasa, untuk A = [0,1) berlaku int(A) = (0,1), cl(A) = [0,1], sehingga bd(A) = {0,1}. Latihan: tentukan bd([2,5)) di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengandaikan konsep bola dan metrik dasar dari Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil subbab ini menjadi dasar untuk menguji keterbukaan dan ketertutupan pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan bd(A) dengan cl(A), padahal bagian interior A harus dikeluarkan.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi batas melalui bola yang memotong A dan A^c</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa karakterisasi batas menggunakan bola terbuka di sekitar setiap titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat memutuskan apakah suatu titik berada pada batas dengan menguji semua bola terbukanya.</p>

  <h4>Poin bahasan</h4>
  <p>Titik x berada pada bd(A) tepat ketika setiap bola terbuka berpusat di x memotong A dan komplemennya X \ A. Karakterisasi melalui lingkungan ini sesuai dengan pembahasan topologi metrik pada Munkres (2000, §20) dan Sutherland (2009, bab tentang ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B(x,r) = {y ∈ X : d(x,y) kurang dari r}; x ∈ bd(A) jika dan hanya jika untuk setiap r lebih dari 0, B(x,r) ∩ A ≠ ∅ dan B(x,r) ∩ (X \ A) ≠ ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ X dan r lebih dari 0. (2) Uji B(x,r) ∩ A ≠ ∅ dan B(x,r) ∩ (X \ A) ≠ ∅ untuk setiap r. (3) Nyatakan x ∈ bd(A) jika kedua irisan selalu tidak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [0,1) di R dan x = 0, setiap interval (−r,r) memuat 0 ∈ A serta −r/2 ∈ R \ A, sehingga 0 ∈ bd(A). Latihan: uji apakah x = 2 berada pada bd([0,1]) di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi ini memakai bola dari metrik dasar Buku 01, tanpa membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi bola ini melengkapi definisi penutupan dan interior pada subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah hanya memeriksa satu jari-jari bola, padahal syarat batas harus berlaku untuk setiap r lebih dari 0.</p>
  </details>

  <details>
  <summary><h3>C. Partisi disjoin ruang X = int(A) ∪ bd(A) ∪ ext(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pembagian ruang menjadi interior, batas, dan eksterior suatu himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan eksterior A dan membuktikan bahwa ketiga bagian membentuk partisi X.</p>

  <h4>Poin bahasan</h4>
  <p>Eksterior A didefinisikan sebagai ext(A) = int(X \ A) = X \ cl(A), sehingga setiap titik X termasuk tepat satu dari interior, batas, atau eksterior. Dekomposisi ini mengikuti definisi penutupan dan interior dalam Munkres (2000, §17).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ext(A) = int(X \ A) = X \ cl(A); X = int(A) ∪ bd(A) ∪ ext(A), dengan irisan setiap dua bagian berbeda sama dengan ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung int(A) dan cl(A). (2) Hitung bd(A) = cl(A) \ int(A). (3) Hitung ext(A) = X \ cl(A), lalu verifikasi gabungan sama dengan X dan irisan berpasangan kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [0,1) di X = R, int(A) = (0,1), bd(A) = {0,1}, dan ext(A) = (−∞,0) ∪ (1,∞); gabungannya adalah R dan ketiganya saling lepas. Latihan: tuliskan partisi R untuk A = {2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Partisi ini dibahas dalam kerangka ruang metrik Buku 01, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Dekomposisi ini menggunakan hasil subbab A dan menjadi perangkat untuk kriteria pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mendefinisikan ext(A) sebagai X \ A, yang masih mencakup titik batas.</p>
  </details>

  <details>
  <summary><h3>D. Sifat ketertutupan batas dan kriteria keterbukaan/ketertutupan via bd(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa batas selalu tertutup serta kaitannya dengan keterbukaan dan ketertutupan A.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan ketertutupan bd(A) dan menguji apakah A terbuka atau tertutup melalui batasnya.</p>

  <h4>Poin bahasan</h4>
  <p>Batas bd(A) selalu tertutup, sebab bd(A) = cl(A) ∩ cl(X \ A), irisan dua himpunan tertutup. Selain itu, A terbuka tepat ketika A ∩ bd(A) = ∅ dan A tertutup tepat ketika bd(A) ⊆ A; sifat himpunan tertutup dan titik batas dibahas dalam Munkres (2000, §17).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A terbuka jika dan hanya jika A ∩ bd(A) = ∅; A tertutup jika dan hanya jika bd(A) ⊆ A; bd(A) tertutup untuk setiap A ⊆ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Gunakan bd(A) = cl(A) ∩ cl(X \ A). (2) Karena kedua penutupan tertutup, simpulkan bd(A) tertutup. (3) Uji A ∩ bd(A) = ∅ untuk keterbukaan atau bd(A) ⊆ A untuk ketertutupan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [0,1] di R, bd(A) = {0,1} ⊆ A, sehingga A tertutup; namun A ∩ bd(A) = {0,1} ≠ ∅, sehingga A tidak terbuka. Latihan: gunakan bd((0,1)) = {0,1} untuk menguji keterbukaan dan ketertutupan (0,1) di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria dibahas untuk ruang metrik Buku 01, tanpa menggunakan kekompakan Buku 04, generalisasi topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria batas ini menerapkan partisi ruang yang diperoleh pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap setiap himpunan tertutup harus memuat seluruh ruang, padahal syaratnya hanya memuat bd(A).</p>
  </details>

  <details>
  <summary><h3>E. Menghitung batas Q, disk terbuka, dan persegi satuan di R^2</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghitung batas himpunan padat dan bangun dasar dalam ruang Euclid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan batas Q di R serta batas disk terbuka dan persegi satuan di R².</p>

  <h4>Poin bahasan</h4>
  <p>Rasional dan irasional sama-sama rapat di R, sehingga setiap bola di sekitar titik real memotong Q dan R \ Q, dan bd(Q) = R. Dalam metrik Euclid, batas disk terbuka satuan adalah lingkaran satuan, sedangkan batas persegi [0,1] × [0,1] adalah keempat sisinya; karakterisasi bola merujuk Munkres (2000, §20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik Euclid pada R² ialah d((x₁,y₁),(x₂,y₂)) = √((x₁−x₂)²+(y₁−y₂)²); D = {(x,y) : x²+y² kurang dari 1}; S = [0,1] × [0,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk Q ⊆ R, gunakan kerapatan Q dan R \ Q untuk memperoleh cl(Q) = R dan int(Q) = ∅. (2) Untuk D, gunakan cl(D) = {(x,y) : x²+y² ≤ 1} dan int(D) = D. (3) Untuk S, gunakan int(S) = (0,1) × (0,1) dan cl(S) = S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasilnya bd(Q) = R; bd(D) = {(x,y) : x²+y² = 1}; dan bd(S) = ({0,1} × [0,1]) ∪ ([0,1] × {0,1}). Latihan: hitung bd({(x,y) : x²+y² kurang dari 4}) di R².</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan menggunakan metrik Euclid Buku 01, tanpa pembahasan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh-contoh ini menerapkan definisi dan karakterisasi bola dari subbab A dan B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap batas disk terbuka mencakup seluruh disk, padahal hanya lingkaran tepinya yang menjadi batas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Karakterisasi Barisan untuk Himpunan Tertutup</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan ketertutupan dan interior dengan perilaku barisan konvergen dalam ruang metrik. Pembahasan mencakup pembuktian, contoh penyangkal, dan perbandingan dengan pendekatan bola terbuka.</p>

  <details>
  <summary><h3>A. Barisan konvergen dalam himpunan tertutup memiliki limit di dalamnya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa limit barisan yang seluruh sukunya berada dalam himpunan tertutup tetap berada dalam himpunan tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menerapkan definisi ketertutupan untuk membuktikan keanggotaan limit barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, jika F tertutup, x_n ∈ F untuk setiap n, dan x_n → x, maka x ∈ F. Argumen ini menggunakan bahwa jika x berada di komplemen F, suatu bola terbuka berpusat di x dapat dipilih agar tidak memuat suku barisan yang cukup jauh (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_n) konvergen ke x jika untuk setiap ε positif terdapat N sehingga n ≥ N mengakibatkan d(x_n,x) kurang dari ε; himpunan F tertutup jika X∖F terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Andaikan x_n ∈ F dan x_n → x; (2) jika x ∉ F, ambil r positif dengan B(x,r) ⊆ X∖F; (3) untuk n cukup besar, d(x_n,x) kurang dari r, sehingga x_n ∈ B(x,r) dan x_n ∈ F, kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℝ dengan metrik biasa, F = [0,1] tertutup; barisan x_n = 1 − 1/n berada di F dan konvergen ke 1 ∈ F. Latihan: Untuk F = [−2,3], tentukan limit barisan x_n = 3 − 5/n dan periksa apakah limitnya berada di F.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01, tidak mengembangkan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi dasar uji sekuensial untuk ketertutupan pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa limit berada di F hanya karena semua suku barisan berada di F, tanpa memastikan bahwa F tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Membuktikan ketertutupan menggunakan metode barisan (uji sekuensial)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji ketertutupan dengan memeriksa semua barisan dalam himpunan yang konvergen di ruang ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan bahwa himpunan tertutup tepat ketika setiap limit barisan di dalamnya tetap berada di dalamnya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik, F tertutup jika dan hanya jika setiap barisan (x_n) di F yang konvergen ke x ∈ X memenuhi x ∈ F. Arah sebaliknya dapat dibuktikan dengan memilih, jika F tidak tertutup, titik x di penutupan F tetapi bukan anggota F, lalu mengambil x_n ∈ F dengan d(x_n,x) kurang dari 1/n (Munkres, 2000, §21; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji sekuensial menyatakan bahwa F ⊆ X tertutup jika dan hanya jika, untuk setiap barisan (x_n) dengan x_n ∈ F dan x_n → x ∈ X, berlaku x ∈ F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ penutupan F; (2) untuk setiap n pilih x_n ∈ F dengan d(x_n,x) kurang dari 1/n; (3) karena x_n → x, sifat uji sekuensial memberi x ∈ F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, F = {1/n : n bilangan bulat positif} tidak tertutup: x_n = 1/n berada di F dan x_n → 0, sedangkan 0 ∉ F. Latihan: Gunakan uji sekuensial untuk menunjukkan bahwa F = {2 + 1/n : n bilangan bulat positif} tidak tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji ini dibahas untuk ruang metrik berdasarkan metrik dasar Buku 01, bukan kriteria kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Uji sekuensial menjadi cara praktis untuk membangun contoh penyangkal seperti pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memeriksa hanya satu barisan konvergen dalam F lalu menganggap pemeriksaan itu membuktikan ketertutupan.</p>
  </details>

  <details>
  <summary><h3>C. Karakterisasi titik interior lewat barisan di komplemen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan interior suatu himpunan dengan ketidakmungkinan barisan dari komplemennya untuk konvergen ke titik interior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan kriteria interior menggunakan bola terbuka dan barisan yang sukunya berada di komplemen.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A ⊆ X dan x ∈ X, x merupakan titik interior A jika dan hanya jika tidak ada barisan (y_n) di X∖A yang konvergen ke x. Jika x interior, ada bola berpusat di x yang seluruhnya berada dalam A; jika x bukan interior, setiap bola berpusat di x beririsan dengan X∖A sehingga dapat dipilih y_n dengan d(y_n,x) kurang dari 1/n (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik x adalah titik interior A jika terdapat r positif sehingga B(x,r) ⊆ A; secara ekuivalen, setiap barisan (y_n) dengan y_n ∈ X∖A tidak konvergen ke x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika B(x,r) ⊆ A, setiap y_n ∈ X∖A memenuhi d(y_n,x) ≥ r; (2) jika x bukan titik interior A, pilih y_n ∈ B(x,1/n)∩(X∖A); (3) pilihan itu memberi y_n → x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = [0,1] di ℝ, x = 1/2 adalah titik interior karena B(1/2,1/4) ⊆ A; sebaliknya, y_n = −1/n berada di ℝ∖A dan konvergen ke 0, sehingga 0 bukan titik interior A. Latihan: Tentukan apakah 2 merupakan titik interior A = [0,2] di ℝ dengan memakai barisan dari komplemennya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini menggunakan bola dalam ruang metrik Buku 01, tanpa membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini menerapkan gagasan uji sekuensial dari subbab B pada komplemen suatu himpunan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap bahwa tidak adanya barisan komplemen yang konvergen ke x cukup dibuktikan dengan memeriksa beberapa suku atau beberapa barisan saja.</p>
  </details>

  <details>
  <summary><h3>D. Contoh himpunan tak tertutup melalui barisan penyangkal konkret</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyusun barisan eksplisit untuk menunjukkan bahwa limit suatu barisan dalam himpunan dapat jatuh di luar himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat memilih dan memverifikasi barisan penyangkal untuk membuktikan suatu himpunan tidak tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk membuktikan F tidak tertutup di ruang metrik, cukup menemukan x_n ∈ F dan x ∈ X dengan x_n → x tetapi x ∉ F. Contoh standar di ℝ ialah F = (0,1), dengan x_n = 1/n untuk n ≥ 2 yang konvergen ke 0 di luar F (Carothers, 2000; Munkres, 2000, §21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan penyangkal bagi ketertutupan F adalah barisan (x_n) dengan x_n ∈ F untuk setiap n, yang konvergen ke suatu x ∈ X∖F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan x_n = 1/n untuk n ≥ 2; (2) berlaku 0 kurang dari x_n kurang dari 1, sehingga x_n ∈ (0,1); (3) lim x_n = 0 dan 0 ∉ (0,1), maka (0,1) tidak tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℝ, F = {x ∈ ℝ : 0 kurang dari x kurang dari 1} tidak tertutup karena x_n = 1/n untuk n ≥ 2 berada di F dan konvergen ke 0 ∉ F. Latihan: Buktikan bahwa F = {x ∈ ℝ : x lebih dari 2} tidak tertutup dengan memilih barisan penyangkal.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi pada argumen barisan dalam metrik dasar Buku 01, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini merupakan penerapan langsung uji sekuensial pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai barisan yang limitnya masih berada dalam F, sehingga barisan tersebut tidak menyangkal ketertutupan.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan metode bola terbuka versus metode barisan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan pembuktian ketertutupan melalui komplemen terbuka dengan pembuktian melalui limit barisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat memilih antara metode bola terbuka dan metode barisan sesuai bentuk informasi yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>Metode bola terbuka membuktikan F tertutup dengan menunjukkan bahwa setiap titik di X∖F memiliki bola yang seluruhnya berada dalam X∖F. Metode barisan membuktikan sifat yang sama dengan menguji bahwa limit setiap barisan dalam F tetap berada dalam F; kedua kriteria ekuivalen di ruang metrik (Munkres, 2000, §21; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F tertutup jika X∖F terbuka, yakni untuk setiap x ∈ X∖F terdapat r positif dengan B(x,r) ⊆ X∖F; dalam ruang metrik, hal ini ekuivalen dengan uji sekuensial ketertutupan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Metode bola: ambil x ∈ X∖F dan cari r positif dengan B(x,r) ⊆ X∖F; (2) metode barisan: ambil x_n ∈ F dengan x_n → x dan tunjukkan x ∈ F; (3) pilih metode bola jika jarak ke komplemen mudah dihitung, atau metode barisan jika barisan eksplisit tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk F = [0,1] di ℝ, metode bola menunjukkan bahwa komplemen ℝ∖F terbuka: jika x kurang dari 0, pilih r = −x/2; jika x lebih dari 1, pilih r = (x−1)/2. Metode barisan juga menunjukkan ketertutupan karena setiap limit barisan di [0,1] tetap di [0,1]. Latihan: Buktikan ketertutupan [−1,2] di ℝ dengan metode bola terbuka dan metode barisan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini terbatas pada ruang metrik Buku 01, tanpa pengembangan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum metode pembuktian yang digunakan pada subbab A sampai D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap pemilihan satu jari-jari untuk seluruh komplemen diperlukan, padahal jari-jari pada definisi keterbukaan boleh bergantung pada titik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Lingkungan (Neighborhood) dan Basis Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas lingkungan titik dalam ruang metrik, basis lokal terhitung, dan ketercacahan pertama. Contoh-contohnya menunjukkan cara memakai lingkungan untuk menguji sifat lokal tanpa mengasumsikan dimensi ruang berhingga.</p>

  <details>
  <summary><h3>A. Pengertian lingkungan metrik dan sistem lingkungan N_x</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi lingkungan suatu titik dan sistem seluruh lingkungannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu himpunan merupakan lingkungan titik tertentu dan menyatakan sistem lingkungannya.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, himpunan U merupakan lingkungan x jika terdapat r lebih dari 0 sehingga B(x,r) termuat dalam U; U sendiri tidak harus terbuka (Sutherland, 2009). Sistem N_x terdiri atas semua lingkungan x dan tertutup terhadap irisan berhingga serta pembesaran himpunan (Munkres, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X,d) dan x dalam X, B(x,r) = {y dalam X : d(x,y) kurang dari r}, dengan r lebih dari 0. Sistem lingkungan x adalah N_x = {U bagian dari X : terdapat r lebih dari 0 sehingga B(x,r) bagian dari U}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) U dalam N_x jika dan hanya jika terdapat r lebih dari 0 dengan B(x,r) bagian dari U; (2) jika U dalam N_x dan U bagian dari V bagian dari X, maka V dalam N_x; (3) jika U,V dalam N_x, maka U irisan V dalam N_x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, U = [−1,2] merupakan lingkungan 0 karena B(0,1) bagian dari U, meskipun U bukan himpunan terbuka. Latihan: Tentukan apakah [0,3] merupakan lingkungan 1 di R dan berikan satu nilai r yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi bahasan pada lingkungan dan basis lokal dalam ruang metrik; definisi metrik dasar menjadi milik Buku 01, sifat kekompakan menjadi milik Buku 04, perluasan ke ruang topologi umum menjadi milik Buku 09, dan fondasi teori himpunan berada pada cabang Logika Matematika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Pengertian ini menjadi landasan pembahasan keterbukaan dan kekontinuan dalam ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mensyaratkan U sendiri terbuka, padahal cukup ada bola terbuka berpusat di x yang termuat dalam U.</p>
  </details>

  <details>
  <summary><h3>B. Bola berpusat x berjari-jari 1/n sebagai basis lingkungan terhitung</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa bola berjari-jari 1/n membentuk basis lokal terhitung di setiap titik ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih indeks n yang menjamin B(x,1/n) termuat dalam lingkungan yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap x dalam ruang metrik, keluarga bola B(x,1/n), dengan n bilangan bulat positif, merupakan basis lingkungan terhitung di x karena jari-jarinya menuju 0 (Ó Searcóid, 2006). Jika B(x,r) termuat dalam lingkungan U, pilih n sehingga 1/n kurang dari r; maka B(x,1/n) termuat dalam U (Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga B_x = {B(x,1/n) : n bilangan bulat positif} adalah basis lingkungan di x jika setiap U dalam N_x memuat suatu anggota B_x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil U dalam N_x; (2) pilih r lebih dari 0 dengan B(x,r) bagian dari U; (3) pilih bilangan bulat positif n sehingga 1/n kurang dari r, sehingga B(x,1/n) bagian dari U.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R, untuk x = 2 dan U = B(2,0,4), pilihan n = 3 memberikan B(2,1/3) bagian dari U karena 1/3 kurang dari 0,4. Latihan: Untuk U = B(5,0,2), tentukan bilangan bulat positif n terkecil sehingga B(5,1/n) bagian dari U.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi bahasan pada lingkungan dan basis lokal dalam ruang metrik; definisi metrik dasar menjadi milik Buku 01, sifat kekompakan menjadi milik Buku 04, perluasan ke ruang topologi umum menjadi milik Buku 09, dan fondasi teori himpunan berada pada cabang Logika Matematika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Basis lokal terhitung menghubungkan geometri bola metrik dengan konsep ketercacahan pertama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyatakan semua bola B(x,1/n) termuat dalam U, sedangkan yang diperlukan hanya keberadaan satu n yang sesuai.</p>
  </details>

  <details>
  <summary><h3>C. Sifat ketercacahan pertama (first-countability) ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji ketercacahan pertama dan kaitannya dengan basis lingkungan terhitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa setiap ruang metrik bersifat terhitung pertama dengan membangun basis lokal di tiap titik.</p>

  <h4>Poin bahasan</h4>
  <p>Suatu ruang bersifat terhitung pertama apabila setiap titik memiliki basis lingkungan terhitung; bola berjari-jari 1/n memenuhi syarat tersebut pada setiap ruang metrik (Munkres, 2000). Karena itu, di ruang metrik, pengujian konvergensi barisan dapat dinyatakan melalui lingkungan titik dan barisan bola lokal tersebut (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X bersifat terhitung pertama jika untuk setiap x dalam X terdapat keluarga terhitung B_x dari N_x sehingga setiap U dalam N_x memuat suatu anggota B_x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan x dalam X; (2) bentuk B_x = {B(x,1/n) : n bilangan bulat positif}; (3) gunakan sifat Archimedes untuk menunjukkan bahwa setiap U dalam N_x memuat suatu anggota B_x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R² dengan metrik Euklides, di titik (0,0), keluarga B((0,0),1/n) untuk n bilangan bulat positif merupakan basis lingkungan terhitung. Latihan: Untuk lingkungan B((1,2),0,1) di R², tentukan n terkecil sehingga B((1,2),1/n) termuat di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi bahasan pada lingkungan dan basis lokal dalam ruang metrik; definisi metrik dasar menjadi milik Buku 01, sifat kekompakan menjadi milik Buku 04, perluasan ke ruang topologi umum menjadi milik Buku 09, dan fondasi teori himpunan berada pada cabang Logika Matematika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi penghubung antara barisan konvergen dalam ruang metrik dan sifat lokal ruang topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengira ketercacahan pertama berarti ruang itu sendiri harus memiliki jumlah titik terhitung.</p>
  </details>

  <details>
  <summary><h3>D. Lingkungan pada metrik diskrit dan ruang berdimensi tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan struktur lingkungan pada metrik diskrit dan metrik yang berasal dari norma di ruang berdimensi tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan basis lokal pada metrik diskrit dan mengenali bahwa dimensi tak hingga tidak menghalangi ketercacahan pertama.</p>

  <h4>Poin bahasan</h4>
  <p>Pada metrik diskrit, bola berjari-jari kurang dari 1 berpusat di x adalah himpunan tunggal {x}, sehingga {x} merupakan lingkungan terbuka terkecil di titik itu (Ó Searcóid, 2006). Setiap ruang bernorma, termasuk yang berdimensi tak hingga, merupakan ruang metrik dengan metrik d(x,y) = norma x−y dan karenanya memiliki basis lokal terhitung (Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik diskrit pada X diberikan oleh d(x,y) = 0 jika x = y dan d(x,y) = 1 jika x ≠ y. Pada ruang bernorma, metrik terkait d(x,y) = norma x−y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk metrik diskrit dan 0 kurang dari r kurang dari 1, B(x,r) = {x}; (2) untuk r lebih dari 1, B(x,r) = X; (3) pada ruang bernorma, keluarga {y : norma y−x kurang dari 1/n}, dengan n bilangan bulat positif, merupakan basis lokal di x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a,b,c} dengan metrik diskrit, B(a,0,5) = {a}, sedangkan B(a,2) = X. Latihan: Pada ruang barisan ℓ² dengan metrik normanya, tuliskan bola berpusat di v berjari-jari 1/4 dan bola basis lokalnya untuk n = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi bahasan pada lingkungan dan basis lokal dalam ruang metrik; definisi metrik dasar menjadi milik Buku 01, sifat kekompakan menjadi milik Buku 04, perluasan ke ruang topologi umum menjadi milik Buku 09, dan fondasi teori himpunan berada pada cabang Logika Matematika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Perbandingan ini memperjelas bahwa struktur lokal ditentukan oleh metrik, bukan oleh apakah ruang berdimensi berhingga.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan bahwa ruang berdimensi tak hingga tidak memiliki basis lokal terhitung.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi basis lingkungan dalam bukti sifat lokal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan basis lingkungan untuk merumuskan dan membuktikan sifat lokal, khususnya konvergensi barisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah pernyataan bahwa barisan akhirnya berada dalam setiap lingkungan menjadi uji menggunakan basis lokal terhitung.</p>

  <h4>Poin bahasan</h4>
  <p>Di ruang metrik, barisan x_k konvergen ke x jika dan hanya jika untuk setiap lingkungan U dari x, semua suku x_k dengan indeks cukup besar berada dalam U (Munkres, 2000). Dengan basis B(x,1/n), syarat itu ekuivalen dengan bahwa untuk setiap n, semua suku dengan indeks cukup besar berada dalam B(x,1/n) (Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (x_k) konvergen ke x jika untuk setiap U dalam N_x terdapat indeks K sehingga x_k dalam U untuk setiap k ≥ K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil sebarang n bilangan bulat positif; (2) gunakan kekonvergenan untuk memperoleh K_n sehingga k ≥ K_n mengakibatkan x_k dalam B(x,1/n); (3) simpulkan d(x_k,x) kurang dari 1/n untuk setiap k ≥ K_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x_k = 1/k di R, bagi setiap n bilangan bulat positif, jika k ≥ n+1 maka |x_k| kurang dari 1/n; jadi x_k konvergen ke 0. Latihan: Untuk x_k = 3 + 1/k, tentukan K agar k ≥ K menjamin x_k berada dalam B(3,0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi bahasan pada lingkungan dan basis lokal dalam ruang metrik; definisi metrik dasar menjadi milik Buku 01, sifat kekompakan menjadi milik Buku 04, perluasan ke ruang topologi umum menjadi milik Buku 09, dan fondasi teori himpunan berada pada cabang Logika Matematika Buku 19–25.</p>

  <h4>Keterkaitan</h4>
  <p>Uji basis lokal ini menyiapkan pembahasan kekonvergenan dan kekontinuan dalam bab-bab analisis berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menuntut satu indeks K yang sama untuk semua n, padahal K boleh bergantung pada lingkungan atau indeks basis yang dipilih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Himpunan Padat (Dense) dan Keterpisahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji kepadatan melalui penutupan dan bola terbuka, lalu menghubungkannya dengan keterpisahan pada ruang metrik. Contoh pada ruang bilangan, ruang barisan, dan interval membedakan kepadatan global dari kepadatan relatif.</p>

  <details>
  <summary><h3>A. Definisi himpunan padat: cl(D) = X dan karakterisasi irisan bola</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa dua karakterisasi setara bagi kepadatan himpunan dalam ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa suatu himpunan padat dengan menggunakan penutupan atau irisan bola terbuka di sekitar setiap titik.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik X, D padat di X tepat ketika penutupannya sama dengan X; secara ekuivalen, setiap bola terbuka berpusat di titik X beririsan dengan D (Munkres, 2000, §17). Kriteria bola ini mengikuti karakterisasi titik penutupan dan berlaku untuk setiap jari-jari positif (Sutherland, 2009, pembahasan ruang metrik dan penutupan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk D ⊆ X, cl(D) adalah irisan semua himpunan tertutup yang memuat D; D padat di X jika cl(D) = X, ekuivalen dengan B(x,r) ∩ D ≠ ∅ untuk setiap x ∈ X dan r lebih dari 0, dengan B(x,r) = {y ∈ X : d(x,y) kurang dari r}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ X dan r lebih dari 0. (2) Gunakan cl(D) = X untuk memperoleh x ∈ cl(D). (3) Simpulkan B(x,r) ∩ D ≠ ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R dengan metrik biasa, D = Q padat karena untuk setiap x ∈ R dan r lebih dari 0 terdapat q ∈ Q dengan |x − q| kurang dari r. Latihan: tentukan apakah {0, 1} padat di [0, 1] dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengandaikan konsep metrik dasar dari Buku 01, tidak mengembangkan kekompakan Buku 04 atau topologi umum Buku 09, dan tidak membahas teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi ini menjadi alat untuk menentukan keterpisahan pada subbab C dan D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menguji irisan bola hanya untuk satu jari-jari tertentu, padahal syarat kepadatan harus berlaku untuk setiap r lebih dari 0.</p>
  </details>

  <details>
  <summary><h3>B. Kepadatan Q dan irasional di R serta Q^n di R^n</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kepadatan bilangan rasional dan irasional pada garis nyata serta kepadatan titik rasional pada ruang berdimensi hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan kepadatan Q, R\Q, dan Q^n dengan memilih titik yang memenuhi toleransi jarak yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <p>Di R, setiap interval terbuka tak kosong memuat bilangan rasional dan bilangan irasional, sehingga kedua himpunan tersebut padat (Munkres, 2000, §17). Dengan metrik Euclid pada R^n, pendekatan setiap koordinat oleh bilangan rasional menghasilkan kepadatan Q^n (Ó Searcóid, 2006, pembahasan ruang Euclid dan kepadatan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Q^n = {(q₁,…,qₙ) : qᵢ ∈ Q untuk setiap i}; pada R^n bermetrik Euclid, D padat jika untuk setiap x ∈ R^n dan r lebih dari 0 terdapat d ∈ D dengan d₂(x,d) kurang dari r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk x = (x₁,…,xₙ) dan r lebih dari 0, pilih qᵢ ∈ Q dengan |xᵢ − qᵢ| kurang dari r dibagi √n. (2) Bentuk q = (q₁,…,qₙ) ∈ Q^n. (3) Maka d₂(x,q) kurang dari r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = (√2, π) dan r = 1, q = (1, 3) ∈ Q² memenuhi d₂(x,q) = √((√2 − 1)² + (π − 3)²), yang kurang dari 1. Latihan: berikan q ∈ Q² yang berjarak kurang dari 1 dari (0,2; 1,8).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai metrik dasar Buku 01, tidak mencakup kekompakan Buku 04 atau topologi umum Buku 09, dan tidak membahas teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kepadatan Q^n memberi contoh langsung himpunan padat terhitung dalam ruang metrik terpisahkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap kepadatan Q di R otomatis membuktikan kepadatan Q^n tanpa memeriksa jarak pada R^n.</p>
  </details>

  <details>
  <summary><h3>C. Definisi ruang metrik terpisahkan (separable) beserta contoh l^p</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi keterpisahan dan himpunan padat terhitung pada ruang ℓp.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun himpunan padat terhitung untuk ℓp ketika 1 ≤ p kurang dari ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Ruang metrik disebut terpisahkan jika memiliki himpunan padat yang terhitung; definisi ini berkaitan dengan aksioma keterhitungan dalam topologi (Munkres, 2000, pembahasan aksioma keterhitungan). Untuk 1 ≤ p kurang dari ∞, barisan berdukungan hingga dengan koordinat rasional membentuk himpunan padat terhitung di ℓp (Carothers, 2000, pembahasan ruang ℓp).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik (X,d) terpisahkan jika terdapat D ⊆ X yang terhitung dan cl(D) = X; untuk 1 ≤ p kurang dari ∞, ℓp = {x = (xₖ) : Σₖ |xₖ|^p kurang dari ∞}, dengan dₚ(x,y) = (Σₖ |xₖ − yₖ|^p)^(1/p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil x ∈ ℓp dan ε lebih dari 0. (2) Pilih N sehingga (Σₖ lebih dari N |xₖ|^p)^(1/p) kurang dari ε dibagi 2. (3) Aproksimasi x₁,…,x_N oleh bilangan rasional hingga galat ℓp kurang dari ε dibagi 2; hasilnya barisan berdukungan hingga rasional berjarak kurang dari ε dari x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam ℓ², x = (1, 1/2, 1/4, 0, 0, …) sudah merupakan barisan berdukungan hingga rasional, sehingga termasuk himpunan padat terhitung yang digunakan untuk membuktikan keterpisahan ℓ². Latihan: hitung jarak ℓ² antara (1, 1/2, 0, …) dan (1, 0, 0, …).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab berfokus pada kepadatan dalam ruang metrik dasar Buku 01, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Keterpisahan menyediakan gagasan keterhitungan yang berguna saat membandingkan ruang ℓp dengan ℓ∞ pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyatakan seluruh ℓp terhitung; yang terhitung dan padat ialah himpunan barisan berdukungan hingga dengan koordinat rasional.</p>
  </details>

  <details>
  <summary><h3>D. Ruang tak terpisahkan: l^∞ dan metrik diskrit tak terhitung</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa dua cara memperoleh ruang tak terpisahkan, melalui keluarga titik yang saling berjauhan dan melalui metrik diskrit pada himpunan tak terhitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketakterpisahan ℓ∞ dan ruang bermetrik diskrit tak terhitung dengan argumen bola terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ℓ∞ dengan norma supremum, keluarga barisan bernilai 0 atau 1 tak terhitung dan setiap dua anggota berbeda berjarak 1, sehingga tidak mungkin ada himpunan padat terhitung (Carothers, 2000, pembahasan ℓ∞). Pada metrik diskrit, setiap bola berjari-jari kurang dari 1 hanya memuat pusatnya, sehingga himpunan padat harus memuat semua titik ruang (Ó Searcóid, 2006, pembahasan metrik diskrit).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ℓ∞ = {x = (xₖ) : supₖ |xₖ| kurang dari ∞} dengan d∞(x,y) = supₖ |xₖ − yₖ|; metrik diskrit pada X adalah d(x,y) = 0 jika x = y dan d(x,y) = 1 jika x ≠ y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil keluarga S = {0,1}^N di ℓ∞; S tak terhitung. (2) Untuk x,y ∈ S berbeda, d∞(x,y) = 1. (3) Bola berjari-jari 1/3 berpusat di setiap anggota S saling lepas, sehingga himpunan padat harus memiliki anggota berbeda yang mendekati setiap anggota S dan tidak mungkin terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = N dengan metrik diskrit, B(7, 1/2) = {7}; karena setiap bola berjari-jari 1/2 adalah singleton, satu-satunya himpunan padat ialah N, yang tak terhitung. Latihan: tentukan B(4, 2) pada N dengan metrik diskrit.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen menggunakan bola dalam metrik dasar Buku 01, tidak mengembangkan kekompakan Buku 04 atau topologi umum Buku 09, dan tidak membahas teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjadi pembanding bagi keterpisahan ℓp untuk 1 ≤ p kurang dari ∞ pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan keterhitungan ruang dengan keterpisahan; ruang tak terhitung dapat terpisahkan, tetapi metrik diskrit pada himpunan tak terhitung tidak.</p>
  </details>

  <details>
  <summary><h3>E. Himpunan padat di mana-mana vs padat pada interval lokal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan kepadatan pada seluruh R dari kepadatan relatif yang hanya dituntut pada suatu interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji kepadatan global dan kepadatan relatif pada interval dengan memakai interval terbuka sebagai lingkungan.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan D padat di R jika setiap interval terbuka tak kosong di R beririsan dengan D, sesuai kriteria lingkungan bagi penutupan (Munkres, 2000, §17). Kepadatan relatif di interval J hanya mensyaratkan setiap interval terbuka relatif tak kosong dalam J beririsan dengan D ∩ J, sehingga tidak menyiratkan kepadatan di seluruh R (Sutherland, 2009, pembahasan subruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>D padat di R jika cl_R(D) = R; D padat relatif di J ⊆ R jika cl_J(D ∩ J) = J, dengan cl_J menyatakan penutupan dalam subruang J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk kepadatan global, uji setiap interval (a,b) dengan a kurang dari b di R. (2) Untuk kepadatan relatif di J, uji setiap irisan J ∩ (a,b) yang tak kosong. (3) Catat bahwa uji pada J tidak mencakup interval yang terletak di luar J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil J = (0,1) dan D = J ∩ Q; D padat relatif di J karena setiap subinterval terbuka tak kosong dalam J memuat rasional, tetapi D tidak padat di R karena interval (2,3) tidak beririsan dengan D. Latihan: tentukan apakah (0,1) ∩ (Q + √2) padat relatif di (0,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tetap pada metrik dasar Buku 01, tidak membahas kekompakan Buku 04 atau topologi umum Buku 09, serta tidak mengulas teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Pembedaan kepadatan relatif ini berguna saat meninjau subruang metrik dan himpunan padat pada interval tertutup maupun terbuka.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan D padat di R hanya karena D padat relatif pada satu interval.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Himpunan Tak Padat di Mana-Mana dan Kategori Baire</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas himpunan nowhere dense, kategori pertama dan kedua, serta intuisi awal yang melatarbelakangi gagasan Baire. Contoh utama memperlihatkan mengapa interior kosong tidak cukup untuk menyimpulkan bahwa suatu himpunan nowhere dense.</p>

  <details>
  <summary><h3>A. Definisi himpunan tak padat di mana-mana (nowhere dense)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa definisi nowhere dense melalui interior dari penutupan suatu himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan apakah suatu himpunan nowhere dense dengan menghitung penutupannya dan memeriksa interiornya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A ⊆ X, sifat nowhere dense ditentukan oleh int(cl(A)), bukan hanya oleh int(A). Definisi ini dan kaitannya dengan ruang Baire dibahas dalam Munkres (2000, §48).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang topologi X, A ⊆ X disebut nowhere dense jika int(cl(A)) = ∅, dengan cl(A) menyatakan penutupan A dan int menyatakan interior.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung cl(A); (2) tentukan int(cl(A)); (3) simpulkan A nowhere dense tepat ketika int(cl(A)) = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R dengan metrik biasa, untuk A = {2}, cl(A) = {2} dan int(cl(A)) = ∅, sehingga A nowhere dense. Latihan: Tentukan apakah {0, 1} nowhere dense di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai konsep penutupan dan interior pada ruang metrik, bukan pengembangan metrik dasar (Buku 01), kekompakan (Buku 04), topologi umum secara luas (Buku 09), atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi dasar untuk menyusun pengertian himpunan kategori pertama pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memeriksa int(A) saja, padahal syarat nowhere dense mengharuskan int(cl(A)) kosong.</p>
  </details>

  <details>
  <summary><h3>B. Contoh himpunan Cantor tengah-sepertiga sebagai tertutup nowhere dense</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa konstruksi himpunan Cantor tengah-sepertiga dan membuktikan sifat tertutup serta nowhere dense-nya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa himpunan Cantor tengah-sepertiga tertutup dan tidak memuat interval terbuka tak kosong.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan Cantor tengah-sepertiga diperoleh dari [0,1] dengan menghapus sepertiga tengah pada setiap komponen yang tersisa di setiap tahap. Himpunan hasil konstruksi itu tertutup dan nowhere dense, sesuai karakterisasi nowhere dense yang digunakan dalam pembahasan ruang Baire (Munkres, 2000, §48).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tetapkan C₀ = [0,1]; untuk n ≥ 0, bentuk Cₙ₊₁ dengan menghapus sepertiga terbuka di tengah dari setiap interval komponen Cₙ; himpunan Cantor adalah C = ⋂ₙ₌₀^∞ Cₙ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) C₀ = [0,1]; (2) C₁ = [0,1/3] ∪ [2/3,1]; (3) panjang total interval komponen Cₙ adalah (2/3)ⁿ, yang menuju 0 ketika n menuju tak berhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tahap pertama, interval yang dihapus adalah (1/3, 2/3), sedangkan C₁ memiliki panjang total 2/3; pada tahap kedua, dua interval terbuka masing-masing sepanjang 1/9 dihapus. Latihan: Hitung jumlah dan panjang setiap interval yang dihapus pada tahap ketiga.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan konstruksi pada garis real tanpa membahas metrik dasar (Buku 01), kekompakan (Buku 04), topologi umum (Buku 09), atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Himpunan Cantor menjadi contoh konkret untuk membedakan himpunan tertutup, himpunan berinterior kosong, dan himpunan nowhere dense.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa C kosong karena panjang total interval komponen Cₙ menuju 0, padahal 0 dan 1 tetap termasuk C.</p>
  </details>

  <details>
  <summary><h3>C. Himpunan kategori pertama (meager) dan kategori kedua</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pengertian meager dan kategori kedua relatif terhadap ruang yang sedang dibahas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan himpunan yang merupakan gabungan terhitung himpunan nowhere dense dari himpunan yang bukan meager.</p>

  <h4>Poin bahasan</h4>
  <p>Himpunan kategori pertama atau meager adalah gabungan terhitung himpunan nowhere dense, dan subhimpunan dari himpunan meager juga meager. Munkres (2000, §48) membahas kategori pertama dan kedua dalam kaitannya dengan ruang Baire.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X disebut meager dalam X jika terdapat himpunan nowhere dense Aₙ ⊆ X untuk setiap n ∈ N sehingga A = ⋃ₙ₌₁^∞ Aₙ; A disebut kategori kedua dalam X jika A tidak meager dalam X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tulis A sebagai ⋃ₙ₌₁^∞ Aₙ; (2) periksa int(cl(Aₙ)) = ∅ untuk setiap n; (3) jika tidak ada representasi demikian, A bukan meager dalam X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, Z = ⋃ₙ∈Z {n}; setiap singleton {n} nowhere dense, sehingga Z meager dalam R. Latihan: Nyatakan Q sebagai gabungan terhitung himpunan singleton dan simpulkan apakah Q meager dalam R.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi kategori pada himpunan dalam ruang metrik, bukan metrik dasar (Buku 01), kekompakan (Buku 04), topologi umum (Buku 09), atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep meager menyediakan bahasa untuk menyatakan intuisi Baire tentang kegagalan gabungan terhitung himpunan kecil menutupi ruang.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyebut A kategori kedua tanpa menyebut ruang X, padahal sifat meager bergantung pada ruang ambien yang digunakan.</p>
  </details>

  <details>
  <summary><h3>D. Pengantar awal intuisi Baire tanpa memasuki ruang lengkap penuh</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan intuisi bahwa gabungan terhitung himpunan nowhere dense tidak semestinya dipandang sebagai gambaran seluruh ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan himpunan nowhere dense dan meager dengan gagasan bahwa ruang dapat memuat banyak bagian kecil tanpa menjadi meager.</p>

  <h4>Poin bahasan</h4>
  <p>Gagasan Baire mengaitkan irisan terhitung himpunan terbuka rapat dengan sifat tidak meagernya ruang, tetapi penerapan teorema Baire memerlukan hipotesis pada ruang. Munkres (2000, §48) membahas ruang Baire dan teorema Baire; subbab ini hanya memperkenalkan intuisi tersebut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara intuitif, himpunan nowhere dense tidak memiliki bagian terbuka tak kosong bahkan setelah penutupannya diambil; himpunan meager adalah gabungan terhitung himpunan-himpunan semacam itu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil deret himpunan nowhere dense Aₙ; (2) bentuk M = ⋃ₙ₌₁^∞ Aₙ; (3) pertanyaan intuisi Baire ialah apakah M dapat sama dengan seluruh ruang X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R, setiap singleton {n} untuk n ∈ Z nowhere dense, sehingga Z = ⋃ₙ∈Z {n} meager; namun Z ≠ R karena 1/2 ∈ R dan 1/2 ∉ Z. Latihan: Tunjukkan bahwa 3/2 tidak termasuk Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini tidak membuktikan teorema Baire untuk ruang lengkap dan tidak menggantikan metrik dasar (Buku 01), kekompakan (Buku 04), topologi umum (Buku 09), atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Intuisi ini menyiapkan pembaca untuk mempelajari ruang Baire dan teorema Baire pada pembahasan lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap intuisi Baire sebagai teorema tanpa syarat, padahal kesimpulan teorema bergantung pada hipotesis ruang.</p>
  </details>

  <details>
  <summary><h3>E. Membedakan himpunan berinterior kosong dengan himpunan nowhere dense</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan interior suatu himpunan dengan interior penutupannya melalui contoh bilangan rasional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan bahwa interior kosong tidak selalu mengakibatkan suatu himpunan nowhere dense.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat int(A) = ∅ hanya menyatakan bahwa A tidak memuat himpunan terbuka tak kosong, sedangkan syarat nowhere dense adalah int(cl(A)) = ∅. Contoh Q di R menunjukkan perbedaan ini karena Q rapat di R, sebagaimana definisi nowhere dense dalam Munkres (2000, §48).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A berinterior kosong jika int(A) = ∅; A nowhere dense jika int(cl(A)) = ∅; setiap himpunan nowhere dense berinterior kosong, tetapi kebalikannya tidak berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk A = Q di R, int(Q) = ∅; (2) cl(Q) = R; (3) int(cl(Q)) = R ≠ ∅, sehingga Q tidak nowhere dense.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena setiap interval terbuka tak kosong di R memuat bilangan rasional dan bilangan irasional, int(Q) = ∅, tetapi cl(Q) = R. Latihan: Periksa apakah himpunan Z berinterior kosong dan nowhere dense di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini berfokus pada interior dan penutupan dalam ruang metrik, bukan metrik dasar (Buku 01), kekompakan (Buku 04), topologi umum (Buku 09), atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Perbedaan ini membantu menghindari kekeliruan saat menguji apakah suatu himpunan merupakan suku dalam gabungan yang meager.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan matematis yang umum ialah menyatakan Q nowhere dense di R hanya karena Q berinterior kosong, padahal penutupan Q adalah seluruh R.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Keterbukaan dan Ketertutupan pada Subruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana metrik dan sifat terbuka atau tertutup diwariskan pada subruang. Perhatian khusus diberikan pada penutupan relatif dan perbedaan antara interior relatif dengan interior di ruang ambien.</p>

  <details>
  <summary><h3>A. Definisi metrik induksi dan bola relatif B_Y(y, r) = B_X(y, r) ∩ Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa metrik yang diwarisi subruang dan bentuk bola terbukanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jarak dan bola terbuka pada subruang menggunakan metrik induksi.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk subruang Y dari ruang metrik (X, d), metrik induksi diperoleh dengan membatasi d pada Y × Y. Bola relatif adalah irisan bola di X dengan Y, sebagaimana konstruksi topologi subruang dalam Munkres (2000, §16, “The Subspace Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika y dan z anggota Y, tetapkan d_Y(y, z) = d(y, z); untuk r lebih dari 0, B_Y(y, r) = {z ∈ Y : d_Y(y, z) kurang dari r} = B_X(y, r) ∩ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Batasi kedua argumen d pada Y; (2) pilih pusat y ∈ Y dan jari-jari r lebih dari 0; (3) hitung B_Y(y, r) dengan mengiriskan B_X(y, r) dengan Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = ℝ dengan metrik biasa, Y = [0, 2], y = 0, dan r = 1, diperoleh B_Y(0, 1) = (-1, 1) ∩ [0, 2] = [0, 1). Latihan: tentukan B_Y(2, 1) untuk Y = [0, 2] dalam ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01, tidak membahas kekompakan dalam Buku 04, topologi umum dalam Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep metrik induksi menjadi dasar untuk membahas topologi subruang dan sifat relatif pada subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap bola relatif selalu sama dengan bola di X tanpa mengiriskannya dengan Y.</p>
  </details>

  <details>
  <summary><h3>B. Teorema pencirian himpunan terbuka relatif U = V ∩ Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pencirian himpunan terbuka pada subruang sebagai irisan dengan himpunan terbuka ruang ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan keterbukaan relatif dengan menyajikan himpunan terbuka yang sesuai di ruang ambien.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk Y ⊆ X dengan topologi subruang, U terbuka di Y jika dan hanya jika terdapat V terbuka di X sehingga U = V ∩ Y. Pencirian ini mengikuti definisi topologi subruang yang dibahas Munkres (2000, §16, “The Subspace Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan U ⊆ Y terbuka relatif di Y jika untuk setiap y ∈ U terdapat r lebih dari 0 sehingga B_X(y, r) ∩ Y ⊆ U; ekuivalen dengan adanya V terbuka di X yang memenuhi U = V ∩ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil U ⊆ Y; (2) jika U terbuka relatif, gabungkan bola-bola B_X(y, r_y) yang memenuhi B_X(y, r_y) ∩ Y ⊆ U untuk memperoleh V terbuka; (3) simpulkan U = V ∩ Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil Y = [0, 1] dan U = [0, 1/2); dengan V = (-1, 1/2), diperoleh V ∩ Y = [0, 1/2), sehingga U terbuka relatif. Latihan: nyatakan [1/4, 3/4) sebagai V ∩ [0, 1] dengan V terbuka di ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01, tidak membahas kekompakan dalam Buku 04, topologi umum dalam Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Pencirian keterbukaan relatif ini melengkapi pembahasan bola relatif pada subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan U tidak terbuka relatif hanya karena U tidak terbuka di ruang ambien X.</p>
  </details>

  <details>
  <summary><h3>C. Teorema pencirian himpunan tertutup relatif F = K ∩ Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pencirian himpunan tertutup pada subruang melalui irisan dengan himpunan tertutup ruang ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan ketertutupan relatif dengan mencari himpunan tertutup di ruang ambien yang irisannya dengan subruang menghasilkan himpunan tersebut.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk F ⊆ Y, F tertutup relatif di Y jika dan hanya jika terdapat K tertutup di X sehingga F = K ∩ Y. Pernyataan ini merupakan bentuk tertutup dari pencirian topologi subruang Munkres (2000, §16, “The Subspace Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan F ⊆ Y tertutup relatif di Y jika komplemennya Y ∖ F terbuka relatif di Y; ekuivalen dengan adanya K tertutup di X yang memenuhi F = K ∩ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil komplemen Y ∖ F di dalam Y; (2) gunakan pencirian himpunan terbuka relatif untuk menulis Y ∖ F = V ∩ Y dengan V terbuka di X; (3) tetapkan K = X ∖ V, sehingga F = K ∩ Y dan K tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil Y = [0, 1] dan F = [1/3, 1]; dengan K = [1/3, 2], yang tertutup di ℝ, diperoleh K ∩ Y = F. Latihan: cari himpunan tertutup K di ℝ yang memenuhi {0} = K ∩ [0, 1].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01, tidak membahas kekompakan dalam Buku 04, topologi umum dalam Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Pencirian ini digunakan bersama sifat penutupan relatif pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengharuskan F tertutup di X, padahal yang diperlukan hanya F tertutup relatif di Y.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan cl_Y(A) = cl_X(A) ∩ Y dan kehati-hatian pada interior relatif</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa hubungan penutupan relatif dengan penutupan di ruang ambien serta membedakan kedua jenis interior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung penutupan relatif dan menjelaskan mengapa interior relatif tidak selalu diperoleh dengan mengiriskan interior ambien dengan subruang.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A ⊆ Y, penutupan relatif memenuhi cl_Y(A) = cl_X(A) ∩ Y, sebab penutupan di Y terdiri atas titik Y yang setiap lingkungannya memotong A. Sebaliknya, umumnya int_Y(A) ≠ int_X(A) ∩ Y; perbedaan antara sifat relatif dan ambien ini sejalan dengan topologi subruang Munkres (2000, §16, “The Subspace Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cl_Y(A) adalah himpunan titik y ∈ Y sehingga setiap bola relatif B_Y(y, r), untuk r lebih dari 0, beririsan dengan A; int_Y(A) adalah gabungan semua himpunan terbuka relatif di Y yang termuat dalam A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil A ⊆ Y ⊆ X; (2) uji apakah setiap B_X(y, r) beririsan dengan A untuk y ∈ Y; (3) kumpulkan titik yang lolos uji, sehingga cl_Y(A) = cl_X(A) ∩ Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X = ℝ, Y = [0, 1], dan A = (0, 1), diperoleh cl_X(A) = [0, 1] dan cl_Y(A) = [0, 1]. Selain itu, int_Y(Y) = [0, 1], sedangkan int_X(Y) ∩ Y = (0, 1). Latihan: hitung cl_Y(A) untuk Y = [0, 2] dan A = {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01, tidak membahas kekompakan dalam Buku 04, topologi umum dalam Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hubungan penutupan ini menerapkan pencirian tertutup relatif dari subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menerapkan rumus cl_Y(A) = cl_X(A) ∩ Y pada interior, padahal kesetaraan int_Y(A) = int_X(A) ∩ Y tidak berlaku secara umum.</p>
  </details>

  <details>
  <summary><h3>E. Contoh interval [0, 1/2) yang terbuka relatif di [0, 1] tetapi tidak di R</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa contoh konkret yang membedakan keterbukaan relatif dari keterbukaan di ruang ambien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan keterbukaan relatif suatu interval dengan representasi irisan dan menguji keterbukaannya di ℝ.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk Y = [0, 1], himpunan [0, 1/2) terbuka relatif karena merupakan irisan Y dengan himpunan terbuka (-1, 1/2) di ℝ. Himpunan itu tidak terbuka di ℝ karena tidak ada bola terbuka berpusat di 0 yang seluruhnya termuat di dalamnya, sesuai pencirian subruang Munkres (2000, §16, “The Subspace Topology”).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterbukaan relatif berarti terbuka dalam metrik induksi pada Y; keterbukaan di ℝ berarti setiap titik himpunan memiliki interval terbuka di ℝ yang termuat seluruhnya dalam himpunan tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan Y = [0, 1] dan U = [0, 1/2); (2) ambil V = (-1, 1/2), terbuka di ℝ; (3) hitung V ∩ Y = U, tetapi periksa titik 0 untuk menunjukkan U tidak terbuka di ℝ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan Y = [0, 1], V = (-1, 1/2), dan U = V ∩ Y, diperoleh U = [0, 1/2); U terbuka relatif di Y, tetapi tidak terbuka di ℝ karena setiap interval terbuka berpusat di 0 memuat bilangan negatif. Latihan: tentukan apakah [0, 1/3) terbuka relatif di [0, 1] dan berikan V terbuka di ℝ yang mewakilinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01, tidak membahas kekompakan dalam Buku 04, topologi umum dalam Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menerapkan langsung teorema keterbukaan relatif pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyebut [0, 1/2) terbuka di ℝ hanya karena terbuka relatif di [0, 1].</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Ekuivalensi Metrik dan Pelestarian Himpunan Terbuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas kapan dua metrik menghasilkan topologi yang sama dan bagaimana ketaksamaan antarmetrik dapat membuktikan kesamaan atau perbedaan topologi. Contoh berpusat pada norma di ruang berdimensi hingga, transformasi metrik terbatas, dan metrik diskrit.</p>

  <details>
  <summary><h3>A. Definisi dua metrik ekuivalen secara topologis (menghasilkan terbuka sama)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kesamaan keluarga himpunan terbuka yang dibangkitkan oleh dua metrik pada satu himpunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji ekuivalensi topologis dengan membandingkan lingkungan terbuka di sekitar setiap titik.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk metrik d₁ dan d₂ pada X, ekuivalensi topologis berarti setiap himpunan terbuka menurut d₁ juga terbuka menurut d₂, dan sebaliknya. Dalam pembahasan topologi metrik, kesamaan himpunan terbuka inilah yang menjadi kriteria, bukan keharusan bahwa nilai kedua metrik sama (Munkres, 2000, bab 2; Sutherland, 2009, bab awal tentang ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik d₁ dan d₂ pada X ekuivalen secara topologis jika untuk setiap U ⊆ X, U terbuka dalam (X,d₁) jika dan hanya jika U terbuka dalam (X,d₂).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap x ∈ U, pilih r₁ lebih dari 0 sehingga B_d₁(x,r₁) ⊆ U. (2) Cari r₂ lebih dari 0 sehingga B_d₂(x,r₂) ⊆ B_d₁(x,r₁). (3) U terbuka menurut d₂ jika langkah tersebut dapat dilakukan di setiap x ∈ U; ulangi arah sebaliknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {0,1}, ambil d₁(0,1) = 1 dan d₂(0,1) = 5, dengan jarak diri ke diri bernilai 0. Kedua metrik menghasilkan semua himpunan bagian sebagai himpunan terbuka, sehingga topologinya sama. Latihan: tentukan apakah metrik dengan jarak antartitik 2 dan metrik dengan jarak antartitik 7 pada X = {a,b,c} menghasilkan himpunan terbuka yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai pengertian metrik dari Buku 01, tidak membahas kekompakan yang menjadi fokus Buku 04, topologi umum Buku 09, atau teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kriteria lingkungan pada subbab ini menjadi dasar untuk membuktikan pelestarian himpunan terbuka melalui ketaksamaan antarmetrik pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesamaan topologi tidak mengharuskan d₁(x,y) = d₂(x,y) untuk setiap pasangan titik.</p>
  </details>

  <details>
  <summary><h3>B. Syarat cukup ekuivalensi Lipschitz: c d_1 ≤ d_2 ≤ C d_1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagaimana dua batas Lipschitz mengendalikan bola dan menjamin kesamaan topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan konstanta positif c dan C untuk membuktikan bahwa dua metrik menghasilkan himpunan terbuka yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Jika terdapat konstanta c dan C positif dengan c d₁(x,y) ≤ d₂(x,y) ≤ C d₁(x,y) untuk semua x,y ∈ X, maka setiap bola salah satu metrik memuat atau termuat dalam bola metrik lainnya dengan radius yang sesuai. Akibatnya kedua metrik ekuivalen secara topologis; pembandingan jarak dan bola merupakan perangkat standar dalam ruang metrik (Ó Searcóid, 2006, pembahasan ruang metrik; Sutherland, 2009, pembahasan topologi yang diinduksi metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik d₁ dan d₂ memenuhi syarat ekuivalensi Lipschitz jika terdapat c,C ∈ ℝ dengan 0 kurang dari c ≤ C dan c d₁(x,y) ≤ d₂(x,y) ≤ C d₁(x,y) untuk semua x,y ∈ X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d₂(x,y) ≤ C d₁(x,y) memberi B_d₁(x,r/C) ⊆ B_d₂(x,r). (2) c d₁(x,y) ≤ d₂(x,y) memberi B_d₂(x,cr) ⊆ B_d₁(x,r). (3) Kedua inklusi bola tersebut pada setiap titik membuktikan kesamaan himpunan terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, tetapkan d₁(x,y) = |x−y| dan d₂(x,y) = 3|x−y|. Dengan c = C = 3, ketaksamaan terpenuhi dan kedua metrik menghasilkan topologi yang sama; misalnya B_d₂(0,6) = (−2,2) = B_d₁(0,2). Latihan: untuk d₂(x,y) = 4|x−y| pada ℝ, tentukan c dan C yang memenuhi syarat serta tuliskan B_d₂(1,8).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat ini memberi kondisi cukup dari Buku 01 tentang metrik, bukan pembahasan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat Lipschitz pada subbab ini akan diterapkan untuk membandingkan norma-norma standar di ℝⁿ pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Ketaksamaan satu arah saja, misalnya d₂ ≤ C d₁ tanpa batas bawah positif, tidak cukup untuk menyimpulkan kesamaan topologi.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan metrik l_1, l_2, dan l_∞ di R^n beserta konstanta eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghitung batas eksplisit antara metrik yang diinduksi norma l₁, l₂, dan l∞.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memakai ketaksamaan norma untuk menunjukkan bahwa ketiga metrik standar di ℝⁿ saling ekuivalen secara topologis.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk setiap x ∈ ℝⁿ, berlaku ||x||∞ ≤ ||x||₂ ≤ ||x||₁ ≤ √n||x||₂ ≤ n||x||∞, sehingga batas antarmetrik dapat dipilih dengan konstanta yang bergantung pada n. Ketaksamaan norma Euclidean dan norma koordinat ini menunjukkan bahwa norma-norma tersebut menginduksi topologi yang sama pada ruang berdimensi hingga (Carothers, 2000, pembahasan norma pada ruang berdimensi hingga; Ó Searcóid, 2006, pembahasan metrik yang diinduksi norma).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x = (x₁,…,xₙ) ∈ ℝⁿ, tetapkan ||x||₁ = Σᵢ₌₁ⁿ|xᵢ|, ||x||₂ = (Σᵢ₌₁ⁿ|xᵢ|²)½, dan ||x||∞ = maxᵢ|xᵢ|; metrik terkait ialah d_p(x,y) = ||x−y||_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) ||x||∞ ≤ ||x||₂ ≤ √n||x||∞. (2) ||x||₂ ≤ ||x||₁ ≤ √n||x||₂. (3) Maka ||x||∞ ≤ ||x||₂ ≤ ||x||₁ ≤ √n||x||₂ ≤ n||x||∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = (3,4) ∈ ℝ², ||x||₁ = 7, ||x||₂ = 5, dan ||x||∞ = 4; batas 4 ≤ 5 ≤ 7 ≤ 5√2 ≤ 8 berlaku. Latihan: hitung ketiga norma untuk x = (1,2,2) ∈ ℝ³ dan periksa batas ||x||∞ ≤ ||x||₂ ≤ ||x||₁ ≤ √3||x||₂ ≤ 3||x||∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membatasi perbandingan pada norma standar di ℝⁿ, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan topologi dari norma-norma ini merupakan penerapan langsung kriteria bola dan ekuivalensi Lipschitz pada subbab A dan B.</p>

  <h4>Kesalahan umum</h4>
  <p>Konstanta dalam batas norma bergantung pada n, sehingga batas dengan konstanta yang sama untuk semua dimensi tidak boleh diasumsikan.</p>
  </details>

  <details>
  <summary><h3>D. Contoh metrik terbatas d/(1 + d) yang ekuivalen dengan d</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa transformasi metrik yang membatasi semua jarak tanpa mengubah topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ekuivalensi topologis antara metrik d dan transformasi d/(1+d) melalui hubungan bola yang eksplisit.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk metrik d, fungsi ρ(x,y) = d(x,y)/(1+d(x,y)) kembali mendefinisikan metrik dan selalu bernilai kurang dari 1. Hubungan radius r dengan r/(1−r) menunjukkan bahwa ρ dan d membangkitkan topologi yang sama (Sutherland, 2009, pembahasan metrik ekuivalen; Ó Searcóid, 2006, pembahasan metrik terbatas).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan metrik d pada X, definisikan ρ(x,y) = d(x,y)/(1+d(x,y)); untuk r dengan 0 kurang dari r kurang dari 1 berlaku B_ρ(x,r) = B_d(x,r/(1−r)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tetapkan ρ(x,y) = d(x,y)/(1+d(x,y)); fungsi t ↦ t/(1+t) meningkat untuk t ≥ 0. (2) Untuk 0 kurang dari r kurang dari 1, selesaikan t/(1+t) kurang dari r sehingga t kurang dari r/(1−r). (3) Diperoleh B_ρ(x,r) = B_d(x,r/(1−r)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ dengan d(x,y) = |x−y|, ambil x = 0 dan r = 1/2. Maka B_ρ(0,1/2) = B_d(0,1) = (−1,1); untuk d(0,3) = 3, nilai ρ(0,3) = 3/4. Latihan: tentukan jari-jari bola d yang sama dengan B_ρ(2,1/3) jika d adalah jarak Euklides pada ℝ.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi ini membahas metrik terbatas pada materi metrik Buku 01, bukan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperluas syarat subbab B karena ekuivalensi topologis dapat terjadi walaupun tidak ada batas bawah Lipschitz global positif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ρ dan d memenuhi batas Lipschitz dua arah global adalah keliru, sebab ρ(x,y) ≤ 1 untuk semua pasangan sementara d dapat tak terbatas.</p>
  </details>

  <details>
  <summary><h3>E. Ketaksetaraan topologis metrik diskrit dengan metrik Euklides di R</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan himpunan terbuka pada topologi diskrit dan topologi Euklides di ℝ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketaksetaraan dua topologi dengan menunjukkan himpunan yang terbuka hanya pada salah satunya.</p>

  <h4>Poin bahasan</h4>
  <p>Metrik diskrit membuat setiap himpunan bagian terbuka karena setiap titik memiliki bola berjari-jari kurang dari 1 yang hanya memuat titik itu. Pada ℝ dengan metrik Euklides, singleton {0} tidak terbuka, sehingga topologi diskrit berbeda dari topologi Euklides (Munkres, 2000, bab 2, pembahasan topologi diskrit dan topologi metrik; Sutherland, 2009, pembahasan ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik diskrit pada ℝ ialah δ(x,y) = 0 jika x = y dan δ(x,y) = 1 jika x ≠ y; metrik Euklides ialah e(x,y) = |x−y|. Kedua metrik tidak ekuivalen secara topologis jika keluarga himpunan terbukanya berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk setiap x ∈ ℝ, B_δ(x,1/2) = {x}. (2) Maka {0} terbuka dalam topologi diskrit. (3) Untuk setiap r lebih dari 0, B_e(0,r) memuat titik selain 0, sehingga {0} tidak terbuka dalam topologi Euklides.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, {0} terbuka menurut δ karena B_δ(0,1/2) = {0}. Menurut e, setiap bola B_e(0,r) dengan r lebih dari 0 memuat, misalnya, r/2 yang bukan 0, sehingga {0} tidak terbuka. Latihan: gunakan himpunan {2} untuk menunjukkan perbedaan kedua topologi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini memakai metrik dari Buku 01 dan tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini menjadi pembanding bagi subbab A: tidak semua dua metrik pada himpunan yang sama menghasilkan topologi yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan metrik diskrit dan metrik Euklides ekuivalen hanya karena keduanya mengukur jarak pada ℝ mengabaikan bahwa singleton terbuka hanya pada topologi diskrit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Keterbukaan dan Ketertutupan pada Ruang Produk</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan metrik-metrik standar pada hasil kali dua ruang metrik dan menjelaskan bagaimana keterbukaan, interior, penutup, serta batas berperilaku pada hasil kali. Contoh di R² membedakan himpunan terbuka dari persegi panjang terbuka.</p>

  <details>
  <summary><h3>A. Metrik produk d_1, d_2, dan d_∞ pada X × Y</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa tiga rumus jarak standar pada hasil kali dua ruang metrik dan keterkaitan topologi yang dihasilkannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ketiga jarak dan menjelaskan mengapa ketiganya menghasilkan topologi yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ruang metrik (X,d_X) dan (Y,d_Y), rumus jumlah, Euclid, dan maksimum masing-masing mendefinisikan metrik pada X × Y. Ketiga metrik itu saling membatasi melalui ketaksamaan yang memastikan bola-bolanya menghasilkan topologi yang sama (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk (x,y),(x′,y′) ∈ X × Y, definisikan d_1((x,y),(x′,y′)) = d_X(x,x′) + d_Y(y,y′), d_2((x,y),(x′,y′)) = √(d_X(x,x′)² + d_Y(y,y′)²), dan d_∞((x,y),(x′,y′)) = max{d_X(x,x′), d_Y(y,y′)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) d_∞ ≤ d_2 ≤ d_1; (2) d_1 ≤ 2d_∞; (3) d_2 ≤ √2 d_∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R × R dengan metrik biasa, untuk p = (1,2) dan q = (4,6), diperoleh d_1(p,q) = 7, d_2(p,q) = 5, dan d_∞(p,q) = 4. Latihan: hitung ketiga jarak antara (−2,3) dan (1,−1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan bertumpu pada definisi metrik dasar Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kesetaraan topologi ketiga metrik ini menjadi landasan untuk memakai persegi panjang terbuka sebagai lingkungan pada subbab B dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap d_1 dan d_2 selalu bernilai sama, padahal pada contoh di R² di atas nilainya masing-masing 7 dan 5.</p>
  </details>

  <details>
  <summary><h3>B. Persegi panjang terbuka U × V dalam ruang produk</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa kapan hasil kali dua himpunan terbuka merupakan himpunan terbuka pada ruang produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa U × V terbuka jika U dan V terbuka, serta mengidentifikasi lingkungan berbentuk persegi panjang di sekitar setiap titiknya.</p>

  <h4>Poin bahasan</h4>
  <p>Jika U terbuka di X dan V terbuka di Y, maka U × V terbuka pada topologi produk, yang juga dihasilkan oleh salah satu metrik produk standar. Lingkungan produk pada dua faktor berbentuk U × V, sebagaimana konstruksi topologi produk dibahas oleh Munkres (2000) dan Sutherland (2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U ⊆ X dan V ⊆ Y, persegi panjang terbuka U × V adalah himpunan {(x,y) ∈ X × Y: x ∈ U dan y ∈ V}, dengan U terbuka di X dan V terbuka di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika (x,y) ∈ U × V, pilih r,s lebih dari 0 sehingga B_X(x,r) ⊆ U dan B_Y(y,s) ⊆ V; untuk d_∞, pilih δ = min{r,s}; maka B_d∞((x,y),δ) ⊆ U × V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk U = (−1,2) dan V = (3,5) di R, U × V terbuka di R²; titik (0,4) memiliki bola d_∞ berjari-jari 1 yang termuat di dalamnya. Latihan: tentukan sebuah bola d_∞ berjari-jari positif berpusat di (2,−1) yang termuat dalam (1,4) × (−3,0).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai pengertian metrik dasar Buku 01 dan tidak mengembangkan kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Persegi panjang terbuka menjadi blok dasar dalam pembuktian karakterisasi himpunan terbuka pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menganggap U × V terbuka tanpa memeriksa bahwa kedua faktor U dan V terbuka pada ruang masing-masing.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian himpunan terbuka pada produk merupakan gabungan persegi terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa setiap himpunan terbuka pada ruang produk dapat ditulis sebagai gabungan persegi panjang terbuka yang termuat di dalamnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun persegi panjang terbuka di sekitar setiap titik himpunan terbuka dan menyimpulkan representasinya sebagai gabungan.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam topologi produk dua ruang, persegi panjang U × V dengan faktor-faktor terbuka membentuk basis, sehingga setiap himpunan terbuka merupakan gabungan anggota basis yang termuat di dalamnya. Untuk metrik d_∞, konstruksi tersebut mengikuti langsung dari bola-bola pada setiap faktor (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga B = {U × V: U terbuka di X dan V terbuka di Y} adalah basis topologi produk pada X × Y; untuk setiap himpunan terbuka W berlaku W = ⋃{U × V ∈ B: U × V ⊆ W}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil (x,y) ∈ W; karena W terbuka, ada δ lebih dari 0 dengan B_d∞((x,y),δ) ⊆ W; (2) tetapkan U = B_X(x,δ) dan V = B_Y(y,δ), sehingga (x,y) ∈ U × V ⊆ W; (3) gabungkan semua persegi panjang demikian untuk memperoleh W.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk W = (−1,1) × (0,2) di R², W merupakan gabungan persegi panjang terbuka yang termuat di dalamnya, dan W sendiri adalah salah satu persegi panjang tersebut. Latihan: tuliskan W = (0,3) × (−2,2) sebagai gabungan persegi panjang terbuka yang termuat di dalamnya dengan menggunakan satu persegi panjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian ini memakai metrik dasar Buku 01, bukan teori kekompakan Buku 04, kerangka topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Karakterisasi berbasis basis ini digunakan untuk memahami mengapa himpunan terbuka tidak harus berupa satu persegi panjang, seperti pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyatakan setiap himpunan terbuka harus merupakan satu persegi panjang, padahal hasil yang benar menyatakannya sebagai gabungan persegi panjang terbuka.</p>
  </details>

  <details>
  <summary><h3>D. Rumus interior, penutup, dan batas hasil kali Kartesius A × B</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menurunkan rumus interior, penutup, dan batas hasil kali dua himpunan pada ruang produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan interior, penutup, dan batas A × B dari interior, penutup, dan faktor-faktor A serta B.</p>

  <h4>Poin bahasan</h4>
  <p>Pada hasil kali hingga dengan topologi produk, penutup A × B sama dengan hasil kali penutup masing-masing faktor, dan interiornya sama dengan hasil kali interior faktor. Batas diperoleh sebagai penutup dikurangi interior, sesuai sifat operasi topologis pada ruang produk (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X dan B ⊆ Y, int(A) menyatakan interior A, cl(A) menyatakan penutup A, dan ∂A = cl(A) dikurangi int(A); notasi yang sama digunakan untuk himpunan di X × Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>int(A × B) = int(A) × int(B); cl(A × B) = cl(A) × cl(B); ∂(A × B) = (cl(A) × cl(B)) dikurangi (int(A) × int(B)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A = [0,1] dan B = [2,3] di R. Maka int(A × B) = (0,1) × (2,3), cl(A × B) = [0,1] × [2,3], dan batasnya adalah persegi panjang tertutup tersebut dikurangi persegi panjang terbuka (0,1) × (2,3). Latihan: tentukan interior, penutup, dan batas [−1,2] × [0,4] di R².</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku pada hasil kali dua ruang dengan topologi produk, berlandaskan metrik dasar Buku 01, dan tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menghubungkan operasi topologis pada tiap faktor dengan operasi yang sama pada ruang produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyamakan batas A × B dengan hasil kali batas A dan batas B, padahal sisi-sisi hasil kali juga dapat menjadi bagian batas.</p>
  </details>

  <details>
  <summary><h3>E. Contoh himpunan terbuka di R^2 yang bukan persegi panjang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan cakram terbuka untuk menunjukkan bahwa himpunan terbuka pada R² tidak selalu berupa satu persegi panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa suatu himpunan terbuka bukan persegi panjang dengan menguji sifat hasil kali faktor-faktornya.</p>

  <h4>Poin bahasan</h4>
  <p>Cakram terbuka di R² merupakan himpunan terbuka untuk metrik Euclid, tetapi bentuknya tidak harus berupa hasil kali dua himpunan terbuka di R. Keanggotaan dalam hasil kali mengharuskan setiap pasangan koordinat yang dipilih dari proyeksi faktor tetap berada dalam himpunan (Munkres, 2000; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakram terbuka satuan D = {(x,y) ∈ R²: x² + y² kurang dari 1} terbuka dalam metrik Euclid d_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika D = U × V, maka (x,0) ∈ D mengakibatkan x ∈ U dan 0 ∈ V; (0,y) ∈ D mengakibatkan 0 ∈ U dan y ∈ V; akibatnya (x,y) ∈ U × V setiap kali kedua titik tersebut berada di D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik (4/5, 0) dan (0, 4/5) berada di D karena jumlah kuadrat koordinatnya 16/25 kurang dari 1, tetapi (4/5, 4/5) tidak berada di D karena jumlah kuadrat koordinatnya 32/25 lebih dari 1. Latihan: gunakan titik (4/5,0) dan (0,4/5) untuk membuktikan bahwa cakram terbuka satuan bukan hasil kali dua himpunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini menggunakan metrik dasar Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperjelas bahwa kesimpulan subbab C adalah representasi sebagai gabungan persegi panjang, bukan kesamaan dengan satu persegi panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang umum ialah menyimpulkan bahwa karena D terbuka, D harus berbentuk U × V, padahal pengujian tiga titik di atas menolak bentuk tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Sifat Pemisahan Dasar dalam Ruang Metrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan konsekuensi metrik untuk memisahkan titik dan himpunan tertutup, lalu dua himpunan tertutup yang saling lepas. Pembahasan berakhir dengan fungsi kontinu eksplisit yang bernilai nol dan satu pada masing-masing himpunan.</p>

  <details>
  <summary><h3>A. Sifat Hausdorff: dua titik berbeda punya bola terbuka saling lepas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa cara memilih dua bola terbuka saling lepas di sekitar sembarang dua titik berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan jari-jari bola di sekitar dua titik berbeda yang menjamin kedua bola tidak beririsan.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang metrik, dua titik berbeda berjarak positif sehingga bola berjari-jari kurang dari setengah jarak antartitiknya saling lepas. Sifat ini memberikan aksioma Hausdorff bagi setiap ruang metrik (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik (X,d) dan x,y ∈ X dengan x ≠ y, sifat Hausdorff berarti terdapat r,s lebih dari 0 sehingga B_d(x,r) ∩ B_d(y,s) = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil δ = d(x,y), dengan δ lebih dari 0. (2) Tetapkan r = s = δ/3. (3) Maka B_d(x,r) ∩ B_d(y,s) = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan metrik biasa, untuk x = 1 dan y = 4, jaraknya 3; bola B(1,1) = (0,2) dan B(4,1) = (3,5) saling lepas. Latihan: Untuk x = 2 dan y = 8 di R, tentukan dua bola berjari-jari 1 yang memuat masing-masing titik dan saling lepas.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar dari Buku 01, tidak membahas kekompakan Buku 04, topologi umum Buku 09, ataupun teori himpunan dalam Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat Hausdorff ini menjadi kasus pemisahan paling dasar yang digunakan saat mempelajari aksioma pemisahan di Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih jumlah jari-jari sama dengan jarak antartitik tidak menjamin bola terbuka saling lepas karena keduanya dapat memiliki titik tengah sebagai titik bersama.</p>
  </details>

  <details>
  <summary><h3>B. Jarak dari titik ke himpunan tertutup d(x, F) lebih dari 0 bila x ∉ F</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa titik di luar himpunan tertutup tak kosong memiliki jarak positif ke himpunan tersebut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan keterbukaan komplemen F untuk memperoleh batas bawah positif bagi jarak titik x ke F.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk F tertutup dan x ∉ F, komplemen F terbuka sehingga terdapat bola berpusat di x yang tidak memotong F; akibatnya jarak x ke F positif. Fungsi jarak ke himpunan memenuhi |d(x,F) − d(y,F)| ≤ d(x,y), sehingga kontinu (Ó Searcóid, 2006; Carothers, 2000).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan tak kosong F ⊆ X, tetapkan d(x,F) = inf{d(x,z) : z ∈ F}; jika F tertutup dan x ∈ X\F, maka d(x,F) lebih dari 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Karena X\F terbuka, pilih r lebih dari 0 dengan B_d(x,r) ⊆ X\F. (2) Untuk setiap z ∈ F berlaku d(x,z) ≥ r. (3) Ambil infimum untuk memperoleh d(x,F) ≥ r lebih dari 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, F = [2,5] tertutup dan x = 0, sehingga d(0,F) = inf{d(0,z) : z ∈ [2,5]} = 2. Latihan: Untuk F = [4,7] dan x = 1 di R, hitung d(x,F).</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil ini menggunakan konsep metrik dari Buku 01, tidak mengandalkan kekompakan Buku 04, tidak menggeneralisasi ke semua ruang topologi Buku 09, dan tidak membahas fondasi teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Jarak positif pada subbab ini menjadi dasar konstruksi bola pemisah pada subbab C dan fungsi pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap infimum jarak selalu dicapai oleh suatu titik F adalah keliru, sebab himpunan tertutup tak harus kompak.</p>
  </details>

  <details>
  <summary><h3>C. Pemisahan titik dari himpunan tertutup oleh bola disjoin</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan jarak positif dari titik ke himpunan tertutup untuk membangun bola yang tidak beririsan dengannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan jari-jari positif bola berpusat di titik luar yang seluruhnya terpisah dari himpunan tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Jika F tertutup dan x tidak termasuk F, subbab B memberikan d(x,F) lebih dari 0. Bola berpusat di x dengan jari-jari d(x,F) saling lepas dengan F, sebab setiap titik bola berjarak dari x kurang dari d(x,F) (Sutherland, 2009; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi F ⊆ X tertutup dan x ∈ X\F, bola B_d(x,r) = {y ∈ X : d(x,y) kurang dari r} memisahkan x dari F bila r lebih dari 0 dan B_d(x,r) ∩ F = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Hitung ρ = d(x,F), dengan ρ lebih dari 0. (2) Pilih r = ρ/2. (3) Maka x ∈ B_d(x,r) dan B_d(x,r) ∩ F = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, F = [3,6] dan x = 0 memberikan d(0,F) = 3; bola B(0,3/2) = (−3/2,3/2) tidak memotong F. Latihan: Untuk F = [5,9] dan x = 1 di R, hitung d(x,F) lalu tuliskan bola berpusat di x dengan jari-jari setengah jarak tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan ini mengikuti metrik dasar Buku 01, bukan argumen kekompakan Buku 04 atau kerangka topologi umum Buku 09, dan tidak memerlukan teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi satu bola ini merupakan bentuk satu sisi dari pemisahan dua himpunan tertutup pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil jari-jari lebih besar daripada d(x,F) dapat membuat bola memotong F, sehingga pilihan r = d(x,F)/2 memberi margin yang pasti.</p>
  </details>

  <details>
  <summary><h3>D. Pemisahan dua himpunan tertutup disjoin via himpunan terbuka U dan V</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa dua himpunan tertutup tak kosong yang saling lepas dapat ditempatkan dalam dua himpunan terbuka yang juga saling lepas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membangun lingkungan terbuka disjoin bagi dua himpunan tertutup disjoin menggunakan fungsi jarak.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap ruang metrik bersifat normal: dua himpunan tertutup disjoin dapat dipisahkan oleh lingkungan terbuka disjoin. Fungsi jarak memungkinkan pemisahan itu dibangun tanpa mengasumsikan jarak minimum positif antara kedua himpunan (Munkres, 2000; Sutherland, 2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A,B ⊆ X tertutup, tak kosong, dan A ∩ B = ∅, pemisahan terbuka berarti terdapat U,V ⊆ X terbuka dengan A ⊆ U, B ⊆ V, dan U ∩ V = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Definisikan f(x) = d(x,A)/(d(x,A)+d(x,B)); penyebut positif untuk setiap x. (2) Ambil U = {x ∈ X : f(x) kurang dari 1/3} dan V = {x ∈ X : f(x) lebih dari 2/3}. (3) Kontinuitas f membuat U,V terbuka, serta A ⊆ U, B ⊆ V, dan U ∩ V = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, ambil A = {0} dan B = {2}; fungsi f(x) = |x|/(|x|+|x−2|) dengan U = {x : f(x) kurang dari 1/3} dan V = {x : f(x) lebih dari 2/3} menghasilkan U = (−2, 2/3) dan V = (4/3, 4), yang terbuka, saling lepas, serta memuat A dan B masing-masing. Latihan: Untuk A = {0} dan B = {4} di R, hitung f(1) dan tentukan apakah 1 ∈ U dengan U = {x : f(x) kurang dari 1/3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan ini memakai metrik dasar Buku 01 dan tidak memerlukan kekompakan Buku 04; pembahasan ruang normal secara umum berada di Buku 09, sedangkan Logika Buku 19-25 bukan cakupan bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Konstruksi U dan V memakai fungsi eksplisit yang dibahas sebagai objek utama pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak minimum antara A dan B harus positif adalah keliru, karena dua himpunan tertutup disjoin tak selalu berjarak minimum positif.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi kontinu Urysohn eksplisit f(x) = d(x, A) / (d(x, A) + d(x, B))</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memverifikasi kontinuitas dan nilai batas fungsi jarak yang memisahkan dua himpunan tertutup disjoin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa fungsi rasio jarak kontinu serta bernilai nol pada A dan satu pada B.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk A dan B tertutup, tak kosong, dan disjoin, penyebut d(x,A)+d(x,B) positif pada setiap x, sehingga rasio terdefinisi. Kontinuitas fungsi jarak dan aturan hasil bagi menunjukkan bahwa f kontinu, dengan f bernilai 0 pada A dan 1 pada B (Munkres, 2000; Ó Searcóid, 2006).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A,B ⊆ X tertutup, tak kosong, dan disjoin, definisikan f : X → [0,1] dengan f(x) = d(x,A)/(d(x,A)+d(x,B)); berlaku f(a) = 0 untuk setiap a ∈ A dan f(b) = 1 untuk setiap b ∈ B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika x ∈ A, maka d(x,A) = 0 dan d(x,B) lebih dari 0, sehingga f(x) = 0. (2) Jika x ∈ B, maka d(x,B) = 0 dan d(x,A) lebih dari 0, sehingga f(x) = 1. (3) Kedua fungsi jarak kontinu dan penyebut positif, maka f kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, ambil A = {0} dan B = {2}; untuk x = 1 diperoleh d(1,A) = 1, d(1,B) = 1, sehingga f(1) = 1/2, sedangkan f(0) = 0 dan f(2) = 1. Latihan: Untuk A = {0}, B = {6}, dan x = 2 di R, hitung f(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membangun fungsi pada ruang metrik sebagaimana Buku 01, tidak memakai kekompakan Buku 04, tidak membuktikan versi Urysohn bagi ruang topologi umum Buku 09, dan tidak membahas fondasi teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Ambang nilai fungsi pada subbab ini menghasilkan lingkungan terbuka disjoin yang digunakan dalam subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Rumus tidak terdefinisi bila penyebut nol; untuk A dan B tertutup serta disjoin, kedua jarak tidak mungkin sekaligus nol pada titik yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Jarak Antar Himpunan dan Pengantar Himpunan Kompak Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas jarak infimum antara dua himpunan, lingkungan terbuka, dan diameter, lalu mengaitkan sifat tertutup dengan kekompakan. Perhatian khusus diberikan pada fakta bahwa dua himpunan tertutup yang saling lepas belum tentu berjarak positif.</p>

  <details>
  <summary><h3>A. Definisi jarak d(A, B) = inf{d(a, b) : a ∈ A, b ∈ B}</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa jarak infimum antara dua himpunan tak kosong dalam ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jarak dua himpunan dan membedakan nilai infimum dari jarak yang benar-benar dicapai pasangan titik.</p>

  <h4>Poin bahasan</h4>
  <p>Jarak antara dua himpunan didefinisikan sebagai infimum semua jarak pasangan titiknya, sehingga nilainya tidak negatif tetapi tidak harus positif untuk himpunan yang saling lepas. Konsep infimum dan diameter dalam ruang metrik dibahas dalam Ó Searcóid (2006), Metric Spaces, serta Carothers (2000), Real Analysis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan tak kosong A dan B dalam ruang metrik (X, d), d(A, B) = inf{d(a, b) : a ∈ A, b ∈ B}; infimum diambil dalam bilangan real tak negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Bentuk himpunan jarak S = {d(a, b) : a ∈ A, b ∈ B}. (2) Tentukan batas bawah terbesar dari S. (3) Nilai batas bawah tersebut adalah d(A, B), dan belum tentu sama dengan d(a, b) untuk suatu pasangan a, b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = {0} dan B = {3, 5} di R dengan metrik biasa, jarak yang mungkin adalah 3 dan 5, sehingga d(A, B) = 3. Latihan: Tentukan d({2}, {−1, 6}) pada R dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini menggunakan metrik dasar dari Buku 01 dan belum mengembangkan teori kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Definisi ini menjadi alat untuk membahas lingkungan suatu himpunan pada Subbab C dan pemisahan himpunan dalam ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan d(A, B) positif hanya karena A dan B tidak beririsan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh dua himpunan tertutup disjoin di R^2 dengan d(A, B) = 0</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa ketertutupan dan saling lepas tidak menjamin jarak dua himpunan positif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan ketertutupan, ketakberirisan, dan jarak nol untuk contoh konkret di bidang Euclid.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam metrik Euclid, infimum jarak dapat bernilai nol walaupun tidak ada pasangan titik dari kedua himpunan yang berjarak nol. Perbedaan antara ketertutupan dan pemisahan berjarak positif sejalan dengan pembahasan ruang metrik dalam Sutherland (2009), Introduction to Metric and Topological Spaces, dan Ó Searcóid (2006), Metric Spaces.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil A = {(x, 0) : x ∈ R} dan B = {(n, 1/n) : n ∈ N, n ≥ 1} di R² dengan metrik Euclid; kedua himpunan disebut disjoin jika A ∩ B = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) A tertutup karena merupakan himpunan titik dengan koordinat kedua nol. (2) B tertutup karena setiap barisan titik B yang konvergen di R² harus memiliki indeks terbatas, sehingga limitnya tetap di B. (3) Untuk setiap n ≥ 1, d((n, 0), (n, 1/n)) = 1/n, maka d(A, B) = 0, sedangkan A ∩ B = ∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan A dan B seperti pada definisi, titik (n, 0) ∈ A dan (n, 1/n) ∈ B berjarak 1/n; nilai ini mendekati nol saat n membesar, sehingga d(A, B) = 0 tanpa ada titik bersama. Latihan: Hitung jarak titik (4, 0) dan (4, 1/4), lalu jelaskan hubungannya dengan d(A, B).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini memakai metrik dasar Buku 01 dan tidak menyamakan ketertutupan dengan kekompakan Buku 04, tidak membahas topologi umum Buku 09, serta tidak masuk ke teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini memperjelas definisi pada Subbab A dan memotivasi penggunaan lingkungan pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap dua himpunan tertutup yang saling lepas selalu memiliki jarak positif.</p>
  </details>

  <details>
  <summary><h3>C. Penutup-ε (epsilon-neighborhood) dari himpunan A sebagai himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa semua titik yang berjarak kurang dari ε dari suatu himpunan membentuk himpunan terbuka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan lingkungan ε suatu himpunan sebagai gabungan bola terbuka dan menggunakan fakta itu untuk membuktikan keterbukaannya.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ε positif, lingkungan ε suatu himpunan merupakan gabungan bola terbuka berpusat pada setiap titik himpunan tersebut, sehingga terbuka. Konstruksi bola dan himpunan terbuka dalam ruang metrik dibahas dalam Sutherland (2009), Introduction to Metric and Topological Spaces, dan Ó Searcóid (2006), Metric Spaces.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X dan ε lebih dari 0, penutup-ε atau lingkungan ε dari A adalah Nε(A) = {x ∈ X : d(x, A) kurang dari ε}, dengan d(x, A) = inf{d(x, a) : a ∈ A}; jika A kosong, tetapkan Nε(A) = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk A tak kosong, Nε(A) = ⋃{B(a, ε) : a ∈ A}. (2) Setiap B(a, ε) terbuka dalam ruang metrik. (3) Gabungan tersebut terbuka, maka Nε(A) terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R, jika A = {0, 2} dan ε = 1/2, maka Nε(A) = (−1/2, 1/2) ∪ (3/2, 5/2), yang terbuka. Latihan: Tentukan N1({−2, 1}) di R dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini bertumpu pada metrik dasar Buku 01, tidak mengembangkan kekompakan Buku 04 atau topologi umum Buku 09, dan tidak membahas teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Lingkungan ε menghubungkan jarak antarhimpunan pada Subbab A dengan konsep terbuka yang dipakai dalam bab-bab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai syarat d(x, A) ≤ ε, yang menghasilkan himpunan tertutup pada contoh tertentu, bukan definisi lingkungan terbuka ini.</p>
  </details>

  <details>
  <summary><h3>D. Diameter himpunan diam(A) dan kesamaan diam(cl(A)) = diam(A)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan diameter sebagai supremum jarak pasangan titik dan memeriksa pengaruh penutupan terhadap nilainya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung diameter himpunan terbatas dan menjelaskan mengapa penutupan tidak mengubah diameter.</p>

  <h4>Poin bahasan</h4>
  <p>Diameter suatu himpunan adalah supremum jarak antara sepasang titik di dalamnya, dan untuk himpunan tak kosong berlaku diam(cl(A)) = diam(A). Kesamaan ini mengikuti kekontinuan fungsi jarak pada ruang metrik, sejalan dengan pembahasan metrik dan diameter dalam Ó Searcóid (2006), Metric Spaces, serta Carothers (2000), Real Analysis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X tak kosong, diam(A) = sup{d(x, y) : x, y ∈ A}; diameter dapat bernilai tak hingga, dan diam(∅) ditetapkan 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Karena A ⊆ cl(A), diperoleh diam(A) ≤ diam(cl(A)). (2) Untuk u, v ∈ cl(A), pilih barisan (xn) dan (yn) di A yang masing-masing konvergen ke u dan v. (3) Kekontinuan jarak memberi d(u, v) = lim d(xn, yn) ≤ diam(A), sehingga diam(cl(A)) ≤ diam(A) dan kedua diameter sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = Q ∩ [0, 1] di R, cl(A) = [0, 1] dan diam(A) = 1 karena jarak dua bilangan rasional dalam interval itu dapat dibuat sedekat apa pun dengan 1; maka diam(cl(A)) = 1. Latihan: Hitung diam([−3, 2]) pada R dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai konsep metrik Buku 01 dan belum mencakup kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Kesamaan diameter ini membantu membandingkan ukuran himpunan sebelum dan sesudah penutupan dalam kajian ruang metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira penutupan selalu menambah diameter karena cl(A) dapat memuat titik yang tidak berada di A.</p>
  </details>

  <details>
  <summary><h3>E. Pengaitan batas sifat tertutup menuju bahasan kekompakan (Buku 04)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menempatkan ketertutupan sebagai salah satu sifat yang berperan dalam teorema kekompakan, tanpa menyamakannya dengan kekompakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan ketertutupan dari kekompakan dan menyebutkan peran ketertutupan dalam hasil tentang himpunan kompak.</p>

  <h4>Poin bahasan</h4>
  <p>Dalam ruang Hausdorff, setiap himpunan kompak tertutup, sedangkan himpunan tertutup belum tentu kompak; pada R^n, teorema Heine–Borel menyatakan bahwa himpunan kompak tepat ketika himpunan itu tertutup dan terbatas. Hubungan sifat tertutup dan kompak dibahas dalam Munkres (2000), Topology, 2nd ed., bagian tentang ruang kompak, serta Sutherland (2009), Introduction to Metric and Topological Spaces.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X disebut kompak lokal jika setiap titik x ∈ X memiliki lingkungan terbuka U yang memuat x dan penutup cl(U) kompak; definisi ini digunakan sebagai pengantar, sedangkan kekompakan dibahas lebih lanjut dalam Buku 04.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Di R^n, periksa apakah himpunan tertutup dan terbatas. (2) Gunakan teorema Heine–Borel untuk menyimpulkan kekompakan jika dan hanya jika kedua syarat terpenuhi. (3) Jangan menyimpulkan kekompakan dari ketertutupan saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan [0, 1] di R tertutup dan terbatas, sehingga kompak menurut Heine–Borel; sebaliknya, R tertutup di R tetapi tidak terbatas, sehingga tidak kompak. Latihan: Tentukan apakah [2, 5] kompak di R dan sebutkan alasan berdasarkan Heine–Borel.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai metrik dasar Buku 01 dan hanya mengantar kekompakan Buku 04, bukan mengembangkan topologi umum Buku 09 atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini menjadi jembatan dari sifat tertutup pada bab ini menuju pembahasan kekompakan dan kekompakan lokal dalam Buku 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan setiap himpunan tertutup dalam ruang metrik kompak, padahal R sendiri tertutup di R tetapi tidak kompak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Contoh Lanjutan pada Ruang Fungsi dan Barisan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keterbukaan, ketertutupan, dan kepadatan pada ruang fungsi serta ruang barisan dengan metrik yang berbeda. Contoh-contohnya juga membedakan akibat keterbatasan dalam dimensi hingga dan tak hingga.</p>

  <details>
  <summary><h3>A. Himpunan fungsi bernilai positif pada C([0,1]) dengan metrik sup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa keterbukaan himpunan fungsi kontinu yang bernilai positif ketat pada seluruh interval.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan keterbukaan himpunan tersebut menggunakan minimum fungsi kontinu dan metrik sup.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk f kontinu dan f(x) lebih dari 0 pada setiap x di [0,1], kekompakan interval menjamin bahwa f mencapai minimum positif, sehingga tersedia bola metrik sup di sekitar f yang seluruhnya tetap positif. Argumen ini menggunakan metrik ruang fungsi dan sifat nilai ekstrem fungsi kontinu sebagaimana dibahas dalam Munkres (2000, §20) dan Sutherland (2009, pembahasan ruang fungsi dengan metrik sup).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C([0,1]) adalah ruang fungsi kontinu bernilai real pada [0,1], dengan d∞(f,g) = sup{x∈[0,1]: |f(x)−g(x)|}; himpunan fungsi positif ketat adalah P = {f∈C([0,1]): f(x) lebih dari 0 untuk setiap x∈[0,1]}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil f∈P dan m = min{x∈[0,1]: f(x)}; maka m lebih dari 0. (2) Jika d∞(f,g) kurang dari m, maka g(x)≥f(x)−d∞(f,g) lebih dari 0 untuk setiap x. (3) Jadi B∞(f,m)⊆P dan P terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x)=2+x, minimum f adalah 2; setiap g dengan d∞(f,g) kurang dari 1 tetap positif pada [0,1]. Latihan: Tentukan radius bola terbuka terbesar berpusat pada f(x)=3−x yang seluruhnya berada dalam P.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ini memakai metrik dasar dari Buku 01 dan tidak membahas kekompakan sebagai pokok utama Buku 04, topologi umum Buku 09, ataupun teori himpunan pada Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjadi pembanding bagi subbab B, ketika norma L¹ tidak mengendalikan nilai fungsi pada setiap titik.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan semua fungsi yang bernilai tidak negatif termasuk P, padahal P mensyaratkan nilai yang lebih dari 0 di setiap titik.</p>
  </details>

  <details>
  <summary><h3>B. Kegagalan keterbukaan himpunan fungsi positif dalam metrik L^1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa kerucut fungsi kontinu taknegatif tidak terbuka jika ruang yang sama diberi metrik L¹.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membangun fungsi kontinu taknegatif dan perturbasi berjarak L¹ sekecil yang dikehendaki tetapi mengambil nilai negatif.</p>

  <h4>Poin bahasan</h4>
  <p>Pada C([0,1]) dengan metrik d₁(f,g)=∫₀¹|f−g|, perubahan besar pada interval yang cukup pendek dapat menghasilkan jarak L¹ kecil. Karena itu, fungsi konstan 1 tidak memiliki bola L¹ yang seluruhnya berada dalam kerucut fungsi taknegatif; perbedaan perilaku norma fungsi dibahas dalam Sutherland (2009, pembahasan metrik pada ruang fungsi) dan Ó Searcóid (2006, pembahasan ruang metrik fungsi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada C([0,1]), tetapkan d₁(f,g)=∫₀¹|f(x)−g(x)| dx dan K={f∈C([0,1]): f(x)≥0 untuk setiap x∈[0,1]}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Ambil ε lebih dari 0 dan pilih δ dengan 0 kurang dari δ≤1 serta 2δ kurang dari ε. (2) Tetapkan gδ(x)=1−2 max(1−x/δ,0); maka gδ(0)=−1 dan gδ(x)=1 untuk x≥δ. (3) d₁(1,gδ)=∫₀δ 2(1−x/δ) dx=δ kurang dari ε, tetapi gδ∉K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk δ=1/10, fungsi gδ(x)=1−2 max(1−10x,0) bernilai −1 di x=0 dan d₁(1,gδ)=1/10; jadi bola berjari-jari 1/5 berpusat pada fungsi konstan 1 memuat fungsi yang tidak berada dalam K. Latihan: Dengan δ=1/100, hitung d₁(1,gδ) dan tentukan apakah gδ berada dalam K.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan dua metrik pada ruang fungsi, bukan mengembangkan metrik dasar Buku 01, kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh ini melengkapi subbab A dengan memperlihatkan bahwa keterbukaan bergantung pada metrik yang dipakai.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap jarak L¹ kecil memaksa perbedaan nilai fungsi kecil di setiap titik.</p>
  </details>

  <details>
  <summary><h3>C. Bola satuan tertutup pada l^2 dan sifat himpunan koefisien terpotong</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa ketertutupan bola satuan l² serta kepadatan tetapi tidak ketertutupan barisan yang hanya memiliki sejumlah hingga koefisien tak nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membuktikan ketertutupan bola satuan melalui kontinuitas norma dan mengaproksimasi barisan l² dengan pemotongan koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>Norma pada l² adalah kontinu terhadap metrik yang diinduksinya, sehingga prabayangan interval tertutup [0,1] melalui norma merupakan himpunan tertutup. Barisan berdukungan hingga rapat di l² karena norma ekor menuju nol, tetapi bukan himpunan tertutup; sifat dasar ruang barisan dan ruang metrik ini sejalan dengan pembahasan ruang metrik dalam Ó Searcóid (2006) dan Sutherland (2009).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>l²={x=(xₙ): Σₙ₌₁∞|xₙ|² kurang dari ∞}, dengan ‖x‖₂=(Σₙ₌₁∞|xₙ|²)¹ᐟ²; bola satuan tertutup ialah B={x∈l²: ‖x‖₂≤1}, sedangkan c₀₀={x∈l²: xₙ=0 untuk semua n yang cukup besar}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Jika xᵏ∈B dan xᵏ→x dalam norma l², maka |‖x‖₂−‖xᵏ‖₂|≤‖x−xᵏ‖₂→0, sehingga ‖x‖₂≤1. (2) Untuk x∈l², definisikan P_Nx=(x₁,…,x_N,0,0,…). (3) ‖x−P_Nx‖₂²=Σₙ₌ₙ₊₁∞|xₙ|²→0, maka c₀₀ rapat di l².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk xₙ=2⁻ⁿ, berlaku ‖x‖₂²=Σₙ₌₁∞4⁻ⁿ=1/3; pemotongan setelah suku pertama memberi P₁x=(1/2,0,0,…), dengan ‖x−P₁x‖₂=1/√12. Latihan: Hitung ‖x−P₂x‖₂ untuk barisan x yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan metrik ruang barisan dari Buku 01 dan tidak mengembangkan kekompakan Buku 04, topologi umum Buku 09, ataupun teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil penutup cl(c₀₀) = l^p dari Bab 7F dengan menitikberatkan ketidaktertutupan c₀₀ dan struktur bola satuan tertutup di l^2. Kepadatan c₀₀ menjadi pembanding bagi subruang polinomial yang dibahas pada subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan c₀₀ tertutup hanya karena setiap pemotongan koordinatnya memiliki dukungan hingga.</p>
  </details>

  <details>
  <summary><h3>D. Subruang polinomial sebagai himpunan padat tak tertutup di C([0,1])</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan teorema aproksimasi polinomial untuk membuktikan kepadatan subruang polinomial dan menunjukkan bahwa subruang itu tidak tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan kepadatan subruang polinomial dari ketertutupannya dalam norma sup.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema aproksimasi Weierstrass menyatakan bahwa setiap fungsi kontinu pada [0,1] dapat diaproksimasi seragam oleh polinomial, sehingga polinomial rapat di C([0,1]). Karena terdapat fungsi kontinu yang bukan polinomial, subruang polinomial rapat tetapi tidak tertutup; hasil aproksimasi ini dibahas dalam Carothers (2000, pembahasan aproksimasi seragam) dan Sutherland (2009, pembahasan ruang fungsi).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam C([0,1]) dengan norma ‖f‖∞=sup{x∈[0,1]: |f(x)|}, tetapkan Π={p: p adalah polinomial real terbatas pada [0,1]}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Teorema Weierstrass memberi, untuk setiap f∈C([0,1]) dan ε lebih dari 0, suatu p∈Π dengan ‖f−p‖∞ kurang dari ε. (2) Maka penutupan Π sama dengan C([0,1]). (3) Fungsi f(x)=|x−1/2| kontinu tetapi bukan polinomial, sehingga Π≠C([0,1]) dan Π tidak tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x)=|x−1/2| memiliki sudut di x=1/2, sehingga bukan polinomial; teorema Weierstrass tetap menjamin polinomial p yang memenuhi ‖f−p‖∞ kurang dari 1/100. Latihan: Nyatakan apakah himpunan polinomial berderajat paling banyak 2 tertutup dalam norma sup pada C([0,1]).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berfokus pada kepadatan dalam ruang metrik, bukan metrik dasar Buku 01, kekompakan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan hasil penutup polinomial cl(P) = C([0,1]) dari Bab 7F dengan menitikberatkan bukti ketidaktertutupannya di C([0,1]). Contoh ini mengembangkan gagasan aproksimasi yang juga muncul pada pemotongan barisan di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan kepadatan dengan ketertutupan, padahal Π rapat dan tidak tertutup di C([0,1]).</p>
  </details>

  <details>
  <summary><h3>E. Kontras sifat tertutup himpunan terbatas di dimensi hingga vs tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini meluruskan pernyataan tentang himpunan terbatas dan membandingkan kekompakan himpunan tertutup terbatas pada dimensi hingga dengan bola satuan di l².</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan ketertutupan, keterbatasan, dan kekompakan serta menguji klaimnya dengan contoh pada R dan l².</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan saja tidak menjamin ketertutupan, baik dalam dimensi hingga maupun tak hingga; misalnya interval terbuka terbatas pada R tidak tertutup. Perbedaan yang benar adalah bahwa di ruang bernorma berdimensi hingga, setiap himpunan tertutup dan terbatas kompak, sedangkan bola satuan tertutup l² tidak kompak; fakta ruang metrik dan kekompakan ini dibahas dalam Munkres (2000, §28) dan Sutherland (2009, pembahasan kekompakan ruang metrik).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan A dalam ruang metrik (X,d) terbatas jika terdapat x₀∈X dan R≥0 sehingga d(x,x₀)≤R untuk semua x∈A; A tertutup jika setiap barisan di A yang konvergen di X memiliki limit di A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) A=(0,1)⊆R terbatas tetapi tidak tertutup karena 1/n∈A dan 1/n→0∉A. (2) Di Rⁿ, himpunan tertutup dan terbatas adalah kompak. (3) Di l², bola satuan tertutup B memuat eₙ=(0,…,0,1,0,…), tetapi d(eₙ,eₘ)=√2 untuk n≠m, sehingga B tidak kompak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam R, [0,1] tertutup dan terbatas serta kompak, sedangkan (0,1) terbatas tetapi tidak tertutup; dalam l², barisan vektor satuan eₙ berada dalam bola satuan tertutup dan jarak dua anggota berbeda selalu √2. Latihan: Apakah himpunan {eₙ: n≥1} tertutup dan terbatas di l²?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai konsep metrik Buku 01 dan membatasi kekompakan pada kontras ruang bernorma berdimensi hingga dan tak hingga, tanpa mengembangkan Buku 04, topologi umum Buku 09, atau teori himpunan Logika Buku 19-25.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh eₙ menghubungkan bola satuan tak kompak ini dengan struktur koordinat ruang l² pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan setiap himpunan terbatas tertutup, atau mengira teorema Heine–Borel berlaku bagi bola satuan l².</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Strategi Pembuktian dan Sintesis Soal Olimpiade/Analisis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan strategi pembuktian untuk himpunan terbuka dan tertutup di ruang metrik, termasuk penggunaan bola, barisan, komplemen, dan operator interior serta penutup. Pembahasan juga menandai batas ketika metode metrik mulai berganti menjadi bahasa topologi umum.</p>

  <details>
  <summary><h3>A. Peta keputusan memilih metode bola terbuka, barisan, atau komplemen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memetakan pilihan metode pembuktian berdasarkan bentuk klaim tentang keterbukaan, ketertutupan, atau penutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih kriteria bola, barisan, atau komplemen yang sesuai untuk membuktikan sifat suatu himpunan.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk membuktikan A terbuka, gunakan bola terbuka yang seluruhnya termuat di A pada setiap titik A; untuk membuktikan A tertutup di ruang metrik, dapat digunakan kriteria bahwa setiap barisan di A yang konvergen di X memiliki limit di A. Karakterisasi himpunan tertutup melalui titik limit dan pembahasan topologi metrik terdapat pada Munkres (2000, §§17 dan 20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik (X,d), bola terbuka B(a,r) adalah himpunan {x ∈ X : d(x,a) kurang dari r}, dengan r lebih dari 0; A terbuka bila untuk setiap a ∈ A terdapat r lebih dari 0 sehingga B(a,r) ⊆ A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk keterbukaan, tetapkan a ∈ A dan cari r lebih dari 0 dengan B(a,r) ⊆ A. (2) Untuk ketertutupan, uji apakah setiap barisan (aₙ) di A yang konvergen ke x ∈ X memenuhi x ∈ A. (3) Jika komplemen lebih mudah diperiksa, buktikan X∖A terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R dengan metrik biasa, A = [0,1] bukan terbuka karena untuk a = 0 setiap bola B(0,r) memuat titik negatif, tetapi A tertutup karena komplemennya terbuka. Latihan: Tentukan apakah [2,5) terbuka, tertutup, keduanya, atau bukan keduanya di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Bab ini memakai perangkat Buku 01 untuk ruang metrik, tidak membahas kekompakan Buku 04 atau teori topologi umum Buku 09, sedangkan Logika Buku 19-25 berfokus pada teori himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Pemilihan kriteria ini menjadi dasar pembuktian operator interior dan penutup pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap bahwa kegagalan menemukan satu bola yang sesuai sudah membuktikan ketertutupan, padahal yang diuji adalah kriteria ketertutupan.</p>
  </details>

  <details>
  <summary><h3>B. Pola pembuktian inklusi ganda A = B untuk operator interior dan penutup</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa pola dua inklusi untuk membuktikan kesamaan himpunan hasil operator interior atau penutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan kesamaan dua himpunan dengan memisahkan argumen inklusi pada setiap arah.</p>

  <h4>Poin bahasan</h4>
  <p>Interior int(A) adalah himpunan terbuka terbesar yang termuat di A, sedangkan penutup cl(A) adalah himpunan tertutup terkecil yang memuat A. Sifat himpunan terbuka dan tertutup yang mendasari operator tersebut dibahas dalam Munkres (2000, §§17 dan 20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X, int(A) = {x ∈ X : terdapat r lebih dari 0 dengan B(x,r) ⊆ A}; cl(A) = {x ∈ X : untuk setiap r lebih dari 0, B(x,r) ∩ A ≠ ∅}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Untuk membuktikan int(A) = U, buktikan int(A) ⊆ U dan U ⊆ int(A). (2) Untuk membuktikan cl(A) = F, buktikan cl(A) ⊆ F dan F ⊆ cl(A). (3) Pada inklusi kedua untuk interior, tunjukkan bahwa setiap titik U memiliki bola yang termuat di A; untuk penutup, gunakan kriteria setiap bola beririsan dengan A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = (0,1] di R, int(A) = (0,1) dan cl(A) = [0,1]: setiap x di (0,1) memiliki bola kecil di A, sedangkan setiap bola berpusat di 0 atau 1 beririsan dengan A. Latihan: Tentukan int(A) dan cl(A) untuk A = {1,2,3} di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tetap pada operator dalam ruang metrik Buku 01, bukan kekompakan Buku 04 atau topologi umum Buku 09, dan Logika Buku 19-25 menangani teori himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Pola dua inklusi ini menghubungkan definisi lokal pada subbab A dengan kuantor yang dibahas pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membuktikan hanya satu inklusi lalu menyimpulkan kesamaan int(A) atau cl(A) dengan himpunan yang dituju.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan klasik: menukar urutan kuantor untuk-setiap dan terdapat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa urutan kuantor dalam kriteria keterbukaan, penutup, dan konvergensi barisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan pernyataan yang memakai satu radius untuk semua titik dari pernyataan yang mengizinkan radius bergantung pada titik.</p>

  <h4>Poin bahasan</h4>
  <p>Keterbukaan menyatakan bahwa untuk setiap titik di A terdapat radius positif yang dapat bergantung pada titik tersebut. Kriteria penutup memakai syarat bahwa untuk setiap radius positif terdapat titik A di dalam bola, sesuai karakterisasi penutup dalam Munkres (2000, §17).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol ∀ berarti untuk setiap dan ∃ berarti terdapat; urutan ∀x ∈ A ∃r lebih dari 0 menyatakan radius dapat bergantung pada x, sedangkan ∃r lebih dari 0 ∀x ∈ A menyatakan satu radius berlaku bagi semua x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Keterbukaan: ∀x ∈ A ∃r lebih dari 0 sehingga B(x,r) ⊆ A. (2) Keanggotaan x dalam cl(A): ∀r lebih dari 0, B(x,r) ∩ A ≠ ∅. (3) Konvergensi aₙ ke x: ∀ε lebih dari 0 ∃N sehingga untuk setiap n ≥ N, d(aₙ,x) kurang dari ε.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = (0,1) di R, setiap x ∈ A memiliki radius r = min(x,1−x)/2 yang memenuhi B(x,r) ⊆ A, tetapi tidak ada satu radius positif yang bekerja untuk semua titik A. Latihan: Periksa apakah 0 ∈ cl((0,1)) menggunakan radius ε = 1/10 dan ε = 1/100.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan kuantor diterapkan pada definisi ruang metrik Buku 01; kekompakan Buku 04, topologi umum Buku 09, dan teori himpunan Logika Buku 19-25 berada di luar cakupan pembahasan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Pemeriksaan kuantor ini melengkapi pembuktian inklusi ganda pada subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengganti ∀x ∃r dengan ∃r ∀x dan tanpa alasan menganggap kedua pernyataan itu setara.</p>
  </details>

  <details>
  <summary><h3>D. Daftar cek batas cakupan menuju ruang topologi umum (Buku 09)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa bagian argumen yang bergantung pada metrik sebelum konsepnya dipindahkan ke ruang topologi umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi langkah pembuktian yang memakai jarak dan merumuskan batas penggunaannya di luar ruang metrik.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi bola dan konvergensi melalui jarak memerlukan fungsi metrik, sedangkan topologi umum merumuskan keterbukaan melalui suatu koleksi himpunan terbuka. Munkres (2000, §§12 dan 20) membedakan pembahasan ruang topologi dari topologi yang diinduksi oleh metrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi pada X adalah koleksi τ ⊆ P(X) yang memuat ∅ dan X, tertutup terhadap gabungan sebarang, serta tertutup terhadap irisan berhingga; unsur τ disebut himpunan terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) Tandai setiap penggunaan d(x,y), B(x,r), atau limit barisan. (2) Periksa apakah kesimpulan hanya memakai aksioma topologi atau memerlukan konstruksi metrik. (3) Untuk berpindah ke Buku 09, ganti argumen berbasis bola dengan argumen yang langsung memakai koleksi τ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan topologi biasa, U = (−1,2) terbuka karena setiap x ∈ U memiliki radius r = min(x+1,2−x)/2 yang positif dan B(x,r) ⊆ U. Latihan: Periksa keterbukaan {0,1} di R dengan metrik biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang metrik dasar termasuk Buku 01, kekompakan termasuk Buku 04, dan penggantian metrik oleh aksioma topologi termasuk Buku 09; Logika Buku 19-25 membahas teori himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Daftar cek ini menyiapkan pembaca untuk membedakan hasil yang khusus pada metrik dari hasil topologis pada Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan bola terbuka dalam pembuktian ruang topologi yang belum diberi metrik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan hubungan sifat terbuka, tertutup, batas, dan pemisahan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum hubungan interior, penutup, batas, dan pemisahan dua himpunan dalam ruang metrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan titik interior, titik penutup, titik batas, dan keterpisahan melalui lingkungan terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Batas suatu himpunan dapat dinyatakan sebagai irisan penutup himpunan itu dengan penutup komplemennya; titik batas memiliki setiap bola yang beririsan dengan himpunan dan komplemennya. Pemisahan oleh himpunan terbuka berkaitan dengan konsep ketertutupan dan titik limit yang dibahas dalam Munkres (2000, §§17 dan 20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ X, ∂A = cl(A) ∩ cl(X∖A); titik x berada di ∂A tepat ketika setiap r lebih dari 0 memenuhi B(x,r) ∩ A ≠ ∅ dan B(x,r) ∩ (X∖A) ≠ ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(1) x ∈ int(A) berarti terdapat r lebih dari 0 dengan B(x,r) ⊆ A. (2) x ∈ cl(A) berarti setiap r lebih dari 0 memberi B(x,r) ∩ A ≠ ∅. (3) x ∈ ∂A berarti setiap bola berpusat di x beririsan dengan A dan X∖A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = (0,1) di R, int(A) = (0,1), cl(A) = [0,1], dan ∂A = {0,1}; setiap lingkungan 0 maupun 1 beririsan dengan A dan komplemennya. Latihan: Tentukan int(A), cl(A), dan ∂A untuk A = [2,4] di R.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan ini memakai metrik dasar Buku 01, bukan teori kekompakan Buku 04 atau seluruh pemisahan dalam topologi umum Buku 09; Logika Buku 19-25 membahas teori himpunan.</p>

  <h4>Keterkaitan</h4>
  <p>Ringkasan ini menyatukan kriteria bola pada subbab A, operator pada subbab B, dan ketelitian kuantor pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengira setiap titik penutup adalah titik batas, padahal titik interior juga termasuk cl(A) tetapi bukan anggota ∂A.</p>
  </details>

</details>
