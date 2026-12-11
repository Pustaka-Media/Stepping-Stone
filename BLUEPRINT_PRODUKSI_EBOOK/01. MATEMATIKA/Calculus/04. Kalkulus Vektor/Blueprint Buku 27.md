<h1>Teorema Stokes</h1>

<p><strong>Catatan:</strong> Batas: teorema Stokes — pernyataan, orientasi tangan kanan, pemilihan permukaan penutup, penilaian integral permukaan pada permukaan grafik dan parametrik, aplikasi sirkulasi, serta kesalahan umum; integral permukaan medan vektor dibangun pada Buku 21, teorema Green pada Buku 26, sedangkan teorema divergensi Gauss menjadi isi Buku 28.</p>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Buku ini mengangkat teorema Green ke permukaan ruang. Rangkaiannya meliputi pengantar Stokes sebagai generalisasi Green, hubungan batas dan orientasi, bentuk standar, syarat kewajiban, pemilihan permukaan penutup, perhitungan curl lebih dulu, evaluasi pada permukaan grafik dan parametrik, lintasan planar di ruang, aplikasi sirkulasi fluida, ketidakbergantungan permukaan, kesalahan umum, latihan terpadu, persiapan teorema Gauss, tinjauan keluarga teorema, verifikasi dua jalur, latihan lintas topik, serta studi kasus integral sulit.</p>

<details>
<summary><h2>Bab 1: Pengantar Teorema Stokes: Generalisasi Green ke Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian penuh; gagasan pembuktiannya cukup disebut sebagai pengulangan pola Green.</p>

<p><strong>Catatan:</strong> Bab ini menyatakan teorema Stokes sebagai penghubung lintasan tertutup dengan permukaan yang membentanginya.</p>

  <details>
  <summary><h3>A. Pernyataan teorema dalam satu kalimat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema, lalu menyebutkan peran lintasan dan permukaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan tertutup sebagai batas</li>
    <li>Permukaan yang membentangi lintasan</li>
    <li>Contoh setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes menyatakan integral garis medan sepanjang lintasan tertutup sama dengan integral permukaan curl medan pada permukaan yang dibatasi lintasan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali lintasannya, lalu tentukan permukaan pembentangnya, kemudian tuliskan kedua sisinya, misalnya setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan lingkaran di khatulistiwa dapat dibentangi cakram datar atau setengah bola dan hasilnya sama. Latihan: sebutkan dua permukaan pembentang untuk lingkaran mendatar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tak berorientasi; semua permukaan pada contoh berorientasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Buku 23 Bab 6 dan integral permukaan Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 teorema Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan teorema tanpa curl sehingga integrannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Generalisasi teorema Green</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kedua teorema, lalu menjelaskan perpindahan dimensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah bidang pada Green</li>
    <li>Permukaan ruang pada Stokes</li>
    <li>Contoh bidang datar dalam ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes memperluas teorema Green dari wilayah bidang ke permukaan ruang. Bentuk bidang datar teorema itu kembali menjadi teorema Green.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan teorema Green, lalu naikkan permukaannya menjadi bidang datar dalam ruang, kemudian bandingkan hasilnya, misalnya bidang z = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan datar z = 0 mengembalikan teorema Stokes menjadi teorema Green pada bidang xy. Latihan: jelaskan kasus bidang y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan formal teorema Green dari Stokes; hubungannya dijelaskan secara geometris.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan teorema Green Buku 26 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pengantar Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua teorema berlaku pada permukaan lengkung mana pun.</p>

  </details>

  <details>
  <summary><h3>C. Peran curl pada sisi permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran curl, lalu menyebutkan komponen yang berperan pada bidang datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl sebagai integran permukaan</li>
    <li>Hasil kali titik dengan normal</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sisi permukaan, integrannya adalah curl medan yang dihasilkan titik dengan normal permukaannya. Komponen curl yang berperan bergantung arah normal itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu tentukan normal permukaannya, kemudian hitung hasil kali titiknya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar memberi integran tetap 2 karena curl-nya searah normal. Latihan: hitung integrannya untuk medan ⟨0, x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan normal berubah arah; contoh memakai bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan curl Buku 23 Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Stokes' Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai seluruh komponen curl tanpa memproyeksikannya pada normal.</p>

  </details>

  <details>
  <summary><h3>D. Kegunaan praktis teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sisi yang lebih ringan, lalu menjelaskan keuntungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan sulit diganti permukaan sederhana</li>
    <li>Permukaan sulit diganti lintasan</li>
    <li>Contoh lintasan bersegi banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes dapat dipakai dua arah: mengganti integral garis yang sulit dengan integral permukaan, atau sebaliknya. Pemilihan arah bergantung bentuk lintasan dan permukaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nilai kesulitan kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya lintasan bersegi banyak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan bersegi banyak pada bidang datar lebih ringan dihitung melalui integral permukaan. Latihan: pilih sisi untuk lintasan lingkaran pada bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat diparameterisasi; contoh memakai bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan peta Buku 26 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 teorema Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sisi yang lebih sulit karena mengabaikan bentuk permukaannya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan yang tidak membentangi lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak permukaan yang tidak cocok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang batasnya berbeda</li>
    <li>Pemeriksaan batas permukaan</li>
    <li>Contoh cakram yang salah letak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan yang batasnya bukan lintasan soal tidak dapat dipakai pada teorema. Batas permukaan harus tepat sama dengan lintasannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas permukaannya, lalu bandingkan dengan lintasan soal, kemudian putuskan kecocokannya, misalnya cakram yang salah letak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram pada bidang z = 1 tidak membentangi lintasan pada bidang z = 0. Latihan: periksa cakram miring untuk lintasan lingkaran satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan batas sebagian; bentuk itu dipecah lebih dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pengantar Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai permukaan yang batasnya hanya beririsan dengan lintasan soal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hubungan Batas Permukaan dan Orientasi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa orientasi permukaan tertutup; aturan untuk permukaan tertutup ada pada Buku 28 Bab 2.</p>

<p><strong>Catatan:</strong> Bab ini menetapkan kaitan arah lintasan batas dengan normal permukaan melalui aturan tangan kanan.</p>

  <details>
  <summary><h3>A. Aturan tangan kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan, lalu menentukan arah batas dari normal permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ibu jari sebagai normal</li>
    <li>Putaran jari sebagai arah batas</li>
    <li>Contoh cakram mendatar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tangan kanan menetapkan arah batas: bila ibu jari menunjuk arah normal, lipatan jari menunjukkan arah lintasannya. Aturan itu menjaga agar orientasi kedua sisi teorema konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan normalnya, lalu terapkan aturan tangan kanan, kemudian tetapkan arah batasnya, misalnya cakram mendatar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: normal ke atas pada cakram mendatar memberi batas berlawanan jarum jam bila dilihat dari atas. Latihan: tentukan arah batas untuk normal ke bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan tangan kiri sebagai pembanding; hanya aturan tangan kanan yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan orientasi Buku 26 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 orientasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan tangan kiri sehingga arah batasnya terbalik.</p>

  </details>

  <details>
  <summary><h3>B. Normal permukaan sebagai penentu tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran normal, lalu menyesuaikan tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua pilihan arah normal</li>
    <li>Tanda hasil yang berlawanan</li>
    <li>Contoh bidang miring dua normal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap permukaan memiliki dua arah normal yang berlawanan, dan pemilihan arah itu membalik tanda hasil teorema. Pemilihan normal harus konsisten dengan arah batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih salah satu normal, lalu sesuaikan arah batasnya, kemudian periksa tanda hasilnya, misalnya bidang miring dua normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: normal ⟨1, 1, 1⟩/√3 dan normal sebaliknya memberi hasil berlawanan tanda. Latihan: tentukan tanda hasil untuk normal ⟨0, 0, −1⟩ pada cakram mendatar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tanpa normal yang kontinu; bentuk itu dipecah lebih dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 orientasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih normal tanpa menyesuaikan arah batasnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas berbentuk beberapa kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas gabungan, lalu menerapkan aturan pada tiap bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dengan beberapa komponen</li>
    <li>Arah tiap komponen</li>
    <li>Contoh segitiga ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas permukaan dapat terdiri atas beberapa kurva, dan arah tiap komponennya ditetapkan agar permukaan tetap di sebelah kiri normal. Susunan itu menjaga hasil tetap konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar komponen batasnya, lalu tetapkan arah masing-masing, kemudian hitung integralnya, misalnya segitiga ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas segitiga pada bidang miring terdiri atas tiga segmen berarah. Latihan: tentukan arah batas persegi pada bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas dengan lebih dari empat komponen; contoh dibatasi tiga segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan batas bersegmen Buku 26 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Orienting Boundary and Surface*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan arah komponen batas secara terpisah tanpa aturan yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh orientasi pada hasil hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua orientasi, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil berlawanan tanda</li>
    <li>Pemeriksaan dengan dua orientasi</li>
    <li>Contoh medan putar pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membalik orientasi permukaan sekaligus membalik arah batasnya akan mengubah tanda kedua sisi teorema. Perbandingan kedua orientasi menjadi pemeriksaan yang kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dengan orientasi pertama, lalu dengan orientasi sebaliknya, kemudian bandingkan hasilnya, misalnya medan putar pada cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi 2π untuk normal ke atas dan −2π untuk normal ke bawah. Latihan: hitung untuk normal ⟨0, −1, 0⟩ pada cakram pada bidang xz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi campuran pada permukaan terpecah; bentuk itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 orientasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik satu sisi orientasi tanpa membalik sisi lainnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan terpecah dengan orientasi berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeragamkan orientasi, lalu menghitung permukaan terpecah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang dipecah dua</li>
    <li>Penyeragaman arah normal</li>
    <li>Contoh setengah bola terpecah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan yang dipecah dua harus memakai arah normal yang seragam agar hasilnya dapat dijumlahkan. Orientasi yang tidak seragam membuat sebagian hasil meniadakan bagian lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah normal yang disepakati, lalu sesuaikan tiap bagian, kemudian jumlahkan hasilnya, misalnya setengah bola terpecah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola yang dipecah menjadi dua bagian dijumlahkan dengan normal yang sama-sama mengarah keluar. Latihan: seragamkan orientasi pada permukaan pelana terpecah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan arah normal yang berbalik di tengah; bentuk itu tidak muncul pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 orientasi batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan hasil bagian permukaan dengan arah normal yang berlawanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bentuk Standar Teorema Stokes</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bentuk diferensial tingkat lanjut; notasi yang dipakai dibatasi pada ∮F · dr dan ∬curl F · n dS.</p>

