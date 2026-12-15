<h1>Deret Pangkat dan Radius Konvergensi</h1>

<p><strong>Catatan:</strong> Batas: deret pangkat beserta radius dan interval konvergensi, operasi penjumlahan dan perkalian, turunan dan integrasi suku demi suku, fungsi geometri sebagai deret, substitusi linear, keunikan koefisien, dan titik singular sebagai batas radius; barisan dan deret beserta ujinya dibangun pada Buku 29 dan Buku 30, deret Taylor beserta sisa dan batas galatnya menjadi milik Buku 32, aproksimasi numerik menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39.</p>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memperluas deret bilangan menjadi deret fungsi berpangkatan. Rangkaiannya meliputi bentuk dan notasi deret pangkat, radius lewat uji rasio dan uji akar, interval beserta perilaku titik ujung, sifat dan operasi penjumlahan, perkalian deret, turunan dan integrasi suku demi suku, fungsi geometri sebagai sumber deret, substitusi linear, keunikan penulisan, titik singular sebagai batas radius, latihan radius dan interval, latihan operasi, kesalahan umum, peta keputusan, tinjauan terpadu, jembatan ke deret Taylor, dua bab aplikasi, latihan lintas topik, studi kasus, serta perbandingan deret pangkat dengan deret umum.</p>

