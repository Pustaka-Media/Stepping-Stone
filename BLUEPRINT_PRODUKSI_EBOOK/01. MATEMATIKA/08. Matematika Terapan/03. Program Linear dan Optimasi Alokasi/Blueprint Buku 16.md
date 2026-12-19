<h1>Blueprint Buku 16: Penyelesaian Grafis dan Kasus Khusus</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas penyelesaian program linear dua variabel menggunakan metode grafis secara menyeluruh, mulai dari menggambar garis kendala, menentukan daerah layak dan titik pojok, menggunakan tabel titik pojok dan garis selidik, hingga menganalisis tiga kasus khusus (daerah kosong, tak terbatas, dan banyak penyelesaian), penaksiran optimum, serta penafsiran hasil melalui soal cerita lahan pertanian dan kajian kasus produksi dua jenis sepatu. Buku ini tidak membahas algoritma simpleks dimensi tinggi, pemrograman bilangan bulat penuh, maupun pemrograman nonlinier.</p>

<details>
<summary><h2>Bab 1: Gagasan penyelesaian grafis</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka mengenalkan metode grafis dua dimensi sebagai cara visual paling jernih untuk menemukan solusi optimum model program linear hasil Buku 15 (Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Kapan metode grafis dapat dipakai</h3></summary>
  <p><strong>Catatan:</strong> Syarat tepat dua peubah keputusan agar seluruh kendala tergambar pada bidang Kartesius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah formulasi program linear layak diselesaikan secara grafis (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan dimensi <em>n = 2</em> peubah keputusan</li>
    <li>Mengapa masalah tiga peubah membutuhkan bidang ruang atau metode simpleks</li>
    <li>Nilai pedagogis grafik untuk memahami konsep titik pojok dan daerah layak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode grafis berlaku langsung untuk program linear dua peubah <em>(x<sub>1</sub>, x<sub>2</sub>)</em> dengan jumlah kendala berhingga <em>m</em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyak peubah bebas dalam formulasi dari Buku 15; bila tepat dua, tetapkan sumbu mendatar <em>x<sub>1</sub></em> dan sumbu tegak <em>x<sub>2</sub></em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model produksi sepatu olahraga <em>x<sub>1</sub></em> dan sepatu formal <em>x<sub>2</sub></em> cocok digambar pada bidang (<em>x<sub>1</sub>, x<sub>2</sub></em>), sedangkan bauran 4 jenis produk membutuhkan simpleks. Latihan: pilih dua dari lima model cerita yang dapat diselesaikan secara grafis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyelesaian tiga peubah secara visual; metode simpleks dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil formulasi Buku 15 langsung ke gambar garis kendala Bab 2.</p>
  </details>

  <details>
  <summary><h3>B. Empat langkah baku penyelesaian grafis</h3></summary>
  <p><strong>Catatan:</strong> Urutan kerja dari pemetaan garis batas hingga pelaporan nilai optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan alur standar empat tahap penyelesaian grafis tanpa melompati verifikasi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: ubah pertidaksamaan jadi garis batas</li>
    <li>Tahap 2: arsir irisan daerah layak</li>
    <li>Tahap 3–4: cari titik pojok atau garis selidik lalu evaluasi <em>Z</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian grafis menemukan vektor <em>x* &isin; S</em> (daerah layak) yang mengoptimalkan <em>Z(x) = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub></em> (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti keempat tahap secara berurutan pada kertas berpetak berskala seragam agar pembacaan koordinat titik pojok akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk model lahan pertanian <em>Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub></em> (juta rupiah) dengan batas lahan <em>x<sub>1</sub> + x<sub>2</sub> &le; 10</em> dan air <em>2x<sub>1</sub> + x<sub>2</sub> &le; 14</em>, irisan menghasilkan titik optimum (4, 6) bernilai Rp96 juta. Latihan: sebutkan tahap mana yang membuktikan (4, 6) mengalahkan (7, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal teorema dasar program linear untuk dimensi <em>n</em> umum dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan seluruh Bab 2 sampai Bab 10.</p>
  </details>

  <details>
  <summary><h3>C. Skala sumbu dan jendela gambar yang rapi</h3></summary>
  <p><strong>Catatan:</strong> Memilih jarak kisi agar seluruh titik potong sumbu muat dalam satu bidang pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rentang sumbu mendatar dan tegak dari titik potong maksimum kendala (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari titik potong sumbu terbesar untuk <em>x<sub>1</sub></em> dan <em>x<sub>2</sub></em></li>
    <li>Pembulatan ke atas ke kelipatan 5, 10, atau 50 agar rapi</li>
    <li>Dampak skala terlalu sempit terhadap potongan kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela gambar yang baik mencakup rentang <em>[0, max(b<sub>i</sub>/a<sub>i1</sub>)] &times; [0, max(b<sub>i</sub>/a<sub>i2</sub>)]</em> untuk seluruh kendala bertanda positif (Winston, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung seluruh titik potong sumbu tiap garis kendala sebelum menggambar sumbu, lalu pilih skala sama rata per kotak kisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika garis kendala memotong sumbu <em>x<sub>1</sub></em> di 50 dan 100, serta sumbu <em>x<sub>2</sub></em> di 40 dan 80, pilih jendela [0, 100] &times; [0, 80] dengan skala 10 unit per petak. Latihan: tentukan jendela ideal untuk kendala <em>3x<sub>1</sub> + 2x<sub>2</sub> &le; 120</em> dan <em>x<sub>1</sub> + 4x<sub>2</sub> &le; 100</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggambaran menggunakan software grafik Python/GeoGebra.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan pembacaan koordinat di Bab 4 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih skala berbeda drastis sehingga sudut garis selidik terlihat meleset dari posisi sejatinya.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan daerah layak dan solusi optimum</h3></summary>
  <p><strong>Catatan:</strong> Membedakan himpunan seluruh rencana yang diizinkan dari satu titik terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan relasi antara <em>feasible region</em> dan titik optimum (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah layak sebagai seluruh pasangan yang lulus semua kendala</li>
    <li>Titik optimum sebagai anggota daerah layak dengan <em>Z</em> terbaik</li>
    <li>Titik unggul di luar daerah layak tetap tidak sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi layak memenuhi <em>Ax &le; b, x &ge; 0</em>; solusi optimum memenuhi kelayakan sekaligus <em>c<sup>T</sup>x* &ge; c<sup>T</sup>x</em> bagi semua <em>x &isin; S</em> pada maksimisasi (Vanderbei, 2001, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selalu dua pertanyaan terpisah: apakah titik ini ada di dalam daerah arsir, dan apakah nilai <em>Z</em>-nya mengalahkan seluruh pojok lain?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model sepatu (<em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em>; <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 80</em>), titik (50, 20) memberi laba Rp3.800 ribu tetapi berada di luar daerah layak (kulit 120 &gt; 100), sehingga tidak sah dibanding (40, 20) dengan Rp3.200 ribu. Latihan: klasifikasikan tiga titik uji menjadi layak optimum, layak tak optimum, atau tak layak.</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan kasus saat daerah layak kosong dibahas mendalam di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menegakkan disiplin evaluasi pada Bab 5.</p>
  </details>

  <details>
  <summary><h3>E. Arti geometri himpunan cembung sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenal secara intuitif mengapa segmen lurus antara dua titik layak selalu tetap layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji sifat kecembungan daerah layak pada bidang dua dimensi secara visual (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ruas garis penghubung dua titik di dalam daerah arsir</li>
    <li>Konsekuensi penting: tidak ada cekungan atau lubang di daerah layak LP</li>
    <li>Jaminan bahwa solusi optimum berada di batas/pojok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan <em>S</em> disebut cembung (<em>convex</em>) jika untuk setiap <em>p, q &isin; S</em> dan <em>&lambda; &isin; [0, 1]</em>, titik <em>&lambda;p + (1 &minus; &lambda;)q</em> juga berada di <em>S</em> (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua titik layak di dalam gambar poligonmu, tarik garis lurus tipis di antaranya; seluruh garis itu pasti tetap di dalam daerah arsir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model lahan pertanian Bab 1B, titik tengah antara (7, 0) dan (0, 10) adalah (3,5; 5) yang memberi lahan 8,5 &le; 10 dan air 12 &le; 14 (layak). Latihan: uji titik tengah antara (4, 6) dan (0, 10) pada kedua kendala tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori analisis cembung umum dalam ruang <em>R<sup>n</sup></em> berada di luar pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar pembaca ke teknik menggambar garis kendala pada Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Menggambar garis kendala</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih teknik menggambar akurat garis lurus persamaan batas kendala beserta penentuan sisi setengah bidang yang sesuai tanda pertidaksamaan (Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Mengubah pertidaksamaan menjadi garis batas</h3></summary>
  <p><strong>Catatan:</strong> Langkah awal mengganti <em>&le;</em> atau <em>&ge;</em> menjadi <em>=</em> untuk menggambar batas lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan garis batas dari setiap baris kendala linear (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi koefisien <em>a<sub>i1</sub>, a<sub>i2</sub></em> dan ruas kanan <em>b<sub>i</sub></em></li>
    <li>Makna garis batas sebagai lokasi <em>slack = 0</em></li>
    <li>Pelabelan kode kendala (K1, K2, &hellip;) langsung di ujung garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan batas kendala ke-<em>i</em> ialah garis lurus <em>a<sub>i1</sub>x<sub>1</sub> + a<sub>i2</sub>x<sub>2</sub> = b<sub>i</sub></em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin seluruh kendala tanpa mengubah koefisien, ganti operator menjadi tanda sama dengan, dan beri nomor identitas garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala kulit <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em> memiliki garis batas <em>2x<sub>1</sub> + x<sub>2</sub> = 100</em>. Latihan: tuliskan garis batas untuk tiga kendala pada kasus pengemasan teh.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi kendala linear; kurva kuadratik bukan bagian dari program linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode dua titik potong sumbu pada Subbab B.</p>
  </details>

  <details>
  <summary><h3>B. Metode dua titik potong sumbu</h3></summary>
  <p><strong>Catatan:</strong> Cara tercepat dan paling akurat menggambar garis linear dengan menetapkan nol bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pasangan koordinat potong sumbu <em>(b/a<sub>1</sub>, 0)</em> dan <em>(0, b/a<sub>2</sub>)</em> (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi <em>x<sub>2</sub> = 0</em> untuk mencari titik potong mendatar</li>
    <li>Substitusi <em>x<sub>1</sub> = 0</em> untuk mencari titik potong tegak</li>
    <li>Menarik garis lurus panjang melewati kedua titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <em>a<sub>i1</sub>, a<sub>i2</sub>, b<sub>i</sub> &ne; 0</em>, garis batas memotong sumbu di <em>(b<sub>i</sub>/a<sub>i1</sub>, 0)</em> dan <em>(0, b<sub>i</sub>/a<sub>i2</sub>)</em> (Winston, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai kedua titik potong sumbu dengan lingkaran kecil berlabel koordinat, lalu hubungkan memakai penggaris lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis jahit <em>x<sub>1</sub> + 2x<sub>2</sub> = 80</em> memotong sumbu di (80, 0) dan (0, 40). Latihan: tentukan kedua titik potong sumbu untuk garis batas <em>3x<sub>1</sub> + 5x<sub>2</sub> = 150</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk garis melewati titik asal (<em>b<sub>i</sub> = 0</em>), diperlukan satu titik bantu kedua seperti di Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan berulang di seluruh latihan Bab 12 dan Bab 13.</p>
  </details>

  <details>
  <summary><h3>C. Garis mendatar, tegak, dan melewati titik asal</h3></summary>
  <p><strong>Catatan:</strong> Penanganan khusus kendala satu peubah atau kendala perbandingan rasio dengan <em>b<sub>i</sub> = 0</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar akurat batas <em>x<sub>1</sub> = k</em>, <em>x<sub>2</sub> = k</em>, dan <em>a<sub>1</sub>x<sub>1</sub> &minus; a<sub>2</sub>x<sub>2</sub> = 0</em> (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas permintaan <em>x<sub>1</sub> &le; k</em> sebagai garis tegak lurus sumbu <em>x<sub>1</sub></em></li>
    <li>Batas permintaan <em>x<sub>2</sub> &le; k</em> sebagai garis mendatar</li>
    <li>Kendala rasio melewati (0, 0) digambar memakai titik bantu kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika <em>b<sub>i</sub> = 0</em> dan <em>a<sub>i2</sub> &ne; 0</em>, garis melewati titik asal dengan gradien <em>m = &minus;a<sub>i1</sub>/a<sub>i2</sub></em> (Vanderbei, 2001, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk garis melalui asal, pilih satu nilai <em>x<sub>1</sub> &gt; 0</em> yang menghasilkan <em>x<sub>2</sub></em> bulat agar titik kedua mudah diplot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: syarat proporsi <em>0,6x<sub>1</sub> &minus; 0,4x<sub>2</sub> = 0</em> melalui (0, 0); memilih <em>x<sub>1</sub> = 20</em> memberi <em>x<sub>2</sub> = 30</em> sehingga titik bantu (20, 30). Latihan: gambar garis batas <em>x<sub>1</sub> = 25</em>, <em>x<sub>2</sub> = 40</em>, dan <em>x<sub>1</sub> &minus; 2x<sub>2</sub> = 0</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup garis tegak tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan saat menggambar kendala campuran dari Buku 15 Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari titik potong sumbu kedua pada persamaan <em>x<sub>1</sub> &minus; 2x<sub>2</sub> = 0</em> yang selalu kembali ke (0, 0).</p>
  </details>

  <details>
  <summary><h3>D. Uji titik (0, 0) untuk menentukan sisi arsir</h3></summary>
  <p><strong>Catatan:</strong> Menentukan setengah bidang mana yang memenuhi pertidaksamaan tanpa menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih sisi pertidaksamaan benar menggunakan evaluasi satu titik di luar garis (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi (0, 0) ke pertidaksamaan bila garis tidak melewati asal</li>
    <li>Aturan tanda: bila benar, arsir sisi yang memuat (0, 0)</li>
    <li>Penggunaan titik uji alternatif seperti (10, 0) bila <em>b<sub>i</sub> = 0</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu garis lurus membagi bidang menjadi dua setengah bidang tertutup; tanda evaluasi <em>a<sub>i1</sub>x<sub>1</sub> + a<sub>i2</sub>x<sub>2</sub> &minus; b<sub>i</sub></em> seragam pada masing-masing sisi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi titik uji bersih di luar garis; beri dua panah pendek tegak lurus pada garis menunjuk ke sisi yang lolos uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendala gizi <em>3x<sub>1</sub> + 2x<sub>2</sub> &ge; 180</em>, titik (0, 0) memberi 0 &ge; 180 (salah), jadi arsir sisi yang menjauhi asal. Latihan: tentukan sisi sah untuk kendala <em>2x<sub>1</sub> &minus; x<sub>2</sub> &ge; 0</em> memakai titik uji (10, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih rapi memberi panah arah arsir di tiap garis dahulu sebelum mengarsir penuh irisan di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pengaman utama menghindari salah arsir di Bab 11.</p>
  </details>

  <details>
  <summary><h3>E. Kerapian pelabelan dan pengecekan ulang kemiringan</h3></summary>
  <p><strong>Catatan:</strong> Standar gambar teknis sederhana agar dua garis sejajar atau miring tipis terbaca jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa rasio kemiringan <em>&minus;a<sub>1</sub>/a<sub>2</sub></em> terhadap gambar garis buatan tangan (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan label persamaan di luar kerumunan sumbu</li>
    <li>Perbandingan gradien dua garis untuk mengetahui apakah sejajar atau berpotongan</li>
    <li>Pengecekan apakah titik potong sumbu tepat di kisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua garis batas sejajar tepat bila rasio koefisiennya sama: <em>a<sub>11</sub>/a<sub>12</sub> = a<sub>21</sub>/a<sub>22</sub></em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kemiringan seluruh pasang garis sebelum mencari titik potong; ini membantu mendeteksi kendala redundan atau kasus banyak optimum sejak dini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis <em>2x<sub>1</sub> + 3x<sub>2</sub> = 150</em> dan fungsi tujuan <em>2x<sub>1</sub> + 3x<sub>2</sub> = Z</em> memiliki gradien sama <em>&minus;2/3</em> sehingga sejajar. Latihan: hitung kemiringan pasangan garis <em>x<sub>1</sub> + x<sub>2</sub> = 10</em> dan <em>2x<sub>1</sub> + x<sub>2</sub> = 14</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup grafik vektor CAD.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka pembentukan irisan daerah layak di Bab 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menentukan daerah layak</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menggabungkan semua setengah bidang kendala menjadi satu poligon irisan yang memenuhi seluruh syarat serentak (Hillier &amp; Lieberman, 2001, Bab 3).</p>

  <details>
  <summary><h3>A. Irisan setengah bidang di kuadran pertama</h3></summary>
  <p><strong>Catatan:</strong> Mengarsir hanya wilayah yang disetujui oleh seluruh kendala sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan himpunan solusi layak dari gabungan minimal dua kendala plus <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran sumbu <em>x<sub>1</sub> = 0</em> dan <em>x<sub>2</sub> = 0</em> sebagai batas kuadran I</li>
    <li>Mengapa lebih bersih mengarsir daerah terlarang atau memakai panah kecil</li>
    <li>Identifikasi poligon hasil irisan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah layak <em>S</em> adalah irisan <em>S = &cap;<sub>i=1..m</sub> H<sub>i</sub> &cap; {(x<sub>1</sub>, x<sub>2</sub>) | x<sub>1</sub> &ge; 0, x<sub>2</sub> &ge; 0}</em> (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar batas kuadran pertama, bubuhkan panah kecil di setiap garis batas menuju sisi yang sah, lalu arsir bersih wilayah yang menerima semua panah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas lahan <em>x<sub>1</sub> + x<sub>2</sub> &le; 10</em> dan air <em>2x<sub>1</sub> + x<sub>2</sub> &le; 14</em> pada kuadran I membentuk segi empat dengan titik sudut (0, 0), (7, 0), (4, 6), dan (0, 10). Latihan: temukan bentuk poligon jika ditambahkan kendala <em>x<sub>2</sub> &le; 8</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Irisan tiga dimensi berupa polihedron berada di luar ruang lingkup grafis planar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung teknik gambar garis Bab 2 menuju pencarian titik pojok Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Daerah layak tertutup dibanding terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membedakan poligon berbatas penuh dari wilayah yang meluas tanpa batas ke satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali ciri visual daerah layak terbatas (<em>bounded</em>) dan tak terbatas (<em>unbounded</em>) (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model maksimisasi kendala <em>&le;</em> umumnya tertutup</li>
    <li>Model minimisasi kendala <em>&ge;</em> umumnya terbuka ke kanan-atas</li>
    <li>Mengapa daerah terbuka tetap bisa memiliki solusi optimum minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah layak disebut terbatas jika terdapat jari-jari berhingga <em>R</em> sehingga seluruh titik <em>x &isin; S</em> memenuhi <em>||x|| &le; R</em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh sisi poligon menutup rapat atau terbuka tanpa batas ke arah <em>x<sub>1</sub>, x<sub>2</sub> &rarr; &infin;</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model diet <em>0,1x<sub>1</sub> + 0,4x<sub>2</sub> &ge; 20</em> dan <em>3x<sub>1</sub> + 2x<sub>2</sub> &ge; 180</em>, daerah layak terbuka ke kanan-atas namun tetap memiliki biaya minimum berhingga di (32, 42). Latihan: jelaskan apakah daerah <em>x<sub>1</sub> + x<sub>2</sub> &ge; 10, x<sub>1</sub>, x<sub>2</sub> &ge; 0</em> terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus nilai <em>Z</em> yang ikut tumbuh tak terbatas dibahas khusus pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka pemahaman penting untuk kasus khusus Bab 8.</p>
  </details>

  <details>
  <summary><h3>C. Menangani daerah layak berbentuk garis atau titik tunggal</h3></summary>
  <p><strong>Catatan:</strong> Kasus saat kendala kesamaan <em>=</em> memadatkan poligon dua dimensi menjadi segmen garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi daerah layak berdimensi nol atau satu akibat kendala <em>=</em> (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala <em>x<sub>1</sub> + x<sub>2</sub> = 10</em> membatasi solusi hanya di sepanjang satu ruas garis</li>
    <li>Dua garis berpotongan tepat satu titik sah</li>
    <li>Mengapa titik interior poligon tidak ada pada kasus ini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kendala kesamaan aktif menurunkan dimensi daerah layak satu tingkat, dari bidang menjadi ruas garis atau titik tunggal (Winston, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis kesamaan tebal-tegas, lalu tandai hanya potongan ruas garis yang memenuhi seluruh pertidaksamaan lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila <em>x<sub>1</sub> + x<sub>2</sub> = 10</em> dan <em>x<sub>1</sub> &ge; 3, x<sub>2</sub> &ge; 2</em>, daerah layak hanyalah segmen lurus dari (3, 7) sampai (8, 2). Latihan: cari dua ujung segmen bila ditambah kendala <em>x<sub>1</sub> &le; 6</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup persamaan degenerasi tiga peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis kendala campuran pada Bab 17.</p>
  </details>

  <details>
  <summary><h3>D. Menyisihkan kendala redundan dari batas daerah</h3></summary>
  <p><strong>Catatan:</strong> Mengenali garis kendala yang seluruh sisinya berada jauh di luar batas poligon layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kendala aktif pembentuk sisi poligon dari kendala redundan (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri visual: garis kendala tidak pernah menyentuh wilayah arsir</li>
    <li>Pengaruh nol terhadap seluruh koordinat titik pojok</li>
    <li>Mengapa tetap berguna dicatat sebagai kapasitas cadangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala ke-<em>k</em> bersifat redundan apabila himpunan irisan tanpa kendala <em>k</em> sama persis dengan daerah layak utuh <em>S</em> (Vanderbei, 2001, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri keliling luar daerah arsir; tandai setiap garis yang tidak ikut membentuk sisi atau titik pojok sebagai kendala longgar/redundan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendala sepatu <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em> dan <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 80</em>, bila ditambah batas pasar <em>x<sub>1</sub> &le; 70</em>, garis <em>x<sub>1</sub> = 70</em> berada di luar ujung (50, 0) sehingga redundan. Latihan: periksa apakah <em>x<sub>2</sub> &le; 30</em> redundan pada kasus sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecekan redundansi otomatis untuk ratusan kendala dikerjakan solver.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep kelonggaran Buku 15 Bab 16 dengan gambar nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikutsertakan titik potong dari kendala redundan di luar daerah arsir sebagai kandidat titik pojok.</p>
  </details>

  <details>
  <summary><h3>E. Uji titik dalam untuk memvalidasi arsir akhir</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan cepat satu titik di dalam poligon dan satu titik di luar poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan arsiran daerah layak memakai uji substitusi serentak (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji satu titik tengah poligon (wajib lolos semua kendala)</li>
    <li>Uji satu titik tepat di luar salah satu sisi (wajib gagal minimal satu)</li>
    <li>Pencegahan arsiran terbalik pada soal banyak garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian titik dalam dan luar memvalidasi bahwa daerah arsir benar-benar irisan seluruh setengah bidang yang diminta (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih koordinat bulat tepat di tengah daerah arsir, substitusi ke seluruh baris kendala dari awal sampai akhir, dan catat centang lulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk model lahan Bab 1B, titik tengah (2, 4) memenuhi 2+4=6 &le; 10 dan 4+4=8 &le; 14 (lulus), sedangkan (6, 4) gagal air (16 &gt; 14). Latihan: lakukan uji serupa di dalam dan luar daerah arsir model diet Bab 3B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian keoptimalan titik pojok di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka metode pencarian titik pojok di Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menemukan titik pojok</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara menginventarisasi dan menghitung secara eksak koordinat setiap titik ekstrem poligon layak tanpa mengandalkan tebakan mata (Hillier &amp; Lieberman, 2001, Bab 3).</p>

  <details>
  <summary><h3>A. Mengenal titik pojok sebagai perpotongan dua garis batas</h3></summary>
  <p><strong>Catatan:</strong> Definisi geometri simpul poligon layak tempat dua kendala serentak aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi semua kandidat titik pojok pada keliling daerah layak (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah maksimum titik potong dari <em>m</em> garis kendala</li>
    <li>Pembedaan perpotongan sejati di batas daerah dari perpotongan di luar daerah</li>
    <li>Penandaan huruf A, B, C, D berurutan searah jarum jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pojok (<em>extreme point</em>) adalah titik layak yang tidak dapat dinyatakan sebagai kombinasi cembung tegas dua titik layak lain yang berbeda (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susuri tepi luar poligon arsir searah jarum jam mulai dari titik potong sumbu, beri label huruf kapital berurutan pada setiap sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model produksi sepatu (<em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em>; <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 80</em>), terdapat empat titik pojok: A(0, 0), B(50, 0), C(40, 20), dan D(0, 40). Latihan: beri label seluruh titik pojok pada model lahan pertanian <em>x<sub>1</sub> + x<sub>2</sub> &le; 10, 2x<sub>1</sub> + x<sub>2</sub> &le; 14</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep titik ekstrem berdimensi tinggi dibahas pada Buku 17 (Simpleks).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung poligon Bab 3 langsung ke evaluasi fungsi tujuan Bab 5.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung koordinat tepat dengan eliminasi</h3></summary>
  <p><strong>Catatan:</strong> Penyelesaian sistem dua persamaan linear untuk menghindari salah baca skala grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koordinat eksak perpotongan dua garis kendala menggunakan eliminasi atau substitusi (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pembacaan mata di kertas berpetak rawan meleset 0,5–1 unit</li>
    <li>Langkah eliminasi koefisien untuk dua garis berpotongan</li>
    <li>Pencatatan bentuk pecahan eksak bila hasil tidak bulat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong garis <em>a<sub>11</sub>x<sub>1</sub> + a<sub>12</sub>x<sub>2</sub> = b<sub>1</sub></em> dan <em>a<sub>21</sub>x<sub>1</sub> + a<sub>22</sub>x<sub>2</sub> = b<sub>2</sub></em> tunggal apabila determinan <em>a<sub>11</sub>a<sub>22</sub> &minus; a<sub>12</sub>a<sub>21</sub> &ne; 0</em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil pasangan persamaan yang membentuk sudut poligon, samakan salah satu koefisien, kurangkan, lalu substitusi balik untuk peubah kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memotong <em>x<sub>1</sub> + 4x<sub>2</sub> = 200</em> dan <em>3x<sub>1</sub> + 2x<sub>2</sub> = 180</em> menghasilkan <em>x<sub>1</sub> = 32</em> dan <em>x<sub>2</sub> = 42</em> (exact, bukan perkiraan mata). Latihan: selesaikan perpotongan <em>2x<sub>1</sub> + x<sub>2</sub> = 100</em> dan <em>x<sub>1</sub> + 2x<sub>2</sub> = 80</em> dengan eliminasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan Cramer tiga dimensi berada di aljabar linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin ketelitian evaluasi <em>Z</em> di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan koordinat pecahan langsung sebelum memasukkannya ke fungsi tujuan sehingga dua pojok tampak sama atau tertukar urutannya.</p>
  </details>

  <details>
  <summary><h3>C. Menyaring perpotongan di luar daerah layak</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan titik potong sah dari titik potong semu yang melanggar kendala lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji setiap pasangan koordinat perpotongan terhadap seluruh kendala tersisa (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi hasil eliminasi ke kendala yang tidak ikut membentuk titik</li>
    <li>Pengecekan tanda ketaknegatifan <em>x<sub>1</sub>, x<sub>2</sub> &ge; 0</em></li>
    <li>Eliminasi cepat titik yang gagal minimal satu syarat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah perpotongan garis batas menjadi titik pojok sah hanya jika memenuhi <em>seluruh</em> kendala fungsional dan syarat domain lainnya (Winston, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menemukan titik potong garis K1 dan K2, uji koordinat itu ke K3, K4, serta sumbu positif; coret jika melanggar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ada tiga kendala <em>2x<sub>1</sub> + x<sub>2</sub> &le; 100</em>, <em>x<sub>1</sub> + 2x<sub>2</sub> &le; 80</em>, dan <em>x<sub>1</sub> &le; 30</em>, titik (40, 20) gagal K3 sehingga dibuang dan diganti perpotongan K1–K3 dan K2–K3. Latihan: cari koordinat pengganti yang sah pada garis <em>x<sub>1</sub> = 30</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penanganan degenerasi berdimensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan memilih titik tak layak di Bab 11.</p>
  </details>

  <details>
  <summary><h3>D. Kasus titik potong tiga garis sekaligus (degenerasi)</h3></summary>
  <p><strong>Catatan:</strong> Situasi langka ketika tiga atau lebih kendala berpotongan di satu titik yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali titik degenerasi dua dimensi tanpa bingung menghitung sudut ganda (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri visual: tiga garis bertemu rapi di satu simpul poligon</li>
    <li>Penyebab: satu kendala melintas tepat di sudut bentukan dua kendala lain</li>
    <li>Implikasi: tetap dicatat sebagai satu titik pojok unik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang dua dimensi, titik pojok dikatakan terdegenerasi apabila lebih dari dua garis batas kendala aktif secara bersamaan di titik tersebut (Vanderbei, 2001, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi koordinat perpotongan dua garis ke garis ketiga; bila ruas kiri tepat sama dengan ruas kanan, tandai titik itu sebagai sudut degenerasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model sepatu dengan titik pojok (40, 20), jika ditambah kendala <em>x<sub>1</sub> + x<sub>2</sub> &le; 60</em>, ketiga garis bertemu tepat di (40, 20). Latihan: uji apakah (4, 6) pada model lahan menjadi degenerasi bila ditambah kendala <em>x<sub>2</sub> &le; 6</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Dampak degenerasi terhadap perputaran siklus simpleks dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan analisis kendala bertumpuk di Bab 13.</p>
  </details>

  <details>
  <summary><h3>E. Audit verifikasi balik semua koordinat pojok</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan bahwa tiap titik pojok menolkan dua persamaan batas pembentuknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi daftar koordinat seluruh simpul sebelum dipakai menghitung <em>Z</em> (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke kedua garis aktif (residu harus nol)</li>
    <li>Verifikasi urutan keliling poligon masuk akal</li>
    <li>Pencatatan dalam daftar bersih berlabel huruf</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap simpul poligon dua dimensi dapat diverifikasi akurat dengan memastikan dua kendala aktif terpenuhi tepat sama (=) dan sisanya terpenuhi longgar (&le;/&ge;) (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek residu nol secara lisan atau tertulis kecil di samping daftar titik pojok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada diet minimum (32, 42), protein <em>0,1(32) + 0,4(42) = 20,0</em> (aktif) dan kalori <em>3(32) + 2(42) = 180,0</em> (aktif). Latihan: audit titik (4, 6) pada model lahan pertanian Bab 1B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup evaluasi kepekaan pembulatan float komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan mengantar pembaca ke evaluasi fungsi tujuan di Bab 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menilai fungsi tujuan di titik pojok</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teorema titik pojok untuk memilih solusi optimum mutlak pada daerah layak tertutup maupun terbuka beroptimum berhingga (Hillier &amp; Lieberman, 2001, Bab 3).</p>

  <details>
  <summary><h3>A. Teorema titik pojok untuk optimasi linear</h3></summary>
  <p><strong>Catatan:</strong> Alasan mengapa cukup memeriksa simpul poligon alih-alih jutaan titik di dalam daerah arsir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dan menerapkan prinsip bahwa solusi optimum selalu tercapai di minimal satu titik pojok (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataaan teorema untuk daerah layak terbatas tak kosong</li>
    <li>Mengapa titik interior selalu kalah atau paling baik seri</li>
    <li>Keterkaitannya dengan sifat cembung dan linearitas <em>Z</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema titik pojok menyatakan: jika program linear memiliki solusi optimum dan daerah layak terbatas tak kosong, maka minimal satu solusi optimum terletak di titik pojok (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua titik pojok sah dari Bab 4, hitung <em>Z</em> di masing-masing titik, lalu pilih nilai terbesar (maksimisasi) atau terkecil (minimisasi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model sepatu (<em>Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub></em> ribu rupiah), nilai pojok adalah A(0, 0)&rarr;0, B(50, 0)&rarr;3.000, C(40, 20)&rarr;3.200, dan D(0, 40)&rarr;1.600; optimum di C(40, 20). Latihan: evaluasi empat pojok model lahan pertanian <em>Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub></em> juta rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti aljabar umum berbasis basis sederhana berada di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi metode tabel titik pojok di Bab 10.</p>
  </details>

  <details>
  <summary><h3>B. Evaluasi pada daerah minimisasi terbuka</h3></summary>
  <p><strong>Catatan:</strong> Penerapan evaluasi pojok pada model diet dengan daerah layak terbuka ke kanan-atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih titik biaya minimum pada daerah terbuka tanpa melupakan uji arah penurunan <em>Z</em> (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa biaya membesar bila bergerak jauh ke kanan-atas saat <em>c<sub>j</sub> &gt; 0</em></li>
    <li>Perbandingan seluruh titik pojok batas bawah daerah terbuka</li>
    <li>Uji satu titik dalam jauh untuk konfirmasi tidak ada biaya lebih kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah layak tak terbatas dengan seluruh koefisien tujuan <em>c<sub>j</sub> &gt; 0</em>, minimisasi tetap memiliki nilai minimum berhingga pada titik pojok batas bawah (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>Z</em> di semua sudut batas bawah daerah arsir, lalu uji satu titik jauh di dalam daerah (misal (200, 200)) untuk memastikan nilainya jauh lebih mahal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model diet <em>Min Z = 4x<sub>1</sub> + 7x<sub>2</sub></em> ribu rupiah di tiga pojok memberi (200, 0)&rarr;800, (32, 42)&rarr;422, dan (0, 90)&rarr;630; minimum di (32, 42) sebesar Rp422.000. Latihan: uji titik dalam (100, 100) untuk memastikan biayanya lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus koefisien negatif yang membuat minimisasi tak terbatas dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan menolak daerah terbuka sebagai selalu tak berujung.</p>
  </details>

  <details>
  <summary><h3>C. Menangani dua titik pojok bernilai sama</h3></summary>
  <p><strong>Catatan:</strong> Indikasi awal munculnya banyak penyelesaian optimum ketika dua sudut seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali situasi dua simpul bertetangga mencapai nilai optimum identik (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi: dua pojok bertetangga sama-sama memberi nilai <em>Z*</em></li>
    <li>Implikasi: seluruh ruas garis di antara keduanya juga optimum</li>
    <li>Perbedaan antara seri pada pojok bertetangga dan seri non-optimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua titik pojok bertetangga <em>A</em> dan <em>B</em> sama-sama optimum bernilai <em>Z*</em>, maka setiap kombinasi <em>&lambda;A + (1 &minus; &lambda;)B</em> (<em>0 &le; &lambda; &le; 1</em>) juga optimum bernilai <em>Z*</em> (Winston, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai <em>Z</em> tertinggi di tabel; bila dua sudut bertetangga imbang di puncak, catat keduanya serta nyatakan seluruh sisi penghubung sebagai himpunan optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub></em> dengan <em>2x<sub>1</sub> + 3x<sub>2</sub> &le; 150</em>, <em>x<sub>1</sub> &le; 60</em>, <em>x<sub>2</sub> &le; 40</em>, sudut (15, 40) dan (60, 10) sama-sama memberi <em>Z = 150</em>. Latihan: uji titik tengah (37,5; 25) dan pastikan nilainya juga 150.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh geometri sejajar garis selidik diuraikan pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju analisis kasus khusus Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hanya satu titik dari dua sudut seri tanpa melaporkan adanya alternatif solusi lain yang sama optimalnya.</p>
  </details>

  <details>
  <summary><h3>D. Pengecekan satuan dan penskalaan kembali nilai <em>Z</em></h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka akhir yang dilaporkan memakai satuan penuh yang diminta soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengembalikan hasil evaluasi dari skala ringkas (ribu/juta) ke unit moneter atau fisik asli (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian balik faktor skala 1.000 atau 1.000.000</li>
    <li>Penyebutan lengkap periode waktu (per hari/per minggu/per musim)</li>
    <li>Penulisan kesimpulan dalam kalimat utuh operasional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai optimum berskala <em>Z&prime;</em> dikembalikan ke nilai asli melalui <em>Z* = &alpha; &middot; Z&prime;*</em> sesuai faktor skala yang dipilih saat formulasi (Vanderbei, 2001, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selalu kedua angka bila menggunakan penskalaan: misalnya <em>Z&prime;* = 3.200</em> ribu rupiah = <em>Rp3.200.000 per minggu</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada model lahan pertanian, <em>Z* = 96</em> berarti Rp96.000.000 per musim tanam dengan alokasi 4 ha padi dan 6 ha jagung. Latihan: tafsirkan kembali nilai <em>Z&prime;* = 422</em> ribu rupiah pada model diet Bab 5B.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas syarat pembulatan bilangan bulat bila output berupa unit utuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi laporan hasil Bab 14 dan Bab 18.</p>
  </details>

  <details>
  <summary><h3>E. Menulis kesimpulan solusi optimum lengkap</h3></summary>
  <p><strong>Catatan:</strong> Format baku pelaporan jawaban akhir yang mudah diperiksa pembaca lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum titik optimum, nilai <em>Z*</em>, dan status kendala mengikat dalam tiga baris rapi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat <em>(x<sub>1</sub>*, x<sub>2</sub>*)</em> lengkap dengan satuan objek</li>
    <li>Nilai optimum <em>Z*</em> lengkap dengan mata uang dan periode</li>
    <li>Daftar kendala yang terpakai penuh (aktif) vs bersisa (longgar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan solusi optimum lengkap memadukan keputusan kuantitatif, nilai fungsi tujuan, dan sisa sumber daya pada titik terbaik (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi kembali titik optimum ke semua kendala asli untuk menuliskan keterangan kapasitas penuh atau tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sepatu optimum (40 olahraga, 20 formal) memberi laba Rp3.200.000; kulit 100/100 (penuh), jahit 80/80 (penuh). Latihan: tulis kesimpulan tiga baris lengkap untuk model diet Bab 5B.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis rentang harga bayangan formal berada di Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan membuka teknik visual garis selidik pada Bab 6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Garis selidik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan metode garis sejajar nilai tujuan konstan (<em>iso-profit / iso-cost line</em>) untuk membaca pergeseran arah optimum secara dinamis (Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Menggambar satu garis selidik acuan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai sementara <em>Z = Z<sub>0</sub></em> agar garis fungsi tujuan dapat digambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih konstanta <em>Z<sub>0</sub></em> yang mudah membagi koefisien <em>c<sub>1</sub></em> dan <em>c<sub>2</sub></em> (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan <em>Z<sub>0</sub></em> = KPK dari <em>c<sub>1</sub></em> dan <em>c<sub>2</sub></em></li>
    <li>Menentukan dua titik potong sumbu garis selidik acuan</li>
    <li>Menggambar dengan garis putus-putus atau warna berbeda dari kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis selidik untuk nilai <em>Z<sub>0</sub></em> ialah himpunan titik dengan <em>c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> = Z<sub>0</sub></em> yang bergradien <em>m<sub>Z</sub> = &minus;c<sub>1</sub>/c<sub>2</sub></em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kelipatan persekutuan sederhana dari <em>c<sub>1</sub></em> dan <em>c<sub>2</sub></em> untuk <em>Z<sub>0</sub></em>, plot dua titik potong sumbu, lalu gambar garis putus-putus melintasi daerah layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk <em>Z = 60x<sub>1</sub> + 40x<sub>2</sub></em>, pilih <em>Z<sub>0</sub> = 1.200</em> sehingga memotong sumbu di (20, 0) dan (0, 30) dengan kemiringan <em>&minus;1,5</em>. Latihan: pilih <em>Z<sub>0</sub></em> mudah dan gambar garis selidik acuan untuk <em>Z = 12x<sub>1</sub> + 8x<sub>2</sub></em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila salah satu <em>c<sub>j</sub> = 0</em>, garis selidik otomatis berupa garis tegak atau mendatar sejajar sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode tabel titik pojok Bab 5 dengan intuisi arah geser.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan arah geser peningkatan dan penurunan <em>Z</em></h3></summary>
  <p><strong>Catatan:</strong> Membaca ke sisi mana garis selidik harus digeser sejajar untuk memaksimalkan atau meminimalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan arah pergeseran garis selidik memakai evaluasi satu titik uji atau tanda koefisien (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran ke kanan-atas menaikkan <em>Z</em> bila <em>c<sub>1</sub>, c<sub>2</sub> &gt; 0</em></li>
    <li>Uji nilai <em>Z</em> di titik asal bila salah satu koefisien negatif</li>
    <li>Tanda panah tegak lurus menunjukkan arah perbaikan tujuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gradien <em>&nabla;Z = (c<sub>1</sub>, c<sub>2</sub>)</em> selalu menunjuk arah kenaikan <em>Z</em> paling cepat dan tegak lurus terhadap seluruh garis selidik (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi <em>Z</em> di dua titik sisi berlawanan garis acuan, lalu beri panah kecil tegak lurus mengarah ke nilai yang lebih tinggi (untuk <em>Maks</em>) atau lebih rendah (untuk <em>Min</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub></em>, di (0, 0) nilai 0 lebih kecil dari 1.200 sehingga arah kenaikan menjauhi asal ke kanan-atas. Latihan: tentukan arah penurunan untuk <em>Min Z = &minus;2x<sub>1</sub> + 5x<sub>2</sub></em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat penting memakai uji titik bila ada koefisien tujuan bertanda negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan menggeser garis ke arah yang salah di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menganggap kanan-atas menaikkan <em>Z</em> meski salah satu koefisien <em>c<sub>j</sub></em> bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali titik sentuh terakhir saat menggeser sejajar</h3></summary>
  <p><strong>Catatan:</strong> Cara fisik menggunakan dua penggaris atau segitiga siku untuk menggeser garis hingga keluar daerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan sudut optimum tepat dengan melacak titik kontak terakhir garis selidik pada poligon layak (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik geser sejajar dengan mempertahankan kemiringan tetap</li>
    <li>Titik tunggal terakhir = solusi optimum unik</li>
    <li>Satu sisi penuh sejajar = banyak penyelesaian optimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai maksimum tercapai pada garis selidik terjauh searah <em>&nabla;Z</em> yang masih memiliki minimal satu titik irisan dengan daerah layak <em>S</em> (Winston, 2004, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sejajarkan tepi penggaris dengan garis selidik acuan, geser perlahan searah panah perbaikan, dan catat titik sudut terakhir sebelum penggaris meninggalkan daerah arsir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggeser <em>60x<sub>1</sub> + 40x<sub>2</sub> = Z</em> sejajar pada model sepatu melewati (0, 40) di <em>Z=1.600</em>, (50, 0) di <em>Z=3.000</em>, dan terakhir menyentuh (40, 20) di <em>Z=3.200</em>. Latihan: lakukan hal serupa untuk model lahan pertanian.</p>
  <h4>Batas Cakupan</h4>
  <p>Setelah titik sentuh ditemukan, koordinat presisi tetap dihitung memakai eliminasi Bab 4 Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Membuat pembaca langsung memahami kasus khusus Bab 8 dan Bab 9.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan kemiringan tujuan dengan kemiringan kendala</h3></summary>
  <p><strong>Catatan:</strong> Uji aljabar cepat tanpa menggeser penggaris apakah suatu sudut benar-benar mengunci optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan perbandingan gradien <em>m<sub>Z</sub></em> terhadap gradien kendala aktif <em>m<sub>1</sub>, m<sub>2</sub></em> (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat optimum sudut: <em>m<sub>Z</sub></em> berada di antara kemiringan dua kendala aktif</li>
    <li>Kapan optimum berpindah ke sudut tetangga jika harga berubah</li>
    <li>Kaitannya dengan intuisi rentang sensitivitas harga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada maksimisasi kuadran I standar, titik perpotongan dua kendala <em>&le;</em> menjadi optimum bila kemiringan <em>m<sub>Z</sub></em> terletak di antara kedua kemiringan kendala tersebut (Vanderbei, 2001, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung gradien kedua kendala aktif serta gradien <em>Z</em>; pastikan nilai <em>m<sub>Z</sub></em> terjepit di tengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sepatu (40, 20), kendala kulit bergradien &minus;2, jahit bergradien &minus;0,5, dan <em>Z</em> bergradien &minus;1,5; karena &minus;2 &le; &minus;1,5 &le; &minus;0,5, titik (40, 20) pasti optimum. Latihan: uji apakah (40, 20) tetap optimum jika laba sepatu formal naik menjadi Rp150.000 (<em>m<sub>Z</sub> = &minus;0,4</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan batas perubahan harga formal secara aljabar dibahas pada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan emas menuju analisis sensitivitas.</p>
  </details>

  <details>
  <summary><h3>E. Keunggulan garis selidik untuk mendeteksi kasus khusus</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan bagaimana satu garis bantu mengungkap daerah tak terbatas dan banyak optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan metode garis selidik sebagai alat diagnostik kasus khusus Bab 7 sampai Bab 9 (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada titik sentuh karena daerah kosong &rarr; tak layak</li>
    <li>Garis dapat digeser selamanya di dalam daerah &rarr; tak terbatas</li>
    <li>Garis menempel seluruh sisi poligon &rarr; banyak optimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kasus khusus program linear tampak seketika dari interaksi garis selidik terhadap geometri daerah layak <em>S</em> (Taha, 2007, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel evaluasi titik pojok dan garis selidik secara berpasangan: tabel untuk presisi angka, garis selidik untuk kepastian kasus khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>Maks Z = x<sub>1</sub> + x<sub>2</sub></em> dengan <em>x<sub>1</sub> &ge; 2</em> dan <em>x<sub>2</sub> &ge; 1</em>, garis selidik dapat digeser tanpa batas ke kanan-atas sehingga solusi tak terbatas. Latihan: gambarkan posisi garis selidik saat <em>m<sub>Z</sub></em> tepat sama dengan kendala <em>2x<sub>1</sub> + 3x<sub>2</sub> &le; 150</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian aljabar pada tabel simpleks dimensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan membuka rangkaian tiga kasus khusus di Bab 7 sampai Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus daerah kosong</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis kondisi ketika kendala-kendala program linear saling bertentangan sehingga tidak ada satu pun titik yang memenuhi seluruh kendala secara bersamaan (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Pengertian ketidaklayakan (infeasibility)</h3></summary>
  <p><strong>Catatan:</strong> Membahas makna geometris dan operasional ketika irisan semua setengah bidang bernilai himpunan kosong (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan mengapa tidak ada solusi layak apabila himpunan S = &empty; (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi daerah layak kosong: tidak terdapat pasangan (x<sub>1</sub>, x<sub>2</sub>) yang memenuhi seluruh kendala.</li>
    <li>Perbedaan antara tidak ada solusi optimum dan tidak ada solusi layak.</li>
    <li>Analogi keputusan nyata seperti target produksi minimum yang melampaui kapasitas bahan baku.</li>
    <li>Implikasi pada fungsi tujuan: nilai Z tidak dapat dihitung karena tidak ada titik kandidat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah layak S disebut kosong apabila irisan seluruh setengah bidang kendala memenuhi S = &empty;. Sistem kendala tersebut dinamakan tidak konsisten atau tidak layak (infeasible).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap pasangan kendala dengan kendala nonnegativitas x<sub>1</sub> &ge; 0, x<sub>2</sub> &ge; 0; jika satu kendala &ge; berada seluruhnya di atas kendala &le; pada kuadran I, maka S = &empty;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan x<sub>1</sub> + x<sub>2</sub> &le; 4 dan x<sub>1</sub> + x<sub>2</sub> &ge; 7 dengan x<sub>1</sub>, x<sub>2</sub> &ge; 0. Garis x<sub>1</sub> + x<sub>2</sub> = 4 terletak di bawah garis x<sub>1</sub> + x<sub>2</sub> = 7, sehingga tidak ada titik bersama. Latihan: selidiki 2x<sub>1</sub> + x<sub>2</sub> &le; 6 dan 2x<sub>1</sub> + x<sub>2</sub> &ge; 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sistem dua variabel pada bidang Kartesius.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti teknik penentuan daerah layak pada Bab 3 dan membedakan dari daerah tak terbatas pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik perpotongan dua garis di kuadran II atau IV sebagai solusi layak padahal melanggar nonnegativitas.</p>
  </details>

  <details>
  <summary><h3>B. Mengenali kontradiksi dua kendala sejajar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pasangan garis batas sejajar dengan arah pertidaksamaan berlawanan (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali ketidaklayakan dengan cepat melalui perbandingan kemiringan garis (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat dua garis sejajar: rasio koefisien x<sub>1</sub> dan x<sub>2</sub> sama.</li>
    <li>Pengujian ruas kanan setelah koefisien disetarakan.</li>
    <li>Menentukan posisi setengah bidang bawah (&le;) dan setengah bidang atas (&ge;).</li>
    <li>Kasus batas ketika dua garis berimpit dengan arah &le; dan &ge; menjadi kendala persamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kendala ax<sub>1</sub> + bx<sub>2</sub> &le; c<sub>1</sub> dan ax<sub>1</sub> + bx<sub>2</sub> &ge; c<sub>2</sub> dengan a, b &gt; 0, kontradiksi muncul tepat ketika c<sub>1</sub> &lt; c<sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) samakan koefisien ruas kiri, (2) bandingkan nilai c<sub>1</sub> dan c<sub>2</sub>, (3) simpulkan tidak layak jika batas atas lebih kecil daripada batas bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan 2x<sub>1</sub> + 4x<sub>2</sub> &le; 20 dan x<sub>1</sub> + 2x<sub>2</sub> &ge; 14. Bagi kendala pertama dengan 2 menjadi x<sub>1</sub> + 2x<sub>2</sub> &le; 10. Karena 10 &lt; 14, sistem tidak layak. Latihan: periksa 3x<sub>1</sub> + 6x<sub>2</sub> &le; 18 dan x<sub>1</sub> + 2x<sub>2</sub> &ge; 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala tak sejajar yang baru berpotongan di luar kuadran I.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis kemiringan garis batas dari Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membandingkan ruas kanan sebelum menyamakan koefisien variabel x<sub>1</sub> dan x<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Kontradiksi tiga kendala atau lebih</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap pasangan kendala bisa tampak konsisten, tetapi irisan ketiganya kosong (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memeriksa konsistensi irisan tiga kendala melalui penggambaran arsiran berurutan (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh dua kendala membentuk segitiga di kuadran I yang tidak tersentuh kendala ketiga.</li>
    <li>Peran perpotongan pasangan garis dalam menentukan apakah kendala ketiga memisahkan daerah.</li>
    <li>Teknik penandaan warna atau arah arsiran berbeda agar wilayah kosong mudah terlihat.</li>
    <li>Pengecekan manual titik pojok perpotongan terhadap kendala yang tersisa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan layak tiga kendala S = S<sub>1</sub> &cap; S<sub>2</sub> &cap; S<sub>3</sub> dapat kosong meskipun S<sub>1</sub> &cap; S<sub>2</sub>, S<sub>1</sub> &cap; S<sub>3</sub>, dan S<sub>2</sub> &cap; S<sub>3</sub> masing-masing tidak kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap titik pojok yang terbentuk dari dua kendala ke dalam kendala ketiga. Jika tidak satu pun titik pojok daerah awal memenuhi kendala ketiga dan kedua garis tidak saling memotong di daerah awal, maka S = &empty;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan x<sub>1</sub> + x<sub>2</sub> &le; 6, x<sub>1</sub> &ge; 4, dan x<sub>2</sub> &ge; 3 (dengan x<sub>1</sub>, x<sub>2</sub> &ge; 0). Titik minimum untuk x<sub>1</sub> &ge; 4 dan x<sub>2</sub> &ge; 3 adalah (4, 3) yang memberi x<sub>1</sub> + x<sub>2</sub> = 7 &gt; 6. Jadi daerah layak kosong. Latihan: cek x<sub>1</sub> + 2x<sub>2</sub> &le; 8, x<sub>1</sub> &ge; 5, dan x<sub>2</sub> &ge; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada kombinasi maksimal empat kendala linier dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis latihan tiga kendala di Bab 13 dan gabungan kasus khusus di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah melihat bahwa setiap dua garis saling berpotongan di kuadran I.</p>
  </details>

  <details>
  <summary><h3>D. Diagnosa penyebab dalam soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan ketidaklayakan grafis kembali ke kesalahan asumsi atau konflik kebijakan nyata (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan penyebab praktis ketidaklayakan dan mengusulkan opsi pelonggaran (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah tulis tanda pertidaksamaan (&le; tertukar &ge;).</li>
    <li>Salah satuan antara jam kerja, menit, kilogram, dan gram.</li>
    <li>Target pesanan minimum yang melebihi kapasitas mesin atau gudang.</li>
    <li>Opsi tindak lanjut: menambah kapasitas, menurunkan target, atau negosiasi jadwal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relaksasi kendala adalah proses melonggarkan nilai ruas kanan b<sub>i</sub> sebesar &Delta; &gt; 0 untuk memulihkan kelayakan sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi selisih minimum antara batas atas dan batas bawah pada arah vektor normal kendala untuk mengetahui berapa tambahan sumber daya minimal yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pabrik roti punya kapasitas tepung 100 kg (2x<sub>1</sub> + 5x<sub>2</sub> &le; 100), tetapi kontrak menuntut minimal 30 loyang roti tawar (x<sub>1</sub> &ge; 30) dan 10 loyang roti keju (x<sub>2</sub> &ge; 10). Kebutuhan tepung minimum adalah 2(30) + 5(10) = 110 kg &gt; 100 kg, sehingga tidak layak; kekurangan minimal 10 kg. Latihan: berapa loyang roti keju yang harus dikurangi agar layak tanpa menambah tepung?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung biaya penalti relaksasi secara formal (itu bagian pemrograman sasaran).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 14 (soal cerita) dan Bab 16 (penafsiran hasil).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan soal pasti salah ketik tanpa mengecek kemungkinan memang terjadi kelebihan target dalam kasus nyata.</p>
  </details>

  <details>
  <summary><h3>E. Perbaikan model agar kembali layak</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur sistematis untuk memperbaiki model tidak layak tanpa mengubah tujuan asli secara sembarangan (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan prioritas peninjauan kendala dan menguji ulang daerah layak (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit urutan: cek satuan, cek tanda, cek data ruas kanan, lalu cek kebijakan.</li>
    <li>Membedakan kendala keras (hukum fisika/anggaran mutlak) dan kendala lunak (target manajemen).</li>
    <li>Pengujian ulang grafik setelah melonggarkan tepat satu kendala lunak.</li>
    <li>Pencatatan keputusan modifikasi agar tetap transparan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala keras tidak boleh dilanggar, sedangkan kendala lunak boleh direlaksasi dengan catatan konsekuensi bisnis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah merelaksasi b<sub>i</sub> menjadi b<sub>i</sub> + &Delta;, gambar ulang satu garis tersebut dan verifikasi bahwa muncul sekurang-kurangnya satu titik layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus pabrik roti di subbab sebelumnya, melonggarkan kapasitas tepung dari 100 kg menjadi 110 kg menghasilkan tepat satu titik layak (30, 10). Melonggarkan menjadi 120 kg menghasilkan daerah segitiga layak baru. Latihan: cari nilai x<sub>1</sub> maksimum jika x<sub>2</sub> tetap minimal 10 dan tepung 120 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perubahan satu ruas kanan secara grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman interpretasi manajerial di Bab 16 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah beberapa kendala sekaligus sehingga sumber kelayakan baru menjadi tidak jelas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus daerah tak terbatas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan dengan tegas antara daerah layak yang terbuka ke tak hingga dan nilai fungsi tujuan yang benar-benar tak terbatas (Hillier &amp; Lieberman, 2001, Bab 3; Vanderbei, 2001, Bab 2).</p>

  <details>
  <summary><h3>A. Pengertian daerah layak tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan himpunan layak yang memuat titik dengan jarak sebesar apa pun dari titik asal (Vanderbei, 2001, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali secara visual bahwa daerah layak tidak dibatasi oleh poligon tertutup (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri grafis: arsiran terbuka memanjang ke satu arah tanpa garis penutup.</li>
    <li>Contoh klasik dari sekumpulan kendala pertidaksamaan &ge; di kuadran I.</li>
    <li>Ketiadaan batas atas pada minimal satu variabel keputusan.</li>
    <li>Peran garis batas terluar dalam menentukan arah sinar tak terbatas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah layak S disebut tak terbatas (unbounded feasible region) apabila untuk setiap bilangan R &gt; 0 terdapat titik (x<sub>1</sub>, x<sub>2</sub>) &isin; S dengan x<sub>1</sub><sup>2</sup> + x<sub>2</sub><sup>2</sup> &gt; R<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terdapat sinar (x<sub>1</sub><sup>0</sup> + td<sub>1</sub>, x<sub>2</sub><sup>0</sup> + td<sub>2</sub>) dengan t &ge; 0 dan d &ne; (0, 0) yang seluruhnya berada di dalam S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daerah yang memenuhi x<sub>1</sub> + x<sub>2</sub> &ge; 6, x<sub>1</sub> &ge; 1, dan x<sub>2</sub> &ge; 2 terbuka ke arah kanan atas (d<sub>1</sub> &ge; 0, d<sub>2</sub> &ge; 0). Titik seperti (100, 100) maupun (1000, 2) tetap layak. Latihan: tentukan apakah x<sub>1</sub> - x<sub>2</sub> &ge; 2 dengan x<sub>1</sub>, x<sub>2</sub> &ge; 0 terbatas atau tak terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas arah tak terbatas pada bidang dua dimensi kuadran I.</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan dengan daerah kosong pada Bab 7 dan mendahului analisis optimum pada daerah terbuka.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap daerah tak terbatas pasti tidak memiliki nilai optimum.</p>
  </details>

  <details>
  <summary><h3>B. Daerah tak terbatas dengan optimum berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi umum pada masalah minimisasi biaya ketika daerah terbuka ke atas tetapi nilai Z mencapai minimum unik (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan secara grafis kapan masalah pada daerah terbuka tetap memiliki solusi optimum (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah pergerakan garis selidik menuju titik asal untuk minimisasi biaya.</li>
    <li>Titik pojok terendah menjadi pembatas nilai minimum fungsi tujuan.</li>
    <li>Mengapa pergeseran menjauh dari titik asal justru menaikkan biaya.</li>
    <li>Penerapan pada masalah diet minimum atau alokasi bahan baku minimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi tujuan Min Z = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> dengan c<sub>1</sub>, c<sub>2</sub> &gt; 0, daerah layak terbuka di kuadran I tetap memiliki nilai minimum berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan seluruh titik pojok daerah terbuka, hitung nilai Z di setiap titik pojok, lalu geser garis selidik ke arah penurunan (-c<sub>1</sub>, -c<sub>2</sub>) untuk memastikan tidak ada arah sinar yang menurunkan Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada masalah diet minimum: Min Z = 4x<sub>1</sub> + 7x<sub>2</sub> (ribu rupiah), kendala 0,1x<sub>1</sub> + 0,4x<sub>2</sub> &ge; 20 dan 3x<sub>1</sub> + 2x<sub>2</sub> &ge; 180 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Daerah layak terbuka ke kanan atas, tetapi titik pojoknya (200, 0), (32, 42), dan (0, 90) memberi Z = 800, 422, dan 630 ribu rupiah. Nilai optimum berhingga dicapai di (32, 42) dengan Z = 422 ribu rupiah. Latihan: uji apa yang terjadi jika tujuan berubah menjadi Maks Z = 4x<sub>1</sub> + 7x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada koefisien fungsi tujuan positif; kasus negatif dibahas di subbab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan kembali konsep garis selidik dari Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis 'solusi tak terbatas' begitu melihat daerah arsiran tidak tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi tujuan benar-benar tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi ketika Z dapat diperbesar atau diperkecil tanpa batas di dalam daerah layak (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menunjukkan arah pergerakan titik layak yang membuat Z menuju +&infin; atau -&infin; (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat arah sinar d = (d<sub>1</sub>, d<sub>2</sub>): c<sub>1</sub>d<sub>1</sub> + c<sub>2</sub>d<sub>2</sub> &gt; 0 untuk maksimisasi.</li>
    <li>Bukti visual dengan menggeser garis selidik sejajar ke luar tanpa pernah keluar dari arsiran.</li>
    <li>Penyebab pemodelan: kendala kapasitas atau anggaran yang terlupa.</li>
    <li>Cara menuliskan bukti formal dengan substitusi titik berbasis parameter t &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah maksimisasi dikatakan tak terbatas (unbounded solution) jika untuk setiap M &gt; 0 ada titik layak (x<sub>1</sub>, x<sub>2</sub>) &isin; S sehingga Z(x<sub>1</sub>, x<sub>2</sub>) &gt; M.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu titik layak awal (x<sub>1</sub><sup>0</sup>, x<sub>2</sub><sup>0</sup>) dan satu vektor arah S-layak (d<sub>1</sub>, d<sub>2</sub>). Substitusikan (x<sub>1</sub><sup>0</sup> + td<sub>1</sub>, x<sub>2</sub><sup>0</sup> + td<sub>2</sub>) ke fungsi tujuan; jika koefisien t positif (pada maksimisasi), maka Z &rarr; +&infin;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan x<sub>1</sub> &ge; 2, x<sub>2</sub> &ge; 1, dan x<sub>1</sub> - x<sub>2</sub> &le; 4. Ambil titik awal (2, 1) dan arah (1, 1): x<sub>1</sub> = 2 + t, x<sub>2</sub> = 1 + t tetap memenuhi semua kendala untuk setiap t &ge; 0, sementara Z = 11 + 8t &rarr; +&infin;. Latihan: buktikan Maks Z = x<sub>1</sub> + 2x<sub>2</sub> dengan x<sub>1</sub> - x<sub>2</sub> &le; 1 dan x<sub>1</sub>, x<sub>2</sub> &ge; 0 juga tak terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup deteksi tak terbatas menggunakan tabel simpleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi taksonomi tiga kasus khusus (Bab 7, Bab 8, dan Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya nilai titik pojok tanpa memeriksa arah sinar terbuka pada daerah tak terbatas.</p>
  </details>

  <details>
  <summary><h3>D. Kasus batas: tak terbatas dengan arah tegak lurus gradien</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari situasi halus ketika daerah terbuka memanjang tepat sejajar dengan garis selidik (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyimpulkan bahwa Z tetap berhingga meskipun daerah terbuka sejajar garis tujuan (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna geometris c<sub>1</sub>d<sub>1</sub> + c<sub>2</sub>d<sub>2</sub> = 0.</li>
    <li>Kemunculan banyak penyelesaian optimum sepanjang satu sinar tak terbatas.</li>
    <li>Contoh minimisasi biaya dengan salah satu koefisien nol atau batas sejajar.</li>
    <li>Perbandingan dengan segmen berhingga pada banyak penyelesaian (Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila garis kendala terluar sejajar dengan garis selidik Z dan daerah terbuka berada di sisi penurunan (untuk maks) atau sisi kenaikan (untuk min), maka optimum tercapai di sepanjang sinar batas tanpa menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil kali titik c &middot; d antara vektor gradien tujuan (c<sub>1</sub>, c<sub>2</sub>) dan vektor arah sinar batas (d<sub>1</sub>, d<sub>2</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan Maks Z = 2x<sub>1</sub> + 4x<sub>2</sub> dengan x<sub>1</sub> + 2x<sub>2</sub> &le; 10 dan x<sub>1</sub>, x<sub>2</sub> &ge; 0. Tidak berlaku jika x<sub>1</sub> bebas negatif tanpa batas bawah; misalkan x<sub>1</sub> + 2x<sub>2</sub> &le; 10 dengan x<sub>1</sub> &ge; 0 dan x<sub>2</sub> bebas (tanpa x<sub>2</sub> &ge; 0): sepanjang garis x<sub>1</sub> + 2x<sub>2</sub> = 10 ke kanan bawah (x<sub>1</sub> &rarr; +&infin;, x<sub>2</sub> &rarr; -&infin;), nilai Z tetap tepat 20. Latihan: periksa Maks Z = 5x<sub>2</sub> dengan x<sub>2</sub> &le; 6 dan x<sub>1</sub> &ge; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai pendalaman konseptual agar definisi optimum tidak keliru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 8 (tak terbatas) dengan Bab 9 (banyak penyelesaian).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tidak adanya batas pada x<sub>1</sub> otomatis menaikkan nilai Z walaupun koefisien x<sub>1</sub> bernilai nol.</p>
  </details>

  <details>
  <summary><h3>E. Menafsirkan solusi tak terbatas dalam bisnis nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keuntungan tak terhingga mustahil terjadi di dunia nyata dan menandakan model belum lengkap (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi kendala nyata yang hilang saat model menghasilkan Z tak terbatas (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala pasar: permintaan maksimum pelanggan.</li>
    <li>Kendala sumber daya: tenaga kerja, bahan baku, modal, dan jam mesin.</li>
    <li>Kesalahan tanda pada kendala kapasitas (&ge; tertulis alih-alih &le;).</li>
    <li>Langkah perbaikan: tambahkan batas atas realistis lalu selesaikan ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan terapan, status tak terbatas berfungsi sebagai sinyal diagnostik bahwa model belum memuat seluruh batasan fisik atau ekonomi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri variabel mana yang membesar menuju +&infin; di sepanjang sinar terbuka, kemudian tanyakan batasan dunia nyata apa yang menghalangi variabel tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah model penjualan laptop menghasilkan keuntungan tak terbatas karena hanya memuat kendala perakitan minimal x<sub>1</sub> &ge; 10 dan anggaran iklan minimal x<sub>2</sub> &ge; 5, berarti kendala batas anggaran maksimum dan batas permintaan pasar belum dimasukkan. Latihan: tambahkan satu kendala kapasitas masuk akal agar model menjadi tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup estimasi permintaan empiris secara statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip validasi model di Bab 16 dan kesalahan umum di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil 'keuntungan tak terhingga' sebagai rekomendasi bisnis tanpa meninjau kembali kendala.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kasus banyak penyelesaian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan kapan suatu program linear memiliki tak terhingga banyaknya solusi optimum yang terletak di sepanjang sebuah ruas garis batas daerah layak (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Syarat kemunculan banyak penyelesaian optimum</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kondisi kesejajaran garis selidik dengan garis kendala aktif yang menentukan banyak solusi optimum (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali secara grafis maupun aljabar kapan suatu model memiliki lebih dari satu titik optimum (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesejajaran kemiringan garis tujuan dan salah satu kendala pembentuk daerah layak.</li>
    <li>Syarat aktif: kendala sejajar tersebut harus disentuh paling akhir oleh garis selidik.</li>
    <li>Dua titik pojok berdekatan menghasilkan nilai fungsi tujuan optimum Z* yang sama persis.</li>
    <li>Setiap kombinasi cembung kedua titik pojok tersebut juga merupakan solusi optimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan P dan Q adalah dua titik pojok berdekatan yang sama-sama optimum dengan nilai Z*. Maka seluruh titik pada ruas garis PQ, yaitu R(&lambda;) = &lambda;P + (1 - &lambda;)Q untuk 0 &le; &lambda; &le; 1, memiliki nilai Z(R(&lambda;)) = Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio c<sub>1</sub>/c<sub>2</sub> = a<sub>i1</sub>/a<sub>i2</sub> pada kendala i yang aktif di batas optimum; jika terpenuhi dan terdapat minimal dua titik layak pada garis batas tersebut, maka terdapat tak terhingga banyaknya solusi optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> dengan kendala 2x<sub>1</sub> + 3x<sub>2</sub> &le; 150, x<sub>1</sub> &le; 60, dan x<sub>2</sub> &le; 40 (x<sub>1</sub>, x<sub>2</sub> &ge; 0), kemiringan garis selidik (-2/3) sama dengan kemiringan kendala pertama. Titik pojok (15, 40) dan (60, 10) sama-sama memberi Z = 150. Latihan: uji titik tengah (37,5; 25) ke dalam fungsi tujuan dan seluruh kendala.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada ruang keputusan dua variabel dengan kendala linier.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7 (kosong) dan Bab 8 (tak terbatas) sebagai tiga kasus khusus klasik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua garis yang sejajar otomatis menghasilkan banyak solusi padahal garis tersebut bukan kendala aktif.</p>
  </details>

  <details>
  <summary><h3>B. Menulis himpunan semua solusi optimum dengan parameter</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menuliskan seluruh titik optimum secara ringkas dan tepat menggunakan kombinasi cembung (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyajikan seluruh solusi optimum dalam notasi parameter &lambda; &isin; [0, 1] (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi koordinat tepat kedua titik pojok optimum P = (p<sub>1</sub>, p<sub>2</sub>) dan Q = (q<sub>1</sub>, q<sub>2</sub>).</li>
    <li>Substitusi ke rumus x<sub>1</sub> = &lambda;p<sub>1</sub> + (1 - &lambda;)q<sub>1</sub> dan x<sub>2</sub> = &lambda;p<sub>2</sub> + (1 - &lambda;)q<sub>2</sub>.</li>
    <li>Penetapan domain parameter 0 &le; &lambda; &le; 1 agar titik tidak keluar dari daerah layak.</li>
    <li>Pengecekan tiga titik uji: &lambda; = 0, &lambda; = 0,5, dan &lambda; = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan penyelesaian optimum S* = {(&lambda;p<sub>1</sub> + (1 - &lambda;)q<sub>1</sub>, &lambda;p<sub>2</sub> + (1 - &lambda;)q<sub>2</sub>) | 0 &le; &lambda; &le; 1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung titik pojok P dan Q, bentuk persamaan parametrik, lalu substitusikan kembali ke fungsi tujuan untuk memverifikasi bahwa koefisien &lambda; saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh P = (15, 40) dan Q = (60, 10), diperoleh x<sub>1</sub> = 60 - 45&lambda; dan x<sub>2</sub> = 10 + 30&lambda; untuk 0 &le; &lambda; &le; 1. Jika &lambda; = 2/3, diperoleh (30, 30) dengan Z = 2(30) + 3(30) = 150. Latihan: tuliskan bentuk parametrik untuk segmen antara (0, 20) dan (10, 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup representasi polihedron optimum pada dimensi tiga ke atas.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung ketepatan jawaban pada Bab 10 (tabel titik pojok) dan Bab 17 (gabungan kasus khusus).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis persamaan garis tak terbatas tanpa mencantumkan batas domain 0 &le; &lambda; &le; 1.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa nilai Z* tetap tunggal meski solusinya banyak</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan miskonsepsi bahwa banyak penyelesaian berarti nilai optimum juga berbeda-beda (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan antara ketunggalan nilai optimum Z* dan ketidaktunggalan titik optimum (x<sub>1</sub>*, x<sub>2</sub>*) (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh titik di sepanjang ruas PQ berada pada satu garis selidik yang sama.</li>
    <li>Nilai fungsi tujuan tetap konstan sebesar Z* di setiap titik ruas tersebut.</li>
    <li>Perbedaan hanya terletak pada komposisi variabel x<sub>1</sub> dan x<sub>2</sub>.</li>
    <li>Bandingkan dengan titik interior yang tidak pernah mencapai Z*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap masalah program linear yang beroptimum berhingga selalu memiliki tepat satu nilai optimum Z*, walaupun himpunan titik optimumnya dapat berisi tak hingga titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan persamaan parametrik ruas PQ ke fungsi tujuan Z = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> dan tunjukkan bahwa hasilnya konstan tanpa memuat &lambda;.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> dengan x<sub>1</sub> = 60 - 45&lambda; dan x<sub>2</sub> = 10 + 30&lambda;, diperoleh Z = 2(60 - 45&lambda;) + 3(10 + 30&lambda;) = 120 - 90&lambda; + 30 + 90&lambda; = 150. Latihan: pilih &lambda; = 1/3 dan hitung langsung (x<sub>1</sub>, x<sub>2</sub>) beserta nilai Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi tujuan linier; fungsi nonlinier dapat memiliki optimum lokal berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep garis selidik Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan dua angka keuntungan berbeda untuk dua titik pojok optimum.</p>
  </details>

  <details>
  <summary><h3>D. Keuntungan manajerial dari fleksibilitas solusi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa banyak penyelesaian optimum memberi ruang pertimbangan faktor kualitatif di luar model (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memilih satu titik terbaik di sepanjang ruas optimum berdasarkan kriteria sekunder (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan komposisi berdasarkan kestabilan pasokan bahan baku.</li>
    <li>Pertimbangan preferensi pelanggan atau keseimbangan beban kerja operator.</li>
    <li>Kebutuhan solusi bilangan bulat bila variabel berupa unit barang.</li>
    <li>Penggunaan kriteria risiko atau keberlanjutan sebagai pemecah seri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria sekunder (tie-breaker) adalah fungsi tambahan yang digunakan untuk memilih satu titik spesifik di dalam himpunan solusi optimum S*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi domain ke ruas PQ, lalu evaluasi kriteria sekunder pada titik ujung P, titik ujung Q, atau titik bilangan bulat terdekat di sepanjang segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika P = (15, 40) dan Q = (60, 10) sama-sama memberi laba 150 ribu rupiah, tetapi manajer ingin memproduksi kedua barang secara seimbang (|x<sub>1</sub> - x<sub>2</sub>| sekecil mungkin), maka titik (30, 30) pada &lambda; = 2/3 menjadi pilihan terbaik tanpa mengorbankan laba. Latihan: titik mana di segmen itu yang memaksimalkan x<sub>1</sub> saja?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode pemrograman leksikografis formal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah pada penafsiran hasil Bab 16 dan pengambilan keputusan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang salah satu titik pojok optimum secara acak tanpa mempertimbangkan kriteria operasional.</p>
  </details>

  <details>
  <summary><h3>E. Kasus banyak penyelesaian pada variabel diskrit (bilangan bulat)</h3></summary>
  <p><strong>Catatan:</strong> Mencatat bahwa kendala bilangan bulat menyaring ruas kontinu menjadi sejumlah titik diskrit (Vanderbei, 2001, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendaftar pasangan bilangan bulat yang terletak di sepanjang ruas optimum (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara tak hingga titik real dan sejumlah hingga titik bulat pada ruas PQ.</li>
    <li>Cara menguji apakah persamaan ax<sub>1</sub> + bx<sub>2</sub> = Z* memiliki solusi bulat di dalam interval.</li>
    <li>Contoh ruas yang memuat nol titik bulat di antara dua ujung pecahan.</li>
    <li>Kaitan praktis dengan produksi unit barang yang tidak dapat dibagi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruas garis optimum ax<sub>1</sub> + bx<sub>2</sub> = Z* dengan x<sub>1</sub> &isin; [p<sub>1</sub>, q<sub>1</sub>], titik bulat optimum adalah pasangan (x<sub>1</sub>, x<sub>2</sub>) &isin; &Zopf;<sup>2</sup> yang memenuhi persamaan garis dan interval tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun x<sub>2</sub> = (Z* - ax<sub>1</sub>)/b, lalu uji nilai bulat x<sub>1</sub> yang membuat pembilang habis dibagi b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruas 2x<sub>1</sub> + 3x<sub>2</sub> = 150 untuk x<sub>1</sub> &isin; [15, 60], nilai x<sub>2</sub> = (150 - 2x<sub>1</sub>)/3 bulat tepat ketika x<sub>1</sub> kelipatan 3: (15, 40), (18, 38), (21, 36), ..., hingga (60, 10), seluruhnya ada 16 pasangan bilangan bulat. Latihan: tentukan tiga pasangan bulat terdekat dari titik tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya ilustrasi sederhana; teori pemrograman bulat penuh berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan pembaca tentang pembulatan praktis sebelum Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap titik pecahan pada ruas optimum otomatis dapat diproduksi sebagai unit utuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel titik pojok</h2></summary>

<p><strong>Catatan:</strong> Bab ini membakukan format tabel evaluasi titik pojok agar proses pencarian optimum rapi, transparan, dan mudah diaudit ulang (Hillier &amp; Lieberman, 2001, Bab 3; Winston, 2004, Bab 3).</p>

  <details>
  <summary><h3>A. Struktur kolom standar tabel titik pojok</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata letak tabel yang memuat label titik, pasangan kendala pembentuk, koordinat, dan nilai Z (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu merancang tabel titik pojok yang lengkap dan bebas dari baris terlewat (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom Label Titik (A, B, C, D, ...) untuk rujukan silang dengan gambar.</li>
    <li>Kolom Kendala Aktif (misalnya K<sub>1</sub> &cap; K<sub>2</sub>) sebagai bukti asal titik.</li>
    <li>Kolom Koordinat (x<sub>1</sub>, x<sub>2</sub>) dalam bentuk pecahan tepat atau desimal terukur.</li>
    <li>Kolom Status Layak (Ya/Tidak) dan Kolom Nilai Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel titik pojok lengkap wajib mencakup seluruh perpotongan pasangan garis batas (termasuk sumbu koordinat) yang membentuk sudut daerah layak S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel mengikuti urutan keliling daerah layak (searah atau berlawanan arah jarum jam) agar tidak ada titik sudut yang tertinggal atau tertulis ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan evaluasi awal di Bab 5A, untuk sistem 2x<sub>1</sub> + x<sub>2</sub> &le; 100 dan x<sub>1</sub> + 2x<sub>2</sub> &le; 80 dengan x<sub>1</sub>, x<sub>2</sub> &ge; 0, urutan titik sudut keliling adalah A(0,0), B(50,0), C(40,20), D(0,40). Dengan Z = 60x<sub>1</sub> + 40x<sub>2</sub>, nilainya berturut-turut 0, 3.000, 3.200, dan 1.600 ribu rupiah. Latihan: buat tabel serupa untuk Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub> dengan x<sub>1</sub> + x<sub>2</sub> &le; 10 dan 2x<sub>1</sub> + x<sub>2</sub> &le; 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk program linear dua variabel dengan jumlah kendala moderat (hingga 5 kendala).</p>
  <h4>Keterkaitan</h4>
  <p>Menstandarkan penyajian hasil dari Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis koordinat titik pojok tanpa mencantumkan garis mana yang berpotongan sehingga sulit diverifikasi.</p>
  </details>

  <details>
  <summary><h3>B. Verifikasi kelayakan setiap baris terhadap semua kendala</h3></summary>
  <p><strong>Catatan:</strong> Menghindari masuknya titik perpotongan di luar daerah layak ke dalam kandidat optimum (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi kelayakan titik menggunakan kolom uji substitusi cepat (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa tanda nonnegativitas x<sub>1</sub> &ge; 0 dan x<sub>2</sub> &ge; 0 terlebih dahulu.</li>
    <li>Substitusikan (x<sub>1</sub>, x<sub>2</sub>) ke seluruh kendala yang tidak membentuk titik tersebut.</li>
    <li>Tandai 'Tidak' dan coret nilai Z untuk titik yang melanggar minimal satu kendala.</li>
    <li>Simpan bukti perhitungan sisa (slack/surplus) bila dibutuhkan untuk penafsiran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik perpotongan K<sub>i</sub> &cap; K<sub>j</sub> disebut layak jika dan hanya jika nilai ruas kiri setiap kendala lainnya K<sub>m</sub> memenuhi pertidaksamaan terhadap b<sub>m</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menghitung perpotongan dua garis, langsung uji pada setiap kendala tersisa; jika satu saja gagal, stop dan tandai 'Tidak Layak' tanpa perlu menghitung Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x<sub>1</sub> + x<sub>2</sub> &le; 10 dan 2x<sub>1</sub> + x<sub>2</sub> &le; 14, perpotongan garis pertama dengan sumbu x<sub>1</sub> adalah (10, 0). Saat diuji ke kendala kedua, 2(10) + 0 = 20 &gt; 14, sehingga titik (10, 0) berstatus Tidak Layak dan tidak boleh dipakai sebagai kandidat optimum. Latihan: uji kelayakan titik (0, 14) pada sistem yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian matriks dimensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan paling sering yang dirangkum pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai Z tertinggi dari seluruh perpotongan garis tanpa menyaring titik tidak layak.</p>
  </details>

  <details>
  <summary><h3>C. Menangani titik pojok berkoordinat pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga presisi aljabar ketika perpotongan dua garis tidak menghasilkan bilangan bulat (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mempertahankan bentuk pecahan eksak di dalam tabel sebelum membulatkan hasil akhir (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya pembulatan dini yang dapat membuat titik tampak tidak layak atau menggeser urutan Z.</li>
    <li>Penulisan pecahan sederhana p/q berdampingan dengan pendekatan desimal.</li>
    <li>Substitusi pecahan eksak ke fungsi tujuan agar perbandingan dua titik akurat.</li>
    <li>Penggunaan kelipatan persekutuan terkecil (KPK) saat menghitung selisih Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membandingkan dua nilai tujuan yang berdekatan, gunakan nilai pecahan eksak Z(p<sub>1</sub>/q, p<sub>2</sub>/q) sebelum menyatakan titik mana yang menang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan sistem 2&times;2 dengan metode eliminasi atau aturan Cramer dalam bentuk pecahan, evaluasi Z dalam pecahan, lalu tampilkan desimal dua angka di belakang koma hanya sebagai informasi tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan perpotongan 2x<sub>1</sub> + 3x<sub>2</sub> = 12 dan x<sub>1</sub> + x<sub>2</sub> = 5 adalah (3, 2), namun perpotongan 2x<sub>1</sub> + 3x<sub>2</sub> = 11 dan x<sub>1</sub> + x<sub>2</sub> = 5 memberi (4, 1). Bandingkan dengan 2x<sub>1</sub> + 3x<sub>2</sub> = 10 dan 3x<sub>1</sub> + x<sub>2</sub> = 9 yang memberi x<sub>1</sub> = 17/7 &approx; 2,43 dan x<sub>2</sub> = 12/7 &approx; 1,71. Evaluasi Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> secara eksak menghasilkan (85 + 48)/7 = 133/7 = 19, tepat bulat! Jika dibulatkan dini menjadi (2,4; 1,7), Z tampak 18,8. Latihan: hitung Z eksak untuk (17/7, 12/7) jika Z = 3x<sub>1</sub> + 7x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas presisi aritmetika tangan untuk dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung latihan tiga kendala di Bab 13 dan penaksiran di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan x<sub>1</sub> dan x<sub>2</sub> ke satu desimal sebelum dimasukkan ke fungsi tujuan.</p>
  </details>

  <details>
  <summary><h3>D. Mendeteksi kasus khusus langsung dari tabel</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pola isi tabel titik pojok untuk mengonfirmasi daerah kosong, banyak solusi, dan tak terbatas (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca tanda peringatan kasus khusus hanya dari struktur tabel (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika seluruh baris berstatus 'Tidak Layak', maka daerah layak kosong (S = &empty;).</li>
    <li>Jika dua baris berbeda memiliki nilai Z optimum yang identik, periksa kesejajaran batas (banyak solusi).</li>
    <li>Jika daerah layak terbuka, tambahkan baris uji arah sinar (d<sub>1</sub>, d<sub>2</sub>) di bawah tabel.</li>
    <li>Catatan eksplisit mengenai status optimum tunggal vs tidak tunggal pada baris kesimpulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel titik pojok hanya menjadi bukti lengkap apabila disertai baris konfirmasi keterbatasan daerah layak (Terbatas / Tak Terbatas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu baris status global di bagian bawah tabel: Jumlah titik layak, Status daerah, dan Kesimpulan (Tunggal / Banyak Solusi / Tak Terbatas / Kosong).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sebuah tabel untuk Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> menunjukkan dua titik layak teratas sama-sama memberi Z = 150, yaitu (15, 40) dan (60, 10), pembaca langsung mengetahui adanya banyak penyelesaian sepanjang ruas penghubungnya. Latihan: rancang catatan kaki tabel untuk daerah tak terbatas dengan optimum berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan verifikasi visual grafik apabila dua garis hampir sejajar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 7, Bab 8, dan Bab 9 ke dalam satu format pelaporan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat tabel untuk daerah terbuka lalu langsung memilih baris terbesar sebagai optimum tanpa mengecek arah sinar.</p>
  </details>

  <details>
  <summary><h3>E. Audit dan pemeriksaan silang tabel sebelum menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan daftar periksa singkat agar hasil tabel bebas dari salah hitung atau salah tafsir (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengaudit tabel titik pojok dalam waktu kurang dari dua menit (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satuan Z (ribu rupiah, juta rupiah, jam, atau unit).</li>
    <li>Cek apakah fungsi tujuan meminta maksimum atau minimum.</li>
    <li>Cek kembali koordinat satu titik terpilih pada grafik skala.</li>
    <li>Tulis kalimat simpulan lengkap dengan nilai x<sub>1</sub>*, x<sub>2</sub>*, dan Z*.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan optimum dianggap sah apabila lolos uji tiga lapis: (1) layak terhadap semua kendala, (2) konsisten dengan arah optimasi (maks/min), dan (3) selaras dengan posisi garis selidik di grafik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit berurutan dari kolom paling kiri ke paling kanan sebelum menulis kalimat jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus lahan pertanian (Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub> juta rupiah, kendala x<sub>1</sub> + x<sub>2</sub> &le; 10 dan 2x<sub>1</sub> + x<sub>2</sub> &le; 14), titik C(4, 6) memberi Z = 12(4) + 8(6) = 96 juta rupiah. Uji kembali: 4 + 6 = 10 (&le; 10, aktif) dan 2(4) + 6 = 14 (&le; 14, aktif). Latihan: lakukan audit serupa pada kasus sepatu A(0,0), B(50,0), C(40,20), D(0,40).</p>
  <h4>Batas Cakupan</h4>
  <p>Difokuskan pada verifikasi manual untuk pembelajaran dan ujian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 11 (kesalahan umum) dan Bab 12 (latihan dua kendala).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa apakah soal meminta nilai maksimum atau minimum sehingga mengambil nilai terbesar pada masalah minimisasi biaya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum penyelesaian grafis</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling sering dalam menggambar grafik, mengarsir setengah bidang, menentukan titik pojok, dan menafsirkan kasus khusus (Taha, 2007, Bab 2; Winston, 2004, Bab 3).</p>

  <details>
  <summary><h3>A. Salah skala sumbu dan grafik tidak proporsional</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perbedaan skala sumbu x<sub>1</sub> dan x<sub>2</sub> menggeser kemiringan garis selidik secara visual (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu merancang skala grafik yang rapi sehingga titik potong terbaca jelas (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak sumbu terlalu sempit terhadap pembacaan titik pojok berdekatan.</li>
    <li>Perbedaan kemiringan visual akibat rasio satuan sumbu horizontal dan vertikal yang ekstrem.</li>
    <li>Alasan mengapa pembacaan visual wajib dikonfirmasi dengan aljabar.</li>
    <li>Tips memilih interval sumbu berdasarkan titik potong maksimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran matematis tidak berubah oleh skala sumbu, tetapi akurasi pembacaan visual menurun tajam apabila rentang salah satu sumbu jauh lebih besar dari koordinat titik pojok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu seluruh titik potong sumbu (b<sub>i</sub>/a<sub>i1</sub>, 0) dan (0, b<sub>i</sub>/a<sub>i2</sub>), lalu pilih kelipatan bulat yang menutup seluruh nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kendala x<sub>1</sub> + 5x<sub>2</sub> &le; 100 dan 4x<sub>1</sub> + x<sub>2</sub> &le; 80, titik potong sumbu x<sub>1</sub> adalah 100 dan 20, sedangkan sumbu x<sub>2</sub> adalah 20 dan 80. Menggunakan skala 1 kotak = 10 unit pada kedua sumbu memudahkan pembacaan dibandingkan memakai skala 1 kotak = 1 unit. Latihan: tentukan skala ideal untuk 2x<sub>1</sub> + x<sub>2</sub> &le; 12 dan x<sub>1</sub> + 3x<sub>2</sub> &le; 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggambaran grafik otomatis berbasis perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulas kembali aturan gambar garis batas pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis asal-asalan tanpa label angka sumbu lalu menebak koordinat titik potong dari pengamatan mata.</p>
  </details>

  <details>
  <summary><h3>B. Salah arah arsiran pada pertidaksamaan negatif atau &ge;</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap kekeliruan refleks yang selalu mengarsir ke bawah untuk tanda &le; tanpa menguji titik (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menggunakan uji titik secara konsisten termasuk saat koefisien negatif atau garis melewati (0, 0) (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekeliruan asumsi 'tanda &le; selalu mengarah ke titik asal'.</li>
    <li>Kasus koefisien negatif seperti x<sub>1</sub> - 2x<sub>2</sub> &le; 4 atau -x<sub>1</sub> + x<sub>2</sub> &ge; 2.</li>
    <li>Kasus garis melewati (0, 0) seperti x<sub>2</sub> &ge; 2x<sub>1</sub> sehingga titik uji harus diganti.</li>
    <li>Keuntungan mengarsir daerah yang tidak layak agar daerah layak tetap bersih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan uji titik: pilih satu titik sembarang (u<sub>1</sub>, u<sub>2</sub>) yang tidak terletak pada garis batas; jika substitusi menghasilkan pernyataan benar, seluruh setengah bidang tempat titik itu berada adalah daerah layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan (0, 0) hanya bila c<sub>i</sub> &ne; 0. Jika c<sub>i</sub> = 0 (garis melewati titik asal), gunakan titik sumbu seperti (1, 0) atau (0, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kendala x<sub>2</sub> &ge; 2x<sub>1</sub> (atau -2x<sub>1</sub> + x<sub>2</sub> &ge; 0), titik (0, 0) berada tepat di garis sehingga tidak dapat dipakai. Uji titik (0, 1): 1 &ge; 2(0) bernilai benar, maka setengah bidang di atas kiri garis adalah daerah layak. Latihan: tentukan arah arsiran untuk 3x<sub>1</sub> - x<sub>2</sub> &ge; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pertidaksamaan linier dua variabel pada bidang Kartesius.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur Bab 3 sebelum mengerjakan latihan campuran Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengarsir ke kiri bawah untuk setiap tanda &le; tanpa memeriksa koefisien variabel atau konstanta nol.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan kendala nonnegativitas dan batas tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan peserta didik bahwa x<sub>1</sub> &ge; 0 dan x<sub>2</sub> &ge; 0 membatasi daerah layak hanya di kuadran I (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyaring seluruh titik perpotongan yang jatuh di luar kuadran I (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya solusi negatif saat salah satu garis memotong sumbu negatif.</li>
    <li>Sumbu x<sub>1</sub> dan sumbu x<sub>2</sub> berfungsi sebagai dua garis batas aktif tambahan.</li>
    <li>Kasus variabel bebas (unrestricted) sebagai pengecualian yang harus dinyatakan eksplisit.</li>
    <li>Dampak terhadap daftar titik pojok pada tabel evaluasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala nonnegativitas x<sub>1</sub> &ge; 0 dan x<sub>2</sub> &ge; 0 menetapkan bahwa setiap titik layak memenuhi kuadran I tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda x<sub>1</sub> dan x<sub>2</sub> pada setiap solusi SPLDV sebelum memasukkannya ke dalam tabel titik pojok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 2x<sub>1</sub> + x<sub>2</sub> &le; 10 dan x<sub>1</sub> - x<sub>2</sub> &ge; 8, perpotongan kedua garis adalah (6, -2). Karena x<sub>2</sub> = -2 &lt; 0, titik ini tidak layak. Uji seluruh daerah kuadran I: untuk x<sub>2</sub> &ge; 0 dan x<sub>1</sub> - x<sub>2</sub> &ge; 8 diperoleh x<sub>1</sub> &ge; 8, padahal dari 2x<sub>1</sub> + x<sub>2</sub> &le; 10 diperoleh x<sub>1</sub> &le; 5; jadi daerah layak kosong! Latihan: selidiki apakah ada titik layak di kuadran I untuk x<sub>1</sub> + x<sub>2</sub> &le; 4 dan x<sub>1</sub> - x<sub>2</sub> &ge; 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas model dengan variabel nonnegatif baku.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan verifikasi tabel titik pojok di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan koordinat negatif sebagai jumlah produksi minimum atau maksimum.</p>
  </details>

  <details>
  <summary><h3>D. Tertukar antara tujuan maksimisasi dan minimisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kekeliruan fatal ketika garis selidik digeser ke arah sebaliknya pada masalah biaya minimum (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengaitkan arah pergeseran garis selidik dengan kata kunci soal cerita (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci maksimisasi: laba, pendapatan, hasil panen, kapasitas terpakai maksimum.</li>
    <li>Kata kunci minimisasi: biaya, waktu tempuh, limbah, risiko, konsumsi bahan minimum.</li>
    <li>Arah vektor gradien (c<sub>1</sub>, c<sub>2</sub>) untuk menaikkan Z vs (-c<sub>1</sub>, -c<sub>2</sub>) untuk menurunkan Z.</li>
    <li>Mengapa daerah terbuka pada maksimisasi sering tak terbatas sedangkan pada minimisasi sering beroptimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada maksimisasi pilih titik layak yang menghasilkan Z terbesar; pada minimisasi pilih titik layak yang menghasilkan Z terkecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kata 'MAKS' atau 'MIN' dengan huruf besar tepat di samping rumus Z sebelum mulai menggambar dan sebelum memilih baris pemenang di tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam masalah minimisasi biaya kemasan Min Z = 5x<sub>1</sub> + 8x<sub>2</sub> dengan kendala x<sub>1</sub> + x<sub>2</sub> &ge; 10, x<sub>1</sub> &le; 8, x<sub>2</sub> &le; 6 (x<sub>1</sub>, x<sub>2</sub> &ge; 0), titik pojoknya (4, 6) memberi Z = 68, (8, 2) memberi Z = 56, dan (8, 6) memberi Z = 88. Jika tertukar dengan maksimisasi, peserta didik salah memilih (8, 6); jawaban benar adalah (8, 2) dengan biaya 56. Latihan: tentukan titik optimum jika Z berubah menjadi Maks Z = 5x<sub>1</sub> + 8x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kesalahan konseptual, bukan optimasi multi-tujuan.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan daftar periksa audit Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi seluruh titik pojok dengan benar namun melingkari angka terbesar pada soal minimisasi.</p>
  </details>

  <details>
  <summary><h3>E. Salah mendiagnosis kasus khusus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga miskonsepsi utama antara daerah kosong, tak terbatas, dan banyak solusi (Vanderbei, 2001, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan ketiga kasus khusus secara tepat tanpa saling tertukar (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganggap daerah terbuka selalu berarti nilai Z tak terbatas.</li>
    <li>Menganggap dua garis sejajar selalu berarti tidak ada solusi layak.</li>
    <li>Menganggap adanya dua titik pojok dengan nilai Z sama sebagai 'salah hitung'.</li>
    <li>Prosedur verifikasi cepat untuk masing-masing kasus khusus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kasus khusus memiliki tanda geometris terpisah: (1) kosong berarti S = &empty;; (2) tak terbatas berarti Z tidak punya batas optimum berhingga; (3) banyak solusi berarti segmen batas optimum memuat &ge; 2 titik pojok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan urutan cek: apakah S kosong? Jika tidak, apakah Z terbatas? Jika ya, apakah lebih dari satu titik pojok mencapai Z*?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x<sub>1</sub> + x<sub>2</sub> &ge; 5 dan x<sub>1</sub> &ge; 0, x<sub>2</sub> &ge; 0, daerah layak tak terbatas, namun Min Z = 2x<sub>1</sub> + 3x<sub>2</sub> tetap beroptimum berhingga di (5, 0) dengan Z = 10. Sebaliknya, Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> pada daerah yang sama benar-benar tak terbatas. Latihan: klasifikasikan kasus Maks Z = x<sub>1</sub> + x<sub>2</sub> untuk x<sub>1</sub> + x<sub>2</sub> &le; 4, x<sub>1</sub> + x<sub>2</sub> &ge; 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup degenerasi aljabar pada metode simpleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkuman kesalahan sebelum masuk ke latihan terstruktur di Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua situasi di luar optimum tunggal dengan istilah umum 'tidak ada jawaban'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan dua kendala</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan terpadu program linear dengan tepat dua kendala struktural (selain nonnegativitas) untuk melatih kecepatan dan ketepatan alur grafis (Taha, 2007, Bab 2; Hillier &amp; Lieberman, 2001, Bab 3).</p>

  <details>
  <summary><h3>A. Latihan maksimisasi berbatas dua kendala (&le;)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian lengkap dari gambar garis, arsiran kuadran I, hingga tabel titik pojok untuk dua kendala kapasitas (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyelesaikan masalah dua kendala maksimisasi berurutan tanpa melewatkan satu titik sudut pun (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik potong sumbu kedua garis kendala.</li>
    <li>Identifikasi bentuk daerah layak (segi empat cembung di kuadran I).</li>
    <li>Perhitungan titik perpotongan kedua garis dengan eliminasi.</li>
    <li>Evaluasi Z pada keempat titik pojok dan verifikasi kembali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua garis kendala kapasitas dengan tanda &le; yang saling berpotongan di kuadran I umumnya membentuk daerah layak berbentuk segi empat dengan sudut (0,0), dua titik sumbu, dan satu titik potong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti empat langkah: gambar garis, arsir daerah layak, hitung koordinat 4 titik pojok, dan isi tabel titik pojok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> dengan kendala 2x<sub>1</sub> + x<sub>2</sub> &le; 16 dan x<sub>1</sub> + 2x<sub>2</sub> &le; 14 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Perpotongan kedua garis: dari 4x<sub>1</sub> + 2x<sub>2</sub> = 32 dikurangi x<sub>1</sub> + 2x<sub>2</sub> = 14 diperoleh 3x<sub>1</sub> = 18 &rarr; x<sub>1</sub> = 6, lalu x<sub>2</sub> = 4. Tabel titik pojok: (0,0)&rarr;0, (8,0)&rarr;40, (6,4)&rarr;46 (optimum), (0,7)&rarr;28. Latihan: ubah tujuan menjadi Maks Z = 3x<sub>1</sub> + 7x<sub>2</sub> dan cari optimum barunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi soal pada dua kendala struktural berkoefisien positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung alur Bab 2 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik potong sumbu (0, 8) dari garis pertama padahal tidak layak di garis kedua (8 &gt; 7).</p>
  </details>

  <details>
  <summary><h3>B. Latihan minimisasi berbatas dua kendala (&ge;)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian masalah kebutuhan minimum yang memiliki daerah layak terbuka ke kanan atas (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mencari titik minimum berhingga pada daerah terbuka dengan tepat (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggambar dua garis batas bawah dan mengarsir ke arah luar titik asal.</li>
    <li>Menentukan batas bawah sumbu dengan mengambil nilai terbesar dari perpotongan sumbu.</li>
    <li>Menghitung koordinat perpotongan kedua garis kendala.</li>
    <li>Memastikan arah garis selidik menuju titik asal tidak menurunkan Z lagi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kendala &ge; berkoefisien positif di kuadran I membentuk daerah layak tak terbatas dengan tiga titik pojok (kecuali garis tidak berpotongan di kuadran I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih perpotongan sumbu terbesar di masing-masing sumbu, hitung titik potong kedua garis, lalu bandingkan nilai Z pada ketiga titik pojok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan Min Z = 6x<sub>1</sub> + 5x<sub>2</sub> dengan kendala x<sub>1</sub> + 2x<sub>2</sub> &ge; 10 dan 3x<sub>1</sub> + x<sub>2</sub> &ge; 15 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Perpotongan: 2(3x<sub>1</sub> + x<sub>2</sub>) - (x<sub>1</sub> + 2x<sub>2</sub>) = 30 - 10 &rarr; 5x<sub>1</sub> = 20 &rarr; x<sub>1</sub> = 4, x<sub>2</sub> = 3. Titik pojok: (10, 0)&rarr;60, (4, 3)&rarr;39 (optimum), (0, 15)&rarr;75. Latihan: selidiki apa yang terjadi jika Min Z = 2x<sub>1</sub> + 5x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk koefisien fungsi tujuan positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung bagi konsep Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil perpotongan sumbu terkecil (5, 0) alih-alih terbesar (10, 0) sehingga melanggar kendala pertama.</p>
  </details>

  <details>
  <summary><h3>C. Latihan dua kendala campuran (&le; dan &ge;)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan variasi soal yang memadukan batas kapasitas atas dan target kebutuhan bawah (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memotong daerah layak dengan dua arah arsiran berlawanan secara teliti (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggambaran garis &le; (arsir bawah) dan garis &ge; (arsir atas).</li>
    <li>Analisis bentuk daerah layak (sering berupa segitiga atau trapesium yang tidak memuat (0, 0)).</li>
    <li>Pemeriksaan apakah titik asal (0, 0) terbuang dari daerah layak.</li>
    <li>Evaluasi maksimisasi maupun minimisasi pada daerah yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika salah satu kendala berbentuk &ge; dengan ruas kanan positif, maka titik asal (0, 0) pasti berada di luar daerah layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji titik (0, 0) pada masing-masing kendala secara terpisah, kemudian cari perpotongan yang berada di antara kedua garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan Maks Z = 4x<sub>1</sub> + 3x<sub>2</sub> dengan kendala x<sub>1</sub> + x<sub>2</sub> &le; 10 dan x<sub>1</sub> + 2x<sub>2</sub> &ge; 8 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Perpotongan kedua garis adalah (12, -2) di luar kuadran I! Daerah layak berbentuk segi empat: A(8, 0), B(10, 0), C(0, 10), D(0, 4). Nilai Z berturut-turut 32, 40 (optimum), 30, dan 12. Latihan: cari nilai minimum Z pada daerah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua kendala struktural; tiga kendala dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kewaspadaan terhadap titik potong di luar kuadran I dari Bab 11C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memasukkan (0, 0) ke tabel titik pojok meskipun melanggar kendala x<sub>1</sub> + 2x<sub>2</sub> &ge; 8.</p>
  </details>

  <details>
  <summary><h3>D. Latihan dua kendala dengan kendala redundan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan situasi di mana salah satu kendala tidak mengubah daerah layak sama sekali (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali dan memberi label kendala redundan pada grafik maupun tabel (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri visual: satu garis batas terletak seluruhnya di luar daerah yang dibentuk kendala lain.</li>
    <li>Contoh batas atas terlalu longgar atau batas bawah terlalu kecil.</li>
    <li>Kendala redundan tidak pernah menjadi kendala aktif di titik optimum.</li>
    <li>Implikasi manajerial: sumber daya pada kendala redundan selalu bersisa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu kendala disebut redundan apabila penghapusannya tidak mengubah himpunan titik layak S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar kendala pertama dengan kuadran I; jika garis kendala kedua tidak memotong daerah tersebut sama sekali, tandai kendala kedua sebagai redundan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x<sub>1</sub> + x<sub>2</sub> &le; 8 dan 2x<sub>1</sub> + x<sub>2</sub> &le; 20 (x<sub>1</sub>, x<sub>2</sub> &ge; 0), titik pojok dari kendala pertama adalah (0, 0), (8, 0), dan (0, 8). Saat diuji ke kendala kedua: 2(8)+0 = 16 &le; 20 dan 2(0)+8 = 8 &le; 20. Maka kendala 2x<sub>1</sub> + x<sub>2</sub> &le; 20 redundan; daerah layak tetap segitiga dengan sudut (0,0), (8,0), (0,8). Latihan: uji Maks Z = 7x<sub>1</sub> + 5x<sub>2</sub> dan hitung sisa sumber daya kedua.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pengenalan visual dan uji substitusi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi latihan tiga kendala di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penyelesaian SPLDV lalu bingung saat titik potong kedua garis ternyata negatif.</p>
  </details>

  <details>
  <summary><h3>E. Latihan dua kendala menghasilkan banyak penyelesaian</h3></summary>
  <p><strong>Catatan:</strong> Menguji kepekaan mengenali rasio koefisien sejajar langsung di tengah latihan rutin (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyatakan seluruh solusi optimum dengan notasi parametrik tanpa terpaku pada satu titik saja (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa rasio koefisien Z terhadap kedua kendala sebelum menghitung.</li>
    <li>Memastikan kendala sejajar tersebut benar-benar aktif pada sisi terluar daerah layak.</li>
    <li>Menentukan kedua titik pojok ujung ruas optimum.</li>
    <li>Menuliskan jawaban dalam bentuk parametrik &lambda; &isin; [0, 1].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila garis tujuan sejajar dengan salah satu dari dua kendala aktif di arah optimasi, maka seluruh ruas batas kendala itu di daerah layak merupakan solusi optimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kemiringan fungsi tujuan dan kedua garis kendala; jika cocok, evaluasi nilai Z di kedua ujung ruas aktif untuk memastikan kesamaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan Maks Z = 6x<sub>1</sub> + 9x<sub>2</sub> dengan kendala 2x<sub>1</sub> + 3x<sub>2</sub> &le; 24 dan x<sub>1</sub> &le; 9 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Rasio 6/9 = 2/3 cocok dengan kendala pertama. Titik pojok: (0,0)&rarr;0, (9,0)&rarr;54, (9,2)&rarr;72, (0,8)&rarr;72. Maka semua titik pada ruas dari (0, 8) hingga (9, 2), yaitu (9&lambda;, 8 - 6&lambda;) untuk 0 &le; &lambda; &le; 1, optimum dengan Z = 72. Latihan: sebutkan tiga titik bilangan bulat optimum pada ruas tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan satu latihan terarah dengan dua kendala struktural.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang dan menguji penguasaan Bab 9 di konteks latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan titik (0, 8) dan melupakan titik (9, 2) serta seluruh ruas di antaranya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan tiga kendala</h2></summary>

<p><strong>Catatan:</strong> Bab ini meningkatkan kesulitan latihan menjadi tiga kendala struktural yang membentuk poligon bersudut lima atau memuat kendala redundan dan perpotongan tak layak (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Menggambar poligon layak dengan tiga garis kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Melatih kerapian identifikasi titik sudut ketika tiga garis batas semuanya aktif membentuk segi lima (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan perpotongan yang menjadi sudut daerah layak dari perpotongan di luar daerah (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan penggambaran tiga garis dari rentang titik potong terbesar ke terkecil.</li>
    <li>Penandaan batas luar bawah (amplop dalam) untuk sekumpulan pertidaksamaan &le;.</li>
    <li>Mengapa jumlah pasangan perpotongan meningkat tetapi tidak semuanya layak.</li>
    <li>Penulisan label titik A hingga E mengikuti keliling poligon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga garis kendala kapasitas &le; dengan sumbu koordinat membentuk paling banyak lima titik pojok (segi lima cembung di kuadran I).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar ketiga garis beserta arsiran, lalu telusuri tepi daerah layak searah jarum jam untuk mendaftar tepat titik-titik sudutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> dengan kendala 2x<sub>1</sub> + x<sub>2</sub> &le; 20 (K<sub>1</sub>), x<sub>1</sub> + x<sub>2</sub> &le; 12 (K<sub>2</sub>), dan x<sub>1</sub> + 2x<sub>2</sub> &le; 18 (K<sub>3</sub>) serta x<sub>1</sub>, x<sub>2</sub> &ge; 0. Perpotongan K<sub>1</sub>&cap;K<sub>2</sub> = (8, 4) dan K<sub>2</sub>&cap;K<sub>3</sub> = (6, 6). Sudut layak berurutan: A(0,0), B(10,0), C(8,4), D(6,6), E(0,9). Nilai Z berturut-turut 0, 50, 56 (optimum), 54, dan 36. Latihan: uji kelayakan titik K<sub>1</sub>&cap;K<sub>3</sub> = (22/3, 16/3) terhadap K<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tiga kendala struktural linier dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas latihan dua kendala dari Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perpotongan K<sub>1</sub>&cap;K<sub>3</sub> otomatis menjadi titik pojok padahal berada di luar batas K<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Identifikasi kendala aktif dan tidak aktif pada titik optimum</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca kendala mana yang habis terpakai (binding) dan mana yang bersisa pada solusi optimum (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung nilai sisa (slack/surplus) untuk setiap kendala setelah titik optimum ditemukan (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kendala aktif: ruas kiri tepat sama dengan ruas kanan pada titik optimum.</li>
    <li>Definisi kendala tidak aktif: terdapat selisih positif (slack untuk &le;, surplus untuk &ge;).</li>
    <li>Makna ekonomis: kendala aktif adalah hambatan utama peningkatan laba.</li>
    <li>Hubungan antara kendala tidak aktif dan kendala redundan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kendala a<sub>i1</sub>x<sub>1</sub> + a<sub>i2</sub>x<sub>2</sub> &le; b<sub>i</sub>, nilai slack s<sub>i</sub> = b<sub>i</sub> - (a<sub>i1</sub>x<sub>1</sub>* + a<sub>i2</sub>x<sub>2</sub>*) &ge; 0. Kendala aktif tepat ketika s<sub>i</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan koordinat optimum (x<sub>1</sub>*, x<sub>2</sub>*) ke ketiga kendala lalu catat selisihnya dalam tabel ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh subbab A dengan optimum C(8, 4): K<sub>1</sub> memberi 2(8)+4 = 20 (slack 0, aktif); K<sub>2</sub> memberi 8+4 = 12 (slack 0, aktif); K<sub>3</sub> memberi 8+2(4) = 16 (slack 2, tidak aktif). Artinya kapasitas K<sub>3</sub> masih bersisa 2 unit. Latihan: hitung slack ketiga kendala jika optimum berpindah ke D(6, 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan harga bayangan (shadow price) formal dengan metode simpleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi untuk penafsiran manajerial pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua kendala pasti terpakai penuh di titik optimum.</p>
  </details>

  <details>
  <summary><h3>C. Latihan tiga kendala dengan satu kendala redundan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian agar tidak tersesat saat satu dari tiga garis tidak menyentuh daerah layak (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan secara visual dan numerik mengapa sebuah kendala tidak membatasi ruang solusi (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi awal melalui perbandingan titik potong sumbu.</li>
    <li>Pengujian titik pojok daerah dua kendala pertama terhadap kendala ketiga.</li>
    <li>Penandaan status redundan tanpa menghapus baris uji dari perhitungan.</li>
    <li>Dampak bila ruas kanan kendala redundan suatu saat diperketat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh titik pojok daerah layak yang dibentuk dua kendala sudah memenuhi kendala ketiga secara ketat, maka kendala ketiga bersifat redundan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk daerah layak dari dua kendala paling ketat, kemudian uji semua sudutnya pada kendala ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tambahkan kendala K<sub>4</sub>: x<sub>1</sub> + x<sub>2</sub> &le; 15 ke dalam sistem K<sub>1</sub>: 2x<sub>1</sub> + x<sub>2</sub> &le; 20 dan K<sub>3</sub>: x<sub>1</sub> + 2x<sub>2</sub> &le; 18. Sudut daerah K<sub>1</sub>&cap;K<sub>3</sub> adalah (0,0), (10,0), (22/3, 16/3), dan (0,9). Nilai x<sub>1</sub> + x<sub>2</sub> di keempat titik tersebut adalah 0, 10, 38/3 (&approx;12,67), dan 9, semuanya &lt; 15. Jadi K<sub>4</sub> redundan. Latihan: berapa batas ruas kanan K<sub>4</sub> agar mulai memotong sudut (22/3, 16/3)?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk deteksi grafis dan substitusi sudut dua dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep redundansi dari Bab 12D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret kendala redundan hanya karena tampak jauh tanpa mengecek apakah semua sudut sudah memenuhinya.</p>
  </details>

  <details>
  <summary><h3>D. Latihan tiga kendala campuran pada minimisasi biaya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skenario tiga kendala yang menggabungkan &ge; (kebutuhan minimum), &le; (batas aman), dan batas variabel (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memetakan daerah layak tertutup yang tidak menyentuh titik asal pada masalah minimisasi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca kombinasi dua garis miring dan satu garis horizontal/vertikal.</li>
    <li>Memastikan seluruh titik uji memenuhi ketiga kendala secara simultan.</li>
    <li>Menggeser garis selidik ke arah kiri bawah menuju titik asal.</li>
    <li>Memverifikasi sudut terendah dengan perhitungan biaya total.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan batas atas x<sub>1</sub> &le; u atau x<sub>2</sub> &le; v pada masalah minimisasi bertanda &ge; dapat mengubah daerah layak terbuka menjadi poligon tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot batas horizontal/vertikal terlebih dahulu, lalu potong dengan garis miring &ge; dan periksa irisan ketiganya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan Min Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan kendala x<sub>1</sub> + x<sub>2</sub> &ge; 6, x<sub>1</sub> &le; 8, dan x<sub>2</sub> &le; 5 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Titik pojok layak: (6, 0), (8, 0), (8, 5), (1, 5), dan (0, 6)? Cek (0, 6): x<sub>2</sub> = 6 melanggar x<sub>2</sub> &le; 5! Jadi titik pojok sebenarnya hanya empat: (6, 0)&rarr;18 (optimum), (8, 0)&rarr;24, (8, 5)&rarr;49, dan (1, 5)&rarr;28. Latihan: ubah tujuan menjadi Min Z = 7x<sub>1</sub> + 2x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada satu fungsi tujuan linier dengan tiga kendala.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kewaspadaan batas atas/bawah sebelum studi kasus Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memotong garis x<sub>1</sub> + x<sub>2</sub> = 6 pada garis x<sub>2</sub> = 5 sehingga titik (0, 6) ikut dihitung.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi dan verifikasi silang tiga kendala tanpa kalkulator</h3></summary>
  <p><strong>Catatan:</strong> Melatih teknik perhitungan pecahan bersih untuk memeriksa tiga garis sekaligus secara cepat (Vanderbei, 2001, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menguji tiga perpotongan pasangan garis dengan tingkat kesalahan aritmetika rendah (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung determinan 2&times;2 untuk memastikan tidak ada dua garis sejajar.</li>
    <li>Menyederhanakan faktor persekutuan pada setiap persamaan sebelum eliminasi.</li>
    <li>Substitusi balik ke kedua garis pembentuk dan satu garis penguji.</li>
    <li>Menyandingkan hasil aljabar dengan posisi visual di grafik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga kendala nonsejajar terdapat tepat C(3, 2) = 3 titik potong antar kendala struktural yang harus diuji kelayakannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar ringkas K<sub>1</sub>&cap;K<sub>2</sub>, K<sub>1</sub>&cap;K<sub>3</sub>, K<sub>2</sub>&cap;K<sub>3</sub>, lalu tandai mana yang gagal di kendala ketiga atau di luar kuadran I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem K<sub>1</sub>: 2x<sub>1</sub> + x<sub>2</sub> &le; 20, K<sub>2</sub>: x<sub>1</sub> + x<sub>2</sub> &le; 12, K<sub>3</sub>: x<sub>1</sub> + 2x<sub>2</sub> &le; 18, tiga perpotongan strukturalnya adalah (8, 4) layak, (22/3, 16/3) gagal di K<sub>2</sub> (38/3 &gt; 12), dan (6, 6) layak. Latihan: terapkan daftar tiga pasangan ini pada sistem K<sub>1</sub>: x<sub>1</sub> + x<sub>2</sub> &le; 10, K<sub>2</sub>: 2x<sub>1</sub> + x<sub>2</sub> &le; 16, K<sub>3</sub>: x<sub>1</sub> + 3x<sub>2</sub> &le; 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penyelesaian manual dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman keterampilan komputasi sebelum masuk ke soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis nilai x<sub>1</sub> dan x<sub>2</sub> dari eliminasi lalu lupa melakukan substitusi balik untuk mengecek tanda negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita lahan pertanian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membimbing pembaca menerjemahkan soal cerita alokasi lahan pertanian dari teks naratif menjadi model matematika, grafik, tabel titik pojok, dan rekomendasi tanam (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Memahami konteks dan mendefinisikan variabel keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak luas lahan tanam untuk dua jenis komoditas beserta satuan hektare dan periode tanam (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menuliskan definisi variabel lengkap dengan satuan dan batas nonnegatif (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca narasi soal cerita untuk memisahkan data utama dari informasi pengalih.</li>
    <li>Menetapkan x<sub>1</sub> = luas lahan padi (ha) dan x<sub>2</sub> = luas lahan jagung (ha).</li>
    <li>Menetapkan satuan keuntungan per hektare (juta rupiah/ha).</li>
    <li>Menyatakan asumsi keseragaman kesuburan tanah dan proporsionalitas panen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel keputusan harus menyatakan besaran yang dapat dikendalikan petani (x<sub>1</sub> &ge; 0, x<sub>2</sub> &ge; 0) dalam satuan luas yang seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua angka dalam soal ke dalam tiga kelompok: laba per hektare, kebutuhan sumber daya per hektare, dan total sumber daya yang tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kelompok tani memiliki lahan 10 ha dan modal kerja pupuk/irigasi yang ekuivalen dengan 14 satuan sumber daya. Setiap hektare padi butuh 1 ha lahan dan 2 satuan modal dengan laba 12 juta rupiah; setiap hektare jagung butuh 1 ha lahan dan 1 satuan modal dengan laba 8 juta rupiah. Latihan: periksa apakah model berubah bila luas dinyatakan dalam meter persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada satu musim tanam dan dua komoditas utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan pemodelan yang mendahului penyelesaian grafis di Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan variabel sebagai 'padi' dan 'jagung' tanpa menyebutkan satuan hektare.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun fungsi tujuan dan kendala lahan serta modal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kalimat batas lahan dan ketersediaan modal/tenaga kerja menjadi sistem pertidaksamaan linier (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu merumuskan model program linear lengkap untuk masalah lahan pertanian (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tujuan keuntungan total: Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub> (juta rupiah).</li>
    <li>Kendala luas lahan total: x<sub>1</sub> + x<sub>2</sub> &le; 10.</li>
    <li>Kendala modal kerja atau tenaga kerja: 2x<sub>1</sub> + x<sub>2</sub> &le; 14.</li>
    <li>Kendala nonnegativitas: x<sub>1</sub> &ge; 0, x<sub>2</sub> &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris kendala wajib memiliki satuan yang konsisten di ruas kiri dan ruas kanan (ha pada kendala lahan; satuan modal pada kendala modal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nama kendala dan satuannya di sisi kanan setiap pertidaksamaan untuk mencegah tertukarnya koefisien antar baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model lengkap: Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub> (juta rupiah), dengan x<sub>1</sub> + x<sub>2</sub> &le; 10 (ha), 2x<sub>1</sub> + x<sub>2</sub> &le; 14 (satuan modal), dan x<sub>1</sub>, x<sub>2</sub> &ge; 0. Latihan: tuliskan kendala tambahan jika minimal 2 ha harus ditanami jagung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan ketidakpastian cuaca atau fluktuasi harga panen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi penggambaran grafik pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan angka laba (12 dan 8) ke dalam pertidaksamaan kendala modal.</p>
  </details>

  <details>
  <summary><h3>C. Menggambar grafik dan mengidentifikasi daerah layak tanam</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kendala lahan dan modal di bidang Kartesius kuadran I secara proporsional (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memplot garis batas dan menentukan empat sudut daerah layak tanam (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik potong garis lahan x<sub>1</sub> + x<sub>2</sub> = 10: (10, 0) dan (0, 10).</li>
    <li>Titik potong garis modal 2x<sub>1</sub> + x<sub>2</sub> = 14: (7, 0) dan (0, 14).</li>
    <li>Penentuan skala sumbu 0 sampai 14 agar kedua garis terlihat utuh.</li>
    <li>Identifikasi irisan arsiran bawah di kuadran I.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah layak tanam adalah segi empat cembung yang dibatasi oleh sumbu koordinat, garis modal pada sisi kanan bawah, dan garis lahan pada sisi kiri atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung titik potong kedua garis dengan eliminasi: (2x<sub>1</sub> + x<sub>2</sub>) - (x<sub>1</sub> + x<sub>2</sub>) = 14 - 10 &rarr; x<sub>1</sub> = 4, lalu x<sub>2</sub> = 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keempat titik pojok layak adalah A(0, 0), B(7, 0), C(4, 6), dan D(0, 10). Perhatikan bahwa (10, 0) dan (0, 14) berada di luar daerah layak karena masing-masing melanggar satu kendala. Latihan: gambar kembali daerah layak jika batas lahan berkurang menjadi 8 ha.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian grafis dilakukan untuk dua komoditas pada satu periode tanam.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan teknik Bab 2 sampai Bab 4 pada konteks nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik (10, 0) sebagai sudut layak padahal 2(10) + 0 = 20 melebihi kapasitas modal 14.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi tabel titik pojok dan rekomendasi tanam</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keuntungan keempat kombinasi lahan ekstrem untuk menentukan keputusan terbaik (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengisi tabel titik pojok dan menulis rekomendasi tanam yang jelas bagi petani (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi keempat sudut ke fungsi tujuan Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub>.</li>
    <li>Perbandingan laba total dalam satuan juta rupiah.</li>
    <li>Identifikasi apakah seluruh lahan dan seluruh modal habis terpakai.</li>
    <li>Penulisan kalimat rekomendasi praktis bagi pengelola lahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik optimum tercapai pada kombinasi (x<sub>1</sub>*, x<sub>2</sub>*) yang memberikan Z* tertinggi dan memenuhi seluruh kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel A–D, periksa baris optimum, lalu hitung slack masing-masing kendala sebagai catatan tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi Z = 12x<sub>1</sub> + 8x<sub>2</sub>: A(0,0)&rarr;0 juta, B(7,0)&rarr;84 juta, C(4,6)&rarr;96 juta (optimum), D(0,10)&rarr;80 juta. Rekomendasi: tanami 4 ha padi dan 6 ha jagung untuk memperoleh keuntungan maksimum 96 juta rupiah. Kedua sumber daya (10 ha lahan dan 14 satuan modal) terpakai habis. Latihan: berapa kerugian bila petani memilih hanya menanam padi seluruhnya (7 ha)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis risiko gagal panen atau rotasi tanaman musiman.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan langsung untuk kajian kasus sepatu di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan angka 96 juta rupiah tanpa menyebutkan luas lahan masing-masing komoditas.</p>
  </details>

  <details>
  <summary><h3>E. Menguji perubahan harga jual panen terhadap rekomendasi</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi secara grafis bagaimana perubahan laba per hektare mengubah kemiringan garis selidik dan menggeser titik optimum (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung rentang kemiringan laba agar kombinasi (4, 6) tetap optimum (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan kemiringan garis selidik -c<sub>1</sub>/c<sub>2</sub> terhadap -1 (lahan) dan -2 (modal).</li>
    <li>Syarat tetap di (4, 6): 1 &le; c<sub>1</sub>/c<sub>2</sub> &le; 2.</li>
    <li>Apa yang terjadi jika harga padi melonjak sehingga c<sub>1</sub>/c<sub>2</sub> &gt; 2.</li>
    <li>Apa yang terjadi jika harga padi turun sehingga c<sub>1</sub>/c<sub>2</sub> &lt; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pojok C(4, 6) tetap optimum sepanjang kemiringan fungsi tujuan berada di antara kemiringan kedua kendala aktif: 1 &le; c<sub>1</sub>/c<sub>2</sub> &le; 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan nilai c<sub>2</sub> = 8 tetap, lalu selesaikan 1 &le; c<sub>1</sub>/8 &le; 2 untuk memperoleh rentang harga laba padi c<sub>1</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan c<sub>2</sub> = 8 juta rupiah/ha, titik (4, 6) tetap optimum selama 8 &le; c<sub>1</sub> &le; 16 juta rupiah/ha. Jika laba padi naik menjadi 20 juta/ha (rasio 2,5 &gt; 2), optimum berpindah ke B(7, 0) dengan Z = 140 juta rupiah. Latihan: berapa batas minimum laba jagung agar (4, 6) tetap optimum jika laba padi tetap 12 juta/ha?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis sensitivitas satu koefisien tujuan secara grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani intuisi ke penaksiran nilai optimum di Bab 15 dan penafsiran hasil di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kenaikan harga padi sekecil apa pun pasti langsung menggeser pola tanam.</p>
  </details>

  <details>
  <summary><h3>F. Menambahkan kendala rotasi atau batas tanam minimum</h3></summary>
  <p><strong>Catatan:</strong> Memperluas soal cerita dasar dengan menambahkan satu syarat agronomis seperti batas minimal lahan jagung atau batas maksimal padi (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memodifikasi grafik dan melihat apakah syarat tambahan mempersempit keuntungan (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan kendala x<sub>1</sub> &le; 3 (batas maksimal padi karena keterbatasan air).</li>
    <li>Menentukan sudut baru saat garis vertikal memotong daerah layak semula.</li>
    <li>Menghitung selisih laba antara model dasar dan model berkendala tambahan.</li>
    <li>Menjelaskan kapan kendala tambahan menjadi redundan atau malah membuat tidak layak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan kendala baru selalu mengecilkan atau mempertahankan daerah layak, sehingga nilai optimum maksimisasi tidak pernah meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis kendala baru di atas grafik subbab C, cari titik potong barunya, lalu bandingkan Z* baru dengan Z* = 96 juta rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika irigasi membatasi luas padi maksimal 3 ha (x<sub>1</sub> &le; 3), sudut optimum bergeser dari (4, 6) ke perpotongan x<sub>1</sub> = 3 dan x<sub>1</sub> + x<sub>2</sub> = 10, yaitu (3, 7). Laba barunya Z = 12(3) + 8(7) = 36 + 56 = 92 juta rupiah (turun 4 juta rupiah). Modal terpakai 2(3)+7 = 13 dari 14 satuan (tersisa 1). Latihan: uji dampak jika kendala barunya x<sub>1</sub> &ge; 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi modifikasi pada satu kendala tambahan berbatas lurus.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji fleksibilitas pembaca dalam memadukan kasus tiga kendala (Bab 13) dengan soal cerita nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui tabel titik pojok saat kendala baru memotong keluar sudut optimum sebelumnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir nilai optimum</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan memperkirakan rentang nilai optimum dengan cepat sebelum melakukan perhitungan aljabar eksak menggunakan batas geometris dan garis selidik (Vanderbei, 2001, Bab 2; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Estimasi cepat batas atas dan batas bawah nilai Z*</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan titik pojok yang mudah dihitung pada sumbu koordinat untuk mengurung nilai optimum (Vanderbei, 2001, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan interval aman tempat nilai Z* pasti berada dalam waktu singkat (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memakai nilai Z di titik potong sumbu sebagai batas bawah awal pada maksimisasi.</li>
    <li>Memakai kotak pembatas (bounding box) [0, x<sub>1max</sub>] &times; [0, x<sub>2max</sub>] sebagai batas atas cepat.</li>
    <li>Mengecek kewajaran hasil perhitungan aljabar terhadap interval estimasi.</li>
    <li>Penggunaan estimasi sebagai pendeteksi dini salah hitung desimal atau satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk maksimisasi dengan c<sub>1</sub>, c<sub>2</sub> &gt; 0 di dalam kotak [0, U<sub>1</sub>] &times; [0, U<sub>2</sub>], berlaku max{Z(titik sumbu layak)} &le; Z* &le; c<sub>1</sub>U<sub>1</sub> + c<sub>2</sub>U<sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat titik pojok sumbu terbesar yang layak untuk batas bawah, lalu evaluasi sudut kanan atas kotak pembatas (U<sub>1</sub>, U<sub>2</sub>) untuk batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub> dengan 2x<sub>1</sub> + x<sub>2</sub> &le; 100 dan x<sub>1</sub> + 2x<sub>2</sub> &le; 80, titik sumbu layak adalah (50, 0)&rarr;3.000 dan (0, 40)&rarr;1.600, sehingga batas bawah adalah 3.000. Batas kotak x<sub>1</sub> &le; 50, x<sub>2</sub> &le; 40 memberi batas atas 60(50) + 40(40) = 4.600. Jadi 3.000 &le; Z* &le; 4.600; nilai eksak 3.200 berada di dalam rentang ini. Latihan: cari interval estimasi untuk kasus lahan pertanian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan eksak untuk keputusan produksi akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penguasaan gambar garis dari Bab 2 dan tabel titik pojok dari Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka estimasi dari kotak pembatas sebagai solusi optimum tanpa memeriksa apakah sudut itu layak.</p>
  </details>

  <details>
  <summary><h3>B. Membaca taksiran optimum dari kertas berpetak</h3></summary>
  <p><strong>Catatan:</strong> Mengukur secara visual posisi garis selidik terluar pada grafik berskala rapi (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memperkirakan nilai (x<sub>1</sub>*, x<sub>2</sub>*) dan Z* langsung dari perpotongan sumbu garis selidik (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot dua garis selidik awal (misalnya Z = Z<sub>0</sub> dan Z = 2Z<sub>0</sub>) untuk kalibrasi jarak.</li>
    <li>Geser penggaris sejajar hingga menyentuh titik terluar daerah layak.</li>
    <li>Baca perpotongan garis selidik tersebut dengan sumbu x<sub>1</sub>: jika memotong di x<sub>1</sub> = p, maka Z* &approx; c<sub>1</sub>p.</li>
    <li>Catat tingkat ketelitian pembacaan (&plusmn; setengah skala kotak terkecil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap garis selidik c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> = k memotong sumbu x<sub>1</sub> di titik (k/c<sub>1</sub>, 0), sehingga k = c<sub>1</sub> &middot; (absis potong).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis sejajar garis acuan melewati sudut terjauh, baca titik potong pada sumbu x<sub>1</sub>, lalu kalikan dengan c<sub>1</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> dan garis selidik terluar tampak memotong sumbu x<sub>1</sub> di sekitar 11,2 satuan, maka taksiran Z* &approx; 5 &times; 11,2 = 56. Hasil ini selaras dengan nilai eksak 56 pada contoh Bab 13A. Latihan: taksir Z* dari titik potong sumbu x<sub>2</sub> yang terbaca sekitar 14,0 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketelitian sangat bergantung pada kerapian gambar dan kesejajaran penggaris.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan penerapan garis selidik dari Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca koordinat garis potong sumbu y lalu mengalikannya dengan koefisien c<sub>1</sub> (bukan c<sub>2</sub>).</p>
  </details>

  <details>
  <summary><h3>C. Taksiran dari kendala tunggal paling ketat (relaksasi)</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh batas atas maksimisasi atau batas bawah minimisasi dengan mempertahankan hanya satu kendala paling membatasi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memilih satu kendala dominan untuk mendapatkan taksiran yang jauh lebih tajam dibanding kotak pembatas (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan rasio c<sub>1</sub>/a<sub>i1</sub> dan c<sub>2</sub>/a<sub>i2</sub> pada tiap kendala kapasitas.</li>
    <li>Untuk satu kendala &le;, nilai Z maksimumnya adalah b<sub>i</sub> &middot; max(c<sub>1</sub>/a<sub>i1</sub>, c<sub>2</sub>/a<sub>i2</sub>).</li>
    <li>Untuk beberapa kendala, batas atas terketat adalah nilai minimum dari batas masing-masing kendala.</li>
    <li>Kegunaan praktis saat ingin menolak target laba yang mustahil tercapai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap kendala kapasitas a<sub>i1</sub>x<sub>1</sub> + a<sub>i2</sub>x<sub>2</sub> &le; b<sub>i</sub> (semua positif), berlaku Z* &le; b<sub>i</sub> &middot; max{c<sub>1</sub>/a<sub>i1</sub>, c<sub>2</sub>/a<sub>i2</sub>}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas atas satu-kendala untuk setiap baris kendala, lalu ambil nilai terkecil di antara semuanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>: dari K<sub>1</sub> (2x<sub>1</sub> + x<sub>2</sub> &le; 100), batas atas = 100 &middot; max(30, 40) = 4.000. Dari K<sub>2</sub> (x<sub>1</sub> + 2x<sub>2</sub> &le; 80), batas atas = 80 &middot; max(60, 20) = 4.800. Maka batas atas terketat adalah min(4.000, 4.800) = 4.000 ribu rupiah, jauh lebih tajam daripada kotak pembatas 4.600. Latihan: hitung batas atas terketat untuk kasus lahan pertanian.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila seluruh koefisien a<sub>ij</sub> dan c<sub>j</sub> bernilai positif.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan intuisi dualitas sederhana tanpa notasi dual formal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai maksimum dari kedua batas kendala alih-alih nilai minimumnya.</p>
  </details>

  <details>
  <summary><h3>D. Memperkirakan sensitivitas terhadap pembulatan angka</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah membulatkan titik pojok pecahan ke bilangan bulat terdekat menimbulkan pelanggaran kendala atau penurunan Z yang berarti (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan pembulatan yang tetap layak dan pembulatan yang keluar dari daerah layak (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan ke bawah (floor) sering menjaga kelayakan pada kendala kapasitas &le;.</li>
    <li>Pembulatan ke atas (ceiling) sering menjaga kelayakan pada kendala kebutuhan &ge;.</li>
    <li>Selalu uji kembali titik bulat hasil pembulatan ke seluruh kendala.</li>
    <li>Menghitung selisih Z antara solusi pecahan eksak dan titik bulat layak terdekat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi bulat hasil pembulatan (x<sub>1</sub><sup>b</sup>, x<sub>2</sub><sup>b</sup>) layak hanya bila memenuhi setiap kendala tanpa terkecuali; selisih Z* - Z(x<sup>b</sup>) disebut celah pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keempat titik kisi bulat di sekitar sudut pecahan (floor/ceiling masing-masing koordinat) dan pilih yang layak dengan Z terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sudut pecahan (17/7, 12/7) &approx; (2,43; 1,71) untuk Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> dengan 2x<sub>1</sub> + 3x<sub>2</sub> &le; 10 dan 3x<sub>1</sub> + x<sub>2</sub> &le; 9 (eksak Z = 19), uji empat titik bulat tetangga: (2, 2) memenuhi K<sub>1</sub> (10 &le; 10, ok) dan K<sub>2</sub> (8 &le; 9, ok) &rarr; Z = 18! (2, 1) layak &rarr; 14; (3, 1) gagal di K<sub>2</sub> (10 &gt; 9); (3, 2) gagal di K<sub>1</sub> &amp; K<sub>2</sub>. Jadi titik bulat terbaiknya (2, 2) dengan Z = 18 (celah 1). Latihan: cek titik (2, 2) ke kedua kendala.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan algoritma branch-and-bound untuk pemrograman bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari kasus pecahan Bab 10C ke interpretasi praktis Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan koordinat secara mekanis ke bilangan bulat terdekat tanpa mengecek ulang batas kendala.</p>
  </details>

  <details>
  <summary><h3>E. Kapan taksiran harus diganti perhitungan eksak</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria praktis kapan estimasi visual sudah memadai dan kapan presisi aljabar wajib ditempuh (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memilih tingkat ketelitian yang proporsional dengan dampak keputusan (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika dua titik pojok tampak hampir berimpit dengan garis selidik, wajib hitung aljabar.</li>
    <li>Jika keputusan menyangkut biaya besar atau batas keselamatan ketat, wajib gunakan nilai eksak.</li>
    <li>Untuk pengecekan awal ujian atau diskusi rapat cepat, taksiran batas bawah/atas sudah membantu.</li>
    <li>Selalu beri label eksplisit 'taksiran' agar tidak tertukar dengan 'optimum eksak'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan dianggap terverifikasi hanya apabila selisih visual telah ditutup dengan perhitungan SPLDV dan evaluasi Z eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan taksiran pada tahap awal (mengecek kewajaran), lalu konfirmasi setiap kandidat pemenang secara aljabar sebelum melapor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila dua titik pojok pada grafik skala memberi taksiran Z sebesar 94 dan 96 juta rupiah, jarak keduanya sangat rapat sehingga pembacaan mata tidak boleh dijadikan dasar keputusan akhir; substitusi aljabar wajib dilakukan. Latihan: sebutkan dua situasi ketika taksiran awal cukup membantu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada disiplin pelaporan hasil optimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menyiapkan transisi ke Bab 16 (penafsiran hasil).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka hasil pembacaan kasar penggaris seolah-olah hasil eksak tanpa tanda &approx;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Grafis dan penafsiran hasil</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan kembali output grafis dan angka tabel titik pojok menjadi kalimat keputusan, analisis sumber daya tersisa, dan batasan asumsi yang dapat dipahami pengambil keputusan (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Menyusun kalimat kesimpulan keputusan yang lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membakukan unsur wajib dalam menyampaikan hasil program linear kepada pembaca nonteknis (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menulis simpulan satu paragraf yang jelas, operasional, dan memuat satuan lengkap (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan nilai variabel keputusan x<sub>1</sub>* dan x<sub>2</sub>* dalam satuan asli (unit/ha/kg).</li>
    <li>Menyebutkan nilai tujuan optimum Z* beserta jenisnya (laba maksimum atau biaya minimum).</li>
    <li>Menyebutkan status keunikan solusi (tunggal atau terdapat alternatif lain).</li>
    <li>Menghindari jargon simbol x<sub>1</sub>, x<sub>2</sub>, Z tanpa padanan bahasa sehari-hari.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan operasional lengkap wajib menjawab tiga pertanyaan: berapa yang dilakukan (variabel), apa hasilnya (nilai tujuan), dan apakah semua aturan terpenuhi (kelayakan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola kalimat: 'Agar memperoleh [tujuan] [nilai + satuan], tetapkan [nama variabel 1] sebesar [angka + satuan] dan [nama variabel 2] sebesar [angka + satuan]; seluruh kendala terpenuhi dengan [catatan sisa sumber daya].'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daripada hanya menulis 'C(4, 6), Z = 96', tulis: 'Untuk mencapai laba maksimum Rp96 juta per musim, tanam padi seluas 4 ha dan jagung seluas 6 ha. Seluruh lahan 10 ha dan 14 satuan modal kerja terpakai habis.' Latihan: tulis ulang hasil kasus sepatu (40, 20), Z = 3.200 ribu rupiah dalam format lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pelaporan hasil satu skenario deterministik.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh keluaran tabel Bab 10 ke dalam bahasa keputusan nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya koordinat titik pojok tanpa menerjemahkan arti masing-masing sumbu dan satuan.</p>
  </details>

  <details>
  <summary><h3>B. Membaca slack dan surplus sebagai petunjuk prioritas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sisa sumber daya mengarahkan manajer untuk tidak membeli bahan baku yang justru berlebih (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan sumber daya leher botol (bottleneck) dari sumber daya yang longgar (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber daya dengan slack = 0 adalah leher botol produksi.</li>
    <li>Sumber daya dengan slack &gt; 0 masih bisa dikurangi atau dialihkan ke lini lain.</li>
    <li>Surplus &gt; 0 pada kendala &ge; berarti target minimum sudah terlampaui.</li>
    <li>Menambah kapasitas kendala yang bersisa tidak akan menaikkan laba sedikit pun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam program linear, slack s<sub>i</sub> = b<sub>i</sub> - &sum; a<sub>ij</sub>x<sub>j</sub>* untuk kendala &le;, sedangkan surplus e<sub>i</sub> = &sum; a<sub>ij</sub>x<sub>j</sub>* - b<sub>i</sub> untuk kendala &ge;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan kolom 'Terpakai', 'Tersedia', 'Sisa', dan 'Status (Aktif/Longgar)' tepat di bawah kalimat simpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Bab 13A (optimum 8 unit produk 1, 4 unit produk 2), K<sub>1</sub> terpakai 20 dari 20 (aktif, leher botol), K<sub>2</sub> terpakai 12 dari 12 (aktif, leher botol), dan K<sub>3</sub> terpakai 16 dari 18 (bersisa 2 unit, longgar). Manajer tidak perlu menambah kapasitas K<sub>3</sub> karena tidak akan menaikkan laba. Latihan: tafsirkan implikasi bisnis bila K<sub>3</sub> ditambah menjadi 25 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengidentifikasi prioritas kualitatif; perhitungan nilai rupiah tambahan per unit membutuhkan analisis dualitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep kendala aktif dari Bab 13B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan penambahan anggaran pada sumber daya yang sebenarnya sudah memiliki sisa positif.</p>
  </details>

  <details>
  <summary><h3>C. Menjelaskan arti grafis dari perubahan kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan bagaimana penambahan satu unit kapasitas menggeser satu garis batas secara sejajar dan memperluas daerah layak (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca dampak pergeseran satu garis kendala aktif terhadap posisi titik optimum dan nilai Z* (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan b<sub>i</sub> pada kendala &le; menggeser garis menjauh dari titik asal.</li>
    <li>Titik optimum ikut bergeser mengikuti perpotongan baru sepanjang garis kendala aktif lainnya.</li>
    <li>Perhitungan sederhana perubahan laba per unit tambahan kapasitas (&Delta;Z/&Delta;b<sub>i</sub>).</li>
    <li>Batas keberlakuan: pergeseran terlalu jauh dapat menabrak kendala ketiga yang tadinya tidak aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan nilai optimum akibat kenaikan satu satuan ruas kanan kendala aktif dalam rentang kelayakan disebut nilai marginal (harga bayangan) sumber daya tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Naikkan ruas kanan kendala aktif sebesar 1 atau 2 satuan, hitung titik pojok baru, lalu bagi selisih Z dengan selisih b<sub>i</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus lahan pertanian (Maks Z = 12x<sub>1</sub> + 8x<sub>2</sub>, lahan 10 ha, modal 14 satuan), jika modal ditambah dari 14 menjadi 15 satuan (2x<sub>1</sub> + x<sub>2</sub> &le; 15, x<sub>1</sub> + x<sub>2</sub> &le; 10), optimum bergeser dari (4, 6) ke (5, 5) dan laba naik dari 96 menjadi 100 juta rupiah. Jadi tambahan 1 satuan modal bernilai 4 juta rupiah. Latihan: hitung nilai tambahan 1 ha lahan bila modal tetap 14 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis perubahan kecil satu kendala pada satu waktu secara grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan makna ekonomis kendala aktif dari subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap penambahan kapasitas akan terus menaikkan laba secara linier tanpa batas.</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan kasus khusus bagi pengambil keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan komunikasi bisnis saat model menghasilkan daerah kosong, tak terbatas, atau banyak penyelesaian (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyampaikan makna ketiga kasus khusus tanpa membingungkan pihak nonteknis (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah kosong: target dan batas sumber daya saling bentrok sehingga perlu kompromi.</li>
    <li>Tak terbatas: ada batas pasar, modal, atau kapasitas yang belum dimasukkan ke model.</li>
    <li>Banyak penyelesaian: kabar baik karena tersedia beberapa kombinasi setara untuk dipilih.</li>
    <li>Menyertakan langkah tindak lanjut konkret pada setiap laporan kasus khusus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kasus khusus harus menyertakan diagnosis penyebab sekaligus minimal satu opsi tindakan perbaikan atau pemilihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan struktur singkat: Temuan &rarr; Arti Praktis &rarr; Tindak Lanjut yang Disarankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus banyak penyelesaian (P = (15, 40) dan Q = (60, 10) sama-sama Z = 150), laporkan: 'Terdapat rentang rencana produksi setara yang semuanya menghasilkan laba 150 ribu rupiah. Pemilihan satu titik dapat disesuaikan dengan ketersediaan tenaga kerja atau stabilitas permintaan pasar.' Latihan: tulis pesan singkat kepada direktur jika model menghasilkan daerah kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komunikasi manajerial tingkat pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7, Bab 8, dan Bab 9 ke praktik nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan laporan berbunyi 'Model error' atau 'Solusi tak hingga' tanpa memberi tahu tindakan perbaikan.</p>
  </details>

  <details>
  <summary><h3>E. Menyadari keterbatasan asumsi model linier</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan pembaca tentang asumsi proporsionalitas, aditivitas, keterbagian, dan kepastian sebelum mengeksekusi solusi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mencantumkan satu hingga dua catatan kehati-hatian realistis pada akhir rekomendasi (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proporsionalitas: biaya atau laba per unit dianggap tetap berapa pun volumenya.</li>
    <li>Aditivitas: tidak ada efek saling mengganggu atau penghematan gabungan antar produk.</li>
    <li>Keterbagian: variabel boleh bernilai pecahan (perlu pemeriksaan ulang untuk barang utuh).</li>
    <li>Kepastian: harga jual, kebutuhan bahan, dan batas kapasitas dianggap diketahui pasti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran matematis solusi grafik hanya menjamin keoptimalan di dalam asumsi model, bukan jaminan mutlak di dunia nyata yang penuh ketidakpastian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan bagian singkat 'Catatan Asumsi' berisi 2 poin risiko utama (misalnya fluktuasi harga atau pembulatan unit) di bawah kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada rekomendasi lahan pertanian 4 ha padi dan 6 ha jagung untuk laba 96 juta rupiah, catatan asumsi yang relevan adalah harga jual panen dianggap tetap saat masa panen tiba dan seluruh petak lahan memiliki produktivitas setara. Latihan: sebutkan satu asumsi yang paling rawan dilanggar pada produksi sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman stokastik atau pemrograman nonlinier.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup reflektif sebelum latihan gabungan di Bab 17 dan kajian kasus di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan angka Z* sebagai janji laba pasti tanpa menyertakan asumsi harga dan kapasitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan kasus khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan soal-soal diagnostik campuran yang menguji kemampuan membedakan optimum tunggal, banyak penyelesaian, daerah kosong, dan solusi tak terbatas secara tepat (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Diagram alur klasifikasi status program linear</h3></summary>
  <p><strong>Catatan:</strong> Merangkum urutan pengujian sistematis untuk mengklasifikasikan setiap model dua variabel ke salah satu dari empat status hasil (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menggunakan pohon keputusan sederhana untuk mendiagnosis status solusi tanpa menebak (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: Apakah irisan seluruh kendala tidak kosong (S &ne; &empty;)? Jika tidak, status Kosong.</li>
    <li>Pertanyaan 2: Apakah nilai Z dapat membaik tanpa batas di dalam S? Jika ya, status Tak Terbatas.</li>
    <li>Pertanyaan 3: Apakah lebih dari satu titik pojok mencapai Z*? Jika ya, status Banyak Penyelesaian.</li>
    <li>Jika tidak pada ketiga uji di atas, status adalah Optimum Tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap masalah program linear selalu jatuh tepat ke dalam salah satu dari empat kelas saling lepas: tidak layak (infeasible), tak terbatas (unbounded), banyak penyelesaian optimum, atau optimum tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan ketiga uji berurutan dari atas ke bawah setelah grafik selesai digambar dan diverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji diagram alur pada sistem x<sub>1</sub> &ge; 5, x<sub>2</sub> &ge; 3, x<sub>1</sub> + x<sub>2</sub> &le; 6. Pada Pertanyaan 1 langsung gagal karena 5 + 3 = 8 &gt; 6, sehingga proses berhenti dengan kesimpulan Tidak Layak tanpa perlu menghitung nilai Z. Latihan: jalankan alur yang sama pada Min Z = x<sub>1</sub> + x<sub>2</sub> dengan x<sub>1</sub> + x<sub>2</sub> &ge; 4 dan x<sub>1</sub>, x<sub>2</sub> &ge; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengklasifikasian model linier standar dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh kasus khusus dari Bab 7, Bab 8, dan Bab 9 ke dalam satu prosedur terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke pengujian kemiringan sejajar sebelum memastikan daerah layak tidak kosong.</p>
  </details>

  <details>
  <summary><h3>B. Membedakan daerah tak terbatas dari Z tak terbatas dalam satu grafik</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu daerah layak terbuka yang sama dengan dua fungsi tujuan berbeda untuk menegaskan perbedaan keduanya (Vanderbei, 2001, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan mengapa arah optimasi menentukan apakah daerah terbuka menghasilkan optimum berhingga atau tidak (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu himpunan kendala terbuka S ke arah kuadran I.</li>
    <li>Fungsi tujuan dengan koefisien positif pada maksimisasi menghasilkan Z &rarr; +&infin;.</li>
    <li>Fungsi tujuan yang sama pada minimisasi menghasilkan optimum berhingga di titik pojok bawah.</li>
    <li>Fungsi tujuan dengan satu koefisien negatif membuka kemungkinan perubahan status.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat keterbatasan daerah S hanya bergantung pada kendala, sedangkan sifat keterbatasan nilai optimum bergantung pada interaksi antara kendala dan vektor gradien fungsi tujuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan grafik daerah S yang sama, lalu putar arah panah garis selidik untuk mengamati apakah garis itu terhenti di suatu sudut atau terus menjauh tanpa batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada daerah layak x<sub>1</sub> + x<sub>2</sub> &ge; 4, x<sub>1</sub> &ge; 1, x<sub>2</sub> &ge; 1: (a) Min Z = 2x<sub>1</sub> + 3x<sub>2</sub> beroptimum tunggal di (3, 1) dengan Z = 9; (b) Min Z = 2x<sub>1</sub> + 2x<sub>2</sub> memiliki banyak penyelesaian di ruas dari (1, 3) ke (3, 1) dengan Z = 8; (c) Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> tak terbatas (Z &rarr; +&infin;). Latihan: uji status Min Z = x<sub>1</sub> - 2x<sub>2</sub> pada daerah yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas ilustrasi dua dimensi agar perbandingan visual tetap tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pembedaan paling kritis dari Bab 8 dan Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan status dari gambar daerah layak saja tanpa melihat rumus fungsi tujuan.</p>
  </details>

  <details>
  <summary><h3>C. Banyak penyelesaian yang berubah menjadi kosong saat dibatasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan transisi kasus khusus ketika kendala baru ditambahkan ke sistem banyak penyelesaian (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu melacak bagaimana penambahan satu kendala mengubah ruas optimum menjadi titik tunggal atau daerah kosong (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model awal memiliki ruas optimum PQ dengan nilai Z* konstan.</li>
    <li>Kendala baru memotong sebagian ruas PQ: banyak solusi tetap ada tetapi lebih pendek.</li>
    <li>Kendala baru hanya menyisakan satu titik ujung P: berubah menjadi optimum tunggal.</li>
    <li>Kendala baru memotong seluruh ruas PQ ke arah dalam: optimum turun (Z baru &lt; Z*).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menambah kendala ke sistem dengan himpunan optimum S* menghasilkan salah satu dari tiga hasil: S* tidak berubah, S* menyempit, atau daerah layak menjadi kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis kendala tambahan di atas grafik semula, periksa irisan barunya dengan ruas PQ, lalu evaluasi ulang status akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari sistem banyak penyelesaian Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> (2x<sub>1</sub> + 3x<sub>2</sub> &le; 150, x<sub>1</sub> &le; 60, x<sub>2</sub> &le; 40) dengan ruas optimum (15, 40) ke (60, 10): jika ditambah x<sub>1</sub> &ge; 60, solusi menyempit menjadi optimum tunggal (60, 10) dengan Z = 150. Jika ditambah x<sub>1</sub> &ge; 65, daerah layak menjadi kosong karena bertentangan dengan x<sub>1</sub> &le; 60. Latihan: apa yang terjadi jika ditambah x<sub>1</sub> + x<sub>2</sub> &ge; 65?</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perubahan satu kendala tambahan pada satu waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan materi Bab 9 dengan pemahaman kendala aktif pada Bab 13 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan kendala pada sistem banyak solusi selalu membuat nilai Z* berubah.</p>
  </details>

  <details>
  <summary><h3>D. Latihan diagnostik empat soal tanpa petunjuk label</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket latihan evaluasi cepat yang mencampur keempat status tanpa memberi tahu sebelumnya (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengidentifikasi status masing-masing soal dengan alasan grafis maupun aljabar yang sahih (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari bias 'mengira setiap soal pasti punya titik optimum tunggal'.</li>
    <li>Wajib menyertakan bukti ringkas: titik potong, uji arah sinar, atau bukti kontradiksi.</li>
    <li>Membandingkan efisiensi uji aljabar awal vs menggambar lengkap.</li>
    <li>Membiasakan pemeriksaan akhir satuan dan tujuan (maks/min).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap klaim status kasus khusus hanya sah apabila didukung bukti matematis (kontradiksi, arah sinar, atau dua sudut dengan nilai Z sama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan empat soal berikut berurutan menggunakan diagram alur subbab A: (1) Maks Z = x<sub>1</sub> + x<sub>2</sub>, x<sub>1</sub> + x<sub>2</sub> &le; 5, 2x<sub>1</sub> + 2x<sub>2</sub> &ge; 14; (2) Maks Z = 4x<sub>1</sub> + 2x<sub>2</sub>, 2x<sub>1</sub> + x<sub>2</sub> &le; 10, x<sub>2</sub> &le; 4; (3) Maks Z = 3x<sub>1</sub> + x<sub>2</sub>, x<sub>1</sub> - x<sub>2</sub> &le; 2, x<sub>1</sub> &ge; 3; (4) Maks Z = 5x<sub>1</sub> + 2x<sub>2</sub>, x<sub>1</sub> + x<sub>2</sub> &le; 6, x<sub>1</sub> &le; 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil verifikasi (semua dengan x<sub>1</sub>, x<sub>2</sub> &ge; 0): (1) Kosong (5 &lt; 7); (2) Banyak penyelesaian di ruas (3, 4) sampai (5, 0) dengan Z = 20; (3) Tak terbatas (arah (1, 1) membuat Z = 4t + ... &rarr; +&infin;); (4) Optimum tunggal di (4, 2) dengan Z = 24. Latihan: ubah satu koefisien di soal (4) agar berubah menjadi banyak penyelesaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai evaluasi diagnostik formatif dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi uji kesiapan sebelum kajian kasus terpadu di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan 'tidak ada jawaban' pada soal (2) hanya karena dua titik pojok menghasilkan nilai sama.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan ringkas metode grafis dengan langkah menuju simpleks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana setiap kasus khusus di grafik kelak terdeteksi secara aljabar dalam metode simpleks (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik memperoleh gambaran jembatan menuju buku lanjutan tentang metode simpleks tanpa perlu mempelajarinya di sini (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Grafis terbatas pada 2 variabel keputusan (3 variabel sulit digambar).</li>
    <li>Empat status kasus khusus di grafik juga memiliki padanan tepat di tabel simpleks.</li>
    <li>Intuisi titik pojok di grafik menjadi dasar perpindahan antar solusi basis di simpleks.</li>
    <li>Kesiapan berpindah ke model skala besar untuk puluhan atau ratusan variabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode simpleks merupakan generalisasi aljabar dari pencarian titik pojok grafis untuk masalah dengan n &gt; 2 variabel keputusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel pemetaan konsep dua kolom antara 'Gambaran Grafis (Buku 16)' dan 'Makna Umum (Optimasi Lanjut)': titik pojok &harr; solusi basis layak; garis selidik &harr; nilai fungsi tujuan; pergeseran sisi &harr; iterasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model dua jenis sepatu (Bab 18), metode grafis hanya memerlukan 4 titik sudut. Jika pabrik memproduksi 15 jenis sepatu sekaligus, ruang solusi berdimensi 15 dan memerlukan algoritma aljabar seperti metode simpleks. Latihan: sebutkan satu keunggulan metode grafis yang tidak dimiliki tabel aljabar murni.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan tabel simpleks maupun operasi baris elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup konseptual rangkaian kasus khusus sebelum kajian kasus puncak di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metode grafis tidak berguna lagi begitu belajar simpleks, padahal grafik adalah fondasi intuisi terbaik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus produksi dua jenis sepatu</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alur Buku 16 dalam satu kajian kasus lengkap produksi dua jenis sepatu, mulai dari perumusan model hingga analisis perubahan kapasitas dan catatan keputusan (Hillier &amp; Lieberman, 2001, Bab 3; Taha, 2007, Bab 2).</p>

  <details>
  <summary><h3>A. Deskripsi kasus dan perumusan model lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data bengkel sepatu menjadi variabel keputusan, fungsi tujuan laba, dan kendala bahan kulit serta jam jahit (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun model program linear lengkap dari narasi produksi dua jenis sepatu (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x<sub>1</sub> = jumlah pasang sepatu kerja yang diproduksi per minggu.</li>
    <li>x<sub>2</sub> = jumlah pasang sepatu santai yang diproduksi per minggu.</li>
    <li>Laba: Rp60.000/pasang sepatu kerja dan Rp40.000/pasang sepatu santai.</li>
    <li>Sumber daya: 100 satuan kulit dan 80 jam mesin jahit per minggu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model lengkap (Z dalam ribu rupiah): Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>; kendala 2x<sub>1</sub> + x<sub>2</sub> &le; 100 (kulit), x<sub>1</sub> + 2x<sub>2</sub> &le; 80 (jahit), dan x<sub>1</sub>, x<sub>2</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan koefisien laba (60 dan 40) dari matriks konsumsi sumber daya (2, 1 dan 1, 2) serta pastikan satuan waktu mingguan seragam pada kedua kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setiap pasang sepatu kerja membutuhkan 2 satuan kulit dan 1 jam jahit; setiap pasang sepatu santai membutuhkan 1 satuan kulit dan 2 jam jahit. Latihan: tuliskan kembali fungsi tujuan bila dinyatakan dalam rupiah penuh (bukan ribu rupiah).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada dua jenis sepatu dan dua sumber daya utama per minggu.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh tahapan pemodelan yang diterapkan sepanjang Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis satuan laba dalam ribu rupiah tetapi menulis jawaban akhir seolah-olah dalam rupiah penuh.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi grafik dan penentuan daerah layak produksi</h3></summary>
  <p><strong>Catatan:</strong> Menggambar kedua garis kendala bengkel sepatu pada sumbu berskala proporsional dan menandai poligon layak (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memetakan empat sudut daerah layak produksi sepatu secara akurat (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik potong garis kulit 2x<sub>1</sub> + x<sub>2</sub> = 100: (50, 0) dan (0, 100).</li>
    <li>Titik potong garis jahit x<sub>1</sub> + 2x<sub>2</sub> = 80: (80, 0) dan (0, 40).</li>
    <li>Pengujian titik (0, 0) memvalidasi arah arsiran bawah untuk kedua kendala.</li>
    <li>Pemilihan skala sumbu 0 hingga 100 dengan kelipatan 10 agar semua titik terbaca.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perpotongan dua garis kendala: dari 2(2x<sub>1</sub> + x<sub>2</sub>) - (x<sub>1</sub> + 2x<sub>2</sub>) = 200 - 80 diperoleh 3x<sub>1</sub> = 120 &rarr; x<sub>1</sub> = 40, lalu x<sub>2</sub> = 20.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kedua garis batas dengan warna berbeda, arsir daerah irisan kuadran I, dan beri label A, B, C, D berurutan mengelilingi poligon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keempat sudut daerah layak adalah A(0, 0), B(50, 0), C(40, 20), dan D(0, 40). Perhatikan bahwa titik (80, 0) dan (0, 100) berada di luar daerah layak. Latihan: gambar kembali daerah layak bila batas kulit diperluas menjadi 120 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup variabel persediaan gudang antar minggu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan teknik Bab 2, Bab 3, dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung titik potong sumbu garis kulit sebagai (100, 0) alih-alih (50, 0).</p>
  </details>

  <details>
  <summary><h3>C. Tabel titik pojok dan validasi dengan garis selidik</h3></summary>
  <p><strong>Catatan:</strong> Mengonfirmasi solusi optimum menggunakan dua metode saling silang: tabel titik pojok dan garis selidik (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan secara meyakinkan bahwa C(40, 20) adalah optimum tunggal (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi keempat sudut pada fungsi tujuan Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>.</li>
    <li>Konstruksi garis selidik acuan 60x<sub>1</sub> + 40x<sub>2</sub> = 2.400 melewati (40, 0) dan (0, 60).</li>
    <li>Pergeseran sejajar ke kanan atas menyentuh C(40, 20) sebagai titik terakhir.</li>
    <li>Pemeriksaan rasio kemiringan: -1/2 &gt; -3/2 &gt; -2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kemiringan garis selidik (-3/2) berada tepat di antara kemiringan garis jahit (-1/2) dan garis kulit (-2), maka sudut C(40, 20) adalah satu-satunya titik optimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi tabel evaluasi A–D, lalu verifikasi secara visual bahwa garis selidik Z = 3.200 memotong sumbu x<sub>1</sub> di 3.200/60 &approx; 53,33 (di kanan B(50, 0)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel hasil (ribu rupiah): A(0, 0)&rarr;0; B(50, 0)&rarr;3.000; C(40, 20)&rarr;3.200 (optimum tunggal); D(0, 40)&rarr;1.600. Jadi produksi mingguan terbaik adalah 40 pasang sepatu kerja dan 20 pasang sepatu santai dengan laba maksimum Rp3.200.000. Latihan: periksa apakah kedua sudut tetangga C berada di bawah garis selidik Z = 3.200.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya tetap sewa tempat atau gaji tetap bulanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan Bab 5, Bab 6, dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan keuntungan Rp3.200 padahal satuan fungsi tujuan adalah ribu rupiah.</p>
  </details>

  <details>
  <summary><h3>D. Analisis sumber daya tersisa dan perluasan kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Menilai status aktif kedua sumber daya bengkel serta menghitung manfaat bisnis jika pemilik menambah 6 satuan bahan kulit (Taha, 2007, Bab 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memprediksi dampak perubahan satu kapasitas terhadap rencana produksi dan laba mingguan (Taha, 2007, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada C(40, 20): kulit terpakai 2(40)+20 = 100 (slack 0, aktif).</li>
    <li>Jam jahit terpakai 40+2(20) = 80 (slack 0, aktif).</li>
    <li>Simulasi penambahan kulit menjadi 106 satuan: 2x<sub>1</sub> + x<sub>2</sub> = 106 dan x<sub>1</sub> + 2x<sub>2</sub> = 80.</li>
    <li>Perhitungan nilai marginal bahan kulit per satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan kapasitas kulit 106 satuan, solusi bergeser ke (44, 18) dengan laba Z = 60(44) + 40(18) = 3.360 ribu rupiah; kenaikan laba 160 ribu rupiah untuk 6 satuan kulit atau sekitar Rp26.667 per satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan SPLDV baru, pastikan kedua koordinat tetap nonnegatif, lalu hitung selisih Z dibagi selisih kapasitas kulit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemasok menawarkan tambahan 6 satuan kulit dengan harga tambahan di bawah Rp26.667 per satuan (setelah dikurangi harga kulit normal yang sudah masuk dalam laba), maka penambahan itu menguntungkan secara finansial. Latihan: hitung dampak jika jam jahit ditambah dari 80 menjadi 86 jam sementara kulit tetap 100 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan simultan dua kapasitas sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung materi interpretasi Bab 16B dan 16C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan produksi sepatu santai ikut naik padahal penambahan kulit justru menggeser produksi dari 20 turun ke 18 pasang.</p>
  </details>

  <details>
  <summary><h3>E. Uji ketahanan rekomendasi terhadap perubahan laba</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang laba sepatu kerja agar rencana produksi (40, 20) tetap optimal tanpa perlu mengubah jadwal bengkel (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung batas atas dan batas bawah laba per pasang sebelum rekomendasi berubah (Hillier &amp; Lieberman, 2001, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertahankan laba sepatu santai c<sub>2</sub> = 40 ribu rupiah tetap.</li>
    <li>Kondisi optimum di C(40, 20): 1/2 &le; c<sub>1</sub>/40 &le; 2.</li>
    <li>Rentang tahan: 20 &le; c<sub>1</sub> &le; 80 ribu rupiah per pasang.</li>
    <li>Identifikasi titik tujuan baru bila harga sepatu kerja keluar dari rentang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama c<sub>1</sub> berada di antara Rp20.000 dan Rp80.000 (dengan c<sub>2</sub> tetap Rp40.000), rencana produksi 40 sepatu kerja dan 20 sepatu santai tetap optimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketaksamaan kemiringan garis selidik di antara kemiringan kedua kendala aktif, lalu selesaikan untuk c<sub>1</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika laba sepatu kerja melonjak menjadi Rp90.000/pasang (rasio 90/40 = 2,25 &gt; 2), rencana bergeser ke B(50, 0) dengan laba Rp4.500.000. Jika turun menjadi Rp15.000/pasang (rasio 0,375 &lt; 0,5), rencana bergeser ke D(0, 40) dengan laba Rp1.600.000. Latihan: hitung rentang c<sub>2</sub> bila c<sub>1</sub> tetap 60 ribu rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji perubahan satu koefisien laba pada satu waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi sensitivitas dari Bab 14E ke kasus puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah c<sub>1</sub> tetapi lupa bahwa pada nilai ekstrem rasio 2,0 tepat terjadi kasus banyak penyelesaian.</p>
  </details>

  <details>
  <summary><h3>F. Skenario lanjutan: batas permintaan pasar dan ringkasan eksekutif</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kendala pasar realistis untuk menutup seluruh kajian kasus Buku 16 dengan ringkasan keputusan lengkap bagi pemilik bengkel (Winston, 2004, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun laporan satu paragraf yang memadukan solusi optimum, dampak kendala pasar, dan catatan asumsi (Winston, 2004, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan batas permintaan sepatu kerja x<sub>1</sub> &le; 35 pasang per minggu.</li>
    <li>Menghitung pergeseran sudut optimum dari (40, 20) ke (35, 22,5) pada garis jahit.</li>
    <li>Menangani pembulatan praktis karena sepatu dijual per pasang utuh: (35, 22) vs (34, 23).</li>
    <li>Menyusun ringkasan eksekutif singkat tanpa jargon simbol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan kendala x<sub>1</sub> &le; 35, garis vertikal memotong garis jahit x<sub>1</sub> + 2x<sub>2</sub> = 80 di (35, 22,5) yang memberi Z kontinu = 60(35) + 40(22,5) = 3.000 ribu rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji titik bulat layak terdekat: (35, 22) memenuhi kulit 2(35)+22=92 (&le;100) dan jahit 35+44=79 (&le;80) dengan Z = 2.980 ribu rupiah. Bandingkan dengan (34, 23): kulit 91 (&le;100), jahit 80 (&le;80), Z = 60(34)+40(23) = 2.040 + 920 = 2.960 ribu rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan eksekutif: 'Jika tidak ada batas permintaan, produksi 40 pasang sepatu kerja dan 20 pasang sepatu santai per minggu untuk laba Rp3.200.000. Apabila permintaan sepatu kerja dibatasi 35 pasang, produksi bulat terbaik adalah 35 pasang sepatu kerja dan 22 pasang sepatu santai dengan laba Rp2.980.000 (sisa 8 satuan kulit dan 1 jam jahit). Catatan penting: model mengasumsikan harga jual dan ketersediaan bahan stabil sepanjang minggu.' Latihan: cek kelayakan (35, 23).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh materi Buku 16; optimasi dimensi lebih tinggi dan pemrograman bilangan bulat dibahas di buku lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh Bab 1 sampai Bab 17 menjadi satu studi kasus tuntas.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan 22,5 pasang sepatu sebagai jadwal produksi mingguan tanpa menyarankan solusi bilangan bulat layak.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2001). <em>Introduction to Operations Research</em> (ed. ke-7). McGraw-Hill. <a href="https://abdulkadir.blog.uma.ac.id/wp-content/uploads/sites/621/2020/01/Introduction-to-Operations-Research-Hillier-Lieberman.pdf">PDF</a></li>
<li>Taha, H. A. (2007). <em>Operations Research: An Introduction</em> (ed. ke-8). Pearson Prentice Hall. <a href="https://lalt.fecfau.unicamp.br/projects/wp-content/uploads/2020/livros/Pesquisa%20Operacional/Hamdy_A_Taha_2007_EN_Operations_Research_An_Introduction_8th_Ed.pdf">PDF</a></li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (ed. ke-4). Brooks/Cole (Cengage Learning).</li>
<li>Vanderbei, R. J. (2001). <em>Linear Programming: Foundations and Extensions</em> (ed. ke-2). Kluwer Academic Publishers.</li>
</ol>