<p><strong>Catatan:</strong> Bab ini menuliskan bentuk integral garis sama dengan integral curl pada permukaan beserta notasinya.</p>

  <details>
  <summary><h3>A. Notasi kedua sisi teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kedua sisi, lalu mengenali lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi ∮F · dr</li>
    <li>Notasi ∬curl F · n dS</li>
    <li>Contoh permukaan datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisi kiri teorema adalah integral garis medan sepanjang batas, sedangkan sisi kanan integral permukaan curl medan pada permukaan pembentangnya. Keduanya dihubungkan oleh orientasi yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan sisi garisnya, lalu sisi permukaannya, kemudian periksa orientasi keduanya, misalnya permukaan datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi sisi garis 2π dan sisi permukaan 2 dikali luas π. Latihan: tuliskan kedua sisi untuk medan ⟨0, x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi bentuk diferensial; notasi yang dipakai adalah notasi integral baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan integral permukaan Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 bentuk standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan sisi permukaan tanpa curl sehingga integrannya salah.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk komponen pada permukaan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bentuk komponen, lalu menerapkannya pada satu permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan z = g(x, y)</li>
    <li>Unsur luas dengan faktor akar</li>
    <li>Contoh bidang datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan grafik, hasil kali curl dengan normal dituliskan dalam komponennya lalu dikalikan unsur luas. Bentuk itu memudahkan penilaian integral permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu tentukan normal permukaannya, kemudian susun integrannya, misalnya bidang datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = 0 memiliki normal ⟨0, 0, 1⟩ sehingga hanya komponen z curl yang berperan. Latihan: susun integrannya untuk permukaan z = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan gradien tak terbatas; contoh memakai grafik halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan permukaan grafik Buku 21 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 bentuk Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor akar pada unsur luas.</p>

  </details>

  <details>
  <summary><h3>C. Kesesuaian dengan teorema Green pada bidang datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan kesesuaian, lalu memakai hasilnya sebagai pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal tegak pada bidang datar</li>
    <li>Kembalinya bentuk Green</li>
    <li>Contoh cakram mendatar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang datar mendatar, normal permukaannya tegak sehingga hanya komponen z curl yang berperan. Hasilnya kembali menjadi bentuk sirkulasi teorema Green.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan bidang datarnya, lalu hitung komponen z curl, kemudian bandingkan dengan teorema Green, misalnya cakram mendatar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan bidang pada cakram mendatar memberi hasil yang sama dengan teorema Green. Latihan: periksa kesesuaian pada persegi mendatar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang datar miring; bentuk itu memerlukan seluruh komponen curl.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 1. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Standard Form of Stokes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk Green pada bidang miring tanpa menyesuaikan normalnya.</p>

  </details>

  <details>
  <summary><h3>D. Tafsir sisi permukaan sebagai jumlah putaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan sisi permukaan, lalu menghubungkannya dengan sirkulasi batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl sebagai putaran lokal</li>
    <li>Penjumlahan atas permukaan</li>
    <li>Contoh permukaan lengkung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisi permukaan teorema menjumlahkan putaran lokal di seluruh titik permukaan. Jumlah itu sama dengan sirkulasi sepanjang batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung putaran lokalnya, lalu integralkan atas permukaan, kemudian bandingkan dengan sirkulasi batasnya, misalnya permukaan lengkung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: putaran tetap 2 pada cakram seluas π memberi sirkulasi 2π. Latihan: tafsirkan hasil 6 pada permukaan seluas 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas putaran yang berubah tanda pada permukaan; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir curl Buku 23 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 bentuk standar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi hanya ditentukan putaran di batasnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: bentuk standar pada permukaan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas kasus, lalu mengalihkan ke teorema yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan tertutup tanpa batas</li>
    <li>Pengalihan ke teorema Gauss</li>
    <li>Contoh bola tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan tertutup tidak memiliki batas sehingga teorema Stokes tidak dapat dipakai langsung. Permukaan semacam itu menjadi wilayah teorema Gauss.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah permukaannya tertutup, lalu pilih teoremanya, kemudian sesuaikan notasinya, misalnya bola tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola tertutup tidak memiliki lintasan batas sehingga diselesaikan dengan teorema Gauss. Latihan: tentukan teorema untuk permukaan kubus tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pernyataan teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk standar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 bentuk Stokes.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema Stokes pada permukaan tertutup tanpa batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Syarat Kewajiban dan Orientasi Tangan Kanan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan syarat pada permukaan dengan singularitas ganda; bentuk itu di luar cakupan.</p>

<p><strong>Catatan:</strong> Bab ini merangkum syarat kontinuitas medan dan kecocokan orientasi agar teorema sah.</p>

  <details>
  <summary><h3>A. Kontinuitas medan dan turunannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema bila gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen medan yang halus</li>
    <li>Turunan parsial yang kontinu</li>
    <li>Contoh medan bersuku 1/x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes menuntut komponen medan beserta turunannya kontinu pada permukaan dan batasnya. Pelanggaran syarat itu membuat hasil teorema tidak dapat dijamin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa komponennya, lalu turunannya, kemudian putuskan pemakaian teorema, misalnya medan bersuku 1/x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨1/x, 0, 0⟩ tidak memenuhi syarat pada permukaan yang memuat x = 0. Latihan: periksa medan ⟨0, 1/y, 0⟩ pada cakram satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral tak wajar permukaan; contoh memakai permukaan yang menghindari singularitas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan kontinuitas Buku 09 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 syarat teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada permukaan yang memuat titik singular medan.</p>

  </details>

  <details>
  <summary><h3>B. Permukaan berorientasi dan halus sepotong-sepotong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kehalusan, lalu memecah permukaan bila perlu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan halus sepotong-sepotong</li>
    <li>Normal yang berubah terus menerus</li>
    <li>Contoh kubus dan bidang terlipat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema berlaku pada permukaan berorientasi yang halus sepotong-sepotong. Permukaan dengan lipatan dipecah pada garis lipatannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kehalusannya, lalu pecah pada lipatannya, kemudian tentukan normal tiap bagian, misalnya bidang terlipat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: atap berbentuk dua bidang miring dipecah pada garis pertemuan keduanya. Latihan: pecah permukaan berbentuk huruf V.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan tak berhingga lipatan; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 syarat berlaku.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu normal untuk permukaan yang terlipat.</p>

  </details>

  <details>
  <summary><h3>C. Kecocokan orientasi kedua sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kecocokan, lalu menyesuaikan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal dan arah batas yang serasi</li>
    <li>Gejala tanda berlawanan</li>
    <li>Contoh cakram dua normal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua sisi teorema hanya dapat disamakan bila orientasi normal dan arah batasnya serasi menurut aturan tangan kanan. Ketidakcocokan itu terlihat sebagai selisih tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa normalnya, lalu arah batasnya, kemudian sesuaikan tandanya, misalnya cakram dua normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 2π pada sisi garis dan −2π pada sisi permukaan menandakan orientasi yang tidak serasi. Latihan: perbaiki hasil −6 pada medan putar tegar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyesuaian untuk permukaan berbatas ganda; bentuk itu dipecah lebih dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab C Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Hypotheses of Stokes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda salah satu sisi tanpa memeriksa orientasinya.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa sebelum memakai teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar, lalu menjalankannya pada satu soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat medan, permukaan, batas, orientasi</li>
    <li>Urutan pemeriksaan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa memuat empat butir: kontinuitas medan, kehalusan permukaan, kecocokan batas, dan kecocokan orientasi. Keempatnya diperiksa sebelum teorema dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa medannya, lalu permukaannya, kemudian batas dan orientasinya, misalnya soal lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar memenuhi keempat butir sehingga teorema langsung dipakai. Latihan: periksa medan ⟨z, 0, 0⟩ pada permukaan setengah bola.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; daftar dijalankan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab B Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 syarat teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan kehalusan permukaan sehingga lipatan terabaikan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan yang tidak dapat diorientasikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali permukaan bermasalah, lalu memilih permukaan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan satu sisi</li>
    <li>Kegagalan menetapkan normal</li>
    <li>Contoh pita puntir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian permukaan tidak dapat diberi orientasi dua sisi sehingga teorema tidak dapat dipakai. Permukaan pengganti dengan batas sama dipilih agar teorema tetap berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa orientabilitas permukaannya, lalu pilih permukaan pengganti, kemudian hitung, misalnya pita puntir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita puntir tidak dapat diorientasikan sehingga diganti cakram dengan batas yang sama. Latihan: pilih pengganti untuk permukaan berbentuk tabung terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti ketidakorientasian; contoh memakai pita puntir sebagai kasus baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian syarat. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 syarat berlaku.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan orientasi pada permukaan satu sisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Memilih Permukaan Penutup yang Paling Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa permukaan penutup yang memotong dirinya sendiri; semua permukaan dipilih sederhana.</p>