<details>
<summary><h2>Bab 1: Pengantar Deret Pangkat: Bentuk dan Notasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini hanya menetapkan bentuk dan notasi. Penentuan radius serta operasi deret pangkat dibahas pada Bab 2 sampai Bab 8.</p>

  <details>
  <summary><h3>A. Bentuk baku deret pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret pangkat dan menentukan pusat serta koefisiennya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pusat a dalam memahami bentuk baku deret pangkat</li>
    <li>Penentuan serta penerapan Koefisien c_k secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pangkat (x − a)^k dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat berbentuk ∑ c_k (x − a)^k dengan a sebagai pusat dan c_k sebagai koefisien. Seluruh sifatnya bergantung pada kedua unsur itu, bukan hanya pada bentuk pangkatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada bentuk baku deret pangkat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis suku umumnya, pisahkan bagian (x − a) dari koefisien, lalu tentukan a dan c_k. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x − 2)^k/3^k memiliki pusat a = 2 dan koefisien c_k = 1/3^k. Latihan: tentukan a dan c_k untuk ∑ k (x + 1)^k. Kunci: pusat a = −1 (karena x + 1 = x − (−1)) dan koefisien c_k = k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret dengan dua variabel; hanya satu variabel real yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret fungsi Buku 30 Bab 18 dan menjadi dasar seluruh Buku 31. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, bentuk ∑ c_n (x − a)^n dan notasi pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pusat selalu nol sehingga bentuk (x − a) diabaikan.</p>

  </details>

  <details>
  <summary><h3>B. Deret pangkat dengan pusat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret pangkat yang pusatnya di nol sebagai kasus khusus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk ∑ c_k x^k dalam memahami deret pangkat dengan pusat nol</li>
    <li>Penentuan serta penerapan Pusat di nol secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kemudahan perhitungan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila pusatnya nol, deret pangkat menjadi ∑ c_k x^k. Bentuk ini paling sering dipakai karena perhitungannya paling sederhana, dan deret dengan pusat lain dapat digeser ke bentuk ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada deret pangkat dengan pusat nol: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuknya, tetapkan bahwa a = 0, lalu kerjakan perhitungan pada bentuk paling sederhana itu. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k! adalah deret pangkat berpusat di nol. Latihan: tentukan pusat dan koefisien ∑ 2^k x^k. Kunci: pusat a = 0 dan koefisien c_k = 2^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret dengan pusat tak hingga; pusat selalu bilangan real berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bentuk pilihan pada latihan Bab 11. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh deret pangkat tergeser.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser deret ke pusat nol tanpa menyesuaikan koefisiennya.</p>

  </details>

  <details>
  <summary><h3>C. Nilai di pusat dan konvensi 0 pangkat 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa deret pangkat selalu konvergen di pusatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Suku saat x = a dalam memahami nilai di pusat dan konvensi 0 pangkat 0</li>
    <li>Penentuan serta penerapan Konvensi 0^0 = 1 secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesimpulan konvergensi dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di x = a seluruh suku dengan k ≥ 1 menjadi nol, sedangkan suku k = 0 bernilai c_0 karena 0^0 diambil sebagai 1. Akibatnya deret selalu konvergen di pusatnya dengan jumlah c_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada nilai di pusat dan konvensi 0 pangkat 0: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: substitusikan x = a, hitung tiap suku, gunakan konvensi untuk suku pertama, lalu simpulkan jumlahnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x − 3)^k/2^k di x = 3 memberi suku pertama 1 dan suku lain nol sehingga jumlahnya 1. Latihan: tentukan jumlah di pusat untuk ∑ k (x + 2)^k. Kunci: pada x = −2 seluruh suku berfaktor (x + 2)^k untuk k ≥ 1 bernilai 0, dan suku k = 0 bernilai 0·1 = 0, sehingga jumlahnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai konvensi 0^0 = 1 tanpa membahas perdebatan notasi; konvensi ini baku pada deret pangkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan daerah kekonvergenan tidak pernah kosong. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret pangkat divergen di pusatnya karena suku pertamanya tampak tak tentu.</p>

  </details>

  <details>
  <summary><h3>D. Kaitan dengan deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memandang deret geometri sebagai deret pangkat dengan koefisien konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien c_k = 1 dalam memahami kaitan dengan deret geometri</li>
    <li>Penentuan serta penerapan Rasio x secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Batas |x| &lt; 1 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret geometri ∑ x^k adalah deret pangkat paling sederhana, dengan semua koefisien sama dengan 1. Daerah kekonvergenannya |x| &lt; 1 menjadi acuan bagi deret pangkat lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kaitan dengan deret geometri: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: bandingkan suku umumnya dengan c_k x^k, tentukan koefisiennya, lalu tentukan daerahnya dengan uji rasio. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x/2)^k sama dengan deret geometri dengan rasio x/2 sehingga konvergen untuk |x| &lt; 2. Latihan: tentukan daerah kekonvergenan ∑ (3x)^k. Kunci: rasio r = 3x sehingga deret konvergen bila |3x| &lt; 1 atau |x| &lt; 1/3, dan jumlahnya 1/(1 − 3x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang rumus jumlah geometri; rumus itu sudah dibahas pada Buku 30 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menyiapkan fungsi geometri sebagai deret pangkat pada Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret pangkat dan pusatnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas |x| &lt; 1 pada deret yang rasionya bukan x.</p>

  </details>

  <details>
  <summary><h3>E. Deret pangkat tergeser dan penulisan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret pangkat dengan indeks awal selain nol tanpa mengubah isinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Indeks awal k = 0 atau k = 1 dalam memahami deret pangkat tergeser dan penulisan indeks</li>
    <li>Penentuan serta penerapan Penyesuaian pangkat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesetaraan bentuk dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks awal deret pangkat boleh dimulai dari bilangan lain asalkan koefisien dan pangkatnya disesuaikan. Pergeseran indeks tidak mengubah himpunan suku, hanya penulisannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada deret pangkat tergeser dan penulisan indeks: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan suku pertama yang diinginkan, geser indeksnya, sesuaikan koefisien dan pangkat, lalu periksa dua suku pertama hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k=1 x^k/k sama dengan ∑ dari k=0 x^{k+1}/(k+1). Latihan: tulis ∑ dari k=2 x^k dalam bentuk indeks mulai nol. Kunci: misalkan j = k − 2 sehingga k = j + 2; saat k = 2 maka j = 0, diperoleh ∑_{j=0}^∞ x^{j+2} (atau ∑_{k=0}^∞ x^{k+2}).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pergeseran ganda; cukup satu pergeseran per langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan penting pada operasi deret Bab 4 dan Bab 6. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, bentuk ∑ c_n (x − a)^n dan notasi pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser indeks tanpa menyesuaikan pangkat sehingga sukunya bergeser.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Radius Konvergensi melalui Uji Rasio dan Akar</h2></summary>

<p><strong>Catatan:</strong> Radius hanya menyatakan lebar daerah tanpa memutuskan perilaku di titik ujung. Titik ujung diperiksa terpisah pada Bab 3.</p>

  <details>
  <summary><h3>A. Definisi radius konvergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan arti radius konvergensi dan hubungannya dengan daerah kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bilangan R dalam memahami definisi radius konvergensi</li>
    <li>Penentuan serta penerapan Konvergen untuk |x − a| &lt; R secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Divergen untuk |x − a| &gt; R dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap deret pangkat memiliki radius konvergensi R dengan 0 ≤ R ≤ ∞. Di dalam radius deret konvergen mutlak, di luar radius deret divergen, dan di titik |x − a| = R perilakunya belum ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada definisi radius konvergensi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan R, tulis daerah dalam bentuk |x − a| &lt; R, lalu tandai bahwa titik ujung masih perlu diperiksa. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k memiliki R = 1 sehingga konvergen di |x| &lt; 1. Latihan: tentukan R untuk ∑ x^k/k². Kunci: pada deret pangkat ∑ x^k/k² diperoleh R = 1 sehingga deret konvergen mutlak pada selang terbuka |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret pangkat dengan R = 0 secara rinci; kasus itu hanya disebut sebagai kemungkinan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan bentuk deret pangkat Bab 1 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, penentuan radius dengan uji rasio.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap radius sudah menentukan perilaku di titik ujungnya.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan radius dengan uji rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius konvergensi lewat nisbah koefisien berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Nisbah |c_{k+1}/c_k| dalam memahami menentukan radius dengan uji rasio</li>
    <li>Penentuan serta penerapan Rumus R = 1/L secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Nisbah yang memuat x dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji rasio pada suku mutlak menghasilkan L |x − a|, dengan L = limit |c_{k+1}/c_k|. Deret konvergen bila |x − a| &lt; 1/L sehingga R = 1/L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menentukan radius dengan uji rasio: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: susun nisbah koefisiennya, hitung limitnya, ambil kebalikannya sebagai R, lalu tulis daerahnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ x^k/k diperoleh L = 1 sehingga R = 1. Latihan: tentukan R untuk ∑ x^k/k². Kunci: dengan uji rasio, lim |x^{k+1}/(k+1)² · k²/x^k| = |x|·lim (k/(k+1))² = |x| &lt; 1, sehingga R = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji rasio langsung pada suku yang memuat x; nisbah dihitung pada koefisiennya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi prosedur baku pada latihan Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 radius konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil R sama dengan L sehingga nilainya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan radius dengan uji akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius konvergensi lewat akar ke-k koefisien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Akar ke-k dari |c_k| dalam memahami menentukan radius dengan uji akar</li>
    <li>Penentuan serta penerapan Rumus R = 1/L secara konsisten pada perhitungan</li>
    <li>Kegunaan pada koefisien berpangkatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji akar memberi L = limit akar ke-k dari |c_k| sehingga R = 1/L. Cara ini lebih mudah bila koefisiennya berbentuk pangkat ke-k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menentukan radius dengan uji akar: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: ambil akar ke-k koefisiennya, sederhanakan, hitung limitnya, lalu ambil kebalikannya sebagai R. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ (2^k) x^k diperoleh akar ke-k 2 sehingga R = 1/2. Latihan: tentukan R untuk ∑ (k/(k+1))^k x^k. Kunci: dengan uji akar, lim (|(k/(k+1))^k x^k|)^{1/k} = |x|·lim k/(k+1) = |x| &lt; 1, sehingga R = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji akar pada deret yang koefisiennya berfaktorial; uji rasio lebih mudah di sana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alternatif yang setara. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 radius dan interval konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar ke-k dari seluruh suku termasuk faktor x.</p>

  </details>

  <details>
  <summary><h3>D. Radius tak hingga dan radius nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret pangkat dengan radius tak hingga maupun radius nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien berfaktorial dalam memahami radius tak hingga dan radius nol</li>
    <li>Penentuan serta penerapan Radius tak hingga secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius nol dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius tak hingga muncul bila koefisiennya menurun sangat cepat, misalnya berfaktorial. Radius nol muncul bila koefisiennya tumbuh lebih cepat daripada pangkat mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada radius tak hingga dan radius nol: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung L, periksa nilainya, lalu simpulkan R = ∞ bila L = 0 dan R = 0 bila L = ∞. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k! memiliki R = ∞, sedangkan ∑ k! x^k memiliki R = 0. Latihan: tentukan R untuk ∑ (k!)² x^k. Kunci: uji rasio memberi lim ((k+1)!)²/(k!)² · |x| = lim (k+1)² |x| = ∞ untuk setiap x ≠ 0, sehingga R = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret pangkat dengan radius yang bergantung pada titik; radius selalu bilangan tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C dan menjadi kasus batas pada latihan Bab 11. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh radius dari uji akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut R = 0 sebagai deret yang tidak terdefinisi padahal deretnya tetap konvergen di pusat.</p>

  </details>

  <details>
  <summary><h3>E. Kesetaraan uji rasio dan uji akar pada deret pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji yang lebih hemat dan menyadari kesetaraan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Hasil yang sama dalam memahami kesetaraan uji rasio dan uji akar pada deret pangkat</li>
    <li>Penentuan serta penerapan Kemudahan hitung secara konsisten pada perhitungan</li>
    <li>Pilihan berdasarkan bentuk koefisien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret pangkat, kedua uji memberi radius yang sama bila keduanya berhasil. Pilihan di antara keduanya semata soal kemudahan perhitungan koefisiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kesetaraan uji rasio dan uji akar pada deret pangkat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa bentuk koefisiennya, pilih uji yang lebih sederhana, lalu hitung R dan periksa hasilnya pada satu contoh. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/3^k lebih mudah dengan uji akar, sedangkan ∑ x^k/k! lebih mudah dengan uji rasio. Latihan: pilih uji untuk ∑ (k²) x^k. Kunci: kedua uji sama mudahnya; uji rasio memberi lim ((k+1)²/k²)|x| = |x| dan uji akar memberi lim (k^{2/k})|x| = |x|, keduanya menghasilkan R = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemakaian kedua uji pada satu deret; pemilihan satu uji dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menyambung ke pemeriksaan titik ujung Bab 3. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, penentuan radius dengan uji rasio.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji akar pada koefisien berfaktorial sehingga perhitungannya menjadi rumit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Interval Konvergensi dan Perilaku di Titik Ujung</h2></summary>

<p><strong>Catatan:</strong> Pemeriksaan titik ujung tidak memakai uji rasio atau uji akar karena keduanya memberi L = 1 di sana. Titik ujung harus diperiksa dengan uji deret bilangan.</p>

  <details>
  <summary><h3>A. Dari radius ke interval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah radius konvergensi menjadi interval kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk |x − a| &lt; R dalam memahami dari radius ke interval</li>
    <li>Penentuan serta penerapan Dua titik ujung secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Penulisan selang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius R memberi selang terbuka (a − R, a + R). Interval kekonvergenan adalah selang itu ditambah titik ujung yang lolos pemeriksaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada dari radius ke interval: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis selang terbuka dari radius, tandai kedua titik ujungnya, lalu periksa keduanya satu per satu. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = 3 dengan pusat a = 1 memberi selang terbuka (−2, 4). Latihan: tulis selang terbuka untuk R = 0,5 dan a = −1. Kunci: selang terbuka adalah (a − R, a + R) = (−1 − 0,5, −1 + 0,5) = (−1,5, −0,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi selang campuran sebelum pemeriksaan selesai; urutan ini penting.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan radius Bab 2 dan menjadi langkah pertama bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 interval konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan interval tertutup hanya karena deretnya konvergen di dalam radius.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan titik ujung kiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa titik ujung kiri dengan uji deret bilangan yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi x = a − R dalam memahami pemeriksaan titik ujung kiri</li>
    <li>Penentuan serta penerapan Deret bilangan yang muncul secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Uji yang dipakai dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik ujung kiri, deret pangkat berubah menjadi deret bilangan yang sering berbentuk deret p atau deret berganti tanda. Uji dari Buku 30 dipakai untuk menetapkannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada pemeriksaan titik ujung kiri: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: substitusikan x = a − R, sederhanakan suku umumnya, pilih uji yang sesuai, lalu simpulkan. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k di x = −1 menjadi deret harmonik berganti tanda yang konvergen. Latihan: periksa titik ujung kiri ∑ x^k/k². Kunci: di x = −1 deret menjadi ∑ (−1)^k/k² yang konvergen mutlak karena ∑ 1/k² adalah deret-p dengan p = 2 &gt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji rasio di titik ujung; uji itu memberi hasil tidak tegas di sana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah kedua bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, pemeriksaan titik ujung dan contoh interval.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik ujung ikut konvergen hanya karena deretnya konvergen mutlak di dalam.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan titik ujung kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa titik ujung kanan dan membandingkan hasilnya dengan ujung kiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi x = a + R dalam memahami pemeriksaan titik ujung kanan</li>
    <li>Penentuan serta penerapan Deret positif atau berganti secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesimpulan berbeda dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik ujung kanan, deretnya sering menjadi deret positif yang lebih mudah diuji. Kedua titik ujung dapat memberi kesimpulan berbeda, sehingga pemeriksaannya tidak boleh disamakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada pemeriksaan titik ujung kanan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: substitusikan x = a + R, sederhanakan, pilih uji, lalu simpulkan hasilnya secara terpisah. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k di x = 1 menjadi deret harmonik yang divergen. Latihan: periksa titik ujung kanan ∑ x^k/k². Kunci: di x = 1 deret menjadi ∑ 1/k² yang konvergen sebagai deret-p dengan p = 2 &gt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji perbandingan batas di titik ujung bila uji sederhana sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menegaskan perlunya pemeriksaan terpisah. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh dua titik ujung yang berbeda perilakunya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan hasil kedua titik ujung karena bentuk deretnya tampak serupa.</p>

  </details>

  <details>
  <summary><h3>D. Empat bentuk interval yang mungkin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali empat bentuk interval kekonvergenan yang dapat muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Interval terbuka dalam memahami empat bentuk interval yang mungkin</li>
    <li>Penentuan serta penerapan Interval tertutup secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Interval setengah terbuka dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval kekonvergenan dapat berbentuk terbuka, tertutup, atau setengah terbuka di kiri maupun di kanan. Keempat bentuk itu menunjukkan pentingnya pemeriksaan titik ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada empat bentuk interval yang mungkin: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa kedua titik ujung secara terpisah, catat hasilnya, lalu susun notasi selang yang sesuai. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k memberi interval [−1, 1), sedangkan ∑ x^k/k² memberi [−1, 1]. Latihan: tentukan interval ∑ (x − 2)^k/k. Kunci: pusat a = 2 dan R = 1 memberi selang terbuka (1, 3); di x = 1 menjadi ∑ (−1)^k/k (konvergen bersyarat) dan di x = 3 menjadi ∑ 1/k (divergen), sehingga intervalnya [1, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai contoh dengan radius tak hingga pada subbab ini; kasus itu dibahas terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C dan menjadi rangkuman bentuk hasil. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 interval konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan interval dengan tanda kurung di kedua ujung sebelum pemeriksaan dilakukan.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan lazim pada pemeriksaan ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan yang sering muncul saat memeriksa titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Lupa mengganti x dalam memahami kesalahan lazim pada pemeriksaan ujung</li>
    <li>Penentuan serta penerapan Tetap memakai uji rasio secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Salah tanda selang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tersering adalah memeriksa titik ujung tanpa benar-benar mensubstitusikan x, dan tetap memakai uji rasio yang hasilnya tidak tegas di ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kesalahan lazim pada pemeriksaan ujung: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: substitusikan nilainya, tulis deret bilangan yang muncul, pilih uji bilangan, lalu simpulkan tanpa uji rasio. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa x = 1 pada ∑ x^k/k tanpa substitusi membuat kesimpulan tidak berdasar. Latihan: perbaiki pemeriksaan ujung pada satu soal pilihan sendiri. Kunci: misalnya ∑ x^k/k berpusat di 0 dengan R = 1; wajib substitusi x = −1 menghasilkan ∑ (−1)^k/k (konvergen via uji Leibniz) dan x = 1 menghasilkan ∑ 1/k (divergen via deret harmonik), sehingga interval [−1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan ulang seluruh prosedur; cukup perbaikan langkah yang keliru.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi peringatan pada Bab 13. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, pemeriksaan titik ujung dan contoh interval.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji rasio di titik ujung lalu menyimpulkan divergensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Dasar dan Operasi Penjumlahan Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Semua operasi berlaku di dalam irisan daerah kekonvergenan kedua deret. Radius hasil operasi tidak pernah lebih besar daripada radius terkecil di antara keduanya.</p>

  <details>
  <summary><h3>A. Penjumlahan dua deret pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan dua deret pangkat setelah menyamakan indeksnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Penyamaan indeks dalam memahami penjumlahan dua deret pangkat</li>
    <li>Penentuan serta penerapan Penjumlahan koefisien secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Irisan daerah dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua deret pangkat dapat dijumlahkan suku demi suku setelah indeks dan pangkatnya sama. Daerah kekonvergenan hasilnya paling sedikit adalah irisan daerah kedua deret asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada penjumlahan dua deret pangkat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: samakan indeks, jumlahkan koefisien suku berpangkat sama, tulis hasilnya, lalu tentukan irisan daerahnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k + ∑ x^k/2^k = ∑ (1 + 1/2^k) x^k dengan daerah |x| &lt; 1. Latihan: jumlahkan ∑ x^k dan ∑ x^k/3^k. Kunci: ∑_{k=0}^∞ x^k + ∑_{k=0}^∞ x^k/3^k = ∑_{k=0}^∞ (1 + 1/3^k) x^k, berlaku pada irisan |x| &lt; 1 dan |x| &lt; 3, yaitu |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penjumlahkan deret dengan pusat berbeda; pusatnya disamakan lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan interval konvergensi Bab 3 dan menjadi dasar Subbab B sampai F. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, penjumlahan dan penggeseran indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan koefisien dari suku yang pangkatnya tidak sama.</p>

  </details>

  <details>
  <summary><h3>B. Penggeseran indeks sebelum penjumlahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser indeks agar dua deret pangkat dapat dijumlahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pergeseran satu langkah dalam memahami penggeseran indeks sebelum penjumlahan</li>
    <li>Penentuan serta penerapan Penyesuaian pangkat dan koefisien secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan suku pertama dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret yang indeks awalnya berbeda tidak dapat langsung dijumlahkan. Salah satunya digeser sehingga pangkat dan koefisiennya sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada penggeseran indeks sebelum penjumlahan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: pilih deret yang digeser, sesuaikan koefisien dan pangkatnya, periksa dua suku pertama, lalu jumlahkan. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k=1 x^k/k digeser menjadi ∑ dari k=0 x^{k+1}/(k+1). Latihan: geser ∑ dari k=2 x^k agar sejajar dengan ∑ dari k=0 x^k. Kunci: pisahkan dua suku pertama dari deret mulai k = 0 menjadi 1 + x + ∑_{k=2}^∞ x^k, lalu jumlahkan koefisien untuk k ≥ 2 sehingga ∑_{k=0}^∞ x^k + ∑_{k=2}^∞ x^k = 1 + x + ∑_{k=2}^∞ 2 x^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pergeseran yang mengubah pusat deret; hanya indeks yang digeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan wajib pada operasi turunan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 operasi aljabar deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser indeks tanpa menyesuaikan pangkat sehingga pasangannya tidak sejajar.</p>

  </details>

  <details>
  <summary><h3>C. Perkalian dengan konstanta dan pengurangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan deret pangkat dengan konstanta dan mengurangkannya dari deret lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Perkalian koefisien dalam memahami perkalian dengan konstanta dan pengurangan</li>
    <li>Penentuan serta penerapan Pengurangan suku sejenis secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Daerah yang tetap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian dengan konstanta hanya mengubah koefisien, sedangkan pengurangan dilakukan pada koefisien deret yang sudah sejajar. Daerah kekonvergenannya tidak berubah karena operasi ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perkalian dengan konstanta dan pengurangan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kalikan koefisien atau kurangkan koefisien sejenis, tulis hasilnya, lalu pastikan daerahnya tetap. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3∑ x^k − ∑ x^k/2^k = ∑ (3 − 1/2^k) x^k dengan daerah |x| &lt; 1. Latihan: hitung 2∑ x^k − ∑ x^k/4^k. Kunci: 2∑_{k=0}^∞ x^k − ∑_{k=0}^∞ x^k/4^k = ∑_{k=0}^∞ (2 − 1/4^k) x^k pada daerah irisan |x| &lt; 1 dan |x| &lt; 4, yaitu |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pengurangan deret dengan pusat berbeda; pusat disamakan lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B dan menjadi bekal perkalian deret Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 operasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah daerah kekonvergenan padahal operasi hanya menyangkut koefisien.</p>

  </details>

  <details>
  <summary><h3>D. Irisan daerah kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daerah hasil operasi dari daerah kedua deret asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Irisan dua selang dalam memahami irisan daerah kekonvergenan</li>
    <li>Penentuan serta penerapan Radius terkecil secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kemungkinan penyempitan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah hasil penjumlahan adalah irisan kedua daerah, dan radiusnya tidak pernah melebihi radius terkecil. Irisan ini dapat lebih sempit daripada masing-masing daerah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada irisan daerah kekonvergenan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan daerah kedua deret, hitung irisannya, lalu tulis daerah hasil beserta alasannya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret dengan R = 1 dan R = 3 berjumlah pada |x| &lt; 1. Latihan: tentukan daerah hasil untuk deret dengan R = 2 dan R = 5. Kunci: daerah bersama adalah min(2, 5) = 2, yakni |x| &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemungkinan pelebaran daerah; operasi penjumlahan tidak melebarkannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan pada Subbab E. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh penjumlahan dua deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil radius terbesar sebagai radius hasil penjumlahan.</p>

  </details>

  <details>
  <summary><h3>E. Keabsahan operasi di titik batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa operasi di titik batas memerlukan pemeriksaan tersendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Titik batas bukan jaminan dalam memahami keabsahan operasi di titik batas</li>
    <li>Penentuan serta penerapan Pemeriksaan terpisah secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Contoh berbeda hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi yang sah di dalam radius belum tentu sah di titik batas. Di titik batas, konvergensi masing-masing deret harus diperiksa ulang sebelum operasinya dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada keabsahan operasi di titik batas: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa kekonvergenan tiap deret di titik batas, bila keduanya konvergen baru operasinya dipakai. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua deret dapat konvergen di x = 1 secara terpisah tetapi hasil penjumlahannya perlu diperiksa ulang. Latihan: periksa titik batas untuk penjumlahan pada Subbab A. Kunci: pada Subbab A, di x = 1 kedua deret memiliki ∑ 1^k divergen sehingga x = 1 tidak termasuk; di x = −1 deret ∑ (−1)^k divergen sehingga x = −1 juga tidak termasuk, interval tetap (−1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai teorema penukaran limit; pemeriksaan langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menjadi peringatan pada Bab 13. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, penjumlahan dan penggeseran indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil operasi di titik batas tanpa memeriksa konvergensi kedua deretnya.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun deret baru dari deret yang dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret pangkat baru dari deret geometri dengan operasi dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Basis deret geometri dalam memahami menyusun deret baru dari deret yang dikenal</li>
    <li>Penentuan serta penerapan Operasi koefisien secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan dua suku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar deret pangkat pada buku ini dibentuk dari deret geometri lewat operasi dasar. Cara ini lebih hemat daripada menentukan koefisien satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menyusun deret baru dari deret yang dikenal: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: mulai dari deret geometri, terapkan operasi yang diinginkan, sesuaikan indeks, lalu periksa dua suku pertamanya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari ∑ x^k diperoleh ∑ (x^k − x^{k+1}) = 1 yang merupakan deret teleskopik. Latihan: bentuk ∑ (2^k − 1) x^k dari deret geometri. Kunci: pisahkan sebagai ∑_{k=0}^∞ 2^k x^k − ∑_{k=0}^∞ x^k = 1/(1 − 2x) − 1/(1 − x) untuk irisan |x| &lt; 1/2 dan |x| &lt; 1, yaitu |x| &lt; 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai turunan atau integral pada subbab ini; keduanya dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke perkalian deret Bab 5. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 operasi aljabar deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk deret baru tanpa memeriksa ulang dua suku pertamanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perkalian Deret Pangkat dan Pembentukan Deret Baru</h2></summary>

<p><strong>Catatan:</strong> Perkalian deret hanya sah di dalam irisan daerah kedua deret. Koefisien hasilnya berupa jumlah hasil kali berhingga, bukan hasil kali koefisien berpasangan yang sama indeksnya.</p>

  <details>
  <summary><h3>A. Gagasan perkalian deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa koefisien hasil kali berupa jumlah, bukan hasil kali tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Suku dari dua deret dalam memahami gagasan perkalian deret</li>
    <li>Penentuan serta penerapan Pengumpulan pangkat sama secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Banyaknya pasangan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada perkalian dua deret, suku berpangkat n muncul dari semua pasangan indeks yang jumlahnya n. Karena itu koefisiennya adalah jumlah beberapa hasil kali koefisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada gagasan perkalian deret: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis suku umum kedua deret, kalikan, kelompokkan menurut pangkat, lalu jumlahkan koefisien yang berpangkat sama. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali ∑ x^k dengan dirinya sendiri memberi koefisien n + 1 pada x^n. Latihan: hitung koefisien x² pada hasil kali ∑ x^k dengan ∑ x^k/2^k. Kunci: koefisien x² adalah c_0 d_2 + c_1 d_1 + c_2 d_0 = 1·(1/4) + 1·(1/2) + 1·1 = 7/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi konvolusi secara formal; gagasannya dijelaskan lewat contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan penjumlahan deret Bab 4 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, contoh perkalian deret secara bersarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan koefisien yang indeksnya sama sehingga koefisien hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Perkalian deret geometri dengan deret lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan deret geometri dengan deret lain dan menyederhanakan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien hasil dalam memahami perkalian deret geometri dengan deret lain</li>
    <li>Penentuan serta penerapan Pengumpulan suku secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Daerah yang berlaku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian dengan deret geometri menggeser dan menumpuk koefisien. Hasilnya sering dapat ditulis lebih ringkas dengan rumus jumlah geometri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perkalian deret geometri dengan deret lain: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kalikan suku demi suku, kelompokkan menurut pangkat, sederhanakan jumlah koefisiennya, lalu tulis daerahnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (∑ x^k)(1 − x) = 1 karena seluruh suku berpangkat positif saling menghapus. Latihan: hitung (∑ x^k)(1 + x). Kunci: (1 + x + x² + ...)(1 + x) = 1 + 2x + 2x² + 2x³ + ... = 1 + ∑_{k=1}^∞ 2 x^k untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perkalian deret yang daerahnya tidak beririsan; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada latihan Bab 12. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 hasil kali deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan hasil kali tanpa memperhatikan pangkat suku yang dikumpulkan.</p>

  </details>

  <details>
  <summary><h3>C. Pembentukan deret baru dengan perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret pangkat baru untuk fungsi yang berupa hasil kali dua fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Fungsi sebagai hasil kali dalam memahami pembentukan deret baru dengan perkalian</li>
    <li>Penentuan serta penerapan Deret masing-masing faktor secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Deret hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua fungsi sudah memiliki deret pangkat, hasil kalinya memiliki deret pangkat yang diperoleh dari perkalian kedua deret itu, dengan koefisien hasil pengumpulan pangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada pembentukan deret baru dengan perkalian: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis deret setiap faktor, kalikan, kumpulkan menurut pangkat, lalu tentukan koefisien hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x)² dapat diperoleh dari hasil kali ∑ x^k dengan dirinya sendiri. Latihan: bentuk deret untuk 1/((1 − x)(1 − 2x)) sampai suku x². Kunci: (1 + x + x² + ...)(1 + 2x + 4x² + ...) = 1 + (1+2)x + (1+2+4)x² + ... = 1 + 3x + 7x² + ... untuk |x| &lt; 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus koefisien umum; cukup beberapa suku pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B dan menyambung ke turunan deret Bab 6. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh perkalian dua deret geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil kali dua deret sebagai deret dengan koefisien hasil kali.</p>

  </details>

  <details>
  <summary><h3>D. Batasan daerah pada hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan daerah kekonvergenan hasil kali dua deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Irisan daerah dalam memahami batasan daerah pada hasil kali</li>
    <li>Penentuan serta penerapan Radius terkecil secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah hasil kali adalah irisan daerah kedua deret. Radiusnya tidak pernah melebihi radius terkecil, dan titik ujungnya diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada batasan daerah pada hasil kali: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan daerah kedua deret, hitung irisannya, periksa titik ujungnya, lalu tulis daerah hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali deret dengan R = 1 dan R = 2 berlaku pada |x| &lt; 1. Latihan: tentukan daerah hasil kali deret dengan R = 3 dan R = 0,5. Kunci: irisan |x| &lt; 1/2 dan |x| &lt; 3 adalah min(1/2, 3) = 1/2, sehingga hasil kali berlaku pada |x| &lt; 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemungkinan hasil kali konvergen di luar irisan; kasus itu diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan seluruh contoh pada bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 perkalian deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil radius terbesar agar daerah hasilnya tampak lebih luas.</p>

  </details>

  <details>
  <summary><h3>E. Perkalian terbatas dan kesalahan pengumpulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali sampai orde tertentu tanpa mengumpulkan suku secara keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Orde yang diminta dalam memahami perkalian terbatas dan kesalahan pengumpulan</li>
    <li>Penentuan serta penerapan Suku yang diabaikan secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung hasil kali sampai orde N hanya menuntut suku-suku yang pangkatnya tidak melebihi N. Suku berpangkat lebih tinggi dibuang, tetapi pengumpulannya harus tetap lengkap sampai orde itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perkalian terbatas dan kesalahan pengumpulan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tetapkan orde, tulis suku yang relevan, kalikan berpasangan, kumpulkan menurut pangkat, lalu periksa hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + x + x²)(1 + x + x²) sampai orde 2 memberi 1 + 2x + 3x². Latihan: hitung sampai orde 3 untuk (1 + x + x²/2)(1 − x + x²/2). Kunci: kumpulkan suku per pangkat: x⁰: 1; x¹: 1 − 1 = 0; x²: 1/2 − 1 + 1/2 = 0; x³: 1/2 − 1/2 = 0, sehingga hasilnya 1 sampai orde 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan suku sisa; cukup suku sampai orde yang diminta.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menyambung ke turunan serta integrasi deret Bab 6. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, contoh perkalian deret secara bersarang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang suku yang sebenarnya masih menyumbang pada orde yang diminta.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Turunan dan Integrasi Deret Pangkat dalam Radius Konvergensinya</h2></summary>

<p><strong>Catatan:</strong> Penukaran turunan dan integral dengan penjumlahan hanya dijamin di dalam radius konvergensi. Di titik ujung, hasilnya belum tentu berlaku.</p>

  <details>
  <summary><h3>A. Turunan suku demi suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret pangkat suku demi suku dan menyesuaikan indeksnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Turunan x^k = k x^{k−1} dalam memahami turunan suku demi suku</li>
    <li>Penentuan serta penerapan Pergeseran indeks secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius yang tetap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan deret pangkat diperoleh dengan menurunkan setiap suku, sehingga koefisien c_k menjadi k c_k dan pangkatnya turun satu. Radius konvergensinya tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada turunan suku demi suku: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: turunkan suku umumnya, sesuaikan indeks, tulis deret hasilnya, lalu periksa dua suku pertamanya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ∑ x^k adalah ∑ k x^{k−1} = 1/(1 − x)² untuk |x| &lt; 1. Latihan: turunkan ∑ x^k/k². Kunci: d/dx(∑_{k=1}^∞ x^k/k²) = ∑_{k=1}^∞ k x^{k−1}/k² = ∑_{k=1}^∞ x^{k−1}/k = 1 + x/2 + x²/3 + ... untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan keabsahan penukaran; sifat itu diterima sebagai teorema deret pangkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan operasi deret Bab 4 dan menjadi alat utama Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, penukaran turunan dan integral dengan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan deret tanpa menurunkan pangkatnya sehingga suku hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>B. Integrasi suku demi suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan deret pangkat suku demi suku dan menyesuaikan konstanta integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Integral x^k = x^{k+1}/(k+1) dalam memahami integrasi suku demi suku</li>
    <li>Penentuan serta penerapan Konstanta integrasi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius yang tetap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi deret pangkat dilakukan suku demi suku, dengan pembagi k + 1 pada setiap suku. Konstanta integrasi ditentukan oleh nilai deret di pusatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada integrasi suku demi suku: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: integrasikan suku umumnya, tentukan konstanta dari nilai di pusat, lalu tulis deret hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral ∑ x^k memberi ∑ x^{k+1}/(k+1) = −ln(1 − x) untuk |x| &lt; 1. Latihan: integrasikan ∑ x^k/2^k. Kunci: ∫_0^x (∑_{k=0}^∞ t^k/2^k) dt = ∑_{k=0}^∞ x^{k+1}/((k + 1)2^k) dengan konstanta integrasi C = 0 di pusat x = 0, berlaku untuk |x| &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integrasi deret yang pusatnya bukan nol; pusat disamakan lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar Bab 18 tentang integrasi lewat deret. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 turunan dan integrasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan konstanta integrasi sehingga nilai di pusatnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Turunan berulang dan deret baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret beberapa kali untuk memperoleh deret fungsi rasional berpangkat lebih tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Turunan kedua dalam memahami turunan berulang dan deret baru</li>
    <li>Penentuan serta penerapan Faktor k(k−1) secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pola koefisien dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap turunan menambah faktor pada koefisien dan menurunkan pangkat. Turunan berulang menghasilkan deret untuk fungsi dengan penyebut berpangkat lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada turunan berulang dan deret baru: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: turunkan berulang, catat faktor yang muncul, tulis deret hasilnya, lalu periksa pada satu nilai x. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan kedua ∑ x^k memberi ∑ k(k−1) x^{k−2} = 2/(1 − x)³. Latihan: cari deret untuk 6/(1 − x)⁴. Kunci: turunkan 2/(1 − x)³ = ∑_{k=2}^∞ k(k − 1) x^{k−2} satu kali lagi sehingga 6/(1 − x)⁴ = ∑_{k=3}^∞ k(k − 1)(k − 2) x^{k−3} untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus koefisien umum; cukup dua sampai tiga turunan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh penerapan pada Bab 17. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh turunan deret geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung turunan kedua tanpa menyesuaikan indeks awal deretnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan penukaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa penukaran turunan dan integral hanya sah di dalam radius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Syarat di dalam radius dalam memahami batas keabsahan penukaran</li>
    <li>Penentuan serta penerapan Titik ujung tidak dijamin secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan terpisah dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penukaran turunan dan integral dengan penjumlahan dijamin di dalam radius konvergensi. Di titik ujung, hasilnya harus diperiksa ulang karena penukaran belum tentu sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada batas keabsahan penukaran: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan radius, lakukan penukaran di dalamnya, lalu periksa titik ujung secara terpisah bila diperlukan. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k memberi −ln(1 − x) untuk |x| &lt; 1, dan di x = −1 nilainya masih dapat diperiksa langsung. Latihan: periksa titik ujung untuk ∑ x^k/k². Kunci: di x = −1 deret menjadi ∑_{k=1}^∞ (−1)^k/k² yang konvergen mutlak, dan di x = 1 deret menjadi ∑_{k=1}^∞ 1/k² (deret-p dengan p = 2 &gt; 1) yang juga konvergen; sehingga interval konvergensinya tertutup penuh [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat keseragaman secara teknis; syarat di dalam radius dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B dan menjadi peringatan pada Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 turunan dan integrasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil penukaran di titik ujung tanpa pemeriksaan.</p>

  </details>

  <details>
  <summary><h3>E. Membentuk deret fungsi baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara turunan dan integrasi untuk memperoleh deret fungsi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Fungsi dengan penyebut berpangkat dalam memahami membentuk deret fungsi baru</li>
    <li>Penentuan serta penerapan Fungsi dengan logaritma secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pilihan operasi dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan dipakai bila fungsi yang dituju memiliki penyebut berpangkat lebih tinggi, sedangkan integrasi dipakai bila fungsi yang dituju memuat logaritma atau arctan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada membentuk deret fungsi baru: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuk fungsi yang dituju, pilih turunan atau integrasi, jalankan, lalu periksa hasilnya di satu titik. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x)² diperoleh lewat turunan, sedangkan ln(1 + x) lewat integrasi. Latihan: tentukan cara untuk memperoleh arctan x. Kunci: mulai dari 1/(1 + t²) = ∑_{k=0}^∞ (−1)^k t^{2k} untuk |t| &lt; 1, lalu integrasikan dari 0 sampai x sehingga arctan x = ∑_{k=0}^∞ (−1)^k x^{2k+1}/(2k + 1) untuk |x| ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai substitusi fungsi trigonometri; hanya operasi turunan dan integral dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke fungsi geometri sebagai deret pangkat Bab 7. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, penukaran turunan dan integral dengan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih integrasi untuk fungsi yang sebenarnya lebih mudah diperoleh lewat turunan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Geometri sebagai Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Setiap fungsi rasional yang dapat dibawa ke bentuk 1/(1 − u) memiliki deret pangkat. Batas daerahnya mengikuti syarat |u| < 1, bukan selalu |x| < 1.</p>

  <details>
  <summary><h3>A. Fungsi 1/(1 − x) dan deretnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan 1/(1 − x) sebagai deret pangkat beserta daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk 1/(1 − x) dalam memahami fungsi 1/(1 − x) dan deretnya</li>
    <li>Penentuan serta penerapan Deret ∑ x^k secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Syarat |x| &lt; 1 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi 1/(1 − x) memiliki deret pangkat ∑ x^k yang berlaku untuk |x| &lt; 1. Di luar daerah itu, deretnya divergen meskipun fungsinya tetap terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada fungsi 1/(1 − x) dan deretnya: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis bentuk fungsinya, samakan dengan rumus jumlah geometri, tulis deretnya, lalu sebutkan syaratnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x) = 1 + x + x² + ... untuk |x| &lt; 1. Latihan: tulis 1/(1 − x) sampai suku x⁴. Kunci: 1/(1 − x) = ∑_{k=0}^∞ x^k = 1 + x + x² + x³ + x⁴ + ... dengan interval (−1, 1); pada x = ±1 rasio |x| = 1 sehingga deret divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai di x = 1; di sana fungsinya tidak terdefinisi dan deretnya divergen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret geometri Buku 30 Bab 2 dan menjadi sumber seluruh contoh pada bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, manipulasi fungsi rasional menjadi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan deretnya tanpa syarat |x| &lt; 1 sehingga kesetaraannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Membawa fungsi rasional ke bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah fungsi rasional menjadi bentuk 1/(1 − u) lewat pembagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Faktor penyebut dalam memahami membawa fungsi rasional ke bentuk baku</li>
    <li>Penentuan serta penerapan Pembagian agar angka satu secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Bentuk u dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi seperti 1/(5 − x) dibawa ke bentuk baku dengan membagi penyebutnya oleh 5 sehingga muncul 1/(1 − x/5). Bentuk u inilah yang dipakai pada deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada membawa fungsi rasional ke bentuk baku: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: faktorkan penyebutnya, bagi agar angka pertamanya satu, tentukan u, lalu tulis deret beserta syarat |u| &lt; 1. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(5 − x) = (1/5)/(1 − x/5) sehingga deretnya ∑ x^k/5^{k+1} untuk |x| &lt; 5. Latihan: ubah 1/(2 + x) ke bentuk baku. Kunci: 1/(2 + x) = (1/2)/(1 − (−x/2)) = ∑_{k=0}^∞ (−1)^k x^k/2^{k+1}, yang konvergen untuk |x/2| &lt; 1 atau |x| &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai fungsi rasional dengan penyebut berderajat dua; kasus itu dibahas lewat faktorisasi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan inti bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 fungsi 1/(1 − x) sebagai deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan syarat |x| &lt; 1 padahal bentuk bakunya memuat x/5.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi dengan tanda negatif pada variabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani bentuk 1/(1 + x) dan variannya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk 1 + x pada penyebut dalam memahami fungsi dengan tanda negatif pada variabel</li>
    <li>Penentuan serta penerapan Pergantian tanda suku secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Syarat |x| &lt; 1 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk 1/(1 + x) sama dengan 1/(1 − (−x)) sehingga deretnya ∑ (−1)^k x^k. Tanda suku berganti karena bentuk bakunya memuat −x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada fungsi dengan tanda negatif pada variabel: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis penyebutnya sebagai 1 − u dengan u = −x, lalu susun deret dan syaratnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 + x) = 1 − x + x² − x³ + ... untuk |x| &lt; 1. Latihan: tulis 1/(1 + 2x) sampai suku x³. Kunci: 1/(1 + 2x) = 1/(1 − (−2x)) = ∑_{k=0}^∞ (−1)^k 2^k x^k = 1 − 2x + 4x² − 8x³ + ... untuk |2x| &lt; 1 atau |x| &lt; 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk dengan dua suku berpangkat pada penyebut; contoh diambil dari bentuk linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bekal integrasi deret pada Bab 18. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 deret geometri sebagai fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada u sehingga suku deretnya salah tanda.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi dengan pangkat pada variabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret untuk fungsi seperti 1/(1 − x²) atau 1/(1 + x³).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi u = x² dalam memahami fungsi dengan pangkat pada variabel</li>
    <li>Penentuan serta penerapan Pangkat kelipatan secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Syarat |x| &lt; 1 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila penyebutnya memuat x² atau x³, substitusi u = x² atau u = x³ dipakai pada deret geometri. Hasilnya deret yang hanya memuat pangkat kelipatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada fungsi dengan pangkat pada variabel: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan u, tulis deret dalam u, ganti u dengan pangkatnya, lalu tentukan syaratnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x²) = ∑ x^{2k} untuk |x| &lt; 1. Latihan: tulis 1/(1 + x³) sampai suku x⁶. Kunci: 1/(1 + x³) = 1/(1 − (−x³)) = ∑_{k=0}^∞ (−1)^k x^{3k} = 1 − x³ + x⁶ − ... yang konvergen untuk |x³| &lt; 1 atau |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pangkat yang lebih tinggi dari tiga; contoh dibatasi agar tetap sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bekal integrasi untuk arctan pada Bab 18. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh 1/(5 − x) dan variannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti u dengan x² tanpa menyesuaikan syarat |u| &lt; 1.</p>

  </details>

  <details>
  <summary><h3>E. Perkalian dengan pangkat x di luar deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani fungsi dengan pembilang berbentuk pangkat x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Faktor x di luar deret dalam memahami perkalian dengan pangkat x di luar deret</li>
    <li>Penentuan serta penerapan Pergeseran pangkat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Daerah yang tetap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor x^m pada pembilang dapat dikeluarkan dari deret lalu dikalikan kembali, sehingga hanya menggeser pangkat tanpa mengubah daerah kekonvergenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perkalian dengan pangkat x di luar deret: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: keluarkan faktor pembilang, tulis deret bagian penyebutnya, kalikan kembali, lalu sesuaikan pangkatnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x/(1 − x) = ∑ x^{k+1} untuk |x| &lt; 1. Latihan: tulis x²/(1 + x) sampai suku x⁵. Kunci: x²/(1 + x) = x² ∑_{k=0}^∞ (−1)^k x^k = ∑_{k=0}^∞ (−1)^k x^{k+2} = x² − x³ + x⁴ − x⁵ + ... untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembilang yang memuat lebih dari satu suku; kasus itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung ke substitusi linear Bab 8. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, manipulasi fungsi rasional menjadi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan faktor pembilang ke dalam deret tanpa menyesuaikan pangkatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Substitusi Linear pada Deret Pangkat dan Pengaruhnya pada Radius</h2></summary>

