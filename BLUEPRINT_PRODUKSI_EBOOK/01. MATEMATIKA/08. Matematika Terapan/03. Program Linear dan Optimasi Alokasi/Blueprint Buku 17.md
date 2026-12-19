<h1>Blueprint Buku 17: Metode Simplex dan Variannya</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas metode Simplex tabular secara menyeluruh untuk program linear multi-variabel, mulai dari bentuk baku, tabel awal, pemilihan kolom kunci dan baris kunci, operasi baris pivot Gauss-Jordan, uji keoptimalan, pembacaan tabel akhir, peubah buatan pada minimisasi, metode Dua Fase, metode Penalti Besar (Big-M), latihan bertingkat dua dan tiga iterasi, soal cerita toko roti tiga produk, hingga kajian kasus bauran produksi mebel. Buku ini tidak membahas metode grafis dua variabel (Buku 16), teori dualitas dan analisis sensitivitas formal (Buku 18), maupun algoritma pemrograman bilangan bulat penuh.</p>

<details>
<summary><h2>Bab 1: Gagasan metode Simplex</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan alasan perlunya metode Simplex untuk mengatasi keterbatasan grafik dua variabel dan menjelaskan cara kerja perpindahan antar titik pojok secara aljabar.</p>

  <details>
  <summary><h3>A. Keterbatasan metode grafis pada banyak variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penyelesaian grafis berhenti efektif di atas dua variabel keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan alasan perlunya algoritma aljabar untuk program linear berdimensi n &gt; 2 (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Grafis dua variabel efektif pada bidang Kartesius; tiga variabel sulit digambar presisi.</li>
    <li>Masalah industri nyata memuat puluhan hingga ribuan variabel produk dan kendala.</li>
    <li>Jumlah titik pojok tumbuh sangat cepat saat jumlah variabel dan kendala bertambah.</li>
    <li>Simplex menghindari pemeriksaan semua titik pojok satu per satu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk program linear dengan n variabel keputusan dan m kendala struktural, batas maksimum kombinasi titik basis adalah C(n + m, m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah calon titik basis untuk (n = 2, m = 2) sebanyak C(4, 2) = 6 dengan (n = 5, m = 5) sebanyak C(10, 5) = 252.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model dua jenis sepatu (Buku 16), hanya ada 4 titik pojok layak. Jika pabrik memproduksi 6 jenis produk dengan 4 kendala mesin, ada paling banyak C(10, 4) = 210 titik basis untuk diuji. Latihan: hitung C(7, 3) untuk masalah 4 variabel dan 3 kendala.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada motivasi transisi dari Buku 16 ke Buku 17, belum masuk operasi baris.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung penutup Buku 16 tentang keterbatasan grafis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metode Simplex hanya berguna bila masalah tidak memiliki solusi grafis.</p>
  </details>

  <details>
  <summary><h3>B. Analogi perjalanan antar titik sudut politop</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan Simplex sebagai langkah mendaki lereng dari satu sudut daerah layak ke sudut tetangga yang memperbaiki nilai tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memvisualisasikan perpindahan antar solusi basis layak menggunakan analogi sudut poligon (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik awal umumnya adalah titik asal (0, 0, ..., 0) bila seluruh kendala berjenis &le;.</li>
    <li>Pada setiap langkah, bergerak sepanjang satu rusuk menuju titik pojok tetangga.</li>
    <li>Nilai fungsi tujuan Z tidak pernah memburuk (monoton naik untuk maksimisasi).</li>
    <li>Berhenti begitu tidak ada rusuk tetangga yang meningkatkan nilai Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua titik pojok disebut bertetangga (adjacent) apabila keduanya berbagi tepat m - 1 kendala aktif yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keoptimalan lokal di titik sudut saat ini: jika seluruh sudut tetangga memberi Z &le; Z<sub>saat ini</sub> (untuk maks), sifat kecembungan menjamin titik tersebut optimum global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh klasik Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan x<sub>1</sub> &le; 4, 2x<sub>2</sub> &le; 12, dan 3x<sub>1</sub> + 2x<sub>2</sub> &le; 18: Simplex mulai di (0, 0) dengan Z = 0, pindah ke (0, 6) dengan Z = 30, lalu berakhir di (2, 6) dengan Z = 36. Latihan: telusuri jalur tetangga jika dari (0, 0) memilih naik ke arah x<sub>1</sub> dulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas kasus khusus degenerasi saat langkah tidak mengubah nilai Z.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan intuisi titik pojok Buku 16 dengan iterasi tabel di Bab 4 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Simplex melompat langsung melintasi bagian tengah daerah layak.</p>
  </details>

  <details>
  <summary><h3>C. Peran kecembungan dalam menjamin optimum global</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa sifat cembung daerah layak membuat uji lokal Simplex berlaku secara global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan mengapa Simplex tidak terjebak di optimum lokal semu (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah layak program linear merupakan irisan setengah ruang sehingga selalu cembung.</li>
    <li>Fungsi tujuan linier tidak memiliki lembah atau puncak lokal palsu.</li>
    <li>Setiap sudut yang lebih baik atau sama dari semua tetangganya adalah optimum global.</li>
    <li>Perbedaan mendasar dengan optimasi nonlinier umum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan S disebut cembung apabila untuk setiap x, y &isin; S dan &lambda; &isin; [0, 1], titik kombinasi cembung &lambda;x + (1 - &lambda;)y juga berada di dalam S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena fungsi Z linier, perbaikan di sepanjang satu rusuk membuktikan ketiadaan puncak terpisah di luar jangkauan tetangga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, di titik (2, 6) dengan Z = 36, dua titik tetangganya adalah (0, 6) dengan Z = 30 dan (4, 3) dengan Z = 27. Karena 36 &gt; 30 dan 36 &gt; 27, titik (2, 6) dijamin optimum global. Latihan: periksa apakah titik (2, 3) berada pada segmen antara (2, 6) dan (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat pembuktian topologi polihedron lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teori uji keoptimalan di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap algoritma berhenti terlalu cepat apabila belum memeriksa seluruh sudut poligon.</p>
  </details>

  <details>
  <summary><h3>D. Gambaran besar siklus iterasi Simplex</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta empat tahap utama dalam satu putaran metode Simplex sebelum mempelajari rincian tiap tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengurutkan keempat langkah pokok algoritma Simplex secara runtut (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisialisasi: ubah model ke bentuk baku dan susun tabel awal.</li>
    <li>Uji keoptimalan: cek apakah baris Z masih memiliki indikator perbaikan.</li>
    <li>Pemilihan pivot: tentukan kolom kunci (variabel masuk) dan baris kunci (variabel keluar).</li>
    <li>Pembaruan tabel: lakukan operasi baris elementer Gauss-Jordan lalu ulangi uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Simplex terdiri dari: Bentuk Baku &rarr; Tabel Awal &rarr; Uji Optimalitas &rarr; (Jika belum optimal) Kolom Kunci &rarr; Baris Kunci &rarr; Pivot &rarr; Uji Ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap iterasi dengan nomor k = 0, 1, 2, ... serta catat himpunan variabel basis dan nilai Z pada akhir setiap iterasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model dua jenis sepatu (Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>, 2x<sub>1</sub> + x<sub>2</sub> &le; 100, x<sub>1</sub> + 2x<sub>2</sub> &le; 80), siklus k = 0 dimulai dengan basis (s<sub>1</sub>, s<sub>2</sub>) dan Z = 0, siklus k = 1 menghasilkan basis (x<sub>1</sub>, s<sub>2</sub>) dan Z = 3.000, dan siklus k = 2 berhenti di basis (x<sub>1</sub>, x<sub>2</sub>) dengan Z = 3.200. Latihan: gambar diagram alur empat kotak untuk siklus Simplex.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan variasi peubah buatan yang baru dibahas mulai Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan untuk Bab 2 sampai Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio baris kunci sebelum memastikan tabel belum optimal.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan posisi metode Simplex dengan materi Buku 16 dan 18</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 17 agar tidak tumpang tindih dengan grafis (Buku 16) maupun dualitas (Buku 18).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan tujuan utama Buku 17 dari buku sebelum dan sesudahnya (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 16 berfokus pada metode grafis untuk 2 variabel.</li>
    <li>Buku 17 berfokus pada algoritma tabel Simplex, dua fase, dan penalti besar.</li>
    <li>Buku 18 berfokus pada model dual, harga bayangan, dan analisis sensitivitas.</li>
    <li>Nilai sisa dan nilai pada baris Z akhir akan menjadi pintu masuk ke Buku 18.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Simplex primal menghasilkan solusi optimum (x*, Z*) sekaligus informasi koefisien akhir baris Z yang kelak ditafsirkan secara ekonomi pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pemisahan peran tiap buku saat mengerjakan kasus: susun model (Buku 15), gambar jika n = 2 (Buku 16), hitung dengan Simplex (Buku 17), analisis kepekaan (Buku 18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah model memiliki 3 produk meja, kursi, dan rak, metode grafis tidak praktis sehingga langsung diselesaikan dengan metode Simplex (Bab 16 Buku 17). Latihan: sebutkan satu keluaran tabel akhir Simplex yang nanti dipakai di Buku 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan pembuktian teorema dualitas maupun analisis sensitivitas lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan tetap rapi di seluruh rumpun Program Linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan perhitungan iterasi pivot dengan analisis rentang perubahan harga jual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini membakukan proses perubahan model program linear umum menjadi sistem persamaan linier berruas kanan nonnegatif agar siap dimasukkan ke dalam tabel awal Simplex.</p>

  <details>
  <summary><h3>A. Ciri-ciri bentuk baku (standard form) program linear</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat wajib sebuah model program linear sebelum disusun menjadi tabel Simplex.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengidentifikasi keempat syarat bentuk baku dengan tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh kendala berupa persamaan (=), bukan pertidaksamaan (&le; atau &ge;).</li>
    <li>Seluruh nilai ruas kanan (b<sub>i</sub>) bernilai nonnegatif (b<sub>i</sub> &ge; 0).</li>
    <li>Seluruh variabel keputusan maupun tambahan memenuhi syarat nonnegativitas (&ge; 0).</li>
    <li>Fungsi tujuan dinyatakan dalam bentuk baku (maksimisasi atau minimisasi yang jelas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku maksimisasi: Maks Z = c<sup>T</sup>x dengan kendala Ax = b, b &ge; 0, dan x &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keempat syarat secara berurutan: arah tujuan, tanda tiap kendala, tanda tiap ruas kanan b<sub>i</sub>, dan nonnegativitas semua variabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan x<sub>1</sub> &le; 4 belum berbentuk baku karena kendala masih bertanda &le;. Bentuk bakunya menambahkan s<sub>1</sub> &ge; 0 menjadi x<sub>1</sub> + s<sub>1</sub> = 4. Latihan: periksa syarat mana yang dilanggar oleh kendala 2x<sub>1</sub> - x<sub>2</sub> = -6.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konversi untuk metode tabel Simplex dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung bagi penyusunan tabel awal di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ruas kanan b<sub>i</sub> bernilai negatif saat memindahkan kendala ke tabel.</p>
  </details>

  <details>
  <summary><h3>B. Variabel kelonggaran (slack) untuk kendala &le;</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pertidaksamaan kapasitas (&le;) menjadi persamaan dengan menambahkan variabel slack nonnegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menambahkan variabel slack beserta koefisien nol pada fungsi tujuan (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik slack: sisa sumber daya yang tidak terpakai.</li>
    <li>Penambahan +s<sub>i</sub> pada ruas kiri kendala i.</li>
    <li>Koefisien s<sub>i</sub> pada fungsi tujuan adalah 0.</li>
    <li>Variabel slack selalu memenuhi s<sub>i</sub> &ge; 0 dan ikut membentuk basis awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala a<sub>i1</sub>x<sub>1</sub> + ... + a<sub>in</sub>x<sub>n</sub> &le; b<sub>i</sub> diubah menjadi a<sub>i1</sub>x<sub>1</sub> + ... + a<sub>in</sub>x<sub>n</sub> + s<sub>i</sub> = b<sub>i</sub> dengan s<sub>i</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan indeks unik s<sub>1</sub>, s<sub>2</sub>, ..., s<sub>m</sub> untuk setiap kendala &le; berbeda agar tidak saling tertukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem x<sub>1</sub> &le; 4, 2x<sub>2</sub> &le; 12, dan 3x<sub>1</sub> + 2x<sub>2</sub> &le; 18, tambahkan tiga variabel slack sehingga menjadi x<sub>1</sub> + s<sub>1</sub> = 4, 2x<sub>2</sub> + s<sub>2</sub> = 12, dan 3x<sub>1</sub> + 2x<sub>2</sub> + s<sub>3</sub> = 18. Fungsi tujuan menjadi Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> + 0s<sub>1</sub> + 0s<sub>2</sub> + 0s<sub>3</sub>. Latihan: ubah kendala 2x<sub>1</sub> + x<sub>2</sub> &le; 100 dan x<sub>1</sub> + 2x<sub>2</sub> &le; 80 ke bentuk baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup variabel surplus atau buatan (dibahas di subbab berikutnya dan Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kolom identitas tabel awal di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nama variabel s yang sama pada dua kendala berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Variabel kelebihan (surplus) untuk kendala &ge;</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pertidaksamaan kebutuhan minimum (&ge;) menjadi persamaan dengan mengurangkan variabel surplus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menambahkan variabel surplus bertanda negatif beserta alasannya (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti fisik surplus: kelebihan capaian di atas batas minimum yang disyaratkan.</li>
    <li>Pengurangan -e<sub>i</sub> (atau -s<sub>i</sub>) pada ruas kiri kendala i.</li>
    <li>Koefisien surplus di fungsi tujuan bernilai 0.</li>
    <li>Alasan mengapa -e<sub>i</sub> tidak dapat langsung menjadi variabel basis awal positif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala &sum; a<sub>ij</sub>x<sub>j</sub> &ge; b<sub>i</sub> diubah menjadi &sum; a<sub>ij</sub>x<sub>j</sub> - e<sub>i</sub> = b<sub>i</sub> dengan e<sub>i</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah mengurangkan e<sub>i</sub>, catat apakah b<sub>i</sub> &gt; 0; bila ya, menetapkan x = 0 memberi -e<sub>i</sub> = b<sub>i</sub> (negatif, tidak layak) sehingga kelak perlu peubah buatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kendala produksi minimum 2x<sub>1</sub> + 3x<sub>2</sub> &ge; 30 diubah menjadi 2x<sub>1</sub> + 3x<sub>2</sub> - e<sub>1</sub> = 30 dengan e<sub>1</sub> &ge; 0. Jika x<sub>1</sub> = 10 dan x<sub>2</sub> = 5, maka 20 + 15 - e<sub>1</sub> = 30 memberi e<sub>1</sub> = 5 (kelebihan 5 unit). Latihan: ubah kendala x<sub>1</sub> + 4x<sub>2</sub> &ge; 24 menjadi persamaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penambahan peubah buatan untuk memulai basis dibahas lengkap di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju Bab 10 sampai Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan +e<sub>i</sub> alih-alih mengurangkan -e<sub>i</sub> pada kendala &ge;.</p>
  </details>

  <details>
  <summary><h3>D. Menangani ruas kanan negatif dan kendala persamaan (=)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengalikan kendala berruas kanan negatif dengan -1 dan memperlakukan kendala persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memastikan seluruh b<sub>i</sub> &ge; 0 sebelum memasukkan model ke tabel (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pengalian -1: balik seluruh tanda koefisien dan balik arah pertidaksamaan.</li>
    <li>Kendala &le; dengan b<sub>i</sub> negatif berubah menjadi &ge; dengan b<sub>i</sub> positif.</li>
    <li>Kendala persamaan (=) tidak memerlukan variabel slack maupun surplus.</li>
    <li>Dampak terhadap kebutuhan peubah buatan pada tahap inisialisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika b<sub>i</sub> &lt; 0 pada kendala &sum; a<sub>ij</sub>x<sub>j</sub> &le; b<sub>i</sub>, kalikan kedua ruas dengan -1 menjadi &sum; (-a<sub>ij</sub>)x<sub>j</sub> &ge; -b<sub>i</sub> dengan -b<sub>i</sub> &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda setiap ruas kanan satu per satu; ubah yang negatif terlebih dahulu sebelum menambahkan variabel slack atau surplus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kendala -x<sub>1</sub> + 2x<sub>2</sub> &le; -6 dikalikan -1 menjadi x<sub>1</sub> - 2x<sub>2</sub> &ge; 6, lalu diberi surplus menjadi x<sub>1</sub> - 2x<sub>2</sub> - e<sub>1</sub> = 6. Latihan: ubah kendala -3x<sub>1</sub> - x<sub>2</sub> &ge; -12 ke bentuk baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas penyisipan variabel buatan untuk kendala persamaan (=).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan transformasi berbagai variasi model dari Buku 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan ruas kanan dengan -1 tetapi lupa membalik tanda pertidaksamaan &le; menjadi &ge;.</p>
  </details>

  <details>
  <summary><h3>E. Menulis ulang fungsi tujuan ke bentuk persamaan Z</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi fungsi tujuan menjadi persamaan linier implisit agar dapat diletakkan sebagai baris Z di tabel awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memindahkan seluruh variabel keputusan ke ruas kiri baris Z secara tepat (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk maksimisasi: Maks Z = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> menjadi Z - c<sub>1</sub>x<sub>1</sub> - c<sub>2</sub>x<sub>2</sub> = 0.</li>
    <li>Konversi minimisasi ke maksimisasi: Min Z ekuivalen dengan Maks W = -Z.</li>
    <li>Penandaan koefisien 0 bagi seluruh variabel slack dan surplus pada baris Z.</li>
    <li>Alasan mengapa tanda koefisien menjadi negatif pada baris Z awal maksimisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari Z = c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> + ... + c<sub>n</sub>x<sub>n</sub> diperoleh persamaan baris Z: Z - c<sub>1</sub>x<sub>1</sub> - c<sub>2</sub>x<sub>2</sub> - ... - c<sub>n</sub>x<sub>n</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan seluruh suku variabel ke ruas kiri sehingga tanda positif menjadi negatif dan ruas kanan bernilai 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris Z berbentuk Z - 3x<sub>1</sub> - 5x<sub>2</sub> + 0s<sub>1</sub> + 0s<sub>2</sub> + 0s<sub>3</sub> = 0. Untuk Min Z = 4x<sub>1</sub> + 7x<sub>2</sub>, jika diubah ke maksimisasi menjadi Maks W = -4x<sub>1</sub> - 7x<sub>2</sub>, sehingga baris W berbentuk W + 4x<sub>1</sub> + 7x<sub>2</sub> = 0. Latihan: tulis persamaan baris Z untuk Maks Z = 400x<sub>1</sub> + 300x<sub>2</sub> + 250x<sub>3</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi baris Z - cx = 0 (Hillier &amp; Lieberman).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung tata letak tabel awal Simplex di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti tanda saat memindahkan suku c<sub>j</sub>x<sub>j</sub> dari ruas kanan ke ruas kiri persamaan Z.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Tabel awal Simplex</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tata letak standar tabel awal Simplex dari bentuk baku berbatas &le; beserta identifikasi solusi basis layak awal.</p>

  <details>
  <summary><h3>A. Struktur kolom dan baris tabel Simplex</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan susunan baku kolom variabel basis, koefisien variabel, dan kolom ruas kanan (RHS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu merancang kerangka tabel awal Simplex secara rapi dan konsisten (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom paling kiri mencatat nama Variabel Basis (VB) pada setiap baris kendala.</li>
    <li>Kolom tengah memuat koefisien semua variabel keputusan (x<sub>j</sub>) dan slack (s<sub>i</sub>).</li>
    <li>Kolom paling kanan memuat nilai Ruas Kanan (RHS) atau nilai solusi variabel basis.</li>
    <li>Baris paling bawah (atau paling atas) memuat koefisien persamaan baris Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m kendala &le; dan n variabel keputusan, tabel awal memiliki m + 1 baris (m kendala + 1 baris Z) dan kolom untuk VB, x<sub>1</sub>..x<sub>n</sub>, s<sub>1</sub>..s<sub>m</sub>, serta RHS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kepala kolom berurutan VB | x<sub>1</sub> | ... | x<sub>n</sub> | s<sub>1</sub> | ... | s<sub>m</sub> | RHS, lalu salin seluruh koefisien dari bentuk baku Bab 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan x<sub>1</sub> + s<sub>1</sub> = 4, 2x<sub>2</sub> + s<sub>2</sub> = 12, 3x<sub>1</sub> + 2x<sub>2</sub> + s<sub>3</sub> = 18: baris Z berisi [-3, -5, 0, 0, 0 | 0], baris s<sub>1</sub> berisi [1, 0, 1, 0, 0 | 4], baris s<sub>2</sub> berisi [0, 2, 0, 1, 0 | 12], baris s<sub>3</sub> berisi [3, 2, 0, 0, 1 | 18]. Latihan: susun tabel awal untuk model sepatu (Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>).</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas tata letak konvensi Z di baris bawah dengan RHS positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi templat tetap bagi seluruh iterasi Bab 4 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser posisi kolom saat menyalin koefisien nol sehingga angka masuk ke variabel yang salah.</p>
  </details>

  <details>
  <summary><h3>B. Membaca matriks identitas pada kolom variabel basis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ciri khas kolom variabel basis yang selalu membentuk matriks identitas I<sub>m</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali variabel basis awal langsung dari pola angka 1 dan 0 pada kolomnya (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap variabel basis memiliki tepat satu angka 1 pada barisnya dan 0 di baris lain.</li>
    <li>Pada baris Z, seluruh variabel basis wajib memiliki koefisien 0.</li>
    <li>Pada tabel awal kendala &le;, variabel slack s<sub>1</sub>..s<sub>m</sub> membentuk matriks identitas.</li>
    <li>Pemeriksaan matriks identitas menjadi alat audit setelah setiap iterasi pivot.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom variabel basis ke-i adalah vektor satuan e<sub>i</sub> (bernilai 1 di baris i dan 0 di semua baris lain termasuk baris Z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap kolom VB satu per satu: jika bukan vektor satuan dengan satu angka 1 dan sisanya 0, ada kesalahan pembaruan tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel awal contoh Bab 3A, kolom s<sub>1</sub> = [1, 0, 0, 0]<sup>T</sup>, s<sub>2</sub> = [0, 1, 0, 0]<sup>T</sup>, dan s<sub>3</sub> = [0, 0, 1, 0]<sup>T</sup>. Ketiganya membentuk matriks identitas I<sub>3</sub> sehingga VB awalnya adalah (s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub>). Latihan: sebutkan VB dari suatu tabel bila x<sub>1</sub>, s<sub>2</sub>, dan x<sub>3</sub> membentuk vektor satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk kanonik standar dengan b<sub>i</sub> &ge; 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembacaan hasil akhir pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan variabel nonbasis sebagai variabel basis pada kolom VB.</p>
  </details>

  <details>
  <summary><h3>C. Menetapkan solusi basis layak awal di titik asal</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tabel awal menjadi titik sudut awal x = 0 dengan seluruh slack bernilai sebesar ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca nilai variabel basis, variabel nonbasis, dan nilai Z dari tabel awal (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh variabel nonbasis ditetapkan bernilai 0.</li>
    <li>Nilai setiap variabel basis sama dengan angka RHS pada barisnya masing-masing.</li>
    <li>Pada tabel awal semua-&le;, solusi awalnya x<sub>1</sub> = ... = x<sub>n</sub> = 0 dan s<sub>i</sub> = b<sub>i</sub>.</li>
    <li>Syarat layak awal: seluruh nilai RHS &ge; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi basis layak awal: x<sub>B</sub> = b &ge; 0, x<sub>N</sub> = 0, sehingga Z = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup seluruh kolom nonbasis (nilainya 0), lalu baca langsung pasangan nama di kolom VB dengan angka di kolom RHS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari tabel awal Bab 3A terbaca x<sub>1</sub> = 0, x<sub>2</sub> = 0, s<sub>1</sub> = 4, s<sub>2</sub> = 12, s<sub>3</sub> = 18, dan Z = 0. Secara geometris ini adalah titik asal (0, 0) dengan seluruh kapasitas masih tersisa penuh. Latihan: baca solusi basis layak awal model sepatu (2x<sub>1</sub> + x<sub>2</sub> &le; 100, x<sub>1</sub> + 2x<sub>2</sub> &le; 80).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup inisialisasi bila ada kendala &ge; atau = (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Mewakili titik awal sebelum memulai iterasi di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan nilai nol bagi variabel nonbasis saat menuliskan solusi lengkap.</p>
  </details>

  <details>
  <summary><h3>D. Menambahkan kolom rasio dan penanda iterasi</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan kolom bantu Rasio di sebelah kanan RHS agar perhitungan baris kunci rapi dan tidak menimpa data tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menata lembar kerja iterasi agar mudah diaudit ulang (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom Rasio diisi hanya bila tabel belum optimal dan kolom kunci telah dipilih.</li>
    <li>Label Iterasi k = 0, 1, 2, ... ditulis jelas di atas setiap tabel.</li>
    <li>Pencatatan singkat operasi baris di samping kanan tiap baris tabel berikutnya.</li>
    <li>Menandai elemen pivot dengan kotak atau cetak tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio baris i adalah RHS<sub>i</sub> / a<sub>ik</sub> untuk setiap baris kendala dengan elemen kolom kunci a<sub>ik</sub> &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan mengisi kolom Rasio pada baris Z atau pada baris dengan a<sub>ik</sub> &le; 0; tulis tanda '-' agar tidak keliru memilih baris kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi k = 0 untuk Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan kolom kunci x<sub>2</sub> ([0, 2, 2]<sup>T</sup>), rasio baris s<sub>1</sub> adalah '-', baris s<sub>2</sub> adalah 12/2 = 6, dan baris s<sub>3</sub> adalah 18/2 = 9. Latihan: hitung kolom Rasio bila kolom kunci diganti menjadi x<sub>1</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada disiplin tata letak perhitungan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah pengerjaan Bab 5 dan Bab 6 tanpa salah salin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio untuk baris Z atau membagi dengan angka negatif.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keabsahan tabel awal sebelum iterasi pertama</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa cepat agar kesalahan salin dari bentuk baku tidak merusak seluruh iterasi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengaudit tabel awal dalam satu menit sebelum memilih kolom kunci (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan seluruh RHS baris kendala bernilai nonnegatif (&ge; 0).</li>
    <li>Pastikan tanda koefisien baris Z sudah dibalik (negatif untuk laba positif pada maksimisasi).</li>
    <li>Pastikan jumlah variabel di VB sama dengan jumlah kendala struktural (m).</li>
    <li>Pastikan tiap kendala asli tetap ekuivalen saat baris tabel dibaca ulang sebagai persamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel awal valid jika memenuhi: (1) RHS &ge; 0, (2) I<sub>m</sub> ada pada VB, (3) koefisien VB di baris Z adalah 0, dan (4) persamaan cocok dengan model asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang satu baris acak dari tabel sebagai persamaan penuh dan bandingkan koefisien demi koefisien terhadap soal asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika baris s<sub>3</sub> terbaca [3, 2, 0, 0, 1 | 18], tulis ulang menjadi 3x<sub>1</sub> + 2x<sub>2</sub> + s<sub>3</sub> = 18 dan cocokkan dengan kendala 3x<sub>1</sub> + 2x<sub>2</sub> &le; 18. Latihan: temukan kesalahan bila baris Z untuk Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub> tertulis [+60, +40, 0, 0 | 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tabel awal tanpa peubah buatan.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan dasar yang dirangkum lebih jauh di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan pivot pertama tanpa mengecek tanda koefisien baris Z dan RHS.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Memilih kolom kunci</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan aturan pemilihan variabel masuk (kolom kunci) pada masalah maksimisasi maupun minimisasi serta cara menangani kondisi seri.</p>

  <details>
  <summary><h3>A. Aturan koefisien paling negatif pada baris Z maksimisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa variabel dengan koefisien paling negatif di baris Z dipilih sebagai variabel masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan kolom kunci pada masalah maksimisasi secara tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada baris Z - cx = 0, koefisien negatif berarti menaikkan variabel itu akan menaikkan Z.</li>
    <li>Makin negatif angkanya, makin besar kenaikan Z per satu unit variabel masuk (aturan Dantzig).</li>
    <li>Hanya kolom nonbasis yang dapat menjadi kandidat kolom kunci.</li>
    <li>Jika tidak ada lagi angka negatif di baris Z, tabel sudah optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom kunci k pada maksimisasi dipilih memenuhi z<sub>k</sub> = min{z<sub>j</sub> : z<sub>j</sub> &lt; 0}, dengan z<sub>j</sub> adalah koefisien variabel ke-j pada baris Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai seluruh koefisien baris Z (kecuali kolom RHS), pilih nilai negatif paling kecil (nilai mutlak terbesar), lalu tandai kolom tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel awal Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris Z berisi [-3, -5, 0, 0, 0 | 0]. Nilai paling negatif adalah -5 pada kolom x<sub>2</sub>, sehingga x<sub>2</sub> menjadi variabel masuk. Pada model sepatu dengan baris Z [-60, -40, 0, 0 | 0], kolom kunci adalah x<sub>1</sub> (-60). Latihan: tentukan kolom kunci untuk baris Z [-400, -300, -250, 0, 0, 0 | 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aturan Dantzig standar untuk buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengawali langkah pertama setiap iterasi setelah tabel awal Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih koefisien positif terbesar pada baris Z - cx = 0 atau mengikutsertakan kolom RHS saat memindai.</p>
  </details>

  <details>
  <summary><h3>B. Aturan pemilihan kolom kunci pada konversi minimisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memilih kolom kunci bila masalah asli adalah minimisasi biaya (Taha, 2007, Bab 3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memilih kolom kunci dengan benar pada kedua konvensi: konversi Maks W = -Z maupun baris Z minimisasi langsung (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode aman: ubah Min Z menjadi Maks W = -Z lalu pakai aturan paling negatif.</li>
    <li>Konvensi langsung Min Z: pilih koefisien paling positif di baris Z.</li>
    <li>Hindari mencampur kedua konvensi dalam satu pengerjaan soal.</li>
    <li>Pastikan tanda nilai optimum akhir dikembalikan ke Z = -W bila memakai konversi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Maks W = -Z, pilih min{w<sub>j</sub> &lt; 0}; secara ekuivalen pada baris Z langsung untuk Min Z, pilih max{z<sub>j</sub> &gt; 0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis label 'MAKS Z' atau 'MAKS W = -Z' tepat di kiri baris tujuan agar arah aturan tidak tertukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Min Z = 4x<sub>1</sub> + 7x<sub>2</sub>, ubah menjadi Maks W = -4x<sub>1</sub> - 7x<sub>2</sub> sehingga baris W adalah [4, 7, ... | 0] (tidak ada negatif bila sudah semua &le;). Jika pada suatu iterasi muncul baris W [-2, 3, ...], kolom kunci adalah x<sub>1</sub> (-2). Latihan: konversi Min Z = 5x<sub>1</sub> + 3x<sub>2</sub> - 2x<sub>3</sub> ke Maks W.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan minimisasi berkendala &ge; dilakukan penuh di Bab 10 sampai Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan tertukar aturan maks/min di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan paling negatif pada baris Z minimisasi langsung sehingga iterasi menjauhi optimum.</p>
  </details>

  <details>
  <summary><h3>C. Makna laju perbaikan Z per unit variabel masuk</h3></summary>
  <p><strong>Catatan:</strong> Mengartikan angka negatif di baris Z sebagai keuntungan marginal sementara untuk setiap kenaikan satu unit variabel nonbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memprediksi kenaikan nilai Z sebelum pivot benar-benar selesai (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien -5 di baris Z berarti setiap +1 unit x<sub>2</sub> menaikkan Z sebesar 5.</li>
    <li>Jika baris kunci membatasi x<sub>2</sub> naik sebanyak &theta;, maka Z naik tepat 5&theta;.</li>
    <li>Hubungan langsung: Z<sub>baru</sub> = Z<sub>lama</sub> + (-z<sub>k</sub>)&theta;.</li>
    <li>Pemeriksaan ini ampuh untuk mengaudit hasil perhitungan baris Z setelah pivot.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila variabel masuk x<sub>k</sub> naik dari 0 menjadi &theta; &ge; 0, maka perubahan nilai tujuan adalah &Delta;Z = |z<sub>k</sub>| &middot; &theta;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan nilai mutlak koefisien baris Z kolom kunci dengan rasio minimum terpilih; jumlahkan ke Z<sub>lama</sub> untuk mengecek Z<sub>baru</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 1 contoh Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, z<sub>2</sub> = -5 dan &theta; = 6 (dari 12/2). Maka Z<sub>baru</sub> = 0 + 5(6) = 30, persis cocok dengan hasil tabel! Pada model sepatu, z<sub>1</sub> = -60 dan &theta; = 50 memberi Z<sub>baru</sub> = 0 + 60(50) = 3.000. Latihan: prediksi kenaikan Z pada iterasi 2 model sepatu (z<sub>2</sub> = -10, &theta; = 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada setiap iterasi maksimisasi tanpa peubah buatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi cepat pada operasi baris pivot Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan Z selalu naik meskipun rasio minimum &theta; bernilai 0 (degenerasi).</p>
  </details>

  <details>
  <summary><h3>D. Menangani kondisi seri pada koefisien baris Z</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kebebasan memilih salah satu kolom ketika dua variabel memiliki nilai paling negatif yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memecah seri kolom kunci secara konsisten tanpa merusak keoptimalan hasil akhir (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Secara teori, memilih salah satu dari kolom seri tetap menuju optimum yang sama.</li>
    <li>Aturan praktis pemecah seri: pilih variabel berindeks paling kecil (misalnya x<sub>1</sub> sebelum x<sub>2</sub>).</li>
    <li>Jumlah iterasi menuju optimum dapat sedikit berbeda tergantung pilihan.</li>
    <li>Catat alasan pilihan agar pembaca mudah mengikuti langkah kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat beberapa indeks j dengan z<sub>j</sub> = min{z<sub>t</sub> &lt; 0}, gunakan aturan Bland (indeks terkecil) untuk mencegah ketidakpastian langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari seluruh kandidat seri, lalu pilih kolom paling kiri (indeks terkecil) dan catat 'seri, pilih indeks terkecil'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika baris Z berisi [-4, -4, -2, 0, 0 | 0], baik x<sub>1</sub> maupun x<sub>2</sub> sah sebagai kolom kunci. Dengan aturan indeks terkecil, pilih x<sub>1</sub>. Latihan: tentukan pilihan pemecah seri untuk baris Z [-10, -25, -25, 0, 0 | 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan anti-siklus Bland secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketelitian siswa saat menghadapi soal latihan Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap adanya dua nilai negatif sama berarti soal memiliki banyak penyelesaian (banyak solusi baru dinilai di tabel akhir).</p>
  </details>

  <details>
  <summary><h3>E. Mengapa kolom slack bisa masuk kembali ke basis</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan anggapan keliru bahwa hanya variabel keputusan x<sub>j</sub> yang boleh dipilih sebagai kolom kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali situasi ketika koefisien variabel slack di baris Z berubah menjadi negatif (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada iterasi awal, koefisien slack di baris Z bernilai 0.</li>
    <li>Setelah beberapa kali pivot, koefisien slack di baris Z dapat menjadi negatif.</li>
    <li>Jika slack menjadi paling negatif, slack wajib masuk kembali ke basis.</li>
    <li>Makna geometris: meninggalkan kendala aktif untuk memperbaiki nilai Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pemilihan kolom kunci berlaku seragam atas seluruh kolom variabel nonbasis, baik variabel keputusan (x<sub>j</sub>) maupun variabel slack/surplus (s<sub>i</sub>, e<sub>i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai seluruh kolom antara VB dan RHS tanpa melewati kolom slack.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi lanjut suatu model tiga kendala, jika baris Z menunjukkan koefisien s<sub>1</sub> = -2 sementara x<sub>1</sub> = 0 dan x<sub>2</sub> = 3, maka s<sub>1</sub> masuk kembali ke basis dan kendala pertama menjadi tidak aktif (longgar). Latihan: jelaskan arti fisik jika variabel slack kembali bernilai positif di basis.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi algoritma; implikasi ekonomis dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan menghadapi latihan tiga iterasi di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memindai kolom x<sub>1</sub>..x<sub>n</sub> sehingga berhenti sebelum mencapai optimum sejati.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Memilih baris kunci</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan uji rasio minimum untuk menentukan variabel keluar (baris kunci) agar solusi basis tetap layak (nonnegatif) pada setiap iterasi.</p>

  <details>
  <summary><h3>A. Uji rasio minimum untuk menjaga kelayakan RHS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rasio terkecil RHS/a<sub>ik</sub> dengan a<sub>ik</sub> &gt; 0 menjamin seluruh variabel basis tetap &ge; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung rasio setiap baris kendala dan memilih baris kunci secara tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan variabel masuk x<sub>k</sub> menurunkan nilai variabel basis i sebesar a<sub>ik</sub>x<sub>k</sub>.</li>
    <li>Baris i tetap nonnegatif selama b<sub>i</sub> - a<sub>ik</sub>x<sub>k</sub> &ge; 0, yaitu x<sub>k</sub> &le; b<sub>i</sub> / a<sub>ik</sub>.</li>
    <li>Nilai x<sub>k</sub> maksimum yang tetap memenuhi semua kendala adalah rasio positif terkecil.</li>
    <li>Variabel basis pada baris pemenang turun menjadi 0 dan keluar dari basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris kunci r memenuhi RHS<sub>r</sub> / a<sub>rk</sub> = min{RHS<sub>i</sub> / a<sub>ik</sub> : a<sub>ik</sub> &gt; 0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap baris kendala i: jika a<sub>ik</sub> &gt; 0 hitung RHS<sub>i</sub> / a<sub>ik</sub>; jika a<sub>ik</sub> &le; 0 tulis '-'; pilih baris dengan rasio terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> dengan kolom kunci x<sub>2</sub>: baris s<sub>1</sub> (a=0) ditulis '-', baris s<sub>2</sub> (a=2, RHS=12) memberi rasio 6, dan baris s<sub>3</sub> (a=2, RHS=18) memberi rasio 9. Nilai minimum adalah 6, sehingga s<sub>2</sub> keluar. Latihan: hitung uji rasio untuk model sepatu dengan kolom kunci x<sub>1</sub> (baris s<sub>1</sub>: a=2, RHS=100; baris s<sub>2</sub>: a=1, RHS=80).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji rasio standar pada tabel ber-RHS nonnegatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung pemilihan kolom kunci dari Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih baris dengan rasio terbesar sehingga muncul nilai RHS negatif pada iterasi berikutnya.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa penyebut nol dan negatif selalu diabaikan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kebingungan saat sebuah baris pada kolom kunci berisi angka 0 atau bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan secara aljabar mengapa baris berpenyebut &le; 0 tidak membatasi kenaikan x<sub>k</sub> (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a<sub>ik</sub> = 0, menaikkan x<sub>k</sub> tidak mengubah nilai variabel basis baris i.</li>
    <li>Jika a<sub>ik</sub> &lt; 0, menaikkan x<sub>k</sub> justru menambah nilai variabel basis baris i.</li>
    <li>Karena itu tidak ada risiko variabel basis baris i menjadi negatif.</li>
    <li>Mengikutsertakan rasio negatif akan merusak algoritma dan menghasilkan solusi tak layak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan x<sub>Bi</sub> + a<sub>ik</sub>x<sub>k</sub> = b<sub>i</sub>, jika a<sub>ik</sub> &le; 0 maka untuk setiap x<sub>k</sub> &ge; 0 berlaku x<sub>Bi</sub> = b<sub>i</sub> - a<sub>ik</sub>x<sub>k</sub> &ge; b<sub>i</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda silang atau '-' di kolom Rasio segera setelah melihat angka 0 atau tanda minus pada kolom kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 1 contoh Bab 17 EX 3 (basis x<sub>3</sub>, s<sub>2</sub>), kolom kunci x<sub>2</sub> memiliki a<sub>12</sub> = 1/3 (&gt;0) dan a<sub>22</sub> = 1 (&gt;0). Jika pada suatu baris lain terdapat a<sub>32</sub> = -2 dengan RHS = 4, rasio -2 wajib diabaikan karena x<sub>B3</sub> = 4 + 2x<sub>2</sub> justru makin besar saat x<sub>2</sub> naik. Latihan: sebutkan baris mana saja yang valid untuk uji rasio jika kolom kunci adalah [0, -3, 2, 1]<sup>T</sup> dengan RHS [5, 6, 8, 5]<sup>T</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus seluruh baris berpenyebut &le; 0 secara mendalam (dibahas singkat di subbab D).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah satu kesalahan paling sering yang dirangkum di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rasio negatif seperti -2 sebagai 'angka terkecil' dalam uji rasio.</p>
  </details>

  <details>
  <summary><h3>C. Menangani rasio nol dan seri (degenerasi)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi ketika terdapat dua baris memiliki rasio minimum sama atau salah satu rasio bernilai 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali gejala degenerasi dan memecah seri baris kunci dengan konsisten (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio 0 muncul ketika RHS<sub>i</sub> = 0 dan a<sub>ik</sub> &gt; 0 (solusi basis terdegenerasi).</li>
    <li>Pada rasio 0, nilai Z tidak naik pada iterasi itu, hanya basis yang berganti.</li>
    <li>Seri rasio minimum berarti ada dua variabel basis sekaligus turun ke 0 (RHS iterasi berikutnya memuat 0).</li>
    <li>Aturan praktis pemecah seri: pilih baris dengan indeks paling atas (atau variabel berindeks terkecil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu iterasi disebut terdegenerasi (degenerate) apabila &theta; = min{RHS<sub>i</sub> / a<sub>ik</sub> : a<sub>ik</sub> &gt; 0} = 0 atau bila terjadi seri pada rasio minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terjadi seri pada rasio minimum, pilih satu baris secara konsisten (misalnya baris paling atas) dan waspadai munculnya angka 0 di kolom RHS iterasi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 1 contoh EX 3 (Maks Z = 4x<sub>1</sub> + 3x<sub>2</sub> + 6x<sub>3</sub>), baris x<sub>3</sub> memiliki rasio 10 / (1/3) = 30 dan baris s<sub>2</sub> memiliki rasio 10 / 1 = 10; tidak seri. Jika baris x<sub>3</sub> dan s<sub>2</sub> keduanya memberi rasio 10, keduanya sah dipilih dan variabel yang tidak dipilih akan memiliki RHS = 0 pada iterasi berikutnya. Latihan: hitung rasio bila RHS baris 1 adalah 0 dan a<sub>1k</sub> = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian siklus (cycling) Beale secara lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan menghadapi tabel latihan tidak biasa di Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan baris yang memiliki rasio 0 dengan mengira angka nol tidak sah dipilih.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi solusi tak terbatas dari uji rasio</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketiadaan angka positif di kolom kunci adalah tanda pasti fungsi tujuan tak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghentikan iterasi dan menyimpulkan solusi tak terbatas langsung dari tabel (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika seluruh elemen a<sub>ik</sub> &le; 0 pada kolom kunci k, x<sub>k</sub> dapat membesar menuju +&infin;.</li>
    <li>Setiap kenaikan x<sub>k</sub> menaikkan Z tanpa pernah melanggar satu pun kendala.</li>
    <li>Hubungan langsung dengan sinar terbuka ke arah perbaikan Z pada Buku 16 Bab 8C.</li>
    <li>Berhenti segera dan tulis kesimpulan 'Solusi Tak Terbatas (Unbounded)'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada iterasi maksimisasi dengan z<sub>k</sub> &lt; 0, jika a<sub>ik</sub> &le; 0 untuk semua baris kendala i = 1, ..., m, maka nilai optimum Z tidak terbatas (+&infin;).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh baris di kolom Rasio bertanda '-'; jika ya, hentikan algoritma tanpa mencari elemen pivot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan baris Z memiliki koefisien x<sub>1</sub> = -3, sementara kolom x<sub>1</sub> pada dua baris kendala berisi [0, -1]<sup>T</sup> dengan RHS [4, 2]<sup>T</sup>. Tidak ada pembatas positif untuk x<sub>1</sub>, sehingga x<sub>1</sub> &rarr; +&infin; dan Z &rarr; +&infin;. Latihan: bandingkan kondisi ini dengan contoh grafis Bab 8C di Buku 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus ketidaklayakan dari peubah buatan (dibahas di Bab 10 sampai Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan intuisi kasus tak terbatas grafis Buku 16 ke deteksi tabel Simplex.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa memilih angka negatif atau nol sebagai elemen pivot saat semua rasio kosong.</p>
  </details>

  <details>
  <summary><h3>E. Menandai elemen pivot dan menyiapkan pertukaran basis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan elemen pivot sebagai perpotongan kolom kunci dan baris kunci sebelum operasi baris dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menuliskan nama variabel masuk, nama variabel keluar, dan nilai elemen pivot secara eksplisit (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen pivot a<sub>rk</sub> selalu bernilai positif ketat (&gt; 0).</li>
    <li>Nama variabel pada kolom VB di baris r diganti menjadi variabel kolom k.</li>
    <li>Seluruh variabel basis pada baris lain tetap tidak berubah.</li>
    <li>Catat elemen pivot dalam format ringkas: 'Pivot: x<sub>k</sub> masuk, VB<sub>r</sub> keluar, a<sub>rk</sub> = ...'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen pivot p = a<sub>rk</sub> adalah bilangan di baris kunci r dan kolom kunci k yang selalu memenuhi p &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tanda kotak pada sel (r, k) lalu tulis catatan pertukaran basis tepat di bawah tabel sebelum menghitung baris baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 model sepatu (Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub>), kolom kunci x<sub>1</sub> dan baris kunci s<sub>1</sub> (rasio 100/2 = 50 &lt; 80/1 = 80) bertemu di elemen pivot a<sub>11</sub> = 2. Jadi x<sub>1</sub> masuk menggantikan s<sub>1</sub>. Latihan: identifikasi variabel masuk, keluar, dan elemen pivot iterasi 0 contoh Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyelesaikan tahap persiapan sebelum eksekusi Gauss-Jordan di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke operasi baris pivot di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih elemen di luar baris atau kolom kunci saat hendak membagi baris pivot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Operasi baris pivot</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur eliminasi Gauss-Jordan untuk memperbarui baris kunci, baris kendala lain, dan baris Z sehingga terbentuk kolom satuan baru.</p>

  <details>
  <summary><h3>A. Normalisasi baris kunci menjadi baris pivot baru</h3></summary>
  <p><strong>Catatan:</strong> Mengubah elemen pivot menjadi tepat 1 dengan membagi seluruh isi baris kunci dengan nilai elemen pivot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung baris pivot baru secara akurat dalam bentuk pecahan eksak (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: B<sub>r</sub><sup>baru</sup> = B<sub>r</sub><sup>lama</sup> / a<sub>rk</sub>.</li>
    <li>Seluruh elemen mulai dari kolom x<sub>1</sub> sampai RHS wajib dibagi a<sub>rk</sub>.</li>
    <li>Jangan membulatkan pecahan terlalu dini; pertahankan bentuk p/q sederhana.</li>
    <li>Pastikan nilai di kolom pivot kini tepat sama dengan 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap kolom j (termasuk RHS): b<sub>rj</sub><sup>baru</sup> = a<sub>rj</sub><sup>lama</sup> / a<sub>rk</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus pembagian tepat di samping baris baru (misalnya 'B<sub>2</sub> &larr; B<sub>2</sub> / 2') lalu periksa kembali setiap sel dengan mengalikan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 contoh Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris kunci s<sub>2</sub> adalah [0, 2, 0, 1, 0 | 12] dengan pivot 2. Dibagi 2 menghasilkan baris x<sub>2</sub> baru: [0, 1, 0, 1/2, 0 | 6]. Pada model sepatu, baris s<sub>1</sub> [2, 1, 1, 0 | 100] dibagi 2 menjadi baris x<sub>1</sub>: [1, 1/2, 1/2, 0 | 50]. Latihan: normalisasi baris [0, 3/2, -1/2, 1 | 30] dengan pivot 3/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perhitungan aritmetika tangan eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah pertama dari setiap pembaruan tabel setelah elemen pivot dipilih di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi kolom slack atau kolom RHS dengan elemen pivot.</p>
  </details>

  <details>
  <summary><h3>B. Mengeliminasi elemen lain di kolom kunci menjadi nol</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui setiap baris kendala non-pivot menggunakan baris pivot baru agar kolom kunci membentuk vektor satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menerapkan rumus Gauss-Jordan B<sub>i</sub><sup>baru</sup> = B<sub>i</sub><sup>lama</sup> - (a<sub>ik</sub>) &middot; B<sub>r</sub><sup>baru</sup> dengan teliti (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi koefisien lama a<sub>ik</sub> pada kolom kunci untuk tiap baris i &ne; r.</li>
    <li>Kalikan baris pivot baru dengan a<sub>ik</sub>, lalu kurangkan dari baris i lama.</li>
    <li>Jika a<sub>ik</sub> bernilai 0, baris i tidak berubah (langsung salin).</li>
    <li>Jika a<sub>ik</sub> negatif, operasi menjadi penjumlahan (+|a<sub>ik</sub>| &middot; B<sub>r</sub><sup>baru</sup>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B<sub>i</sub><sup>baru</sup> = B<sub>i</sub><sup>lama</sup> - a<sub>ik</sub><sup>lama</sup> &middot; B<sub>r</sub><sup>baru</sup> untuk setiap i &ne; r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan koefisien pengali di luar margin kiri setiap baris agar tanda tambah dan kurang tidak tertukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 contoh Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris x<sub>2</sub> baru adalah [0, 1, 0, 1/2, 0 | 6]. Untuk baris s<sub>3</sub> lama [3, 2, 0, 0, 1 | 18] (a<sub>32</sub> = 2): kurangkan 2 &times; [0, 1, 0, 1/2, 0 | 6] = [0, 2, 0, 1, 0 | 12], sehingga diperoleh baris s<sub>3</sub> baru [3, 0, 0, -1, 1 | 6]. Latihan: perbarui baris s<sub>1</sub> lama [1, 0, 1, 0, 0 | 4] (a<sub>12</sub> = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi numerik titik kambang komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Membentuk isi utama tabel iterasi berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan baris kunci LAMA alih-alih baris pivot BARU sehingga kolom kunci tidak menjadi nol.</p>
  </details>

  <details>
  <summary><h3>C. Memperbarui baris Z dengan aturan yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan operasi eliminasi yang persis sama pada baris tujuan agar koefisien variabel masuk menjadi tepat 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memperbarui baris Z dan memeriksa kesesuaian nilai Z baru dengan prediksi Bab 4C (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: Z<sup>baru</sup> = Z<sup>lama</sup> - z<sub>k</sub><sup>lama</sup> &middot; B<sub>r</sub><sup>baru</sup>.</li>
    <li>Karena z<sub>k</sub><sup>lama</sup> negatif pada maksimisasi, rumus ini selalu menambahkan |z<sub>k</sub>| &middot; B<sub>r</sub><sup>baru</sup>.</li>
    <li>Nilai RHS baris Z wajib naik (atau tetap jika &theta; = 0).</li>
    <li>Uji cepat: hitung ulang Z dari koordinat VB baru dan cocokkan dengan RHS baris Z.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z<sup>baru</sup> = Z<sup>lama</sup> + |z<sub>k</sub><sup>lama</sup>| &middot; B<sub>r</sub><sup>baru</sup> (untuk maksimisasi dengan z<sub>k</sub><sup>lama</sup> &lt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah baris Z baru selesai dihitung, substitusikan nilai variabel keputusan saat ini ke fungsi tujuan asli untuk memastikan angka RHS baris Z tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris Z lama [-3, -5, 0, 0, 0 | 0] dengan z<sub>2</sub> = -5. Tambahkan 5 &times; [0, 1, 0, 1/2, 0 | 6] = [0, 5, 0, 5/2, 0 | 30], menghasilkan baris Z baru [-3, 0, 0, 5/2, 0 | 30]. Cek: 3(0) + 5(6) = 30 (cocok!). Latihan: perbarui baris Z model sepatu [-60, -40, 0, 0 | 0] dengan baris x<sub>1</sub> baru [1, 1/2, 1/2, 0 | 50].</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi baris Z - cx = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi uji keoptimalan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui elemen kolom RHS pada baris Z atau salah tanda saat menambahkan |z<sub>k</sub>|.</p>
  </details>

  <details>
  <summary><h3>D. Menjaga presisi pecahan eksak antar iterasi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pergeseran nilai optimum akibat pembulatan desimal berulang selama eliminasi Gauss-Jordan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyederhanakan operasi pecahan bertahap tanpa kesalahan hitung (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan seluruh entri tabel dalam bentuk pecahan biasa sederhana.</li>
    <li>Sederhanakan pembilang dan penyebut setiap selesai satu sel.</li>
    <li>Ubah ke desimal hanya saat melaporkan jawaban akhir bisnis.</li>
    <li>Gunakan KPK terkecil bila menjumlahkan dua pecahan berbeda penyebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pembulatan pada iterasi awal dapat merambat eksponensial dan membalik tanda negatif/positif pada baris Z sehingga salah menghentikan algoritma.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan p/q + r/s = (ps + rq)/(qs) lalu bagi FPB sebelum menulis ke sel tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel 3 variabel (Bab 18), iterasi 1 menggunakan penyebut 3 (2/3, 1/3, -100/3, -350/3) dan iterasi 2 menggunakan penyebut 5 (-2/5, 3/5, 1/5). Jika dibulatkan dini menjadi 0,33 dan 0,67, baris Z akhir tampak bernilai 0,01 atau -0,01 sehingga uji optimalitas menjadi ragu. Dalam pecahan eksak, optimum tepat Z = 20.000! Latihan: hitung 100/3 - (2/3)&times;(-350/3)/(5/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk perhitungan manual dalam buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan latihan 3 iterasi di Bab 15 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan 1/3 menjadi 0,3 atau 2/3 menjadi 0,7 di tengah iterasi pivot.</p>
  </details>

  <details>
  <summary><h3>E. Audit pasca-pivot sebelum lanjut ke uji optimalitas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun empat cek kilat berdurasi 30 detik untuk menangkap kesalahan aritmetika segera setelah tabel baru selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi integritas tabel baru secara mandiri sebelum melanjutkan iterasi (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: seluruh kolom VB membentuk matriks identitas dengan nilai 0 di baris Z.</li>
    <li>Cek 2: seluruh RHS baris kendala bernilai &ge; 0.</li>
    <li>Cek 3: evaluasi fungsi tujuan asli pada solusi VB baru tepat sama dengan RHS baris Z.</li>
    <li>Cek 4: substitusikan solusi baru ke seluruh kendala asli untuk memastikan tetap terpenuhi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel iterasi k+1 dinyatakan bebas salah hitung apabila keempat cek integritas bernilai benar sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda centang kecil di pojok kanan atas setiap tabel yang sudah lolos audit 4 cek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel iterasi 1 contoh Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> (VB: s<sub>1</sub>=4, x<sub>2</sub>=6, s<sub>3</sub>=6; x<sub>1</sub>=0): (1) kolom s<sub>1</sub>, x<sub>2</sub>, s<sub>3</sub> membentuk I<sub>3</sub>; (2) semua RHS positif; (3) Z = 3(0)+5(6) = 30 cocok dengan RHS Z; (4) kendala asli: 0&le;4, 12&le;12, 12&le;18 (semua cocok). Latihan: lakukan audit 4 cek pada iterasi 1 model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada setiap iterasi Simplex standar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi drastis risiko kesalahan berantai sebelum Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melanjutkan ke iterasi 2 tanpa mengecek apakah nilai Z baru cocok dengan substitusi langsung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Uji keoptimalan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan kriteria berhenti metode Simplex serta cara mengenali apakah solusi optimum bersifat tunggal atau memiliki banyak penyelesaian alternatif.</p>

  <details>
  <summary><h3>A. Kriteria berhenti maksimisasi: tidak ada koefisien negatif di baris Z</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar mengapa ketiadaan angka negatif pada baris Z - cx = 0 menjamin nilai Z tidak dapat diperbesar lagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memeriksa keoptimalan tabel maksimisasi secara cepat dan tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tabel akhir, persamaan Z berbentuk Z + &sum; z<sub>j</sub>x<sub>j</sub> = Z* dengan semua z<sub>j</sub> &ge; 0.</li>
    <li>Karena seluruh variabel nonbasis x<sub>j</sub> &ge; 0, menaikkan variabel nonbasis mana pun tidak menaikkan Z.</li>
    <li>Pencapaian maksimum terjadi saat semua variabel nonbasis tetap bernilai 0.</li>
    <li>RHS baris Z tidak diikutsertakan dalam uji tanda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel maksimisasi optimal apabila z<sub>j</sub> &ge; 0 untuk seluruh variabel keputusan dan slack/surplus (j = 1, ..., n + m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai baris Z dari kolom variabel pertama sampai kolom variabel terakhir sebelum RHS; jika tidak ada tanda minus, nyatakan optimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 2 Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris Z berisi [0, 0, 0, 3/2, 1 | 36]. Persamaannya adalah Z + (3/2)s<sub>2</sub> + s<sub>3</sub> = 36, atau Z = 36 - (3/2)s<sub>2</sub> - s<sub>3</sub> &le; 36. Tidak ada tanda negatif sehingga optimum tercapai! Latihan: periksa apakah baris Z [2, 0, 0, 1, 1 | 70] sudah optimal untuk maksimisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi baris Z - cx = 0 maksimisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang keputusan di akhir setiap operasi pivot Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan iterasi saat masih tersisa angka negatif kecil seperti -1/3 pada baris Z.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria berhenti minimisasi langsung dan konversi</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan syarat berhenti untuk masalah minimisasi agar pembaca tidak keliru memilih tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menerapkan uji keoptimalan pada Maks W = -Z maupun pada baris Z minimisasi langsung (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika diubah menjadi Maks W = -Z, kriteria berhenti tetap sama: semua w<sub>j</sub> &ge; 0.</li>
    <li>Jika dibiarkan dalam bentuk Min Z langsung, kriteria berhenti adalah semua z<sub>j</sub> &le; 0.</li>
    <li>Jangan lupa mengembalikan nilai Z* = -W* pada tahap akhir bila memakai konversi.</li>
    <li>Periksa ulang apakah ada koefisien negatif tersisa sebelum melapor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Maks W = -Z, optimal bila w<sub>j</sub> &ge; 0 untuk semua j; untuk Min Z langsung, optimal bila z<sub>j</sub> &le; 0 untuk semua j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat konvensi yang dipakai di judul tabel sehingga penguji langsung tahu apakah tanda minus atau plus yang dicari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan Min Z = 4x<sub>1</sub> + 7x<sub>2</sub> dikonversi menjadi Maks W = -4x<sub>1</sub> - 7x<sub>2</sub>. Jika tabel akhir menghasilkan baris W [0, 0, 5, 2 | -422], seluruh koefisien nonbasis nonnegatif (&ge;0) sehingga optimal dengan W* = -422, maka Z* = 422. Latihan: tentukan apakah baris Z [-3, 0, -1, 0 | 18] optimal untuk Min Z langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya uji keoptimalan setelah seluruh peubah buatan bernilai nol (bila ada).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan untuk Bab 10 sampai Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai optimum negatif Z* = -422 padahal lupa mengalikan -1 kembali.</p>
  </details>

  <details>
  <summary><h3>C. Mendeteksi banyak penyelesaian optimum dari baris Z akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengenali keberadaan solusi optimum alternatif saat ada variabel nonbasis bernilai 0 pada baris Z tabel optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi banyak penyelesaian dan menemukan titik sudut optimum kedua (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tabel optimal, seluruh variabel basis wajib memiliki koefisien 0 di baris Z.</li>
    <li>Jika ada variabel NONBASIS yang juga berkoefisien 0 di baris Z, menaikkan variabel itu tidak menurunkan Z.</li>
    <li>Lakukan satu kali pivot tambahan dengan kolom variabel nonbasis tersebut untuk memperoleh sudut optimum kedua.</li>
    <li>Seluruh kombinasi cembung kedua sudut adalah solusi optimum (selaras dengan Buku 16 Bab 9).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda keberadaan banyak penyelesaian optimum pada tabel optimal: terdapat minimal satu variabel nonbasis x<sub>j</sub> dengan z<sub>j</sub> = 0 dan minimal satu a<sub>ij</sub> &gt; 0 pada kolomnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua variabel yang tidak ada di kolom VB, lalu periksa angkanya pada baris Z; jika ada yang nol, tandai 'Ada Solusi Alternatif'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Maks Z = 2x<sub>1</sub> + 3x<sub>2</sub> dengan 2x<sub>1</sub> + 3x<sub>2</sub> &le; 150, x<sub>1</sub> &le; 60, x<sub>2</sub> &le; 40, tabel optimal pertama memberi basis (x<sub>2</sub>=40, x<sub>1</sub>=15, s<sub>2</sub>=45) dengan Z = 150 dan baris Z [0, 0, 1, 0, 0 | 150]. Perhatikan variabel nonbasis s<sub>3</sub> bernilai 0 di baris Z! Pivoting kolom s<sub>3</sub> menghasilkan sudut optimum kedua (60, 10) dengan Z = 150. Latihan: jelaskan mengapa s<sub>3</sub>=0 menandakan kesejajaran garis tujuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya deteksi dan satu pivot tambahan; analisis parametrik mendalam mengikuti Buku 16 Bab 9B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan aljabar langsung dari Bab 9 Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua angka 0 pada baris Z adalah variabel basis tanpa mencocokkan kolom VB.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa semua koefisien nonbasis positif menjamin optimum tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketunggalan titik optimum saat tidak ada satu pun variabel nonbasis yang berkoefisien nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan bukti optimum tunggal dari banyak penyelesaian hanya dengan melihat baris Z akhir (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika z<sub>j</sub> &gt; 0 untuk semua variabel nonbasis j, menaikkan salah satu x<sub>j</sub> sedikit saja akan menurunkan Z.</li>
    <li>Tidak ada perpindahan sudut lain yang mampu mempertahankan nilai Z*.</li>
    <li>Kondisi ini juga mengonfirmasi bahwa tidak ada sisi poligon aktif yang sejajar garis tujuan.</li>
    <li>Catat status 'Optimum Tunggal' pada kalimat kesimpulan akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel optimal maksimisasi, jika z<sub>j</sub> &gt; 0 untuk setiap variabel nonbasis x<sub>j</sub>, maka solusi optimum x* bersifat tunggal (unik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa daftar variabel nonbasis; jika seluruh koefisien z<sub>j</sub>-nya positif ketat (&gt;0), nyatakan solusi tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel akhir Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub> (VB: s<sub>1</sub>=2, x<sub>2</sub>=6, x<sub>1</sub>=2), variabel nonbasisnya hanya s<sub>2</sub> dan s<sub>3</sub> dengan baris Z masing-masing 3/2 &gt; 0 dan 1 &gt; 0. Maka (2, 6) adalah satu-satunya solusi optimum dengan Z = 36. Latihan: periksa ketunggalan tabel akhir model sepatu (nonbasis s<sub>1</sub>: 80/3, s<sub>2</sub>: 20/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila RHS positif (tanpa degenerasi ekstrem yang menyembunyikan alternatif di sudut yang sama).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketepatan pelaporan hasil pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan solusi tunggal padahal salah satu variabel nonbasis berkoefisien 0 di baris Z.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa apakah masih ada iterasi yang terlewat</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pembaca melakukan verifikasi silang sebelum menutup tabel dan beralih ke penafsiran hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun verifikasi tiga titik terhadap status optimalitas tabel akhir (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa ulang tanda seluruh z<sub>j</sub> di baris Z (termasuk pecahan negatif kecil).</li>
    <li>Periksa ulang apakah semua RHS baris kendala tetap &ge; 0.</li>
    <li>Periksa ulang nilai Z* dengan substitusi langsung ke fungsi tujuan asli.</li>
    <li>Bila satu syarat gagal, jangan menutup tabel; kembali ke Bab 4 atau periksa kesalahan hitung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel akhir sahih apabila optimalitas, kelayakan primal (RHS &ge; 0), dan konsistensi substitusi fungsi tujuan terpenuhi serentak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa tiga kotak: [ ] Tanda Z bersih, [ ] Semua RHS &ge; 0, [ ] Substitusi Z cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel akhir model sepatu (VB: x<sub>1</sub>=40, x<sub>2</sub>=20, Z=3.200): tanda baris Z [0, 0, 80/3, 20/3 | 3.200] bersih (&ge;0); semua RHS positif (40, 20); substitusi 60(40)+40(20) = 2.400+800 = 3.200 (cocok). Latihan: uji tiga kotak pada tabel akhir EX 3 (VB: x<sub>3</sub>=20/3, x<sub>2</sub>=10, Z=70).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup tahap uji keoptimalan satu iterasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah ke pengulangan multi-iterasi di Bab 8 dan pembacaan tabel akhir di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru menulis kesimpulan tanpa mengecek kembali kelayakan RHS baris paling bawah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Iterasi berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu pembaca merangkai beberapa tabel Simplex berturut-turut secara terstruktur dan melacak pergerakan nilai Z hingga konvergen ke tabel akhir.</p>

  <details>
  <summary><h3>A. Merangkai dua iterasi berurutan tanpa kehilangan fokus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alur lengkap dari iterasi 0, iterasi 1, hingga iterasi 2 pada contoh dua variabel klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyambung satu tabel ke tabel berikutnya dengan urutan kolom dan label VB konsisten (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi 0 (s<sub>1</sub>=4, s<sub>2</sub>=12, s<sub>3</sub>=18, Z=0): x<sub>2</sub> masuk, s<sub>2</sub> keluar.</li>
    <li>Iterasi 1 (s<sub>1</sub>=4, x<sub>2</sub>=6, s<sub>3</sub>=6, Z=30): x<sub>1</sub> masuk, s<sub>3</sub> keluar.</li>
    <li>Iterasi 2 (s<sub>1</sub>=2, x<sub>2</sub>=6, x<sub>1</sub>=2, Z=36): seluruh baris Z &ge; 0, berhenti.</li>
    <li>Nilai Z naik monoton: 0 &rarr; 30 &rarr; 36.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan nilai fungsi tujuan pada iterasi Simplex non-degenerasi memenuhi Z<sup>(0)</sup> &lt; Z<sup>(1)</sup> &lt; ... &lt; Z<sup>(T)</sup> = Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nomor iterasi, nama pivot, dan nilai Z tepat di atas tiap tabel agar pembaca langsung melihat lintasan kenaikan Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, setelah iterasi 1 selesai diperoleh baris Z [-3, 0, 0, 5/2, 0 | 30] yang masih negatif di x<sub>1</sub>. Pivot kedua (x<sub>1</sub> masuk, s<sub>3</sub> keluar, elemen 3) menghasilkan x<sub>1</sub>=2, x<sub>2</sub>=6, s<sub>1</sub>=2, Z=36 dan baris Z [0, 0, 0, 3/2, 1 | 36]. Latihan: rangkai dua iterasi lengkap untuk model sepatu (Z: 0 &rarr; 3.000 &rarr; 3.200).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua iterasi; tiga iterasi dibahas di Bab 15 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3 sampai Bab 7 dalam satu rangkaian eksekusi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah urutan kolom antar tabel sehingga angka baris lama tersalin ke kolom yang salah.</p>
  </details>

  <details>
  <summary><h3>B. Melacak variabel yang masuk dan keluar antar iterasi</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pencatatan ringkas riwayat basis untuk memastikan tidak terjadi siklus berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuat log iterasi ringkas yang memuat basis, nilai Z, dan pasangan pivot (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat setiap pertukaran basis dalam satu baris ringkas.</li>
    <li>Perhatikan apakah ada variabel yang masuk lalu beberapa langkah kemudian keluar lagi (normal dalam Simplex).</li>
    <li>Waspadai bila kombinasi basis yang persis sama muncul dua kali berturut-turut (indikasi siklus degenerasi).</li>
    <li>Log ringkas sangat memudahkan pelaporan untuk kasus 3 iterasi atau lebih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan basis B<sup>(k)</sup> pada iterasi ke-k menentukan tepat satu titik pojok daerah layak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan kotak ringkasan 'Jejak Iterasi': Iterasi | Masuk | Keluar | Nilai Z | Status.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel 3 variabel (Bab 18): k=0 basis (s<sub>1</sub>,s<sub>2</sub>,s<sub>3</sub>) Z=0 &rarr; k=1 (x<sub>1</sub> masuk, s<sub>2</sub> keluar) Z=16.000 &rarr; k=2 (x<sub>3</sub> masuk, s<sub>3</sub> keluar) Z=19.500 &rarr; k=3 (x<sub>2</sub> masuk, x<sub>1</sub> keluar) Z=20.000 (optimal). Perhatikan x<sub>1</sub> masuk di k=1 lalu keluar lagi di k=3! Latihan: buat log jejak iterasi untuk Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian batas iterasi Klee-Minty.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi dinamika keluar-masuk variabel pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Panik ketika variabel yang baru masuk pada iterasi 1 ternyata terpilih keluar lagi pada iterasi 3.</p>
  </details>

  <details>
  <summary><h3>C. Menjaga konsistensi nilai Z yang tidak pernah turun</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat monotonisitas Z sebagai alarm dini untuk mendeteksi salah hitung di tengah iterasi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengenali kesalahan tanda atau pivot dari pergerakan nilai Z (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada maksimisasi, Z<sup>(k+1)</sup> wajib &ge; Z<sup>(k)</sup>.</li>
    <li>Pada minimisasi, Z<sup>(k+1)</sup> wajib &le; Z<sup>(k)</sup>.</li>
    <li>Jika Z tiba-tiba turun pada maksimisasi, pasti terjadi salah hitung pada tabel k atau k+1.</li>
    <li>Segera hentikan pengerjaan dan audit langkah terakhir alih-alih meneruskan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat monoton: untuk setiap iterasi maksimisasi layak, Z<sup>(k+1)</sup> - Z<sup>(k)</sup> = (-z<sub>k</sub>)&theta; &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan RHS baris Z baru dengan RHS baris Z sebelumnya segera setelah baris Z selesai diperbarui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada iterasi 1 model sepatu diperoleh Z = 3.000, maka pada iterasi 2 nilai Z tidak mungkin menjadi 2.800. Nilai yang benar adalah 3.000 + 10(20) = 3.200. Latihan: bila z<sub>k</sub> = -100/3 dan &theta; = 30, berapa kenaikan Z yang harus terlihat pada tabel berikutnya?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada metode Simplex primal standar tanpa perubahan konstanta fungsi tujuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman utama pada latihan panjang Bab 14 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan iterasi ke-3 walaupun pada iterasi ke-2 nilai Z maksimisasi turun.</p>
  </details>

  <details>
  <summary><h3>D. Kapan suatu variabel dapat melewati beberapa kali pivot sebelum optimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa algoritma mungkin menyentuh tiga atau lebih sudut politop sebelum mencapai puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik memahami bahwa jumlah iterasi dipengaruhi urutan pemilihan rusuk, bukan hanya ukuran soal (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata empiris iterasi Simplex berkisar antara m hingga 3m untuk m kendala.</li>
    <li>Terkadang aturan paling negatif mengambil jalur sedikit lebih panjang menuju puncak.</li>
    <li>Jalur terpanjang bukan berarti salah hitung selama setiap langkah mematuhi aturan dan Z naik.</li>
    <li>Membandingkan jumlah iterasi pada soal 2 kendala vs 3 kendala.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m kendala struktural, jumlah iterasi Simplex primal pada praktik umumnya berada di kisaran m &le; T &le; 3m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan sejak awal berapa banyak tabel yang perlu disiapkan di kertas agar tata letak tetap rapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model EX 1 (3 kendala, 2 variabel) dibutuhkan 2 iterasi; pada model mebel (3 kendala, 3 variabel) dibutuhkan 3 iterasi. Keduanya sesuai perkiraan empiris. Latihan: berapa kisaran iterasi wajar untuk model 5 kendala?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis kompleksitas teoretis worst-case eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi ekspektasi realistis saat mengerjakan latihan Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira soal pasti salah karena belum berhenti setelah iterasi ke-2.</p>
  </details>

  <details>
  <summary><h3>E. Strategi manajemen kerapian kertas pada iterasi panjang</h3></summary>
  <p><strong>Catatan:</strong> Memberikan tips praktis menyalin tabel, memakai penanda warna, dan memberi ruang coretan agar tidak salah baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun rangkaian 3–4 tabel Simplex yang bersih dan mudah dibaca ulang (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan garis pembatas tegas antara baris kendala dan baris Z.</li>
    <li>Salin kepala kolom di setiap tabel baru (jangan hanya menumpuk baris tanpa nama kolom).</li>
    <li>Tulis pecahan dengan spasi cukup lebar agar tanda minus tidak menyatu dengan garis.</li>
    <li>Lingkari angka 0 yang baru terbentuk di kolom kunci sebagai tanda visual selesai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tata letak rapi mengurangi kesalahan salin manual (transkripsi) yang menjadi penyebab terbesar kegagalan perhitungan tangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan tabel baru dengan menyalin VB lama, mengganti satu nama VB pada baris kunci, lalu mengisi baris pivot terlebih dahulu sebelum baris lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada latihan 3 iterasi model mebel (Bab 18), menuliskan keterangan samping 'B<sub>1</sub> &larr; B<sub>1</sub> - (1/3)B<sub>2</sub>*' membantu pembaca memeriksa ulang setiap sel dalam hitungan detik. Latihan: terapkan keterangan samping yang sama pada iterasi 2 EX 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kebiasaan kerja manual yang baik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian prosedur iterasi sebelum masuk ke pembacaan tabel akhir di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus dan menimpa angka di dalam tabel lama sehingga jejak iterasi sebelumnya hilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Membaca tabel akhir</h2></summary>

<p><strong>Catatan:</strong> Bab ini membimbing pembaca mengekstrak seluruh informasi solusi dari tabel optimal Simplex: nilai variabel keputusan, nilai slack, status kendala aktif, dan nilai tujuan optimum.</p>

  <details>
  <summary><h3>A. Mengekstrak nilai variabel keputusan dan nilai tujuan optimum</h3></summary>
  <p><strong>Catatan:</strong> Membaca pasangan nama di kolom VB dengan kolom RHS serta memastikan variabel keputusan nonbasis bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun laporan nilai x<sub>1</sub>*, ..., x<sub>n</sub>* dan Z* lengkap dengan satuan dari tabel optimal (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap variabel keputusan yang muncul di kolom VB bernilai sebesar RHS barisnya.</li>
    <li>Setiap variabel keputusan yang TIDAK muncul di kolom VB bernilai tepat 0.</li>
    <li>Nilai optimum Z* dibaca dari kolom RHS pada baris Z.</li>
    <li>Sertakan satuan asli soal (unit, pasang, juta rupiah, ribu rupiah).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari tabel akhir: x<sub>j</sub>* = RHS<sub>i</sub> jika x<sub>j</sub> = VB<sub>i</sub>; x<sub>j</sub>* = 0 jika x<sub>j</sub> bukan anggota VB; Z* = RHS<sub>Z</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua variabel x<sub>1</sub>..x<sub>n</sub> secara berurutan, isi nilainya dari kolom VB/RHS atau 0 jika tidak ada, lalu tutup dengan Z*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel optimal model mebel 3 variabel (Bab 18): VB berisi (s<sub>1</sub>=30, x<sub>2</sub>=50, x<sub>3</sub>=20) dan baris Z memberi RHS = 20.000 (ribu rupiah). Karena x<sub>1</sub> tidak ada di VB, maka x<sub>1</sub>* = 0. Simpulan: produksi 0 meja, 50 kursi, dan 20 rak untuk laba maksimum Rp20.000.000. Latihan: baca solusi lengkap dari tabel optimal EX 1 (VB: s<sub>1</sub>=2, x<sub>2</sub>=6, x<sub>1</sub>=2, RHS Z=36).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis perubahan koefisien setelah optimum (Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan hasil dari Bab 8 ke format laporan keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan variabel keputusan yang tidak tercantum di VB atau salah membaca angka koefisien baris Z sebagai nilai x.</p>
  </details>

  <details>
  <summary><h3>B. Membaca nilai slack dan status kendala aktif/longgar</h3></summary>
  <p><strong>Catatan:</strong> Mengartikan nilai variabel slack di tabel akhir untuk mengetahui kapasitas mana yang habis terpakai dan mana yang bersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengklasifikasikan setiap kendala sebagai aktif (binding) atau longgar (non-binding) langsung dari tabel akhir (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Slack s<sub>i</sub> ada di VB dengan RHS &gt; 0 berarti sumber daya ke-i bersisa sebanyak RHS (kendala longgar).</li>
    <li>Slack s<sub>i</sub> tidak ada di VB (bernilai 0) berarti sumber daya ke-i terpakai habis (kendala aktif).</li>
    <li>Slack s<sub>i</sub> ada di VB dengan RHS = 0 menandakan kendala aktif pada titik degenerasi.</li>
    <li>Informasi ini menunjukkan mana sumber daya leher botol produksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala kapasitas ke-i aktif tepat ketika s<sub>i</sub>* = 0, dan longgar ketika s<sub>i</sub>* &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar s<sub>1</sub>..s<sub>m</sub>, baca nilainya dari VB (atau 0 jika nonbasis), lalu beri label 'Aktif (habis)' atau 'Longgar (sisa ...)'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel akhir EX 1 (VB: s<sub>1</sub>=2, x<sub>2</sub>=6, x<sub>1</sub>=2): s<sub>1</sub> = 2 (kendala 1 longgar, sisa 2 unit), s<sub>2</sub> = 0 (kendala 2 aktif), s<sub>3</sub> = 0 (kendala 3 aktif). Pada model mebel (VB: s<sub>1</sub>=30, x<sub>2</sub>=50, x<sub>3</sub>=20), kayu (s<sub>1</sub>) bersisa 30 satuan, sedangkan jam tukang (s<sub>2</sub>=0) dan finishing (s<sub>3</sub>=0) terpakai habis. Latihan: baca status kendala pada tabel akhir model sepatu.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis harga bayangan nilai rupiah slack dibahas tuntas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keluaran tabel akhir dengan interpretasi manajerial Buku 16 Bab 16B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira variabel slack yang tidak tercantum di kolom VB berarti datanya hilang.</p>
  </details>

  <details>
  <summary><h3>C. Mengenal arti awal angka positif pada kolom slack di baris Z</h3></summary>
  <p><strong>Catatan:</strong> Memberi pengantar singkat bahwa angka nonnegatif pada kolom slack baris Z akhir memiliki makna marginal (pintu masuk ke Buku 18).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca nilai z<sub>s<sub>i</sub></sub> pada baris Z akhir tanpa masuk ke pembuktian dualitas penuh (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk kendala longgar (s<sub>i</sub> &gt; 0 di VB), nilai di baris Z selalu 0.</li>
    <li>Untuk kendala aktif (s<sub>i</sub> = 0 nonbasis), nilai positif di baris Z disebut harga bayangan awal.</li>
    <li>Nilai 0 pada kendala longgar masuk akal: menambah bahan yang sudah bersisa tidak menambah laba.</li>
    <li>Pembahasan rentang keberlakuan dan teori dual lengkap dibahas di Buku 18.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel akhir maksimisasi, entri baris Z pada kolom s<sub>i</sub> selalu memenuhi y<sub>i</sub> = z<sub>s<sub>i</sub></sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin angka di baris Z pada kolom s<sub>1</sub>..s<sub>m</sub> sebagai catatan lampiran bagi pembaca yang melanjutkan ke Buku 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel akhir EX 1, baris Z untuk kolom (s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub>) adalah (0, 3/2, 1). Pada model sepatu, baris Z untuk kolom (s<sub>1</sub>, s<sub>2</sub>) adalah (80/3, 20/3). Ini berarti kulit lebih bernilai marginal dibanding jam jahit. Latihan: salin ketiga nilai baris Z pada kolom slack model mebel (VB: s<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membaca angka sebagai jembatan; tidak menghitung rentang sensitivitas RHS (itu Buku 18 Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tautan langsung menuju Buku 18 (Dualitas dan Analisis Sensitivitas).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan nilai marginal tersebut berlaku tanpa batas untuk penambahan kapasitas sebesar apa pun.</p>
  </details>

  <details>
  <summary><h3>D. Memverifikasi kembali seluruh solusi ke model asli</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan substitusi akhir (x<sub>1</sub>*, ..., x<sub>n</sub>*) ke fungsi tujuan dan setiap kendala asli sebelum menutup laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memastikan tidak ada kesalahan salin atau salah baca dari tabel akhir (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusikan x* ke fungsi tujuan asli dan cocokkan hasilnya dengan RHS baris Z.</li>
    <li>Substitusikan x* ke tiap kendala asli dan cocokkan selisihnya dengan nilai s<sub>i</sub>*.</li>
    <li>Pastikan seluruh x<sub>j</sub>* &ge; 0.</li>
    <li>Tutup dengan satu kalimat rekomendasi operasional tanpa jargon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi dianggap terverifikasi bila memenuhi Ax* + s* = b, x* &ge; 0, s* &ge; 0, dan c<sup>T</sup>x* = Z*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji substitusi pada seluruh baris kendala asli dalam format: Ruas Kiri vs Ruas Kanan (cocok/tidak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji model mebel (0 meja, 50 kursi, 20 rak): Z = 400(0)+300(50)+250(20) = 15.000+5.000 = 20.000 (cocok!); kayu: 2(0)+50+20 = 70 (&le;100, sisa 30 = s<sub>1</sub>); tukang: 3(0)+2(50)+20 = 120 (&le;120, sisa 0); finishing: 0+50+2(20) = 90 (&le;90, sisa 0). Latihan: verifikasi EX 3 (x<sub>1</sub>=0, x<sub>2</sub>=10, x<sub>3</sub>=20/3, Z=70).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian keoptimalan tanda baris Z (Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan laporan hasil sebelum masuk ke variasi peubah buatan di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan substitusi balik karena merasa sudah teliti selama iterasi.</p>
  </details>

  <details>
  <summary><h3>E. Membaca indikasi kasus khusus dari tabel akhir</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana optimum tunggal, banyak solusi, dan solusi tak terbatas terbaca cepat pada tabel penutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengklasifikasikan keluaran akhir tabel Simplex secara lengkap (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimum tunggal: semua z<sub>j</sub> nonbasis &gt; 0 dan RHS &ge; 0.</li>
    <li>Banyak penyelesaian: minimal satu z<sub>j</sub> nonbasis = 0.</li>
    <li>Tak terbatas: berhenti di tengah iterasi karena semua a<sub>ik</sub> &le; 0 pada kolom kunci.</li>
    <li>Tidak layak: peubah buatan masih positif di basis pada akhir proses (dibahas Bab 10–12).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat kemungkinan keluaran akhir metode Simplex memetakan persis empat status program linear di Buku 16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan baris 'Status Solusi' pada akhir setiap jawaban Simplex.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model EX 1, kedua nonbasis s<sub>2</sub>=3/2 dan s<sub>3</sub>=1 bernilai positif sehingga statusnya Optimum Tunggal. Pada model mebel, nonbasis x<sub>1</sub>=50/3, s<sub>2</sub>=350/3, dan s<sub>3</sub>=200/3 semuanya positif sehingga juga Optimum Tunggal. Latihan: sebutkan syarat tabel akhir untuk status Banyak Penyelesaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian deteksi ketidaklayakan dibahas khusus pada Bab 10 sampai Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian Simplex standar (Bab 1–9) dan membuka rangkaian varian (Bab 10–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan status degenerasi (ada RHS = 0) dengan ketidaklayakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Peubah buatan pada minimisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa masalah berkendala &ge; atau = tidak memiliki basis identitas awal alami dan bagaimana peubah buatan (artificial variable) menyelesaikan masalah inisialisasi tersebut.</p>

  <details>
  <summary><h3>A. Mengapa kendala &ge; dan = tidak punya basis awal alami</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan titik asal x = 0 ketika kendala berbentuk kebutuhan minimum (&ge;) atau persamaan (=) dengan RHS positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengidentifikasi baris kendala mana yang membutuhkan peubah buatan (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kendala &le; dengan b<sub>i</sub> &ge; 0, menetapkan x = 0 menghasilkan s<sub>i</sub> = b<sub>i</sub> &ge; 0 (layak).</li>
    <li>Pada kendala &ge; dengan b<sub>i</sub> &gt; 0, menetapkan x = 0 menghasilkan -e<sub>i</sub> = b<sub>i</sub> &rarr; e<sub>i</sub> = -b<sub>i</sub> &lt; 0 (tidak layak!).</li>
    <li>Pada kendala = dengan b<sub>i</sub> &gt; 0, tidak ada variabel slack sehingga tidak terbentuk kolom identitas.</li>
    <li>Solusi: tambahkan variabel buatan sementara R<sub>i</sub> &ge; 0 (atau A<sub>i</sub> &ge; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala &ge;: &sum; a<sub>ij</sub>x<sub>j</sub> - e<sub>i</sub> + R<sub>i</sub> = b<sub>i</sub>. Kendala =: &sum; a<sub>ij</sub>x<sub>j</sub> + R<sub>i</sub> = b<sub>i</sub>, dengan R<sub>i</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda bintang pada setiap kendala &ge; dan = setelah b<sub>i</sub> dipastikan &ge; 0; tambahkan tepat satu peubah buatan +R<sub>i</sub> pada tiap kendala bertanda tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada masalah minimisasi: Min Z = 4x<sub>1</sub> + x<sub>2</sub> dengan kendala 3x<sub>1</sub> + x<sub>2</sub> = 3, 4x<sub>1</sub> + 3x<sub>2</sub> &ge; 6, dan x<sub>1</sub> + 2x<sub>2</sub> &le; 4 (x<sub>1</sub>, x<sub>2</sub> &ge; 0). Kendala 1 perlu +R<sub>1</sub>, kendala 2 perlu -e<sub>2</sub> + R<sub>2</sub>, dan kendala 3 cukup +s<sub>3</sub>. Latihan: tentukan variabel tambahan pada sistem 2x<sub>1</sub> + x<sub>2</sub> &ge; 8 dan x<sub>1</sub> + x<sub>2</sub> = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kebutuhan inisialisasi; algoritma penyelesaiannya dibahas di Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung materi variabel surplus Bab 2C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan peubah buatan ke kendala &le; yang sebenarnya sudah memiliki variabel slack positif.</p>
  </details>

  <details>
  <summary><h3>B. Arti sementara peubah buatan (bukan variabel nyata)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa peubah buatan hanya alat bantu aljabar untuk memulai tabel awal dan wajib bernilai nol pada solusi layak sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan syarat mutlak agar solusi yang memuat peubah buatan kembali layak terhadap soal asli (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah buatan R<sub>i</sub> tidak mempunyai makna fisik di dunia nyata.</li>
    <li>Jika R<sub>i</sub> &gt; 0 pada solusi akhir, berarti kendala ke-i pada soal asli masih dilanggar.</li>
    <li>Oleh karena itu, metode Dua Fase maupun Penalti Besar memaksa seluruh R<sub>i</sub> turun ke 0.</li>
    <li>Setelah R<sub>i</sub> keluar dari basis, nilainya tetap 0 dan dapat diabaikan atau dihapus di fase lanjut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi sistem berpeubah buatan layak terhadap model asli jika dan hanya jika R<sub>i</sub> = 0 untuk seluruh i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali selesai membaca tabel akhir, periksa kolom VB terhadap seluruh R<sub>i</sub>; pastikan tidak ada R<sub>i</sub> bernilai positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika persamaan kendala 2 adalah 4x<sub>1</sub> + 3x<sub>2</sub> - e<sub>2</sub> + R<sub>2</sub> = 6 dan solusi memberi x<sub>1</sub> = 0, x<sub>2</sub> = 1, e<sub>2</sub> = 0, R<sub>2</sub> = 3, maka ruas kiri kendala asli baru bernilai 3 (&lt; 6), sehingga tidak layak. Latihan: berapa nilai x<sub>1</sub> dan x<sub>2</sub> minimum pada 4x<sub>1</sub> + 3x<sub>2</sub> &ge; 6 agar R<sub>2</sub> = 0?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup eliminasi baris buatan secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep inti bersama bagi Bab 11 (Dua Fase) dan Bab 12 (Penalti Besar).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai R<sub>i</sub> &gt; 0 seolah-olah merupakan variabel produksi atau kelebihan bahan baku.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun basis awal campuran (slack dan peubah buatan)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana matriks identitas awal terbentuk dari gabungan kolom slack (kendala &le;) dan kolom buatan (kendala &ge; dan =).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menuliskan daftar VB awal campuran dengan tepat (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap baris kendala wajib menyumbang tepat satu kolom identitas ke basis awal.</li>
    <li>Baris &le; menyumbang slack s<sub>i</sub>.</li>
    <li>Baris &ge; dan = menyumbang peubah buatan R<sub>i</sub>.</li>
    <li>Variabel surplus e<sub>i</sub> selalu berstatus nonbasis (bernilai 0) pada tabel awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan basis awal campuran VB<sup>(0)</sup> memiliki tepat m variabel, berisi gabungan s<sub>i</sub> untuk baris &le; dan R<sub>i</sub> untuk baris &ge; atau =.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu per satu tiap baris: baris 1 pakai apa, baris 2 pakai apa, ..., sampai baris m; pastikan tidak ada baris yang kosong maupun ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Min Z = 4x<sub>1</sub> + x<sub>2</sub> dengan 3x<sub>1</sub> + x<sub>2</sub> + R<sub>1</sub> = 3, 4x<sub>1</sub> + 3x<sub>2</sub> - e<sub>2</sub> + R<sub>2</sub> = 6, dan x<sub>1</sub> + 2x<sub>2</sub> + s<sub>3</sub> = 4, himpunan basis awal adalah VB<sup>(0)</sup> = (R<sub>1</sub>, R<sub>2</sub>, s<sub>3</sub>) dengan nilai awal (3, 6, 4). Latihan: tentukan VB<sup>(0)</sup> untuk sistem dua kendala &ge; dan satu kendala &le;.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penyusunan tabel awal; penentuan baris tujuan dibahas di Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kerangka tabel untuk kedua metode varian di bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan variabel surplus e<sub>2</sub> ke dalam VB awal menggantikan R<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Mendeteksi ketidaklayakan (infeasibility) lewat peubah buatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tanda pasti bahwa suatu program linear tidak memiliki solusi layak sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan tabel optimal yang layak dari tabel yang membuktikan ketidaklayakan (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma telah mencapai kondisi optimal (semua kriteria berhenti terpenuhi).</li>
    <li>Namun minimal satu peubah buatan R<sub>i</sub> masih berada di basis dengan nilai RHS &gt; 0.</li>
    <li>Artinya tidak mungkin menekan seluruh R<sub>i</sub> ke nol tanpa melanggar kendala lain.</li>
    <li>Simpulan: daerah layak kosong (infeasible), sejalan dengan Buku 16 Bab 7.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Program linear tidak layak apabila pada solusi optimal masalah berpeubah buatan masih terdapat R<sub>i</sub>* &gt; 0 untuk minimal satu i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa daftar VB akhir: jika ada R<sub>i</sub> dengan RHS &gt; 0 setelah kriteria berhenti tercapai, tulis 'Model Tidak Layak (Infeasible)'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan sistem memuat kendala x<sub>1</sub> + x<sub>2</sub> &le; 4 (s<sub>1</sub>) dan x<sub>1</sub> + x<sub>2</sub> &ge; 7 (-e<sub>2</sub> + R<sub>2</sub>). Nilai minimum R<sub>2</sub> yang bisa dicapai adalah 3 (&gt; 0), sehingga terbukti tidak ada pasangan (x<sub>1</sub>, x<sub>2</sub>) yang memenuhi kedua kendala secara bersamaan. Latihan: kaitkan hasil R<sub>2</sub> = 3 ini dengan jarak vertikal kedua garis pada Buku 16 Bab 7B.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konfirmasi konseptual sebelum dieksekusi di Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan aljabar lengkap dari kasus daerah kosong Buku 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap peubah buatan bernilai 0 di basis (degenerasi) juga otomatis berarti tidak layak.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan sekilas metode Dua Fase dan Penalti Besar</h3></summary>
  <p><strong>Catatan:</strong> Memberi orientasi pilihan antara dua metode utama untuk menangani peubah buatan sebelum mempelajari masing-masing secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyebutkan perbedaan prinsip kerja serta kelebihan masing-masing metode (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua Fase: memisahkan tugas menjadi Fase I (minimalkan jumlah R<sub>i</sub> ke 0) dan Fase II (optimalkan Z asli).</li>
    <li>Penalti Besar (Big-M): menggabungkan semuanya dalam satu tabel dengan bobot penalti M sangat besar pada R<sub>i</sub>.</li>
    <li>Dua Fase lebih aman untuk hitungan tangan dan komputer karena bebas dari konstanta simbolik M.</li>
    <li>Penalti Besar ringkas untuk soal kecil karena hanya membutuhkan satu rangkaian tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua Fase meminimumkan r = &sum; R<sub>i</sub> di Fase I; Penalti Besar meminimumkan Z + M &sum; R<sub>i</sub> (atau memaksimumkan Z - M &sum; R<sub>i</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Dua Fase bila soal memiliki banyak peubah buatan atau dikerjakan dengan perangkat lunak; pilih Penalti Besar untuk soal pengantar singkat dengan 1–2 peubah buatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem dengan dua peubah buatan R<sub>1</sub> dan R<sub>2</sub>, fungsi tujuan Fase I sederhana: Min r = R<sub>1</sub> + R<sub>2</sub> (tanpa parameter M), sedangkan Penalti Besar memakai Min Z = 4x<sub>1</sub> + x<sub>2</sub> + MR<sub>1</sub> + MR<sub>2</sub>. Latihan: sebutkan satu risiko aritmetika saat menggunakan simbol M secara manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian langkah tiap metode dibahas penuh pada Bab 11 dan Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi dua bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan koefisien simbol M ke dalam tabel Fase I metode Dua Fase.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Metode dua fase</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas prosedur lengkap metode Dua Fase (Two-Phase Simplex) untuk memisahkan pencarian solusi layak awal (Fase I) dari pengoptimalan fungsi tujuan asli (Fase II).</p>

  <details>
  <summary><h3>A. Menyusun fungsi tujuan Fase I untuk meminimalkan jumlah peubah buatan</h3></summary>
  <p><strong>Catatan:</strong> Mengonstruksi fungsi bantu Fase I tanpa melibatkan koefisien fungsi tujuan asli sedikit pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membentuk persamaan baris W Fase I dan mengeliminasi peubah buatan dari baris tersebut (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tujuan Fase I: Min r = &sum; R<sub>i</sub> (ekuivalen Maks W = -&sum; R<sub>i</sub>).</li>
    <li>Tulis persamaan awal W + R<sub>1</sub> + R<sub>2</sub> + ... = 0.</li>
    <li>Kurangkan seluruh baris kendala yang memuat R<sub>i</sub> agar koefisien VB buatan di baris W menjadi tepat 0.</li>
    <li>RHS baris W awal bernilai negatif sebesar -(&sum; b<sub>i</sub> buatan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap baris buatan B<sub>i</sub>: W<sup>awal</sup> = (0, ..., 0, 1<sub>R</sub>, ..., 0) - &sum;<sub>i &isin; buatan</sub> B<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan penyesuaian baris W sebelum memulai iterasi Fase I agar tabel memenuhi bentuk kanonik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Min Z = 4x<sub>1</sub> + x<sub>2</sub> (3x<sub>1</sub>+x<sub>2</sub>+R<sub>1</sub>=3, 4x<sub>1</sub>+3x<sub>2</sub>-e<sub>2</sub>+R<sub>2</sub>=6, x<sub>1</sub>+2x<sub>2</sub>+s<sub>3</sub>=4), kurangkan baris R<sub>1</sub> dan R<sub>2</sub> dari W + R<sub>1</sub> + R<sub>2</sub> = 0. Diperoleh baris W: [-7, -4, 1, 0, 0, 0 | -9]. Latihan: bentuk baris W awal bila kendalanya hanya 2x<sub>1</sub> + x<sub>2</sub> - e<sub>1</sub> + R<sub>1</sub> = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasuki tahap penghapusan kolom buatan untuk Fase II.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep peubah buatan dari Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai iterasi Fase I saat koefisien R<sub>1</sub> dan R<sub>2</sub> di baris W masih bernilai +1.</p>
  </details>

  <details>
  <summary><h3>B. Menjalankan iterasi Fase I hingga W optimal</h3></summary>
  <p><strong>Catatan:</strong> Melakukan iterasi pivot Simplex standar pada baris W sampai tidak ada koefisien negatif tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menuntaskan iterasi Fase I dan membaca nilai optimum W* dengan tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan aturan kolom kunci paling negatif dan rasio positif terkecil seperti Bab 4–6.</li>
    <li>Tujuan Fase I selalu mencapai W* = 0 (artinya seluruh R<sub>i</sub> = 0).</li>
    <li>Pada tiap iterasi, nilai W naik mendekati 0 (misalnya -9 &rarr; -2 &rarr; 0).</li>
    <li>Setiap peubah buatan yang sudah keluar dari basis boleh diabaikan saat memilih kolom kunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fase I berakhir saat semua koefisien nonbasis di baris W bernilai &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai RHS baris W saat berhenti: jika W* = 0 lanjut ke Fase II; jika W* &lt; 0 (r* &gt; 0) berhenti karena tidak layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lanjutan contoh subbab A: Iterasi 0 (basis R<sub>1</sub>, R<sub>2</sub>, s<sub>3</sub>; W=-9) pivot x<sub>1</sub> masuk, R<sub>1</sub> keluar (elem 3, rasio 1) memberi x<sub>1</sub>=1, R<sub>2</sub>=2, s<sub>3</sub>=3, W=-2. Iterasi 1 (urutan kolom x<sub>1</sub>, x<sub>2</sub>, e<sub>2</sub>, s<sub>3</sub>, R<sub>1</sub>, R<sub>2</sub> | RHS; baris W [0, -5/3, 1, 0, 7/3, 0 | -2]) pivot x<sub>2</sub> masuk, R<sub>2</sub> keluar (elem 5/3, rasio 6/5) memberi x<sub>1</sub>=3/5, x<sub>2</sub>=6/5, s<sub>3</sub>=1, W=0! Latihan: verifikasi bahwa 3(3/5)+6/5 = 3 dan 4(3/5)+3(6/5) = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada Fase I tanpa kasus khusus peubah buatan tersisa nol di basis (dibahas di subbab E).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan penuh siklus pivot Bab 4 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan Fase I saat W = 0 tercapai padahal masih ada koefisien negatif yang belum diperiksa.</p>
  </details>

  <details>
  <summary><h3>C. Menguji kelayakan dan transisi ke Fase II</h3></summary>
  <p><strong>Catatan:</strong> Membuang seluruh kolom peubah buatan setelah W* = 0 dan memasukkan kembali fungsi tujuan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyiapkan tabel awal Fase II secara akurat termasuk mengeliminasi koefisien VB di baris Z asli (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hapus seluruh kolom R<sub>i</sub> dari tabel akhir Fase I.</li>
    <li>Pertahankan nilai koefisien x<sub>j</sub>, slack, surplus, dan RHS beserta himpunan VB yang baru.</li>
    <li>Ganti baris W dengan persamaan fungsi tujuan asli (Maks Z' = -Z untuk minimisasi).</li>
    <li>Eliminasi koefisien variabel basis di baris Z' agar kembali bernilai 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika basis akhir Fase I memuat x<sub>1</sub> dan x<sub>2</sub> dengan baris Z' + c<sub>1</sub>x<sub>1</sub> + c<sub>2</sub>x<sub>2</sub> = 0, kurangkan c<sub>1</sub>B<sub>x1</sub> + c<sub>2</sub>B<sub>x2</sub> dari baris Z'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang tabel Fase II tanpa kolom R<sub>i</sub>, tulis baris tujuan asli, lalu nolkan kolom VB sebelum menguji keoptimalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari akhir Fase I (basis x<sub>1</sub>=3/5, x<sub>2</sub>=6/5, s<sub>3</sub>=1), hapus kolom R<sub>1</sub>, R<sub>2</sub>. Masukkan baris tujuan asli Min Z = 4x<sub>1</sub> + x<sub>2</sub> dalam bentuk Maks Z' = -4x<sub>1</sub> - x<sub>2</sub>, yakni Z' + 4x<sub>1</sub> + x<sub>2</sub> = 0. Kurangkan 4 &times; baris x<sub>1</sub> dan 1 &times; baris x<sub>2</sub>, diperoleh baris Z' awal Fase II: [0, 0, -1/5, 0 | -18/5]. Latihan: cek bahwa Z = 4(3/5) + 6/5 = 18/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada peubah buatan berstatus degenerasi nol di basis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan inti antara Fase I dan penyelesaian akhir di subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan koefisien x<sub>1</sub> dan x<sub>2</sub> di baris Z' tetap 4 dan 1 tanpa dinolkan terhadap baris basis.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan Fase II hingga optimum sejati</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan iterasi Simplex standar pada tabel Fase II hingga seluruh baris Z' nonnegatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyelesaikan Fase II dan mengembalikan tanda Z* untuk masalah minimisasi (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lanjutkan memilih kolom kunci paling negatif pada baris Z'.</li>
    <li>Hitung rasio positif terkecil dan lakukan eliminasi Gauss-Jordan seperti biasa.</li>
    <li>Berhenti saat seluruh koefisien nonbasis di baris Z' bernilai &ge; 0.</li>
    <li>Kembalikan nilai minimisasi Z* = -(RHS baris Z').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akhir Fase II: Z'* = -Z*, sehingga untuk Min Z diperoleh Z* = -Z'*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah optimal, lakukan substitusi akhir ke fungsi tujuan dan semua kendala asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lanjutan contoh subbab C: pada baris Z' [0, 0, -1/5, 0 | -18/5], kolom kunci adalah e<sub>2</sub> (-1/5). Pada kolom e<sub>2</sub> ([1/5, -3/5, 1]<sup>T</sup>), rasio positifnya adalah baris x<sub>1</sub> (3) dan baris s<sub>3</sub> (1). Pivot e<sub>2</sub> masuk, s<sub>3</sub> keluar (elem 1), memberi basis optimal x<sub>1</sub>=2/5, x<sub>2</sub>=9/5, e<sub>2</sub>=1, dan baris Z' [0, 0, 0, 1/5 | -17/5]. Maka Min Z* = 17/5 = 3,4! Latihan: cek kendala asli 3(2/5)+9/5, 4(2/5)+3(9/5), dan 2/5+2(9/5).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus standar dengan satu iterasi Fase II.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh alur metode Dua Fase dari awal sampai jawaban akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda -17/5 menjadi +17/5 saat melaporkan nilai minimum biaya.</p>
  </details>

  <details>
  <summary><h3>E. Menangani peubah buatan bernilai nol di basis akhir Fase I</h3></summary>
  <p><strong>Catatan:</strong> Memberi catatan ringkas tentang situasi langka ketika W* = 0 tercapai tetapi masih ada satu R<sub>i</sub> = 0 di kolom VB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mengetahui aturan dasar penanganan kendala redundan saat R<sub>i</sub> = 0 tersisa di akhir Fase I (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>W* = 0 berarti solusi tetap LAYAK walaupun R<sub>i</sub> masih tercantum di VB dengan RHS = 0.</li>
    <li>Jika ada koefisien non-nol pada baris R<sub>i</sub> di kolom variabel asli, pivot keluar R<sub>i</sub> (degenerasi).</li>
    <li>Jika seluruh koefisien variabel asli di baris R<sub>i</sub> nol, baris tersebut redundan dan boleh dibuang.</li>
    <li>Pada praktik pengantar, kasus ini jarang muncul tetapi penting dikenali agar tidak salah tafsir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat ketidaklayakan adalah W* &lt; 0 (R<sub>i</sub> &gt; 0), bukan sekadar keberadaan nama R<sub>i</sub> di kolom VB dengan nilai 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa RHS baris R<sub>i</sub> terlebih dahulu sebelum menyatakan tidak layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika akhir Fase I memberi VB = (x<sub>1</sub>=2, R<sub>2</sub>=0) dengan W* = 0, jangan simpulkan tidak layak; cek baris R<sub>2</sub> apakah redundan (0x<sub>1</sub> + 0x<sub>2</sub> = 0) atau dapat dipivot keluar. Latihan: bedakan kasus (R<sub>2</sub>=0, W*=0) dengan (R<sub>2</sub>=2, W*=-2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual tanpa pembuktian aljabar matriks rank.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum membandingkan dengan metode Penalti Besar di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan model tidak layak hanya karena masih melihat nama R<sub>2</sub> pada kolom VB padahal nilainya 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Metode penalti besar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan metode Penalti Besar (Big-M Method) yang menggabungkan pembuangan peubah buatan dan pengoptimalan tujuan asli ke dalam satu rangkaian tabel menggunakan parameter penalti M.</p>

  <details>
  <summary><h3>A. Ide pemberian penalti M pada peubah buatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana biaya sangat besar +M (untuk minimisasi) atau -M (untuk maksimisasi) memaksa seluruh peubah buatan menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menambahkan suku penalti M ke fungsi tujuan dengan tanda yang benar (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk maksimisasi: kurangkan -MR<sub>i</sub> (Maks Z = c<sup>T</sup>x - M&sum; R<sub>i</sub>).</li>
    <li>Untuk minimisasi: tambahkan +MR<sub>i</sub> (Min Z = c<sup>T</sup>x + M&sum; R<sub>i</sub>).</li>
    <li>Bila minimisasi dikonversi ke Maks W = -Z: Maks W = -c<sup>T</sup>x - M&sum; R<sub>i</sub>.</li>
    <li>M diperlakukan sebagai bilangan positif sangat besar (lebih besar dari semua koefisien numerik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tujuan Big-M pada bentuk baku Maks W: Maks W = c'<sup>T</sup>x - M &sum; R<sub>i</sub>, dengan M &rarr; +&infin;.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa tanda penalti: pada bentuk maksimisasi apa pun, peubah buatan wajib merugikan tujuan (-MR<sub>i</sub>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Min Z = 4x<sub>1</sub> + x<sub>2</sub> (dari Bab 11) dengan peubah buatan R<sub>1</sub> dan R<sub>2</sub>: bentuk Big-M menjadi Min Z = 4x<sub>1</sub> + x<sub>2</sub> + MR<sub>1</sub> + MR<sub>2</sub>, atau dalam konversi maksimisasi Maks W = -4x<sub>1</sub> - x<sub>2</sub> - MR<sub>1</sub> - MR<sub>2</sub>. Latihan: tulis fungsi tujuan Big-M untuk Maks Z = 5x<sub>1</sub> + 3x<sub>2</sub> yang memuat satu peubah buatan R<sub>1</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>M diperlakukan secara simbolik (bukan angka konkret seperti 100 atau 1000).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif satu-tabel terhadap metode Dua Fase Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan +MR<sub>i</sub> pada masalah maksimisasi sehingga algoritma justru berusaha membesarkan peubah buatan.</p>
  </details>

  <details>
  <summary><h3>B. Mengeliminasi koefisien M dari kolom variabel basis awal</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan baris tujuan Big-M agar kolom peubah buatan R<sub>i</sub> bernilai 0 sebelum iterasi pertama dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu melakukan eliminasi awal baris Z/W dengan simbol M secara tepat (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis persamaan baris W: W + 4x<sub>1</sub> + x<sub>2</sub> + MR<sub>1</sub> + MR<sub>2</sub> = 0.</li>
    <li>Kurangkan M &times; (setiap baris kendala yang memuat R<sub>i</sub>).</li>
    <li>Pisahkan setiap entri baris W menjadi bagian angka dan bagian M: (a + bM).</li>
    <li>Pastikan seluruh kolom VB awal (termasuk R<sub>1</sub> dan R<sub>2</sub>) kini bernilai tepat 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W<sup>awal</sup> = W<sup>mentah</sup> - M &sum;<sub>i &isin; buatan</sub> B<sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis koefisien M dan koefisien konstanta dalam dua baris bantu tipis bila hitungan tangan mulai ramai agar tidak tertukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Min Z = 4x<sub>1</sub> + x<sub>2</sub> dengan R<sub>1</sub> (3x<sub>1</sub>+x<sub>2</sub>+R<sub>1</sub>=3) dan R<sub>2</sub> (4x<sub>1</sub>+3x<sub>2</sub>-e<sub>2</sub>+R<sub>2</sub>=6), kurangkan M&middot;B<sub>1</sub> dan M&middot;B<sub>2</sub> dari [4, 1, 0, 0, M, M | 0]. Diperoleh baris W awal: [4 - 7M, 1 - 4M, M, 0, 0, 0 | -9M]. Latihan: verifikasi bahwa kolom R<sub>1</sub> dan R<sub>2</sub> kini nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengganti M dengan bilangan numerik acak.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar langsung dengan eliminasi awal baris W Fase I pada Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan suku 4 - 7M menjadi -3M (mencampur konstanta dengan koefisien M).</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan ekspresi simbolik (a + bM) saat memilih kolom kunci</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan aturan urutan leksikografis ketika koefisien baris tujuan memuat parameter M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menentukan bilangan paling negatif di antara ekspresi berbentuk a + bM secara benar (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan koefisien M (nilai b) terlebih dahulu karena M sangat besar.</li>
    <li>Jika b<sub>1</sub> &lt; b<sub>2</sub>, maka a<sub>1</sub> + b<sub>1</sub>M &lt; a<sub>2</sub> + b<sub>2</sub>M tanpa mempedulikan a<sub>1</sub> dan a<sub>2</sub>.</li>
    <li>Jika b<sub>1</sub> = b<sub>2</sub>, baru bandingkan bagian konstanta a<sub>1</sub> vs a<sub>2</sub>.</li>
    <li>Suatu ekspresi negatif jika b &lt; 0, atau jika b = 0 dan a &lt; 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pembanding Big-M untuk M cukup besar: (a<sub>1</sub> + b<sub>1</sub>M) &lt; (a<sub>2</sub> + b<sub>2</sub>M) &hArr; (b<sub>1</sub> &lt; b<sub>2</sub>) atau (b<sub>1</sub> = b<sub>2</sub> dan a<sub>1</sub> &lt; a<sub>2</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat koefisien M terlebih dahulu di setiap sel baris W; hanya bila semua koefisien M sudah &ge; 0 barulah periksa konstanta negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di antara (4 - 7M), (1 - 4M), dan (M), koefisien M terkecil adalah -7 pada kolom x<sub>1</sub>, sehingga x<sub>1</sub> masuk! Contoh lain: antara (-2 - 3M) dan (100 - 5M), yang lebih negatif adalah (100 - 5M) karena -5 &lt; -3. Latihan: urutkan (-5 + 0M), (2 - M), dan (0 + 3M) dari paling negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan simbolik M.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan kunci dalam mengoperasikan tabel Big-M.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti M dengan angka kecil seperti M = 10 sehingga perbandingan (a + bM) menghasilkan pilihan kolom salah.</p>
  </details>

  <details>
  <summary><h3>D. Menelusuri iterasi Big-M sampai optimum tercapai</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa metode Penalti Besar menghasilkan jawaban yang persis sama dengan metode Dua Fase pada contoh yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyelesaikan seluruh iterasi Big-M dan memverifikasi bahwa semua simbol M hilang di akhir solusi layak (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi 0 (R<sub>1</sub>, R<sub>2</sub>, s<sub>3</sub>): x<sub>1</sub> masuk, R<sub>1</sub> keluar (elem 3, rasio 1).</li>
    <li>Iterasi 1 (x<sub>1</sub>, R<sub>2</sub>, s<sub>3</sub>): x<sub>2</sub> masuk, R<sub>2</sub> keluar (elem 5/3, rasio 6/5).</li>
    <li>Iterasi 2 (x<sub>1</sub>, x<sub>2</sub>, s<sub>3</sub>): seluruh R keluar; baris W memberi -1/5 pada e<sub>2</sub>, e<sub>2</sub> masuk, s<sub>3</sub> keluar.</li>
    <li>Iterasi 3 (x<sub>1</sub>, x<sub>2</sub>, e<sub>2</sub>): baris W optimal (kolom x<sub>1</sub>, x<sub>2</sub>, e<sub>2</sub>, s<sub>3</sub>, R<sub>1</sub>, R<sub>2</sub> | RHS) [0, 0, 0, 1/5, M - 7/5, M | -17/5].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah seluruh peubah buatan keluar dari basis, koefisien M pada kolom variabel asli dan RHS baris W selalu tepat 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek baris W akhir: pada kolom x, e, s, dan RHS tidak boleh ada M tersisa; jika optimal dan R<sub>i</sub> = 0, baca Min Z* = -RHS<sub>W</sub>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir iterasi 3 contoh Bab 11–12, diperoleh VB: x<sub>1</sub> = 2/5, x<sub>2</sub> = 9/5, e<sub>2</sub> = 1, dan Min Z* = 17/5 = 3,4 (identik dengan Dua Fase!). Perhatikan koefisien kolom R<sub>1</sub> dan R<sub>2</sub> di baris W akhir bernilai positif (M - 7/5 &gt; 0 dan M &gt; 0). Latihan: sebutkan perbedaan jumlah tabel antara Dua Fase dan Big-M pada contoh ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup implementasi numerik perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan bukti konsistensi langsung terhadap Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan tabel Big-M saat masih ada -1/5 pada kolom e<sub>2</sub> hanya karena seluruh suku M sudah hilang.</p>
  </details>

  <details>
  <summary><h3>E. Deteksi ketidaklayakan dan risiko numerik Big-M</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapan Big-M gagal secara numerik di komputer dibanding Dua Fase dan cara mengenali ketidaklayakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyimpulkan ketidaklayakan dari adanya suku M pada RHS akhir dan memilih metode yang tepat (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika seluruh kriteria berhenti terpenuhi tetapi RHS baris W akhir masih memuat -kM (k &gt; 0), model tidak layak.</li>
    <li>Pada komputer, nilai M terlalu kecil (misalnya 100) bisa mengalahkan biaya asli secara salah.</li>
    <li>Nilai M terlalu besar (misalnya 10<sup>12</sup>) bisa menimbulkan galat pembulatan titik kambang.</li>
    <li>Karena itu, buku teks modern dan perangkat lunak mengutamakan metode Dua Fase.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel optimal Big-M untuk Maks W = -Z - M&sum; R<sub>i</sub>, adanya suku -kM (k &gt; 0) pada RHS menunjukkan &sum; R<sub>i</sub>* = k &gt; 0 (infeasible).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap tugas pemrograman atau soal lebih dari 2 peubah buatan, prioritaskan metode Dua Fase (Bab 11).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah model minimisasi biaya satuan 5.000 menggunakan Big-M numerik M = 1.000, algoritma dapat memilih membiarkan R<sub>1</sub> &gt; 0 agar 'lebih murah' daripada memenuhi kendala asli! Latihan: jelaskan mengapa metode Dua Fase kebal terhadap kesalahan pemilihan M tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup rangkaian varian peubah buatan sebelum masuk ke kesalahan umum (Bab 13).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi taksonomi perbandingan metode dari Bab 10E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai M numerik berapa pun selalu aman untuk segala skala biaya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum Simplex</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan paling sering dalam penerapan metode Simplex standar, Dua Fase, dan Penalti Besar beserta prosedur pencegahannya.</p>

  <details>
  <summary><h3>A. Salah tanda pada baris Z awal atau konversi minimisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kekeliruan refleks menyalin koefisien laba apa adanya ke baris Z tanpa membalik tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi dan memperbaiki kesalahan tanda baris tujuan sebelum iterasi pertama dimulai (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris Z - cx = 0 wajib memuat -3 dan -5, bukan +3 dan +5.</li>
    <li>Pada konversi Min Z ke Maks W = -Z, balik tanda seluruh c<sub>j</sub> dulu baru pindahkan ke ruas kiri.</li>
    <li>Membalik tanda secara ganda (minus jadi plus lalu lupa membalik lagi) membalik arah optimasi.</li>
    <li>Cara cek cepat: uji satu titik layak awal dengan menaikkan x<sub>1</sub> dari 0 ke 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konvensi baris Z: Maks Z = &sum; c<sub>j</sub>x<sub>j</sub> &hArr; Z - &sum; c<sub>j</sub>x<sub>j</sub> = 0; Min Z = &sum; c<sub>j</sub>x<sub>j</sub> &hArr; Maks W = -&sum; c<sub>j</sub>x<sub>j</sub> &hArr; W + &sum; c<sub>j</sub>x<sub>j</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan Z asli di baris atas kertas, lalu pindahkan suku satu per satu dengan tanda berlawanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Min Z = 4x<sub>1</sub> + x<sub>2</sub>, langkah benar: Maks W = -4x<sub>1</sub> - x<sub>2</sub> &rarr; W + 4x<sub>1</sub> + x<sub>2</sub> = 0. Jika seseorang menulis W - 4x<sub>1</sub> - x<sub>2</sub> = 0, algoritma malah memaksimalkan biaya! Latihan: perbaiki kesalahan bila Maks Z = 60x<sub>1</sub> + 40x<sub>2</sub> tertulis dengan baris Z [+60, +40, 0, 0 | 0].</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konvensi baris Z - cx = 0 yang digunakan sepanjang buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulas kembali aturan Bab 2E dan Bab 4B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap tabel awal optimal hanya karena tidak melihat angka minus pada baris Z yang salah tanda.</p>
  </details>

  <details>
  <summary><h3>B. Memilih rasio nol atau negatif secara keliru saat uji rasio</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti dua kekeliruan berlawanan: memilih rasio negatif sebagai nilai minimum, atau malah membuang rasio nol yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memisahkan baris penyebut &le; 0 dari baris rasio nol (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio hanya dihitung bila penyebut a<sub>ik</sub> &gt; 0 ketat.</li>
    <li>Penyebut a<sub>ik</sub> &le; 0 selalu diabaikan (walau RHS-nya positif maupun nol).</li>
    <li>Penyebut a<sub>ik</sub> &gt; 0 dengan RHS = 0 memberi rasio 0 yang SAH dan wajib ikut bersaing.</li>
    <li>Memilih rasio negatif merusak kelayakan tabel (RHS menjadi negatif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kandidat baris kunci: I<sup>+</sup> = {i &isin; {1, ..., m} : a<sub>ik</sub> &gt; 0}. Nilai rasio boleh 0 jika RHS<sub>i</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda penyebut kolom kunci DULU sebelum membagi RHS; hanya baris bertanda '+' di kolom kunci yang dihitung rasionya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan kolom kunci berisi [-2, 0, 3, 2]<sup>T</sup> dan RHS berisi [4, 5, 0, 8]<sup>T</sup>. Baris 1 dan 2 diabaikan (penyebut &le; 0). Baris 3 valid dengan rasio 0/3 = 0. Baris 4 valid dengan rasio 8/2 = 4. Jadi baris kunci wajib baris 3 (rasio 0). Latihan: tentukan baris kunci untuk kolom kunci [1, -4, 2]<sup>T</sup> dan RHS [6, 2, 10]<sup>T</sup>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencegahan siklus degenerasi tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat prosedur Bab 5B dan Bab 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rasio -2 sebagai pemenang atau melewati baris berasio 0 dan memilih baris berasio 4.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan baris kunci lama saat eliminasi Gauss-Jordan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mengalikan koefisien dengan baris kunci lama gagal mengenolkan elemen kolom kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi segera kesalahan baris acuan dalam operasi Gauss-Jordan (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan wajib: normalkan baris kunci dulu (B<sub>r</sub><sup>baru</sup> = B<sub>r</sub><sup>lama</sup> / a<sub>rk</sub>).</li>
    <li>Seluruh baris lain (termasuk baris Z) wajib mengacu pada B<sub>r</sub><sup>baru</sup>, BUKAN B<sub>r</sub><sup>lama</sup>.</li>
    <li>Cek cepat: elemen di kolom kunci untuk semua baris non-pivot wajib menjadi tepat 0.</li>
    <li>Jika elemen kolom kunci tidak menjadi nol, ulangi perhitungan baris tersebut saja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B<sub>i</sub><sup>baru</sup> = B<sub>i</sub><sup>lama</sup> - a<sub>ik</sub><sup>lama</sup> &middot; B<sub>r</sub><sup>baru</sup> (bukan B<sub>r</sub><sup>lama</sup>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret tipis baris kunci lama setelah B<sub>r</sub><sup>baru</sup> selesai ditulis agar mata tidak salah merujuk baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 Maks Z = 3x<sub>1</sub> + 5x<sub>2</sub>, baris s<sub>2</sub> lama [0, 2, 0, 1, 0 | 12] menghasilkan B<sub>2</sub><sup>baru</sup> = [0, 1, 0, 1/2, 0 | 6]. Saat memperbarui s<sub>3</sub> lama [3, 2, 0, 0, 1 | 18], pengurangan 2&middot;B<sub>2</sub><sup>baru</sup> memberi 2 - 2(1) = 0 di kolom x<sub>2</sub>. Jika memakai B<sub>2</sub><sup>lama</sup>, akan muncul 2 - 2(2) = -2 (salah!). Latihan: sebutkan baris mana yang dipakai untuk memperbarui baris Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pencegahan salah baris dalam hitungan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi operasi Bab 6B dan Bab 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus dengan benar tetapi salah menatap baris di atasnya saat mengalikan pecahan.</p>
  </details>

  <details>
  <summary><h3>D. Lupa membersihkan kolom VB sebelum memulai Dua Fase atau Big-M</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak fatal apabila koefisien R<sub>i</sub> atau variabel basis awal tidak dinolkan di baris W/Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mengaudit bentuk kanonik baris tujuan sebelum iterasi pertama Dua Fase dan Big-M (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam tabel awal Simplex yang sah, koefisien setiap VB di baris tujuan wajib tepat 0.</li>
    <li>Lupa mengeliminasi R<sub>i</sub> membuat kolom kunci pertama salah dipilih.</li>
    <li>Pada transisi Fase I ke Fase II, koefisien variabel basis baru di baris Z' juga wajib dinolkan.</li>
    <li>Cek selalu: nilai RHS baris W/Z awal harus cocok dengan substitusi VB awal ke fungsi tujuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap variabel basis b<sub>i</sub> &isin; VB, entri baris tujuan pada kolom b<sub>i</sub> wajib memenuhi z<sub>b<sub>i</sub></sub> = 0 sebelum uji keoptimalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu baris pemeriksaan tepat di bawah baris W/Z awal: 'Cek VB nol: OK'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada transisi Fase II contoh Bab 11C, basisnya adalah (x<sub>1</sub>=3/5, x<sub>2</sub>=6/5, s<sub>3</sub>=1) dan tujuan aslinya Maks Z' = -4x<sub>1</sub> - x<sub>2</sub>. Jika langsung memakai baris Z' [4, 1, 0, 0 | 0], kolom x<sub>1</sub> dan x<sub>2</sub> tidak nol dan RHS masih 0 padahal Z seharusnya -18/5. Setelah dinolkan menjadi [0, 0, -1/5, 0 | -18/5], tabel siap diiterasi. Latihan: cek substitusi -4(3/5) - 6/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada metode Dua Fase maupun Penalti Besar.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum jebakan tersering dari Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap tabel Fase II sudah optimal karena seluruh koefisien baris Z' mentah bernilai positif (+4, +1).</p>
  </details>

  <details>
  <summary><h3>E. Salah menafsirkan solusi pecahan dan lupa mengganti tanda akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan peserta didik untuk memverifikasi tanda Z* minimisasi dan menafsirkan variabel nonbasis bernilai 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun jawaban akhir yang bebas salah tanda maupun salah satuan (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada konversi Maks W = -Z, wajib kembalikan Z* = -W* di kalimat akhir.</li>
    <li>Variabel keputusan yang tidak ada di VB wajib dilaporkan bernilai 0, bukan diabaikan.</li>
    <li>Sertakan satuan asli (ribu rupiah, juta rupiah, jam, unit).</li>
    <li>Untuk barang utuh yang tidak terbagi, beri catatan pembulatan layak (jangan asal membulatkan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akhir harus lolos uji tanda (biaya nonnegatif, laba masuk akal) dan substitusi penuh ke soal asli.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang pertanyaan soal kalimat terakhir untuk mencocokkan apa yang ditanyakan sebelum menuliskan jawaban final.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 11–12, tabel akhir memberi RHS W = -17/5. Jawaban benar adalah Min Z* = 17/5 = 3,4 (bukan -3,4). Pada contoh EX 3 (Bab 14), x<sub>1</sub> tidak ada di VB sehingga x<sub>1</sub>* = 0, x<sub>2</sub>* = 10, x<sub>3</sub>* = 20/3, dan Z* = 70. Latihan: cek 4(0) + 3(10) + 6(20/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode pemrograman bilangan bulat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman pencegahan kesalahan sebelum latihan terpadu Bab 14 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai keuntungan negatif pada masalah minimisasi biaya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan dua iterasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan lengkap metode Simplex yang tepat selesai dalam dua iterasi untuk memantapkan kelancaran prosedur dari bentuk baku sampai pembacaan hasil akhir.</p>

  <details>
  <summary><h3>A. Latihan 1 (Persiapan dan iterasi 0): model tiga variabel dua kendala</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bentuk baku dan tabel awal untuk Maks Z = 4x<sub>1</sub> + 3x<sub>2</sub> + 6x<sub>3</sub> dengan kendala 3x<sub>1</sub> + x<sub>2</sub> + 3x<sub>3</sub> &le; 30 dan 2x<sub>1</sub> + 2x<sub>2</sub> + 3x<sub>3</sub> &le; 40.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membentuk tabel awal dan menentukan elemen pivot pertama secara mandiri (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan slack s<sub>1</sub> dan s<sub>2</sub> sehingga menjadi dua persamaan.</li>
    <li>Susun baris Z awal: [-4, -3, -6, 0, 0 | 0].</li>
    <li>Pilih kolom kunci paling negatif: x<sub>3</sub> (-6).</li>
    <li>Hitung rasio: baris s<sub>1</sub> = 30/3 = 10, baris s<sub>2</sub> = 40/3 &approx; 13,33; pilih s<sub>1</sub> keluar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku: Maks Z = 4x<sub>1</sub> + 3x<sub>2</sub> + 6x<sub>3</sub>; 3x<sub>1</sub> + x<sub>2</sub> + 3x<sub>3</sub> + s<sub>1</sub> = 30; 2x<sub>1</sub> + 2x<sub>2</sub> + 3x<sub>3</sub> + s<sub>2</sub> = 40.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tabel iterasi 0 rapi dengan kolom VB | x<sub>1</sub> | x<sub>2</sub> | x<sub>3</sub> | s<sub>1</sub> | s<sub>2</sub> | RHS | Rasio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 0 (basis s<sub>1</sub>=30, s<sub>2</sub>=40, Z=0), elemen pivot berada pada perpotongan baris s<sub>1</sub> dan kolom x<sub>3</sub> dengan nilai 3. Prediksi kenaikan Z: 0 + 6(10) = 60. Latihan: pastikan mengapa rasio baris s<sub>2</sub> adalah 40/3 dan bukan 40/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan data iterasi 1 dan 2 di subbab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Bab 2 sampai Bab 5 dalam satu soal baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih x<sub>1</sub> atau s<sub>2</sub> karena lupa membandingkan seluruh koefisien baris Z.</p>
  </details>

  <details>
  <summary><h3>B. Latihan 1 (Iterasi 1): pembaruan tabel dan pemilihan pivot kedua</h3></summary>
  <p><strong>Catatan:</strong> Melakukan eliminasi Gauss-Jordan untuk memasukkan x<sub>3</sub> menggantikan s<sub>1</sub> dan menguji keoptimalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyelesaikan seluruh baris tabel iterasi 1 dalam bentuk pecahan sederhana (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>B<sub>1</sub> baru (x<sub>3</sub>) = B<sub>1</sub> lama / 3 = [1, 1/3, 1, 1/3, 0 | 10].</li>
    <li>B<sub>2</sub> baru (s<sub>2</sub>) = B<sub>2</sub> lama - 3&middot;B<sub>1</sub> baru = [-1, 1, 0, -1, 1 | 10].</li>
    <li>Z baru = Z lama + 6&middot;B<sub>1</sub> baru = [2, -1, 0, 2, 0 | 60].</li>
    <li>Belum optimal karena koefisien x<sub>2</sub> masih -1 (&lt; 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis iterasi 1 adalah (x<sub>3</sub>, s<sub>2</sub>) dengan nilai x<sub>3</sub> = 10, s<sub>2</sub> = 10, x<sub>1</sub> = 0, x<sub>2</sub> = 0, dan Z = 60.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji rasio pada kolom x<sub>2</sub>: baris x<sub>3</sub> = 10/(1/3) = 30; baris s<sub>2</sub> = 10/1 = 10. Pilih s<sub>2</sub> keluar dengan elemen pivot 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa x<sub>1</sub> pada baris Z berubah dari -4 menjadi +2, sedangkan x<sub>2</sub> berubah dari -3 menjadi -1. Itulah sebabnya x<sub>2</sub> menjadi variabel masuk pada iterasi 2! Prediksi Z baru: 60 + 1(10) = 70. Latihan: audit keempat cek integritas pada tabel iterasi 1 ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan eliminasi satu iterasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio baris x<sub>3</sub> sebagai 10 &times; 1/3 = 10/3 alih-alih 10 / (1/3) = 30.</p>
  </details>

  <details>
  <summary><h3>C. Latihan 1 (Iterasi 2): tabel optimal dan verifikasi akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pivot kedua dengan elemen pivot 1 dan membaca solusi optimum lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyimpulkan hasil akhir optimum tunggal dan memverifikasi balik ke kendala asli (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>B<sub>2</sub> baru (x<sub>2</sub>) tetap [-1, 1, 0, -1, 1 | 10] karena elemen pivot = 1.</li>
    <li>B<sub>1</sub> baru (x<sub>3</sub>) = B<sub>1</sub> lama - (1/3)&middot;B<sub>2</sub> baru = [4/3, 0, 1, 2/3, -1/3 | 20/3].</li>
    <li>Z baru = Z lama + 1&middot;B<sub>2</sub> baru = [1, 0, 0, 1, 1 | 70].</li>
    <li>Seluruh koefisien baris Z nonnegatif dan semua nonbasis (x<sub>1</sub>, s<sub>1</sub>, s<sub>2</sub>) positif: optimum tunggal!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimal: x<sub>1</sub>* = 0, x<sub>2</sub>* = 10, x<sub>3</sub>* = 20/3, s<sub>1</sub>* = 0, s<sub>2</sub>* = 0, dan Z* = 70.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan balik ke fungsi tujuan dan kedua kendala asli untuk memastikan semua angka cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi: Z = 4(0) + 3(10) + 6(20/3) = 30 + 40 = 70 (cocok!); kendala 1: 0 + 10 + 20 = 30 (&le; 30, aktif); kendala 2: 0 + 20 + 20 = 40 (&le; 40, aktif). Latihan: catat nilai baris Z akhir pada kolom s<sub>1</sub> dan s<sub>2</sub>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sensitivitas nilai Z baru (Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan Latihan 1 dengan lengkap dan terverifikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 10 - (1/3)(10) sehingga menulis 29/3 alih-alih 20/3.</p>
  </details>

  <details>
  <summary><h3>D. Latihan 2: verifikasi silang model dua jenis sepatu (Buku 16)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ulang model sepatu dari Buku 16 menggunakan metode Simplex dua iterasi untuk membandingkan hasil dengan grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan bahwa metode grafis dan metode Simplex menghasilkan titik optimum yang identik (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi 0: (0, 0), s<sub>1</sub>=100, s<sub>2</sub>=80, Z=0; x<sub>1</sub> masuk, s<sub>1</sub> keluar (elem 2, rasio 50).</li>
    <li>Iterasi 1: (50, 0), s<sub>2</sub>=30, Z=3.000; x<sub>2</sub> masuk, s<sub>2</sub> keluar (elem 3/2, rasio 20).</li>
    <li>Iterasi 2: (40, 20), s<sub>1</sub>=0, s<sub>2</sub>=0, Z=3.200; baris Z [0, 0, 80/3, 20/3 | 3.200].</li>
    <li>Lintasan sudut (0,0) &rarr; (50,0) &rarr; (40,20) persis menelusuri tepi poligon layak Buku 16.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada n = 2, setiap iterasi Simplex berkorespondensi satu-satu dengan perpindahan ke titik sudut tetangga pada grafik Buku 16.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara paralel koordinat (x<sub>1</sub>, x<sub>2</sub>) pada akhir tiap iterasi dan cocokkan dengan label sudut A, B, C pada grafik Buku 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Iterasi 1 menghasilkan sudut B(50, 0) dengan Z = 3.000 ribu rupiah. Baris x<sub>1</sub> [1, 1/2, 1/2, 0 | 50] dan baris s<sub>2</sub> [0, 3/2, -1/2, 1 | 30] dengan Z [-0, -10, 30, 0 | 3.000]. Iterasi 2 memivot elemen 3/2 menghasilkan C(40, 20) dengan Z = 3.200 ribu rupiah. Latihan: hitung ulang rasio iterasi 1 baris x<sub>1</sub> (100) vs baris s<sub>2</sub> (20).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan kembali model sepatu untuk tujuan validasi silang dua metode.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 16 secara langsung ke Buku 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio baris x<sub>1</sub> adalah 50/(1/2) = 25 padahal 50 / (1/2) = 100.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mandiri singkat dua iterasi dengan kunci jawaban</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan satu soal latihan mandiri singkat dua iterasi agar peserta didik dapat menguji ketelitian tanpa melihat langkah penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memvalidasi kemampuan menyelesaikan soal dua iterasi dari awal hingga verifikasi akhir (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal: Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> dengan 2x<sub>1</sub> + x<sub>2</sub> &le; 16 dan x<sub>1</sub> + 2x<sub>2</sub> &le; 14 (x<sub>1</sub>, x<sub>2</sub> &ge; 0).</li>
    <li>Langkah cek iterasi 0: x<sub>1</sub> masuk, s<sub>1</sub> keluar (rasio 8).</li>
    <li>Langkah cek iterasi 1: x<sub>2</sub> masuk, s<sub>2</sub> keluar (rasio 4).</li>
    <li>Kunci jawaban akhir: x<sub>1</sub>* = 6, x<sub>2</sub>* = 4, s<sub>1</sub>* = 0, s<sub>2</sub>* = 0, Z* = 46.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci verifikasi: 2(6)+4 = 16, 6+2(4) = 14, dan Z = 5(6)+4(4) = 46.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan kedua iterasi di kertas terpisah, lalu cocokkan lintasan Z: 0 &rarr; 40 &rarr; 46.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris Z iterasi 1 seharusnya [0, -3/2, 5/2, 0 | 40] dan baris Z iterasi 2 optimal seharusnya [0, 0, 2, 1 | 46]. Latihan: sebutkan nilai koefisien slack akhir di baris Z (2 dan 1) untuk bekal Buku 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai evaluasi formatif sebelum naik ke latihan tiga iterasi di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di iterasi 1 (x<sub>1</sub>=8, Z=40) karena tidak melihat -3/2 pada kolom x<sub>2</sub>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan tiga iterasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih daya tahan perhitungan, kerapian tabel, dan ketelitian pecahan pada persoalan Simplex yang memerlukan tepat tiga iterasi hingga mencapai optimum.</p>

  <details>
  <summary><h3>A. Persiapan model dan iterasi 0</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tabel awal tiga variabel tiga kendala (Maks Z = 400x<sub>1</sub> + 300x<sub>2</sub> + 250x<sub>3</sub>) yang memerlukan tiga iterasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun tabel awal dan menentukan pivot pertama secara tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala: 2x<sub>1</sub> + x<sub>2</sub> + x<sub>3</sub> &le; 100 (K<sub>1</sub>), 3x<sub>1</sub> + 2x<sub>2</sub> + x<sub>3</sub> &le; 120 (K<sub>2</sub>), x<sub>1</sub> + x<sub>2</sub> + 2x<sub>3</sub> &le; 90 (K<sub>3</sub>).</li>
    <li>Tambahkan s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub> sehingga VB awal = (s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub>).</li>
    <li>Kolom kunci paling negatif: x<sub>1</sub> (-400).</li>
    <li>Rasio positif: s<sub>1</sub> = 100/2 = 50, s<sub>2</sub> = 120/3 = 40, s<sub>3</sub> = 90/1 = 90.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis iterasi 0: (s<sub>1</sub>=100, s<sub>2</sub>=120, s<sub>3</sub>=90) dengan Z = 0; pivot pertama x<sub>1</sub> masuk, s<sub>2</sub> keluar (elemen pivot 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat prediksi kenaikan Z: 0 + 400(40) = 16.000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris Z awal adalah [-400, -300, -250, 0, 0, 0 | 0]. Dengan memilih s<sub>2</sub> (rasio 40), seluruh sisa kapasitas tetap nonnegatif. Latihan: cek berapa nilai RHS s<sub>1</sub> bila salah memilih baris s<sub>3</sub> (rasio 90).</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan komputasi penuh diselesaikan bertahap pada subbab B–D.</p>
  <h4>Keterkaitan</h4>
  <p>Menaikkan tingkat kesulitan dari latihan dua iterasi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi baris s<sub>2</sub> hanya pada kolom x<sub>1</sub> dan RHS tanpa membagi kolom x<sub>2</sub>, x<sub>3</sub>, dan s<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Iterasi 1: munculnya pecahan berpenyebut tiga</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui seluruh baris setelah pivot pertama dan memilih kolom kunci kedua dari pecahan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membandingkan koefisien pecahan negatif pada baris Z dengan akurat (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris x<sub>1</sub> baru: [1, 2/3, 1/3, 0, 1/3, 0 | 40].</li>
    <li>Baris s<sub>1</sub> baru: [0, -1/3, 1/3, 1, -2/3, 0 | 20].</li>
    <li>Baris s<sub>3</sub> baru: [0, 1/3, 5/3, 0, -1/3, 1 | 50].</li>
    <li>Baris Z baru: [0, -100/3, -350/3, 0, 400/3, 0 | 16.000].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis iterasi 1: (s<sub>1</sub>=20, x<sub>1</sub>=40, s<sub>3</sub>=50) dengan Z = 16.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan -100/3 vs -350/3: kolom kunci adalah x<sub>3</sub> (-350/3). Hitung rasio x<sub>3</sub>: s<sub>1</sub> = 20/(1/3) = 60, x<sub>1</sub> = 40/(1/3) = 120, s<sub>3</sub> = 50/(5/3) = 30.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris kunci terpilih adalah s<sub>3</sub> (rasio 30) dengan elemen pivot 5/3. Prediksi Z iterasi 2: 16.000 + (350/3)(30) = 16.000 + 3.500 = 19.500! Latihan: periksa apakah s<sub>1</sub> pada baris x<sub>1</sub> tetap 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga presisi pecahan eksak tanpa pembulatan desimal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan praktik nyata aturan Bab 6D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 50 dengan 5/3 secara terbalik menjadi 50 &times; 5/3 = 250/3.</p>
  </details>

  <details>
  <summary><h3>C. Iterasi 2: perubahan kembali pecahan menjadi bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan pivot kedua dengan elemen 5/3 sehingga terbentuk tabel iterasi 2 yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memivot pecahan biasa dan menemukan indikator negatif tersisa di kolom x<sub>2</sub> (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris x<sub>3</sub> baru: B<sub>3</sub> / (5/3) = [0, 1/5, 1, 0, -1/5, 3/5 | 30].</li>
    <li>Baris x<sub>1</sub> baru: [1, 3/5, 0, 0, 2/5, -1/5 | 30].</li>
    <li>Baris s<sub>1</sub> baru: [0, -2/5, 0, 1, -3/5, -1/5 | 10].</li>
    <li>Baris Z baru: [0, -10, 0, 0, 110, 70 | 19.500].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis iterasi 2: (s<sub>1</sub>=10, x<sub>1</sub>=30, x<sub>3</sub>=30) dengan Z = 19.500.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom kunci adalah x<sub>2</sub> (-10). Perhatikan elemen s<sub>1</sub> pada x<sub>2</sub> bernilai -2/5 (negatif, diabaikan!). Rasio valid: x<sub>1</sub> = 30/(3/5) = 50, x<sub>3</sub> = 30/(1/5) = 150.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris kunci terpilih adalah x<sub>1</sub> (rasio 50) dengan elemen pivot 3/5. Jadi x<sub>1</sub> yang masuk di iterasi 1 kini keluar digantikan x<sub>2</sub>! Prediksi Z akhir: 19.500 + 10(50) = 20.000. Latihan: cek substitusi 400(30) + 250(30) = 19.500.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh jelas tentang variabel yang keluar kembali setelah sempat masuk basis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penguatan konkret terhadap log jejak iterasi Bab 8B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan -10 di kolom x<sub>2</sub> atau ikut menghitung rasio negatif 10 / (-2/5) = -25.</p>
  </details>

  <details>
  <summary><h3>D. Iterasi 3: tabel akhir optimal dan pemeriksaan menyeluruh</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pivot ketiga untuk mendapatkan tabel optimal akhir dengan seluruh angka bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menuntaskan rangkaian tiga iterasi dan membuktikan keoptimalan hasilnya (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris x<sub>2</sub> baru: [5/3, 1, 0, 0, 2/3, -1/3 | 50].</li>
    <li>Baris s<sub>1</sub> baru: [2/3, 0, 0, 1, -1/3, -1/3 | 30].</li>
    <li>Baris x<sub>3</sub> baru: [-1/3, 0, 1, 0, -1/3, 2/3 | 20].</li>
    <li>Baris Z baru: [50/3, 0, 0, 0, 350/3, 200/3 | 20.000].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimal tunggal: x<sub>1</sub>* = 0, x<sub>2</sub>* = 50, x<sub>3</sub>* = 20, s<sub>1</sub>* = 30, s<sub>2</sub>* = 0, s<sub>3</sub>* = 0, dan Z* = 20.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan substitusi balik penuh ke ketiga kendala asli dan fungsi tujuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek: K<sub>1</sub> = 2(0)+50+20 = 70 (sisa 30 = s<sub>1</sub>); K<sub>2</sub> = 3(0)+2(50)+20 = 120 (aktif); K<sub>3</sub> = 0+50+2(20) = 90 (aktif); Z = 300(50)+250(20) = 20.000. Latihan: sebutkan mengapa solusi ini tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penafsiran ekonomi bisnis mebel (disajikan lengkap di Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan rangkaian latihan murni tiga iterasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di iterasi 2 (Z = 19.500) karena lelah memeriksa koefisien -10.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit saat menghadapi tiga atau lebih iterasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kebiasaan audit antara satu tabel dan tabel berikutnya agar kesalahan dini tidak terbawa sampai akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menemukan baris mana yang salah hitung dalam kurang dari satu menit (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan lintasan Z naik monoton (di contoh: 0 &rarr; 16.000 &rarr; 19.500 &rarr; 20.000).</li>
    <li>Cek RHS &ge; 0 di setiap tabel.</li>
    <li>Cek konsistensi satu kolom acak dengan mengalikan ke matriks kendala.</li>
    <li>Gunakan substitusi x saat ini ke fungsi tujuan di setiap akhir iterasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terjadi selisih antara RHS baris Z dan nilai c<sup>T</sup>x<sup>(k)</sup>, kesalahan pasti terletak pada operasi baris iterasi ke-k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah memulai iterasi ke-(k+1) sebelum tabel ke-k lulus uji RHS &ge; 0 dan Z cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada iterasi 2 contoh di atas, c<sup>T</sup>x = 400(30) + 300(0) + 250(30) = 19.500 cocok dengan RHS Z. Bila tertulis 19.400, audit segera dilakukan di iterasi 2. Latihan: rancang tabel log jejak 4 baris untuk iterasi 0 sampai 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan kerja mandiri untuk soal manual panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketelitian sebelum masuk ke soal cerita Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin kesalahan dari iterasi 1 hingga iterasi 3 tanpa pernah mengecek nilai Z tengah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita tiga produk</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan metode Simplex tiga iterasi pada soal cerita nyata toko roti yang memproduksi tiga jenis produk sekaligus dengan tiga keterbatasan sumber daya.</p>

  <details>
  <summary><h3>A. Memahami konteks bisnis dan menyusun model toko roti</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan narasi toko roti (roti tawar, roti manis, bolu) menjadi model program linear tiga variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendefinisikan tiga variabel keputusan beserta satuannya dan merumuskan seluruh kendala (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x<sub>1</sub> = loyang roti tawar, x<sub>2</sub> = loyang roti manis, x<sub>3</sub> = loyang bolu.</li>
    <li>Laba per loyang: 5, 4, dan 6 ribu rupiah.</li>
    <li>Sumber daya harian: 120 kg tepung, 100 menit oven, 90 menit tenaga kerja.</li>
    <li>Kebutuhan per loyang dicatat dalam matriks 3&times;3 yang seragam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Maks Z = 5x<sub>1</sub> + 4x<sub>2</sub> + 6x<sub>3</sub> (ribu rupiah); 2x<sub>1</sub> + x<sub>2</sub> + 2x<sub>3</sub> &le; 120 (tepung); x<sub>1</sub> + 2x<sub>2</sub> + x<sub>3</sub> &le; 100 (oven); x<sub>1</sub> + x<sub>2</sub> + 3x<sub>3</sub> &le; 90 (tenaga); x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum seluruh angka soal cerita ke dalam tabel input sumber daya-produk sebelum menulis persamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan bahwa bolu memberi laba tertinggi (6 ribu/loyang), tetapi memakan 3 menit tenaga kerja per loyang. Inilah mengapa intuisi 'produksi bolu sebanyak mungkin' belum tentu optimal! Latihan: ubah satuan laba menjadi rupiah penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tiga produk dalam satu siklus produksi harian.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan nyata Simplex atas metode grafis (Buku 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hanya produk berlaba terbesar tanpa menghitung efisiensi pemakaian sumber daya.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel awal dan iterasi 1 (bolu masuk pertama)</h3></summary>
  <p><strong>Catatan:</strong> Memulai iterasi Simplex dari titik asal dan mengamati bagaimana produk berlaba terbesar masuk pertama kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyelesaikan iterasi 0 dan 1 model toko roti secara tepat (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi 0 (s<sub>1</sub>=120, s<sub>2</sub>=100, s<sub>3</sub>=90, Z=0): x<sub>3</sub> masuk (-6), s<sub>3</sub> keluar (rasio 30, elem 3).</li>
    <li>Iterasi 1 (basis s<sub>1</sub>, s<sub>2</sub>, x<sub>3</sub>): x<sub>3</sub> = 30, s<sub>1</sub> = 60, s<sub>2</sub> = 70, Z = 180.</li>
    <li>Baris Z iterasi 1: [-3, -2, 0, 0, 0, 2 | 180].</li>
    <li>Masih tersisa dua koefisien negatif (-3 dan -2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sementara setelah iterasi 1 adalah produksi 30 loyang bolu saja dengan laba 180 ribu rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kolom kunci berikutnya x<sub>1</sub> (-3) dan hitung rasio positif: s<sub>1</sub> = 60/(4/3) = 45, s<sub>2</sub> = 70/(2/3) = 105, x<sub>3</sub> = 30/(1/3) = 90.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris s<sub>1</sub> memiliki rasio terkecil (45) sehingga s<sub>1</sub> keluar digantikan x<sub>1</sub>. Prediksi Z iterasi 2: 180 + 3(45) = 315 ribu rupiah. Latihan: periksa kembali baris s<sub>1</sub> baru [4/3, 1/3, 0, 1, 0, -2/3 | 60].</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada langkah awal integrasi soal cerita dan tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prosedur Bab 3 sampai Bab 6 pada kasus tiga produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di 30 loyang bolu (Z = 180) karena merasa seluruh tenaga kerja sudah habis.</p>
  </details>

  <details>
  <summary><h3>C. Iterasi 2: kombinasi roti tawar dan bolu</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan pivot kedua untuk memasukkan roti tawar dan memantau perubahan kapasitas oven.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menuntaskan iterasi 2 dan mengidentifikasi bahwa roti manis juga perlu masuk (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris x<sub>1</sub> baru: [1, 1/4, 0, 3/4, 0, -1/2 | 45].</li>
    <li>Baris s<sub>2</sub> baru: [0, 3/2, 0, -1/2, 1, 0 | 40].</li>
    <li>Baris x<sub>3</sub> baru: [0, 1/4, 1, -1/4, 0, 1/2 | 15].</li>
    <li>Baris Z baru: [0, -5/4, 0, 9/4, 0, 1/2 | 315].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada iterasi 2, kombinasi (x<sub>1</sub>=45, x<sub>2</sub>=0, x<sub>3</sub>=15) menghasilkan laba Z = 315 ribu rupiah dengan sisa oven s<sub>2</sub> = 40 menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih x<sub>2</sub> (-5/4) sebagai kolom kunci. Rasio: x<sub>1</sub> = 45/(1/4) = 180, s<sub>2</sub> = 40/(3/2) = 80/3 &approx; 26,67, x<sub>3</sub> = 15/(1/4) = 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris s<sub>2</sub> (oven) menjadi baris kunci dengan elemen pivot 3/2. Prediksi kenaikan Z: (5/4) &times; (80/3) = 100/3 &approx; 33,33 sehingga Z akhir = 315 + 100/3 = 1.045/3 &approx; 348,33 ribu rupiah. Latihan: cek bahwa Z = 5(45)+6(15) = 315.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis penambahan jam oven (dibahas di Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan alur cerita toko roti ke solusi optimum akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membandingkan 80/3 dengan 60 sehingga memilih baris x<sub>3</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Iterasi 3: ketiga produk aktif di solusi optimum</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pivot ketiga sehingga roti tawar, roti manis, dan bolu seluruhnya masuk basis optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca dan memverifikasi solusi optimum pecahan eksak tiga produk (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris x<sub>1</sub> baru: [1, 0, 0, 5/6, -1/6, -1/2 | 115/3].</li>
    <li>Baris x<sub>2</sub> baru: [0, 1, 0, -1/3, 2/3, 0 | 80/3].</li>
    <li>Baris x<sub>3</sub> baru: [0, 0, 1, -1/6, -1/6, 1/2 | 25/3].</li>
    <li>Baris Z baru: [0, 0, 0, 11/6, 5/6, 1/2 | 1.045/3].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimum kontinu: x<sub>1</sub>* = 115/3 (&approx;38,33), x<sub>2</sub>* = 80/3 (&approx;26,67), x<sub>3</sub>* = 25/3 (&approx;8,33), dan Z* = 1.045/3 (&approx;348,33 ribu rupiah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan substitusi eksak ke ketiga kendala: tepung, oven, dan tenaga kerja untuk memastikan ketiganya terpakai habis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi eksak: tepung = 2(115/3)+80/3+2(25/3) = 360/3 = 120; oven = 115/3+2(80/3)+25/3 = 300/3 = 100; tenaga = 115/3+80/3+3(25/3) = 270/3 = 90; Z = (575+320+150)/3 = 1.045/3. Latihan: identifikasi status aktif ketiga sumber daya.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi bulat praktis ditinjau pada subbab F.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh ketika ketiga produk sama-sama optimal diproduksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan pecahan 115/3 dan 80/3 secara dini sebelum memverifikasi kendala.</p>
  </details>

  <details>
  <summary><h3>E. Menafsirkan sisa kapasitas dan nilai marginal awal</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kolom slack akhir baris Z untuk membantu pemilik toko roti memprioritaskan sumber daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca urutan kepentingan ketiga sumber daya dari koefisien slack di baris Z akhir (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh slack s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub> bernilai 0 (ketiga sumber daya terpakai habis).</li>
    <li>Koefisien baris Z akhir: tepung 11/6 (&approx;1,83), oven 5/6 (&approx;0,83), tenaga 1/2 (0,50).</li>
    <li>Tambahan 1 kg tepung diperkirakan paling berdampak besar terhadap kenaikan laba.</li>
    <li>Perhitungan rentang keberlakuan angka tersebut menjadi topik Buku 18.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di antara ketiga kendala aktif, peringkat prioritas awal ditentukan dari urutan nilai z<sub>s<sub>i</sub></sub> terbesar hingga terkecil pada baris Z akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ringkasan manajerial satu kalimat untuk masing-masing sumber daya tanpa menggunakan simbol matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 'Tepung, oven, dan tenaga kerja seluruhnya habis terpakai. Jika ingin memperluas usaha, prioritaskan penambahan stok tepung (nilai marginal awal sekitar Rp1.833/kg), diikuti oven (Rp833/menit) dan tenaga kerja (Rp500/menit).' Latihan: sebutkan kendala mana yang memiliki nilai marginal tertinggi pada EX 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengamatan awal tanpa menghitung rentang sensitivitas RHS (Buku 18 Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Membangun jembatan alami menuju Buku 18 (Dualitas dan Analisis Sensitivitas).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penambahan 1.000 kg tepung akan terus menambah laba Rp1.833.000 tanpa batas.</p>
  </details>

  <details>
  <summary><h3>F. Menangani pembulatan loyang roti utuh di praktik nyata</h3></summary>
  <p><strong>Catatan:</strong> Menguji kombinasi bilangan bulat layak di sekitar solusi pecahan (38,33; 26,67; 8,33) agar jadwal produksi dapat dijalankan di dapur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menguji titik bulat terdekat terhadap ketiga kendala dan memilih yang paling menguntungkan (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan pembulatan ke bawah (38, 26, 8) sebagai kandidat layak pertama.</li>
    <li>Uji satu kandidat naik tipis seperti (38, 27, 8) atau (39, 26, 8) terhadap seluruh kendala.</li>
    <li>Buang kandidat yang melanggar salah satu sumber daya walaupun hanya 1 unit.</li>
    <li>Bandingkan laba kandidat layak dengan batas atas kontinu Rp348.333.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi bulat layak terbaik wajib memenuhi 2x<sub>1</sub>+x<sub>2</sub>+2x<sub>3</sub> &le; 120, x<sub>1</sub>+2x<sub>2</sub>+x<sub>3</sub> &le; 100, dan x<sub>1</sub>+x<sub>2</sub>+3x<sub>3</sub> &le; 90.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji substitusi manual untuk 2–3 kombinasi bulat terdekat sebelum menetapkan jadwal produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kandidat (38, 26, 8): tepung 76+26+16 = 118 (&le;120), oven 38+52+8 = 98 (&le;100), tenaga 38+26+24 = 88 (&le;90), Z = 190+104+48 = 342 ribu rupiah (celah 6,33 ribu). Kandidat (38, 27, 8): tepung 119 (&le;120), oven 100 (&le;100), tenaga 89 (&le;90), Z = 190+108+48 = 346 ribu rupiah! Jadi (38, 27, 8) jauh lebih baik dan tetap layak penuh. Latihan: uji kelayakan (39, 26, 8).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan algoritma pemrograman bilangan bulat formal (branch-and-bound).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian toko roti secara realistis dan aplikatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan (38, 27, 9) tanpa mengecek bahwa tenaga kerja menjadi 92 (&gt; 90).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir hasil tabel akhir</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan memperkirakan rentang nilai Z*, menilai laju perbaikan antar iterasi, dan mendeteksi kesalahan hasil tabel akhir tanpa mengulang seluruh perhitungan dari awal.</p>

  <details>
  <summary><h3>A. Menaksir batas atas Z* dari kendala paling membatasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan relaksasi satu kendala untuk mengurung nilai optimum sebelum memulai iterasi Simplex.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menghitung batas atas cepat Z* dan menggunakannya sebagai pembanding akhir (Vanderbei, 2001, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap kendala kapasitas &sum; a<sub>ij</sub>x<sub>j</sub> &le; b<sub>i</sub> (semua positif), hitung max<sub>j</sub>(c<sub>j</sub>/a<sub>ij</sub>).</li>
    <li>Batas atas satu kendala adalah b<sub>i</sub> &middot; max<sub>j</sub>(c<sub>j</sub>/a<sub>ij</sub>).</li>
    <li>Batas atas terketat adalah nilai minimum di antara seluruh kendala.</li>
    <li>Jika nilai Z akhir melampaui batas atas ini, pasti ada salah hitung pada tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Z* &le; min<sub>i</sub> { b<sub>i</sub> &middot; max<sub>j</sub>(c<sub>j</sub> / a<sub>ij</sub>) } untuk seluruh a<sub>ij</sub>, b<sub>i</sub>, c<sub>j</sub> &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio laba per unit sumber daya di tiap baris kendala sebelum menyusun iterasi 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (Maks Z = 400x<sub>1</sub> + 300x<sub>2</sub> + 250x<sub>3</sub>): K<sub>1</sub> (kayu 100) memberi 100 &middot; max(200, 300, 250) = 30.000; K<sub>2</sub> (tukang 120) memberi 120 &middot; max(133,3; 150; 250) = 30.000; K<sub>3</sub> (finishing 90) memberi 90 &middot; max(400, 300, 125) = 36.000. Batas atas terketat adalah 30.000; hasil eksak 20.000 berada aman di bawahnya! Latihan: hitung batas atas terketat untuk toko roti Bab 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku saat seluruh koefisien a<sub>ij</sub>, b<sub>i</sub>, c<sub>j</sub> bernilai positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip relaksasi serupa Buku 16 Bab 15C ke dimensi n &ge; 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai maksimum dari ketiga batas kendala alih-alih nilai minimumnya.</p>
  </details>

  <details>
  <summary><h3>B. Memperkirakan seberapa dekat nilai Z iterasi tengah ke optimum</h3></summary>
  <p><strong>Catatan:</strong> Mengamati pola pelambatan kenaikan nilai Z antar iterasi sebagai petunjuk awal konvergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan lonjakan awal iterasi dari penyempurnaan kecil menjelang tabel akhir (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada umumnya, iterasi 1 dan 2 menyumbang porsi terbesar kenaikan nilai Z.</li>
    <li>Iterasi terakhir sering hanya menghasilkan perbaikan kecil (kurang dari 10% Z*).</li>
    <li>Koefisien negatif kecil di baris Z menandakan tabel sudah dekat optimum.</li>
    <li>Kenaikan kecil tetap wajib diselesaikan bila belum memenuhi uji tanda Bab 7.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perbaikan iterasi ke-k dapat diukur dari persentase &Delta;Z<sup>(k)</sup> / Z<sup>(k)</sup>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat kenaikan Z setelah tiap iterasi untuk memantau apakah algoritma melambat menuju optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel: Z naik dari 0 &rarr; 16.000 (+16.000), lalu 16.000 &rarr; 19.500 (+3.500), lalu 19.500 &rarr; 20.000 (+500, hanya 2,5% dari Z*). Pada toko roti: 0 &rarr; 180 &rarr; 315 &rarr; 348,33 (+33,33). Latihan: hitung persentase kenaikan pada iterasi terakhir EX 1 (30 &rarr; 36).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat heuristik; tidak menjamin jumlah iterasi tersisa secara pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman dinamika iterasi berulang Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti lebih awal hanya karena kenaikan Z iterasi terakhir terasa kecil padahal masih ada koefisien negatif.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir dampak pembulatan variabel nonbasis dan koefisien baris Z</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan koefisien positif di baris Z akhir sebagai taksiran cepat besarnya penurunan laba jika satu produk tidak menguntungkan dipaksa diproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membaca arti praktis 'biaya peluang' (reduced cost) dari tabel akhir (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tabel akhir maksimisasi, setiap variabel keputusan nonbasis x<sub>j</sub> memiliki z<sub>j</sub> &ge; 0.</li>
    <li>Memaksa memproduksi 1 unit x<sub>j</sub> kira-kira menurunkan laba sebesar z<sub>j</sub>.</li>
    <li>Semakin besar nilai z<sub>j</sub>, semakin tidak menarik produk tersebut untuk diproduksi.</li>
    <li>Bila z<sub>j</sub> = 0, produk tersebut netral (peluang solusi alternatif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien z<sub>j</sub> pada kolom variabel keputusan nonbasis di baris Z akhir menyatakan taksiran penurunan Z untuk setiap +1 unit x<sub>j</sub> (reduced cost).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca kolom x<sub>j</sub> yang tidak masuk VB pada tabel akhir; catat nilainya di baris Z sebagai penalti per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model mebel (Bab 18), meja (x<sub>1</sub>) tidak diproduksi (x<sub>1</sub>* = 0) dan memiliki koefisien baris Z akhir sebesar 50/3 (&approx;16,67 ribu rupiah). Artinya memaksa membuat 1 meja akan mengurangi laba total sekitar Rp16.667! Latihan: hitung taksiran penurunan laba jika pemilik memaksa membuat 1 unit x<sub>1</sub> pada EX 3 (z<sub>1</sub> = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya taksiran tingkat pertama; selang keberlakuan lengkap dibahas di Buku 18 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju analisis sensitivitas koefisien tujuan di Buku 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan angka 50/3 di kolom x<sub>1</sub> sebagai tambahan laba alih-alih pengurangan laba.</p>
  </details>

  <details>
  <summary><h3>D. Uji kewajaran dimensi dan proporsi angka pada tabel akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan praktis untuk menangkap kesalahan orde besaran (misalnya selisih 10&times; atau 1.000&times;) pada hasil akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu mendeteksi segera salah satuan atau salah koma di tabel akhir (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah rata-rata produk kali laba rata-rata terhadap Z*.</li>
    <li>Cek apakah setiap variabel basis tidak melampaui b<sub>i</sub> / a<sub>ij</sub> minimumnya.</li>
    <li>Cek apakah seluruh nilai slack masuk akal (0 &le; s<sub>i</sub>* &le; b<sub>i</sub>).</li>
    <li>Cek konsistensi satuan rupiah vs ribu rupiah vs juta rupiah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas individu setiap variabel: 0 &le; x<sub>j</sub>* &le; min<sub>i : a<sub>ij</sub> &gt; 0</sub> (b<sub>i</sub> / a<sub>ij</sub>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan batas atas individu untuk tiap x<sub>j</sub>* yang positif di tabel akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada toko roti (Bab 16), batas individu bolu x<sub>3</sub> adalah min(120/2, 100/1, 90/3) = 30 loyang. Karena hasil tabel akhir x<sub>3</sub>* = 25/3 &approx; 8,33 &le; 30, angka tersebut wajar. Jika tertulis 38 loyang, pasti ada salah hitung. Latihan: cek batas individu x<sub>2</sub> (kursi) pada model mebel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan verifikasi substitusi penuh (Bab 9D).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat kontrol mutu terakhir sebelum menyusun laporan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil Z* yang melampaui nilai batas atas relaksasi tanpa curiga.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan solusi awal intuitif (greedy) dengan solusi optimum Simplex</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan selisih laba nyata antara strategi manusia sederhana ('buat produk berlaba tertinggi dulu') dengan optimum matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menjelaskan nilai tambah metode Simplex dalam bentuk rupiah nyata (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi intuitif memilih produk dengan c<sub>j</sub> terbesar terlebih dahulu hingga satu kendala habis.</li>
    <li>Pada model mebel, intuisi memproduksi meja (400 ribu) dulu berhenti di 40 meja (Z = 16.000).</li>
    <li>Simplex menaikkan laba dari 16.000 menjadi 20.000 ribu rupiah (+25%).</li>
    <li>Perbandingan ini sangat persuasif dalam laporan bisnis kepada pengambil keputusan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai tambah optimasi = Z*<sub>Simplex</sub> - Z<sub>intuitif</sub>, atau persentase peningkatan ((Z* - Z<sub>intuitif</sub>) / Z<sub>intuitif</sub>) &times; 100%.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung laba bila seluruh kapasitas dipakai untuk produk berlaba tertinggi, lalu bandingkan dengan Z* tabel akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada toko roti (Bab 16), strategi 'buat bolu dulu' memberi 30 bolu dengan laba Rp180.000. Metode Simplex menaikkan laba menjadi Rp348.333 (naik 93,5%!). Pada model mebel, laba naik dari Rp16.000.000 menjadi Rp20.000.000 (naik 25%). Latihan: hitung selisih persentase pada contoh EX 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan untuk komunikasi nilai optimasi di laporan eksekutif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan kajian puncak Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan produk dengan laba per unit tertinggi selalu wajib masuk ke solusi optimum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus bauran produksi mebel</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh proses Buku 17 dalam satu kajian kasus lengkap bauran produksi mebel (meja, kursi, rak), mulai dari perumusan model hingga pelaporan tabel akhir dan rekomendasi eksekutif.</p>

  <details>
  <summary><h3>A. Deskripsi kasus dan perumusan model mebel tiga produk</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan data bengkel mebel ke dalam variabel keputusan, fungsi tujuan laba, dan tiga kendala sumber daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyusun model program linear lengkap tiga produk siap masuk ke metode Simplex (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x<sub>1</sub> = unit meja, x<sub>2</sub> = unit kursi, x<sub>3</sub> = unit rak yang diproduksi per minggu.</li>
    <li>Laba: Rp400.000/meja, Rp300.000/kursi, Rp250.000/rak (Z dalam ribu rupiah).</li>
    <li>Sumber daya mingguan: 100 satuan kayu, 120 jam tukang, 90 jam finishing.</li>
    <li>Kebutuhan: Meja (2, 3, 1), Kursi (1, 2, 1), Rak (1, 1, 2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Maks Z = 400x<sub>1</sub> + 300x<sub>2</sub> + 250x<sub>3</sub> (ribu rupiah); 2x<sub>1</sub> + x<sub>2</sub> + x<sub>3</sub> &le; 100 (kayu); 3x<sub>1</sub> + 2x<sub>2</sub> + x<sub>3</sub> &le; 120 (tukang); x<sub>1</sub> + x<sub>2</sub> + 2x<sub>3</sub> &le; 90 (finishing); x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub> &ge; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh kendala ke bentuk baku dengan menambahkan slack s<sub>1</sub> (kayu), s<sub>2</sub> (tukang), dan s<sub>3</sub> (finishing).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model baku siap masuk ke tabel awal Simplex dengan 3 baris kendala, 1 baris Z, dan 6 kolom variabel (x<sub>1</sub>, x<sub>2</sub>, x<sub>3</sub>, s<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub>). Latihan: sebutkan alasan mengapa model mebel ini tidak efisien diselesaikan dengan metode grafis Buku 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tiga produk dan satu periode mingguan deterministik.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh tahapan pemodelan dan konversi Bab 1–2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyeragamkan satuan ribu rupiah sehingga menulis koefisien 400.000 bersama satuan lain yang berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Tabel awal dan ringkasan tiga iterasi Simplex</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan log terstruktur seluruh lintasan perpindahan basis dari tabel awal hingga tabel optimal akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu memverifikasi kelogisan setiap transisi basis dan kenaikan nilai Z pada kasus mebel (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi 0 (s<sub>1</sub>=100, s<sub>2</sub>=120, s<sub>3</sub>=90, Z=0): x<sub>1</sub> masuk, s<sub>2</sub> keluar (elem 3, rasio 40).</li>
    <li>Iterasi 1 (s<sub>1</sub>=20, x<sub>1</sub>=40, s<sub>3</sub>=50, Z=16.000): x<sub>3</sub> masuk, s<sub>3</sub> keluar (elem 5/3, rasio 30).</li>
    <li>Iterasi 2 (s<sub>1</sub>=10, x<sub>1</sub>=30, x<sub>3</sub>=30, Z=19.500): x<sub>2</sub> masuk, x<sub>1</sub> keluar (elem 3/5, rasio 50).</li>
    <li>Iterasi 3 (s<sub>1</sub>=30, x<sub>2</sub>=50, x<sub>3</sub>=20, Z=20.000): seluruh baris Z nonnegatif (optimal!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan nilai tujuan: Z<sup>(0)</sup> = 0 &rarr; Z<sup>(1)</sup> = 16.000 &rarr; Z<sup>(2)</sup> = 19.500 &rarr; Z<sup>(3)</sup> = 20.000 (ribu rupiah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk rincian lengkap setiap operasi baris pecahan pada Bab 15A–D agar proses tetap dapat diaudit sel demi sel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keunikan kasus mebel ini adalah meja (x<sub>1</sub>) yang memiliki laba tertinggi justru masuk di iterasi 1, lalu tergeser keluar oleh kursi (x<sub>2</sub>) di iterasi 3 karena kursi dan rak jauh lebih efisien memanfaatkan jam tukang dan finishing! Latihan: berapa kenaikan Z dari iterasi 1 ke iterasi 2?</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan ringkasan eksekusi yang merujuk perhitungan rinci Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya integrasi Bab 3 sampai Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira algoritma bermasalah karena x<sub>1</sub> (produk termahal) akhirnya bernilai nol.</p>
  </details>

  <details>
  <summary><h3>C. Pembacaan tabel akhir dan verifikasi kendala</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak solusi optimal, status sisa bahan, dan melakukan substitusi balik penuh ke ketiga kendala asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membuktikan secara aritmetika bahwa jadwal produksi (0, 50, 20) sepenuhnya layak dan optimal (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rencana produksi optimal: 0 meja, 50 kursi, dan 20 rak per minggu.</li>
    <li>Laba maksimum mingguan: Rp20.000.000 (dua puluh juta rupiah).</li>
    <li>Kayu (s<sub>1</sub>): terpakai 70 dari 100 satuan (bersisa 30 satuan, kendala longgar).</li>
    <li>Jam tukang (s<sub>2</sub>) dan finishing (s<sub>3</sub>): masing-masing terpakai penuh (120 dan 90 jam, kendala aktif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel optimal akhir baris Z: [x<sub>1</sub>: 50/3, x<sub>2</sub>: 0, x<sub>3</sub>: 0, s<sub>1</sub>: 0, s<sub>2</sub>: 350/3, s<sub>3</sub>: 200/3 | 20.000].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap kendala satu per satu dan pastikan semua variabel nonbasis pada baris Z bernilai positif ketat (&gt; 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek: kayu = 2(0)+50+20 = 70 (&le;100, sisa 30); tukang = 3(0)+2(50)+20 = 120 (&le;120, aktif); finishing = 0+50+2(20) = 90 (&le;90, aktif); Z = 400(0)+300(50)+250(20) = 20.000 ribu rupiah. Karena seluruh nonbasis (x<sub>1</sub>, s<sub>2</sub>, s<sub>3</sub>) positif, ini adalah Optimum Tunggal. Latihan: pastikan mengapa tidak ada solusi alternatif lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyesuaian harga bahan atau negosiasi lembur (topik Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penuh protokol verifikasi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan sisa 30 satuan kayu sehingga pemilik bengkel keliru memesan tambahan kayu minggu depan.</p>
  </details>

  <details>
  <summary><h3>D. Analisis awal sumber daya leher botol untuk manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menyampaikan makna praktis angka baris Z akhir pada kolom slack dan kolom meja sebagai pengantar menuju Buku 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu membedakan mana sumber daya yang mendesak ditambah dan mana yang tidak (Winston, 2004, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kayu memiliki sisa 30 satuan sehingga nilai marginalnya 0 (jangan tambah stok kayu!).</li>
    <li>Jam tukang memiliki nilai marginal awal 350/3 (&approx;Rp116.667/jam).</li>
    <li>Jam finishing memiliki nilai marginal awal 200/3 (&approx;Rp66.667/jam).</li>
    <li>Meja memiliki reduced cost 50/3 (&approx;Rp16.667/unit) sehingga laba meja perlu naik sedikitnya ~Rp17.000/unit agar layak dipertimbangkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas investasi jangka pendek: jam tukang (350/3) &gt; jam finishing (200/3) &gt; bahan kayu (0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan catatan bahwa nilai marginal tersebut bersifat sementara sebelum selang sensitivitasnya diuji di Buku 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika upah lembur tukang sebesar Rp80.000/jam (di bawah nilai marginal awal Rp116.667/jam), penambahan lembur dalam jumlah kecil tampak menguntungkan secara finansial; pembuktian batas maksimum jam lembur tersebut akan dikupas tuntas pada Kajian Kasus Buku 18! Latihan: berapa minimal kenaikan laba meja agar mulai masuk ke rencana produksi?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar angka baris Z akhir tanpa menurunkan rentang sensitivitas formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus dari Buku 17 menuju Buku 18 (Dualitas dan Analisis Sensitivitas).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan penambahan 100 jam lembur tukang otomatis memberi tambahan laba Rp11.666.700.</p>
  </details>

  <details>
  <summary><h3>E. Bandingkan dengan kasus bila meja wajib diproduksi minimal 10 unit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat bagaimana tambahan kendala kebijakan pasar (x<sub>1</sub> &ge; 10) akan memicu penggunaan varian Dua Fase atau Big-M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik memahami kapan sebuah kasus bisnis nyata membutuhkan metode varian dari Bab 10–12 (Taha, 2007, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala baru x<sub>1</sub> &ge; 10 (kontrak pelanggan setia meminta minimal 10 meja per minggu).</li>
    <li>Penambahan tanda &ge; menyebabkan titik asal (0, 0, 0) tidak lagi layak.</li>
    <li>Memerlukan pengurangan surplus e<sub>4</sub> dan penambahan peubah buatan R<sub>4</sub>.</li>
    <li>Berfungsi sebagai motivasi nyata mempelajari metode Dua Fase dan Big-M.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model diperluas dengan x<sub>1</sub> - e<sub>4</sub> + R<sub>4</sub> = 10; berdasarkan reduced cost awal 50/3, memproduksi 10 meja diperkirakan menurunkan laba sekitar 10 &times; 50/3 &approx; Rp166.667.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir dampak awal memakai reduced cost, lalu selesaikan dengan metode Dua Fase (Bab 11) untuk memperoleh solusi eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kebijakan x<sub>1</sub> = 10 meja, sisa kapasitas untuk kursi dan rak menjadi kayu &le; 80, tukang &le; 90, finishing &le; 80. Solusi eksaknya dapat dihitung sebagai latihan penutup menggunakan 2 variabel tersisa (x<sub>2</sub>, x<sub>3</sub>) di metode grafis Buku 16! Latihan: cari (x<sub>2</sub>, x<sub>3</sub>) optimal saat x<sub>1</sub> = 10 dan bandingkan Z-nya dengan Rp20.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan keterpaduan metode Simplex standar, varian peubah buatan, dan metode grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10–12 kembali ke kajian kasus puncak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kendala x<sub>1</sub> &ge; 10 tetap bisa diselesaikan dari titik asal (0, 0, 0) tanpa peubah buatan.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan eksekutif pemilik bengkel dan penutup Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan laporan keputusan satu paragraf bebas jargon matriks beserta penegasan asumsi dan langkah lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Peserta didik mampu menyampaikan rekomendasi hasil Simplex kepada manajemen dengan ringkas, jelas, dan meyakinkan (Hillier &amp; Lieberman, 2001, Bab 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi utama: fokus memproduksi 50 kursi dan 20 rak per minggu (tanpa meja).</li>
    <li>Hasil finansial: laba mingguan maksimum Rp20.000.000 (naik 25% dibanding hanya membuat meja).</li>
    <li>Tindakan operasional: tunda pembelian kayu tambahan (masih sisa 30 satuan), pertimbangkan tambahan jam tukang.</li>
    <li>Catatan asumsi: harga jual, efisiensi kerja, dan ketersediaan bahan stabil dalam satu minggu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan keputusan yang utuh mencakup rekomendasi jumlah unit, proyeksi laba, status sumber daya, dan catatan asumsi utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari menulis istilah teknis seperti 'pivot', 'nonbasis', atau 'variabel slack' di dalam ringkasan eksekutif untuk pemilik usaha.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan eksekutif: 'Untuk memaksimalkan laba mingguan sebesar Rp20.000.000, bengkel disarankan memproduksi 50 kursi dan 20 rak per minggu tanpa memproduksi meja. Seluruh 120 jam tukang dan 90 jam finishing terpakai habis, sedangkan bahan kayu masih bersisa 30 satuan sehingga tidak perlu ditambah. Perhitungan ini mengasumsikan harga jual dan produktivitas kerja tetap stabil.' Latihan: buat ringkasan eksekutif serupa untuk toko roti Bab 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh materi Buku 17; pendalaman dualitas, harga bayangan, dan analisis sensitivitas dilanjutkan di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup lengkap dari Bab 1 sampai Bab 18 Buku 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan tabel angka Simplex mentah kepada pemilik bengkel tanpa ringkasan keputusan operasional.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2001). <em>Introduction to Operations Research</em> (ed. ke-7). McGraw-Hill. <a href="https://abdulkadir.blog.uma.ac.id/wp-content/uploads/sites/621/2020/01/Introduction-to-Operations-Research-Hillier-Lieberman.pdf">PDF</a></li>
<li>Taha, H. A. (2007). <em>Operations Research: An Introduction</em> (ed. ke-8). Pearson Prentice Hall. <a href="https://lalt.fecfau.unicamp.br/projects/wp-content/uploads/2020/livros/Pesquisa%20Operacional/Hamdy_A_Taha_2007_EN_Operations_Research_An_Introduction_8th_Ed.pdf">PDF</a></li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (ed. ke-4). Brooks/Cole (Cengage Learning).</li>
<li>Vanderbei, R. J. (2001). <em>Linear Programming: Foundations and Extensions</em> (ed. ke-2). Kluwer Academic Publishers.</li>
</ol>