<p><strong>Catatan:</strong> Bab ini melatih memilih permukaan penutup apa pun dengan batas yang sama agar perhitungan paling ringan.</p>

  <details>
  <summary><h3>A. Kebebasan memilih permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kebebasan itu, lalu memilih dua permukaan berbeda untuk satu batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang sama pada dua permukaan</li>
    <li>Hasil yang sama</li>
    <li>Contoh cakram dan setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap permukaan yang batasnya sama dengan lintasan soal memberi hasil yang sama pada teorema. Kebebasan itu dipakai memilih permukaan yang paling ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batasnya, lalu pilih dua permukaan pembentangnya, kemudian bandingkan bebannya, misalnya cakram dan setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan lingkaran di khatulistiwa dapat dibentangi cakram datar atau setengah bola. Latihan: sebutkan pengganti untuk lintasan persegi panjang pada bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti kebebasan itu; pembuktiannya bergantung pada teorema Gauss.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan Subbab A Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 pemilihan permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap permukaan memberi hasil berbeda sehingga pemilihan diabaikan.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria permukaan paling ringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kandidat, lalu memilih yang paling sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal tetap sebagai keunggulan</li>
    <li>Permukaan datar lebih ringan</li>
    <li>Contoh tiga kandidat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan datar dengan normal tetap memberi integran sederhana sehingga biasanya paling ringan. Permukaan lengkung dipilih hanya bila permukaan datar tidak praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kandidat permukaannya, lalu bandingkan normalnya, kemudian pilih yang paling sederhana, misalnya tiga kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram datar lebih ringan daripada setengah bola untuk batas lingkaran. Latihan: pilih permukaan untuk lintasan segitiga pada bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk normalnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan lengkung hanya karena tampak lebih sesuai gambar.</p>

  </details>

  <details>
  <summary><h3>C. Permukaan datar yang membentangi lintasan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang pembentang, lalu menghitung normalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang melalui tiga titik</li>
    <li>Normal dari hasil kali silang</li>
    <li>Contoh segitiga ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan yang terletak pada satu bidang dapat dibentangi oleh bidang itu sendiri. Normalnya diperoleh dari hasil kali silang dua vektor pada bidang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih tiga titik pada lintasan, lalu susun dua vektornya, kemudian hitung normalnya, misalnya segitiga ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) terletak pada bidang x + y + z = 1 dengan normal ⟨1, 1, 1⟩. Latihan: tentukan normal bidang melalui (1, 0, 0), (0, 2, 0), (0, 0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang yang ditentukan dua titik saja; contoh memakai tiga titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan bidang datar Buku 22 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Choosing a Capping Surface*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung normal dari titik yang tidak terletak pada bidang lintasan.</p>

  </details>

  <details>
  <summary><h3>D. Kesulitan yang muncul pada permukaan lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesulitan, lalu beralih ke permukaan datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal yang berubah arah</li>
    <li>Unsur luas yang bergantung posisi</li>
    <li>Contoh setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan lengkung memiliki normal yang berubah sehingga integrannya bergantung posisi. Kesulitan itu menjadi alasan menggantinya dengan permukaan datar bila mungkin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah normalnya, lalu nilai kesulitan integrannya, kemudian pilih permukaan datar pengganti, misalnya setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola menuntut unsur luas yang bergantung posisi, sedangkan cakram tidak. Latihan: bandingkan keduanya untuk medan dengan curl tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan lengkung yang tidak dapat diganti; bentuk itu tetap dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab B Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 pemilihan permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai permukaan lengkung meski permukaan datar dengan batas sama tersedia.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan penutup yang memotong medan bersingularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa singularitas, lalu memilih permukaan lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang memotong singularitas</li>
    <li>Pemilihan permukaan pengganti</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan penutup yang memotong singularitas medan tidak memenuhi syarat teorema. Permukaan pengganti yang menghindari singularitas itu harus dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai singularitasnya, lalu periksa permukaannya, kemudian pilih pengganti yang menghindarinya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram yang memuat titik asal tidak dapat dipakai pada medan kebalikan jarak sehingga digeser ke z = 1. Latihan: pilih permukaan untuk lintasan lingkaran berjari-jari 2 di sekitar sumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan pengganti yang rumit; contoh memakai permukaan datar bergeser.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pemilihan permukaan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan penutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan yang memuat titik singular medan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Menghitung Curl Lebih Dulu sebagai Langkah Wajib</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penyederhanaan curl melalui identitas vektor lanjut; contoh memakai perhitungan langsung.</p>

<p><strong>Catatan:</strong> Bab ini menegaskan urutan kerja: curl medan sebelum integral permukaan disusun.</p>

  <details>
  <summary><h3>A. Alasan curl didahulukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasannya, lalu menyusun urutan kerjanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl menyederhanakan integrannya</li>
    <li>Pemeriksaan curl nol lebih awal</li>
    <li>Contoh medan dengan curl nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl dihitung lebih dulu karena hasilnya menentukan bentuk integrannya. Bila curl nol, integral permukaannya nol sehingga perhitungan dapat dihentikan lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa hasilnya, kemudian susun sisi permukaannya, misalnya medan dengan curl nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨y z, x z, x y⟩ bercurl nol sehingga sisi permukaannya nol. Latihan: hitung curl medan ⟨x y, y z, z x⟩ lebih dulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan curl dengan identitas; curl dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai curl Buku 23 Bab 6 dan Subbab A Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 urutan kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun integral permukaan lebih dulu lalu menghitung curl di tengah jalan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh curl tetap pada medan linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl, lalu menyusun integran tetapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl tetap pada medan linear</li>
    <li>Integran yang tidak bergantung posisi</li>
    <li>Contoh medan putar tegar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan linear sering memberi curl tetap sehingga integrannya tidak bergantung posisi. Keadaan itu membuat integral permukaan cukup dihitung sebagai hasil kali integran dengan luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa ketetapannya, kemudian kalikan dengan luas permukaannya, misalnya medan putar tegar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ bercurl tetap ⟨0, 0, 2⟩ sehingga integral permukaannya 2 dikali luas permukaan. Latihan: hitung curl medan ⟨−2y, 2x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan linear dengan curl bergantung posisi; contoh memakai bentuk tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 urutan kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan curl dengan luas proyeksi alih-alih luas permukaan.</p>

  </details>

  <details>
  <summary><h3>C. Curl yang perlu disederhanakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan curl, lalu menyusun bentuk akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku</li>
    <li>Penyederhanaan sebelum integral</li>
    <li>Contoh medan polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl medan polinomial sering memuat suku yang dapat dikelompokkan sehingga bentuknya lebih ringkas. Penyederhanaan itu mempermudah penilaian integral permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu kelompokkan sukunya, kemudian sederhanakan, misalnya medan polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl medan ⟨x y, x², 0⟩ adalah ⟨0, 0, x⟩ sehingga integrannya sederhana. Latihan: hitung dan sederhanakan curl medan ⟨x² y, x y², 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan faktorisasi tingkat lanjut; contoh memakai pengelompokan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan turunan Buku 23 Bab 1. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Curl First*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan curl dalam bentuk panjang sehingga integrannya sulit dihitung.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil curl sebelum melangkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil, lalu menolak curl yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan dengan div curl</li>
    <li>Pemeriksaan pada satu titik</li>
    <li>Contoh medan ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil curl diperiksa dengan identitas div curl = 0 atau dengan evaluasi pada satu titik. Pemeriksaan itu menangkap kekeliruan tanda sebelum integral disusun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa identitasnya, kemudian evaluasi pada satu titik, misalnya medan ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl medan ⟨x y, y z, z x⟩ adalah ⟨−y, −z, −x⟩ yang berdivergensi nol. Latihan: periksa curl medan ⟨x z, y z, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan identitas Buku 23 Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 urutan kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke integral permukaan tanpa memeriksa hasil curl.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: curl nol pada medan yang tidak konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil, lalu membatasi kesimpulannya pada domainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol pada domain berlubang</li>
    <li>Sisi permukaan yang nol</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl nol membuat sisi permukaan teorema nol, tetapi hasil itu tidak selalu berarti integral garisnya nol pada domain berlubang. Kesimpulannya harus dibatasi pada permukaan yang tidak memuat singularitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa domainnya, kemudian batasi kesimpulannya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² bercurl nol di luar sumbu sehingga sisi permukaannya nol pada permukaan yang menghindari sumbu. Latihan: periksa permukaan cakram yang memuat titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan lubang secara rinci; bentuknya ada pada Buku 26 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian langkah curl. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 urutan kerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan integral garis nol dari curl nol pada permukaan yang menghindari singularitas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Evaluasi Integral Permukaan pada Permukaan Grafik</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan rumus unsur luas secara rinci; rumusnya dipakai dari Buku 21 Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini menilai bagian kanan teorema pada permukaan yang dinyatakan sebagai grafik dua peubah.</p>

  <details>
  <summary><h3>A. Menyusun normal permukaan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun normal, lalu memilih arah yang sesuai orientasi soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal ⟨−g_x, −g_y, 1⟩</li>
    <li>Pilihan arah normal</li>
    <li>Contoh permukaan z = x + y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan grafik z = g(x, y) memiliki normal ⟨−g_x, −g_y, 1⟩ atau kebalikannya. Arah yang dipilih harus sesuai dengan arah batas menurut aturan tangan kanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung turunan g, lalu susun normalnya, kemudian pilih arahnya, misalnya permukaan z = x + y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan z = x + y memiliki normal ⟨−1, −1, 1⟩. Latihan: susun normal permukaan z = x² + y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang dinyatakan secara implisit; contoh memakai bentuk eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 3 dan normal permukaan Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai normal ternormalkan tanpa menormalkannya pada unsur luas.</p>

  </details>

  <details>
  <summary><h3>B. Unsur luas permukaan grafik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung unsur luas, lalu menyusun integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor akar satu tambah gradien kuadrat</li>
    <li>Integral atas proyeksi</li>
    <li>Contoh bidang datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur luas permukaan grafik sama dengan akar satu ditambah kuadrat gradiennya dikali unsur luas proyeksi. Faktor itu muncul dari kemiringan permukaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradiennya, lalu susun faktornya, kemudian susun integral atas proyeksinya, misalnya bidang datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang datar z = x + y memiliki faktor √3 sehingga luasnya √3 kali luas proyeksinya. Latihan: hitung faktor untuk permukaan z = 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan gradien tak terbatas; contoh memakai grafik halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur luas Buku 21 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor akar sehingga hasilnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Contoh permukaan paraboloid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral, lalu menyusun batas proyeksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi berupa cakram</li>
    <li>Koordinat kutub pada proyeksi</li>
    <li>Contoh z = 4 − x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan paraboloid diproyeksikan menjadi cakram sehingga batas integralnya paling mudah disusun dalam koordinat kutub. Pilihan itu memangkas perhitungan panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun normalnya, lalu tentukan proyeksinya, kemudian hitung integralnya dalam koordinat kutub, misalnya z = 4 − x² − y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paraboloid z = 4 − x² − y² di atas cakram satuan memerlukan faktor akar satu tambah empat r². Latihan: susun integrannya untuk medan dengan curl tetap ⟨0, 0, 2⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas paraboloid yang terpotong miring; contoh memakai potongan mendatar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan koordinat kutub Buku 20 Bab 3. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Surface Integrals over Graphs*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas kartesius pada proyeksi berbentuk cakram.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil melalui luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil, lalu memakai batas kasar luasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas hasil berdasarkan luas permukaan</li>
    <li>Perbandingan dengan luas proyeksi</li>
    <li>Contoh bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral permukaan tidak melebihi hasil kali besar curl terbesar dengan luas permukaannya. Batas itu dipakai menolak hasil yang terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas permukaannya, lalu kalikan dengan curl terbesar, kemudian bandingkan dengan hasil, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl berukuran 2 pada permukaan seluas 3 memberi hasil paling besar 6. Latihan: periksa hasil 9 pada data yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas taksiran galat relatif; perbandingan memakai batas atas saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan verifikasi Buku 26 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang melampaui batas atas tanpa memeriksa normalnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan grafik yang tidak dapat diproyeksikan tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah permukaan, lalu menyusun integral per bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi yang melipat</li>
    <li>Pemecahan permukaan</li>
    <li>Contoh setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan grafik yang melipat tidak dapat diproyeksikan tunggal sehingga dipecah menjadi bagian yang masing-masing tunggal. Setiap bagian memakai normal dan faktor luasnya sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah normalnya, lalu pecah permukaannya, kemudian hitung per bagian, misalnya setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola dipecah menjadi dua bagian agar proyeksinya tunggal. Latihan: pecah permukaan silinder terbuka menjadi dua bagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan optimal; jumlah bagian tidak dioptimalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian permukaan grafik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memproyeksikan permukaan melipat sebagai satu bagian.</p>

  </details>

  <details>
  <summary><h3>F. Contoh permukaan bidang miring dengan normal tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung integral, lalu memakai normal tetap sebagai penyederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal tetap pada bidang</li>
    <li>Integran tetap pada bidang</li>
    <li>Contoh bidang 2x + y + z = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang miring memiliki normal tetap sehingga hasil kali titik dengan curl juga tetap bila curl-nya tetap. Keadaan itu membuat integral permukaan cukup dihitung sebagai hasil kali dengan luasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung normalnya, lalu hitung hasil kali titik dengan curl, kemudian kalikan dengan luasnya, misalnya bidang 2x + y + z = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang 2x + y + z = 4 memiliki normal ⟨2, 1, 1⟩ berpanjang √6 sehingga faktornya √6 terhadap bidang xy. Latihan: hitung faktor untuk bidang x + 3y + z = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang dengan normal tak ternormalkan pada hasil kali titik; normal selalu dinormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta Subbab B Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan grafik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai normal tanpa menormalkannya sehingga hasilnya berlebih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Evaluasi pada Permukaan Parametrik</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan parameterisasi tiga peubah; permukaan selalu dinyatakan dengan dua parameter.</p>

<p><strong>Catatan:</strong> Bab ini menilai integral permukaan pada parameterisasi dua peubah beserta normalnya.</p>

  <details>
  <summary><h3>A. Parameterisasi dan vektor normal dari turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun normal, lalu memilih arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua vektor turunan parameter</li>
    <li>Hasil kali silang sebagai normal</li>
    <li>Contoh bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor normal permukaan parametrik diperoleh dari hasil kali silang kedua turunan parameternya. Arahnya kemudian dipilih agar sesuai dengan arah batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parameternya, lalu hitung hasil kali silangnya, kemudian pilih arahnya, misalnya bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameterisasi bidang miring dengan dua parameter linear memberi normal tetap. Latihan: susun normal untuk parameterisasi (u, v, u v).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan parameterisasi tak halus; contoh selalu halus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 7 dan parameterisasi Buku 21 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan parametrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai salah satu turunan parameter sebagai normal.</p>

  </details>

  <details>
  <summary><h3>B. Unsur luas permukaan parametrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung unsur luas, lalu menyusun integralnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang hasil kali silang</li>
    <li>Integral atas daerah parameter</li>
    <li>Contoh tabung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur luas permukaan parametrik sama dengan panjang hasil kali silang kedua turunan parameternya dikali unsur luas daerah parameter. Panjang itu menggantikan faktor akar pada kasus grafik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil kali silangnya, lalu hitung panjangnya, kemudian susun integral atas daerah parameternya, misalnya tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: parameterisasi tabung memberi unsur luas jari-jari kali tinggi parameter. Latihan: susun unsur luas untuk bola berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dengan hasil kali silang nol; bentuk itu menandakan parameterisasi gagal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur luas Buku 21 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan parametrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan panjang hasil kali silang sehingga hasilnya salah satuan.</p>

  </details>

  <details>
  <summary><h3>C. Contoh bola dan tabung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun parameterisasi, lalu menghitung integrannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat bola dan silinder</li>
    <li>Normal sejajar posisi pada bola</li>
    <li>Contoh setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola dan tabung memiliki parameterisasi baku yang normalnya sederhana. Normal itu mempermudah hasil kali titik dengan curl medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih parameterisasi bakunya, lalu tentukan normalnya, kemudian hitung hasil kali titiknya, misalnya setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola berjari-jari 2 memiliki normal sejajar vektor posisi sehingga hasil kali titiknya sederhana. Latihan: tentukan normal tabung berjari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan dari irisan bola dan bidang; bentuk itu dipecah lebih dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan koordinat bola Buku 20 Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Parametric Surfaces*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sudut kutub dan sudut azimut pada parameterisasi bola.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan parameterisasi yang meringankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan parameterisasi, lalu memilih yang paling ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi datar dan lengkung</li>
    <li>Pilihan sesuai bentuk permukaan</li>
    <li>Contoh dua parameterisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameterisasi dipilih menurut bentuk permukaannya agar turunannya sederhana. Pada bidang datar, parameterisasi linear biasanya paling ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk permukaannya, lalu susun dua kandidat parameterisasi, kemudian pilih yang paling sederhana, misalnya dua parameterisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang miring lebih ringan dengan parameterisasi linear daripada parameterisasi sudut. Latihan: pilih parameterisasi untuk permukaan berbentuk kerucut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi alternatif yang rumit; pilihan dibatasi dua bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 permukaan parametrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameterisasi sudut untuk bidang datar sehingga turunannya rumit.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: parameterisasi yang membalik orientasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa orientasi, lalu membalik tanda hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan parameter menentukan arah normal</li>
    <li>Gejala tanda berlawanan</li>
    <li>Contoh dua urutan parameter</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menukar urutan parameter membalik arah normal sehingga tanda hasil integral permukaan berubah. Orientasi itu diperiksa terhadap arah batas soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa urutan parameternya, lalu tentukan arah normalnya, kemudian sesuaikan tandanya, misalnya dua urutan parameter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menukar u dan v pada parameterisasi cakram membalik tanda hasil. Latihan: tentukan tanda hasil untuk urutan yang dibalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas orientasi pada permukaan terpecah; bentuk itu ada pada Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian permukaan parametrik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan parametrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan parameter tanpa memeriksa arah normalnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Lintasan Tertutup Planar di Ruang dengan Permukaan Datar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa lintasan yang tidak terletak pada satu bidang; bentuk itu dibahas pada Bab 7 dan Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini menangani kasus paling lazim: lintasan di bidang datar dengan permukaan bidang sebagai penutupnya.</p>

  <details>
  <summary><h3>A. Mengenali lintasan planar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keseplanaran, lalu memilih bidang penutupnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keseplanaran tiga titik</li>
    <li>Bidang penutup dari titik lintasan</li>
    <li>Contoh segitiga ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan disebut planar bila seluruh titiknya terletak pada satu bidang. Bidang itu langsung dipakai sebagai permukaan penutup sehingga perhitungannya paling ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil tiga titik pada lintasan, lalu susun bidangnya, kemudian periksa titik lainnya, misalnya segitiga ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) planar pada bidang x + y + z = 1. Latihan: periksa keseplanaran titik (0, 0, 0), (1, 1, 0), (0, 1, 1), (1, 0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji keseplanaran dengan determinan; ujinya memakai persamaan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 5 dan bidang datar Buku 22 Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 lintasan planar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap empat titik selalu planar tanpa memeriksanya.</p>

  </details>

  <details>
  <summary><h3>B. Normal bidang dan unsur luas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung normal, lalu menyusun unsur luasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal dari hasil kali silang</li>
    <li>Unsur luas melalui proyeksi</li>
    <li>Contoh bidang x + y + z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normal bidang dihitung dari hasil kali silang dua vektor pada bidangnya. Unsur luasnya diperoleh dari perbandingan dengan proyeksi bidang itu pada bidang koordinat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung normalnya, lalu tentukan faktor proyeksinya, kemudian susun unsur luasnya, misalnya bidang x + y + z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang x + y + z = 1 memiliki normal ⟨1, 1, 1⟩ dan faktor proyeksi √3 terhadap bidang xy. Latihan: hitung faktor proyeksi bidang 2x + y + z = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang dengan normal yang tidak ternormalkan; normal selalu dipakai dalam bentuk ternormalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 kasus bidang datar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai normal tanpa menormalkannya pada hasil kali titik.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun integrannya dengan curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun integrannya, lalu menghitungnya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali titik curl dengan normal</li>
    <li>Integran tetap pada bidang</li>
    <li>Contoh medan dengan curl tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran sisi permukaan adalah hasil kali titik curl dengan normal bidangnya. Bila keduanya tetap, integralnya cukup dihitung sebagai hasil kali dengan luas permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu hitung hasil kali titiknya dengan normal, kemudian kalikan dengan luasnya, misalnya medan dengan curl tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl ⟨0, 0, 2⟩ dengan normal ⟨0, 0, 1⟩ memberi integran 2. Latihan: hitung integrannya untuk curl ⟨2, 0, 0⟩ dengan normal ⟨1, 1, 1⟩/√3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan curl yang bergantung posisi; contoh memakai bentuk tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab B Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Planar Paths in Space*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor normal ternormalkan sehingga hasilnya berlebih.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan dengan jalur garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil, lalu membandingkannya dengan jalur garis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua jalur</li>
    <li>Pemeriksaan pada satu segmen</li>
    <li>Contoh segitiga ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil sisi permukaan diperiksa dengan menghitung satu segmen pada jalur garis atau menghitung seluruh jalur bila segmennya sedikit. Kesamaan hasil kedua jalur memastikan orientasinya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sisi permukaannya, lalu hitung jalur garisnya, kemudian bandingkan hasilnya, misalnya segitiga ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan dengan curl (2z − 1) j pada segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) memberi hasil yang sama pada kedua jalur. Latihan: periksa hasil pada segitiga (2, 0, 0), (0, 2, 0), (0, 0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab A Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 lintasan planar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dua jalur yang sebenarnya memakai permukaan berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: lintasan planar pada bidang miring curam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kemiringan curam, lalu memakai faktor proyeksi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor proyeksi yang membesar</li>
    <li>Pilihan bidang proyeksi</li>
    <li>Contoh bidang hampir tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bidang yang hampir tegak memiliki faktor proyeksi besar pada bidang koordinat yang sesuai. Pemilihan bidang proyeksi yang tepat menjaga perhitungan tetap stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah normalnya, lalu pilih bidang proyeksinya, kemudian hitung faktor proyeksinya, misalnya bidang hampir tegak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang dengan normal ⟨1, 0, 0,5⟩ lebih mudah diproyeksikan ke bidang yz. Latihan: pilih bidang proyeksi untuk bidang x + 0,01y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kestabilan numerik secara formal; pilihan didasarkan pada besar faktor proyeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian lintasan planar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 kasus bidang datar.</p>
  <h4>Kesalahan umum</h4>
  <p>Memproyeksikan bidang hampir tegak ke bidang yang membuat faktornya sangat besar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aplikasi Sirkulasi pada Medan Fluida Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penyelesaian persamaan gerak fluida; medan kecepatan diberikan sebagai titik tolak.</p>

<p><strong>Catatan:</strong> Bab ini membaca sirkulasi sepanjang lintasan tertutup dari putaran lokal di dalam permukaannya.</p>

  <details>
  <summary><h3>A. Sirkulasi ruang dari putaran permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan keduanya, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran lokal pada permukaan</li>
    <li>Sirkulasi sepanjang batas</li>
    <li>Contoh medan putar tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi sepanjang lintasan ruang merupakan penjumlahan putaran lokal pada permukaan yang dibentanginya. Tafsir itu memperluas gagasan sirkulasi bidang ke lintasan ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung putaran lokalnya, lalu integralkan atas permukaannya, kemudian bandingkan dengan sirkulasi batasnya, misalnya medan putar tegak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar di z = 2 memberi sirkulasi 2π. Latihan: hitung untuk cakram berjari-jari 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan aliran tiga dimensi yang rumit; contoh memakai medan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan sirkulasi Buku 24 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sirkulasi ruang bergantung panjang lintasannya saja.</p>

  </details>

  <details>
  <summary><h3>B. Medan dengan putaran searah sumbu tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan, lalu menghitung sirkulasi paling ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl searah satu sumbu</li>
    <li>Permukaan tegak lurus sumbu itu</li>
    <li>Contoh medan berputar terhadap sumbu z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan yang curl-nya searah satu sumbu paling ringan dihitung pada permukaan yang tegak lurus sumbu itu. Pada permukaan semacam itu hanya satu komponen curl yang berperan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu pilih permukaan tegak lurusnya, kemudian hitung sirkulasinya, misalnya medan berputar terhadap sumbu z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar memakai komponen z curl saja. Latihan: pilih permukaan untuk medan ⟨0, −z, y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan dengan curl berarah berubah; bentuk itu dipecah pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 penerapan aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan yang sejajar curl sehingga integrannya nol.</p>

  </details>

  <details>
  <summary><h3>C. Pembacaan pusaran dan aliran translasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keduanya, lalu menjelaskan hasil sirkulasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusaran memberi sirkulasi bukan nol</li>
    <li>Translasi memberi sirkulasi nol</li>
    <li>Contoh dua medan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran berpusar memberi sirkulasi bukan nol pada lintasan yang mengelilingi pusatnya, sedangkan aliran translasi memberi sirkulasi nol. Perbedaan itu menjadi ciri pembacaan medan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu pilih lintasan pengelilingnya, kemudian hitung sirkulasinya, misalnya dua medan berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ memberi sirkulasi 2π, sedangkan medan seragam memberi 0. Latihan: hitung medan ⟨−2y, 2x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aliran dengan pusaran ganda; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B serta Subbab A Bab 6. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Circulation Applications of Stokes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan aliran berpusar dari medan yang hanya tampak berbelok.</p>

  </details>

  <details>
  <summary><h3>D. Sirkulasi pada lintasan di bidang miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan, lalu menghitung sirkulasi pada bidang miring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang miring sebagai penutup</li>
    <li>Faktor proyeksi pada lintasan</li>
    <li>Contoh segitiga ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan pada bidang miring dibentangi oleh bidang itu sendiri sehingga perhitungannya ringkas. Faktor proyeksi bidang memengaruhi besarnya hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun bidang penutupnya, lalu hitung normal dan faktornya, kemudian hitung sirkulasinya, misalnya segitiga ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) dengan medan berputar terhadap sumbu z memberi hasil yang dapat dihitung melalui bidangnya. Latihan: tentukan faktor proyeksi bidang 2x + y + z = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tidak planar; bentuk itu ada pada Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 9 dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor proyeksi bidang miring.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: sirkulasi nol pada aliran berputar ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hasil nol, lalu memilih permukaan yang memperlihatkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putaran yang tegak lurus normal</li>
    <li>Hasil nol pada permukaan tertentu</li>
    <li>Contoh medan berputar mendatar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkulasi dapat nol meski aliran berputar, bila curl-nya tegak lurus normal permukaan yang dipilih. Keadaan itu dikenali dari hasil kali titik yang lenyap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu bandingkan dengan normalnya, kemudian tafsirkan hasilnya, misalnya medan berputar mendatar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada permukaan tegak memberi sirkulasi nol karena curl tegak lurus normalnya. Latihan: periksa medan serupa pada permukaan miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan permukaan yang menyesatkan; bentuk itu ada pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi sirkulasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 penerapan aliran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan aliran tidak berputar karena satu permukaan memberi hasil nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Hasil Sama pada Berbagai Permukaan Penutup</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembuktian melalui teorema Gauss; pembuktiannya cukup disebut sebagai akibat teorema itu.</p>

