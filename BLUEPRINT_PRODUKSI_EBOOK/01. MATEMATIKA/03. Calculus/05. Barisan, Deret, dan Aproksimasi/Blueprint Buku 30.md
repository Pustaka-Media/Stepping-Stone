<h1>Deret Tak Hingga dan Uji Konvergensi</h1>

<p><strong>Catatan:</strong> Batas: deret tak hingga beserta seluruh uji konvergensinya, termasuk uji integral, uji banding, uji rasio, uji akar, deret berganti tanda, dan konvergensi mutlak; barisan dan limitnya dibangun pada Buku 29, deret pangkat dan operasinya menjadi milik Buku 31, deret Taylor menjadi milik Buku 32, aproksimasi numerik menjadi milik Buku 33, deret Fourier menjadi milik Buku 34, dan landasan formal kekonvergenan menjadi milik Buku 39.</p>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Buku ini melanjutkan teori barisan dengan penjumlahan tak hingga. Rangkaiannya meliputi pengantar deret dan jumlah parsial, deret geometri, definisi kekonvergenan, sifat deret konvergen, syarat keharusan suku menuju nol, uji integral, uji perbandingan, uji banding batas, deret p, uji rasio, uji akar, peta keputusan pemilihan uji, deret berganti tanda, konvergensi mutlak, perbandingan nilai mutlak, kesalahan umum, latihan terpadu, deret fungsi, taksiran konstanta, serta studi kasus penentuan kekonvergenan.</p>

<details>
<summary><h2>Bab 1: Pengantar Deret: Dari Barisan ke Penjumlahan Tak Hingga</h2></summary>

<p><strong>Batas bab:</strong> Bab ini hanya menyiapkan kerangka. Seluruh uji konvergensi dibahas pada Bab 5 sampai Bab 15, sedangkan deret pangkat menjadi isi Buku 31.</p>

<p><strong>Catatan:</strong> Bab ini memindahkan gagasan barisan pada Buku 29 ke penjumlahan suku-sukunya, sekaligus menetapkan notasi dan arti penjumlahan tak hingga.</p>

  <details>
  <summary><h3>A. Notasi sigma dan suku umum deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret memakai notasi sigma dan menentukan suku umumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi ∑</li>
    <li>Batas indeks</li>
    <li>Suku umum a_k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ditulis dengan notasi sigma, misalnya ∑ dari k = 1 sampai tak hingga a_k. Batas indeks dan suku umum harus sama-sama jelas agar deretnya tidak bermakna ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan suku umum, tetapkan indeks awal, tulis notasi sigmanya, lalu periksa dua suku pertama hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1/2 + 1/4 + 1/8 + ... ditulis ∑ 1/2^k dengan k mulai 1. Latihan: tulis 1/3 + 1/9 + 1/27 + ... dalam notasi sigma.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai indeks awal negatif; semua contoh mulai dari 0 atau 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan notasi barisan Buku 29 Bab 1 dan menjadi dasar seluruh Buku 30. Sumber: Paul's Online Math Notes, *Calculus II — Series Basics*, definisi deret dan notasi sigma.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas indeks yang tidak sesuai dengan suku umum sehingga deretnya bergeser.</p>

  </details>

  <details>
  <summary><h3>B. Jumlah parsial sebagai jembatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk barisan jumlah parsial dari suatu deret dan memakai barisan itu untuk menetapkan jumlahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi S_n</li>
    <li>Hubungan dengan suku</li>
    <li>Jumlah sebagai limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah parsial S_n adalah jumlah n suku pertama, dan S_n − S_{n−1} = a_n. Deret konvergen bila barisan jumlah parsialnya konvergen, dan jumlahnya adalah limit barisan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun S_n dari suku umumnya, periksa hubungannya dengan a_n, lalu hitung limit barisan S_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_k = 1/2^k diperoleh S_n = 1 − 1/2^n sehingga jumlahnya 1. Latihan: tentukan S_n untuk a_k = 1/3^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai rumus jadi deret geometri; rumus itu diturunkan pada Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi acuan definisi pada Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret sebagai jumlah parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah deret sebagai nilai S_n untuk suatu n yang besar.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan deret dari barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga batas antara pertanyaan suku dan pertanyaan jumlah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Objek barisan</li>
    <li>Objek deret</li>
    <li>Kesimpulan yang berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan menanyakan tujuan suku-sukunya, sedangkan deret menanyakan tujuan jumlah parsialnya. Barisan yang konvergen dapat menghasilkan deret yang divergen, seperti pada deret harmonik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan objeknya, pilih barisan yang sesuai, lalu pakai kriteria kekonvergenan yang tepat untuk objek itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan 1/k menuju 0, tetapi deretnya divergen. Latihan: bandingkan barisan 1/k² dengan deretnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang sukunya tidak menuju nol; kasus itu diuji pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Buku 29 Bab 16 dan menutup kerangka pengantar. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 notasi penjumlahan dan deret tak hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab pertanyaan deret dengan memeriksa limit suku umumnya saja.</p>

  </details>

  <details>
  <summary><h3>D. Sifat kelinieran pada penulisan deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan kelipatan dan penjumlahan deret ke dalam notasi sigma dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelipatan konstanta</li>
    <li>Penjumlahan dua deret</li>
    <li>Pergeseran indeks</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret yang konvergen dapat dikalikan konstanta dan dijumlahkan suku demi suku, dengan hasil mengikuti aturan yang sama. Pergeseran indeks diperbolehkan asalkan suku umumnya ikut disesuaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan konstanta atau pisahkan penjumlahannya, sesuaikan indeks, lalu tulis suku umum yang baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 3/2^k = 3 ∑ 1/2^k = 3. Latihan: tulis ∑ (1/2^k + 1/3^k) sebagai dua deret terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjumlahan hanya sah bila kedua deret konvergen; syarat itu ditegaskan pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal operasi deret pada Bab 4. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh penulisan deret dan jumlah parsialnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan deret yang tidak konvergen lalu menyimpulkan jumlahnya berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Kapan penjumlahan tak hingga bermakna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti penjumlahan tak hingga dan membedakannya dari penjumlahan berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit jumlah parsial</li>
    <li>Bukan penjumlahan biasa</li>
    <li>Prasyarat kebermaknaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan tak hingga tidak dilakukan dengan menjumlahkan suku satu per satu sampai habis, melainkan dengan mengambil limit jumlah parsial. Tanpa limit itu, penulisan deret hanya bentuk, belum nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan deret sebagai limit jumlah parsial, periksa apakah limitnya ada, lalu tafsirkan hasilnya sebagai jumlah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1 − 1 + 1 − 1 + ... memiliki jumlah parsial 1; 0; 1; 0 sehingga tidak punya jumlah. Latihan: tentukan jumlah parsial deret 2 − 2 + 2 − 2 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penjumlahan cara Cesàro; hanya limit jumlah parsial yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 1 dan menjadi landasan definisi pada Bab 3. Sumber: Paul's Online Math Notes, *Calculus II — Series Basics*, definisi deret dan notasi sigma.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret dengan mengelompokkan suku secara bebas sehingga hasilnya berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Deret Geometri dan Rumus Jumlahnya</h2></summary>