<p><strong>Catatan:</strong> Substitusi linear mengubah pusat dan radius, tetapi tidak mengubah bentuk koefisien. Penentuan radius baru harus dilakukan dari syarat |u| < R, bukan disalin dari deret asal.</p>

  <details>
  <summary><h3>A. Substitusi u = cx pada deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan deret dan radius baru setelah substitusi berbentuk kelipatan x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk u = cx dalam memahami substitusi u = cx pada deret geometri</li>
    <li>Penentuan serta penerapan Syarat |cx| &lt; 1 secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius baru 1/|c| dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi u = cx mengubah syarat |u| &lt; 1 menjadi |x| &lt; 1/|c|. Radiusnya menyusut atau melebar sesuai nilai c, sedangkan bentuk koefisiennya menyesuaikan pangkat c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada substitusi u = cx pada deret geometri: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan u, tulis deretnya dalam u, kembali ke x, lalu hitung radius baru dari syarat |u| &lt; 1. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − 3x) = ∑ 3^k x^k dengan radius 1/3. Latihan: tentukan deret dan radius untuk 1/(1 + 4x). Kunci: 1/(1 + 4x) = 1/(1 − (−4x)) = ∑_{k=0}^∞ (−1)^k 4^k x^k dengan syarat |−4x| &lt; 1 atau R = 1/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai c negatif pada contoh utama; kasus itu hanya disebut sebagai varian tanda.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan fungsi geometri Bab 7 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, contoh substitusi (x − a) dan 2x.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin radius 1 dari deret asal tanpa menghitung ulang dari syarat |cx| &lt; 1.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi x − a dan pergeseran pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser pusat deret pangkat lewat substitusi x − a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk u = x − a dalam memahami substitusi x − a dan pergeseran pusat</li>
    <li>Penentuan serta penerapan Pusat baru a secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius yang tetap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi u = x − a memindahkan pusat deret ke a tanpa mengubah radiusnya. Deretnya menjadi deret pangkat berpusat di a dengan koefisien yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada substitusi x − a dan pergeseran pusat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis u = x − a, susun deretnya dalam u, lalu tulis kembali dalam bentuk (x − a)^k beserta pusatnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − (x − 2)) = ∑ (x − 2)^k dengan pusat 2 dan radius 1. Latihan: tulis deret berpusat di 3 untuk 1/(1 − (x − 3)). Kunci: ganti u = x − 3 pada 1/(1 − u) = ∑ u^k menghasilkan ∑_{k=0}^∞ (x − 3)^k untuk |x − 3| &lt; 1 (selang (2, 4)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pusat yang bukan bilangan bulat; contoh dipilih agar tetap sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal perluasan Taylor pada Buku 32 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 substitusi linear pada deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah koefisien deret padahal pergeseran pusat tidak mengubahnya.</p>

  </details>

  <details>
  <summary><h3>C. Substitusi gabungan skala dan geser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani substitusi berbentuk u = c(x − a) sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk c(x − a) dalam memahami substitusi gabungan skala dan geser</li>
    <li>Penentuan serta penerapan Dua langkah substitusi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius 1/|c| dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi gabungan dapat dikerjakan bertahap: geser pusat lebih dahulu, lalu skala. Radius hasilnya 1/|c| dan pusatnya a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada substitusi gabungan skala dan geser: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: bagi dua langkah, kerjakan pergeseran lalu penskalaan, tulis hasil akhirnya, lalu periksa radiusnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − 2(x − 1)) = ∑ 2^k (x − 1)^k dengan radius 1/2. Latihan: tentukan deret untuk 1/(1 + 3(x + 2)). Kunci: 1/(1 + 3(x + 2)) = ∑_{k=0}^∞ (−1)^k 3^k (x + 2)^k dengan syarat |3(x + 2)| &lt; 1 atau |x + 2| &lt; 1/3 (pusat −2, R = 1/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penggabungan lebih dari dua langkah dalam satu soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan B serta menjadi contoh tersulit pada bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 substitusi pada deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung radius dari c tanpa memeriksa tanda atau nilai mutlaknya.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh substitusi pada titik ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ulang pemeriksaan titik ujung setelah substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Titik ujung baru dalam memahami pengaruh substitusi pada titik ujung</li>
    <li>Penentuan serta penerapan Pemeriksaan ulang secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Contoh berbeda hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah substitusi, titik ujung selang berpindah sehingga pemeriksaannya harus diulang. Kesimpulan pada deret asal tidak otomatis berlaku pada deret hasil substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada pengaruh substitusi pada titik ujung: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan selang baru, substitusikan kedua titik ujungnya, periksa dengan uji deret bilangan, lalu simpulkan. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret ∑ (2x)^k memiliki titik ujung x = ±1/2 yang harus diperiksa terpisah. Latihan: periksa titik ujung ∑ (x − 1)^k/2^k. Kunci: pusat 1 dan R = 2 memberi titik ujung x = −1 dan x = 3; di x = −1 menjadi ∑ (−1)^k (divergen) dan di x = 3 menjadi ∑ 1^k (divergen), sehingga intervalnya (−1, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai substitusi yang membuat titik ujung menjadi tak hingga; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi peringatan pada Bab 11. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, pengaruh substitusi pada interval konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kesimpulan titik ujung deret asal tanpa memeriksa ulang.</p>

  </details>

  <details>
  <summary><h3>E. Membalik arah: dari deret ke fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi asal dari deret pangkat hasil substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk (x − a)^k dalam memahami membalik arah: dari deret ke fungsi</li>
    <li>Penentuan serta penerapan Pengenalan deret geometri secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Fungsi asal dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berbentuk ∑ c^k (x − a)^k adalah deret geometri dengan rasio c(x − a), sehingga fungsinya dapat dikenali kembali sebagai 1/(1 − c(x − a)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada membalik arah: dari deret ke fungsi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan rasio deretnya, gunakan rumus jumlah geometri, lalu sederhanakan fungsinya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 3^k (x − 1)^k sama dengan 1/(1 − 3(x − 1)) untuk |x − 1| &lt; 1/3. Latihan: kenali fungsi dari ∑ (−2)^k x^k. Kunci: ∑ (−1)^k 2^k x^k = ∑ (−2x)^k = 1/(1 + 2x) untuk |2x| &lt; 1 atau |x| &lt; 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret dengan koefisien bukan pangkat tetap; kasus itu memerlukan alat lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke keunikan penulisan deret Bab 9. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, contoh substitusi (x − a) dan 2x.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus jumlah geometri di luar daerah kekonvergenannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keunikan Penulisan Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Keunikan berlaku pada selang kekonvergenan, bukan pada satu titik. Akibatnya dua deret pangkat yang sama sebagai fungsi harus memiliki koefisien yang sama.</p>

  <details>
  <summary><h3>A. Pernyataan ketunggalan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan bahwa koefisien deret pangkat suatu fungsi bersifat tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Dua deret sama sebagai fungsi dalam memahami pernyataan ketunggalan koefisien</li>
    <li>Penentuan serta penerapan Koefisien sama secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Berlaku pada selang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila ∑ c_k (x − a)^k sama dengan ∑ d_k (x − a)^k untuk semua x pada suatu selang, maka c_k = d_k untuk setiap k. Penulisan deret pangkat suatu fungsi karenanya tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada pernyataan ketunggalan koefisien: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: samakan kedua deret, bandingkan koefisien suku sejenis, lalu simpulkan kesamaan koefisiennya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila 1/(1 − x) ditulis dua cara, koefisien x² harus sama pada keduanya. Latihan: bandingkan koefisien x³ pada dua penulisan 1/(1 + x). Kunci: koefisien x³ pada kedua penulisan 1/(1 + x) = 1 − x + x² − x³ + ... harus sama-sama bernilai −1 berdasarkan teorema ketunggalan koefisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan ketunggalan secara formal; buktinya cukup ditunjukkan lewat turunan di pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan operasi deret Bab 4 sampai Bab 8 dan menjadi dasar teknik koefisien tak tentu. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, catatan keunikan representasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kesamaan koefisien dari kesamaan nilai di satu titik saja.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien dari turunan di pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koefisien deret pangkat lewat turunan fungsi di pusatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Rumus c_k = f^{(k)}(a)/k! dalam memahami koefisien dari turunan di pusat</li>
    <li>Penentuan serta penerapan Penurunan lewat turunan berulang secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Peran faktorial dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan deret k kali lalu mengevaluasi di x = a menyisakan k! c_k. Karena itu c_k = f^{(k)}(a)/k!, yang menjadi dasar deret Taylor pada Buku 32.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada koefisien dari turunan di pusat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: turunkan deretnya bertahap, evaluasi di pusat, bagi dengan faktorialnya, lalu tulis koefisiennya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = 1/(1 − x) di pusat 0 diperoleh c_2 = 1 karena f''(0) = 2 dan 2/2! = 1. Latihan: tentukan c_3 untuk f(x) = 1/(1 + x). Kunci: f(x) = (1 + x)⁻¹ memberi f'(x) = −(1 + x)⁻², f''(x) = 2(1 + x)⁻³, f'''(x) = −6(1 + x)⁻⁴; maka f'''(0) = −6 sehingga c_3 = −6/3! = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan rumus umum secara penuh; penurunan tiga orde pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Buku 32 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ketunggalan koefisien deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan faktorial sehingga koefisiennya terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Akibat: dua fungsi berbeda tidak dapat memiliki deret sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ketunggalan untuk menolak penulisan deret yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pemeriksaan koefisien dalam memahami akibat: dua fungsi berbeda tidak dapat memiliki deret sama</li>
    <li>Penentuan serta penerapan Penolakan deret secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Contoh fungsi berbeda dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua deret pangkat memiliki koefisien berbeda, keduanya tidak dapat mewakili fungsi yang sama pada selang yang sama. Ketunggalan ini dipakai untuk memeriksa hasil perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada akibat: dua fungsi berbeda tidak dapat memiliki deret sama: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: bandingkan koefisien dua deret, bila ada yang berbeda simpulkan keduanya bukan deret fungsi yang sama. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1 + x + 2x² tidak mungkin mewakili 1/(1 − x) yang koefisien x²-nya 1. Latihan: periksa apakah 1 + 2x + 4x² dapat mewakili 1/(1 − 2x). Kunci: ya, karena deret geometri 1/(1 − 2x) = ∑ (2x)^k = 1 + 2x + 4x² + ... memiliki koefisien 1, 2, 4 yang cocok hingga orde 2 (untuk |x| &lt; 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang hanya berbeda di titik pusat; kasus itu dianggap sepele.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat periksa pada latihan Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, bukti koefisien tunggal lewat turunan di pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima deret yang koefisiennya berbeda karena nilainya kebetulan cocok di satu titik.</p>

  </details>

  <details>
  <summary><h3>D. Ketunggalan pada operasi deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ketunggalan untuk memeriksa hasil penjumlahan dan perkalian deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pemeriksaan hasil operasi dalam memahami ketunggalan pada operasi deret</li>
    <li>Penentuan serta penerapan Perbandingan koefisien secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Konsistensi hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil operasi deret pangkat harus konsisten dengan ketunggalan. Bila koefisien hasil operasi berbeda dari deret yang seharusnya, ada kekeliruan pada langkah operasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada ketunggalan pada operasi deret: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung hasil operasi, bandingkan koefisiennya dengan deret acuan, lalu telusuri bila ada ketidaksesuaian. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali ∑ x^k dengan (1 − x) harus memberi koefisien nol untuk semua pangkat positif. Latihan: periksa hasil kali ∑ x^k dengan (1 + x). Kunci: (∑_{k=0}^∞ x^k)(1 + x) = 1 + ∑_{k=1}^∞ 2 x^k (tidak nol pada suku positif), berbeda dengan (1 − x) yang meniadakan seluruh pangkat positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan seluruh koefisien; cukup beberapa suku pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat pemeriksaan pada Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 keunikan koefisien deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketidaksesuaian koefisien karena hasil akhirnya tampak wajar.</p>

  </details>

  <details>
  <summary><h3>E. Menuju deret Taylor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa ketunggalan menjadi dasar penentuan deret Taylor suatu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien dari turunan dalam memahami menuju deret taylor</li>
    <li>Penentuan serta penerapan Bentuk deret Taylor secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Jembatan ke Buku 32 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena deret pangkat suatu fungsi tunggal, koefisiennya harus ditentukan oleh turunan fungsi di pusat. Bentuk inilah yang disebut deret Taylor dan dibahas tuntas pada Buku 32.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menuju deret taylor: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan turunan fungsi di pusat, susun koefisiennya, lalu tulis deretnya beserta daerah berlakunya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^x memiliki semua turunan bernilai 1 di pusat sehingga c_k = 1/k!. Latihan: tentukan tiga koefisien pertama untuk f(x) = cos x di pusat 0. Kunci: f(0) = cos 0 = 1 (c_0 = 1), f'(0) = −sin 0 = 0 (c_1 = 0), f''(0) = −cos 0 = −1 (c_2 = −1/2! = −1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke sisa Taylor dan batas galat; keduanya menjadi isi Buku 32 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke titik singular Bab 10. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ketunggalan koefisien deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun deret dari turunan tanpa memeriksa daerah kekonvergenannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Titik Singular Terdekat sebagai Batas Radius Konvergensi</h2></summary>

<p><strong>Catatan:</strong> Penjelasan memakai fungsi rasional dan titik singular real. Titik singular kompleks hanya disebut sebagai penjelasan mengapa radius dapat lebih kecil dari yang tampak pada garis real.</p>

  <details>
  <summary><h3>A. Titik singular pada fungsi rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik singular fungsi rasional dan jaraknya ke pusat deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Penyebut bernilai nol dalam memahami titik singular pada fungsi rasional</li>
    <li>Penentuan serta penerapan Jarak ke pusat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Batas radius dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik singular fungsi rasional adalah titik yang membuat penyebutnya nol. Jarak titik singular terdekat ke pusat deret menjadi batas atas radius konvergensinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada titik singular pada fungsi rasional: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan titik singularnya, hitung jaraknya ke pusat, lalu bandingkan dengan radius hasil uji rasio. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x) berpusat di 0 memiliki titik singular x = 1 sehingga radiusnya 1. Latihan: tentukan radius deret 1/(2 − x) berpusat di 0. Kunci: titik singular 1/(2 − x) berada di x = 2; jarak dari pusat 0 ke x = 2 adalah |2 − 0| = 2, sehingga radius R = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan singularitas tak hingga; contoh dibatasi pada penyebut berderajat satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan keunikan deret Bab 9 dan menjadi alat periksa bagi radius Bab 2. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, catatan batas radius oleh titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jarak ke pusat tanpa memeriksa apakah titik itu benar-benar singular.</p>

  </details>

  <details>
  <summary><h3>B. Radius dengan pusat bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung radius deret yang pusatnya bukan nol dari jarak titik singularnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Jarak |a − s| dalam memahami radius dengan pusat bergeser</li>
    <li>Penentuan serta penerapan Pusat a secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Titik singular s dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk deret berpusat di a, radiusnya adalah jarak dari a ke titik singular terdekat. Pergeseran pusat karena itu mengubah radius meskipun fungsinya sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada radius dengan pusat bergeser: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan titik singular, hitung jarak ke pusat, lalu tuliskan radiusnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x) berpusat di 2 memiliki titik singular 1 sehingga radiusnya 1. Latihan: tentukan radius 1/(1 − x) berpusat di −1. Kunci: titik singular 1/(1 − x) adalah x = 1; jarak dari pusat a = −1 ke x = 1 adalah |1 − (−1)| = 2, sehingga R = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pusat yang berimpit dengan titik singular; kasus itu dinyatakan tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh penting pada latihan Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 catatan radius dan titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai radius yang sama untuk semua pusat karena fungsinya sama.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi dengan singularitas tersembunyi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa 1/(1 + x²) memiliki radius terbatas meski penyebutnya tidak nol pada garis real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Penyebut tidak nol real dalam memahami fungsi dengan singularitas tersembunyi</li>
    <li>Penentuan serta penerapan Singularitas kompleks secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius tetap 1 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi 1/(1 + x²) tidak memiliki titik singular real, tetapi deretnya berpusat di 0 hanya berlaku untuk |x| &lt; 1. Batasnya berasal dari titik singular kompleks x = ±i yang jaraknya 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada fungsi dengan singularitas tersembunyi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa penyebutnya pada bilangan kompleks, hitung jaraknya ke pusat, lalu bandingkan dengan hasil uji rasio. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1/(1 + x²) berpusat di 0 memiliki radius 1 sesuai hasil uji rasio. Latihan: tentukan radius 1/(4 + x²) berpusat di 0. Kunci: penyebut 4 + x² = 0 memiliki akar kompleks x = ±2i; jarak dari pusat 0 ke ±2i di bidang kompleks adalah 2, sehingga radius konvergensinya R = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya menyebut bilangan kompleks sebagai penjelasan; perhitungan tidak menuntut aritmetika kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan radius tidak selalu tampak dari grafik real. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh 1/(1 + x²) dan radiusnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan radius tak hingga karena penyebutnya tidak pernah nol pada bilangan real.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa radius dengan dua cara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan radius hasil uji rasio dengan batas dari titik singular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Hasil uji rasio dalam memahami memeriksa radius dengan dua cara</li>
    <li>Penentuan serta penerapan Batas singular secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan silang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius hasil uji rasio harus sama dengan jarak ke titik singular terdekat pada fungsi rasional. Kesamaan ini dipakai sebagai pemeriksaan silang yang murah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada memeriksa radius dengan dua cara: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung radius lewat uji rasio, hitung jarak ke titik singular, lalu bandingkan kedua hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(3 − x) memberi radius 3 baik lewat uji rasio maupun lewat jarak singular. Latihan: periksa radius 1/(5 + 2x) dengan kedua cara. Kunci: uji rasio pada ∑ (−2/5)^k x^k/5 memberi R = 5/2; titik singular 5 + 2x = 0 di x = −5/2 juga berjarak |−5/2 − 0| = 5/2 dari pusat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai fungsi nonrasional pada pemeriksaan silang; contoh dibatasi pada fungsi rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menjadi prosedur periksa pada latihan Bab 11. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 batas radius konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima radius uji rasio tanpa memeriksa kemungkinan kekeliruan hitung.</p>

  </details>

  <details>
  <summary><h3>E. Batas penjelasan singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi yang radiusnya tidak dapat dijelaskan lewat titik singular sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Fungsi dengan koefisien rumit dalam memahami batas penjelasan singularitas</li>
    <li>Penentuan serta penerapan Radius dari uji langsung secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Keterbatasan penjelasan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjelasan lewat titik singular hanya praktis pada fungsi rasional. Untuk fungsi dengan koefisien rumit, radius ditentukan langsung lewat uji rasio atau uji akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada batas penjelasan singularitas: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa bentuk fungsinya, bila rasional pakai jarak singular, bila tidak pakai uji langsung, lalu tulis alasannya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret dengan koefisien k! memiliki radius 0 yang tidak dapat dijelaskan lewat titik singular sederhana. Latihan: tentukan cara untuk radius deret ∑ x^k/k^k. Kunci: karena bukan fungsi rasional ber-singularitas sederhana, gunakan uji akar/rasio langsung: lim |x^k/k^k|^{1/k} = lim |x|/k = 0 &lt; 1 untuk semua x, sehingga R = ∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut analisis singularitas lanjut; keterbatasan metode justru ditegaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke latihan radius Bab 11. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, catatan batas radius oleh titik singular.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penjelasan singularitas pada fungsi yang bukan rasional.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Latihan Menentukan Radius dan Interval Konvergensi</h2></summary>

<p><strong>Catatan:</strong> Setiap latihan menuntut dua langkah lengkap: penentuan radius dan pemeriksaan kedua titik ujung. Jawaban yang hanya menyebut radius dianggap belum selesai.</p>

  <details>
  <summary><h3>A. Latihan koefisien berbentuk pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan radius deret dengan koefisien berbentuk pangkat tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien a^k dalam memahami latihan koefisien berbentuk pangkat</li>
    <li>Penentuan serta penerapan Radius 1/|a| secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koefisien berbentuk a^k, uji akar memberi L = |a| sehingga radiusnya 1/|a|. Titik ujungnya tetap harus diperiksa karena suku umumnya belum tentu menuju nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan koefisien berbentuk pangkat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan a, hitung radiusnya, tulis selang terbuka, lalu periksa kedua titik ujungnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x/3)^k memiliki radius 3 dan divergen di kedua titik ujung. Latihan: tentukan interval ∑ k (x/2)^k. Kunci: uji rasio memberi R = 2 (selang terbuka (−2, 2)); pada x = ±2 suku umumnya ±k tidak menuju nol sehingga divergen di kedua ujung, intervalnya (−2, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai koefisien dengan pangkat bergantung pada k; kasus itu memakai uji rasio.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 dan Bab 3 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, himpunan latihan radius dan interval.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada radius tanpa memeriksa kedua titik ujungnya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan koefisien berfaktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan radius deret dengan koefisien berfaktorial lewat uji rasio.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Nisbah koefisien dalam memahami latihan koefisien berfaktorial</li>
    <li>Penentuan serta penerapan Radius tak hingga atau nol secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesimpulan lengkap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien berfaktorial biasanya memberi radius tak hingga bila berada di penyebut, dan radius nol bila berada di pembilang. Kasus radius tak hingga tidak memerlukan pemeriksaan titik ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan koefisien berfaktorial: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: susun nisbah koefisiennya, hitung L, tentukan radiusnya, lalu periksa apakah titik ujung masih perlu diperiksa. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k! memiliki radius tak hingga sehingga intervalnya seluruh garis real. Latihan: tentukan radius ∑ (2k)! x^k. Kunci: uji rasio memberi lim ((2k+2)(2k+1)|x|) = ∞ untuk setiap x ≠ 0, sehingga R = 0 (hanya konvergen di x = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan faktorial yang besar; pembatalan faktor sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 2 Subbab D dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 soal latihan radius dan interval.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik ujung pada deret beradius tak hingga padahal tidak ada titik ujung.</p>

  </details>

  <details>
  <summary><h3>C. Latihan deret berpusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan interval deret yang pusatnya bukan nol dan menuliskannya dalam notasi selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk (x − a)^k dalam memahami latihan deret berpusat bukan nol</li>
    <li>Penentuan serta penerapan Selang bergeser secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret berpusat di a, selangnya bergeser menjadi (a − R, a + R). Titik ujungnya menjadi a − R dan a + R, bukan −R dan R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan deret berpusat bukan nol: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan pusat dan radius, tulis selang bergesernya, lalu periksa kedua titik ujung barunya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x − 2)^k/k memiliki radius 1 dan interval [1, 3). Latihan: tentukan interval ∑ (x + 1)^k/k². Kunci: pusat −1 dan R = 1 memberi selang terbuka (−2, 0); di x = −2 menjadi ∑ (−1)^k/k² (konvergen) dan di x = 0 menjadi ∑ 1/k² (konvergen), sehingga intervalnya [−2, 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pusat yang bukan bilangan bulat; contoh dibatasi pada pusat bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dan Bab 8 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal latihan interval konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik ujung −R dan R padahal pusatnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>D. Latihan substitusi dan penggeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret yang memerlukan substitusi sebelum penentuan radius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi u dalam memahami latihan substitusi dan penggeseran</li>
    <li>Penentuan serta penerapan Radius baru secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kembali ke x dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan bentuk pangkat tergeser atau berskala lebih mudah diselesaikan setelah substitusi. Radiusnya dihitung dalam u lalu diterjemahkan kembali ke x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan substitusi dan penggeseran: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan substitusi, hitung radius dalam u, terjemahkan ke x, lalu periksa titik ujungnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (2x − 1)^k setelah substitusi u = 2x − 1 memberi radius 1/2. Latihan: tentukan interval ∑ (3x + 2)^k. Kunci: tulis ulang ∑ 3^k (x + 2/3)^k dengan pusat −2/3 dan R = 1/3; di ujung x = −1 dan x = −1/3 suku umumnya (−1)^k dan 1^k divergen, sehingga intervalnya (−1, −1/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai substitusi tak linear; hanya substitusi linear yang dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal radius bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan radius ke x tanpa membagi dengan faktor skala.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis jawaban lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan jawaban radius dan interval dalam bentuk yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pusat dan radius dalam memahami latihan menulis jawaban lengkap</li>
    <li>Penentuan serta penerapan Interval dengan notasi tepat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Alasan titik ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban lengkap memuat pusat, radius, interval dengan notasi selang yang tepat, dan alasan konvergensi di tiap titik ujung. Bentuk ini memudahkan pemeriksaan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan menulis jawaban lengkap: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis pusat, radius, interval, lalu alasan tiap titik ujung beserta uji yang dipakai. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'pusat 0, radius 1, interval [−1, 1), ujung kiri konvergen lewat uji kebergantian'. Latihan: tulis jawaban lengkap untuk ∑ x^k/k³. Kunci: pusat 0, radius 1, interval [−1, 1] karena di x = −1 konvergen mutlak (∑ (−1)^k/k³) dan di x = 1 konvergen sebagai deret-p dengan p = 3 &gt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur urutan penulisan secara baku; kelengkapan unsurnya yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 11 dan menjadi bekal operasi deret Bab 12. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, himpunan latihan radius dan interval.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan interval tanpa alasan titik ujung sehingga jawabannya tidak dapat diperiksa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Operasi Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Setiap jawaban menuntut pemeriksaan dua suku pertama dan penyebutan daerah kekonvergenan hasilnya. Kedua hal itu menjadi bagian penilaian.</p>

  <details>
  <summary><h3>A. Latihan penjumlahan dan penggeseran indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan deret pangkat yang indeks awalnya berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Penyamaan indeks dalam memahami latihan penjumlahan dan penggeseran indeks</li>
    <li>Penentuan serta penerapan Penjumlahan koefisien secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Daerah hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan menuntut indeks yang sejajar. Pergeseran dilakukan lebih dahulu, lalu koefisien suku berpangkat sama dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan penjumlahan dan penggeseran indeks: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: geser salah satu deret, sejajarkan pangkatnya, jumlahkan koefisien, lalu tulis daerah dan dua suku pertamanya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k=0 x^k/k! + ∑ dari k=1 x^k/k! memberi koefisien 2/k! untuk k ≥ 1. Latihan: jumlahkan ∑ x^k dan ∑ dari k=1 x^k/2^k. Kunci: pisahkan suku k = 0 pada deret pertama sehingga ∑_{k=0}^∞ x^k + ∑_{k=1}^∞ x^k/2^k = 1 + ∑_{k=1}^∞ (1 + 1/2^k) x^k untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pergeseran yang mengubah pusat deret; hanya indeksnya yang bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, himpunan latihan manipulasi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan koefisien yang pangkatnya belum sejajar.</p>

  </details>

  <details>
  <summary><h3>B. Latihan perkalian deret sampai orde tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil kali dua deret sampai orde yang diminta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Orde yang diminta dalam memahami latihan perkalian deret sampai orde tertentu</li>
    <li>Penentuan serta penerapan Pengumpulan pangkat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali deret dihitung sampai orde tertentu dengan mengumpulkan semua pasangan yang jumlah pangkatnya tidak melebihi orde itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan perkalian deret sampai orde tertentu: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tetapkan orde, kalikan pasangan yang relevan, kumpulkan menurut pangkat, lalu periksa hasilnya pada satu titik. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + x + x²)(1 − x + x²) sampai orde 3 memberi 1 + x² + x⁴ yang dipotong pada x². Latihan: hitung (1 + x/2 + x²/8)(1 − x/2) sampai orde 3. Kunci: kumpulkan suku sampai orde 3: x⁰: 1; x¹: 1/2 − 1/2 = 0; x²: 1/8 − 1/4 = −1/8; x³: −1/16, sehingga hasilnya 1 − x²/8 − x³/16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan suku sisa; cukup suku sampai orde yang diminta.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal operasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang pasangan yang sebenarnya masih menyumbang pada orde yang diminta.</p>

  </details>

  <details>
  <summary><h3>C. Latihan turunan deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan deret pangkat dan menyesuaikan indeks hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Turunan suku dalam memahami latihan turunan deret</li>
    <li>Penentuan serta penerapan Pergeseran indeks secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius tetap dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan deret dilakukan suku demi suku dengan menurunkan pangkat dan mengalikan koefisien. Indeks hasilnya bergeser dan radiusnya tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan turunan deret: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: turunkan suku umumnya, sesuaikan indeks awal, tulis hasilnya, lalu periksa dua suku pertama. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ∑ x^k/k adalah ∑ x^{k−1} yang sama dengan 1/(1 − x). Latihan: turunkan ∑_{k=0}^∞ x^{2k+1}/(2k + 1) dan tulis tiga suku pertamanya. Kunci: d/dx(∑_{k=0}^∞ x^{2k+1}/(2k + 1)) = ∑_{k=0}^∞ x^{2k} = 1 + x² + x⁴ + ... = 1/(1 − x²) untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aturan turunan hasil kali pada deret; hanya turunan suku tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 Subbab A dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 soal latihan operasi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan deret tanpa mengalikan koefisien dengan pangkatnya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan integrasi deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan deret pangkat dan menentukan konstanta integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Integral suku dalam memahami latihan integrasi deret</li>
    <li>Penentuan serta penerapan Pembagi k + 1 secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Konstanta dari nilai di pusat dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi deret dilakukan suku demi suku dengan pembagi k + 1. Konstanta integrasi ditentukan dari nilai fungsi di pusat deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan integrasi deret: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: integrasikan suku umumnya, tentukan konstanta dari nilai di pusat, lalu tulis hasilnya beserta daerahnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral ∑ x^k memberi ∑ x^{k+1}/(k+1) yang bernilai 0 di pusat. Latihan: integrasikan ∑ x^k/3^k. Kunci: ∫_0^x (∑_{k=0}^∞ t^k/3^k) dt = ∑_{k=0}^∞ x^{k+1}/((k + 1)3^k) dengan konstanta integrasi 0 untuk |x| &lt; 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integrasi deret yang pusatnya bukan nol; pusat disamakan lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 Subbab B dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal penggeseran indeks dan turunan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta integrasi dari titik selain pusat deret.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membentuk deret fungsi baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih operasi yang tepat untuk memperoleh deret suatu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Fungsi yang dituju dalam memahami latihan membentuk deret fungsi baru</li>
    <li>Penentuan serta penerapan Operasi yang sesuai secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret fungsi baru dibentuk dari deret geometri dengan operasi yang sesuai bentuk fungsinya. Turunan untuk penyebut berpangkat, integrasi untuk logaritma, dan substitusi untuk bentuk tergeser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan membentuk deret fungsi baru: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuk fungsinya, pilih operasi, jalankan, lalu periksa hasilnya dengan ketunggalan koefisien. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x)² diperoleh lewat turunan ∑ x^k. Latihan: bentuk deret untuk ln(1 − x) lewat integrasi. Kunci: integrasikan −1/(1 − t) = −∑_{k=0}^∞ t^k dari 0 sampai x sehingga ln(1 − x) = −∑_{k=0}^∞ x^{k+1}/(k + 1) untuk |x| &lt; 1 (dan juga konvergen di x = −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai operasi gabungan lebih dari dua langkah dalam satu soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menyambung ke kesalahan umum Bab 13. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, himpunan latihan manipulasi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih operasi tanpa memeriksa hasilnya terhadap koefisien yang seharusnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum pada Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun, sehingga pembaca dapat kembali ke sumbernya.</p>

  <details>
  <summary><h3>A. Menyamakan radius dengan limit nisbah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan pembalikan nilai radius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Rumus R = 1/L dalam memahami menyamakan radius dengan limit nisbah</li>
    <li>Penentuan serta penerapan Pembalikan nilai secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius adalah kebalikan dari limit nisbah koefisien. Mengambil R sama dengan L membalik hasilnya, sehingga deret yang seharusnya beradius 2 dilaporkan beradius 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menyamakan radius dengan limit nisbah: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung L lebih dahulu, ambil kebalikannya, lalu periksa hasilnya dengan titik singular atau uji pada satu nilai x. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien 2^k memberi L = 2 sehingga R = 1/2, bukan 2. Latihan: perbaiki perhitungan R untuk koefisien 3^k. Kunci: dari uji rasio diperoleh L = 3|x| &lt; 1, sehingga radius konvergensinya R = 1/3, bukan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai rumus radius dari akar koefisien secara terpisah; rumusnya ekuivalen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 2 Subbab B dan menjadi peringatan pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, bagian kesalahan lazim pada deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan R = L sehingga seluruh interval menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Lupa memeriksa titik ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan pemeriksaan sampai titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Selang terbuka bukan jawaban akhir dalam memahami lupa memeriksa titik ujung</li>
    <li>Penentuan serta penerapan Pemeriksaan uji bilangan secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Penulisan selang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius hanya memberi selang terbuka. Tanpa pemeriksaan titik ujung, jawaban belum lengkap dan sering keliru pada batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada lupa memeriksa titik ujung: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis selang terbuka, substitusikan kedua titik ujung, periksa dengan uji bilangan, lalu susun notasi selang. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k berinterval [−1, 1), bukan (−1, 1). Latihan: lengkapi interval ∑ x^k/k². Kunci: pada ∑ x^k/k² diperoleh R = 1; di x = −1 dan x = 1 keduanya konvergen mutlak (deret-p dengan p = 2 &gt; 1), sehingga interval lengkapnya [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji rasio di titik ujung karena hasilnya tidak tegas di sana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 3 Subbab B sampai D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 catatan peringatan deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan selang terbuka sebagai jawaban akhir tanpa memeriksa batasnya.</p>

  </details>

  <details>
  <summary><h3>C. Menggeser indeks tanpa menyesuaikan pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesesuaian pangkat setelah pergeseran indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pergeseran indeks dalam memahami menggeser indeks tanpa menyesuaikan pangkat</li>
    <li>Penentuan serta penerapan Penyesuaian pangkat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan dua suku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran indeks menuntut penyesuaian pangkat dan koefisien sekaligus. Bila hanya indeksnya yang diubah, sukunya bergeser dan hasilnya salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menggeser indeks tanpa menyesuaikan pangkat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: geser indeksnya, sesuaikan pangkat dan koefisiennya, lalu periksa dua suku pertama hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k=1 x^k bukan sama dengan ∑ dari k=0 x^k. Latihan: perbaiki penulisan ∑ dari k=2 x^k dalam indeks mulai nol. Kunci: untuk k = 2 digeser ke j = k − 2 = 0 (jadi k = j + 2), penulisannya ∑_{j=0}^∞ x^{j+2}, bukan ∑_{j=0}^∞ x^j.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pergeseran ganda; satu pergeseran per langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 4 Subbab B dan Bab 6 Subbab A. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 peringatan pada operasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah indeks tanpa mengubah pangkat sehingga sukunya bergeser.</p>

  </details>

  <details>
  <summary><h3>D. Memakai hasil operasi di luar daerahnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa daerah kekonvergenan sebelum memakai hasil operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Daerah hasil operasi dalam memahami memakai hasil operasi di luar daerahnya</li>
    <li>Penentuan serta penerapan Irisan daerah secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Titik batas dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil operasi deret hanya berlaku di irisan daerah kedua deret. Memakainya di luar daerah itu menghasilkan kesimpulan yang tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada memakai hasil operasi di luar daerahnya: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan daerah hasil, periksa titik yang dipakai, lalu gunakan hasil operasi hanya bila titiknya di dalam daerah. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali dua deret beradius 1 hanya berlaku untuk |x| &lt; 1. Latihan: periksa keabsahan pemakaian di x = 1,5. Kunci: tidak sah memakai hasil operasi di x = 1,5 karena |1,5| &gt; 1 berada di luar radius konvergensi kedua deret.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kemungkinan hasil operasi berlaku lebih luas; kasus itu diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 4 Subbab D dan Bab 5 Subbab D. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, catatan kekeliruan mahasiswa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil operasi pada nilai x di luar radius tanpa pemeriksaan.</p>

  </details>

  <details>
  <summary><h3>E. Melupakan konstanta integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konstanta integrasi dari nilai di pusat deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Konstanta integrasi dalam memahami melupakan konstanta integrasi</li>
    <li>Penentuan serta penerapan Nilai di pusat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi deret pangkat menghasilkan konstanta yang ditentukan oleh nilai fungsi di pusat. Mengabaikannya membuat hasilnya meleset sebesar konstanta itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada melupakan konstanta integrasi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: integrasikan suku demi suku, tentukan konstanta dari nilai di pusat, lalu periksa hasilnya di satu titik. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral ∑ x^k adalah ∑ x^{k+1}/(k+1) yang bernilai 0 di pusat sehingga konstantanya nol. Latihan: tentukan konstanta untuk integral ∑_{k=0}^∞ (−1)^k (x − 1)^k dengan syarat awal F(1) = 0. Kunci: antiturunan umumnya adalah C + ∑_{k=0}^∞ (−1)^k (x − 1)^{k+1}/(k + 1); evaluasi di pusat x = 1 membuat seluruh suku deret bernilai 0 sehingga F(1) = C = 0 dan hasilnya ln(x) untuk 0 &lt; x &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integrasi dengan batas bawah bukan pusat; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada integrasi deret Bab 6 Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 catatan peringatan deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil integrasi tanpa konstanta sehingga nilainya di pusat tidak cocok.</p>

  </details>

  <details>
  <summary><h3>F. Menganggap daerah kekonvergenan tidak berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa perubahan radius setelah substitusi dan operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi berskala dalam memahami menganggap daerah kekonvergenan tidak berubah</li>
    <li>Penentuan serta penerapan Radius baru secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Perubahan titik ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi berskala mengubah radius, sedangkan pergeseran pusat tidak. Menerapkan aturan yang sama pada kedua operasi menimbulkan kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menganggap daerah kekonvergenan tidak berubah: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali jenis operasinya, hitung radius baru bila ada penskalaan, lalu periksa titik ujung barunya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (3x)^k memiliki radius 1/3, bukan 1. Latihan: tentukan radius ∑ (x − 1)^k/4^k. Kunci: syarat |(x − 1)/4| &lt; 1 memberi |x − 1| &lt; 4, sehingga pusat a = 1 dan radius konvergensinya R = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai substitusi yang mengubah bentuk koefisien secara rumit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 8 Subbab A dan C, lalu menutup rangkaian kesalahan umum pada Bab 13. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, bagian kesalahan lazim pada deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin radius deret asal setelah substitusi berskala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Peta Keputusan: Uji, Operasi, atau Pergeseran Indeks</h2></summary>

<p><strong>Catatan:</strong> Peta ini bersifat praktis dan tidak menambah teorema. Setiap cabang merujuk pada bab tempat langkah itu dibangun.</p>

  <details>
  <summary><h3>A. Membaca pertanyaan lebih dahulu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jenis pertanyaan sebelum memilih langkah pengerjaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pertanyaan radius dalam memahami membaca pertanyaan lebih dahulu</li>
    <li>Penentuan serta penerapan Pertanyaan fungsi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pertanyaan operasi dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal deret pangkat dapat menanyakan radius dan interval, fungsi asal dari deret, atau hasil suatu operasi. Jenis pertanyaan menentukan langkah pembuka yang paling hemat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada membaca pertanyaan lebih dahulu: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: baca pertanyaannya, klasifikasikan jenisnya, lalu pilih langkah pembuka yang sesuai. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan interval dimulai dari radius, sedangkan pertanyaan fungsi dimulai dari pengenalan deret geometri. Latihan: klasifikasikan lima soal pilihan sendiri. Kunci: (1) cari R dari ∑ x^k/k -&gt; jalur uji rasio/akar; (2) ekspansi 1/(1 + 2x) -&gt; jalur substitusi geometri; (3) deret x/(1−x)² -&gt; jalur turunan; (4) jumlahkan ∑_{k=0} dan ∑_{k=2} -&gt; jalur geser indeks; (5) ekspansi ln(1+x) -&gt; jalur integrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa satu urutan untuk soal gabungan; klasifikasi jenis soal menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan seluruh bab sebelumnya dan menjadi kerangka peta pada Subbab B. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, urutan pengerjaan soal deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai perhitungan sebelum memahami apa yang ditanyakan.</p>

  </details>

  <details>
  <summary><h3>B. Cabang uji: radius dan interval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji yang tepat untuk pertanyaan radius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Uji rasio untuk faktorial dalam memahami cabang uji: radius dan interval</li>
    <li>Penentuan serta penerapan Uji akar untuk pangkat k secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan radius diselesaikan dengan uji rasio atau uji akar pada koefisien, lalu dilanjutkan pemeriksaan titik ujung. Pemilihan uji bergantung bentuk koefisiennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada cabang uji: radius dan interval: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuk koefisiennya, pilih uji, hitung radius, lalu periksa kedua titik ujungnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien 1/k! memakai uji rasio, sedangkan koefisien (1/2)^k memakai uji akar. Latihan: pilih uji untuk koefisien (k/(k+1))^k. Kunci: pilih uji akar karena koefisien berpangkat k; lim (|(k/(k+1))^k x^k|)^{1/k} = |x|·lim k/(k+1) = |x| &lt; 1 memberi R = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemakaian kedua uji; satu uji yang sesuai dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum Bab 2 serta Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 strategi pada deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih uji akar pada koefisien berfaktorial sehingga perhitungannya berbelit.</p>

  </details>

  <details>
  <summary><h3>C. Cabang operasi: membentuk deret baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih operasi yang sesuai untuk membentuk deret fungsi baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi dalam memahami cabang operasi: membentuk deret baru</li>
    <li>Penentuan serta penerapan Turunan dan integrasi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Perkalian deret dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembentukan deret fungsi baru dimulai dari deret geometri, lalu dilanjutkan dengan operasi yang sesuai bentuk fungsi yang dituju.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada cabang operasi: membentuk deret baru: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuk fungsinya, pilih operasi, jalankan, lalu periksa hasilnya dengan ketunggalan koefisien. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penyebut berpangkat dua memakai turunan, logaritma memakai integrasi. Latihan: pilih operasi untuk memperoleh deret x/(1 − x²). Kunci: gunakan deret geometri 1/(1 − x²) = ∑_{k=0}^∞ x^{2k} untuk |x| &lt; 1, lalu kalikan dengan x sehingga x/(1 − x²) = ∑_{k=0}^∞ x^{2k+1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai operasi gabungan lebih dari dua langkah dalam satu soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum Bab 4 sampai Bab 8. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh pemilihan langkah pembuka.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih turunan untuk fungsi yang lebih mudah diperoleh lewat substitusi.</p>

  </details>

  <details>
  <summary><h3>D. Cabang pergeseran indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali soal yang memerlukan pergeseran indeks sebagai langkah pembuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Indeks tidak sejajar dalam memahami cabang pergeseran indeks</li>
    <li>Penentuan serta penerapan Penyesuaian pangkat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan suku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal yang memuat dua deret dengan indeks berbeda atau yang menuntut penulisan ulang hasil turunan memerlukan pergeseran indeks lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada cabang pergeseran indeks: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa indeks kedua deret, geser bila perlu, sejajarkan pangkatnya, lalu lanjutkan operasi yang dimaksud. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penjumlahan deret dengan indeks mulai 0 dan 1 memerlukan pergeseran. Latihan: sejajarkan indeks pada penjumlahan ∑ x^k dan ∑ dari k=2 x^k. Kunci: keluarkan dua suku awal deret pertama (1 + x), lalu gabungkan dari k = 2: 1 + x + ∑_{k=2}^∞ 2 x^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pergeseran yang mengubah pusat; hanya indeks yang bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan merangkum Bab 4 Subbab B. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ringkasan pengerjaan deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pergeseran indeks lalu menjumlahkan suku yang tidak sejajar.</p>

  </details>

  <details>
  <summary><h3>E. Menggabungkan cabang pada soal gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan dua cabang secara berurutan pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Urutan cabang dalam memahami menggabungkan cabang pada soal gabungan</li>
    <li>Penentuan serta penerapan Pencatatan langkah secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesimpulan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan menuntut lebih dari satu cabang, misalnya pergeseran indeks lalu integrasi. Urutan langkah harus dicatat agar hasilnya dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menggabungkan cabang pada soal gabungan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan cabang pertama, catat hasilnya, lanjutkan ke cabang kedua, lalu tutup dengan kesimpulan lengkap. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret untuk ln(1 + x) diperoleh lewat substitusi lalu integrasi. Latihan: bentuk deret untuk x²/(1 − x) dengan dua cabang. Kunci: mulai dari 1/(1 − x) = ∑_{k=0}^∞ x^k (|x| &lt; 1), lalu kalikan seluruh deret dengan x² sehingga x²/(1 − x) = ∑_{k=0}^∞ x^{k+2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membatasi jumlah cabang selama setiap langkah sah dan dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke tinjauan terpadu Bab 15. Sumber: Paul's Online Math Notes, *Calculus II — Power Series and Functions*, urutan pengerjaan soal deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke cabang kedua tanpa mencatat hasil cabang pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Tinjauan Terpadu Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar dapat ditelusuri kembali.</p>

  <details>
  <summary><h3>A. Peta bentuk dan radius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bentuk deret pangkat dengan cara penentuan radiusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pusat dan koefisien dalam memahami peta bentuk dan radius</li>
    <li>Penentuan serta penerapan Uji rasio dan uji akar secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius tak hingga dan nol dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius deret pangkat ditentukan oleh koefisiennya, bukan oleh pusatnya. Bentuk koefisien menentukan uji yang dipakai dan kemungkinan radius tak hingga atau nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada peta bentuk dan radius: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuk koefisien, pilih uji, hitung radius, lalu periksa kemungkinan kasus batasnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien berfaktorial di penyebut memberi radius tak hingga. Latihan: susun peta kecil untuk tiga bentuk koefisien. Kunci: tiga bentuk dasar: (1) c_k = r^k memberi R = 1/|r|; (2) c_k = 1/k! memberi R = ∞; (3) c_k = k! memberi R = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang contoh perhitungan; peta kaitannya yang ditampilkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 dan Bab 2 dalam bentuk peta. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, ringkasan radius dan operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pusat menentukan radius sehingga hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Peta interval dan titik ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan pemeriksaan titik ujung sebagai bagian wajib penentuan interval.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Selang terbuka dalam memahami peta interval dan titik ujung</li>
    <li>Penentuan serta penerapan Pemeriksaan uji bilangan secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Empat bentuk selang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval kekonvergenan selalu diperoleh dari radius ditambah hasil pemeriksaan dua titik ujung. Keempat bentuk selang yang mungkin muncul dari kombinasi hasil pemeriksaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada peta interval dan titik ujung: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan selang terbuka, periksa kedua ujungnya, lalu susun notasi selang yang sesuai. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k memberi selang setengah terbuka. Latihan: susun notasi untuk ∑ x^k/k². Kunci: untuk ∑ x^k/k², R = 1 dan kedua titik ujung x = ±1 konvergen, sehingga interval konvergensinya selang tertutup [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang prosedur pemeriksaan; rujukannya pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 3 dalam bentuk peta. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 ringkasan deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan salah satu titik ujung sehingga notasinya salah.</p>

  </details>

  <details>
  <summary><h3>C. Peta operasi deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih operasi deret yang sesuai dengan fungsi yang dituju.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Penjumlahan dan penggeseran dalam memahami peta operasi deret</li>
    <li>Penentuan serta penerapan Turunan dan integrasi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Perkalian deret dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi deret dipilih menurut bentuk fungsi yang dituju: penjumlahan untuk gabungan, turunan untuk penyebut berpangkat, integrasi untuk logaritma, dan perkalian untuk fungsi berbentuk hasil kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada peta operasi deret: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali bentuk fungsinya, pilih operasi, jalankan, lalu periksa hasilnya dengan ketunggalan koefisien. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi dengan penyebut (1 − x)² memakai turunan. Latihan: pilih operasi untuk arctan x. Kunci: mulai dari 1/(1 + t²) = ∑_{k=0}^∞ (−1)^k t^{2k} (|t| &lt; 1), lalu integrasikan suku demi suku dari 0 sampai x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai operasi gabungan lebih dari dua langkah dalam satu contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 4 sampai Bab 9 dalam bentuk peta. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ikhtisar deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih operasi tanpa memeriksa hasilnya pada koefisien pertama.</p>

  </details>

  <details>
  <summary><h3>D. Peta batas daerah dan singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai titik singular sebagai pemeriksaan radius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Jarak ke singular dalam memahami peta batas daerah dan singularitas</li>
    <li>Penentuan serta penerapan Radius hasil uji secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan silang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi rasional, jarak ke titik singular terdekat harus sama dengan radius hasil uji. Kesamaan ini menjadi pemeriksaan silang yang murah dan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada peta batas daerah dan singularitas: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung radius lewat uji, hitung jarak ke singular, lalu bandingkan kedua hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(4 − x) memberi radius 4 lewat kedua cara. Latihan: periksa radius 1/(1 + 2x) dengan kedua cara. Kunci: uji rasio pada ∑ (−2)^k x^k memberi R = 1/2; titik singular 1 + 2x = 0 di x = −1/2 juga berjarak 1/2 dari pusat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi nonrasional pada pemeriksaan silang ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 10 dalam bentuk peta. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, ikhtisar sifat utama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pemeriksaan silang pada fungsi yang bukan rasional.</p>

  </details>

  <details>
  <summary><h3>E. Ujian mandiri atas deret pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang tingkat penguasaannya sendiri dengan menjawab tiga pertanyaan baku pada satu deret pilihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pertanyaan radius dalam memahami ujian mandiri atas deret pangkat</li>
    <li>Penentuan serta penerapan Pertanyaan fungsi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pertanyaan operasi dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat penguasaan deret pangkat terbaca dari tiga jawaban: berapa radiusnya, fungsi apa yang diwakilinya, dan deret apa yang dihasilkan suatu operasi atasnya. Ketiga jawaban itu saling menguatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada ujian mandiri atas deret pangkat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: ambil satu deret, jawab tiga pertanyaan itu berurutan, lalu nilai kelengkapan alasan setiap jawaban. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ (x/2)^k jawabannya radius 2, fungsi 1/(1 − x/2), dan turunannya ∑ k x^{k−1}/2^k. Latihan: lakukan hal yang sama untuk ∑ (x − 1)^k/3^k. Kunci: pusat a = 1, radius R = 3 (selang (−2, 4)), mewakili fungsi 1/(1 − (x − 1)/3) = 3/(4 − x), dan turunannya ∑_{k=1}^∞ k(x − 1)^{k−1}/3^k untuk |x − 1| &lt; 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memberi kunci jawaban; penilaian dilakukan lewat kelengkapan alasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke jembatan deret Taylor Bab 16. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, ringkasan radius dan operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab radius dengan benar tetapi tidak dapat menyebut fungsi yang diwakilinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Jembatan ke Deret Taylor: Dari Koefisien ke Turunan Fungsi</h2></summary>

<p><strong>Catatan:</strong> Pembahasan berhenti pada bentuk koefisien. Sisa Taylor, batas galat, dan pemilihan orde menjadi isi Buku 32 Bab 7 dan Bab 8.</p>

  <details>
  <summary><h3>A. Dari deret ke turunan fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh turunan fungsi dari deret pangkatnya lewat penurunan suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Turunan deret dalam memahami dari deret ke turunan fungsi</li>
    <li>Penentuan serta penerapan Evaluasi di pusat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Hubungan berulang dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan deret pangkat memberi deret turunan fungsi itu di dalam radiusnya. Mengevaluasi hasilnya di pusat memberi nilai turunan fungsi di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada dari deret ke turunan fungsi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: turunkan deretnya, evaluasi di pusat, lalu catat nilai turunan yang diperoleh. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari ∑ x^k diperoleh f'(0) = 1 dan f''(0) = 2. Latihan: tentukan f'(0) dan f''(0) untuk ∑ x^k/k!. Kunci: pada ∑ x^k/k! koefisien c_1 = 1 dan c_2 = 1/2!, sehingga f'(0) = 1!·c_1 = 1 dan f''(0) = 2!·c_2 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan keabsahan penurunan deret; sifat itu dipakai dari Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan operasi turunan Bab 6 dan menjadi langkah pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Taylor Series*, penurunan koefisien dari turunan fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi turunan deret di titik selain pusat sehingga koefisiennya tidak langsung terbaca.</p>

  </details>

  <details>
  <summary><h3>B. Rumus koefisien dari turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun koefisien deret pangkat dari nilai turunan di pusat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Rumus c_k = f^{(k)}(a)/k! dalam memahami rumus koefisien dari turunan</li>
    <li>Penentuan serta penerapan Peran faktorial secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan dua koefisien dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien ke-k deret pangkat suatu fungsi adalah turunan ke-k di pusat dibagi k!. Faktorial muncul karena setiap penurunan menyisakan faktor pangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada rumus koefisien dari turunan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung turunan sampai orde yang diperlukan, evaluasi di pusat, bagi dengan faktorialnya, lalu susun deretnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^{2x} memberi c_k = 2^k/k!. Latihan: tentukan tiga koefisien pertama untuk f(x) = e^{−x}. Kunci: f(0) = 1 (c_0 = 1), f'(0) = −1 (c_1 = −1), dan f''(0) = 1 (c_2 = 1/2! = 1/2); tiga suku pertama adalah 1 − x + x²/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus umum untuk semua fungsi; cukup fungsi yang turunannya berpola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti jembatan ke Buku 32. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 jembatan ke deret Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi turunan dengan pangkat alih-alih dengan faktorialnya.</p>

  </details>

  <details>
  <summary><h3>C. Kecocokan dengan deret yang sudah dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa rumus koefisien memberi hasil yang sama dengan deret yang diperoleh lewat operasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Deret geometri dalam memahami kecocokan dengan deret yang sudah dikenal</li>
    <li>Penentuan serta penerapan Koefisien hasil rumus secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesamaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus koefisien harus memberi hasil yang sama dengan deret yang diperoleh lewat operasi pada Bab 7 sampai Bab 9. Kesamaan ini menjadi pemeriksaan konsistensi teori.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kecocokan dengan deret yang sudah dikenal: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan koefisien lewat rumus turunan, bandingkan dengan deret hasil operasi, lalu simpulkan kesesuaiannya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 1/(1 − x), rumus memberi c_k = 1 yang sama dengan deret geometri. Latihan: periksa 1/(1 + x) dengan kedua cara. Kunci: deret geometri 1/(1 + x) = ∑ (−1)^k x^k memberi c_k = (−1)^k; rumus turunan f^{(k)}(0) = (−1)^k k! juga memberi c_k = f^{(k)}(0)/k! = (−1)^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian ketunggalan; ketunggalan dipakai dari Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan memakai keunikan koefisien Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 dari deret pangkat ke Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ketidaksesuaian tanpa memeriksa ulang perhitungan turunannya.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi yang turunannya berpola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih fungsi yang turunannya membentuk pola sehingga koefisiennya mudah ditulis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pola berulang dalam memahami fungsi yang turunannya berpola</li>
    <li>Penentuan serta penerapan Pola berganti tanda secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pola berfaktorial dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi eksponen memiliki turunan yang berulang tanpa berubah, sinus dan kosinus berganti dengan pola empat, sedangkan fungsi rasional memberi pola berfaktorial. Pengenalan pola ini mempercepat penulisan koefisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada fungsi yang turunannya berpola: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung empat turunan pertama, kenali polanya, tulis koefisien umumnya, lalu periksa pada orde yang lebih tinggi. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = cos x memberi pola 1; 0; −1; 0; 1; ... pada koefisiennya. Latihan: tentukan pola koefisien untuk f(x) = sin x. Kunci: turunan sin x di 0 berpola 0, 1, 0, −1, 0, ..., sehingga koefisiennya c_0 = 0, c_1 = 1, c_2 = 0, c_3 = −1/3!, ..., hanya pangkat ganjil bertanda selang-seling.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan rumus koefisien dengan notasi indeks ganda; pola cukup dijelaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan pengembangan fungsi dasar pada Buku 32 Bab 3. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh koefisien dari turunan di pusat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pola dari dua turunan saja sehingga tandanya keliru pada orde berikutnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas Buku 31 dan sambutan Buku 32</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apa yang belum tercakup dan apa yang akan dibahas berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Yang sudah dibangun dalam memahami batas buku 31 dan sambutan buku 32</li>
    <li>Penentuan serta penerapan Yang belum dibahas secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Sambungan ke Buku 32 dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 31 sudah membangun bentuk, radius, interval, dan operasi deret pangkat beserta koefisien dari turunan. Yang belum dibahas adalah sisa Taylor, batas galat, dan pemilihan orde aproksimasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada batas buku 31 dan sambutan buku 32: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: daftar yang sudah dibahas, daftar yang belum, lalu hubungkan dengan judul bab pada Buku 32. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aproksimasi e dengan lima suku memerlukan batas galat yang baru dibahas pada Buku 32. Latihan: sebutkan dua pertanyaan yang belum terjawab oleh Buku 31. Kunci: (1) bagaimana merumuskan batas galat suku sisa Lagrange pada sembarang fungsi non-geometri; (2) bagaimana menentukan kapan deret Taylor konvergen tepat ke fungsi asalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjanjikan materi di luar cakupan Buku 32; rujukan dibatasi pada bab yang ada.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menutup Buku 31. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 dari deret pangkat ke Taylor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Buku 31 sudah menjawab pertanyaan ketelitian aproksimasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Aplikasi: Menjumlahkan Deret Terpotong dan Membaca Hasilnya</h2></summary>

<p><strong>Catatan:</strong> Batas galat yang dipakai hanya batas kasar dari deret geometri pembanding. Batas galat sisa Taylor yang lebih tajam menjadi isi Buku 32 Bab 7.</p>

  <details>
  <summary><h3>A. Menghitung nilai fungsi dari beberapa suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai fungsi pada satu titik lewat deret terpotong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi nilai x dalam memahami menghitung nilai fungsi dari beberapa suku</li>
    <li>Penentuan serta penerapan Jumlah beberapa suku secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Perbandingan dengan nilai acuan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai fungsi pada titik di dalam radius dapat dihitung dengan menjumlahkan beberapa suku deretnya. Ketelitiannya bergantung pada besar suku yang dibuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menghitung nilai fungsi dari beberapa suku: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: substitusikan x, hitung suku-suku berurutan, jumlahkan sampai suku yang cukup kecil, lalu bandingkan hasilnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − 0,1) dihitung lewat 1 + 0,1 + 0,01 + 0,001 = 1,111 dan nilai acuannya 1,1111. Latihan: hitung 1/(1 + 0,2) dengan empat suku. Kunci: 1/(1 + 0,2) ≈ 1 − 0,2 + 0,04 − 0,008 = 0,832 (nilai eksaknya 1/1,2 = 0,8333...).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ketelitian lebih dari empat angka; cukup beberapa suku pertama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan fungsi geometri Bab 7 dan menjadi contoh penerapan pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh penjumlahan deret terpotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai deret di luar radiusnya sehingga hasilnya menyimpang jauh.</p>

  </details>

  <details>
  <summary><h3>B. Batas galat lewat deret geometri pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi galat penjumlahan terpotong dengan deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Suku pertama yang dibuang dalam memahami batas galat lewat deret geometri pembanding</li>
    <li>Penentuan serta penerapan Rasio pembanding secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Batas galat dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila suku-suku setelah pemotongan dibatasi oleh deret geometri dengan rasio kurang dari 1, jumlah sisanya dibatasi oleh rumus jumlah geometri itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada batas galat lewat deret geometri pembanding: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan suku pertama sisa, tentukan rasionya, hitung batas jumlah geometrinya, lalu tuliskan batas galatnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 1/(1 − 0,1) sisa setelah empat suku dibatasi 0,0001/0,9 ≈ 0,00011. Latihan: batasi galat untuk 1/(1 + 0,2) dengan empat suku. Kunci: karena deretnya berganti tanda dan mengecil monoton, besar galat setelah 4 suku dibatasi oleh nilai mutlak suku ke-5, yakni (0,2)⁴ = 0,0016.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai batas sisa Taylor; batas geometri dianggap cukup untuk contoh pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar pembacaan hasil pada Subbab D. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 penerapan deret pangkat pada penjumlahan terpotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku terakhir sebagai batas galat tanpa memperhitungkan seluruh sisa.</p>

  </details>

  <details>
  <summary><h3>C. Memilih banyak suku untuk ketelitian tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan banyak suku yang diperlukan agar ketelitian yang diminta tercapai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Toleransi yang diminta dalam memahami memilih banyak suku untuk ketelitian tertentu</li>
    <li>Penentuan serta penerapan Batas galat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Banyak suku minimum dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak suku ditentukan dengan menyelesaikan ketaksamaan antara batas galat dan toleransi. Karena batas galat menurun seperti pangkat rasio, penambahan suku menurunkan galat dengan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada memilih banyak suku untuk ketelitian tertentu: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tetapkan toleransi, tulis batas galat sebagai fungsi banyak suku, selesaikan ketaksamaannya, lalu bulatkan ke atas. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 1/(1 − 0,1) toleransi 10⁻⁶ memerlukan enam suku. Latihan: tentukan banyak suku untuk toleransi 10⁻⁴ pada 1/(1 + 0,3). Kunci: suku ke-(n+1) bernilai (0,3)^n; uji n = 7 memberi 0,3^7 = 0,0002187 &gt; 10⁻⁴ dan n = 8 memberi 0,3^8 = 0,0000656 &lt; 10⁻⁴, jadi diperlukan 8 suku (indeks k = 0 sampai 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang suku-sukunya tidak menurun secara monoton.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi keterampilan inti bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 penjumlahan suku demi suku untuk nilai fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan penjumlahan saat suku terlihat kecil tanpa membandingkan dengan toleransi.</p>

  </details>

  <details>
  <summary><h3>D. Membaca hasil dan menafsirkan angkanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil penjumlahan terpotong beserta ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Angka yang dapat dipercaya dalam memahami membaca hasil dan menafsirkan angkanya</li>
    <li>Penentuan serta penerapan Pembulatan yang sesuai secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Penulisan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil penjumlahan terpotong hanya dapat dipercaya sampai angka tertentu sesuai batas galatnya. Menuliskan lebih banyak angka daripada yang dijamin termasuk menyesatkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada membaca hasil dan menafsirkan angkanya: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung batas galatnya, tentukan angka pertama yang tidak dijamin, lalu tulis hasil sampai angka sebelumnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 1,111 dengan galat di bawah 0,0002 ditulis 1,111 saja. Latihan: tulis hasil 1/(1 + 0,2) sampai angka yang dijamin. Kunci: jumlah 4 suku adalah 0,832 dengan galat di antara 0 dan +0,0016 (suku ke-5 positif), sehingga nilai eksaknya dijamin berada di [0,832; 0,8336] atau akurat hingga dua angka desimal 0,83.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan pembulatan formal; cukup angka yang dijamin oleh batas galat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C dan menjadi contoh pada latihan Bab 19. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh perhitungan nilai fungsi lewat beberapa suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan enam angka di belakang koma padahal galatnya di atas 10⁻³.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan lazim pada penjumlahan terpotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kekeliruan yang sering muncul pada penjumlahan deret terpotong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Memakai x di luar radius dalam memahami kesalahan lazim pada penjumlahan terpotong</li>
    <li>Penentuan serta penerapan Mengabaikan tanda suku secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Membandingkan dengan deret salah dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan tersering adalah memakai nilai x di luar radius dan mengabaikan tanda suku berganti yang memengaruhi arah galat. Keduanya menghasilkan angka yang tampak wajar tetapi salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kesalahan lazim pada penjumlahan terpotong: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: periksa posisi x terhadap radius, catat tanda suku, lalu bandingkan hasilnya dengan batas galat. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x) di x = 1,5 tidak dapat dihitung lewat deretnya. Latihan: periksa keabsahan pemakaian deret 1/(1 + x) di x = 2. Kunci: tidak sah, karena deret geometri 1/(1 + x) hanya konvergen untuk |x| &lt; 1, sedangkan x = 2 berada di luar selang konvergensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret dengan radius nol; contoh dibatasi pada deret beradius positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menyambung ke integrasi lewat deret Bab 18. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh penjumlahan deret terpotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret di luar radius lalu menyebut hasilnya sebagai nilai fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi: Menghitung Integral melalui Deret Pangkat</h2></summary>

<p><strong>Catatan:</strong> Batas galat taksiran integral memakai batas deret pembanding. Penurunan batas galat yang lebih tajam disimpan untuk Buku 32 Bab 8.</p>

  <details>
  <summary><h3>A. Kapan deret pangkat menolong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integral yang lebih mudah dihitung lewat deret daripada lewat antiturunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral tanpa antiturunan elementer</li>
    <li>Penentuan serta penerapan Integran berbentuk fungsi baku secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pilihan metode dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat menolong bila integran memiliki deret yang mudah diperoleh tetapi antiturunannya tidak elementer, misalnya e^{−x²} atau sin(x)/x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kapan deret pangkat menolong: (1) nyatakan integran sebagai deret pangkat di dalam selang kekonvergenan; (2) jalankan prosedur inti: periksa antiturunannya, bila tidak elementer cari deret integrannya, integrasikan suku demi suku, lalu jumlahkan. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ e^{−x²} dx tidak elementer tetapi dapat dihitung lewat deret. Latihan: tentukan cara untuk ∫ sin(x)/x dx. Kunci: ekspansikan sin x = ∑_{k=0}^∞ (−1)^k x^{2k+1}/(2k+1)!, bagi dengan x sehingga sin(x)/x = ∑_{k=0}^∞ (−1)^k x^{2k}/(2k+1)!, lalu integrasikan suku demi suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai metode numerik lain; perbandingan metode menjadi isi Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan integrasi deret Bab 6 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh integral tanpa antiturunan elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan antiturunan elementer pada integran yang tidak memilikinya.</p>

  </details>

  <details>
  <summary><h3>B. Membentuk deret integran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret pangkat untuk integran sebelum diintegrasikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi ke deret baku dalam memahami membentuk deret integran</li>
    <li>Penentuan serta penerapan Penggeseran pusat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Daerah berlakunya dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret integran diperoleh dari deret baku lewat substitusi, misalnya e^{−x²} dari deret e^u dengan u = −x². Daerah berlakunya mengikuti substitusi itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada membentuk deret integran: (1) nyatakan integran sebagai deret pangkat di dalam selang kekonvergenan; (2) jalankan prosedur inti: pilih deret baku, tentukan substitusinya, tulis deret integrannya, lalu periksa daerah berlakunya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e^{−x²} = ∑ (−1)^k x^{2k}/k! yang berlaku untuk semua x. Latihan: susun deret untuk cos(x²). Kunci: substitusi u = x² pada cos u = ∑_{k=0}^∞ (−1)^k u^{2k}/(2k)! menghasilkan cos(x²) = ∑_{k=0}^∞ (−1)^k x^{4k}/(2k)! untuk semua x real.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret dengan pusat bukan nol pada integran; pusatnya nol.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah pertama perhitungan. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh ∫ e^{−x²} dx lewat deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan x² tanpa menyesuaikan pangkat pada deret bakunya.</p>

  </details>

  <details>
  <summary><h3>C. Integrasi suku demi suku pada integral tentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral tentu lewat integrasi deret suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Integrasi setiap suku dalam memahami integrasi suku demi suku pada integral tentu</li>
    <li>Penentuan serta penerapan Batas integrasi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Penjumlahan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu dihitung dengan mengintegrasikan setiap suku deret pada batas yang diberikan, lalu menjumlahkan hasilnya. Batas harus berada di dalam daerah kekonvergenan deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada integrasi suku demi suku pada integral tentu: (1) nyatakan integran sebagai deret pangkat di dalam selang kekonvergenan; (2) jalankan prosedur inti: integrasikan suku umumnya, terapkan batasnya, jumlahkan beberapa suku, lalu periksa besar sukunya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1 e^{−x²} dx = 1 − 1/3 + 1/10 − 1/42 + ... ≈ 0,7429, sedangkan nilai acuannya 0,7468. Latihan: hitung dua suku berikutnya. Kunci: dua suku berikutnya adalah +x⁹/(9·4!) = +1/216 ≈ +0,00463 dan −x¹¹/(11·5!) = −1/1.320 ≈ −0,00076.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan rumus umum suku hasil integrasi secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan memakai integrasi suku demi suku Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 integrasi deret pangkat untuk integral sulit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas di luar daerah kekonvergenan deret.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir nilai integral dan batas galatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai integral tentu beserta batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Suku pertama yang dibuang dalam memahami menaksir nilai integral dan batas galatnya</li>
    <li>Penentuan serta penerapan Batas galat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemilihan banyak suku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat taksiran integral dibatasi oleh jumlah suku-suku yang dibuang setelah penghentian. Untuk deret berganti tanda, batasnya adalah suku pertama yang dibuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menaksir nilai integral dan batas galatnya: (1) nyatakan integran sebagai deret pangkat di dalam selang kekonvergenan; (2) jalankan prosedur inti: hentikan pada suku ke-N, ambil suku berikutnya sebagai batas galat, lalu tulis hasil beserta batasnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1 e^{−x²} dx dengan empat suku memberi 0,7429 dengan galat di bawah 0,005, dan suku kelima menurunkan galat ke bawah 0,0008 (yakni 1/1.320 ≈ 0,00076). Latihan: tentukan banyak suku agar galat di bawah 10⁻⁴. Kunci: pada deret berganti tanda ini, suku ke-5 bernilai 1/216 ≈ 0,00463 dan suku ke-6 bernilai 1/1.320 ≈ 0,00076, sedangkan suku ke-7 bernilai 1/(13·720) = 1/9360 ≈ 0,000107 dan suku ke-8 bernilai 1/(15·5040) = 1/75600 &lt; 10⁻⁴; jadi diperlukan 7 suku (k = 0 sampai 6) untuk menjamin galat &lt; 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai batas galat integral secara umum; batas deret berganti dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi keterampilan inti bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 integrasi deret untuk integral tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku terakhir yang dijumlahkan sebagai batas galat.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan hasil integral sebagai deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan antiturunan dalam bentuk deret beserta konstanta integrasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk deret antiturunan dalam memahami menuliskan hasil integral sebagai deret</li>
    <li>Penentuan serta penerapan Konstanta integrasi secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Daerah berlaku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Antiturunan yang tidak elementer dapat ditulis sebagai deret pangkat ditambah konstanta. Konstanta ditentukan oleh nilai antiturunan di titik acuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada menuliskan hasil integral sebagai deret: (1) nyatakan integran sebagai deret pangkat di dalam selang kekonvergenan; (2) jalankan prosedur inti: integrasikan deretnya, tentukan konstanta dari nilai di titik acuan, lalu tulis hasilnya beserta daerahnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ e^{−x²} dx = ∑ (−1)^k x^{2k+1}/((2k+1) k!) dengan konstanta nol di titik asal. Latihan: tulis antiturunan sin(x)/x sebagai deret. Kunci: ∫_0^x (sin t)/t dt = ∑_{k=0}^∞ (−1)^k x^{2k+1}/((2k + 1)·(2k + 1)!) dengan konstanta integrasi 0 di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan antiturunan dalam fungsi khusus; bentuk deret dianggap jawaban akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung ke latihan lintas topik Bab 19. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh integral tanpa antiturunan elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan konstanta integrasi sehingga nilai di titik acuan tidak cocok.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Latihan Aplikasi Lintas Topik: Operasi, Radius, dan Sisa Deret</h2></summary>

<p><strong>Catatan:</strong> Setiap latihan menuntut lebih dari satu langkah, dan jawaban dinilai lengkap hanya bila ketiga unsur itu disebut.</p>

  <details>
  <summary><h3>A. Latihan membentuk deret lalu menentukan radiusnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk deret suatu fungsi dan sekaligus menentukan radiusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pembentukan deret dalam memahami latihan membentuk deret lalu menentukan radiusnya</li>
    <li>Penentuan serta penerapan Radius hasil secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan dua suku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah deret dibentuk lewat operasi, radiusnya ditentukan dari deret hasilnya, bukan disalin dari deret asal bila terjadi penskalaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan membentuk deret lalu menentukan radiusnya: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: bentuk deretnya, tentukan radius hasilnya, periksa dua suku pertamanya, lalu tulis kesimpulan lengkap. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − 2x) memberi deret ∑ 2^k x^k dengan radius 1/2. Latihan: bentuk deret 1/(1 + 3x) dan tentukan radiusnya. Kunci: 1/(1 + 3x) = ∑_{k=0}^∞ (−1)^k 3^k x^k dengan syarat |−3x| &lt; 1 sehingga radius konvergensinya R = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan titik ujung pada setiap latihan; fokusnya pada radius.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 7, Bab 8, dan Bab 2 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, himpunan latihan aplikasi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin radius deret asal setelah substitusi berskala.</p>

  </details>

  <details>
  <summary><h3>B. Latihan operasi deret dengan pemeriksaan ketunggalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai ketunggalan koefisien untuk memeriksa hasil operasi deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Hasil operasi dalam memahami latihan operasi deret dengan pemeriksaan ketunggalan</li>
    <li>Penentuan serta penerapan Perbandingan koefisien secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Perbaikan langkah dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil operasi deret diperiksa dengan membandingkan koefisiennya terhadap deret acuan. Ketidaksesuaian menandakan kekeliruan pada langkah operasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan operasi deret dengan pemeriksaan ketunggalan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung hasil operasi, bandingkan tiga koefisien pertama dengan deret acuan, lalu perbaiki bila ada ketidaksesuaian. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil kali ∑ x^k dengan (1 − x) harus memberi koefisien positif pertama nol. Latihan: periksa hasil kali ∑ x^k dengan (1 − 2x). Kunci: (∑_{k=0}^∞ x^k)(1 − 2x) = 1 + ∑_{k=1}^∞ (1 − 2) x^k = 1 − x − x² − x³ − ... untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemeriksaan seluruh koefisien; tiga koefisien pertama dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 dan Bab 9 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 soal aplikasi deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil operasi yang hanya cocok pada satu koefisien.</p>

  </details>

  <details>
  <summary><h3>C. Latihan integral tentu dan penaksiran sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral tentu lewat deret dan menaksir sisanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Integrasi deret dalam memahami latihan integral tentu dan penaksiran sisa</li>
    <li>Penentuan serta penerapan Batas galat secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Banyak suku dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral tentu lewat deret dihitung dengan mengintegrasikan suku demi suku, lalu sisa taksirannya dibatasi oleh suku pertama yang dibuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan integral tentu dan penaksiran sisa: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: integrasikan deretnya, hitung beberapa suku, tentukan batas galatnya, lalu tulis hasil beserta batasnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 0 sampai 1/2 e^{−x²} dx dihitung tiga suku dengan galat di bawah 0,0003. Latihan: hitung integral yang sama dengan empat suku. Kunci: empat suku untuk ∫_0^{1/2} (1 − x² + x⁴/2 − x⁶/6) dx memberi 1/2 − 1/24 + 1/320 − 1/5376 ≈ 0,46127 dengan batas galat di bawah suku ke-5 yaitu (1/2)⁹/(9·24) ≈ 0,000009.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan rumus antiturunan umum; bentuk deret dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 18 dan Bab 17 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal aplikasi gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil integral tanpa batas galat sehingga ketelitiannya tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>D. Latihan memilih representasi yang paling hemat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih representasi deret yang paling sedikit memerlukan suku untuk ketelitian tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Kecepatan penurunan suku dalam memahami latihan memilih representasi yang paling hemat</li>
    <li>Penentuan serta penerapan Banyak suku secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pilihan akhir dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa representasi dapat memberi nilai yang sama dengan banyak suku berbeda. Representasi dengan penurunan suku tercepat dipilih agar perhitungan lebih hemat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan memilih representasi yang paling hemat: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: bandingkan penurunan suku tiap representasi, hitung banyak suku yang diperlukan, lalu pilih yang paling hemat. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai 1/(1 − 0,1) memerlukan empat suku, sedangkan bentuk lain mungkin memerlukan lebih banyak. Latihan: bandingkan dua representasi untuk nilai yang sama. Kunci: misalnya untuk menghitung 1/0,9: deret pusat 0 di x = 0,1 memberi rasio 0,1 (4 suku sudah galat ~10⁻⁴), jauh lebih hemat daripada deret berpusat di −1 dengan rasio |1,1/2| = 0,55.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi secara khusus; perbandingan dibatasi pada suku-suku awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 17 dalam bentuk soal perbandingan. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal aplikasi bertingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih representasi dengan suku terbesar pada awal tanpa memeriksa penurunannya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menulis laporan perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan laporan perhitungan deret yang memuat semua unsur penting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Struktur laporan dalam memahami latihan menulis laporan perhitungan</li>
    <li>Penentuan serta penerapan Alasan langkah secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Batas galat dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan perhitungan memuat fungsi yang dihitung, deret yang dipakai, radius atau daerah berlakunya, hasil, dan batas galatnya. Struktur ini membuat hasil dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada latihan menulis laporan perhitungan: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tulis fungsinya, deretnya, daerah berlakunya, hasil, dan batas galatnya, lalu periksa kelengkapan unsurnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk 1/(1 − 0,1) memuat deret geometri, radius 1, empat suku, dan batas galat 0,00011. Latihan: susun laporan untuk 1/(1 + 0,2). Kunci: deret 1/(1 + x) = ∑ (−1)^k x^k, radius R = 1, jumlah 4 suku di x = 0,2 adalah 1 − 0,2 + 0,04 − 0,008 = 0,832 dengan batas galat mutlak ≤ (0,2)⁴ = 0,0016.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; kelengkapan unsur yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20. Sumber: Paul's Online Math Notes, *Calculus II — Applications of Series*, himpunan latihan aplikasi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa menyebut daerah berlaku dan batas galatnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menganalisis Deret Pangkat Berbagai Bentuk</h2></summary>

<p><strong>Catatan:</strong> Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; yang disediakan adalah langkah kerja dan pemeriksaan.</p>

  <details>
  <summary><h3>A. Kasus koefisien berbentuk rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis deret pangkat dengan koefisien berbentuk pecahan rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien k/(k+1) dalam memahami kasus koefisien berbentuk rasional</li>
    <li>Penentuan serta penerapan Radius 1 secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien berbentuk pecahan rasional biasanya memberi radius 1 karena limit nisbahnya menuju 1. Titik ujungnya diperiksa dengan uji deret bilangan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus koefisien berbentuk rasional: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung nisbah koefisiennya, tentukan radius, tulis selang terbuka, lalu periksa kedua titik ujungnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ k x^k/(k + 1) memiliki radius 1 dan divergen di kedua titik ujung. Latihan: tentukan interval ∑ x^k/(2k + 1). Kunci: R = 1; di x = −1 menjadi ∑ (−1)^k/(2k + 1) (konvergen via uji kebergantian) dan di x = 1 menjadi ∑ 1/(2k + 1) (divergen via uji banding limit terhadap ∑ 1/k), interval [−1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan nilai jumlah; hanya intervalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 2 dan Bab 3 dalam satu kasus. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, studi kasus radius dan operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik ujung konvergen hanya karena koefisiennya menuju 1.</p>

  </details>

  <details>
  <summary><h3>B. Kasus koefisien berfaktorial ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis deret dengan koefisien yang memuat hasil kali dua faktorial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Nisbah faktorial ganda dalam memahami kasus koefisien berfaktorial ganda</li>
    <li>Penentuan serta penerapan Pembatalan berlapis secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Radius dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien dengan dua faktorial memerlukan pembatalan berlapis pada nisbahnya. Hasilnya biasanya berupa radius berhingga yang dapat diperiksa dengan batas singular.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus koefisien berfaktorial ganda: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: susun nisbahnya, batalkan faktor satu per satu, hitung limitnya, lalu tentukan radiusnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koefisien 1/(k!(k+1)!) memberi radius tak hingga karena nisbahnya menuju 0. Latihan: tentukan radius deret dengan koefisien k!/(2k)!. Kunci: uji rasio memberi lim ((k+1)/(2k+2)(2k+1))|x| = lim |x|/(4k + 2) = 0 untuk setiap x real, sehingga R = ∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan rumus tertutup untuk koefisien; nisbahnya yang dihitung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 2 Subbab D dan Bab 11 Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 soal analisis deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan faktorial yang indeksnya berbeda sehingga koefisien hasilnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Kasus fungsi rasional berpusat bukan nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis fungsi rasional yang deretnya berpusat di titik selain nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Pergeseran pusat dalam memahami kasus fungsi rasional berpusat bukan nol</li>
    <li>Penentuan serta penerapan Radius dari jarak singular secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Titik ujung dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rasional berpusat di a memiliki radius sebesar jarak ke titik singularnya. Deretnya diperoleh lewat substitusi x − a pada bentuk baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus fungsi rasional berpusat bukan nol: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan titik singular, hitung jaraknya ke pusat, tulis deretnya lewat substitusi, lalu periksa titik ujungnya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(3 − x) berpusat di 1 memiliki radius 2 dan deret ∑ (x − 1)^k/2^{k+1}. Latihan: tentukan deret dan radius 1/(4 + x) berpusat di −1. Kunci: tulis 4 + x = 3 + (x + 1) = 3(1 + (x + 1)/3), sehingga deretnya ∑_{k=0}^∞ (−1)^k (x + 1)^k/3^{k+1} dengan radius R = 3 (selang (−4, 2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pusat yang berimpit dengan singularitas; kasus itu tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 8 dan Bab 10 dalam satu kasus. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal analisis gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung radius dari pusat nol padahal deretnya berpusat di titik lain.</p>

  </details>

  <details>
  <summary><h3>D. Kasus deret yang berasal dari integrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali fungsi asal deret yang diperoleh lewat integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Bentuk pembagi k + 1 dalam memahami kasus deret yang berasal dari integrasi</li>
    <li>Penentuan serta penerapan Pengenalan logaritma secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan di pusat dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan pembagi k + 1 biasanya berasal dari integrasi deret geometri. Fungsinya sering memuat logaritma, dan nilainya di pusat menentukan konstanta integrasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus deret yang berasal dari integrasi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: kenali pembagi k + 1, susun turunannya, integrasikan kembali, lalu tentukan konstanta dari nilai di pusat. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^{k+1}/(k+1) sama dengan −ln(1 − x) untuk |x| &lt; 1. Latihan: kenali fungsi dari ∑ x^{k+1}/((k+1)2^k). Kunci: tulis sebagai 2 ∑_{k=0}^∞ (x/2)^{k+1}/(k + 1) = −2 ln(1 − x/2) untuk −2 ≤ x &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas antiturunan yang bukan elementer; contoh dibatasi pada logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 6 dan Bab 18 dalam satu kasus. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal bertingkat analisis deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta integrasi dari titik selain pusat deret.</p>

  </details>

  <details>
  <summary><h3>E. Kasus deret yang menuntut dua operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan deret yang memerlukan substitusi lalu turunan atau integrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Substitusi lebih dahulu dalam memahami kasus deret yang menuntut dua operasi</li>
    <li>Penentuan serta penerapan Operasi kedua secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Pemeriksaan hasil dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian deret memerlukan dua operasi berurutan, misalnya substitusi untuk mendapat bentuk baku lalu turunan untuk menaikkan pangkat penyebutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus deret yang menuntut dua operasi: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: tentukan operasi pertama, catat hasilnya, jalankan operasi kedua, lalu periksa hasilnya pada dua suku pertama. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 − x)² diperoleh lewat turunan, dan 1/(1 − 2x)² lewat substitusi lalu turunan. Latihan: bentuk deret untuk x/(1 − x)³. Kunci: turunkan dua kali 1/(1 − x) = ∑ x^k sehingga 2/(1 − x)³ = ∑_{k=2}^∞ k(k − 1) x^{k−2}, lalu bagi 2 dan kalikan x: x/(1 − x)³ = ∑_{k=1}^∞ (k(k + 1)/2) x^k untuk |x| &lt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membatasi jumlah operasi selama setiap langkah sah dan hasilnya diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 5, Bab 6, dan Bab 8 dalam satu kasus. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, studi kasus radius dan operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan operasi kedua tanpa memeriksa hasil operasi pertama.</p>

  </details>

  <details>
  <summary><h3>F. Kasus penentuan interval lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jawaban interval lengkap dengan alasan tiap titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Radius dalam memahami kasus penentuan interval lengkap</li>
    <li>Penentuan serta penerapan Dua titik ujung secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Penulisan alasan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban interval lengkap memuat radius, selang terbuka, hasil pemeriksaan tiap titik ujung, dan uji yang dipakai. Tanpa alasan, jawaban tidak dapat diperiksa ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus penentuan interval lengkap: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung radius, tulis selang terbuka, periksa tiap ujung dengan uji bilangan, lalu tulis interval beserta alasannya. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x − 1)^k/(k 2^k) memiliki interval [−1, 3). Latihan: tentukan interval lengkap ∑ (x + 2)^k/k². Kunci: pusat −2 dan R = 1 memberi selang terbuka (−3, −1); di x = −3 dan x = −1 keduanya konvergen mutlak sebagai deret-p (p = 2 &gt; 1), interval [−3, −1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan ulang prosedur; kelengkapan alasan yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 3 dan Bab 11 dalam satu kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 soal analisis deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan interval tanpa menyebut uji yang dipakai di titik ujungnya.</p>

  </details>

  <details>
  <summary><h3>G. Kasus pemeriksaan hasil dengan singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai titik singular sebagai pemeriksaan hasil radius pada kasus fungsi rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Radius hasil uji dalam memahami kasus pemeriksaan hasil dengan singularitas</li>
    <li>Penentuan serta penerapan Jarak singular secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Kesimpulan pemeriksaan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi rasional, radius hasil uji harus sama dengan jarak ke titik singular terdekat. Ketidaksesuaian menandakan kekeliruan perhitungan yang harus ditelusuri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kasus pemeriksaan hasil dengan singularitas: (1) identifikasi bentuk baku deret, pusat a, dan koefisien c_k; (2) jalankan prosedur inti: hitung radius lewat uji, hitung jarak singular, bandingkan, lalu telusuri bila hasilnya berbeda. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(5 − x) memberi radius 5 lewat kedua cara. Latihan: periksa radius 1/(2 + 3x) dengan kedua cara. Kunci: uji rasio pada ∑ (−3/2)^k x^k/2 memberi R = 2/3; titik singular 2 + 3x = 0 di x = −2/3 berjarak 2/3 dari pusat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai fungsi nonrasional pada pemeriksaan ini; keterbatasannya ditegaskan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 10 dan Bab 11 serta menutup Bab 20. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal analisis gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima radius hasil uji tanpa memeriksa kemungkinan kekeliruan hitung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Perbandingan Deret Pangkat dan Deret Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini bersifat membandingkan dan tidak menambah alat baru. Seluruh rujukan diarahkan ke bab tempat sifat itu dibangun.</p>

  <details>
  <summary><h3>A. Persamaan: keduanya deret fungsi suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sifat yang dimiliki deret pangkat bersama deret umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Jumlah parsial dalam memahami persamaan: keduanya deret fungsi suku</li>
    <li>Penentuan serta penerapan Uji kekonvergenan secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Sifat kelinieran dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat adalah deret fungsi, sehingga jumlah parsial, uji kekonvergenan, dan sifat kelinieran dari Buku 30 tetap berlaku. Perbedaannya terletak pada bentuk suku dan struktur daerahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada persamaan: keduanya deret fungsi suku: (1) identifikasi kelas deret yang dibandingkan serta bentuk domainnya; (2) jalankan prosedur inti: perlakukan deret pangkat sebagai deret fungsi, lalu terapkan uji yang sesuai pada titik atau selang tertentu. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k diuji dengan uji rasio sebagai deret bilangan pada x tetap. Latihan: uji ∑ x^k/2^k di x = 1. Kunci: di x = 1 deret menjadi ∑ 1/2^k, merupakan deret geometri dengan r = 1/2 &lt; 1 sehingga konvergen dengan jumlah 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang uji dari Buku 30; uji itu dipakai sebagai alat pinjaman.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret fungsi Buku 30 Bab 18 dan menjadi kerangka perbandingan. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, catatan perbedaan deret pangkat dan deret bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret pangkat memerlukan uji yang sama sekali berbeda dari deret bilangan.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan: daerah kekonvergenan berupa selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa deret pangkat memiliki daerah kekonvergenan berbentuk selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Selang berpusat di a dalam memahami perbedaan: daerah kekonvergenan berupa selang</li>
    <li>Penentuan serta penerapan Radius seragam secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Deret umum tanpa struktur itu dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah kekonvergenan deret pangkat selalu berbentuk selang berpusat di a dengan radius R. Deret fungsi umum tidak memiliki jaminan bentuk daerah seperti itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perbedaan: daerah kekonvergenan berupa selang: (1) identifikasi kelas deret yang dibandingkan serta bentuk domainnya; (2) jalankan prosedur inti: tentukan pusat dan radiusnya, tulis selangnya, lalu bandingkan dengan deret fungsi umum yang daerahnya sembarang. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret ∑ x^k/k² konvergen pada selang [−1, 1]. Latihan: bandingkan dengan deret fungsi yang daerahnya hanya titik rasional. Kunci: daerah kekonvergenan deret pangkat selalu berbentuk titik tunggal, selang terbatas, atau seluruh garis real (terhubung), sedangkan deret fungsi umum bisa konvergen hanya pada himpunan titik terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret fungsi dengan daerah yang lebih rumit daripada selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi pembeda utama bab ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 perbandingan deret pangkat dan deret umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap deret fungsi memiliki daerah berbentuk selang.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan: operasi yang dijamin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan operasi mana yang dijamin pada deret pangkat tetapi tidak pada deret umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan dan integrasi suku demi suku</li>
    <li>Penentuan serta penerapan Penukaran di dalam radius secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Deret umum tanpa jaminan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret pangkat, turunan dan integrasi suku demi suku dijamin di dalam radius. Pada deret fungsi umum, penukaran seperti itu tidak dijamin tanpa syarat tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perbedaan: operasi yang dijamin: (1) identifikasi kelas deret yang dibandingkan serta bentuk domainnya; (2) jalankan prosedur inti: periksa apakah deretnya deret pangkat, bila ya operasi penukaran boleh dipakai di dalam radius. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turunan ∑ x^k sah untuk |x| &lt; 1, sedangkan deret fungsi umum belum tentu. Latihan: jelaskan mengapa sifat ini memudahkan perhitungan. Kunci: di dalam selang terbuka |x − a| &lt; R, turunan dan integral deret pangkat dijamin sah suku demi suku tanpa perlu membuktikan kekonvergenan seragam dari awal pada tiap soal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat keseragaman secara teknis; jaminan di dalam radius dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai operasi Bab 6. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 kedudukan deret pangkat di antara deret lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar turunan dan penjumlahan pada deret fungsi umum tanpa syarat.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan: ketunggalan koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa ketunggalan koefisien hanya berlaku pada deret pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Koefisien tunggal dalam memahami perbedaan: ketunggalan koefisien</li>
    <li>Penentuan serta penerapan Dasar deret Taylor secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Deret umum tanpa jaminan dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat suatu fungsi memiliki koefisien tunggal, sehingga fungsi dan deretnya saling menentukan. Deret fungsi umum tidak memiliki sifat ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada perbedaan: ketunggalan koefisien: (1) identifikasi kelas deret yang dibandingkan serta bentuk domainnya; (2) jalankan prosedur inti: bandingkan koefisien dua deret pangkat, lalu simpulkan kesamaannya bila fungsinya sama. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua penulisan 1/(1 − x) sebagai deret pangkat harus memiliki koefisien sama. Latihan: jelaskan akibatnya pada penentuan deret Taylor. Kunci: karena representasi deret pangkat tunggal, koefisien c_k harus selalu sama dengan f^{(k)}(a)/k! sehingga deret Taylor suatu fungsi bersifat unik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan ketunggalan; buktinya dirujuk pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai keunikan Bab 9. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Power Series*, perbandingan sifat deret pangkat dan deret umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kesamaan koefisien pada deret fungsi umum.</p>

  </details>

  <details>
  <summary><h3>E. Kedudukan deret pangkat di antara deret lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan deret pangkat di antara deret bilangan, deret fungsi umum, dan deret Fourier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep dan peran Deret bilangan dalam memahami kedudukan deret pangkat di antara deret lain</li>
    <li>Penentuan serta penerapan Deret fungsi umum secara konsisten pada perhitungan</li>
    <li>Pemeriksaan syarat domain dan keterbatasan Deret Fourier dalam penyelesaian soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat berada di antara deret bilangan dan deret fungsi umum: ia deret fungsi dengan struktur sangat teratur. Deret Fourier memiliki struktur lain dan dibahas pada Buku 34.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan pada kedudukan deret pangkat di antara deret lain: (1) identifikasi kelas deret yang dibandingkan serta bentuk domainnya; (2) jalankan prosedur inti: urutkan jenis deret dari yang paling khusus ke paling umum, tempatkan deret pangkat, lalu tandai ciri pembeda tiap tingkat. (3) nyatakan syarat domain |x − a| &lt; R atau hasil uji titik ujung secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret bilangan adalah kasus khusus, deret pangkat lebih umum, deret Fourier memakai basis trigonometri. Latihan: tempatkan deret Taylor dalam urutan itu. Kunci: deret Taylor merupakan kelas khusus deret pangkat yang koefisiennya dibangun langsung dari turunan fungsi di pusat, sehingga urutannya: deret bilangan ⊂ deret pangkat (termasuk deret Taylor) ⊂ deret fungsi umum.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret Fourier secara teknis; hanya kedudukannya yang disebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 21 dan menutup Buku 31. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, catatan perbedaan deret pangkat dan deret bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan deret pangkat sebagai kasus paling umum dari semua deret fungsi.</p>

  </details>

</details>