<p><strong>Catatan:</strong> Bab ini mendemonstrasikan bahwa hasil teorema tidak bergantung permukaan penutup yang dipilih.</p>

  <details>
  <summary><h3>A. Dua permukaan dengan batas sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua permukaan, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakram datar dan setengah bola</li>
    <li>Hasil yang sama</li>
    <li>Contoh medan dengan curl tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua permukaan yang batasnya sama memberi hasil integral permukaan yang sama. Kesamaan itu berlaku bila medannya halus pada kedua permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung hasil pada permukaan pertama, lalu pada permukaan kedua, kemudian bandingkan hasilnya, misalnya cakram dan setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram dan setengah bola dengan batas lingkaran satuan sama-sama memberi 2π. Latihan: hitung kedua permukaan untuk medan ⟨−2y, 2x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang menyentuh singularitas medan; bentuk itu dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 5 dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 ketidakbergantungan permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil berbeda karena integrannya tampak berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Selisih dua permukaan sebagai permukaan tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun selisih, lalu menjelaskan hasil nolnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih membentuk permukaan tertutup</li>
    <li>Hasil nol pada medan bercurl nol</li>
    <li>Contoh cakram dan mangkuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih dua permukaan dengan batas sama membentuk permukaan tertutup. Hasil integral pada permukaan tertutup itu nol bila curl medannya nol di dalamnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun selisih kedua permukaannya, lalu hitung integralnya, kemudian tafsirkan hasil nolnya, misalnya cakram dan mangkuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selisih cakram dan setengah bola membentuk permukaan tertutup dengan integral nol pada medan bercurl nol. Latihan: susun selisih untuk dua bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tertutup dengan singularitas di dalamnya; bentuk itu ada pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan pengganti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua hasil tanpa membalik orientasi salah satunya.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan permukaan untuk memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan kedua, lalu memakainya sebagai pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan pengganti paling ringan</li>
    <li>Pemeriksaan hasil permukaan pertama</li>
    <li>Contoh permukaan lengkung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan pengganti yang paling ringan dipakai memeriksa hasil permukaan pertama. Kesamaan hasil itu menangkap kekeliruan parameterisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung permukaan aslinya, lalu hitung permukaan penggantinya, kemudian bandingkan hasilnya, misalnya permukaan lengkung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil pada setengah bola diperiksa dengan cakram datar yang batasnya sama. Latihan: periksa hasil pada kerucut terbuka dengan cakram datar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan untuk permukaan yang tidak memiliki pengganti datar; bentuk itu dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab B Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Surface Independence*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan pengganti yang batasnya berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakbergantungan permukaan dan medan konservatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan keduanya, lalu menjelaskan hasil nol pada medan konservatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl nol pada medan konservatif</li>
    <li>Hasil permukaan nol</li>
    <li>Contoh medan gradien</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada medan konservatif, curl-nya nol sehingga integral permukaan pada setiap permukaan penutup bernilai nol. Keadaan itu menyatukan sifat konservatif dengan ketidakbergantungan permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu periksa hasil nolnya, kemudian hubungkan dengan sifat konservatif, misalnya medan gradien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨2x, 2y, 2z⟩ bercurl nol sehingga integral permukaannya nol pada semua permukaan. Latihan: periksa medan ⟨y z, x z, x y⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas medan curl nol pada domain berlubang; bentuk itu ada pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sifat konservatif Buku 25 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 ketidakbergantungan permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketidakbergantungan permukaan hanya berlaku pada medan konservatif.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan yang memotong singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa singularitas, lalu membatasi kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan yang memuat singularitas</li>
    <li>Hasil yang tidak sama</li>
    <li>Contoh medan kebalikan jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakbergantungan permukaan hanya berlaku bila medan halus pada semua permukaan yang dipilih. Permukaan yang memuat singularitas memberi hasil berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai singularitasnya, lalu periksa kedua permukaannya, kemudian bandingkan hasilnya, misalnya medan kebalikan jarak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩/r² memberi hasil berbeda pada permukaan yang memuat titik asal dan yang menghindarinya. Latihan: periksa dua permukaan untuk lingkaran berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penanganan lubang secara rinci; bentuknya ada pada Buku 26 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian ketidakbergantungan permukaan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan pengganti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasil sama tanpa memeriksa singularitas medan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Penerapan Stokes</h2></summary>