<p><strong>Batas bab:</strong> Rumus hanya berlaku bila |r| < 1. Kasus |r| ≥ 1 dibahas sebagai divergensi, termasuk kasus r = 1 yang jumlahnya membesar tanpa batas.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus jumlah deret geometri dengan cara mengurangkan S_n dan rS_n, lalu memakainya untuk menghitung jumlah deret yang rasionya diketahui.</p>

  <details>
  <summary><h3>A. Bentuk deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret geometri dan menentukan suku awal serta rasionya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku awal a</li>
    <li>Rasio r</li>
    <li>Bentuk ∑ a r^{k−1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret geometri memiliki rasio tetap antara suku berurutan. Bentuknya ∑ a r^{k−1}, dengan a suku pertama dan r rasio yang tidak bergantung pada k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi suku berurutan untuk memperoleh r, tentukan suku pertama, lalu tulis bentuk sigmanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 + 2 + 2/3 + 2/9 + ... memiliki a = 6 dan r = 1/3. Latihan: tentukan a dan r untuk 3 − 1 + 1/3 − 1/9 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memasukkan deret geometri dengan rasio bergantung pada k; rasio selalu konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan pengantar deret Bab 1 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Special Series*, rumus deret geometri dan syaratnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan rasio dengan membagi suku yang tidak berurutan sehingga nilainya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Rumus jumlah parsial geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai rumus S_n untuk deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan S_n − rS_n</li>
    <li>Rumus (a(1 − r^n))/(1 − r)</li>
    <li>Kasus r = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengurangkan rS_n dari S_n, semua suku tengah saling menghapus sehingga S_n = a(1 − r^n)/(1 − r) untuk r ≠ 1. Untuk r = 1 rumusnya tidak berlaku dan S_n = na.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis S_n dan rS_n, kurangkan, selesaikan untuk S_n, lalu periksa hasilnya pada n kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a = 6 dan r = 1/3 diperoleh S_3 = 6(1 − 1/27)/(1 − 1/3) = 8,667. Latihan: hitung S_4 untuk deret itu dan bandingkan dengan penjumlahan langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi limit pada penurunan rumus; limit diambil pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal rumus jumlah tak hingga pada Subbab C. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, penurunan rumus jumlah geometri lewat S_n − rS_n.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus S_n untuk r = 1 sehingga penyebutnya nol.</p>

  </details>

  <details>
  <summary><h3>C. Jumlah deret geometri tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan jumlah deret geometri tak hingga beserta syarat konvergensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat |r| < 1</li>
    <li>Rumus a/(1 − r)</li>
    <li>Divergensi untuk |r| ≥ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila |r| < 1 maka r^n menuju 0 sehingga jumlahnya a/(1 − r). Bila |r| ≥ 1 jumlah parsialnya tidak menuju nilai berhingga sehingga deretnya divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai mutlak rasio, bila kurang dari 1 pakai rumus a/(1 − r), bila tidak simpulkan divergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 + 2 + 2/3 + ... memiliki jumlah 6/(1 − 1/3) = 9. Latihan: hitung jumlah 3 − 1 + 1/3 − 1/9 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus r = −1 secara terpisah; kasus itu sudah tercakup dalam |r| ≥ 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alat hitung pada Subbab D serta uji banding Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus a/(1 − r) pada deret dengan r = 2 sehingga hasilnya negatif dan tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>D. Deret geometri berulang dalam notasi desimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah desimal berulang menjadi pecahan lewat deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian desimal</li>
    <li>Rasio pangkat sepuluh</li>
    <li>Hasil pecahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Desimal berulang dapat ditulis sebagai deret geometri dengan rasio 1/10, 1/100, dan seterusnya. Jumlah deret itu memberi bentuk pecahannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan desimalnya menjadi suku-suku, tentukan rasio, hitung jumlahnya, lalu sederhanakan pecahannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 0,777... = 0,7 + 0,07 + ... = 0,7/(1 − 0,1) = 7/9. Latihan: ubah 0,4545... menjadi pecahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas desimal dengan dua pola berulang; contoh diambil dari pola tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi contoh penerapan pertama rumus jumlah geometri. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 deret geometri dan penerapannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan desimal dengan 10 tanpa menyusun deretnya sehingga selisihnya tidak jelas.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan: nilai sekarang dan panjang lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret geometri pada perhitungan nilai sekarang dan panjang lintasan berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskonto berulang</li>
    <li>Lintasan memantul</li>
    <li>Penafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak proses berulang memiliki besar yang menyusut dengan rasio tetap, sehingga totalnya adalah deret geometri. Total itu bermakna bila rasionya kurang dari 1 dalam nilai mutlak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan suku awal dan rasio, periksa syaratnya, hitung jumlahnya, lalu tafsirkan hasilnya dalam konteks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola dijatuhkan dari 3 m dan memantul 0,6 kali tinggi sebelumnya menempuh 3 + 2·3·0,6/(1 − 0,6) = 12 m. Latihan: hitung total lintasan bila pantulannya 0,5 kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memperhitungkan waktu atau gesekan; model hanya menyangkut panjang lintasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab C dan menjadi contoh penerapan pada Bab 19. Sumber: Paul's Online Math Notes, *Calculus II — Special Series*, rumus deret geometri dan syaratnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan tinggi pantulan tanpa mengalikan dua karena lintasan naik dan turun.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan lazim pada deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan pemilihan suku awal dan pemeriksaan rasio.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah suku awal</li>
    <li>Lupa memeriksa |r|</li>
    <li>Salah arah rasio</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kekeliruan tersering adalah memakai suku kedua sebagai a dan memakai rumus jumlah tanpa memeriksa |r|. Keduanya menghasilkan angka yang tampak wajar tetapi salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai suku pertama secara eksplisit, hitung r, periksa |r| < 1, baru masukkan ke rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 2 + 1 + 1/2 + ... berjumlah 4, bukan 2/(1 − 1/2) yang keliru bila a diambil 1. Latihan: periksa perhitungan deret 5 + 5/2 + 5/4 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret geometri dengan suku awal nol; kasus itu dianggap sepele.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 2 dan menjadi peringatan pada Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan r = −0,5 ke rumus tanpa memperhatikan tandanya sehingga arah suku terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kekonvergenan dan Divergensi Deret: Definisi</h2></summary>

<p><strong>Batas bab:</strong> Definisi dipakai dalam bentuk siap pakai: deret konvergen bila barisan jumlah parsialnya konvergen. Bukti formal dengan epsilon tetap dirujuk pada Buku 39.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan definisi konvergen dan divergen secara utuh, lalu memakainya pada deret yang jumlah parsialnya dapat dihitung langsung.</p>

  <details>
  <summary><h3>A. Definisi konvergen dan divergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi deret konvergen dan menerapkannya pada deret sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan jumlah parsial</li>
    <li>Limit jumlah sebagai jumlah deret</li>
    <li>Divergen bila limit tidak ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑ a_k konvergen bila barisan S_n konvergen ke bilangan berhingga S, dan S disebut jumlah deret. Bila barisan S_n tidak konvergen, deretnya divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk S_n, hitung limitnya, lalu simpulkan konvergen atau divergen beserta jumlahnya bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/2^k memiliki S_n = 1 − 1/2^n sehingga konvergen dengan jumlah 1. Latihan: selidiki ∑ 1/(k(k+1)) dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji apa pun selain definisi; uji khusus mulai diperkenalkan pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan jumlah parsial Bab 1 dan menjadi acuan seluruh uji berikutnya. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 definisi deret konvergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi dari beberapa suku awal tanpa menghitung limit jumlah parsialnya.</p>

  </details>

  <details>
  <summary><h3>B. Deret teleskopik sebagai contoh definisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah deret teleskopik lewat penyederhanaan jumlah parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan pecahan</li>
    <li>Penghapusan berpasangan</li>
    <li>Sisa dua suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret teleskopik, S_n menyusut menjadi selisih dua suku sehingga limitnya mudah dihitung. Deret seperti ini memperlihatkan definisi konvergensi secara langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah suku umum, tulis S_n, hapus suku berpasangan, lalu hitung limit sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k(k+2)) = 1/2 ∑ (1/k − 1/(k+2)) memberi jumlah 3/4. Latihan: hitung jumlah ∑ 1/(k(k+3)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya memakai pemecahan pecahan sederhana; pemecahan dengan akar dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada peta uji Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret harmonik dan deret teleskopik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus suku yang tidak berpasangan sehingga sisa S_n keliru.</p>

  </details>

  <details>
  <summary><h3>C. Deret harmonik: contoh divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan divergensi deret harmonik dengan pengelompokan suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku menuju nol</li>
    <li>Pengelompokan berlipat</li>
    <li>Jumlah parsial tak terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret harmonik ∑ 1/k divergen meskipun sukunya menuju nol. Pengelompokan suku menjadi blok berukuran 2, 4, 8, ... menunjukkan setiap blok menyumbang paling sedikit 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan suku, tunjukkan tiap kelompok melampaui 1/2, lalu simpulkan jumlah parsialnya melewati setiap batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: blok (1/3 + 1/4) > 1/2 dan (1/5 + ... + 1/8) > 1/2 sehingga S_8 > 1 + 3/2 = 2,5. Latihan: tunjukkan S_16 > 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap lewat uji integral ada pada Bab 6; pengelompokan dipakai sebagai bukti pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan bagi uji keharusan pada Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 definisi deret konvergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret konvergen karena suku umumnya menuju nol.</p>

  </details>

  <details>
  <summary><h3>D. Sifat dasar: suku dan jumlah parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai hubungan a_n = S_n − S_{n−1} untuk memeriksa deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan suku dan jumlah parsial</li>
    <li>Pemeriksaan balik</li>
    <li>Kegunaan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku ke-n dapat diperoleh kembali dari jumlah parsial, yaitu a_n = S_n − S_{n−1}. Hubungan ini dipakai untuk memeriksa apakah suatu rumus S_n memang berasal dari deret yang dimaksud.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S_n dan S_{n−1}, kurangkan, lalu bandingkan hasilnya dengan suku umum yang diberikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S_n = 1 − 1/2^n memberi a_n = 1/2^n sesuai suku umum deretnya. Latihan: periksa S_n = 2 − 1/n terhadap suku umum 1/(n(n−1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penurunan rumus S_n; hanya pemeriksaan konsistensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alat periksa pada latihan Bab 17. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 definisi konvergensi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap rumus S_n berasal dari deret positif tanpa memeriksa selisihnya.</p>

  </details>

  <details>
  <summary><h3>E. Deret yang jumlah parsialnya berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan divergensi deret yang jumlah parsialnya tidak menuju satu nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah parsial berayun</li>
    <li>Dua nilai tetap</li>
    <li>Kesimpulan divergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan jumlah parsial berayun tidak memiliki jumlah karena barisan S_n tidak konvergen. Contoh bakunya adalah 1 − 1 + 1 − 1 + ... yang jumlah parsialnya berganti 1 dan 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung beberapa jumlah parsial, tunjukkan dua nilai tetapnya, lalu simpulkan divergensinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah parsial 2 − 2 + 2 − 2 + ... adalah 2; 0; 2; 0 sehingga deretnya divergen. Latihan: selidiki deret 3 − 3 + 3 − 3 + ...</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemberian nilai lewat cara khusus; hanya limit biasa yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 16. Sumber: Paul's Online Math Notes, *Calculus II — Convergence Divergence*, definisi dan contoh dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi nilai tengah pada deret berayun lalu menyebutnya jumlah deret.</p>

  </details>

  <details>
  <summary><h3>F. Membaca definisi pada soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih deret yang dapat diselesaikan lewat definisi dan yang memerlukan uji lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret dengan S_n tertutup</li>
    <li>Deret tanpa rumus S_n</li>
    <li>Pemilihan alat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi langsung hanya praktis bila rumus S_n dapat ditulis tertutup. Untuk deret lain, uji konvergensi pada bab berikutnya lebih tepat dan tetap sahih karena berdiri di atas definisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah S_n dapat ditulis tertutup, bila ya pakai definisi, bila tidak pilih uji yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret teleskopik diselesaikan lewat definisi, sedangkan ∑ 1/k² memerlukan uji lain. Latihan: pilih alat untuk ∑ 1/(k² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelesaian deret yang sulit; pemilihan alat menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 3 dan menjadi jembatan ke uji keharusan pada Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 definisi deret konvergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan definisi pada deret yang rumus S_n-nya tidak dapat ditulis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Dasar Deret Konvergen</h2></summary>

<p><strong>Batas bab:</strong> Semua sifat berlaku untuk deret konvergen. Pada deret divergen, pemisahan atau penggabungan suku dapat mengubah kesimpulan, sehingga syarat ini wajib disebut.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun sifat yang boleh dipakai pada deret konvergen: kelinieran, ketidakterpengaruhan suku hingga, dan akibat pengabaian sisa.</p>

  <details>
  <summary><h3>A. Kelinieran deret konvergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan dan menjumlahkan deret konvergen dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelipatan konstanta</li>
    <li>Jumlah dua deret</li>
    <li>Syarat kedua konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila ∑ a_k dan ∑ b_k konvergen maka ∑ (c a_k) konvergen dengan jumlah c ∑ a_k, dan ∑ (a_k + b_k) konvergen dengan jumlah jumlah keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekonvergenan kedua deret, keluarkan konstanta atau pisahkan penjumlahan, lalu hitung jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (2/3^k + 1/2^k) berjumlah 2·(1/2) + 1 = 2. Latihan: hitung ∑ (3/4^k − 1/5^k).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memisahkan deret yang salah satunya divergen; kasus itu dinyatakan tidak sah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi Bab 3 dan menjadi bekal operasi pada Bab 19. Sumber: Paul's Online Math Notes, *Calculus II — Series Basics*, sifat kelinieran dan pengaruh banyak suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan deret divergen menjadi dua bagian lalu menyimpulkan jumlah berhingga.</p>

  </details>

  <details>
  <summary><h3>B. Suku hingga tidak mengubah kekonvergenan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa penambahan atau pengurangan suku berhingga tidak mengubah sifat konvergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan jumlah parsial</li>
    <li>Sifat tetap</li>
    <li>Perubahan nilai jumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambah atau membuang suku berhingga hanya menggeser jumlah parsial dengan konstanta, sehingga kekonvergenan tidak berubah. Nilai jumlahnya berubah sebesar konstanta itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai suku yang dibuang, hitung jumlahnya, lalu kaitkan nilai jumlah baru dengan jumlah lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k = 1 sampai tak hingga 1/2^k = 1, sedangkan mulai k = 3 jumlahnya 1/4. Latihan: hitung jumlah ∑ 1/3^k mulai k = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuangan suku tak berhingga; kasus itu justru dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar pergeseran indeks pada Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 sifat deret konvergen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret divergen karena suku awalnya besar, padahal suku-suku awalnya berhingga banyaknya.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh pengabaian sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat yang timbul saat deret dihentikan pada suku ke-N.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa deret</li>
    <li>Batas galat</li>
    <li>Pemilihan N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghentikan deret pada suku ke-N menimbulkan sisa, yaitu jumlah suku-suku setelahnya. Besar sisa menentukan ketelitian taksiran dan sering dipakai untuk memilih N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sisanya, taksir batasnya dengan deret pembanding, lalu pilih N agar batas itu di bawah toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/2^k, sisa setelah N suku adalah 1/2^N sehingga N = 10 memberi galat di bawah 0,001. Latihan: taksir N agar galat ∑ 1/3^k di bawah 10⁻⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut taksiran sisa yang rumit; hanya deret geometri dan deret yang dapat dibandingkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan penaksiran jumlah pada Bab 19. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 sifat aljabar deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sisa deret konvergen selalu lebih kecil dari suku terakhir tanpa memeriksa tandanya.</p>

  </details>

  <details>
  <summary><h3>D. Sifat yang tidak boleh dipindahkan ke deret divergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan contoh pengelompokan suku yang mengubah hasil pada deret divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan bebas</li>
    <li>Hasil yang berubah</li>
    <li>Peringatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret divergen, pengelompokan suku dapat mengubah hasil. Deret 1 − 1 + 1 − 1 + ... dapat dibuat menuju 1 atau 0 hanya dengan mengubah pengelompokannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua pengelompokan berbeda, hitung jumlah parsialnya, lalu bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 − 1) + (1 − 1) + ... memberi 0, sedangkan 1 − (1 − 1) − (1 − 1) − ... memberi 1. Latihan: susun satu pengelompokan lain untuk deret yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang konvergen mutlak; topik itu ada pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 16. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret yang berubah jumlah karena perubahan suku hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan suku deret divergen lalu menyimpulkan jumlahnya seperti pada deret konvergen.</p>

  </details>

  <details>
  <summary><h3>E. Sifat kelinieran pada deret yang berindeks bergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan indeks dua deret sebelum menjumlahkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyamaan indeks</li>
    <li>Pergeseran suku umum</li>
    <li>Penjumlahan sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua deret hanya dapat dijumlahkan suku demi suku setelah indeksnya disamakan. Pergeseran indeks menuntut penyesuaian suku umum agar nilainya tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Geser indeks salah satu deret, sesuaikan suku umumnya, periksa dua suku pertama, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k=1 1/2^k dan ∑ dari k=0 1/2^{k+1} sama-sama bernilai 1. Latihan: samakan indeks ∑ dari k=1 1/3^k dengan ∑ dari k=0 1/3^{k+2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pergeseran lebih dari satu langkah; cukup satu pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 4 dan menyambung ke uji keharusan Bab 5. Sumber: Paul's Online Math Notes, *Calculus II — Series Basics*, sifat kelinieran dan pengaruh banyak suku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua deret dengan indeks berbeda tanpa menyesuaikan suku umumnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Syarat Keharusan: Batas Suku ke-n Menuju Nol</h2></summary>

<p><strong>Batas bab:</strong> Uji ini hanya dapat menolak, tidak dapat membuktikan konvergensi. Kesalahpahaman mengenai arah pemakaiannya menjadi fokus Subbab C dan D.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan bahwa suku umum deret konvergen harus menuju nol, lalu memakai pernyataan itu sebagai uji untuk menolak konvergensi.</p>

  <details>
  <summary><h3>A. Pernyataan uji divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan uji divergensi dan menempatkannya sebagai syarat perlu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu</li>
    <li>Pernyataan kontraposisi</li>
    <li>Batas pemakaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila deret ∑ a_k konvergen maka a_k menuju 0. Kontraposisinya dipakai sebagai uji: bila a_k tidak menuju 0, deretnya divergen. Arah sebaliknya tidak berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit suku umum, periksa apakah nol, bila tidak nol simpulkan divergen, bila nol lanjutkan dengan uji lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ k/(k+1) divergen karena sukunya menuju 1, bukan 0. Latihan: selidiki ∑ (2k + 3)/(k + 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjadikan uji ini alat pembuktian konvergensi; perannya hanya menolak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan definisi Bab 3 dan menjadi uji pertama pada peta keputusan Bab 12. Sumber: Paul's Online Math Notes, *Calculus II — Convergence Divergence*, divergence test dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret konvergen hanya karena suku umumnya menuju nol.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan pada deret dengan suku tak menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih deret yang paling cepat ditolak dengan uji divergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret rasional berderajat sama</li>
    <li>Deret dengan suku konstan</li>
    <li>Deret berayun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret yang sukunya menuju bilangan bukan nol pasti divergen. Pemeriksaan limit suku umum biasanya menjadi langkah pertama yang paling murah sebelum uji lain dipertimbangkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit suku umum, bandingkan dengan nol, bila bukan nol hentikan pemeriksaan, bila nol lanjutkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k k/(k+2) divergen karena |a_k| menuju 1. Latihan: tolak ∑ (3k² + 1)/(k² + 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang sukunya menuju nol tetapi sangat lambat; kasus itu ditangani uji lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah pertama pada latihan Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 uji divergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan suku umum lalu langsung memakai uji yang lebih rumit.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa suku menuju nol belum cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan dengan contoh mengapa a_k menuju 0 tidak menjamin konvergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret harmonik</li>
    <li>Perbandingan dengan deret konvergen</li>
    <li>Batas syarat perlu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret harmonik memiliki suku yang menuju nol tetapi jumlahnya divergen. Jadi syarat suku menuju nol hanya perlu, tidak cukup, dan harus dilengkapi uji lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri contoh deret harmonik, tunjukkan divergensinya, lalu simpulkan bahwa syarat perlu tidak dapat dibalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k divergen meskipun 1/k → 0, sedangkan ∑ 1/k² konvergen. Latihan: bandingkan keduanya dari sisi kecepatan penurunan suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut bukti baru untuk harmonik; buktinya sudah ada pada Bab 3 Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan uji perbandingan pada Bab 7. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 syarat perlu konvergensi deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat perlu sudah cukup lalu menyimpulkan deret harmonik konvergen.</p>

  </details>

  <details>
  <summary><h3>D. Uji divergensi pada deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai nilai mutlak suku pada deret berganti tanda untuk uji divergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mutlak suku</li>
    <li>Syarat b_k tidak menuju 0</li>
    <li>Kesimpulan divergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret berganti tanda, uji divergensi memakai nilai mutlak sukunya. Bila b_k tidak menuju nol, deretnya divergen meskipun tandanya berganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai mutlak suku, hitung limitnya, bila bukan nol simpulkan divergen, bila nol pakai uji kebergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k (k²)/(k² + 5) divergen karena b_k menuju 1. Latihan: tolak ∑ (−1)^k k/(k + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji kebergantian sebagai pengganti; uji itu baru dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyiapkan uji kebergantian pada Bab 13. Sumber: Paul's Online Math Notes, *Calculus II — Convergence Divergence*, divergence test dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret berganti tanda konvergen hanya karena tandanya berganti.</p>

  </details>

  <details>
  <summary><h3>E. Langkah pertama yang wajib</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadikan pemeriksaan suku umum sebagai kebiasaan sebelum uji lain dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan awal</li>
    <li>Penghematan langkah</li>
    <li>Pencatatan alasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pemeriksaan deret dimulai dari limit suku umum. Bila limitnya bukan nol, deret langsung dinyatakan divergen dan uji lain tidak diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit suku umum lebih dahulu, catat hasilnya, lalu putuskan apakah perlu uji lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (k + 1)/(2k + 3) langsung ditolak karena limit sukunya 1/2. Latihan: periksa lima deret pilihan dan tandai yang cukup ditolak dengan uji ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa urutan baku untuk semua deret; urutan ini hanya cara paling hemat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 5 dan menjadi langkah pertama pada peta keputusan Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 uji divergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai dengan uji rasio yang rumit padahal suku umumnya sudah tidak menuju nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Uji Integral dan Kaitannya dengan Buku 12</h2></summary>

<p><strong>Batas bab:</strong> Uji integral menuntut tiga syarat: fungsi kontinu, positif, dan menurun. Kaitannya dengan integral tak wajar Buku 12 dinyatakan sebagai landasan, tanpa mengulang teknik integrasi.</p>

<p><strong>Catatan:</strong> Bab ini menghubungkan deret dengan integral tak wajar sehingga konvergensi deret dapat disimpulkan dari konvergensi integralnya.</p>

  <details>
  <summary><h3>A. Syarat berlakunya uji integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ketiga syarat sebelum memakai uji integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinu pada selang</li>
    <li>Positif</li>
    <li>Menurun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji integral berlaku bila f kontinu, positif, dan menurun pada [N, ∞) serta f(k) = a_k. Syarat menurun cukup berlaku akhirnya, tidak harus sejak suku pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan f dari suku umum, periksa kekontinuan, tanda, dan kemonotonannya lewat turunan, lalu nyatakan syaratnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 1/x² kontinu, positif, dan menurun karena f′(x) = −2/x³ < 0. Latihan: periksa syarat untuk f(x) = 1/(x ln x) pada x ≥ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan uji integral; buktinya cukup dirujuk pada perbandingan persegi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji divergensi Bab 5 dan menjadi prasyarat Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Integral Test*, syarat dan contoh penerapan uji integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji integral pada fungsi yang tidak monoton sehingga kesimpulannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan uji dan arti kesetaraannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan kesetaraan konvergensi deret dan integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret dan integral searah</li>
    <li>Nilai tidak sama</li>
    <li>Kesimpulan yang diperoleh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi yang memenuhi syarat, deret ∑ f(k) konvergen tepat bila integral ∫ f(x) dx dari N sampai tak hingga konvergen. Keduanya searah, tetapi nilai jumlah dan nilai integralnya tidak sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integralnya, periksa kekonvergenannya, lalu pindahkan kesimpulan itu ke deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∫ dari 1 sampai ∞ dx/x² = 1 berhingga sehingga ∑ 1/k² konvergen. Latihan: selidiki ∑ 1/k³ lewat integralnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyamakan jumlah deret dengan nilai integral; keduanya hanya searah kekonvergenannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai integral tak wajar Buku 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.3 uji integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jumlah deret sama dengan nilai integralnya karena keduanya konvergen.</p>

  </details>

  <details>
  <summary><h3>C. Bukti pengantar lewat persegi panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan pembuktian uji integral dengan perbandingan luas persegi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persegi panjang kiri</li>
    <li>Persegi panjang kanan</li>
    <li>Pengapitan jumlah parsial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah suku deret dapat diapit oleh luas persegi panjang di bawah dan di atas kurva. Pengapitan ini menunjukkan deret dan integralnya konvergen bersama-sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar persegi panjang pada kurva menurun, bandingkan luasnya dengan jumlah suku, lalu susun ketaksamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = 1/x diperoleh ∑ dari k=2 sampai n 1/k < ∫ dari 1 sampai n dx/x = ln n. Latihan: susun ketaksamaan serupa untuk f(x) = 1/x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun bukti formal lengkap; cukup gagasan pengapitannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi alasan di balik pernyataan uji. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, bukti uji integral lewat perbandingan persegi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah ketaksamaan antara persegi panjang kiri dan kanan.</p>

  </details>

  <details>
  <summary><h3>D. Uji integral pada deret harmonik dan deret p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji integral untuk menetapkan kekonvergenan deret p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik p = 1</li>
    <li>Deret p dengan p > 1</li>
    <li>Deret p dengan p ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑ 1/k^p konvergen tepat bila p > 1. Untuk p = 1 integralnya ln x yang membesar tanpa batas, sedangkan untuk p > 1 integralnya berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung integral x^{−p}, periksa perilakunya di tak hingga, lalu simpulkan menurut nilai p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k^{1,5} konvergen karena p = 1,5 > 1, sedangkan ∑ 1/k^{0,5} divergen. Latihan: tentukan sifat ∑ 1/k^{0,9}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang teknik integrasi pangkat; hasil integral dipakai langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi acuan uji banding pada Bab 7 serta uji p pada Bab 9. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.3 uji integral dan deret p.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret p dengan p < 1 konvergen karena integralnya berhingga pada batas bawah.</p>

  </details>

  <details>
  <summary><h3>E. Taksiran sisa lewat integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat penghentian deret dengan membandingkan sisa dan integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sisa</li>
    <li>Pemilihan N</li>
    <li>Ketelitian yang dijamin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa setelah N suku dibatasi oleh integral fungsi pada selang [N, ∞). Batas ini dipakai untuk memilih N agar ketelitian yang diinginkan tercapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis batas sisanya lewat integral, selesaikan ketaksamaan terhadap N, lalu bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/k² sisa setelah N suku kurang dari 1/N sehingga N = 100 memberi galat di bawah 0,01. Latihan: tentukan N agar galat ∑ 1/k³ di bawah 0,001.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran sisa yang lebih tajam; hanya batas lewat integral.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyambung ke penaksiran jumlah pada Bab 19. Sumber: Paul's Online Math Notes, *Calculus II — Integral Test*, syarat dan contoh penerapan uji integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku pertama sisa sebagai batas tanpa memeriksa arah penurunannya.</p>

  </details>

  <details>
  <summary><h3>F. Pilihan antara uji integral dan uji lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji integral hanya ketika syaratnya mudah diperiksa dan integralnya terhitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan syarat</li>
    <li>Kemudahan integral</li>
    <li>Pilihan uji banding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji integral paling tepat bila fungsi mudah diperiksa kemonotonannya dan integralnya sederhana. Bila integralnya sulit, uji banding atau uji rasio biasanya lebih hemat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat, coba hitung integralnya, bila terlalu sulit beralih ke uji banding, lalu tuliskan alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k² + 1) lebih mudah dibandingkan dengan ∑ 1/k² daripada diintegralkan. Latihan: pilih uji untuk ∑ k e^{−k²}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelesaian integral yang rumit; pemilihan uji menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 6 dan menyambung ke uji banding pada Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.3 uji integral.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan uji integral pada fungsi yang integralnya tidak dapat dihitung secara dasar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Perbandingan untuk Deret Nilai Positif</h2></summary>

<p><strong>Batas bab:</strong> Uji ini hanya berlaku untuk deret dengan suku tak negatif. Arah ketaksamaan menentukan kesimpulan, sehingga pemilihan pembanding yang tepat menjadi inti bab.</p>

<p><strong>Catatan:</strong> Bab ini melatih perbandingan suku suatu deret dengan deret pembanding yang sifatnya sudah diketahui, untuk menetapkan konvergensi atau divergensi.</p>

  <details>
  <summary><h3>A. Pernyataan dua arah uji perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji perbandingan pada kedua arahnya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah konvergen</li>
    <li>Arah divergen</li>
    <li>Syarat suku tak negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila 0 ≤ a_k ≤ b_k dan ∑ b_k konvergen maka ∑ a_k konvergen. Bila 0 ≤ b_k ≤ a_k dan ∑ b_k divergen maka ∑ a_k divergen. Kedua arah memakai pembanding yang berbeda jenis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pembanding, susun ketaksamaan yang sesuai arah yang dituju, periksa sifat pembandingnya, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k² + k) konvergen karena 1/(k² + k) ≤ 1/k² dan ∑ 1/k² konvergen. Latihan: tunjukkan ∑ 1/(k + 3) divergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pembanding yang berubah tanda; semua suku dianggap tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji p Bab 6 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Comparison Test*, bagian perbandingan langsung dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arah konvergen untuk membuktikan divergensi sehingga kesimpulannya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Memilih pembanding yang tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih deret pembanding dari suku dominan penyebut atau pembilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku dominan</li>
    <li>Penghapusan suku kecil</li>
    <li>Pembanding baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembanding biasanya diperoleh dengan membuang suku berderajat rendah. Hasilnya berupa deret p atau deret geometri yang sifatnya sudah diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan suku dominan, buang suku lain, tulis pembandingnya, lalu periksa arah ketaksamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/(k³ + 2k) dipilih pembanding 1/k³ sehingga deretnya konvergen. Latihan: pilih pembanding untuk ∑ k/(k⁴ + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembanding terbaik; yang dinilai kesahihan dan kemudahan pemeriksaannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal uji perbandingan batas pada Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.4 uji perbandingan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembanding yang lebih kecil untuk membuktikan konvergensi sehingga arahnya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun ketaksamaan yang sah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ketaksamaan antar suku secara aljabar, bukan hanya menduga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkecilan penyebut</li>
    <li>Pembesaran pembilang</li>
    <li>Ketaksamaan berantai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan disusun dengan memperkecil penyebut atau memperbesar pembilang. Setiap langkah harus sah dan berlaku untuk semua k yang cukup besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari suku asli, perbesar atau perkecil satu bagian, sederhanakan, lalu pastikan hasilnya berbentuk baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(k² + 5) < 1/k² karena penyebutnya diperbesar. Latihan: tunjukkan (k + 1)/(k³ + 2) < 2/k² untuk k ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ketaksamaan terketat; cukup ketaksamaan yang menjamin kesimpulan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bagian terpenting pada latihan Bab 17. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.4 uji perbandingan deret positif.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah ketaksamaan saat memperkecil penyebut.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret geometri sebagai pembanding pada deret yang memuat pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r^k</li>
    <li>Perbandingan langsung</li>
    <li>Syarat rasio kurang dari satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan suku berbentuk pangkat atau campuran pangkat dapat dibandingkan dengan deret geometri. Bila sukunya lebih kecil dari suatu r^k dengan r < 1, deretnya konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari bentuk pangkat dominan, susun perbandingan dengan r^k, periksa r < 1, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (2/3)^k/(k + 1) konvergen karena sukunya kurang dari (2/3)^k. Latihan: selidiki ∑ k/4^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perbandingan dengan deret yang rasionya tidak tetap; pembanding selalu geometri baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi bekal uji rasio pada Bab 10. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh perbandingan dengan deret geometri dan deret p.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rasio pembanding sama dengan 1 sehingga deret geometrinya tidak konvergen.</p>

  </details>

  <details>
  <summary><h3>E. Batas kemampuan uji perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret yang sulit ditangani perbandingan langsung dan memilih uji batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembanding tidak jelas</li>
    <li>Ketaksamaan sulit</li>
    <li>Peralihan ke uji batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji perbandingan langsung menjadi sulit bila ketaksamaan antar suku tidak mudah disusun. Pada kasus itu uji perbandingan batas lebih praktis karena hanya menuntut limit nisbah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba susun ketaksamaan, bila tidak berhasil beralih ke limit nisbah, lalu simpulkan dengan uji batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k² + k + 1) lebih mudah ditangani lewat limit nisbah dengan 1/k². Latihan: tentukan uji yang paling hemat untuk ∑ (2k + 1)/(k³ + 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa perbandingan langsung; peralihan uji justru menjadi bagian penilaian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 7 dan menyambung langsung ke uji perbandingan batas Bab 8. Sumber: Paul's Online Math Notes, *Calculus II — Comparison Test*, bagian perbandingan langsung dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan ketaksamaan yang salah demi mempertahankan uji perbandingan langsung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Uji Perbandingan Asimtotik dan Bentuk Batas</h2></summary>

<p><strong>Batas bab:</strong> Uji ini menuntut suku tak negatif dan limit nisbah yang berhingga positif atau tak hingga. Limit nisbah nol memerlukan kehati-hatian tersendiri pada Subbab D.</p>

<p><strong>Catatan:</strong> Bab ini memakai limit nisbah antara suku deret dan suku pembanding untuk menetapkan kekonvergenan tanpa menyusun ketaksamaan antar suku.</p>

  <details>
  <summary><h3>A. Pernyataan uji perbandingan batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat dan kesimpulan uji perbandingan batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah a_k/b_k</li>
    <li>Limit berhingga positif</li>
    <li>Kesimpulan searah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_k, b_k > 0 dan limit a_k/b_k sama dengan L dengan 0 < L < ∞, maka kedua deret konvergen atau keduanya divergen. Bila L = 0 atau L = ∞, kesimpulannya hanya satu arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pembanding, hitung limit nisbahnya, tentukan nilai L, lalu pilih kesimpulan yang sesuai nilainya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/(k² + 3k) dengan pembanding 1/k² diperoleh L = 1 sehingga deretnya konvergen. Latihan: selidiki ∑ (2k + 1)/(k³ + 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pembanding yang tidak sejenis; pembanding selalu deret p atau geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji perbandingan Bab 7 dan menjadi alat utama Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Comparison Test / Limit Comparison*, bagian limit comparison test.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kesimpulan dua arah padahal limit nisbahnya nol atau tak hingga.</p>

  </details>

  <details>
  <summary><h3>B. Memilih pembanding lewat suku dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pembanding secara sistematis dari suku berpangkat tertinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat tertinggi pembilang</li>
    <li>Pangkat tertinggi penyebut</li>
    <li>Bentuk pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembanding diperoleh dengan membandingkan pangkat tertinggi pembilang dan penyebut. Hasilnya berupa deret p dengan pangkat selisih kedua pangkat itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pangkat tertinggi masing-masing, hitung selisihnya, tulis pembanding 1/k^p, lalu periksa sifatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ (k + 2)/(k⁴ + 1) dipilih pembanding 1/k³ sehingga deretnya konvergen. Latihan: pilih pembanding untuk ∑ (3k² + k)/(k⁵ + 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas suku dengan akar; bentuk akar ditangani pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah pertama pemakaian uji batas. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.4 uji perbandingan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembanding dari pangkat tertinggi hanya pada penyebut sehingga pangkatnya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung limit nisbah dengan benar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung limit nisbah memakai pembagian pangkat tertinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi pangkat tertinggi</li>
    <li>Penyederhanaan</li>
    <li>Nilai L yang diperoleh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit nisbah dihitung dengan membagi pembilang dan penyebut dengan pangkat tertinggi. Nilai L yang diperoleh menentukan jenis kesimpulan yang boleh diambil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun nisbahnya, bagi pangkat tertinggi, sederhanakan, lalu hitung limit setiap bagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nisbah antara 1/(k² + 3k) dan 1/k² menuju 1. Latihan: hitung nisbah antara (2k + 1)/(k³ + 5) dan 1/k².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai L'Hôpital untuk nisbah rasional; pembagian pangkat sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi penentu kesimpulan pada Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.4 uji perbandingan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nisbah terbalik sehingga nilai L menjadi kebalikannya.</p>

  </details>

  <details>
  <summary><h3>D. Kasus limit nol dan tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kesimpulan satu arah ketika limit nisbahnya nol atau tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus L = 0</li>
    <li>Kasus L = ∞</li>
    <li>Arah kesimpulan yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila L = 0 dan pembandingnya konvergen maka deret yang diuji konvergen. Bila L = ∞ dan pembandingnya divergen maka deret yang diuji divergen. Arah sebaliknya tidak dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan nilai L, periksa sifat pembandingnya, lalu pilih kesimpulan yang memang dijamin untuk kasus itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nisbah 1/k³ terhadap 1/k² menuju 0 dan ∑ 1/k² konvergen sehingga ∑ 1/k³ konvergen. Latihan: simpulkan untuk nisbah yang menuju ∞ dengan pembanding harmonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus L negatif; semua suku dianggap positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan penting pada Bab 16. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh nisbah limit yang berhingga dan tak hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari L = 0 sehingga arah kesimpulannya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan uji batas dengan uji langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji yang lebih hemat untuk deret tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemudahan ketaksamaan</li>
    <li>Kemudahan nisbah</li>
    <li>Pilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji batas lebih hemat bila ketaksamaan sulit disusun, sedangkan uji langsung lebih hemat bila ketaksamaannya jelas. Keduanya sahih dan memberikan kesimpulan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ketaksamaan mudah, bila ya pakai uji langsung, bila tidak pakai uji batas, lalu tulis alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k² + 1) mudah dengan uji langsung, sedangkan ∑ (k + 1)/(k³ + k + 2) lebih hemat dengan uji batas. Latihan: pilih uji untuk ∑ √k/(k² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pemakaian kedua uji sekaligus pada satu deret.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 8 dan menyambung ke uji pangkat p serta uji rasio. Sumber: Paul's Online Math Notes, *Calculus II — Comparison Test / Limit Comparison*, bagian limit comparison test.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji batas dengan pembanding yang tidak sejenis sehingga limit nisbahnya tidak informatif.</p>

  </details>

  <details>
  <summary><h3>F. Penerapan pada deret dengan campuran pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret yang memuat dua pangkat berbeda dalam satu suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat dominan</li>
    <li>Suku pengganggu</li>
    <li>Pembanding akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada suku dengan dua pangkat, pangkat tertinggi tetap menentukan pembanding. Suku berpangkat lebih rendah hanya memengaruhi nilai L, bukan jenis kesimpulannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pangkat dominan, tetapkan pembanding, hitung L, lalu simpulkan berdasarkan sifat pembandingnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (k³ + k)/(k⁶ + 2) memakai pembanding 1/k³ sehingga konvergen. Latihan: selidiki ∑ (k² + 5)/(k⁵ + k).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret dengan pangkat yang bergantung pada k; kasus itu masuk uji rasio.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi Bab 8 dan menjadi bekal uji rasio Bab 10 serta uji akar Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.4 uji perbandingan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suku berpangkat rendah menentukan pembandingnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Uji pangkat p</h2></summary>

<p><strong>Batas bab:</strong> Batas p = 1 menjadi garis pemisah: untuk p > 1 konvergen, untuk p ≤ 1 divergen. Pangkat yang bergantung pada k tidak dibahas di sini.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan kekonvergenan deret berbentuk ∑ 1/k^p secara ringkas dan memakainya sebagai pembanding baku.</p>

  <details>
  <summary><h3>A. Bentuk deret p dan batas pemisahnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan sifat deret p dan menempatkan p = 1 sebagai batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk 1/k^p</li>
    <li>Konvergen untuk p > 1</li>
    <li>Divergen untuk p ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑ 1/k^p konvergen tepat bila p > 1. Untuk p = 1 deretnya harmonik yang divergen, dan untuk p < 1 sukunya menurun terlalu lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuknya, tentukan nilai p, bandingkan dengan 1, lalu simpulkan kekonvergenannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k^{1,1} konvergen karena p > 1, sedangkan ∑ 1/k^{0,99} divergen. Latihan: tentukan sifat ∑ 1/k^{2/3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti lewat uji integral; buktinya sudah ada pada Bab 6 Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum uji integral Bab 6 dan menjadi pembanding baku bagi Bab 7 dan Bab 8. Sumber: Paul's Online Math Notes, *Calculus II — Special Series*, bagian p-series dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pangkat pecahan menghasilkan deret divergen.</p>

  </details>

  <details>
  <summary><h3>B. Deret p pada pangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai deret p dengan pangkat pecahan dengan membandingkannya terhadap 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat rasional</li>
    <li>Perbandingan dengan satu</li>
    <li>Bentuk akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat pecahan diperlakukan sama seperti pangkat lain: yang menentukan hanya apakah nilainya lebih besar atau lebih kecil dari 1. Bentuk akar hanyalah penulisan lain dari pangkat pecahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah bentuk akar menjadi pangkat, tentukan nilainya terhadap 1, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/√k sama dengan ∑ 1/k^{0,5} sehingga divergen. Latihan: tentukan sifat ∑ 1/∛(k²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai bentuk akar bersarang; hanya akar tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal penanganan akar pada uji batas Bab 8. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret p dengan eksponen pecahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat dua pada akar tanpa mengubahnya menjadi pangkat pecahan.</p>

  </details>

  <details>
  <summary><h3>C. Pemakaian deret p sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih deret p yang tepat sebagai pembanding pada uji banding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih pangkat</li>
    <li>Pembanding baku</li>
    <li>Pemeriksaan arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembanding pada uji banding hampir selalu berupa deret p. Pangkatnya ditentukan oleh selisih pangkat tertinggi pembilang dan penyebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan selisih pangkat, tulis pembanding 1/k^p, periksa sifatnya, lalu jalankan uji banding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ (k + 1)/(k³ + 2) dipilih pembanding 1/k² sehingga konvergen. Latihan: pilih pembanding untuk ∑ (k² + 3)/(k⁴ + k).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai pembanding geometri pada deret rasional; pilihan itu hanya untuk deret berpangkat tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi jembatan ke uji banding batas Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.3 deret p.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pangkat pembanding dari suku berpangkat rendah.</p>

  </details>

  <details>
  <summary><h3>D. Deret p yang digeser dan dikalikan konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret p dengan indeks awal bergeser atau pengali konstanta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran indeks</li>
    <li>Pengali konstanta</li>
    <li>Sifat yang tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran indeks awal dan pengali konstanta tidak mengubah kekonvergenan deret p. Keduanya hanya mengubah nilai jumlahnya, bukan sifatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuknya, keluarkan konstanta, tetapkan indeks awal, lalu simpulkan berdasarkan nilai p saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ dari k=2 sampai tak hingga 5/k³ konvergen karena p = 3 > 1. Latihan: tentukan sifat ∑ dari k=3 2/k^{0,5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menghitung nilai jumlah deret p; hanya sifatnya yang ditetapkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal sifat deret konvergen Bab 4. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.3 deret p dan sifatnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan deret p divergen karena indeks awalnya bukan 1.</p>

  </details>

  <details>
  <summary><h3>E. Batas uji pangkat p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret yang tidak termasuk deret p dan memilih uji lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat bergantung pada k</li>
    <li>Suku tambahan pada pangkat</li>
    <li>Peralihan uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret p hanya mencakup pangkat tetap. Bila pangkatnya bergantung pada k atau penyebutnya memuat tambahan yang tumbuh, deretnya memerlukan uji banding atau uji rasio.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah pangkatnya tetap, bila tidak beralih ke uji banding atau rasio, lalu tuliskan alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k^k bukan deret p sehingga memerlukan uji akar. Latihan: tentukan uji untuk ∑ 1/(k² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penyelesaian deret yang sangat rumit; pemilihan uji yang tepat menjadi fokus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 9 dan menyambung ke uji rasio Bab 10. Sumber: Paul's Online Math Notes, *Calculus II — Special Series*, bagian p-series dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji p pada deret dengan pangkat yang bergantung pada indeks.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Uji Rasio</h2></summary>

<p><strong>Batas bab:</strong> Uji rasio memberi kesimpulan tegas hanya bila limit nisbahnya bukan 1. Kasus L = 1 adalah kasus gagal yang harus ditangani uji lain, dan hal ini menjadi fokus Subbab E.</p>

<p><strong>Catatan:</strong> Bab ini memakai nisbah suku berurutan untuk menetapkan kekonvergenan deret, terutama pada deret yang memuat faktorial dan pangkat dengan basis tetap.</p>

  <details>
  <summary><h3>A. Pernyataan uji rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan uji rasio beserta tiga kemungkinan kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah |a_{k+1}/a_k|</li>
    <li>Kesimpulan untuk L < 1 dan L > 1</li>
    <li>Kasus gagal L = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila limit |a_{k+1}/a_k| sama dengan L, maka deret konvergen mutlak untuk L < 1, divergen untuk L > 1, dan uji tidak memberi kesimpulan untuk L = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun nisbah dua suku berurutan, sederhanakan, hitung limitnya, lalu pilih kesimpulan sesuai nilai L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/k! diperoleh nisbah 1/(k+1) dengan L = 0 sehingga deretnya konvergen. Latihan: selidiki ∑ k!/3^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti uji rasio; buktinya dirujuk pada perbandingan dengan deret geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji banding Bab 8 dan menjadi alat utama Subbab B sampai D. Sumber: Paul's Online Math Notes, *Calculus II — Ratio Test*, syarat, kesimpulan, dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi ketika L = 1 padahal uji tidak memberi kesimpulan.</p>

  </details>

  <details>
  <summary><h3>B. Uji rasio pada deret dengan faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan nisbah yang memuat faktorial tanpa menguraikan semua faktornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat (k+1)! = (k+1)k!</li>
    <li>Pembatalan faktor</li>
    <li>Hasil limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada nisbah yang memuat faktorial, faktor sekutu dibatalkan sehingga tersisa beberapa faktor sederhana. Cara ini menghindari penulisan faktorial secara panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nisbahnya, gunakan sifat faktorial, batalkan faktor sekutu, sederhanakan, lalu hitung limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/k! nisbahnya menjadi 1/(k+1) sehingga L = 0. Latihan: tentukan L untuk ∑ k!/k^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aproksimasi Stirling; pembatalan faktor sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada peta uji Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh uji rasio pada deret dengan faktorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguraikan faktorial menjadi perkalian panjang lalu kehilangan faktor yang seharusnya dibatalkan.</p>

  </details>

  <details>
  <summary><h3>C. Uji rasio pada deret berpangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret dengan pangkat k dan basis tetap lewat uji rasio.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk a^k</li>
    <li>Nisbah basis</li>
    <li>Nilai L sama dengan basis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret ∑ a^k, nisbah suku berurutan tepat sama dengan a sehingga L = |a|. Deretnya konvergen bila |a| < 1 dan divergen bila |a| > 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun nisbahnya, sederhanakan pangkatnya, baca nilai L, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (3/4)^k memberi L = 3/4 sehingga konvergen. Latihan: selidiki ∑ (5/2)^k/k².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji akar; uji itu dibahas pada Bab 11 sebagai pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar uji deret pangkat pada Buku 31 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 uji rasio.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca L dari pangkat tertinggi alih-alih dari nisbah suku berurutan.</p>

  </details>

  <details>
  <summary><h3>D. Uji rasio pada campuran pangkat dan faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pemenang pertumbuhan lewat nilai L yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah campuran</li>
    <li>Batas L</li>
    <li>Penafsiran hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret yang memuat pangkat dan faktorial sekaligus, uji rasio memberi L yang menunjukkan pemenangnya. Nilai L = 0 berarti faktorial menang, sedangkan L tak hingga berarti pangkat menang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun nisbahnya, batalkan faktor, hitung L, lalu tafsirkan hasilnya menurut jenis pertumbuhan yang dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 2^k/k! memberi L = 0 sehingga konvergen, sedangkan ∑ k!/2^k memberi L tak hingga sehingga divergen. Latihan: selidiki ∑ 3^k k!/k^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang L-nya bergantung pada k; kasus itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta memakai tangga pertumbuhan Buku 29 Bab 8. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 uji rasio dan uji akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap L = 0 berarti deret divergen karena nisbahnya mengecil.</p>

  </details>

  <details>
  <summary><h3>E. Kasus gagal L sama dengan satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret yang gagal diuji rasio dan memilih uji pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh deret p</li>
    <li>Penyebab kegagalan</li>
    <li>Uji pengganti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji rasio gagal pada deret p dan deret rasional, karena nisbahnya menuju 1. Pada kasus ini uji banding atau uji integral lebih tepat dan tetap memberi kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung L, bila L = 1 hentikan uji rasio, pilih uji banding atau integral, lalu lanjutkan dengan uji itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k² memberi L = 1 sehingga harus diselesaikan dengan uji integral atau uji p. Latihan: tentukan uji pengganti untuk ∑ 1/(k² + k).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa uji rasio pada semua deret; peralihan uji justru dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 12 serta Bab 16. Sumber: Paul's Online Math Notes, *Calculus II — Ratio Test*, syarat, kesimpulan, dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan perhitungan setelah L = 1 lalu menyimpulkan konvergensi.</p>

  </details>

  <details>
  <summary><h3>F. Memilih uji rasio secara tepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri deret yang paling cocok diselesaikan dengan uji rasio.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri faktorial</li>
    <li>Ciri pangkat tetap</li>
    <li>Ciri campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji rasio paling cocok untuk deret yang memuat faktorial, pangkat dengan basis tetap, atau campuran keduanya. Untuk deret rasional dan deret p, uji lain lebih hemat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali cirinya, bila memuat faktorial atau basis tetap pakai uji rasio, bila tidak pilih uji banding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ k²/2^k cocok untuk uji rasio karena memuat basis tetap 2. Latihan: pilih uji untuk ∑ k/(k³ + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret dengan basis yang berubah bersama k; kasus itu memakai uji akar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 10 dan menyambung ke uji akar Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 uji rasio.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji rasio pada deret rasional sehingga berakhir pada L = 1 tanpa kesimpulan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Uji Akar</h2></summary>

<p><strong>Batas bab:</strong> Uji akar dan uji rasio memiliki pola kesimpulan yang sama dan sama-sama gagal pada L = 1. Perbandingan keduanya menjadi isi Subbab D.</p>

<p><strong>Catatan:</strong> Bab ini memakai akar ke-k dari suku deret untuk menetapkan kekonvergenan, terutama pada deret yang pangkatnya bergantung pada indeks.</p>

  <details>
  <summary><h3>A. Pernyataan uji akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan uji akar dan memakainya pada deret bentuk pangkat k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar ke-k dari |a_k|</li>
    <li>Kesimpulan untuk L < 1 dan L > 1</li>
    <li>Kasus gagal L = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila limit akar ke-k dari |a_k| sama dengan L, deret konvergen mutlak untuk L < 1, divergen untuk L > 1, dan tidak disimpulkan apa pun untuk L = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil akar ke-k suku mutlaknya, sederhanakan, hitung limitnya, lalu simpulkan menurut nilai L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ (k/(2k+1))^k diperoleh akar ke-k menuju 1/2 sehingga deretnya konvergen. Latihan: selidiki ∑ (3/(k+2))^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan uji akar; buktinya dirujuk pada perbandingan dengan deret geometri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji rasio Bab 10 dan menjadi alat utama Subbab B sampai D. Sumber: Paul's Online Math Notes, *Calculus II — Root Test*, syarat, kesimpulan, dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar ke-k hanya pada sebagian faktor sehingga nilai L-nya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Menyederhanakan akar ke-k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan bentuk akar ke-k yang memuat pangkat dan bilangan tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat (ab)^{1/k}</li>
    <li>Pangkat yang saling menghapus</li>
    <li>Batas tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar ke-k menghapus pangkat ke-k, sedangkan akar ke-k dari bilangan tetap menuju 1. Kedua sifat ini yang membuat perhitungan uji akar menjadi sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan faktor berpangkat k, ambil akarnya, sederhanakan faktor tetap, lalu hitung limit tiap bagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar ke-k dari (7/3^k) sama dengan 7^{1/k}/3 yang menuju 1/3. Latihan: sederhanakan akar ke-k dari (5^k/k^k).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai fakta bahwa akar ke-k bilangan positif menuju 1 tanpa membuktikannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi keterampilan hitung utama pada bab ini. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 uji akar dan perbandingannya dengan uji rasio.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap akar ke-k dari bilangan tetap tetap bernilai bilangan itu.</p>

  </details>

  <details>
  <summary><h3>C. Uji akar pada deret dengan pangkat bergantung k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji akar sebagai alat utama ketika pangkat suku bergantung pada indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk b_k^k</li>
    <li>Akar yang menghapus pangkat</li>
    <li>Nilai L dari basis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berbentuk ∑ (b_k)^k paling tepat diselesaikan dengan uji akar, karena akar ke-k langsung memberi b_k. Limit b_k itulah nilai L yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis suku sebagai pangkat ke-k, ambil akarnya, hitung limit basisnya, lalu simpulkan menurut nilai L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (1 + 1/k)^{k²} memberi akar ke-k (1 + 1/k)^k yang menuju e > 1 sehingga divergen. Latihan: selidiki ∑ (k/(k+3))^{k}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan limit bentuk 1^∞ yang rumit; cukup hasil bakunya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai limit bentuk 1^∞ dari Buku 29 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 uji akar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi karena basisnya menuju 1 tanpa menghitung pangkatnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan uji akar dan uji rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara uji akar dan uji rasio berdasarkan bentuk deretnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan uji akar</li>
    <li>Kekuatan uji rasio</li>
    <li>Kesamaan pola kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji akar lebih kuat pada deret berpangkatan k, sedangkan uji rasio lebih mudah pada deret berfaktorial. Keduanya memakai ambang 1 dan sama-sama gagal pada L = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk sukunya, pilih uji yang lebih sederhana, lalu tuliskan alasan pemilihannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (k/3)^k lebih mudah dengan uji akar, sedangkan ∑ 3^k/k! lebih mudah dengan uji rasio. Latihan: pilih uji untuk ∑ (2k/(k+1))^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai kedua uji pada satu deret sebagai pembanding hasil; pemilihan satu uji dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai C dan menyiapkan peta keputusan Bab 12. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh uji akar pada deret dengan pangkat k.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji rasio pada deret berpangkatan k sehingga nisbahnya menjadi rumit.</p>

  </details>

  <details>
  <summary><h3>E. Kasus gagal uji akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret yang uji akarnya memberi L = 1 dan memilih uji pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret p dengan L = 1</li>
    <li>Deret rasional dengan L = 1</li>
    <li>Uji pengganti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji akar gagal pada deret p dan deret rasional karena akar ke-k dari 1/k^p menuju 1. Pada kasus ini uji banding atau uji integral tetap memberi kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung L, bila L = 1 hentikan, pilih uji banding atau integral, lalu lanjutkan sampai kesimpulan diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k^3 memberi L = 1 sehingga diselesaikan dengan uji p. Latihan: tentukan uji pengganti untuk ∑ 1/(k^{1,5}).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa uji akar pada deret rasional; peralihan uji dinilai sebagai bagian jawaban.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab D dan menjadi peringatan pada Bab 12. Sumber: Paul's Online Math Notes, *Calculus II — Root Test*, syarat, kesimpulan, dan contohnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi setelah memperoleh L = 1.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Membandingkan dan Memilih Uji: Peta Keputusan dan Tinjauan Terpadu</h2></summary>

<p><strong>Batas bab:</strong> Peta keputusan bersifat praktis dan tidak menambah uji baru. Setiap cabang pada peta merujuk pada bab tempat uji itu dibangun.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun seluruh uji yang telah dibangun menjadi satu peta keputusan, sehingga pemilihan uji dilakukan berdasarkan bentuk deret, bukan berdasarkan tebakan.</p>

  <details>
  <summary><h3>A. Urutan pemeriksaan yang hemat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan urutan pemeriksaan deret dari yang paling murah sampai yang paling mahal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji divergensi lebih dahulu</li>
    <li>Pengenalan bentuk baku</li>
    <li>Uji lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dimulai dari limit suku umum, lalu pengenalan bentuk baku seperti deret geometri dan deret p, baru kemudian uji banding, integral, rasio, atau akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit suku umum, kenali bentuk bakunya, pilih uji yang sesuai, lalu jalankan sampai kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (k+1)/(2k+3) langsung ditolak uji divergensi tanpa perlu uji lain. Latihan: urutkan pemeriksaan untuk ∑ k/2^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengikat urutan ini untuk semua deret; urutan dipilih demi kehematan langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji divergensi Bab 5 dan menjadi kerangka peta pada Subbab B. Sumber: Paul's Online Math Notes, *Calculus II — Strategy for Series*, peta keputusan pemilihan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai dari uji rasio padahal deretnya sudah dapat dikenali sebagai deret p.</p>

  </details>

  <details>
  <summary><h3>B. Peta keputusan berdasarkan bentuk suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan bentuk suku deret ke uji yang paling sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pangkat tetap</li>
    <li>Bentuk faktorial atau basis tetap</li>
    <li>Bentuk campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk deret p mengarah ke uji p, bentuk rasional ke uji banding, bentuk berfaktorial ke uji rasio, bentuk berpangkat k ke uji akar, dan bentuk menurun mulus ke uji integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuknya, ikuti cabang peta, jalankan ujinya, lalu periksa apakah kesimpulannya tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k ln k) berbentuk menurun mulus sehingga uji integral paling tepat. Latihan: petakan ∑ (k!)/5^k ke ujinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memuat bentuk di luar jangkauan uji yang dibahas; deret yang sangat khusus dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi acuan pada latihan Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.7 strategi menguji deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih uji dari kebiasaan, bukan dari bentuk suku deretnya.</p>

  </details>

  <details>
  <summary><h3>C. Membaca hasil uji yang tidak tegas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melanjutkan pemeriksaan ketika suatu uji tidak memberi kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus L = 1</li>
    <li>Peralihan uji</li>
    <li>Pencatatan alasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa uji memberi hasil tidak tegas, terutama uji rasio dan uji akar pada L = 1. Pada kasus itu pemeriksaan dilanjutkan dengan uji lain, dan alasan peralihan dicatat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali hasil tidak tegas, pilih uji pengganti yang sesuai bentuk, lalu lanjutkan sampai kesimpulan diperoleh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k² gagal di uji rasio tetapi selesai dengan uji p. Latihan: lanjutkan pemeriksaan ∑ 1/(k² + k) setelah uji rasio gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lanjutan di luar cakupan buku ini; pilihan dibatasi pada uji yang sudah dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 16. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 ringkasan uji konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi dari uji yang hasilnya tidak tegas.</p>

  </details>

  <details>
  <summary><h3>D. Tinjauan terpadu seluruh uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kekuatan dan batas setiap uji dalam satu tabel ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji divergensi</li>
    <li>Uji banding dan integral</li>
    <li>Uji rasio dan akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap uji memiliki jangkauan dan batasnya. Uji divergensi hanya menolak, uji banding memerlukan pembanding, uji integral memerlukan syarat fungsi, dan uji rasio serta akar gagal pada L = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel uji beserta syarat dan batasnya, lalu pakai tabel itu untuk memilih uji pada deret baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji rasio cocok untuk faktorial, uji integral untuk fungsi menurun mulus. Latihan: susun tabel serupa untuk lima uji pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian ulang setiap uji; tabel hanya merangkum pemakaiannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 5 sampai Bab 11 dalam satu tinjauan. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh pemilihan uji untuk deret campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu uji dapat menangani semua bentuk deret.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemilihan uji pada deret campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan uji yang tepat untuk deret campuran dan menyebutkan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret dengan akar</li>
    <li>Deret dengan logaritma</li>
    <li>Deret dengan dua jenis suku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret campuran sering menuntut penggabungan dua uji, misalnya uji banding untuk memilih pembanding lalu uji p untuk menetapkan sifat pembanding itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bagian dominan, pilih pembanding, tentukan uji untuk pembanding, lalu simpulkan deret aslinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k√(k+1)) dibandingkan dengan 1/k^{1,5} sehingga konvergen. Latihan: tentukan uji untuk ∑ ln k/k³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan nilai jumlah; hanya sifat konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menutup peta keputusan Bab 12. Sumber: Paul's Online Math Notes, *Calculus II — Strategy for Series*, peta keputusan pemilihan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembanding yang tidak sejenis sehingga uji bandingnya tidak memberi kesimpulan.</p>

  </details>

  <details>
  <summary><h3>F. Menyusun catatan keputusan sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat catatan keputusan pribadi yang dapat dipakai ulang pada soal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catatan bentuk dan uji</li>
    <li>Alasan pemilihan</li>
    <li>Pemeriksaan berkala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan keputusan yang baik memuat bentuk deret, uji yang dipakai, syaratnya, dan alasan pemilihannya. Catatan ini diperbarui setiap kali menemukan bentuk baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bentuk, uji, syarat, dan alasan; tambahkan baris baru saat menemukan bentuk yang belum tercatat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: catatan memuat baris 'faktorial → uji rasio → syarat L ≠ 1'. Latihan: tambahkan tiga baris dari soal yang sudah dikerjakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format catatan; isi dan kelengkapannya yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 12 dan menjadi bekal latihan terpadu Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.7 strategi menguji deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat uji tanpa mencatat syarat sehingga catatan tidak dapat dipakai ulang dengan aman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Deret Alternatif dan Uji Kebergantian</h2></summary>

<p><strong>Batas bab:</strong> Uji kebergantian hanya membuktikan konvergensi, tidak pernah membuktikan divergensi. Kesalahpahaman ini menjadi fokus Subbab D, dan galat taksirannya dibahas pada Subbab E.</p>

<p><strong>Catatan:</strong> Bab ini membahas deret yang tandanya bergantian dan menetapkan syarat cukup agar deret seperti itu konvergen.</p>

  <details>
  <summary><h3>A. Bentuk deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret berganti tanda dalam bentuk baku dan menentukan suku positifnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk (−1)^k b_k</li>
    <li>Bentuk (−1)^{k−1} b_k</li>
    <li>Syarat b_k ≥ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berganti tanda ditulis (−1)^k b_k atau (−1)^{k−1} b_k dengan b_k ≥ 0. Faktor tanda dipisahkan agar syarat uji hanya diperiksa pada b_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan faktor tanda, tentukan b_k, periksa tandanya, lalu tulis bentuk bakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret 1 − 1/2 + 1/3 − 1/4 + ... ditulis (−1)^{k−1}/k dengan b_k = 1/k. Latihan: tulis −1/2 + 1/4 − 1/8 + ... dalam bentuk baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memasukkan faktor tanda ke dalam b_k; pemisahan ini penting agar syarat uji tidak kacau.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan uji divergensi Bab 5 dan menjadi dasar Subbab B sampai E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 deret berganti tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan tanda ke dalam b_k sehingga syarat b_k ≥ 0 tidak terpenuhi.</p>

  </details>

  <details>
  <summary><h3>B. Syarat uji kebergantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kedua syarat uji kebergantian sebelum menyimpulkan konvergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>b_k menuju nol</li>
    <li>b_k menurun</li>
    <li>Kemenurunan cukup akhirnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berganti tanda konvergen bila b_k menurun dan b_k menuju 0. Kedua syarat wajib; memenuhi salah satunya saja tidak cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kemonotonan b_k lewat selisih atau turunan, periksa limitnya, lalu simpulkan bila keduanya terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b_k = 1/k menurun dan menuju 0 sehingga deret harmonik berganti tanda konvergen. Latihan: periksa kedua syarat untuk b_k = 1/√k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan uji kebergantian; buktinya dirujuk pada pengelompokan suku berpasangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi inti bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Alternating Series Test*, syarat b_k menurun dan menuju nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa limit b_k saja tanpa memeriksa kemonotonannya.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan kemenurunan b_k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan b_k menurun lewat turunan fungsi atau perbandingan langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan fungsi bersambung</li>
    <li>Perbandingan b_{k+1} dan b_k</li>
    <li>Perkecilan penyebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemenurunan dibuktikan dengan menunjukkan b_{k+1} ≤ b_k, atau lewat turunan fungsi yang memperluas b_k. Bila turunannya negatif pada selang yang relevan, barisan b_k menurun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk fungsi f(x) yang sesuai, hitung turunannya, tentukan tandanya, lalu simpulkan kemonotonannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b_k = k/(k² + 1) menurun untuk k ≥ 2 karena turunan f'(x) = (1 − x²)/(x² + 1)² negatif untuk x > 1. Latihan: buktikan b_k = 1/(k ln k) menurun untuk k ≥ 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian formal lewat induksi; turunan atau perbandingan langsung dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi keterampilan yang diuji pada latihan Bab 17. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 uji deret berganti tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kemenurunan dari dua suku pertama tanpa memeriksa bentuk umumnya.</p>

  </details>

  <details>
  <summary><h3>D. Uji ini tidak membuktikan divergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan batas uji kebergantian dan memilih uji lain saat syaratnya gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan b_k menuju nol</li>
    <li>Uji divergensi sebagai pengganti</li>
    <li>Kasus kemenurunan gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila b_k tidak menuju nol, deretnya divergen menurut uji divergensi, bukan menurut uji kebergantian. Bila kemenurunan gagal tetapi b_k menuju nol, uji ini tidak memberi kesimpulan apa pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa limit b_k, bila tidak nol pakai uji divergensi, bila nol tetapi tidak menurun cari uji lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (−1)^k k²/(k² + 5) divergen karena b_k menuju 1. Latihan: tentukan kesimpulan untuk deret berganti tanda dengan b_k = (2 + (−1)^k)/k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang konvergen meski b_k tidak monoton; contoh seperti itu dihindari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 16. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret harmonik berganti tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari kegagalan kemenurunan saja.</p>

  </details>

  <details>
  <summary><h3>E. Galat taksiran deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat penghentian deret berganti tanda dengan suku pertama yang dibuang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat oleh b_{N+1}</li>
    <li>Arah galat</li>
    <li>Pemilihan N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret berganti tanda yang memenuhi syarat, galat penghentian tidak melebihi suku pertama yang dibuang, dan tanda galatnya mengikuti tanda suku itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan pada N, ambil suku berikutnya sebagai batas galat, lalu pilih N agar batasnya di bawah toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk deret harmonik berganti tanda, menghentikan pada 100 suku memberi galat di bawah 1/101 ≈ 0,0099. Latihan: tentukan N agar galatnya di bawah 0,001.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan bukti batas galat; batas dipakai sebagai akibat langsung syarat uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menyambung ke penaksiran jumlah pada Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 deret berganti tanda.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku terakhir yang dijumlahkan sebagai batas galat, bukan suku berikutnya.</p>

  </details>

  <details>
  <summary><h3>F. Membedakan konvergensi bersyarat dari mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret berganti tanda yang konvergen tetapi tidak konvergen mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh harmonik berganti tanda</li>
    <li>Nilai mutlaknya divergen</li>
    <li>Istilah konvergensi bersyarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret harmonik berganti tanda konvergen, tetapi deret nilai mutlaknya divergen. Deret seperti ini disebut konvergen bersyarat, dan pembahasannya dilanjutkan pada Bab 14.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa konvergensi deret aslinya, periksa deret nilai mutlaknya, lalu bandingkan kedua hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^{k−1}/k konvergen, sedangkan ∑ 1/k divergen sehingga konvergensinya bersyarat. Latihan: periksa ∑ (−1)^{k−1}/k² terhadap kedua jenis konvergensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penataan ulang suku; topik itu di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 13 dan menyambung langsung ke konvergensi mutlak pada Bab 14. Sumber: Paul's Online Math Notes, *Calculus II — Alternating Series Test*, syarat b_k menurun dan menuju nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut deret berganti tanda konvergen mutlak hanya karena deret aslinya konvergen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Konvergensi Mutlak dan Hubungannya dengan Kebergantian</h2></summary>

<p><strong>Batas bab:</strong> Semua uji untuk deret positif dipakai ulang pada deret nilai mutlak. Bab ini tidak menambah uji baru, tetapi menata urutan pemeriksaan deret berganti tanda.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan konvergensi mutlak, menjelaskan mengapa konvergensi mutlak lebih kuat daripada konvergensi biasa, dan memisahkan deret bersyarat dari deret mutlak.</p>

  <details>
  <summary><h3>A. Definisi konvergensi mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi konvergensi mutlak dan menyebutkan akibatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret nilai mutlak</li>
    <li>Konvergensi mutlak</li>
    <li>Akibat pada deret asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ∑ a_k disebut konvergen mutlak bila ∑ |a_k| konvergen. Konvergensi mutlak selalu mengakibatkan konvergensi deret aslinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk deret nilai mutlaknya, uji dengan uji deret positif, lalu simpulkan konvergensi deret aslinya bila berhasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k/k² konvergen mutlak karena ∑ 1/k² konvergen. Latihan: periksa ∑ (−1)^k/k³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan implikasi mutlak ke konvergensi biasa; implikasi dipakai sebagai sifat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret berganti tanda Bab 13 dan menjadi dasar Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Absolute Convergence*, definisi dan hubungannya dengan konvergensi biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut deret konvergen mutlak hanya karena deret aslinya konvergen.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa mutlak lebih kuat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan satu arah antara konvergensi mutlak dan konvergensi biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi satu arah</li>
    <li>Contoh arah sebaliknya</li>
    <li>Kegunaan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi mutlak menjamin konvergensi biasa, tetapi tidak sebaliknya. Deret harmonik berganti tanda konvergen, sedangkan deret nilai mutlaknya divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kedua deretnya, bandingkan hasilnya, lalu tentukan jenis konvergensi yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^{k−1}/k konvergen bersyarat, sedangkan ∑ (−1)^{k−1}/k² konvergen mutlak. Latihan: klasifikasikan ∑ (−1)^{k−1}/√k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang penataannya diubah; topik itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi alasan urutan pemeriksaan pada Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 konvergensi mutlak dan bersyarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan konvergensi mutlak dari konvergensi biasa sehingga deret bersyarat salah golongkan.</p>

  </details>

  <details>
  <summary><h3>C. Memakai uji deret positif pada nilai mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan uji banding, integral, rasio, dan akar pada deret nilai mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji banding pada |a_k|</li>
    <li>Uji rasio pada |a_k|</li>
    <li>Syarat suku tak negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret nilai mutlak selalu bersuku tak negatif, sehingga seluruh uji deret positif berlaku. Uji rasio pada nilai mutlak bahkan memberi sekaligus konvergensi mutlaknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai mutlak, pilih uji positif yang sesuai bentuk, jalankan, lalu simpulkan jenis konvergensinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k k/2^k konvergen mutlak karena uji rasio pada |a_k| memberi L = 1/2. Latihan: periksa ∑ (−1)^k/k! dengan uji rasio.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji kebergantian untuk membuktikan konvergensi mutlak; uji itu tidak menentukan itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi langkah utama pada Subbab D. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret yang konvergen mutlak dan bersyarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji kebergantian untuk menyimpulkan konvergensi mutlak.</p>

  </details>

  <details>
  <summary><h3>D. Urutan pemeriksaan deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan pemeriksaan yang efisien pada deret berganti tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mutlak lebih dahulu</li>
    <li>Uji kebergantian sebagai cadangan</li>
    <li>Kesimpulan jenis konvergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan dimulai dari deret nilai mutlak. Bila konvergen, deretnya konvergen mutlak dan selesai. Bila divergen, deret aslinya masih mungkin konvergen bersyarat dan diperiksa dengan uji kebergantian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai mutlak, bila gagal lanjut ke uji kebergantian, lalu simpulkan jenis konvergensinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k/k gagal di nilai mutlak tetapi lolos uji kebergantian sehingga konvergen bersyarat. Latihan: terapkan urutan ini pada ∑ (−1)^k/(2k + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memaksa urutan ini bila uji kebergantian jelas lebih mudah; urutan dipilih demi kehematan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C serta menjadi procedur baku pada latihan Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 konvergensi mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi deret berganti tanda hanya karena deret nilai mutlaknya divergen.</p>

  </details>

  <details>
  <summary><h3>E. Deret mutlak sebagai jaminan penataan ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa konvergensi mutlak membuat jumlah deret tidak bergantung pada urutan suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penataan ulang suku</li>
    <li>Deret bersyarat sensitif urutan</li>
    <li>Kesimpulan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret konvergen mutlak, penataan ulang suku tidak mengubah jumlahnya. Pada deret bersyarat, penataan ulang dapat mengubah jumlah, sehingga operasi seperti pengelompokan harus hati-hati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jenis konvergensinya, bila mutlak operasi penataan diizinkan, bila bersyarat operasi itu dihindari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah ∑ (−1)^k/k² tidak berubah walau suku ditata ulang, sedangkan deret harmonik berganti tanda berubah bila ditata ulang. Latihan: jelaskan mengapa pengelompokan pada deret bersyarat berisiko.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun contoh penataan ulang yang mengubah jumlah secara rinci; cukup dinyatakan akibatnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 16. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 konvergensi mutlak dan bersyarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menata ulang suku deret bersyarat lalu menganggap jumlahnya tetap.</p>

  </details>

  <details>
  <summary><h3>F. Menuliskan kesimpulan jenis konvergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kesimpulan yang membedakan mutlak, bersyarat, dan divergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga jenis kesimpulan</li>
    <li>Alasan tiap kesimpulan</li>
    <li>Penulisan yang ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap deret berganti tanda diakhiri dengan salah satu dari tiga kesimpulan: konvergen mutlak, konvergen bersyarat, atau divergen. Alasan tiap kesimpulan harus disebut agar dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai mutlak, periksa deret aslinya, lalu tulis kesimpulan beserta alasan dan uji yang dipakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k/√k konvergen bersyarat karena nilai mutlaknya deret p dengan p = 0,5. Latihan: tulis kesimpulan untuk ∑ (−1)^k k/(k² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan nilai jumlah; hanya jenis konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 14 dan menyambung ke uji perbandingan pada nilai mutlak Bab 15. Sumber: Paul's Online Math Notes, *Calculus II — Absolute Convergence*, definisi dan hubungannya dengan konvergensi biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesimpulan tanpa menyebut uji yang dipakai sehingga tidak dapat diperiksa ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Uji Perbandingan pada Nilai Mutlak Deret</h2></summary>

<p><strong>Batas bab:</strong> Perbandingan hanya sah bila ketaksamaan berlaku untuk nilai mutlak suku. Batas bawah tidak diperlukan di sini, sehingga uji ini hanya cocok untuk membuktikan konvergensi.</p>

<p><strong>Catatan:</strong> Bab ini memakai perbandingan pada deret nilai mutlak untuk membuktikan konvergensi mutlak deret yang sukunya berayun karena trigonometri atau tanda berganti.</p>

  <details>
  <summary><h3>A. Membentuk deret nilai mutlak pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun deret nilai mutlak yang lebih besar dari deret aslinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat |sin k| ≤ 1</li>
    <li>Sifat |cos k| ≤ 1</li>
    <li>Pembanding tanpa faktor berayun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor berayun seperti sin k, cos k, atau (−1)^k memiliki nilai mutlak paling besar 1. Menggantinya dengan 1 menghasilkan deret pembanding yang lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan faktor berayun, ganti dengan batas nilainya, tulis pembandingnya, lalu periksa sifatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |sin k|/k² ≤ 1/k² sehingga ∑ sin k/k² konvergen mutlak. Latihan: susun pembanding untuk ∑ cos(3k)/k³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran yang lebih tajam; penggantian dengan 1 sudah cukup untuk konvergensi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan konvergensi mutlak Bab 14 dan menjadi langkah pertama Subbab B sampai E. Sumber: Paul's Online Math Notes, *Calculus II — Absolute Convergence*, perbandingan nilai mutlak pada deret campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti faktor berayun dengan 0 sehingga pembandingnya menjadi nol.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan dengan deret p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret p sebagai pembanding nilai mutlak dan menentukan batas pangkatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat minimum</li>
    <li>Syarat p > 1</li>
    <li>Kesimpulan mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila nilai mutlak suku deret tidak melebihi 1/k^p dengan p > 1, deretnya konvergen mutlak. Nilai p menjadi penentu utama pada deret yang memuat pangkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pangkat pada penyebut, susun pembanding 1/k^p, periksa p > 1, lalu simpulkan konvergensi mutlaknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k/(k^{1,5} + 1) konvergen mutlak karena p = 1,5 > 1. Latihan: periksa ∑ sin k/k^{0,5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret yang pangkatnya bergantung pada k; kasus itu diuji pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi dasar kesimpulan pada deret trigonometri. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 uji perbandingan nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat p > 1 sehingga deret dengan p = 0,5 disebut konvergen mutlak.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan dengan deret geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret geometri sebagai pembanding nilai mutlak pada deret berpangkatan k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r^k</li>
    <li>Syarat r < 1</li>
    <li>Kesimpulan mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan nilai mutlak suku tidak melebihi suatu r^k dengan r < 1 pasti konvergen mutlak. Pembanding geometri dipakai bila suku deret memuat pangkat k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari pangkat dominan, susun pembanding r^k, periksa r < 1, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−2/3)^k k konvergen mutlak karena |a_k| ≤ (2/3)^k untuk k yang cukup besar. Latihan: periksa ∑ (−3/4)^k/k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut pembuktian ketaksamaan untuk semua k; cukup untuk k yang cukup besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal uji rasio pada nilai mutlak. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret berayun yang dibandingkan lewat nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai basis lebih besar dari 1 sebagai pembanding geometri sehingga kesimpulannya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Ketika perbandingan mutlak gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret yang perbandingan nilai mutlaknya gagal tetapi deret aslinya tetap konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan mutlak gagal</li>
    <li>Uji kebergantian</li>
    <li>Konvergensi bersyarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila deret nilai mutlaknya divergen, deret aslinya belum tentu divergen. Deret berganti tanda dapat diperiksa dengan uji kebergantian dan menghasilkan konvergensi bersyarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai mutlak, bila gagal lanjutkan dengan uji kebergantian, lalu simpulkan jenis konvergensinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k/k gagal di perbandingan mutlak tetapi konvergen bersyarat. Latihan: periksa ∑ (−1)^k sin(k)/k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji lain di luar cakupan; pilihan dibatasi uji yang sudah dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai urutan pemeriksaan Bab 14 Subbab D. Sumber: Paul's Online Math Notes, *Calculus II — Absolute Convergence*, perbandingan nilai mutlak pada deret campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi deret asli karena perbandingan nilainya gagal.</p>

  </details>

  <details>
  <summary><h3>E. Menuliskan bukti konvergensi mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bukti konvergensi mutlak dalam tiga sampai lima baris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan nilai mutlak</li>
    <li>Pembanding baku</li>
    <li>Kesimpulan mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti konvergensi mutlak cukup memuat ketaksamaan nilai mutlak, pembanding baku yang konvergen, dan kesimpulan. Ketiga bagian itu harus tampak berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketaksamaannya, sebut pembandingnya beserta sifatnya, lalu tutup dengan kesimpulan konvergensi mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |sin k|/k² ≤ 1/k² dan ∑ 1/k² konvergen sehingga ∑ sin k/k² konvergen mutlak. Latihan: tulis bukti untuk ∑ cos k/k⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut penulisan kuantor; urutan dan kelengkapan alasan menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 15 dan menyambung ke kesalahan umum Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 perbandingan pada nilai mutlak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan kesimpulan mutlak tanpa menyebut sifat pembandingnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum pada Deret Tak Hingga</h2></summary>

<p><strong>Batas bab:</strong> Bab ini tidak menambah uji baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun, sehingga pembaca dapat kembali ke sumbernya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada uji konvergensi dan menunjukkan cara memeriksa diri agar kekeliruan itu tidak lolos.</p>

  <details>
  <summary><h3>A. Menyimpulkan konvergensi dari suku menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kekeliruan terbesar pada deret, yaitu membalik arah uji divergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu bukan cukup</li>
    <li>Contoh harmonik</li>
    <li>Pemeriksaan lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku yang menuju nol hanya syarat perlu. Deret harmonik menunjukkan syarat itu tidak cukup, sehingga setelah limit suku nol, pemeriksaan wajib dilanjutkan dengan uji lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit suku umum, bila nol jangan berhenti, lalu pilih uji sesuai bentuk deretnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k memberi suku menuju 0 tetapi deretnya divergen. Latihan: lanjutkan pemeriksaan ∑ 1/(k ln k) setelah suku umumnya menuju nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti harmonik; buktinya ada pada Bab 3 Subbab C dan Bab 6 Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 5 Subbab C dan menjadi peringatan pertama bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Series Basics*, bagian kesalahan lazim pada deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan 'suku menuju nol maka deret konvergen' sebagai kesimpulan akhir.</p>

  </details>

  <details>
  <summary><h3>B. Memakai uji rasio pada deret yang tidak cocok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deret yang uji rasionya berakhir tanpa kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus L = 1</li>
    <li>Deret p dan deret rasional</li>
    <li>Peralihan uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji rasio gagal pada deret p dan deret rasional karena L = 1. Menyimpulkan konvergensi dari kasus itu adalah kekeliruan yang sering terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung L, bila L = 1 hentikan uji rasio, lalu lanjutkan dengan uji banding atau uji p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k³ memberi L = 1 tetapi deretnya konvergen menurut uji p. Latihan: perbaiki pemeriksaan ∑ 1/(k² + 1) yang berhenti di uji rasio.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lanjutan di luar cakupan; pilihan dibatasi uji yang sudah dibangun.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 10 Subbab E dan Bab 12 Subbab C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.7 catatan peringatan pada uji deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan perhitungan dari L = 1 lalu menyimpulkan konvergensi.</p>

  </details>

  <details>
  <summary><h3>C. Membalik arah uji perbandingan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa arah ketaksamaan sebelum menyimpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah konvergen</li>
    <li>Arah divergen</li>
    <li>Pembanding yang salah arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah ketaksamaan menentukan kesimpulan. Perbandingan dengan deret konvergen hanya berguna bila suku deret yang diuji lebih kecil, dan sebaliknya untuk divergensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai arah ketaksamaannya, periksa sifat pembandingnya, lalu pastikan kombinasi keduanya memang menghasilkan kesimpulan yang dituju.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan ∑ 1/k dengan 1/k² yang lebih kecil tidak membuktikan apa pun. Latihan: perbaiki perbandingan untuk ∑ 1/(k + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut ketaksamaan terketat; hanya arah yang benar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 7 Subbab A dan Bab 8 Subbab D. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 peringatan pada pemakaian uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembanding yang lebih kecil untuk membuktikan konvergensi.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan syarat uji akar dan uji integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat fungsi dan syarat suku sebelum memakai uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat monoton</li>
    <li>Syarat positif</li>
    <li>Akibat syarat yang dilanggar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji integral menuntut fungsi positif dan menurun, sedangkan uji akar dan rasio menuntut suku tak nol. Syarat yang dilanggar membuat kesimpulan uji tidak berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat tiap uji lebih dahulu, catat hasilnya, lalu jalankan uji hanya bila syaratnya terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji integral pada fungsi yang naik lalu turun memerlukan pembatasan selang. Latihan: periksa syarat uji untuk ∑ k e^{−k}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat yang lebih halus daripada yang disebutkan; cukup syarat baku tiap uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 6 Subbab A dan Bab 11 Subbab A. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, catatan kesalahan mahasiswa pada deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai uji integral pada fungsi yang tidak monoton tanpa membatasi selangnya.</p>

  </details>

  <details>
  <summary><h3>E. Kekeliruan pada deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penyimpulan divergensi dari kegagalan uji kebergantian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kebergantian tidak menolak</li>
    <li>Peran uji divergensi</li>
    <li>Penulisan jenis konvergensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kebergantian hanya membuktikan konvergensi. Kegagalannya tidak berarti divergensi, sehingga penolakan harus memakai uji divergensi atau bukti lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa limit suku mutlaknya, bila tidak nol tolak dengan uji divergensi, bila nol nyatakan bahwa uji kebergantian tidak menyimpulkan apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret dengan b_k = (2 + (−1)^k)/k tidak dapat ditolak lewat uji kebergantian. Latihan: tentukan kesimpulan yang sah untuk deret itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret berganti tanda yang rumit di luar contoh baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merujuk pada Bab 13 Subbab D dan menjadi peringatan terakhir bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Series Basics*, bagian kesalahan lazim pada deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari kegagalan kemenurunan b_k.</p>

  </details>

  <details>
  <summary><h3>F. Kekeliruan mencampur jumlah dan suku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga batas antara nilai jumlah deret dan nilai sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah deret</li>
    <li>Suku tunggal</li>
    <li>Kesalahan satuan dan tafsir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah deret dan suku tunggal memiliki arti berbeda. Menyamakan keduanya menimbulkan kesalahan tafsir, terutama pada penaksiran sisa dan penerapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai objek yang dihitung, tulis satuannya, lalu periksa apakah hasilnya masuk akal sebagai jumlah atau suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada deret geometri 1/2 + 1/4 + ... jumlahnya 1, bukan 1/2. Latihan: periksa tafsiran hasil pada satu soal penerapan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesalahan satuan pada bidang lain; fokus pada deret.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 16 dan menyambung ke latihan terpadu Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.7 catatan peringatan pada uji deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan jumlah deret sama dengan suku terakhirnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Uji Konvergensi</h2></summary>

<p><strong>Batas bab:</strong> Seluruh uji yang dipakai sudah dibahas pada Bab 5 sampai Bab 15. Tidak ada materi baru, dan setiap jawaban dituntut menyebut uji beserta alasannya.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun latihan yang menuntut pemilihan uji dari beberapa kemungkinan, bukan pemakaian satu uji yang baru saja diajarkan.</p>

  <details>
  <summary><h3>A. Latihan deret rasional dan akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan deret rasional dan berakar dengan uji yang paling hemat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji divergensi lebih dahulu</li>
    <li>Uji banding batas</li>
    <li>Uji p untuk pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret rasional biasanya diselesaikan dengan uji banding batas terhadap deret p. Deret berakar menuntut penulisan ulang akar menjadi pangkat sebelum pembandingnya ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa suku umum, ubah akar menjadi pangkat, pilih pembanding, jalankan uji batas, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (k + 1)/(k³ + 2) konvergen karena pembandingnya 1/k². Latihan: selidiki ∑ √k/(k² + 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan nilai jumlah; hanya sifat konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 8 dan Bab 9 dalam bentuk soal. Sumber: Paul's Online Math Notes, *Calculus II — Strategy for Series*, himpunan latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pembanding dari pangkat yang salah setelah akar diubah menjadi pangkat.</p>

  </details>

  <details>
  <summary><h3>B. Latihan deret dengan faktorial dan pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji rasio atau uji akar pada deret berfaktorial dan berpangkatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rasio untuk faktorial</li>
    <li>Uji akar untuk pangkat k</li>
    <li>Penafsiran L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji rasio lebih mudah pada deret berfaktorial karena faktor dapat dibatalkan, sedangkan uji akar lebih mudah pada deret yang seluruh sukunya berpangkat k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuknya, pilih uji, sederhanakan, hitung L, lalu simpulkan beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ k!/10^k divergen karena L = ∞ pada uji rasio. Latihan: selidiki ∑ (k/4)^k dengan uji akar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mempermasalahkan pemakaian uji alternatif selama kesimpulannya sahih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 10 dan Bab 11 dalam bentuk soal. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 soal latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan faktorial secara keliru sehingga nilai L-nya salah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jenis konvergensi deret berganti tanda secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan nilai mutlak</li>
    <li>Uji kebergantian</li>
    <li>Kesimpulan tiga jenis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berganti tanda diperiksa dari nilai mutlaknya lebih dahulu, lalu dari deret aslinya. Kesimpulannya harus menyebut mutlak, bersyarat, atau divergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai mutlak, bila gagal uji kebergantian, lalu tulis kesimpulan beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^k/(k + 2) konvergen bersyarat. Latihan: klasifikasikan ∑ (−1)^k k/(k³ + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penataan ulang suku; hanya jenis konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 13 dan Bab 14 dalam bentuk soal. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1–11.7 soal latihan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mutlak hanya karena uji kebergantian berhasil.</p>

  </details>

  <details>
  <summary><h3>D. Latihan deret trigonometri dan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret yang memuat sin, cos, atau logaritma dengan perbandingan nilai mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas fungsi trigonometri</li>
    <li>Perbandingan logaritma</li>
    <li>Uji integral untuk logaritma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi trigonometri dibatasi oleh 1 sehingga perbandingan nilai mutlak mudah disusun. Logaritma memerlukan uji integral karena pertumbuhannya lambat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali fungsi yang muncul, pilih batas atau uji integral, jalankan, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ sin k/k² konvergen mutlak, sedangkan ∑ 1/(k ln k) divergen menurut uji integral. Latihan: selidiki ∑ cos k/k^{1,5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut integral yang rumit; hanya integral dasar yang muncul pada uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 6 dan Bab 15 dalam bentuk soal. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Series*, soal bertingkat pemilihan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret dengan suku berayun selalu divergen.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menuliskan alasan pemilihan uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan alasan pemilihan uji dalam satu kalimat yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan berbasis bentuk</li>
    <li>Sebutan syarat</li>
    <li>Kesimpulan ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alasan pemilihan uji harus berbasis bentuk deret dan syarat uji, bukan kebiasaan. Alasan yang baik dapat diperiksa ulang oleh pembaca lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebut bentuk deretnya, sebut uji dan syaratnya, lalu tutup dengan kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'deret berfaktorial, uji rasio dengan L = 0 < 1, konvergen mutlak'. Latihan: tulis alasan untuk tiga deret pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut panjang tertentu; kejelasan alasannya yang dinilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menutup latihan terpadu. Sumber: Paul's Online Math Notes, *Calculus II — Strategy for Series*, himpunan latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nama uji tanpa menyebut alasan pemilihannya.</p>

  </details>

  <details>
  <summary><h3>F. Latihan memeriksa jawaban sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kembali jawaban uji konvergensi yang telah ditulis dan menemukan langkah yang tidak sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan syarat uji</li>
    <li>Pemeriksaan arah kesimpulan</li>
    <li>Perbaikan jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban uji konvergensi diperiksa dari tiga sisi: syarat ujinya terpenuhi, arah kesimpulannya sesuai, dan tidak ada langkah yang melompat. Ketiga pemeriksaan ini menangkap sebagian besar kekeliruan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca jawaban baris demi baris, tandai uji yang dipakai, periksa syaratnya, lalu perbaiki langkah yang tidak sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban yang menyimpulkan konvergensi dari uji rasio dengan L = 1 perlu diganti uji banding. Latihan: periksa tiga jawaban yang sudah dikerjakan pada Subbab A sampai D.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menilai kerapian tulisan; yang dinilai kesahihan langkah dan kelengkapan syarat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 17 dan menjadi bekal pemeriksaan diri sebelum studi kasus Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1–11.7 soal latihan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemeriksaan syarat karena bentuk deretnya tampak sudah dikenal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendahuluan Deret Fungsi dan Kekonvergenannya</h2></summary>

<p><strong>Batas bab:</strong> Pembahasan berhenti pada deret fungsi secara umum. Deret pangkat dengan radius dan operasinya menjadi isi Buku 31, sedangkan deret Taylor menjadi isi Buku 32.</p>

<p><strong>Catatan:</strong> Bab ini memperluas pembahasan deret bilangan ke deret yang sukunya berupa fungsi, dengan penekanan pada penentuan daerah kekonvergenannya.</p>

  <details>
  <summary><h3>A. Deret fungsi dan jumlah parsialnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan deret fungsi dan membentuk jumlah parsial fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku f_k(x)</li>
    <li>Jumlah parsial S_n(x)</li>
    <li>Nilai deret pada titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret fungsi berbentuk ∑ f_k(x) dengan jumlah parsial S_n(x). Pada setiap titik x, deret ini menjadi deret bilangan yang dapat diperiksa dengan uji dari bab sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis jumlah parsialnya, pilih titik x, periksa kekonvergenan deret bilangannya, lalu tulis fungsi jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k memiliki jumlah parsial (1 − x^{n+1})/(1 − x) yang konvergen untuk |x| < 1. Latihan: tulis jumlah parsial ∑ x^k/k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai kekonvergenan seragam; hal itu menjadi isi Buku 31 Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan deret bilangan Bab 3 dan menjadi dasar Subbab B sampai E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 pengantar deret fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan deret fungsi dengan rumus deret bilangan tanpa memeriksa titiknya.</p>

  </details>

  <details>
  <summary><h3>B. Daerah kekonvergenan deret fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan himpunan titik tempat deret fungsi konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan per titik</li>
    <li>Batas daerah</li>
    <li>Penulisan selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah kekonvergenan adalah himpunan semua x yang membuat deret bilangannya konvergen. Batasnya ditentukan oleh uji yang dipakai, biasanya uji rasio atau uji akar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji pada suku mutlaknya, selesaikan ketaksamaan yang muncul, periksa titik batasnya, lalu tulis daerahnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k konvergen untuk |x| < 1 dan divergen di x = 1 serta konvergen di x = −1. Latihan: tentukan daerah kekonvergenan ∑ x^k/k².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas deret fungsi yang daerahnya rumit; daerahnya selalu berbentuk selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan menjadi bekal deret pangkat pada Buku 31 Bab 3. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, bagian deret fungsi sebagai pendahuluan deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan daerah kekonvergenan tanpa memeriksa titik batasnya.</p>

  </details>

  <details>
  <summary><h3>C. Uji rasio pada deret fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji rasio untuk memperoleh batas daerah kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nisbah |f_{k+1}/f_k|</li>
    <li>Ketaksamaan dalam x</li>
    <li>Batas daerah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji rasio pada deret fungsi menghasilkan ketaksamaan dalam x. Himpunan x yang memenuhi ketaksamaan itu adalah bagian dalam daerah kekonvergenan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun nisbahnya, sederhanakan sebagai fungsi x, selesaikan ketaksamaan kurang dari 1, lalu periksa batasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k/k! memberi nisbah |x|/(k+1) yang menuju 0 untuk semua x sehingga daerahnya seluruh garis real. Latihan: tentukan daerah untuk ∑ x^k/k².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji akar pada deret fungsi; uji rasio sudah memadai untuk contoh yang dipilih.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan menjadi keterampilan inti bab ini. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret fungsi sederhana dan daerah kekonvergenannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan ketaksamaan tanpa memeriksa apakah nisbahnya bergantung pada x.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi jumlah dan sifatnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi jumlah deret dan memeriksa sifatnya pada daerah kekonvergenan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi jumlah S(x)</li>
    <li>Kesinambungan pada daerah</li>
    <li>Peringatan di titik batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi jumlah S(x) adalah nilai deret pada setiap titik daerahnya. Sifat S pada titik batas dapat berbeda dari sifatnya di dalam daerah, sehingga pemeriksaan batas selalu dilakukan terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan daerahnya, tulis fungsi jumlahnya, lalu periksa perilakunya di dalam dan di titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ x^k memberi S(x) = 1/(1 − x) untuk |x| < 1, sedangkan di x = 1 deretnya divergen. Latihan: tentukan S(x) untuk ∑ x^k/2^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penukaran limit dengan turunan atau integral; hal itu menjadi isi Buku 31 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab B dan C dan menyiapkan deret pangkat pada Buku 31. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 deret fungsi dan jumlah parsialnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi jumlah berlaku juga pada titik batas yang sebenarnya divergen.</p>

  </details>

  <details>
  <summary><h3>E. Kaitan deret fungsi dengan deret pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa deret pangkat adalah bentuk khusus deret fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk c_k(x − a)^k</li>
    <li>Kaitan dengan deret fungsi umum</li>
    <li>Jembatan ke Buku 31</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret pangkat adalah deret fungsi dengan suku berbentuk c_k(x − a)^k. Karena itu seluruh gagasan pada bab ini berlaku, dan Buku 31 hanya menambahkan struktur khusus pada daerah kekonvergenannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuk sukunya, tetapkan a dan c_k, lalu tentukan daerahnya dengan uji yang sama seperti pada bab ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (x − 2)^k/3^k adalah deret pangkat dengan a = 2 dan c_k = 1/3^k. Latihan: tentukan a dan c_k untuk ∑ k x^k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas radius konvergensi secara khusus; topik itu menjadi isi Buku 31 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 18 dan menyambung langsung ke Buku 31. Sumber: Paul's Online Math Notes, *Calculus II — Power Series*, bagian deret fungsi sebagai pendahuluan deret pangkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap deret pangkat memiliki daerah kekonvergenan yang selalu berbentuk seluruh garis real.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Aplikasi Menghitung Nilai Konstanta melalui Deret</h2></summary>

<p><strong>Batas bab:</strong> Penaksiran selalu disertai batas galat. Tanpa batas galat, angka hasil penaksiran tidak dapat dipertanggungjawabkan ketelitiannya.</p>

<p><strong>Catatan:</strong> Bab ini memakai deret yang kekonvergenannya sudah ditetapkan untuk menaksir nilai konstanta dan memilih banyak suku yang diperlukan.</p>

  <details>
  <summary><h3>A. Menaksir jumlah dengan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah deret dan menyertakan batas galat taksirannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah parsial</li>
    <li>Batas sisa</li>
    <li>Pemilihan N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran jumlah deret adalah jumlah parsial S_N, dengan galat sebesar sisa deret. Batas sisa menentukan ketelitian yang dapat dijamin dari taksiran itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih N, hitung S_N, taksir batas sisanya dengan uji yang sesuai, lalu tulis hasil beserta batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k² ditaksir dengan S_10 = 1,5498 dan batas galat di bawah 0,1. Latihan: taksir jumlah ∑ 1/k³ dengan N = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut taksiran terketat; batas galat yang sah dan mudah diperiksa sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan batas sisa Bab 4 dan Bab 6 serta menjadi keterampilan inti bab ini. Sumber: Paul's Online Math Notes, *Calculus II — Estimating the Value of a Series*, contoh taksiran dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil taksiran tanpa batas galat sehingga ketelitiannya tidak diketahui.</p>

  </details>

  <details>
  <summary><h3>B. Taksiran deret geometri dan batas sisanya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah deret geometri dan menuliskan sisa secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus S_N</li>
    <li>Sisa eksak</li>
    <li>Ketelitian yang dijamin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret geometri, sisa setelah N suku dapat ditulis eksak sebagai a r^N/(1 − r). Bentuk eksak ini memberi batas galat yang lebih tajam daripada taksiran umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S_N dengan rumus, hitung sisanya secara eksak, lalu tentukan N agar sisa di bawah toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/2^k, sisa setelah 10 suku adalah 1/1024 ≈ 0,00098. Latihan: tentukan N agar sisa ∑ 1/3^k di bawah 10⁻⁵.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret geometri dengan rasio negatif pada contoh taksiran; contoh dipilih positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai rumus jumlah geometri Bab 2. Sumber: MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh taksiran π dan e lewat deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku terakhir sebagai batas sisa tanpa memeriksa rasionya.</p>

  </details>

  <details>
  <summary><h3>C. Taksiran deret berganti tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah deret berganti tanda dengan batas galat dari suku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat b_{N+1}</li>
    <li>Arah galat</li>
    <li>Pemilihan N</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret berganti tanda yang memenuhi syarat uji, galat taksiran tidak melebihi suku pertama yang dibuang. Batas ini sangat praktis karena mudah dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan pada N, ambil suku ke-N+1 sebagai batas galat, lalu pilih N agar batasnya memenuhi toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deret harmonik berganti tanda dengan N = 10 memberi galat di bawah 1/11 ≈ 0,0909. Latihan: tentukan N agar galatnya di bawah 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan ulang batas galat; batas dipakai sebagai akibat syarat uji Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai batas galat Bab 13 Subbab E. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 taksiran jumlah deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku ke-N sebagai batas galat, bukan suku ke-N+1.</p>

  </details>

  <details>
  <summary><h3>D. Taksiran deret p lewat integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah deret p dengan batas sisa dari integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sisa lewat integral</li>
    <li>Perhitungan N</li>
    <li>Ketelitian hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret p, sisa setelah N suku dibatasi oleh integral fungsi pada [N, ∞). Batas ini dipakai untuk memilih N agar ketelitian tertentu tercapai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis batas sisa lewat integral, selesaikan ketaksamaan terhadap N, lalu hitung S_N dengan N itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ∑ 1/k², sisa setelah N suku kurang dari 1/N sehingga N = 1000 memberi galat di bawah 0,001. Latihan: tentukan N untuk galat ∑ 1/k⁴ di bawah 10⁻⁶.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran sisa yang lebih tajam; batas integral dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A dan memakai taksiran sisa Bab 6 Subbab E. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 taksiran jumlah deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan integral dari 0 sebagai batas sisa sehingga nilainya tidak berhingga.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir konstanta yang dikenal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai deret untuk menaksir konstanta seperti π dan e beserta ketelitiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret untuk π</li>
    <li>Deret untuk e</li>
    <li>Perbandingan ketelitian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa konstanta dapat ditaksir lewat deret yang sudah dikenal. Ketelitian taksiran bergantung pada kecepatan penurunan suku, sehingga pemilihan deret menentukan banyaknya suku yang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih deret yang sesuai, hitung beberapa suku, taksir batas galatnya, lalu bandingkan dengan nilai acuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: e ditaksir lewat ∑ 1/k! dengan 10 suku memberi 2,71828 dengan galat di bawah 3·10⁻⁷. Latihan: taksir e dengan 5 suku dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan deret untuk π secara rinci; deret itu menjadi isi Buku 32 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Subbab A sampai D dan menyiapkan studi kasus Bab 20. Sumber: Paul's Online Math Notes, *Calculus II — Estimating the Value of a Series*, contoh taksiran dan batas galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan taksiran dengan nilai acuan tanpa menyebut batas galat yang dijamin.</p>

  </details>

  <details>
  <summary><h3>F. Memilih deret yang paling cepat konvergen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih di antara beberapa deret untuk konstanta yang sama berdasarkan kecepatan konvergensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan penurunan suku</li>
    <li>Banyak suku yang diperlukan</li>
    <li>Pilihan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan suku menurun cepat memerlukan lebih sedikit suku untuk ketelitian yang sama. Pemilihan deret karena itu memengaruhi banyaknya perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan penurunan suku tiap deret, hitung banyak suku yang diperlukan, lalu pilih yang paling hemat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/k! memerlukan 10 suku untuk 7 angka, sedangkan deret harmonik berganti tanda memerlukan ratusan. Latihan: bandingkan dua deret untuk π dari sisi banyak suku.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas percepatan konvergensi secara khusus; perbandingan dilakukan pada suku-suku awal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 taksiran jumlah deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih deret dengan suku terbesar pada awal tanpa memeriksa kecepatan penurunannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Menentukan Kekonvergenan Berbagai Deret</h2></summary>

<p><strong>Batas bab:</strong> Setiap kasus disajikan sebagai masalah lengkap dengan pertanyaan bertingkat. Penyelesaian tidak diberikan utuh; yang disediakan adalah langkah kerja dan pemeriksaan.</p>

<p><strong>Catatan:</strong> Bab ini menutup Buku 30 dengan lima kasus yang masing-masing menuntut pemilihan uji, penetapan jenis konvergensi, dan penulisan alasan secara utuh.</p>

  <details>
  <summary><h3>A. Kasus deret rasional berpangkat campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis deret rasional dari pemeriksaan suku umum sampai kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan suku umum</li>
    <li>Pembanding deret p</li>
    <li>Kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret rasional dengan pangkat campuran diselesaikan dengan uji banding batas terhadap deret p. Pangkat pembandingnya adalah selisih pangkat tertinggi pembilang dan penyebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa suku umum, tentukan selisih pangkat, pilih pembanding, jalankan uji batas, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (2k² + 3)/(k⁴ + k) memakai pembanding 1/k² sehingga konvergen. Latihan: selidiki ∑ (k³ + 1)/(k⁵ + 2k).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut perhitungan nilai jumlah; hanya sifat konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 5, Bab 8, dan Bab 9 dalam satu kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1–11.9 soal analisis deret gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan pembanding dari pangkat tertinggi yang hanya muncul pada pembilang.</p>

  </details>

  <details>
  <summary><h3>B. Kasus deret berfaktorial dan berpangkatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji rasio atau uji akar dan menafsirkan nilai L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk faktorial</li>
    <li>Bentuk pangkat k</li>
    <li>Penafsiran L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berfaktorial diselesaikan dengan uji rasio, sedangkan deret berpangkatan k dengan uji akar. Nilai L yang diperoleh menunjukkan pemenang pertumbuhan dan menentukan konvergensinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali bentuknya, pilih uji, hitung L, lalu simpulkan beserta penafsirannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (k!)/k^k konvergen karena uji rasio memberi L = 0. Latihan: selidiki ∑ (2k)^k/k!.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aproksimasi Stirling; pembatalan faktor sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 10 dan Bab 11 serta tangga pertumbuhan Buku 29 Bab 8. Sumber: Paul's Online Math Notes, *Calculus II — Strategy for Series*, soal studi kasus pemilihan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi dari L = 0 karena mengira nisbah kecil berarti deret membesar.</p>

  </details>

  <details>
  <summary><h3>C. Kasus deret berganti tanda berpangkat pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan jenis konvergensi deret berganti tanda dengan pangkat pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mutlak dengan p < 1</li>
    <li>Uji kebergantian</li>
    <li>Kesimpulan bersyarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret berganti tanda dengan pangkat pecahan sering konvergen bersyarat: deret aslinya konvergen lewat uji kebergantian, sedangkan deret nilai mutlaknya divergen karena p < 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai mutlak, periksa deret aslinya, lalu tulis kesimpulan jenis konvergensinya beserta alasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ (−1)^{k−1}/k^{0,5} konvergen bersyarat. Latihan: klasifikasikan ∑ (−1)^k/k^{2/3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penataan ulang suku pada deret bersyarat; cukup jenis konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 13, Bab 14, dan Bab 15. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 soal terapan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut deret konvergen mutlak karena pangkat pecahannya dianggap cukup besar.</p>

  </details>

  <details>
  <summary><h3>D. Kasus deret trigonometri dengan faktor berayun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani deret yang sukunya memuat sin atau cos beserta pembanding nilai mutlaknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas 1 pada fungsi trigonometri</li>
    <li>Pembanding deret p</li>
    <li>Kesimpulan mutlak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret dengan faktor trigonometri dibatasi lewat nilai mutlak fungsi itu. Bila pembanding nilai mutlaknya konvergen, deret aslinya konvergen mutlak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil nilai mutlak, ganti faktor trigonometri dengan 1, tentukan pembanding, lalu simpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ sin(k)/k³ konvergen mutlak karena pembandingnya 1/k³. Latihan: selidiki ∑ cos(k)/√k.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai taksiran yang lebih tajam; batas 1 dianggap cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 15 dengan uji p Bab 9. Sumber: MIT OpenCourseWare 18.01SC, *Problem Set: Series*, soal bertingkat pemilihan uji dan taksiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan divergensi deret trigonometri hanya karena sukunya berayun.</p>

  </details>

  <details>
  <summary><h3>E. Kasus taksiran jumlah dengan batas galat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir jumlah deret yang konvergen dan menyertakan batas galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan N</li>
    <li>Batas galat</li>
    <li>Pemeriksaan hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran jumlah deret menuntut pemilihan N dan batas galat yang sah. Batas itu berbeda menurut jenis deret: eksak untuk geometri, lewat suku berikutnya untuk deret berganti, dan lewat integral untuk deret p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jenis batas yang sesuai, tentukan N, hitung jumlah parsialnya, lalu tulis hasil beserta batas galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksiran ∑ 1/k² dengan N = 100 memberi 1,6350 dengan galat di bawah 0,01. Latihan: taksir ∑ (−1)^k/k² dengan N = 5 dan sebutkan batas galatnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menuntut nilai acuan konstanta; perbandingan cukup dengan nilai S_N sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 4, Bab 6, dan Bab 19. Sumber: Paul's Online Math Notes, *Calculus II — Strategy for Series*, soal studi kasus pemilihan uji.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil taksiran tanpa menyebut jenis batas galat yang dipakai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus deret yang menuntut dua uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan deret yang uji pertamanya tidak memberi kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pertama gagal</li>
    <li>Peralihan uji</li>
    <li>Pencatatan kedua langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian deret menuntut dua uji berurutan, misalnya uji rasio yang gagal lalu uji banding yang menuntaskan. Kedua langkah harus dicatat agar kesimpulannya dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan uji pertama, catat hasilnya, pilih uji kedua, lalu tutup dengan kesimpulan beserta kedua alasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∑ 1/(k² + k) gagal di uji rasio lalu selesai di uji banding. Latihan: tuntaskan ∑ (k + 1)/(k³ + k + 1) dengan dua uji bila perlu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membatasi jumlah uji selama setiap langkah sah dan alasannya dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan Bab 12 dan Bab 17 dalam satu kasus. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1–11.9 soal analisis deret gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut uji kedua tanpa menyebutkan mengapa uji pertama gagal.</p>

  </details>

  <details>
  <summary><h3>G. Menyusun laporan analisis deret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hasil analisis satu deret dalam laporan singkat yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan</li>
    <li>Alasan tiap langkah</li>
    <li>Kesimpulan dan batasnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan analisis memuat bentuk deret, uji yang dipakai, alasan pemilihan, hasil, dan pemeriksaan. Struktur ini membuat kesalahan mudah ditemukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bentuk deret, uji dan alasannya, hasilnya, pemeriksaan numerik, lalu kesimpulan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan untuk ∑ (k + 1)/(k³ + 2) memuat pembanding 1/k², uji batas, dan kesimpulan konvergen. Latihan: susun laporan untuk deret pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengatur format baku; urutan isi yang menjadi acuan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menutup Bab 20 dan merangkum seluruh Buku 30. Sumber: Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 soal terapan deret.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil tanpa menyebut uji dan alasannya sehingga laporan tidak dapat diperiksa ulang.</p>

  </details>

</details>