<p><strong>Batas bab:</strong> Tanpa daftar kesalahan pada teorema Gauss; daftar itu ada pada Buku 28 Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan orientasi, permukaan yang tidak lengkap menutup lintasan, dan salah memakai normal.</p>

  <details>
  <summary><h3>A. Permukaan yang tidak membentangi lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala, lalu memilih permukaan yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas permukaan yang berbeda</li>
    <li>Gejala hasil tidak cocok</li>
    <li>Contoh cakram yang salah letak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan yang batasnya tidak tepat sama dengan lintasan soal membuat hasil kedua sisi teorema tidak cocok. Pemeriksaan batas permukaan menangkap kekeliruan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batas permukaannya, lalu bandingkan dengan lintasan, kemudian pilih permukaan yang benar, misalnya cakram yang salah letak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram pada z = 1 tidak membentangi lintasan pada z = 0 sehingga hasilnya tidak cocok. Latihan: perbaiki permukaan untuk lintasan lingkaran miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang batasnya beririsan sebagian; bentuk itu dipecah lebih dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab E Bab 1 dan Subbab A Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai permukaan yang batasnya hanya beririsan dengan lintasan soal.</p>

  </details>

  <details>
  <summary><h3>B. Normal yang tidak ternormalkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa normal, lalu memperbaiki satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal ternormalkan pada hasil kali titik</li>
    <li>Gejala hasil berlebih</li>
    <li>Contoh bidang dengan normal panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali titik dengan normal harus memakai normal ternormalkan agar unsur luasnya sesuai. Normal yang belum ternormalkan membuat hasilnya berlebih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa panjang normalnya, lalu normalkan, kemudian hitung ulang hasilnya, misalnya bidang dengan normal panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: normal ⟨1, 1, 1⟩ memiliki panjang √3 sehingga harus dibagi panjangnya sebelum dipakai. Latihan: perbaiki hasil yang memakai normal ⟨2, 0, 0⟩ tanpa normalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas normal yang berubah panjang pada permukaan lengkung; bentuk itu dihitung per titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 7 dan Subbab A Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan integran dengan normal bersatuan panjang.</p>

  </details>

  <details>
  <summary><h3>C. Arah batas yang tidak mengikuti aturan tangan kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa arah batas, lalu menyusun ulang parameterisasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah tempuh batas yang terbalik</li>
    <li>Pemeriksaan dengan ibu jari normal</li>
    <li>Contoh lingkaran pada bidang miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah batas yang tidak mengikuti aturan tangan kanan membuat sisi garis teorema bertanda berlawanan dengan sisi permukaannya. Pemeriksaan dilakukan dengan menunjuk normal lalu memutar jari sesuai arah batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tunjuk normalnya dengan ibu jari, lalu periksa arah batasnya, kemudian susun ulang parameternya, misalnya lingkaran pada bidang miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran pada bidang miring yang ditempuh terbalik memberi −2π padahal seharusnya 2π. Latihan: perbaiki arah batas untuk segitiga ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan tangan kiri; hanya aturan tangan kanan yang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 2 dan Subbab A. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Stokes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah parameter batas tanpa memeriksa normalnya.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung curl setelah integral permukaan disusun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki urutan, lalu menyederhanakan perhitungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kerja yang benar</li>
    <li>Gejala integrannya berantakan</li>
    <li>Contoh medan polinomial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyusun integral permukaan sebelum menghitung curl membuat integrannya berantakan. Urutan kerja yang benar adalah curl lebih dulu, lalu normal, kemudian integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu susun integrannya, kemudian integralkan, misalnya medan polinomial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: curl medan ⟨x y, x², 0⟩ adalah ⟨0, 0, x⟩ sehingga integrannya sederhana. Latihan: kerjakan urutan yang benar untuk medan ⟨x² y, x y², 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan identitas vektor; curl dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 6 dan Subbab B Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 kekeliruan lazim.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun unsur luas lebih dulu lalu menghitung curl di tengah perhitungan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua kekeliruan yang saling menutupi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekeliruan berganda, lalu memakai dua jalur sebagai pembanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan normal dan orientasi berpasangan</li>
    <li>Perbandingan dua jalur</li>
    <li>Contoh permukaan miring</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan normalisasi dan kesalahan orientasi dapat saling menutupi sehingga hasilnya tampak benar. Perbandingan dengan jalur garis memunculkan keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jalur garisnya, lalu jalur permukaannya, kemudian bandingkan hasilnya, misalnya permukaan miring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil yang cocok pada dua jalur tetap perlu diperiksa bila integrannya nol di sebagian permukaan. Latihan: periksa hasil pada medan bercurl tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan otomatis; perbandingan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang cocok pada dua jalur tanpa memeriksa integrannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terpadu Teorema Stokes</h2></summary>

<p><strong>Batas bab:</strong> Tanpa latihan pada permukaan tertutup; bentuk itu menjadi latihan Buku 28 Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan perhitungan curl, parameterisasi permukaan, dan lintasan dalam satu rangkaian.</p>

  <details>
  <summary><h3>A. Latihan permukaan datar sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl dan permukaan, lalu memeriksanya dengan jalur garis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl tetap pada bidang datar</li>
    <li>Unsur luas bidang datar</li>
    <li>Contoh cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pertama memakai bidang datar sehingga unsur luasnya sederhana. Hasilnya diperiksa melalui jalur garis pada lingkaran batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu susun unsur luas bidangnya, kemudian periksa dengan jalur garisnya, misalnya cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi 2π dari kedua jalur. Latihan: hitung medan ⟨−3y, 3x, 0⟩ pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bidang miring pada latihan ini; bentuknya ada pada Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 6 dan Subbab A Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan unsur luas sehingga hasilnya hanya integrannya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan permukaan paraboloid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun parameterisasi, lalu menghitung integrannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal berubah arah</li>
    <li>Batas proyeksi cakram</li>
    <li>Contoh z = 4 − x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memakai permukaan lengkung dengan normal yang berubah. Hasilnya diperiksa dengan batas proyeksi berbentuk cakram.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama parameterisasi permukaannya, lalu susun normalnya, kemudian hitung integralnya, misalnya z = 4 − x² − y².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paraboloid di atas cakram satuan dengan medan bercurl tetap memberi hasil sederhana. Latihan: hitung dengan medan ⟨−2y, 2x, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas paraboloid yang terpotong miring; latihan memakai potongan mendatar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 7 dan Subbab A Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor unsur luas bidang datar pada permukaan lengkung.</p>

  </details>

  <details>
  <summary><h3>C. Latihan lintasan pada bidang miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bidang penutup, lalu menghitung hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal bidang miring</li>
    <li>Faktor proyeksi</li>
    <li>Contoh segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini menuntut penyusunan bidang penutup dari lintasan tiga titik. Normal dan faktor proyeksinya dihitung lebih dulu agar integrannya sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun bidangnya, lalu hitung normal dan faktornya, kemudian hitung integrannya, misalnya segitiga bersudut tiga titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan dengan curl (2z − 1) j pada bidang x + y + z = 1 memberi hasil yang terverifikasi. Latihan: hitung medan ⟨z², y², x⟩ pada segitiga yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan dengan lebih dari tiga titik; latihan memakai segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 9 dan Subbab A Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Stokes' Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai normal bidang datar xy padahal bidangnya miring.</p>

  </details>

  <details>
  <summary><h3>D. Latihan permukaan tabung terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung di permukaan lengkung, lalu membandingkannya dengan permukaan datar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi tabung</li>
    <li>Dua permukaan dengan batas sama</li>
    <li>Contoh tabung terbuka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini membandingkan hasil pada tabung terbuka dengan hasil pada cakram datar yang batasnya sama. Kesamaan hasil itu memeriksa kebenaran parameterisasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung pada tabung, lalu pada cakram datarnya, kemudian bandingkan hasilnya, misalnya tabung terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung terbuka berjari-jari 1 dan cakram datar memberi hasil yang sama untuk medan bercurl tetap. Latihan: hitung untuk tabung berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tabung dengan penutup di kedua ujungnya; bentuk itu permukaan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 8 dan Subbab A Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai parameterisasi tabung yang arah normalnya ke dalam.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan dan laporan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl, permukaan, hasil, verifikasi, tafsiran</li>
    <li>Pemeriksaan tiap bagian</li>
    <li>Contoh laporan lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan latihan memuat curl medan, permukaan yang dipilih, hasil hitung, verifikasi, dan tafsiran. Kelima bagian itu diperiksa sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan curl-nya, lalu permukaannya, kemudian hasil, verifikasi, dan tafsirannya, misalnya laporan lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat curl tetap, permukaan cakram, hasil 2π, verifikasi jalur garis, dan tafsiran putaran. Latihan: susun laporan untuk latihan paraboloid.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 latihan gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa verifikasi sehingga kekeliruan orientasi tidak terlacak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Persiapan Teorema Divergensi Gauss</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.</p>

<p><strong>Catatan:</strong> Bab ini mengaitkan temuan Stokes dengan teorema divergensi yang menghubungkan volume dan permukaan tertutup.</p>

  <details>
  <summary><h3>A. Pola perpindahan dari batas ke isi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pola, lalu menempatkan ketiga teorema pada pola itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Green untuk bidang</li>
    <li>Stokes untuk permukaan</li>
    <li>Gauss untuk volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga teorema vektor mengikuti pola yang sama: integral pada batas dihubungkan dengan turunan di dalamnya. Perbedaannya terletak pada dimensi wilayahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali wilayahnya, lalu tentukan batasnya, kemudian tempatkan teoremanya, misalnya tiga teorema tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Green memakai wilayah bidang, Stokes permukaan, dan Gauss volume. Latihan: tempatkan soal permukaan tertutup pada teorema yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembuktian pola itu; polanya ditunjukkan melalui contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai teorema Stokes Bab 1 dan teorema Green Buku 26 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 menuju Gauss.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan teorema Gauss pada wilayah bidang.</p>

  </details>

  <details>
  <summary><h3>B. Permukaan tertutup dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan permukaan tertutup, lalu menjelaskan mengapa Stokes tidak berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan tanpa batas</li>
    <li>Pembedaan dengan permukaan terbuka</li>
    <li>Contoh bola dan cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan tertutup tidak memiliki batas sehingga teorema Stokes tidak dapat dipakai. Permukaan semacam itu justru menjadi wilayah teorema Gauss.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa batasnya, lalu tentukan jenis permukaannya, kemudian pilih teoremanya, misalnya bola dan cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola tertutup tidak memiliki batas, sedangkan cakram memiliki batas lingkaran. Latihan: golongkan permukaan tabung tanpa penutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tertutup dengan lubang; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab E Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 jembatan ke Gauss.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema Stokes pada permukaan tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Divergensi sebagai pengganti curl</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keduanya, lalu memilih operator yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl pada teorema Stokes</li>
    <li>Divergensi pada teorema Gauss</li>
    <li>Contoh medan dengan keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Stokes memakai curl sebagai integrannya, sedangkan teorema Gauss memakai divergensi. Pemilihan operator mengikuti jenis wilayah pada soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jenis wilayahnya, lalu pilih operatornya, kemudian susun integrannya, misalnya medan dengan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x, y, z⟩ berdivergensi 3 sehingga cocok untuk wilayah volume. Latihan: pilih operator untuk soal pada permukaan terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas identitas yang menghubungkan kedua operator; identitasnya ada pada Buku 23 Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Preparing for the Divergence Theorem*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai curl pada permukaan tertutup sehingga hasilnya selalu nol.</p>

  </details>

  <details>
  <summary><h3>D. Peta pemakaian ketiga teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta, lalu menempatkan soal baru pada teorema yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta tiga teorema</li>
    <li>Penempatan soal berdasarkan wilayah</li>
    <li>Contoh tiga soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta ketiga teorema disusun menurut wilayahnya: bidang, permukaan terbuka, dan permukaan tertutup. Peta itu memudahkan pemilihan teorema pada soal baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali wilayah soalnya, lalu cocokkan dengan peta, kemudian pilih teoremanya, misalnya tiga soal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal lingkaran pada bidang memakai Green, soal segitiga ruang memakai Stokes, dan soal bola tertutup memakai Gauss. Latihan: tempatkan soal kubus tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan lebih dari satu teorema; bentuk itu dipecah pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab B Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 menuju Gauss.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teorema berdasarkan bentuk medan tanpa melihat wilayahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: soal yang memerlukan dua teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah soal, lalu memakai dua teorema berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan soal menjadi dua bagian</li>
    <li>Urutan pemakaian teorema</li>
    <li>Contoh permukaan dengan satu penutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal memerlukan dua teorema, misalnya permukaan tertutup yang salah satu sisinya dipakai untuk menghitung sirkulasi. Soal semacam itu dipecah dan tiap bagian diselesaikan dengan teorema yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah soalnya, lalu tentukan teorema tiap bagian, kemudian hitung berurutan, misalnya permukaan dengan satu penutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung dengan penutup atas dan bawah dipecah menjadi bagian tertutup dan bagian terbuka. Latihan: pecah soal pada kubus tanpa satu sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemecahan optimal; jumlah bagian tidak dioptimalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian persiapan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 jembatan ke Gauss.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu teorema pada soal yang memerlukan dua teorema.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Tinjauan: Green, Stokes, dan Keluarga Teorema Vektor</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pernyataan resmi teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan tiga teorema vektor dalam satu tabel syarat dan makna.</p>

  <details>
  <summary><h3>A. Tabel wilayah dan batas ketiga teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi tabel, lalu memakainya untuk memilih teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah bidang, permukaan, dan volume</li>
    <li>Batas garis, kurva ruang, dan permukaan tertutup</li>
    <li>Contoh tiga soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel keluarga teorema memuat wilayah, batas, dan integrannya. Penyusunan tabel itu memudahkan pemilihan teorema pada soal baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama isi kolom wilayahnya, lalu kolom batasnya, kemudian kolom integrannya, misalnya tiga soal berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Green memakai wilayah bidang berbatas kurva, Stokes permukaan berbatas kurva ruang, dan Gauss volume berbatas permukaan tertutup. Latihan: lengkapi tabel untuk ketiga contoh soal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teorema vektor lain di luar ketiganya; cakupannya dibatasi tiga teorema itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 14 dan Subbab A Buku 26 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 rangkuman teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar batas Stokes dan Gauss pada tabel.</p>

  </details>

  <details>
  <summary><h3>B. Kesamaan pola dan perbedaan operator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pola, lalu membedakan operator tiap teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola batas dan turunan</li>
    <li>Curl pada Green dan Stokes</li>
    <li>Divergensi pada Gauss</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga teorema mengikuti pola yang sama, yaitu integral di batas sama dengan integral turunan di dalamnya. Operatornya berbeda: curl pada Green dan Stokes, divergensi pada Gauss.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali batasnya, lalu tentukan operatornya, kemudian susun integrannya, misalnya tiga teorema tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teorema Green bentuk sirkulasi memakai curl, sedangkan bentuk fluksnya memakai divergensi. Latihan: tentukan operator untuk teorema Gauss.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk umum teorema pada lipatan; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 rangkuman keluarga teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai divergensi pada teorema Stokes sehingga integrannya salah.</p>

  </details>

  <details>
  <summary><h3>C. Syarat yang serupa pada ketiga teorema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan syarat, lalu menyusun daftar periksa bersama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontinuitas medan dan turunannya</li>
    <li>Kehalusan batas</li>
    <li>Kecocokan orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga teorema menuntut kontinuitas medan dan turunannya, kehalusan batas, serta kecocokan orientasi. Daftar periksa bersama itu dapat dipakai pada teorema mana pun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kontinuitas, lalu kehalusan batas, kemudian orientasinya, misalnya tiga teorema tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan bersingularitas gagal pada ketiga teorema sehingga perlu penanganan khusus. Latihan: periksa syarat untuk medan ⟨1/x, 0, 0⟩ pada soal permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat yang berbeda secara rinci; daftar dipakai bersama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 4. Sumber: MIT OpenCourseWare 18.02SC, *Notes: The Family of Integral Theorems*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa syarat hanya pada satu teorema lalu menganggap yang lain sama.</p>

  </details>

  <details>
  <summary><h3>D. Peta pemakaian pada soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teorema, lalu menjelaskan pilihan pada soal campuran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan berdasarkan wilayah</li>
    <li>Pemilihan berdasarkan besaran</li>
    <li>Contoh soal campuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal campuran dipilih teoremanya berdasarkan wilayah dan besaran yang ditanyakan. Wilayah menentukan teorema, sedangkan besaran menentukan bentuknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali wilayahnya, lalu kenali besarannya, kemudian pilih teorema dan bentuknya, misalnya soal campuran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal fluks keluar dari bola tertutup memakai Gauss, sedangkan soal sirkulasi pada lingkaran memakai Green. Latihan: pilih teorema untuk soal sirkulasi pada segitiga ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan lebih dari satu teorema; bentuk itu ada pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan peta Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 rangkuman teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teorema dari besarannya saja tanpa melihat wilayahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: teorema yang tampak serupa tetapi tidak berlaku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jebakan, lalu memeriksa kelayakan teoremanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan terbuka pada soal fluks volume</li>
    <li>Wilayah bidang pada soal ruang</li>
    <li>Contoh salah pilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal tampak cocok dengan satu teorema tetapi sebenarnya tidak berlaku karena wilayahnya tidak memenuhi. Pemeriksaan kelayakan wilayah mencegah kekeliruan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa wilayahnya, lalu periksa besaran yang dicari, kemudian putuskan kelayakan teoremanya, misalnya salah pilih teorema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal fluks pada permukaan terbuka tidak dapat diselesaikan dengan teorema Gauss. Latihan: tentukan teorema untuk fluks pada cakram terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyelesaian soal semacam itu; bentuknya ada pada Buku 21 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 rangkuman keluarga teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema Gauss pada permukaan yang tidak tertutup.</p>

  </details>

  <details>
  <summary><h3>F. Rangkuman bentuk sirkulasi dan fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua bentuk, lalu memilih sesuai besaran yang dicari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sirkulasi memakai curl</li>
    <li>Bentuk fluks memakai divergensi</li>
    <li>Contoh dua besaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga teorema vektor memiliki dua bentuk pada tiap dimensi: bentuk sirkulasi yang memakai curl dan bentuk fluks yang memakai divergensi. Pemilihan bentuk mengikuti besaran yang dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali besarannya, lalu pilih bentuknya, kemudian periksa operatornya, misalnya dua besaran berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sirkulasi pada lingkaran memakai curl, sedangkan fluks keluar cakram memakai divergensi. Latihan: pilih bentuk untuk soal aliran keluar dari kubus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk fluks pada teorema Stokes; bentuk itu jarang dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Buku 26 Bab 7. Sumber: MIT OpenCourseWare 18.02SC, *Notes: The Family of Integral Theorems*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai curl pada bentuk fluks sehingga hasilnya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Verifikasi Hasil: Perbandingan Jalur dan Permukaan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil teorema dengan membandingkan dua jalur perhitungan yang berbeda.</p>

  <details>
  <summary><h3>A. Menyusun dua jalur perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kedua jalur, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur garis per segmen</li>
    <li>Jalur permukaan dengan curl</li>
    <li>Contoh cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi disusun dengan menghitung jalur garis dan jalur permukaan secara terpisah. Kesamaan hasil kedua jalur menjadi bukti kecocokan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jalur garisnya, lalu jalur permukaannya, kemudian bandingkan hasilnya, misalnya cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi 2π dari kedua jalur. Latihan: verifikasi medan ⟨−2y, 2x, 0⟩ pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas verifikasi pada permukaan lengkung rumit; contoh memakai bentuk baku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 13 dan Subbab A Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 verifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua jalur yang sebenarnya memakai permukaan berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa tanda dan orientasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tanda, lalu melacak sumber perbedaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda dari arah batas</li>
    <li>Tanda dari normal permukaan</li>
    <li>Contoh dua orientasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan tanda antara kedua jalur biasanya berasal dari arah batas atau arah normal. Keduanya diperiksa lebih dulu sebelum mencari penyebab lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah batasnya, lalu arah normalnya, kemudian bandingkan tandanya, misalnya dua orientasi berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil 2π dan −2π menandakan orientasi yang tidak serasi. Latihan: perbaiki hasil −6 pada medan putar tegar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyebab aljabar lain; bentuk itu diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif tanpa melacak sumbernya.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil pada permukaan lengkung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil, lalu memakai permukaan datar sebagai pembanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan lengkung dan datar</li>
    <li>Kesamaan hasil</li>
    <li>Contoh setengah bola dan cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil pada permukaan lengkung diperiksa dengan permukaan datar yang batasnya sama. Kesamaan hasil itu memastikan parameterisasi lengkungnya benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung permukaan lengkungnya, lalu permukaan datarnya, kemudian bandingkan hasilnya, misalnya setengah bola dan cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola dan cakram dengan batas lingkaran satuan memberi hasil sama. Latihan: periksa hasil pada kerucut terbuka dengan cakram datarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan tanpa pengganti datar; bentuk itu dihitung satu jalur saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 11. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Verifying Stokes by Two Routes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan pembanding yang batasnya berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil pada lintasan bersegmen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jalur garis bersegmen, lalu mencocokkannya dengan jalur permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bersegmen pada bidang miring</li>
    <li>Pemeriksaan per segmen</li>
    <li>Contoh segitiga ruang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan bersegmen dihitung per segmen lalu dicocokkan dengan hasil jalur permukaan. Pemeriksaan per segmen menangkap kekeliruan arah pada salah satu sisinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung tiap segmennya, lalu jumlahkan, kemudian cocokkan dengan jalur permukaannya, misalnya segitiga ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) memberi hasil yang cocok pada kedua jalur. Latihan: verifikasi segitiga (2, 0, 0), (0, 2, 0), (0, 0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas segitiga dengan titik sudut pecahan; contoh memakai bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 verifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan segmen tanpa memeriksa arah tiap sisinya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: verifikasi yang cocok secara kebetulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kecocokan palsu, lalu menambah pemeriksaan ketiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran nol pada sebagian permukaan</li>
    <li>Pemeriksaan pada bagian lebih kecil</li>
    <li>Contoh permukaan terpecah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecocokan dua jalur dapat terjadi secara kebetulan bila integrannya nol pada sebagian permukaan. Pemeriksaan pada bagian yang meragukan memunculkan kekeliruan yang tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua jalur, lalu ulangi pada bagian lebih kecil, kemudian bandingkan hasilnya, misalnya permukaan terpecah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan yang dipecah dua memberi hasil sama pada kedua jalur meski salah pada satu bagian. Latihan: periksa bagian atasnya secara terpisah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan menyeluruh; pemeriksaan tambahan dilakukan pada bagian yang meragukan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu kecocokan tanpa memeriksa bagian yang integrannya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Aplikasi Lintas Topik: Permukaan, Orientasi, dan Dua Jalur</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal permukaan tertutup; bentuk itu ada pada Buku 28 Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan cepat antara permukaan penutup dan jalur parametrik.</p>

  <details>
  <summary><h3>A. Soal pemilihan permukaan penutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan, lalu menjelaskan dasarnya pada soal cerita.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci lintasan tertutup</li>
    <li>Permukaan datar sebagai pilihan</li>
    <li>Contoh dua soal cerita</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal cerita dengan lintasan tertutup biasanya paling ringan diselesaikan melalui permukaan datar penutupnya. Pemilihan itu dijelaskan melalui bentuk lintasannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca soal ceritanya, lalu kenali bentuk lintasannya, kemudian pilih permukaan penutupnya, misalnya dua soal cerita.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal tentang kawat melingkar pada bidang datar dipilih cakram datarnya. Latihan: pilih permukaan untuk kawat berbentuk segitiga ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal dengan permukaan yang sudah ditentukan; bentuk itu dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 5 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan lengkung padahal cakram datar sudah memadai.</p>

  </details>

  <details>
  <summary><h3>B. Soal orientasi dan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan orientasi, lalu menghitung hasil dengan tanda yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normal sebagai penentu arah batas</li>
    <li>Penyesuaian tanda hasil</li>
    <li>Contoh normal ke bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal sering menetapkan arah normal yang berlawanan dengan pilihan awal sehingga tanda hasilnya perlu disesuaikan. Penetapan orientasi dijalankan sebelum integral dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca arah normal pada soalnya, lalu susun arah batasnya, kemudian sesuaikan tandanya, misalnya normal ke bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: normal ke bawah pada cakram mendatar membalik tanda hasil menjadi negatif. Latihan: sesuaikan hasil 4 untuk normal sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal tanpa arah normal; arah selalu dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 2 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah normal pada soal sehingga tandanya berlawanan.</p>

  </details>

  <details>
  <summary><h3>C. Soal jalur garis versus permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jalur, lalu menghitung paling ringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban jalur garis per segmen</li>
    <li>Beban jalur permukaan</li>
    <li>Contoh lintasan banyak segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dengan lintasan banyak segmen lebih ringan diselesaikan melalui jalur permukaan. Perbandingan beban itu menjadi dasar pemilihan jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nilai beban kedua jalur, lalu pilih yang lebih ringan, kemudian hitung, misalnya lintasan banyak segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan segi enam pada bidang miring lebih ringan dihitung melalui bidangnya. Latihan: pilih jalur untuk lintasan tiga segmen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian beban secara kuantitatif; penilaian memakai bentuk aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 13. Sumber: MIT OpenCourseWare 18.02SC, *Problem Set: Surfaces and Orientation*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih jalur garis meski segmennya banyak dan permukaannya sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Soal dengan dua besaran sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan besaran, lalu menyusun jawaban terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sirkulasi dan fluks ruang</li>
    <li>Perhitungan terpisah</li>
    <li>Contoh medan gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dengan dua besaran dijawab dengan menghitung keduanya secara terpisah. Pemisahan itu menjaga agar hasil tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung sirkulasinya, lalu fluksnya, kemudian susun jawabannya, misalnya medan gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan ⟨x − y, x + y, 0⟩ memberi sirkulasi dan fluks berbeda pada cakram yang sama. Latihan: hitung keduanya untuk medan ⟨2x − y, x + 2y, 0⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fluks permukaan lengkung; bentuknya ada pada Buku 21 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kedua hasil pada jawaban akhir.</p>

  </details>

  <details>
  <summary><h3>E. Soal gabungan dan pemeriksaan menyeluruh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa dengan tiga cara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan orientasi, syarat, dan besar</li>
    <li>Penyusunan langkah soal gabungan</li>
    <li>Contoh soal lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui orientasi, syarat teorema, dan taksiran besar. Ketiga pemeriksaan itu menangkap kesalahan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun langkahnya, lalu hitung, kemudian periksa ketiga hal itu, misalnya soal lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal pada medan putar tegar dengan lintasan bersegmen memberi hasil yang lolos ketiga pemeriksaan. Latihan: selesaikan soal pada medan ⟨z, 0, 0⟩ dengan permukaan miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 soal campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan syarat sehingga teorema dipakai pada permukaan yang salah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus: Menyelesaikan Integral Sulit dengan Stokes</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada lintasan planar pada bidang miring dan permukaan paraboloid dengan batas lingkaran.</p>

<p><strong>Catatan:</strong> Bab ini menuntun penyelesaian integral garis tertutup yang sulit melalui jalur permukaan.</p>

  <details>
  <summary><h3>A. Membaca soal lintasan kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca soal, lalu menilai kesulitan jalur garisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan bersegmen pada bidang miring</li>
    <li>Komponen berpangkat tinggi</li>
    <li>Contoh tiga segmen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal kasus memuat lintasan bersegmen dengan komponen berpangkat tinggi sehingga jalur garisnya panjang. Penilaian itu menjadi alasan pemakaian teorema Stokes.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan lintasan dan medannya, lalu nilai beban jalur garisnya, kemudian catat permukaan pembentangnya, misalnya tiga segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan tiga segmen dengan komponen berpangkat tiga menuntut tiga integral panjang. Latihan: nilai beban soal pada lingkaran dengan komponen berpangkat dua.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lintasan yang tidak planar; kasus memakai lintasan planar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 9 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih jalur garis tanpa menilai bebannya lebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung curl medan kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung curl, lalu menyederhanakannya sebelum mencari permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Curl dengan suku silang</li>
    <li>Penyederhanaan integrannya</li>
    <li>Contoh medan z² i − 3x y j + x³ y³ k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Curl medan kasus dihitung lebih dulu lalu disederhanakan. Hasilnya menentukan bentuk integrannya pada permukaan yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung curl-nya, lalu kelompokkan sukunya, kemudian sederhanakan, misalnya medan z² i − 3x y j + x³ y³ k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan z² i − 3x y j + x³ y³ k memiliki curl dengan komponen yang saling menghapus pada permukaan paraboloid tertentu. Latihan: hitung curl medan ⟨x² y, y² z, z² x⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan identitas vektor; curl dihitung langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke permukaan tanpa menyederhanakan curl lebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Memilih permukaan penutup kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih permukaan, lalu menyusun normal dan faktornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang miring dari tiga titik</li>
    <li>Paraboloid dengan batas lingkaran</li>
    <li>Contoh dua pilihan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan kasus dipilih yang paling ringan, misalnya bidang miring dari titik sudut lintasan atau cakram mendatar di dalam paraboloid. Normal dan faktor luasnya dihitung setelah pilihan ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kandidat permukaannya, lalu hitung normalnya, kemudian pilih yang paling sederhana, misalnya dua pilihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan pada z = 5 − x² − y² di atas z = 1 dapat dibentangi cakram datar di z = 1 berjari-jari 2. Latihan: pilih permukaan untuk lintasan pada bidang z = x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat diproyeksikan tunggal; kasus memakai cakram dan bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai B dan Subbab B Bab 5. Sumber: MIT OpenCourseWare 18.02SC, *Notes: Case Study with Stokes*.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih permukaan lengkung padahal cakram datar sudah membentangi lintasan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung hasil dan menafsirkannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hasil, lalu menafsirkan tandanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral permukaan dengan normal tetap</li>
    <li>Tafsir tanda hasil</li>
    <li>Contoh hasil nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral permukaan kasus dihitung dengan normal tetap sehingga integrannya sederhana. Tandanya ditafsirkan menurut arah normal dan arah batas yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung integrannya, lalu kalikan dengan luas permukaannya, kemudian tafsirkan tandanya, misalnya hasil nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: medan z² i − 3x y j + x³ y³ k pada paraboloid dengan batas lingkaran berjari-jari 2 memberi hasil 0. Latihan: tafsirkan hasil 12 pada kasus bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil dengan komponen curl yang saling menghapus; bentuknya dijelaskan pada contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif sehingga arah putarannya tertukar.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dua jalur dan laporan kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil, lalu menyusun laporan kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi dengan jalur garis</li>
    <li>Pemeriksaan tanda dan satuan</li>
    <li>Contoh laporan kasus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kasus diverifikasi dengan menghitung jalur garis pada satu segmen atau dengan permukaan pengganti. Laporan memuat soal, curl, permukaan, hasil, dan verifikasinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama verifikasi hasilnya, lalu susun laporannya, kemudian periksa tanda dan satuannya, misalnya laporan kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan memuat curl tersederhanakan, permukaan cakram, hasil 0, dan verifikasi melalui satu segmen. Latihan: susun laporan untuk kasus bidang miring.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa verifikasi sehingga kekeliruan orientasi tidak terlacak.</p>

  </details>

</details>
