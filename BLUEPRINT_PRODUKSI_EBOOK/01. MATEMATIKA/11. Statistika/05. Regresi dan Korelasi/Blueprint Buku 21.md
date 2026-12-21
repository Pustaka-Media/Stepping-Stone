<h1>Regresi Linier Berganda dan Pemilihan Model</h1>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> regresi dua peubah ke atas — pendugaan bentuk matriks secara ringkas, uji parsial dan simultan, pemilihan variabel, serta regresi tanpa intersep. Regresi satu peubah menjadi milik Buku 19–20, model linier terumumkan serta regresi untuk respon biner dan data cacah menjadi milik Buku 29, teori matriks sebagai alat menjadi milik cabang Aljabar.</p>

<details>
<summary><h2>Bab 1: Gagasan regresi berganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas regresi sederhana menjadi regresi linier berganda: memodelkan satu peubah respon menggunakan dua atau lebih peubah penjelas secara bersamaan.</p>

  <details>
  <summary><h3>A. Beberapa peubah penjelas sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa memodelkan respon Y dengan beberapa peubah penjelas sekaligus lebih realistis daripada satu peubah (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan umum E(Y | X) = beta_0 + beta_1 x_1 + ... + beta_p x_p</li>
    <li>Alasan mengendalikan peubah pengganggu bersama-sama</li>
    <li>Geometri bidang datar vs garis lurus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam regresi linier berganda dengan p peubah penjelas, nilai harapan bersyarat dimodelkan sebagai E(Y | x<sub>1</sub>, ..., x<sub>p</sub>) = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>1</sub> + ... + &beta;<sub>p</sub>x<sub>p</sub>. Untuk p = 2, model ini berupa bidang datar di ruang tiga dimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi seluruh peubah penjelas yang secara substantif relevan sebelum menyusun model berganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Harga rumah (Y) tidak hanya bergantung pada luas bangunan (X<sub>1</sub>), tetapi juga pada jarak ke pusat kota (X<sub>2</sub>) dan umur bangunan (X<sub>3</sub>). Memodelkan ketiganya bersama-sama mengurangi variasi sisaan dibanding hanya memakai X<sub>1</sub>. Latihan: bila model memiliki p = 3 peubah penjelas dengan intersep, berapa banyak parameter &beta; yang ditaksir? (Kunci: 4 parameter, yaitu &beta;<sub>0</sub>, &beta;<sub>1</sub>, &beta;<sub>2</sub>, &beta;<sub>3</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar regresi berganda dua peubah ke atas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan regresi sederhana Buku 19 dan 20; model respon biner atau cacah ada di Buku 29.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun p buah regresi sederhana terpisah lalu menganggap koefisiennya sama dengan regresi berganda.</p>
  </details>

  <details>
  <summary><h3>B. Contoh dua penjelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca dan menafsirkan satu persamaan regresi berganda dengan dua peubah penjelas secara konkret (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran nilai pas y_hat = b_0 + b_1 x_1 + b_2 x_2</li>
    <li>Perhitungan prediksi satu titik (x_10, x_20)</li>
    <li>Arah pengaruh masing-masing penjelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan taksiran untuk dua penjelas adalah &ycirc; = b<sub>0</sub> + b<sub>1</sub>x<sub>1</sub> + b<sub>2</sub>x<sub>2</sub>. Setiap koefisien menimbang sumbangan peubahnya saat peubah lain dipertahankan tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai x<sub>1</sub> dan x<sub>2</sub> secara bersamaan beserta satuannya ke dalam persamaan pas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model penjualan (Y, juta rupiah) terhadap biaya iklan (X<sub>1</sub>, juta rupiah) dan jumlah tenaga penjual (X<sub>2</sub>, orang): &ycirc; = 15,0 + 2,5x<sub>1</sub> + 4,0x<sub>2</sub>. Untuk iklan Rp4 juta dan 3 tenaga penjual, &ycirc; = 15 + 10 + 12 = 37 juta rupiah. Latihan: hitung &ycirc; bila x<sub>1</sub> = 2 dan x<sub>2</sub> = 5. (Kunci: 15 + 5 + 20 = 40 juta rupiah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh awal regresi dua penjelas sebelum notasi matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Tafsiran parsial dibahas lebih tajam pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan nilai x<sub>1</sub> dan x<sub>2</sub> ketika mensubstitusi ke persamaan.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan awal koefisien regresi berganda melalui tanda, satuan, dan ragam sisaan s (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derajat bebas galat df = n - p - 1</li>
    <li>Ragam sisaan MSE = SSE / (n - p - 1)</li>
    <li>Uji kewajaran tanda b_1 dan b_2 secara domain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada regresi berganda dengan p penjelas dan intersep, kita menaksir p + 1 parameter sehingga derajat bebas galat menjadi df = n - p - 1. Nilai s = &radic;(SSE / (n - p - 1)) mengukur simpangan khas data dari bidang regresi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan n lebih besar secara memadai dari p + 1 agar derajat bebas galat mencukupi untuk inferensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 20 dan p = 3 peubah penjelas, df = 20 - 3 - 1 = 16. Jika SSE = 64, maka MSE = 64 / 16 = 4 dan s = 2,0 satuan Y. Latihan: jika n = 15 dan p = 2, berapa derajat bebas galat? (Kunci: 15 - 2 - 1 = 12.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dasar ukuran contoh dan derajat bebas regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar uji t parsial (Bab 5) dan uji F simultan (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai df = n - 2 padahal jumlah penjelas p sudah lebih dari satu.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kesimpulan awal regresi berganda yang mencerminkan pengaruh bersama dan kendali peubah lain (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebut seluruh penjelas yang masuk model</li>
    <li>Memakai frasa 'dengan peubah lain dianggap tetap'</li>
    <li>Menyertakan satuan Y dan setiap X</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan bahasa terpenting antara regresi sederhana dan berganda adalah klausa 'dengan peubah penjelas lain tetap'. Tanpa klausa itu, makna koefisien parsial mudah disalahpahami.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kesimpulan singkat yang menyebut taksiran pengaruh tiap peubah secara bersyarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model &ycirc; = 15 + 2,5x<sub>1</sub> + 4,0x<sub>2</sub>: setiap tambahan 1 juta rupiah biaya iklan berkaitan dengan kenaikan rata-rata penjualan Rp2,5 juta, dengan jumlah tenaga penjual tetap. Latihan: mengapa klausa 'dengan jumlah tenaga penjual tetap' wajib ada? (Kunci: karena bila jumlah tenaga penjual ikut berubah, total perubahan penjualan akan mencakup sumbangan X<sub>2</sub> pula.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar bahasa kesimpulan pada regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada Bab 4 (tafsiran koefisien parsial).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan b<sub>1</sub> sebagai efek total X<sub>1</sub> tanpa memperhatikan perubahan X<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perumusan persamaan regresi berganda dari masalah nyata dengan dua hingga empat peubah penjelas (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan Y dan daftar kandidat X_1 sampai X_p</li>
    <li>Menulis model populasi lengkap dengan galat epsilon</li>
    <li>Menentukan jumlah parameter dan derajat bebas galat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah perumusan model populasi selalu mencantumkan suku intersep &beta;<sub>0</sub>, suku linier tiap penjelas &beta;<sub>j</sub>x<sub>j</sub>, dan suku galat acak &varepsilon;<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa agar tidak ada peubah penjelas yang identik atau turunan linier pasti dari penjelas lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus nilai ujian (Y) dipengaruhi jam belajar (X<sub>1</sub>) dan persentase kehadiran (X<sub>2</sub>) pada n = 30 siswa. Model: Y<sub>i</sub> = &beta;<sub>0</sub> + &beta;<sub>1</sub>x<sub>i1</sub> + &beta;<sub>2</sub>x<sub>i2</sub> + &varepsilon;<sub>i</sub>; parameter = 3; df<sub>galat</sub> = 30 - 3 = 27. Latihan: tambahkan durasi tidur (X<sub>3</sub>), berapa parameter dan df<sub>galat</sub>? (Kunci: 4 parameter; df<sub>galat</sub> = 30 - 4 = 26.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan spesifikasi model regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk matriks pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan total biaya (X<sub>1</sub> + X<sub>2</sub>) bersamaan dengan X<sub>1</sub> dan X<sub>2</sub> sehingga terjadi ketergantungan linier sempurna.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara konseptual perubahan nilai koefisien ketika peubah kedua ditambahkan ke dalam model sederhana (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan nilai b_1 akibat korelasi antara X_1 dan X_2</li>
    <li>Mengapa b_1 dapat mengecil, membesar, atau berganti tanda</li>
    <li>Sinyal awal perlunya memeriksa kolinearitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien b<sub>1</sub> pada regresi berganda hanya sama persis dengan regresi sederhana apabila X<sub>1</sub> dan X<sub>2</sub> tidak berkorelasi sama sekali (ortogonal) dalam contoh. Jika keduanya berkorelasi, b<sub>1</sub> berubah untuk mengoreksi pengaruh bersama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai b<sub>1</sub> model satu peubah dengan model dua peubah sebagai pemeriksaan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya iklan dan jumlah tenaga penjual sering dinaikkan bersamaan, maka model sederhana dengan iklan saja melebih-lebihkan efek iklan karena ikut menyerap efek tenaga penjual. Latihan: kapan b<sub>1</sub> tidak berubah saat X<sub>2</sub> ditambahkan? (Kunci: ketika korelasi contoh antara X<sub>1</sub> dan X<sub>2</sub> tepat nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi awal perubahan koefisien antar model.</p>

  <h4>Keterkaitan</h4>
  <p>Berujung pada Bab 9 (Masalah kolinearitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan nilai b<sub>1</sub> saat menambah X<sub>2</sub> selalu menandakan kesalahan perhitungan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk model dan notasi matriks ringkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan penulisan regresi berganda dalam bentuk matriks ringkas y = X beta + epsilon sebagai bahasa standar buku ajar dan perangkat lunak.</p>

  <details>
  <summary><h3>A. Matriks rancangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun vektor respon y, matriks rancangan X, vektor parameter beta, dan vektor galat epsilon secara benar (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi y (n x 1), X (n x k) dengan k = p + 1, beta (k x 1), epsilon (n x 1)</li>
    <li>Kolom pertama matriks X berisi angka 1 untuk intersep</li>
    <li>Persamaan ringkas y = X beta + epsilon</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan k = p + 1 parameter, model n pengamatan ditulis ringkas sebagai <strong>y</strong> = <strong>X&beta;</strong> + <strong>&varepsilon;</strong>. Baris ke-i matriks rancangan <strong>X</strong> adalah [1, x<sub>i1</sub>, x<sub>i2</sub>, ..., x<sub>ip</sub>].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa dimensi setiap matriks terlebih dahulu; teori operasi matriks rinci merujuk cabang Aljabar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 5 pengamatan dan p = 2 penjelas (k = 3 parameter): <strong>y</strong> berukuran 5&times;1, <strong>X</strong> berukuran 5&times;3 dengan kolom pertama seluruhnya 1, <strong>&beta;</strong> berukuran 3&times;1, dan <strong>&varepsilon;</strong> berukuran 5&times;1. Latihan: berapa dimensi matriks <strong>X</strong> bila n = 25 dan p = 4 (dengan intersep)? (Kunci: 25&times;5.)</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi matriks ringkas untuk regresi berganda; teori aljabar linier penuh di cabang Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa rumus pendugaan kuadrat terkecil di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kolom angka 1 di sisi kiri matriks <strong>X</strong> pada model berintersep.</p>
  </details>

  <details>
  <summary><h3>B. Contoh susunan matriks rancangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis matriks rancangan X dan vektor y dari satu tabel data kecil beranggota dua peubah penjelas (Kutner et al., 2005, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi tabel baris-kolom menjadi matriks X</li>
    <li>Menjaga kesesuaian urutan baris antara y dan X</li>
    <li>Menandai indeks baris pengamatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris pada tabel data asli langsung dipetakan menjadi satu baris pada <strong>X</strong> dan satu entri pada <strong>y</strong>. Urutan baris tidak boleh tertukar antar vektor dan matriks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kolom konstanta 1 paling kiri, diikuti kolom X<sub>1</sub>, lalu X<sub>2</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 3 pengamatan: (x<sub>1</sub>=2, x<sub>2</sub>=1, y=9), (x<sub>1</sub>=4, x<sub>2</sub>=3, y=15), (x<sub>1</sub>=6, x<sub>2</sub>=2, y=17). Maka baris <strong>X</strong> berturut-turut [1, 2, 1], [1, 4, 3], [1, 6, 2], dan <strong>y</strong> = [9, 15, 17]<sup>T</sup>. Latihan: jika ada satu peubah biner 0/1 sebagai X<sub>3</sub>, berapa jumlah kolom matriks <strong>X</strong> berintersep? (Kunci: 4 kolom.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penulisan konkret matriks rancangan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang pada Bab 3 dan soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar baris ke-2 matriks <strong>X</strong> tanpa ikut menukar elemen ke-2 vektor <strong>y</strong>.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa dimensi matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kompatibilitas dimensi pada hasil kali X^T X, X^T y, dan (X^T X)^(-1) (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi X^T X selalu k x k (simetris)</li>
    <li>Dimensi X^T y selalu k x 1</li>
    <li>Dimensi hasil akhir b selalu k x 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menghitung angka apa pun, periksa aturan perkalian matriks: jumlah kolom matriks kiri harus sama dengan jumlah baris matriks kanan. Hasil <strong>X<sup>T</sup>X</strong> selalu persegi berukuran k&times;k dan simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek dimensi pada setiap faktor rumus kuadrat terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 12 dan p = 2 (k = 3): <strong>X<sup>T</sup></strong> (3&times;12) dikali <strong>X</strong> (12&times;3) menghasilkan <strong>X<sup>T</sup>X</strong> (3&times;3). <strong>X<sup>T</sup></strong> (3&times;12) dikali <strong>y</strong> (12&times;1) menghasilkan <strong>X<sup>T</sup>y</strong> (3&times;1). Latihan: berapa dimensi <strong>y_hat</strong> = <strong>Xb</strong> bila n = 12 dan k = 3? (Kunci: (12&times;3)(3&times;1) = 12&times;1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Audit dimensi matriks pada perhitungan regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah susun perkalian pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan <strong>XX<sup>T</sup></strong> (n&times;n) alih-alih <strong>X<sup>T</sup>X</strong> (k&times;k).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan bentuk taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan makna entri diagonal dan luar diagonal matriks X^T X dalam ringkasan statistik data (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Entri (1,1) dari X^T X sama dengan n</li>
    <li>Entri baris/kolom 1 lainnya sama dengan jumlah X_j</li>
    <li>Entri sisanya berupa jumlah kuadrat dan jumlah hasil kali silang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks <strong>X<sup>T</sup>X</strong> sesungguhnya hanyalah wadah rapi yang memuat ukuran contoh n, jumlah tiap penjelas, jumlah kuadrat, serta jumlah hasil kali silang antar penjelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan entri (1,1) = n sebagai cek cepat bahwa tidak ada baris yang hilang atau terduplikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3 data (x<sub>1</sub>=2, 4, 6), entri (1,1) = 3, entri (1,2) = 2+4+6 = 12, dan entri (2,2) = 4+16+36 = 56. Latihan: sifat simetri apa yang wajib dipenuhi <strong>X<sup>T</sup>X</strong>? (Kunci: entri (i, j) selalu sama dengan entri (j, i).)</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi statistik isi matriks <strong>X<sup>T</sup>X</strong>.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ringkasan aljabar dengan syarat invers di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira entri (1,1) matriks <strong>X<sup>T</sup>X</strong> sama dengan 1, padahal sama dengan n.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat kapan matriks X^T X tidak dapat dibalik (singular) akibat ketergantungan linier antar kolom (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kolom matriks X bebas linier (full column rank k)</li>
    <li>Contoh duplikasi skala (misal meter dan sentimeter)</li>
    <li>Akibat: koefisien parsial tidak unik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar rumus kuadrat terkecil menghasilkan satu vektor koefisien unik, <strong>X<sup>T</sup>X</strong> harus dapat dibalik. Ini mensyaratkan n &ge; k dan tidak ada kolom matriks <strong>X</strong> yang dapat ditulis sebagai kombinasi linier eksak dari kolom-kolom lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah ada peubah yang merupakan hasil penjumlahan atau kelipatan satuan dari peubah lain sebelum menjalankan regresi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memasukkan panjang dalam meter (X<sub>1</sub>) sekaligus panjang dalam sentimeter (X<sub>2</sub> = 100X<sub>1</sub>) membuat <strong>X<sup>T</sup>X</strong> singular sehingga perangkat lunak otomatis membuang salah satu peubah. Latihan: mengapa n &lt; k juga membuat koefisien tidak unik? (Kunci: karena jumlah persamaan lebih sedikit daripada jumlah parameter yang ingin ditaksir.)</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat keterbalikan matriks untuk keunikan taksiran.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju masalah kolinearitas mendekati singular di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan persentase laki-laki dan persentase perempuan sekaligus bersama kolom intersep.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pendugaan koefisien</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan rumus penduga kuadrat terkecil bentuk matriks b = (X^T X)^(-1) X^T y beserta perhitungan, pemeriksaan, dan sifat statistik dasarnya.</p>

  <details>
  <summary><h3>A. Rumus kuadrat terkecil bentuk matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan normal X^T X b = X^T y dan rumus solusi kuadrat terkecil b = (X^T X)^(-1) X^T y (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Meminimumkan jumlah kuadrat sisaan SSE = (y - Xb)^T (y - Xb)</li>
    <li>Persamaan normal matriks X^T X b = X^T y</li>
    <li>Rumus solusi b = (X^T X)^(-1) X^T y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan meminimumkan jumlah kuadrat sisaan SSE(&beta;) = (<strong>y</strong> - <strong>X&beta;</strong>)<sup>T</sup>(<strong>y</strong> - <strong>X&beta;</strong>), diperoleh sistem persamaan normal <strong>X<sup>T</sup>X b</strong> = <strong>X<sup>T</sup>y</strong>. Jika <strong>X<sup>T</sup>X</strong> tak singular, solusinya unik: <strong>b</strong> = (<strong>X<sup>T</sup>X</strong>)<sup>-1</sup><strong>X<sup>T</sup>y</strong>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan tiga tahap perhitungan penduga kuadrat terkecil matriks.</p>
  <ul>
    <li>Bentuk <strong>X<sup>T</sup>X</strong> dan <strong>X<sup>T</sup>y</strong>.</li>
    <li>Hitung invers (<strong>X<sup>T</sup>X</strong>)<sup>-1</sup> (atau selesaikan sistem linier).</li>
    <li>Kalikan dengan <strong>X<sup>T</sup>y</strong> untuk memperoleh vektor <strong>b</strong>.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan konseptual: pada kasus khusus p = 1 (dua kolom [1, x]), rumus matriks ini menghasilkan tepat rumus b<sub>0</sub> dan b<sub>1</sub> sederhana di Buku 19. Latihan: mengapa pada regresi berganda praktis komputer lebih sering menggunakan dekomposisi QR daripada membalik <strong>X<sup>T</sup>X</strong> secara langsung? (Kunci: demi kestabilan numerik dan mengurangi galat pembulatan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan ringkas rumus OLS bentuk matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan notasi matriks dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis urutan terbalik <strong>X<sup>T</sup>y</strong>(<strong>X<sup>T</sup>X</strong>)<sup>-1</sup> yang dimensinya tidak cocok.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung vektor koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung vektor koefisien b pada satu contoh kecil terpusat agar alur perkalian matriks mudah diikuti dengan tangan (Kutner et al., 2005, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun hasil X^T X dan X^T y pada contoh dua penjelas ortogonal</li>
    <li>Membaca solusi b_0, b_1, b_2</li>
    <li>Membentuk persamaan prediksi y_hat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data yang dua penjelasnya terpusat di nol dan saling ortogonal, matriks <strong>X<sup>T</sup>X</strong> berbentuk diagonal sehingga inversnya cukup membalik tiap elemen diagonal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hasil akhir dengan menghitung nilai pas &ycirc;<sub>i</sub> dan sisaan e<sub>i</sub> = y<sub>i</sub> - &ycirc;<sub>i</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data n = 4: (1, -1, -1, y=6), (1, -1, +1, y=10), (1, +1, -1, y=12), (1, +1, +1, y=16). Maka <strong>X<sup>T</sup>X</strong> = diag(4, 4, 4) dan <strong>X<sup>T</sup>y</strong> = [44, 12, 8]<sup>T</sup>. Solusi: <strong>b</strong> = [44/4, 12/4, 8/4]<sup>T</sup> = [11, 3, 2]<sup>T</sup>, jadi &ycirc; = 11 + 3x<sub>1</sub> + 2x<sub>2</sub>. Latihan: hitung &ycirc; untuk (x<sub>1</sub>=+1, x<sub>2</sub>=+1) dan sisaannya terhadap y = 16. (Kunci: &ycirc; = 11 + 3 + 2 = 16; e = 0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi numerik transparan penyelesaian persamaan normal.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat invers diagonal juga dipakai untuk melihat galat baku pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap matriks <strong>X<sup>T</sup>X</strong> selalu diagonal untuk data observasional umum.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kebenaran numerik vektor b melalui dua sifat ortogonal sisaan X^T e = 0 (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah sisaan sum(e_i) = 0</li>
    <li>Hasil kali tiap kolom penjelas dengan sisaan sama dengan 0</li>
    <li>Rata-rata nilai pas sama dengan rata-rata Y</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ciri khas taksiran kuadrat terkecil yang tepat adalah vektor sisaan <strong>e</strong> = <strong>y</strong> - <strong>Xb</strong> memenuhi <strong>X<sup>T</sup>e</strong> = <strong>0</strong>. Ini berarti &Sigma;e<sub>i</sub> = 0 dan &Sigma;x<sub>ij</sub>e<sub>i</sub> = 0 untuk setiap penjelas j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kembali <strong>X<sup>T</sup></strong> dengan vektor sisaan <strong>e</strong>; hasilnya harus nol (sampai pembulatan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh B di atas, seluruh empat nilai pas tepat sama dengan y sehingga <strong>e</strong> = [0, 0, 0, 0]<sup>T</sup> dan <strong>X<sup>T</sup>e</strong> = <strong>0</strong> terpenuhi. Latihan: jika ditemukan &Sigma;e<sub>i</sub> = 2,5 pada model berintersep, apa artinya? (Kunci: ada kesalahan hitung pada vektor <strong>b</strong> atau nilai pas &ycirc;.)</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi aljabar keabsahan solusi OLS.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat sama dengan regresi sederhana namun berlaku untuk setiap kolom X.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya &Sigma;e<sub>i</sub> = 0 tanpa memeriksa &Sigma;x<sub>ij</sub>e<sub>i</sub> = 0.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan sifat Gauss-Markov (BLUE) dan matriks ragam-peragam Cov(b) = sigma^2 (X^T X)^(-1) secara ringkas (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketakbiasan E(b) = beta</li>
    <li>Matriks ragam-peragam Cov(b) = sigma^2 (X^T X)^(-1)</li>
    <li>Sifat BLUE: linier, tak bias, ragam terkecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah asumsi nilai harapan galat nol, ragam galat konstan, dan galat tak berkorelasi, penduga <strong>b</strong> bersifat tak bias dengan matriks ragam-peragam Cov(<strong>b</strong>) = &sigma;<sup>2</sup>(<strong>X<sup>T</sup>X</strong>)<sup>-1</sup> serta memiliki ragam terkecil di antara semua penduga linier tak bias (<em>BLUE</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bahwa akar elemen diagonal ke-j dari MSE&middot;(<strong>X<sup>T</sup>X</strong>)<sup>-1</sup> adalah galat baku SE(b<sub>j</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh B dengan n = 4, k = 3, elemen diagonal (<strong>X<sup>T</sup>X</strong>)<sup>-1</sup> adalah 1/4 = 0,25. Jika s = 2,0, maka SE(b<sub>1</sub>) = 2,0 &times; &radic;0,25 = 1,0. Latihan: jika seluruh elemen matriks Cov(<strong>b</strong>) ditaksir dengan MSE&middot;(<strong>X<sup>T</sup>X</strong>)<sup>-1</sup>, apakah SE(b<sub>j</sub>) terletak di diagonal atau luar diagonal? (Kunci: akar kuadrat dari elemen diagonal utama.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan sifat teoretis OLS berganda tanpa pembuktian panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sumber rumus SE(b<sub>j</sub>) pada uji t parsial Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kovarians antar koefisien (elemen luar diagonal) selalu nol.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel pencatatan koefisien lengkap untuk setiap parameter model berganda (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris: Intersep, X_1, X_2, ..., X_p</li>
    <li>Kolom: Taksiran b_j, SE(b_j), Satuan</li>
    <li>Mencatat n, p, dan SSE di bawah tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format pencatatan koefisien yang teratur mencegah salah baca ketika jumlah peubah penjelas meningkat dari dua menjadi lima atau lebih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satuan asli tiap koefisien (satuan Y per satuan X<sub>j</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Intersep (15,0 | SE 3,2 | juta) | Iklan X<sub>1</sub> (2,5 | SE 0,6 | juta/juta) | Tenaga penjual X<sub>2</sub> (4,0 | SE 1,1 | juta/orang). Latihan: mengapa satuan b<sub>1</sub> dan b<sub>2</sub> berbeda? (Kunci: karena pembaginya mengikuti satuan masing-masing peubah X<sub>j</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar tabel koefisien awal.</p>

  <h4>Keterkaitan</h4>
  <p>Dilengkapi kolom t dan p pada Bab 5 serta dipakai kembali pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan besarnya nilai mentah b<sub>1</sub> dan b<sub>2</sub> langsung untuk menilai peubah paling penting tanpa memperhatikan satuan X.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Tafsiran koefisien parsial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami makna sebenarnya koefisien regresi parsial b_j, perbedaan arah dengan korelasi sederhana, dan batas penafsirannya.</p>

  <details>
  <summary><h3>A. Makna parsial dengan peubah lain tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep efek parsial (ceteris paribus) sebagai perubahan rata-rata Y per satu satuan X_j ketika seluruh X lain tetap (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran b_j = turunan parsial rata-rata Y terhadap X_j</li>
    <li>Analogi membandingkan dua kelompok dengan nilai X_lain sama</li>
    <li>Sifat aditif tanpa interaksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model linier tanpa suku interaksi, koefisien b<sub>j</sub> menyatakan taksiran perubahan rata-rata Y ketika X<sub>j</sub> bertambah tepat 1 satuan sementara semua peubah penjelas lain ditahan konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap interpretasi b<sub>j</sub> selalu menyertakan klausa 'dengan peubah lain tetap'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model harga rumah (juta rupiah) = 200 + 8(luas m<sup>2</sup>) - 15(jarak km): dua rumah yang luasnya sama persis namun berbeda jarak 1 km diprediksi rata-rata berselisih harga Rp15 juta lebih murah untuk yang lebih jauh. Latihan: bila dua rumah sama-sama berjarak 5 km, berapa selisih rata-rata harga jika luasnya berbeda 10 m<sup>2</sup>? (Kunci: 8 &times; 10 = Rp80 juta.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tafsiran parsial model linier aditif; model interaksi dibahas lebih lanjut pada analisis lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kalimat kesimpulan awal Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan b<sub>1</sub> sebagai efek ketika X<sub>2</sub> ikut berubah mengikuti tren historis.</p>
  </details>

  <details>
  <summary><h3>B. Contoh tafsiran dua penjelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tafsiran parsial pada dua contoh praktis yang menunjukkan efek saling mengendalikan antar peubah (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 1: suhu dan waktu reaksi terhadap hasil</li>
    <li>Contoh 2: pengalaman dan jam pelatihan terhadap kinerja</li>
    <li>Perbandingan b_j model berganda vs sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua peubah penjelas sama-sama memengaruhi Y, memasukkan keduanya memungkinkan kita memisahkan sumbangan masing-masing peubah secara adil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan satu kalimat tafsiran untuk tiap koefisien b<sub>1</sub> dan b<sub>2</sub> secara sejajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model kinerja = 40 + 1,8(pengalaman tahun) + 0,5(jam pelatihan). Artinya: di antara pegawai dengan jam pelatihan sama, tiap tambahan 1 tahun pengalaman berkaitan dengan kenaikan rata-rata kinerja 1,8 poin; di antara pegawai dengan pengalaman sama, tiap tambahan 1 jam pelatihan berkaitan dengan kenaikan 0,5 poin. Latihan: jika seorang pegawai tidak berubah jam pelatihannya dan pengalamannya bertambah 3 tahun, berapa prediksi kenaikan kinerjanya? (Kunci: 1,8 &times; 3 = 5,4 poin.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan interpretasi sejajar untuk dua penjelas.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir umum pada Bab 12 subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 1,8 dan 0,5 sebagai satu angka untuk perubahan 1 tahun pengalaman saja.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa arah tafsiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa tanda koefisien parsial dapat berlawanan dengan tanda korelasi sederhana akibat korelasi antar penjelas (Kutner et al., 2005, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus pembalikan tanda mirip paradoks Simpson</li>
    <li>Membedakan asosiasi marginal dari asosiasi bersyarat</li>
    <li>Kapan tanda berlawanan masuk akal secara domain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sangat mungkin korelasi sederhana antara X<sub>1</sub> dan Y bernilai positif, sementara koefisien parsial b<sub>1</sub> dalam model yang juga memuat X<sub>2</sub> bernilai negatif. Ini terjadi bila X<sub>1</sub> dan X<sub>2</sub> berkorelasi kuat dan X<sub>2</sub> punya efek dominan pada Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah pembalikan tanda masuk akal secara logika lapangan atau justru gejala kolinearitas berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh klasik: secara mentah, konsumsi es krim berkorelasi positif dengan jumlah kejadian tenggelam. Ketika suhu udara dimasukkan ke model berganda, pengaruh es krim mendekati nol karena suhu adalah penyebab bersama keduanya. Latihan: apakah perubahan tanda koefisien saat peubah lain ditambahkan selalu berarti kesalahan rumus? (Kunci: tidak; bisa jadi karena mengendalikan peubah pengganggu atau karena kolinearitas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis arah koefisien parsial vs marginal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke topik kolinearitas pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus peubah pengendali hanya karena membuat tanda b<sub>1</sub> berubah.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan batas tafsiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan tiga batas utama dalam menafsirkan koefisien parsial pada data observasional (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas 1: tidak dapat menahan X_lain tetap bila kombinasi mustahil</li>
    <li>Batas 2: asosiasi bersyarat belum tentu kausal</li>
    <li>Batas 3: pengaruh peubah terlewat (omitted variable)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat 'dengan peubah lain tetap' bisa menyesatkan bila dalam kenyataan mustahil mengubah satu peubah tanpa mengubah peubah lain (misalnya mengubah luas bangunan drastis tanpa mengubah jumlah kamar pada rumah standar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kombinasi nilai (x<sub>1</sub>, x<sub>2</sub>) yang ditafsirkan masih berada di dalam sebaran bersama data latih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data rumah, menaikkan luas bangunan dari 50 m<sup>2</sup> menjadi 300 m<sup>2</sup> sambil menahan jumlah kamar tetap 1 kamar adalah ekstrapolasi kombinasi yang tidak realistis. Latihan: apa yang terjadi pada b<sub>1</sub> jika ada peubah penting X<sub>3</sub> yang berkorelasi dengan X<sub>1</sub> tetapi lupa dimasukkan ke model? (Kunci: taksiran b<sub>1</sub> menjadi bias karena menyerap sebagian efek X<sub>3</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Batas substantif tafsiran parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemeriksaan cakupan model pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan b<sub>j</sub> sebagai efek kausal pasti pada studi observasional tanpa kontrol eksperimen.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menulis tafsiran koefisien parsial untuk tiga contoh berbeda termasuk peubah skala persen dan skala ratusan (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menafsirkan b_j saat X berskala kecil (0,01) atau besar (1000)</li>
    <li>Menghitung dampak perubahan k satuan X_j</li>
    <li>Menghindari salah baca satuan intersep</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tafsiran satu satuan sering tidak praktis bila X diukur dalam satuan sangat kecil (misalnya persen desimal) atau sangat besar (misalnya miliar). Mengalikan b<sub>j</sub> dengan perubahan wajar (misal 10 satuan) membuat tafsiran lebih bermakna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kalikan b<sub>j</sub> dengan besar perubahan X<sub>j</sub> yang masuk akal secara lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b<sub>1</sub> = 0,04 juta rupiah per Rp1.000 biaya iklan, lebih jelas dikatakan 'tiap tambahan Rp100.000 iklan berkaitan dengan kenaikan rata-rata Rp4 juta'. Latihan: jika b<sub>2</sub> = -0,25 menit per 1% kenaikan efisiensi mesin, berapa prediksi penghematan waktu untuk kenaikan efisiensi 10%? (Kunci: -0,25 &times; 10 = -2,5 menit.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penyesuaian skala tafsiran koefisien parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 4 dengan komunikasi hasil Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan intersep secara harfiah ketika nilai X<sub>1</sub> = 0 dan X<sub>2</sub> = 0 mustahil secara fisik.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan plot sisaan parsial atau cek konsistensi antar model untuk memeriksa keandalan koefisien parsial (Weisberg, 2014, Bab 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kestabilan tanda dan besar b_j terhadap satu titik ekstrem</li>
    <li>Cek apakah galat baku SE(b_j) jauh membengkak</li>
    <li>Menandai kebutuhan cek VIF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika mengeluarkan satu pengamatan atau menambah satu peubah penjelas yang mirip membuat b<sub>j</sub> melonjak drastis atau berbalik tanda, artinya koefisien parsial tersebut belum stabil dan perlu diperiksa terhadap pencilan atau kolinearitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap lompatan besar nilai b<sub>j</sub> atau SE(b<sub>j</sub>) saat mengeksplorasi model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model dua penjelas, b<sub>1</sub> = 3,2 (SE = 0,5). Saat peubah ketiga X<sub>3</sub> ditambahkan, b<sub>1</sub> berubah menjadi -1,8 (SE = 4,9). Lonjakan SE hampir sepuluh kali lipat adalah tanda kuat adanya kolinearitas tinggi. Latihan: tanda cepat apa yang muncul pada SE(b<sub>j</sub>) ketika kolinearitas parah? (Kunci: nilai SE(b<sub>j</sub>) membengkak besar sehingga uji t menjadi tidak signifikan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnostik kestabilan koefisien parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 5 (uji t parsial) dan Bab 9 (kolinearitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada b<sub>j</sub> bernilai sangat besar padahal SE(b<sub>j</sub>) juga sangat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Uji t parsial</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan pengujian hipotesis bagi masing-masing koefisien regresi berganda secara parsial dengan syarat seluruh peubah lain sudah berada di dalam model.</p>

  <details>
  <summary><h3>A. Hipotesis tiap koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan hipotesis nol dan tandingan uji t parsial serta derajat bebasnya df = n - p - 1 (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hipotesis H_0: beta_j = 0 (dengan X lain tetap di model)</li>
    <li>Statistik uji t_j = b_j / SE(b_j)</li>
    <li>Derajat bebas df = n - p - 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji t parsial menguji H<sub>0</sub>: &beta;<sub>j</sub> = 0 melawan H<sub>1</sub>: &beta;<sub>j</sub> &ne; 0 ketika semua peubah penjelas lain sudah dimasukkan. Statistik ujinya adalah t<sub>j</sub> = b<sub>j</sub> / SE(b<sub>j</sub>) yang mengikuti sebaran t<sub>n-p-1</sub> di bawah H<sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca setiap uji t parsial sebagai uji sumbangan tambahan peubah X<sub>j</sub> terhadap model yang sudah berisi penjelas lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model 3 penjelas dengan n = 24, derajat bebasnya adalah df = 24 - 3 - 1 = 20. Jika b<sub>2</sub> = 1,80 dan SE(b<sub>2</sub>) = 0,60, maka t<sub>2</sub> = 3,00. Karena |3,00| &gt; t<sub>0,025;20</sub> = 2,086, tolak H<sub>0</sub>. Latihan: apa makna menolak H<sub>0</sub> untuk X<sub>2</sub>? (Kunci: X<sub>2</sub> memberi sumbangan linier nyata terhadap Y setelah pengaruh X<sub>1</sub> dan X<sub>3</sub> diperhitungkan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji t parsial satu koefisien; uji bersama dibahas di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas uji t sederhana Buku 20 Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan uji t parsial gagal tolak sebagai bukti X<sub>j</sub> sama sekali tidak berhubungan dengan Y secara tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Contoh uji satu koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pengujian lengkap satu koefisien parsial dan menghitung selang kepercayaannya dari tabel keluaran regresi (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung t_j = (b_j - beta_j0) / SE(b_j)</li>
    <li>Menghitung SK 95% b_j plus/minus t_(alpha/2, n-p-1) * SE(b_j)</li>
    <li>Keputusan dari nilai kritis dan nilai p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan 100(1 - &alpha;)% bagi masing-masing koefisien parsial adalah b<sub>j</sub> &plusmn; t<sub>&alpha;/2, n-p-1</sub> &middot; SE(b<sub>j</sub>), mempertahankan dualitas yang sama dengan uji t parsial dua arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan uji t dan hitung selang kepercayaan secara berurutan untuk satu koefisien target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model dengan n = 19, p = 2 (df = 16): b<sub>1</sub> = 2,40, SE(b<sub>1</sub>) = 1,00, t<sub>0,025;16</sub> = 2,120. Maka t<sub>1</sub> = 2,40 &gt; 2,120 (tolak H<sub>0</sub>). SK 95% = 2,40 &plusmn; 2,120 = [0,28; 4,52]. Latihan: apakah klaim H<sub>0</sub>: &beta;<sub>1</sub> = 3,00 ditolak pada &alpha; = 0,05? (Kunci: gagal ditolak karena 3,00 berada di dalam [0,28; 4,52].)</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur hitung uji t parsial dan selang kepercayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Format ini dipakai lagi pada latihan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai t kritis untuk df = n - 2 alih-alih df = n - p - 1.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa nilai t parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kemungkinan hasil uji t parsial kontradiktif dengan uji F simultan akibat kolinearitas (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua uji t gagal tolak namun uji F sangat signifikan</li>
    <li>Pengaruh galat baku SE(b_j) yang membengkak</li>
    <li>Menghindari uji t bertubi-tubi tanpa koreksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fenomena khas regresi berganda adalah uji F simultan sangat signifikan tetapi masing-masing uji t parsial gagal menolak H<sub>0</sub>. Itu terjadi ketika dua atau lebih penjelas sangat berkorelasi sehingga perangkat lunak kesulitan memisahkan sumbangan unik masing-masing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menghapus seluruh peubah sekaligus hanya karena semua uji t tidak signifikan saat uji F signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X<sub>1</sub> dan X<sub>2</sub> memiliki korelasi r = 0,98, model gabungan memberi R<sup>2</sup> = 0,90 (F sangat besar), tetapi masing-masing SE membengkak sehingga p uji t menjadi 0,20 dan 0,25. Latihan: mengapa menghapus kedua peubah itu sekaligus merupakan kesalahan besar? (Kunci: karena bersama-sama mereka menjelaskan 90% keragaman Y.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kritis konflik uji t parsial vs uji F.</p>

  <h4>Keterkaitan</h4>
  <p>Diterangkan mekanismenya pada Bab 9 (kolinearitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus dua peubah berkorelasi secara serentak karena keduanya memiliki p &gt; 0,05.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan keberartian parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kesimpulan keberartian parsial yang menyebutkan peubah lain yang ikut dikendalikan (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klausa 'setelah memperhitungkan peubah lain'</li>
    <li>Membedakan tidak signifikan dari nol tepat</li>
    <li>Menyertakan SK 95% sebagai rentang efek</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan uji t parsial selalu bersyarat pada kumpulan peubah lain yang ada di dalam model. Bila susunan peubah berubah, status keberartian X<sub>j</sub> dapat ikut berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan secara eksplisit model lengkap mana yang sedang diuji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah memperhitungkan umur bangunan dan jarak ke pusat kota, luas bangunan berpengaruh nyata terhadap harga rumah (t = 5,40; df = 36; p &lt; 0,001). Latihan: mengapa status signifikansi X<sub>1</sub> bisa berubah jika X<sub>3</sub> dikeluarkan dari model? (Kunci: karena sumbangan unik X<sub>1</sub> dihitung ulang terhadap himpunan peubah yang tersisa.)</p>

  <h4>Batas Cakupan</h4>
  <p>Ketepatan kalimat kesimpulan uji t parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pelaporan pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan sebuah peubah 'selalu signifikan' terlepas dari peubah lain yang dimasukkan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan uji t parsial dengan metode seleksi peubah di mana peubah ber-p besar dipertimbangkan keluar satu per satu (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji t parsial sebagai dasar eliminasi mundur</li>
    <li>Keluarkan satu peubah per langkah lalu taksir ulang</li>
    <li>Cek perubahan koefisien peubah tersisa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika menyederhanakan model, jangan pernah membuang semua peubah ber-p besar sekaligus. Keluarkan satu peubah dengan |t| terkecil terlebih dahulu, taksir ulang model, lalu periksa kembali nilai t peubah yang tersisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati apakah sisaan s memburuk tajam saat peubah tersebut dikeluarkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X<sub>3</sub> dan X<sub>4</sub> sama-sama memiliki p &gt; 0,05 karena berkorelasi kuat, mengeluarkan X<sub>4</sub> saja sering langsung membuat X<sub>3</sub> menjadi sangat signifikan (p &lt; 0,01). Latihan: mengapa eliminasi dilakukan satu per satu, bukan sekaligus? (Kunci: karena korelasi antar penjelas menyebabkan nilai p peubah lain berubah drastis begitu satu peubah keluar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip penggunaan uji t parsial dalam penyederhanaan model.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar menuju Bab 10 (Pemilihan peubah bertahap).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang semua peubah dengan p &gt; 0,05 dalam satu langkah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Uji F simultan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tabel ANOVA regresi berganda dan uji F simultan untuk menilai apakah seluruh peubah penjelas secara bersama-sama berarti.</p>

  <details>
  <summary><h3>A. Hipotesis bersama seluruh koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan hipotesis nol uji F simultan H_0: beta_1 = beta_2 = ... = beta_p = 0 (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H_0: seluruh kemiringan bersama-sama nol</li>
    <li>H_1: setidaknya satu beta_j tidak nol</li>
    <li>Derajat bebas df_reg = p dan df_galat = n - p - 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji F simultan menguji hipotesis nol bersama H<sub>0</sub>: &beta;<sub>1</sub> = &beta;<sub>2</sub> = ... = &beta;<sub>p</sub> = 0 melawan H<sub>1</sub>: minimal ada satu j sehingga &beta;<sub>j</sub> &ne; 0. Statistik ujinya F = MSR / MSE = (SSR / p) / (SSE / (n - p - 1)) ~ F<sub>p, n-p-1</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa df<sub>reg</sub> kini sama dengan p (banyaknya penjelas), bukan lagi 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model dengan p = 3 peubah penjelas dan n = 24 pengamatan: df<sub>reg</sub> = 3, df<sub>galat</sub> = 20, df<sub>total</sub> = 23. Latihan: jika H<sub>0</sub> ditolak pada uji F simultan, apakah itu berarti seluruh tiga peubah penjelas pasti signifikan? (Kunci: tidak, itu hanya berarti setidaknya satu peubah penjelas berbeda dari nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Hipotesis dan derajat bebas uji F simultan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji t parsial Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan penolakan uji F berarti seluruh koefisien &beta;<sub>1</sub> sampai &beta;<sub>p</sub> semuanya tak nol.</p>
  </details>

  <details>
  <summary><h3>B. Contoh uji F model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel ANOVA dan menghitung statistik F simultan untuk model regresi berganda (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung MSR = SSR / p</li>
    <li>Menghitung MSE = SSE / (n - p - 1)</li>
    <li>Menghitung F = MSR / MSE dan membandingkan dengan F kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus dasar SST = SSR + SSE tetap berlaku penuh pada regresi berganda. Nilai F yang jauh di atas 1 menandakan keragaman rata-rata yang dijelaskan per peubah jauh melampaui keragaman acak sisaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris Regresi, Galat, dan Total lalu hitung MSR, MSE, dan F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui n = 24, p = 3, SSR = 450, SSE = 200. Maka SST = 650, df<sub>reg</sub> = 3, df<sub>galat</sub> = 20, MSR = 450/3 = 150, MSE = 200/20 = 10, sehingga F = 150/10 = 15,00. Karena F = 15,00 &gt; F<sub>0,05;3,20</sub> = 3,10, tolak H<sub>0</sub>. Latihan: hitung F bila SSR = 240, SSE = 320, p = 2, dan n = 19. (Kunci: df<sub>galat</sub> = 16; MSR = 120; MSE = 20; F = 120/20 = 6,00.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan tabel ANOVA regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menghasilkan R<sup>2</sup> berganda pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi SSR dengan p + 1 (ikut menghitung intersep) alih-alih p.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa nilai F model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa bahwa identitas F = t^2 tidak lagi berlaku pada regresi berganda dan memeriksa hubungan F dengan R-kuadrat (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus penghubung F = [R^2 / p] / [(1 - R^2) / (n - p - 1)]</li>
    <li>Mengapa F tidak sama dengan kuadrat salah satu t_j</li>
    <li>Uji silang jumlah derajat bebas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada regresi berganda (p &ge; 2), nilai F tidak lagi sama dengan kuadrat salah satu uji t parsial. Namun F tetap berhubungan pasti dengan R<sup>2</sup> melalui F = (R<sup>2</sup>/p) / ((1 - R<sup>2</sup>)/(n - p - 1)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus penghubung F dan R<sup>2</sup> sebagai audit cepat terhadap salah ketik tabel ANOVA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh B: R<sup>2</sup> = 450/650 = 0,6923. Cek: (0,6923/3) / (0,3077/20) = 0,23077 / 0,015385 = 15,00, tepat sama dengan nilai F sebelumnya. Latihan: jika p = 4, n = 25, dan R<sup>2</sup> = 0,50, hitung F. (Kunci: (0,50/4) / (0,50/20) = 0,125 / 0,025 = 5,00.)</p>

  <h4>Batas Cakupan</h4>
  <p>Uji silang aljabar antara uji F dan R<sup>2</sup> berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan sifat regresi sederhana (Buku 20 Bab 5) dari berganda.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha membandingkan F hitung dengan kuadrat t<sub>1</sub> pada model dua peubah atau lebih.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan keberartian simultan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan makna uji F simultan dalam urutan yang benar sebelum meninjau uji t parsial tiap peubah (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: uji F simultan sebagai gerbang awal</li>
    <li>Langkah 2: bila F signifikan, telusuri uji t parsial</li>
    <li>Melaporkan F_(p, n-p-1) dan nilai p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji F simultan berfungsi sebagai gerbang keseluruhan: jika H<sub>0</sub> bersama gagal ditolak, artinya belum ada bukti model lebih baik daripada rata-rata polos y&#772;, sehingga menafsirkan satu per satu nilai t parsial harus sangat berhati-hati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan statistik F, pasangan derajat bebas (p; n - p - 1), dan nilai p secara lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji F simultan signifikan (F<sub>3,20</sub> = 15,00; p &lt; 0,001), sehingga setidaknya satu dari ketiga peubah penjelas berkontribusi nyata menjelaskan keragaman respon Y. Latihan: mengapa melaporkan uji F sebelum uji t parsial membantu mengurangi temuan palsu? (Kunci: karena uji F melindungi dari risiko kebetulan ketika kita memeriksa banyak uji t sekaligus.)</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan interpretasi baku pada regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 17 Tabel ringkasan model.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih satu uji t yang kebetulan p = 0,04 dari 10 penjelas acak meski uji F simultan memberi p = 0,55.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel ANOVA regresi berganda dengan derajat bebas eksplisit p dan n - p - 1 (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris: Regresi (db = p), Galat (db = n - p - 1), Total (db = n - 1)</li>
    <li>Kolom: JK, db, KT, F, p</li>
    <li>Tambahan R^2 dan s di catatan bawah tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyertakan p dan n - p - 1 di kolom db memudahkan peninjau memverifikasi ukuran contoh sekaligus jumlah peubah penjelas dalam satu pandangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jumlah baris db (p + (n - p - 1) = n - 1) dan jumlah baris JK (SSR + SSE = SST).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regresi (JK=450, db=3, KT=150, F=15,00, p&lt;0,001) | Galat (JK=200, db=20, KT=10) | Total (JK=650, db=23). Latihan: dari tabel tersebut, berapa nilai n dan s? (Kunci: n = 23 + 1 = 24; s = &radic;10 &approx; 3,16.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar tabel ANOVA regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jumlah kuadrat yang tidak dijumlahkan tepat ke SST.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Koefisien determinasi berganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan koefisien determinasi berganda R-kuadrat serta sifat monoton naiknya saat peubah baru ditambahkan.</p>

  <details>
  <summary><h3>A. R-kuadrat model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan R-kuadrat berganda sebagai proporsi variasi Y yang diterangkan bersama oleh seluruh p peubah penjelas (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R^2 = SSR / SST = 1 - SSE / SST</li>
    <li>Makna sebagai kuadrat korelasi antara y dan y_hat</li>
    <li>Rentang 0 sampai 1 pada model berintersep</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sama seperti regresi sederhana, R<sup>2</sup> = SSR / SST = 1 - SSE/SST. Pada regresi berganda, R<sup>2</sup> juga tepat sama dengan kuadrat korelasi Pearson antara nilai amatan y<sub>i</sub> dan nilai prediksi model &ycirc;<sub>i</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R<sup>2</sup> untuk mengukur kecocokan gabungan seluruh penjelas di dalam contoh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika korelasi antara nilai aktual penjualan dan prediksi model tiga peubah adalah 0,90, maka R<sup>2</sup> = 0,90<sup>2</sup> = 0,81 atau 81%. Latihan: bila SST = 800 dan SSE = 240, hitung R<sup>2</sup>. (Kunci: R<sup>2</sup> = 1 - 240/800 = 0,70 atau 70%.)</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi R<sup>2</sup> berganda pada model berintersep.</p>

  <h4>Keterkaitan</h4>
  <p>Berbeda dari R<sup>2</sup> terkoreksi (Bab 8) dan model tanpa intersep (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap R<sup>2</sup> sama dengan jumlah kuadrat korelasi sederhana tiap X<sub>j</sub> terhadap Y.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung R-kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan R-kuadrat saat satu peubah penjelas baru ditambahkan ke model (Kutner et al., 2005, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 model awal (p = 1) vs model perluasan (p = 2)</li>
    <li>Selisih delta R^2 sebagai sumbangan tambahan</li>
    <li>Pemantauan s bersamaan dengan R^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan R<sup>2</sup> saat memasukkan X<sub>2</sub> ke model yang sudah memuat X<sub>1</sub> mengukur seberapa besar penurunan SSE relatif terhadap total SST.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah s (galat baku regresi) benar-benar turun saat R<sup>2</sup> naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model 1 (X<sub>1</sub> saja, n = 20): SSE = 180, SST = 500, R<sup>2</sup> = 0,64, s = &radic;(180/18) = 3,16. Model 2 (X<sub>1</sub> + X<sub>2</sub>): SSE = 175, R<sup>2</sup> = 0,65, s = &radic;(175/17) = 3,21. Meski R<sup>2</sup> naik tipis, galat s justru naik. Latihan: mengapa s naik padahal SSE turun? (Kunci: karena pembagi derajat bebas turun dari 18 menjadi 17 lebih cepat daripada penurunan SSE.)</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh konkret kenaikan R<sup>2</sup> semu.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi pengenalan R<sup>2</sup> terkoreksi pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih Model 2 hanya karena 0,65 lebih besar daripada 0,64.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kenaikan R-kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara intuitif mengapa menambah peubah apa pun tidak pernah menurunkan R-kuadrat (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat monoton tidak turun dari R^2</li>
    <li>Akibat: peubah derau acak pun menaikkan R^2 sedikit</li>
    <li>Bahaya overfitting ketika p mendekati n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah peubah penjelas baru membuat ruang solusi kuadrat terkecil makin luas sehingga nilai minimum SSE tidak pernah membesar. Akibatnya, R<sup>2</sup> tidak pernah turun dan bahkan naik mendekati 1 ketika p mendekati n - 1, walaupun peubah tambahan itu angka acak murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah membandingkan dua model berbeda jumlah peubah hanya memakai R<sup>2</sup> biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Anda punya n = 10 pengamatan dan memasukkan 9 peubah angka acak tanpa hubungan nyata, model akan menghasilkan R<sup>2</sup> = 1,00 sempurna namun gagal total memprediksi data baru. Latihan: apa yang terjadi pada SSE ketika satu peubah acak ditambahkan? (Kunci: SSE tetap sama atau turun sedikit; tidak pernah naik.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kelemahan pokok R<sup>2</sup> biasa pada seleksi model.</p>

  <h4>Keterkaitan</h4>
  <p>Diperbaiki oleh R<sup>2</sup> terkoreksi di Bab 8 dan seleksi bertahap di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sebanyak mungkin kolom data semata-mata demi mengejar R<sup>2</sup> tertinggi.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan daya jelas model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan daya jelas model berganda dengan menyebut jumlah penjelas p, ukuran contoh n, dan galat baku s (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 tanpa satuan vs s dalam satuan Y</li>
    <li>Sebutkan p dan n untuk transparansi overfitting</li>
    <li>Hindari klaim kausal atau prediksi sempurna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melaporkan R<sup>2</sup> bersama p, n, dan s membuat pembaca langsung tahu apakah angka kecocokan yang tinggi didukung derajat bebas yang sehat atau sekadar efek terlalu banyak peubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan empat angka serangkai: R<sup>2</sup>, s, p, dan n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model dengan p = 3 penjelas pada n = 40 pengamatan menjelaskan 78,4% variasi harga rumah (R<sup>2</sup> = 0,784; s = 42,5 juta rupiah). Latihan: jika n = 8 dan p = 5 menghasilkan R<sup>2</sup> = 0,91, peringatan apa yang wajib disertakan? (Kunci: peringatan risiko overfitting karena derajat bebas galat tersisa hanya 2.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pelaporan seimbang daya jelas model berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan jumlah peubah p ketika memamerkan R<sup>2</sup> tinggi pada contoh kecil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menghitung R-kuadrat dari nilai korelasi prediksi atau tabel ANOVA pada beberapa kandidat model (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung R^2 dari SSR dan SST</li>
    <li>Menghitung selisih tambahan R^2 antar model bersarang</li>
    <li>Menghitung SSE dari R^2 dan SST</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model bersarang (model kecil merupakan bagian dari model besar), selisih R<sup>2</sup><sub>besar</sub> - R<sup>2</sup><sub>kecil</sub> selalu nol atau positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hubungan SSE = (1 - R<sup>2</sup>)&middot;SST untuk memverifikasi penurunan galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: SST = 1.000. Model A (1 peubah) memberi R<sup>2</sup> = 0,60; Model B (2 peubah) memberi R<sup>2</sup> = 0,72. Berapa SSE masing-masing dan penurunan SSE? (Kunci: SSE<sub>A</sub> = 400; SSE<sub>B</sub> = 280; penurunan SSE = 120.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perhitungan cepat R<sup>2</sup> model bersarang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan banding R<sup>2</sup> vs R<sup>2</sup> terkoreksi pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa kedua model harus memakai peubah respon Y dan contoh n yang persis sama agar R<sup>2</sup> dapat dibandingkan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingatkan bahwa R-kuadrat tinggi tidak melindungi model dari koefisien parsial tak stabil atau asumsi sisaan yang rusak (Weisberg, 2014, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 tinggi tetap bisa memuat pola lengkung atau corong</li>
    <li>Kolinearitas dapat berdampingan dengan R^2 tinggi</li>
    <li>Periksa plot sisaan sebelum memuji R^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model regresi berganda dapat mencapai R<sup>2</sup> = 0,92 sekaligus memiliki kolinearitas parah dan heteroskedastisitas berat. Oleh sebab itu, pemeriksaan sisaan dan VIF tetap wajib.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R<sup>2</sup> bersama plot sisaan terhadap nilai pas dan statistik kolinearitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah model penjualan dengan R<sup>2</sup> = 0,93 masih menunjukkan sisaan melengkung tajam saat promosi sangat tinggi. Artinya hubungan nonlinier masih belum tertangkap. Latihan: apakah R<sup>2</sup> tinggi meniadakan kebutuhan memeriksa plot sisaan? (Kunci: tidak.)</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi evaluasi R<sup>2</sup> dengan diagnostik sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke Bab 9 (kolinearitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa sisaan segera setelah R<sup>2</sup> melampaui 0,90.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Koefisien determinasi terkoreksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan koefisien determinasi terkoreksi (adjusted R-squared) yang memberi penalti terhadap penambahan peubah tidak berguna.</p>

  <details>
  <summary><h3>A. Koreksi derajat bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan rumus R-kuadrat terkoreksi menggunakan perbandingan MSE terhadap MST (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R^2_adj = 1 - MSE / MST = 1 - (1 - R^2)*(n - 1)/(n - p - 1)</li>
    <li>Penalti ketika p bertambah tanpa penurunan SSE memadai</li>
    <li>Bisa bernilai negatif bila model sangat buruk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Koefisien determinasi terkoreksi</em> dirumuskan sebagai R<sup>2</sup><sub>adj</sub> = 1 - MSE / MST = 1 - (1 - R<sup>2</sup>)&middot;(n - 1)/(n - p - 1). Nilai ini hanya naik apabila peubah baru mampu menurunkan MSE (ekuivalen dengan statistik |t| peubah baru lebih dari 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R<sup>2</sup><sub>adj</sub> ketika membandingkan model bersarang maupun tak bersarang dengan jumlah penjelas p berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika R<sup>2</sup> = 0,64, n = 20, dan p = 1: R<sup>2</sup><sub>adj</sub> = 1 - (0,36)(19/18) = 0,620. Jika p bertambah menjadi 2 dan R<sup>2</sup> hanya naik ke 0,65: R<sup>2</sup><sub>adj</sub> = 1 - (0,35)(19/17) = 0,609 (justru turun). Latihan: kapan R<sup>2</sup><sub>adj</sub> bisa bernilai negatif? (Kunci: ketika R<sup>2</sup> sangat kecil relatif terhadap rasio p/(n - 1), sehingga MSE &gt; MST.)</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi dan sifat penalti R<sup>2</sup> terkoreksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab kelemahan R<sup>2</sup> biasa di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira R<sup>2</sup><sub>adj</sub> selalu lebih besar daripada R<sup>2</sup> biasa (padahal selalu R<sup>2</sup><sub>adj</sub> &le; R<sup>2</sup>).</p>
  </details>

  <details>
  <summary><h3>B. Contoh banding R-kuadrat dan terkoreksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan R-kuadrat biasa dan terkoreksi pada rangkaian tiga kandidat model berbeda jumlah peubah (Kutner et al., 2005, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model A (p = 1), Model B (p = 2), Model C (p = 3)</li>
    <li>Memilih model berdasarkan R^2_adj tertinggi</li>
    <li>Menghubungkan dengan penurunan s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih model dengan R<sup>2</sup><sub>adj</sub> tertinggi secara aljabar selalu sama persis dengan memilih model yang memiliki nilai MSE (atau galat baku regresi s) paling kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan berisi kolom p, R<sup>2</sup>, R<sup>2</sup><sub>adj</sub>, dan s secara berdampingan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 25: Model A (p=1): R<sup>2</sup>=0,700, R<sup>2</sup><sub>adj</sub>=0,687. Model B (p=2): R<sup>2</sup>=0,760, R<sup>2</sup><sub>adj</sub>=0,738. Model C (p=3): R<sup>2</sup>=0,765, R<sup>2</sup><sub>adj</sub>=0,732. Model terbaik menurut R<sup>2</sup><sub>adj</sub> adalah Model B, bukan Model C. Latihan: model mana yang pasti memiliki nilai s paling kecil? (Kunci: Model B.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi praktis perbandingan R<sup>2</sup><sub>adj</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke seleksi peubah Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memilih Model C karena R<sup>2</sup> biasanya paling tinggi (0,765).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa penalti peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan antara kenaikan R-kuadrat terkoreksi dan ambang |t| > 1 serta alasan penaltinya termasuk ringan (Weisberg, 2014, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2_adj naik jika dan hanya jika |t_j| &gt; 1</li>
    <li>Ambang |t| &gt; 1 lebih longgar daripada uji nyata alpha = 0,05</li>
    <li>Selisih R^2 - R^2_adj melebar saat p/n besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah satu peubah baru menaikkan R<sup>2</sup><sub>adj</sub> apabila statistik t parsialnya memenuhi |t| &gt; 1. Karena pada &alpha; = 0,05 nilai kritis t biasanya sekitar 2, model dengan R<sup>2</sup><sub>adj</sub> maksimum masih dapat memuat peubah yang tidak signifikan secara statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan gunakan R<sup>2</sup><sub>adj</sub> sebagai satu-satunya kriteria seleksi; padukan dengan uji t/F dan kesederhanaan model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah peubah dengan t = 1,35 (p = 0,19) tetap menaikkan R<sup>2</sup><sub>adj</sub> sedikit meskipun belum signifikan pada taraf 5%. Latihan: kapan selisih antara R<sup>2</sup> dan R<sup>2</sup><sub>adj</sub> menjadi sangat besar? (Kunci: ketika jumlah peubah p mendekati ukuran contoh n.)</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat kekuatan penalti R<sup>2</sup> terkoreksi.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar perbandingan kriteria AIC/BIC atau p-value pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap R<sup>2</sup><sub>adj</sub> maksimum otomatis hanya menyisakan peubah ber-p &lt; 0,05.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan pilihan ukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan memakai R-kuadrat biasa dan kapan memakai R-kuadrat terkoreksi dalam laporan (Draper &amp; Smith, 1998, Bab 15).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 untuk komunikasi deskriptif proporsi variasi</li>
    <li>R^2_adj untuk perbandingan model berbeda jumlah peubah</li>
    <li>Selalu laporkan s bersamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R<sup>2</sup> biasa tetap lebih mudah ditafsirkan sebagai persentase variasi yang dijelaskan, sedangkan R<sup>2</sup><sub>adj</sub> dipakai sebagai alat pembanding yang lebih adil antar kandidat model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan keduanya bersama dalam laporan regresi berganda agar tidak ada informasi yang tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model B menjelaskan 76,0% variasi penjualan dalam contoh (R<sup>2</sup> = 0,760; R<sup>2</sup><sub>adj</sub> = 0,738; s = 3,2 juta), unggul dari Model A dan Model C. Latihan: apakah R<sup>2</sup><sub>adj</sub> dapat ditafsirkan persis sebagai 'persentase variasi Y yang dijelaskan'? (Kunci: tidak secara harfiah, karena ia mengandung koreksi derajat bebas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan pelaporan ganda R<sup>2</sup> dan R<sup>2</sup><sub>adj</sub>.</p>

  <h4>Keterkaitan</h4>
  <p>Standar pada tabel ringkasan model Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan R<sup>2</sup><sub>adj</sub> negatif sebagai persentase variasi negatif.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah dua model dengan R-kuadrat terkoreksi hampir sama memiliki stabilitas koefisien dan kesederhanaan yang berbeda (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip parsimoni (kesederhanaan) saat selisih tipis</li>
    <li>Membandingkan tanda dan SE(b_j) antar kandidat</li>
    <li>Menghindari menambah peubah berkolinearitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila model dengan 2 peubah memiliki R<sup>2</sup><sub>adj</sub> = 0,735 dan model dengan 4 peubah memiliki R<sup>2</sup><sub>adj</sub> = 0,738, prinsip kesederhanaan mendorong memilih model 2 peubah yang lebih mudah ditafsirkan dan lebih murah pengumpulan datanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih model yang lebih ringkas bila tambahan peubah hanya menaikkan R<sup>2</sup><sub>adj</sub> sangat tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus penjualan, bila dua peubah tambahan hanya menaikkan R<sup>2</sup><sub>adj</sub> sebesar 0,003 sementara SE(b<sub>1</sub>) melonjak dua kali lipat, tetap pilih model yang lebih sederhana. Latihan: apa keuntungan operasional model lebih sederhana bila akurasi hampir sama? (Kunci: lebih mudah ditafsirkan, lebih stabil, dan membutuhkan lebih sedikit data baru.)</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip parsimoni dalam pemilihan model.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 dengan masalah kolinearitas Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengejar selisih R<sup>2</sup><sub>adj</sub> 0,001 dengan menambah tiga peubah yang saling berkorelasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Masalah kolinearitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas gejala, pengukuran melalui faktor inflasi ragam (VIF), dampak, dan penanganan masalah multikolinearitas antar peubah penjelas.</p>

  <details>
  <summary><h3>A. Gejala peubah penjelas berkorelasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali empat gejala utama kolinearitas (multikolinearitas) dalam regresi linier berganda (Montgomery et al., 2021, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji F signifikan tetapi banyak uji t parsial gagal tolak</li>
    <li>Galat baku SE(b_j) membengkak besar</li>
    <li>Tanda koefisien berubah drastis saat data atau peubah berubah sedikit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Kolinearitas</em> terjadi ketika dua atau lebih peubah penjelas berkorelasi linier kuat satu sama lain. Akibatnya, matriks <strong>X<sup>T</sup>X</strong> mendekati singular sehingga sulit memisahkan sumbangan masing-masing peubah secara presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waspadai gejala gabungan pada nilai F, nilai t, besarnya SE(b<sub>j</sub>), dan kestabilan tanda koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model harga rumah yang memasukkan luas tanah, luas bangunan, dan jumlah kamar bersamaan: ketiganya berkorelasi kuat sehingga nilai p tiap uji t menjadi besar walaupun R<sup>2</sup> = 0,88. Latihan: apakah kolinearitas membuat taksiran b<sub>j</sub> menjadi bias? (Kunci: tidak, secara teoretis b<sub>j</sub> tetap tak bias tetapi ragamnya menjadi sangat besar dan tidak stabil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Gejala konseptual multikolinearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan anomali yang sebelumnya diamati di Bab 4 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kolinearitas merusak ketakbiasan b<sub>j</sub> atau selalu merusak prediksi di dalam rentang data.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kolinearitas dua penjelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pasangan peubah berkorelasi rendah vs berkorelasi sangat tinggi pada dua penjelas (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan matriks korelasi r_12 = 0,10 vs r_12 = 0,98</li>
    <li>Lihat pembengkakan ragam Var(b_1)</li>
    <li>Interpretasi ketidakpastian geometris bidang datar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua peubah penjelas, ragam penduga koefisien sebanding dengan 1 / (1 - r<sub>12</sub><sup>2</sup>). Saat r<sub>12</sub> mendekati 1, penyebut mendekati nol sehingga ragam dan SE(b<sub>j</sub>) membengkak tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor pembengkakan 1 / (1 - r<sub>12</sub><sup>2</sup>) untuk melihat dampak langsung korelasi antar dua penjelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika r<sub>12</sub> = 0,10, faktor pembengkakan = 1 / (1 - 0,01) = 1,01 (hampir tidak ada dampak). Jika r<sub>12</sub> = 0,95, faktor = 1 / (1 - 0,9025) = 10,26 (ragam naik lebih dari 10 kali, SE naik lebih dari 3,2 kali). Latihan: hitung faktor pembengkakan bila r<sub>12</sub> = 0,90. (Kunci: 1 / (1 - 0,81) = 1 / 0,19 &approx; 5,26.)</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme kuantitatif kolinearitas pada dua penjelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus langsung VIF<sub>j</sub> pada subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek korelasi r<sub>12</sub> &gt; 0,5 lalu mengira itu sudah pasti kolinearitas berat.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa faktor inflasi ragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan Variance Inflation Factor (VIF) serta toleransi untuk setiap peubah penjelas (Kutner et al., 2005, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus VIF_j = 1 / (1 - R_j^2)</li>
    <li>Toleransi = 1 / VIF_j</li>
    <li>Patokan praktis: VIF &gt; 5 perlu dicermati, VIF &gt; 10 indikasi kuat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Faktor inflasi ragam</em> (VIF) untuk peubah X<sub>j</sub> dihitung sebagai VIF<sub>j</sub> = 1 / (1 - R<sub>j</sub><sup>2</sup>), dengan R<sub>j</sub><sup>2</sup> adalah R<sup>2</sup> dari meregresikan X<sub>j</sub> terhadap seluruh peubah penjelas lainnya. Nilai VIF = 1 berarti tidak ada kolinearitas sama sekali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung VIF<sub>j</sub> untuk setiap penjelas; untuk dua penjelas saja, VIF<sub>1</sub> = VIF<sub>2</sub> = 1 / (1 - r<sub>12</sub><sup>2</sup>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model tiga penjelas, jika meregresikan X<sub>1</sub> terhadap X<sub>2</sub> dan X<sub>3</sub> menghasilkan R<sub>1</sub><sup>2</sup> = 0,92, maka VIF<sub>1</sub> = 1 / (1 - 0,92) = 12,5 (di atas ambang 10, kolinearitas kuat). Latihan: jika toleransi sebuah peubah adalah 0,20, berapa nilai VIF-nya? (Kunci: VIF = 1 / 0,20 = 5,0.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran formal kolinearitas dengan VIF.</p>

  <h4>Keterkaitan</h4>
  <p>Menangkap kolinearitas tiga peubah atau lebih yang tidak terlihat dari korelasi pasangan biasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aman hanya karena semua korelasi pasangan kecil (padahal bisa ada kombinasi linier tiga peubah).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan akibat kolinearitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kapan kolinearitas menjadi masalah serius (inferensi koefisien) vs relatif ringan (prediksi dalam rentang) (Draper &amp; Smith, 1998, Bab 16).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya besar untuk tafsiran koefisien individual</li>
    <li>Relatif lebih aman untuk prediksi di dalam kombinasi data latih</li>
    <li>Bahaya besar untuk ekstrapolasi kombinasi X baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tujuan utama hanya memprediksi Y pada kombinasi (x<sub>1</sub>, x<sub>2</sub>) yang masih mengikuti pola korelasi data latih, kolinearitas sedang biasanya tidak banyak merusak prediksi. Namun bila tujuannya menafsirkan efek unik tiap peubah, kolinearitas tinggi adalah hambatan utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan selalu tujuan analisis saat memutuskan apakah VIF tinggi mengharuskan penghapusan peubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X<sub>1</sub> (tinggi) dan X<sub>2</sub> (berat) berkorelasi tinggi namun masih dalam rentang umum manusia, prediksi kalori tetap stabil. Sebaliknya, klaim 'menambah 1 kg tanpa menambah tinggi' menghasilkan taksiran goyah. Latihan: sebutkan tiga opsi praktis menangani kolinearitas tinggi. (Kunci: hapus salah satu peubah redundan, gabungkan menjadi indeks/rasio, atau tambah data yang lebih bervariasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dampak kontekstual dan strategi penanganan kolinearitas dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke seleksi peubah Bab 10; regresi ridge lanjutan di luar buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Panik menghapus peubah penting padahal VIF hanya 2,5.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel VIF dan korelasi antar penjelas bersama status kolinearitas dalam dokumentasi model (Montgomery et al., 2021, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Peubah, R_j^2, Toleransi, VIF, Status</li>
    <li>Menandai nilai VIF &gt; 5 dan VIF &gt; 10</li>
    <li>Mencatat keputusan tindak lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyertakan kolom VIF langsung di tabel ringkasan model membantu pembaca menilai apakah nilai p uji t parsial yang besar disebabkan ketiadaan efek nyata atau karena peubah tumpang tindih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom VIF di samping SE(b<sub>j</sub>) dan nilai p pada setiap tabel regresi berganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: X<sub>1</sub> (luas tanah): VIF = 11,2 [Tinggi] | X<sub>2</sub> (luas bangunan): VIF = 10,8 [Tinggi] | X<sub>3</sub> (umur): VIF = 1,3 [Aman]. Catatan: disarankan memilih salah satu ukuran luas atau memakai rasio. Latihan: jika semua VIF di bawah 2, apa kesimpulan status kolinearitasnya? (Kunci: kolinearitas sangat rendah dan aman bagi inferensi parsial.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi diagnostik kolinearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 17 Tabel ringkasan model.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil regresi berganda tanpa pernah mencatat nilai VIF.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pemilihan peubah bertahap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara memilih kombinasi peubah penjelas yang ringkas dan bermakna melalui seleksi maju, eliminasi mundur, dan prosedur bertahap.</p>

  <details>
  <summary><h3>A. Kriteria masuk dan keluar peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kriteria statistik untuk memasukkan atau mengeluarkan peubah seperti nilai p, F parsial, R-kuadrat terkoreksi, dan AIC/BIC (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambang masuk (alpha_in) dan keluar (alpha_out)</li>
    <li>Perbandingan R^2_adj, AIC, dan BIC secara ringkas</li>
    <li>Aturan alpha_in &lt;= alpha_out agar tidak berputar tanpa akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan peubah bertahap membutuhkan aturan keputusan tegas: kapan sebuah peubah cukup kuat untuk masuk (misal p &lt; 0,05 atau AIC turun) dan kapan sebuah peubah cukup lemah untuk dikeluarkan (misal p &gt; 0,10). Kriteria <em>AIC</em> dan <em>BIC</em> memberi penalti bagi jumlah parameter agar model tidak terlalu rumit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan kriteria masuk/keluar sebelum memulai pencarian peubah; utamakan pula pengetahuan domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada prosedur bertahap klasik, sering dipilih &alpha;<sub>masuk</sub> = 0,05 dan &alpha;<sub>keluar</sub> = 0,10. Bila sebuah peubah hanya punya p = 0,08, ia tidak masuk di awal namun tidak langsung terbuang jika sudah ada di model. Latihan: mengapa &alpha;<sub>masuk</sub> tidak boleh lebih besar daripada &alpha;<sub>keluar</sub>? (Kunci: karena peubah yang baru masuk akan langsung memenuhi syarat keluar sehingga algoritma berputar tanpa henti.)</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan dasar kriteria masuk dan keluar peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan R<sup>2</sup><sub>adj</sub> dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan algoritma otomatis secara buta dan membuang peubah penting secara teori.</p>
  </details>

  <details>
  <summary><h3>B. Contoh seleksi maju</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah demi langkah seleksi maju (forward selection) dari model kosong hingga kondisi berhenti (Kutner et al., 2005, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari model tanpa penjelas (hanya intersep)</li>
    <li>Pilih peubah dengan nilai p terkecil (F terbesar)</li>
    <li>Ulangi hingga tidak ada kandidat melewati ambang masuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Seleksi maju</em> memulai dari model nol, lalu di tiap langkah menguji semua peubah di luar model dan memasukkan satu peubah yang memberi penurunan SSE terbesar (nilai p parsial terkecil) asalkan p &le; &alpha;<sub>masuk</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat p-value, R<sup>2</sup><sub>adj</sub>, dan s pada setiap langkah untuk memudahkan audit.</p>
  <ul>
    <li>Mulai dari model intersep saja.</li>
    <li>Uji semua kandidat yang belum masuk; pilih yang memiliki p parsial terkecil.</li>
    <li>Masukkan jika p &le; &alpha;<sub>masuk</sub>, lalu ulangi hingga berhenti.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga kandidat: X<sub>1</sub>, X<sub>2</sub>, X<sub>3</sub> (&alpha;<sub>masuk</sub> = 0,05). Langkah 1: p(X<sub>1</sub>)=0,002, p(X<sub>2</sub>)=0,015, p(X<sub>3</sub>)=0,22 &rarr; masukkan X<sub>1</sub>. Langkah 2 (bersama X<sub>1</sub>): p(X<sub>2</sub>)=0,031, p(X<sub>3</sub>)=0,41 &rarr; masukkan X<sub>2</sub>. Langkah 3: p(X<sub>3</sub>)=0,38 &gt; 0,05 &rarr; berhenti. Model terpilih: X<sub>1</sub> + X<sub>2</sub>. Latihan: apa kelemahan utama seleksi maju murni? (Kunci: peubah yang sudah masuk tidak pernah dikeluarkan kembali walau menjadi tidak penting setelah peubah lain masuk.)</p>

  <h4>Batas Cakupan</h4>
  <p>Alur lengkap seleksi maju.</p>

  <h4>Keterkaitan</h4>
  <p>Berbeda dari eliminasi mundur yang dimulai dari model penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan X<sub>1</sub> dan X<sub>2</sub> sekaligus di Langkah 1 berdasarkan uji terpisah.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa urutan masuk peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan hasil yang mungkin muncul antara seleksi maju, eliminasi mundur, dan bertahap saat ada kolinearitas (Draper &amp; Smith, 1998, Bab 15).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seleksi maju vs eliminasi mundur dapat memilih himpunan berbeda</li>
    <li>Dampak korelasi antar kandidat terhadap urutan masuk</li>
    <li>Langkah bertahap meninjau ulang peubah lama tiap tahap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila dua peubah penjelas saling berkorelasi kuat, metode seleksi maju dan eliminasi mundur dapat menghasilkan model akhir berbeda. Metode <em>bertahap</em> (<em>stepwise</em>) memperbaiki seleksi maju dengan memeriksa ulang seluruh peubah yang sudah berada di model pada tiap langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil minimal dua metode (misal maju dan mundur) sebelum menetapkan model akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X<sub>1</sub> sangat mirip X<sub>2</sub>, seleksi maju bisa menangkap X<sub>1</sub> lebih dulu lalu menolak X<sub>2</sub>; eliminasi mundur kadang membuang X<sub>1</sub> lebih dulu bila X<sub>2</sub> bekerja baik bersama X<sub>3</sub>. Latihan: langkah tambahan apa yang membedakan metode bertahap dari seleksi maju murni? (Kunci: langkah pemeriksaan untuk mengeluarkan peubah yang sudah masuk bila nilai p-nya kini melewati &alpha;<sub>keluar</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan perilaku tiga metode pemilihan peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 (kolinearitas) dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu metode otomatis selalu menemukan 'model sejati' tunggal.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan model terpilih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan model terpilih beserta peringatan risiko optimisme nilai p pasca seleksi (Weisberg, 2014, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporkan kriteria dan daftar kandidat awal</li>
    <li>Waspadai bias overfitting nilai p terlalu kecil</li>
    <li>Periksa kembali sisaan dan VIF model akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai p pada model akhir hasil seleksi bertahap cenderung tampak terlalu kecil (terlalu optimistis) karena peubahnya dipilih khusus agar cocok pada data contoh tersebut. Oleh sebab itu, selalu laporkan jumlah kandidat awal dan validasi ulang sisaan serta VIF model akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan model hasil seleksi sebagai kandidat yang tetap wajib diuji diagnostiknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kesimpulan: dari 6 kandidat peubah, seleksi bertahap (&alpha;<sub>masuk</sub> = 0,05; &alpha;<sub>keluar</sub> = 0,10) mempertahankan X<sub>1</sub> dan X<sub>2</sub> (R<sup>2</sup><sub>adj</sub> = 0,74; s = 3,1). Nilai p perlu ditafsirkan hati-hati karena berasal dari proses seleksi. Latihan: mengapa validasi pada data baru sangat dianjurkan setelah seleksi peubah? (Kunci: untuk memastikan model tidak sekadar menghafal derau acak pada data latih.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pelaporan jujur hasil pemilihan peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 16 (sumbangan peubah) dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan model hasil seleksi seolah-olah seluruh peubah telah ditetapkan sejak awal sebelum melihat data.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menjalankan satu putaran eliminasi mundur (backward elimination) dari tabel p-value model penuh (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari model penuh berisi semua kandidat</li>
    <li>Buang satu peubah ber-p terbesar (&gt; alpha_keluar)</li>
    <li>Ulangi hingga semua peubah tersisa memenuhi syarat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Eliminasi mundur</em> dimulai dari model yang memuat seluruh kandidat, lalu membuang satu per satu peubah dengan nilai p parsial terbesar selama p &gt; &alpha;<sub>keluar</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksir ulang model setiap kali tepat satu peubah dikeluarkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: model penuh 4 peubah (&alpha;<sub>keluar</sub> = 0,10) memiliki p: X<sub>1</sub>=0,004, X<sub>2</sub>=0,04, X<sub>3</sub>=0,62, X<sub>4</sub>=0,28. Peubah mana yang dikeluarkan pertama kali? (Kunci: hanya X<sub>3</sub> (p = 0,62). Setelah X<sub>3</sub> keluar, model ditaksir ulang dengan X<sub>1</sub>, X<sub>2</sub>, X<sub>4</sub> sebelum memutuskan nasib X<sub>4</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan eliminasi mundur langkah tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan prinsip Bab 5 subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengeluarkan X<sub>3</sub> dan X<sub>4</sub> bersamaan dalam satu langkah.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah peubah kontrol penting secara teori ikut terbuang dan memantau perubahan koefisien peubah utama saat seleksi (Kutner et al., 2005, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa apakah koefisien utama berubah drastis (&gt; 15% - 20%)</li>
    <li>Pertahankan variabel pengendali wajib bila relevan secara teori</li>
    <li>Cek kestabilan tanda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kadang sebuah peubah pengganggu tidak signifikan pada taraf 5%, tetapi ketika dibuang ia menggeser koefisien peubah utama sebesar 30%. Dalam kajian eksplanasi, peubah pengganggu seperti itu tetap layak dipertahankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai b<sub>1</sub> sebelum dan sesudah menghapus satu peubah kandidat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika koefisien utama program pelatihan berubah dari 4,2 menjadi 2,1 begitu masa kerja dihapus, artinya masa kerja penting sebagai pengendali meski p-nya 0,12. Latihan: kapan prinsip teori boleh mengalahkan ambang p = 0,05? (Kunci: ketika peubah tersebut secara substantif merupakan pengendali wajib atau menggeser koefisien utama secara besar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pertimbangan substantif dalam pemilihan model.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah mekanisme mekanis yang merusak makna ilmiah model.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menghapus setiap peubah dengan p = 0,06 tanpa melihat perannya terhadap peubah utama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Regresi tanpa intersep</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan model regresi melalui titik asal (y = beta_1 x_1 + ... + beta_p x_p + epsilon), akibat menghapus intersep, serta syarat ketatnya.</p>

  <details>
  <summary><h3>A. Model lewat titik asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan persamaan regresi tanpa intersep dan membedakan matriks rancangan X tanpa kolom angka 1 (Montgomery et al., 2021, Bab 2 &amp; 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Y_i = beta_1 x_i1 + ... + beta_p x_ip + epsilon_i</li>
    <li>Matriks X berukuran n x p tanpa kolom 1</li>
    <li>Derajat bebas galat df = n - p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>regresi tanpa intersep</em> (regresi melalui titik asal), garis atau bidang dipaksa melewati titik (0, 0, ..., 0). Matriks rancangan <strong>X</strong> hanya berisi p kolom penjelas tanpa kolom konstanta 1, dan derajat bebas galat menjadi df = n - p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan model tanpa intersep hanya bila nilai Y = 0 saat seluruh X = 0 benar-benar pasti secara fisik dan teramati dekat asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kalibrasi instrumen laboratorium di mana konsentrasi zat X = 0 mutlak harus menghasilkan serapan cahaya Y = 0, model tanpa intersep Y = &beta;<sub>1</sub>X + &varepsilon; masuk akal secara teori. Latihan: berapa jumlah parameter dan df<sub>galat</sub> jika model tanpa intersep memiliki p = 2 penjelas dan n = 15? (Kunci: 2 parameter; df<sub>galat</sub> = 15 - 2 = 13.)</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi dan derajat bebas regresi tanpa intersep.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas diskusi model berintersep di Bab 2 dan Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus intersep hanya karena nilai p uji t intersep lebih besar dari 0,05.</p>
  </details>

  <details>
  <summary><h3>B. Contoh taksiran tanpa intersep</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung taksiran kemiringan satu penjelas tanpa intersep b_1 = sum(x_i y_i) / sum(x_i^2) dan membandingkannya dengan model berintersep (Kutner et al., 2005, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus b_1 = sum(xy) / sum(x^2)</li>
    <li>Perbedaan SSE antara model berintersep dan tanpa intersep</li>
    <li>Contoh numerik kecil 4 titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satu penjelas tanpa intersep, persamaan normal menyederhana menjadi b<sub>1</sub> = &Sigma;x<sub>i</sub>y<sub>i</sub> / &Sigma;x<sub>i</sub><sup>2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai pas &ycirc;<sub>i</sub> = b<sub>1</sub>x<sub>i</sub> dan periksa bahwa rata-rata sisaan tidak lagi dijamin nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data: (1, 2,5), (2, 4,5), (3, 7,0), (4, 9,0). &Sigma;xy = 2,5 + 9,0 + 21,0 + 36,0 = 68,5; &Sigma;x<sup>2</sup> = 1 + 4 + 9 + 16 = 30. Maka b<sub>1</sub> = 68,5 / 30 = 2,283. Nilai pas: 2,283; 4,567; 6,850; 9,133. Sisaan: +0,217; -0,067; +0,150; -0,133 (jumlah = +0,167, bukan 0). Latihan: mengapa jumlah sisaan tidak lagi wajib nol? (Kunci: karena kolom konstanta 1 tidak ada di matriks <strong>X</strong>, sehingga persamaan normal &Sigma;e<sub>i</sub> = 0 tidak lagi terbentuk.)</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik dasar regresi tanpa intersep.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat aljabar yang berubah ketika intersep dihapus.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai pemeriksaan &Sigma;e<sub>i</sub> = 0 untuk menguji model tanpa intersep.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa akibat menghapus intersep</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami tiga akibat teknis besar ketika intersep dihapus: rata-rata sisaan tidak nol, R-kuadrat berubah definisi, dan risiko bias kemiringan (Weisberg, 2014, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R^2 tanpa intersep memakai penyebut sum(y_i^2), bukan SST</li>
    <li>R^2 tidak boleh dibandingkan langsung dengan model berintersep</li>
    <li>Bias berat pada kemiringan bila hubungan sebenarnya melengkung atau punya intersep</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak perangkat lunak menghitung R<sup>2</sup> model tanpa intersep dengan rumus 1 - SSE / &Sigma;y<sub>i</sub><sup>2</sup> (berpusat di nol, bukan di y&#772;). Nilai itu hampir selalu jauh lebih tinggi secara semu sehingga tidak sebanding dengan R<sup>2</sup> model berintersep.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa MSE (atau s) dan plot sisaan ketika membandingkan model dengan dan tanpa intersep.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data berat mobil (800 sampai 2000 kg) dan konsumsi bensin, memaksa garis melewati (0, 0) bisa mengubah kemiringan secara drastis karena tidak ada mobil seberat 0 kg dan hubungan di dekat nol tidak relevan. Latihan: angka mana yang tetap adil untuk membandingkan model berintersep dan tanpa intersep? (Kunci: galat baku regresi s atau MSE, bukan R<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan teknis perbandingan R<sup>2</sup> dan bias kemiringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan salah baca keluaran perangkat lunak.</p>

  <h4>Kesalahan umum</h4>
  <p>Gembira melihat R<sup>2</sup> melonjak dari 0,65 ke 0,98 setelah mencentang opsi 'tanpa intersep'.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan syarat pemakaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan daftar syarat ketat sebelum memutuskan memakai model tanpa intersep dalam praktik (Draper &amp; Smith, 1998, Bab 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: alasan teori/fisik kuat bahwa E(Y | X=0) = 0</li>
    <li>Syarat 2: data mencakup pengamatan dekat titik asal</li>
    <li>Syarat 3: plot sisaan tetap acak tanpa bias di ujung bawah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan emasnya adalah tetap mempertahankan intersep kecuali ketiga syarat fisik, cakupan data, dan sisaan semuanya terpenuhi. Membuang intersep karena alasan 'tidak signifikan' sering menimbulkan bias yang lebih merugikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji terlebih dahulu model berintersep dan periksa apakah b<sub>0</sub> dekat nol dan sisaan tidak melengkung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah studi tentang produksi barang tidak pernah mengamati input X di bawah 100 unit, tetap pertahankan intersep sebagai jangkar lokal rentang [100; 500] meskipun secara teori 0 input menghasilkan 0 produk. Latihan: mengapa model berintersep sering tetap dipakai meski X = 0 secara teori menghasilkan Y = 0? (Kunci: karena hubungan di dekat rentang pengamatan belum tentu membentuk garis lurus yang sama hingga ke titik nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat substantif dan statistik penggunaan model tanpa intersep.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian teori Bab 1 sampai Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus intersep hanya untuk menghemat satu derajat bebas pada contoh besar.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah koefisien kemiringan berubah drastis saat intersep dihapus sebagai uji kewajaran spesifikasi (Montgomery et al., 2021, Bab 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan b_j model berintersep vs tanpa intersep</li>
    <li>Periksa tanda dan pola sisaan di X terkecil</li>
    <li>Kembalikan intersep bila sisaan bertanda seragam di tepi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika menghapus intersep menyebabkan kemiringan bergeser tajam atau membuat semua sisaan di sisi X kecil bertanda sama (misal semua negatif), model tanpa intersep tidak tepat untuk rentang data tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai s dan pola sisaan di ujung kiri rentang X sebelum menyetujui penghapusan intersep.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada model biaya listrik terhadap jam operasi, menghapus intersep menaikkan b<sub>1</sub> secara palsu karena mengabaikan biaya abonemen tetap. Plot sisaan langsung menunjukkan sisaan positif di jam rendah. Latihan: komponen biaya apa yang diwakili oleh intersep b<sub>0</sub> pada kasus tagihan listrik? (Kunci: biaya tetap bulanan saat pemakaian jam operasi nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnostik cepat spesifikasi tanpa intersep.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 12 kesalahan umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah memeriksa plot sisaan di ujung X terkecil pada model melalui titik asal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum regresi berganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum tiga kesalahan paling sering terjadi pada regresi linier berganda beserta cara sistematis mencegah dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Menafsirkan koefisien parsial seperti hubungan sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan menafsirkan koefisien parsial tanpa syarat 'peubah lain tetap' atau membandingkan angka mentah beda satuan (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengabaikan klausa ceteris paribus</li>
    <li>Menyimpulkan peubah terpenting dari nilai mutlak |b_j| mentah</li>
    <li>Lupa mengoreksi satuan X_j</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan umum pertama adalah memperlakukan b<sub>j</sub> seperti kemiringan sederhana atau menyimpulkan X<sub>2</sub> lebih penting dari X<sub>1</sub> semata-mata karena |b<sub>2</sub>| &gt; |b<sub>1</sub>| padahal satuannya berbeda jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan selalu klausa 'dengan peubah lain tetap' dan satuan asli tiap koefisien.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model harga rumah: b<sub>1</sub> = 0,008 (juta/cm<sup>2</sup>) dan b<sub>2</sub> = -15 (juta/km). Menyebut jarak jauh lebih penting daripada luas hanya karena 15 &gt; 0,008 adalah keliru karena luas diukur dalam cm<sup>2</sup>. Latihan: cara sederhana apa untuk membandingkan kepentingan relatif kedua peubah secara adil? (Kunci: gunakan perubahan satu simpangan baku X atau koefisien terstandar.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan umum pertama pada regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk kembali ke Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan prioritas kebijakan dari ukuran angka mentah b<sub>j</sub> tanpa memeriksa satuan.</p>
  </details>

  <details>
  <summary><h3>B. Menambah peubah demi R-kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bahaya overfitting akibat menambah banyak peubah penjelas hanya demi menaikkan R-kuadrat biasa (Kutner et al., 2005, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilusi kecocokan tinggi pada data latih</li>
    <li>Kegagalan ramalan pada data baru</li>
    <li>Hilangnya derajat bebas galat n - p - 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena R<sup>2</sup> selalu naik saat peubah ditambah, memasukkan peubah yang tidak relevan secara mekanis menghasilkan model rumit yang menghafal derau acak data latih dan tampil buruk pada data baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan R<sup>2</sup> terkoreksi, galat baku s, dan prinsip parsimoni sebagai rem terhadap penambahan peubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan n = 18 dan p = 12 penjelas, R<sup>2</sup> dapat mencapai 0,92 sementara R<sup>2</sup><sub>adj</sub> anjlok ke 0,72 dan galat ramalan di luar contoh membengkak. Latihan: ukuran sederhana apa yang memberi sinyal dini bahwa jumlah peubah terlalu banyak dibanding contoh? (Kunci: selisih besar antara R<sup>2</sup> dan R<sup>2</sup><sub>adj</sub> atau sisa derajat bebas df<sub>galat</sub> sangat kecil.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan umum kedua terkait overfitting.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk kembali ke Bab 7, Bab 8, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas model berganda hanya dari angka R<sup>2</sup> biasa tertinggi.</p>
  </details>

  <details>
  <summary><h3>C. Mengabaikan kolinearitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan akibat mengabaikan multikolinearitas ketika melaporkan tanda koefisien atau menghapus peubah tidak signifikan (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menafsirkan koefisien berbalik tanda sebagai temuan nyata baru</li>
    <li>Membuang dua peubah berkorelasi secara serentak</li>
    <li>Tidak pernah memeriksa nilai VIF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan kolinearitas membuat analis terkejut oleh koefisien yang tidak masuk akal atau salah membuang prediktor penting padahal keduanya hanya berbagi informasi yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan pemeriksaan matriks korelasi dan tabel VIF sebagai langkah wajib sebelum menafsirkan uji t parsial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua peubah indeks daya beli dan pendapatan per kapita dengan VIF = 18 membuat keduanya tampak tidak signifikan padahal secara bersama sangat kuat menjelaskan penjualan ritel. Latihan: ambang praktis VIF berapa yang mulai perlu dicermati dan ditindaklanjuti? (Kunci: mulai dicermati di atas 5 dan indikasi kuat kolinearitas di atas 10.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan umum ketiga pada regresi berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk kembali ke Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai p uji t parsial tanpa memeriksa VIF.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur perbaikan tiga arah untuk ketiga kesalahan umum regresi berganda (Draper &amp; Smith, 1998, Bab 15).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan tafsir: tulis satuan dan klausa bersyarat</li>
    <li>Perbaikan overfitting: pakai R^2_adj, s, seleksi bertahap, atau validasi</li>
    <li>Perbaikan kolinearitas: buang redundansi, buat rasio/indeks, atau tambah data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar masalah regresi berganda dapat diselesaikan melalui disiplin sederhana: perjelas bahasa tafsiran, terapkan penalti jumlah parameter, dan rapikan peubah penjelas yang tumpang tindih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perbaikan satu langkah pada satu waktu lalu cek kembali R<sup>2</sup><sub>adj</sub>, s, VIF, dan plot sisaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat dua ukuran luas (tanah dan bangunan) menyebabkan VIF = 14, solusinya bisa memasukkan luas tanah (X<sub>1</sub>) dan rasio luas bangunan terhadap tanah (X<sub>2</sub>/X<sub>1</sub>) sehingga korelasinya turun drastis sambil mempertahankan informasi. Latihan: keuntungan membuat rasio dibanding membuang salah satu peubah adalah? (Kunci: informasi dari kedua peubah tetap terjaga tanpa tumpang tindih linier yang parah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan perbaikan terstruktur.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada kajian kasus Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah tiga hal sekaligus sehingga tidak diketahui perbaikan mana yang menyelesaikan masalah.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat perbandingan model awal dan model perbaikan untuk menunjukkan dampak penanganan kesalahan umum (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel banding: p, R^2, R^2_adj, s, VIF maks, Status</li>
    <li>Alasan substantif untuk tiap peubah yang dihapus atau digabung</li>
    <li>Jejak transparansi analisis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyimpan tabel perbandingan sebelum dan sesudah perbaikan membuktikan kepada pembaca bahwa model akhir lebih ringkas, stabil, dan dapat dipertanggungjawabkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua sampai tiga baris model kandidat berdampingan dalam satu tabel kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model Awal (p=4): R<sup>2</sup>=0,81; R<sup>2</sup><sub>adj</sub>=0,76; s=4,2; VIF maks=14,2. Model Akhir (p=2): R<sup>2</sup>=0,79; R<sup>2</sup><sub>adj</sub>=0,77; s=4,1; VIF maks=1,4. Model akhir jelas lebih sehat dan sederhana. Latihan: mengapa R<sup>2</sup> biasa boleh turun tipis dari 0,81 ke 0,79 pada model yang lebih baik? (Kunci: karena penurunan s dan lonjakan stabilitas VIF jauh lebih berharga daripada tambahan 0,02 R<sup>2</sup>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi perbandingan model.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar tabel ringkasan model Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyajikan model akhir tanpa catatan model penuh awal dan alasan penyederhanaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan dua peubah penjelas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan latihan bertingkat regresi dua peubah penjelas: data kecil, data sedang, soal campuran, dan pembahasan cek silang.</p>

  <details>
  <summary><h3>A. Soal data kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai pas, sisaan, derajat bebas, MSE, s, dan menafsirkan koefisien pada contoh kecil dua penjelas (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung y_hat untuk beberapa baris</li>
    <li>Memeriksa sum(e_i) = 0</li>
    <li>Menghitung MSE = SSE / (n - 3) dan s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model dua peubah berintersep (p = 2), selalu gunakan pembagi derajat bebas galat df = n - 2 - 1 = n - 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan perhitungan dari nilai pas ke sisaan, jumlah kuadrat sisaan, lalu MSE dan s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: model &ycirc; = 5 + 2x<sub>1</sub> + 3x<sub>2</sub> untuk n = 6, diketahui SSE = 27. Hitung df<sub>galat</sub>, MSE, s, dan prediksi untuk (x<sub>1</sub>=2, x<sub>2</sub>=4). (Kunci: df = 6 - 3 = 3; MSE = 27/3 = 9; s = 3,0; &ycirc; = 5 + 4 + 12 = 21.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perhitungan dasar dua peubah penjelas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 1 sampai Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai df = n - 2 = 4 pada model dua penjelas.</p>
  </details>

  <details>
  <summary><h3>B. Soal data sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis keluaran ringkasan regresi dua penjelas pada ukuran contoh sedang n = 25 sampai 40 (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca tabel koefisien dan galat baku</li>
    <li>Menghitung uji t parsial dan SK 95%</li>
    <li>Membandingkan R^2 dan R^2_adj</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada data sedang, fokus latihan bergeser dari aritmatika matriks ke pembacaan keluaran perangkat lunak dan ketepatan interpretasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tiga cek cepat: df = n - 3, tanda koefisien wajar, dan bandingkan R<sup>2</sup> vs R<sup>2</sup><sub>adj</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: n = 28, p = 2 (df = 25), b<sub>1</sub> = 3,20 (SE = 0,80), b<sub>2</sub> = -1,10 (SE = 1,00), R<sup>2</sup> = 0,72. Hitung t<sub>1</sub>, t<sub>2</sub>, dan R<sup>2</sup><sub>adj</sub>. (Kunci: t<sub>1</sub> = 4,00 signifikan pada 5%; t<sub>2</sub> = -1,10 tidak signifikan pada 5% (t<sub>0,025;25</sub> = 2,060); R<sup>2</sup><sub>adj</sub> = 1 - (0,28)(27/25) = 0,6976.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pembacaan keluaran model dua penjelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5 dan Bab 8 sekaligus.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap R<sup>2</sup><sub>adj</sub> lebih besar daripada 0,72.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal campuran meliputi cek kolinearitas VIF, eliminasi satu peubah, dan perubahan nilai s (Kutner et al., 2005, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung VIF dari korelasi r_12</li>
    <li>Memprediksi dampak membuang peubah tak signifikan</li>
    <li>Menafsirkan koefisien parsial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan p = 2 penjelas, hubungan VIF<sub>1</sub> = VIF<sub>2</sub> = 1 / (1 - r<sub>12</sub><sup>2</sup>) sangat cepat dihitung tanpa perangkat lunak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan status kolinearitas dari r<sub>12</sub> terlebih dahulu sebelum menilai nilai t parsial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: pada dua penjelas diketahui r<sub>12</sub> = 0,92. Hitung VIF kedua peubah dan nilai status kolinearitasnya. (Kunci: VIF = 1 / (1 - 0,92<sup>2</sup>) = 1 / (1 - 0,8464) = 1 / 0,1536 &approx; 6,51; termasuk kolinearitas sedang-tinggi yang perlu dicermati.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan terpadu dua penjelas dan VIF.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 5, Bab 8, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung 1 / (1 - r<sub>12</sub>) lupa mengkuadratkan r<sub>12</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pembahasan dan metode verifikasi silang antar rumus untuk seluruh soal Bab 13 (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi df, MSE, s, dan R^2_adj</li>
    <li>Verifikasi F = (R^2/p) / ((1 - R^2)/df)</li>
    <li>Menyoroti titik rawan salah hitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal B di atas, statistik F simultan dapat langsung dicek dari R<sup>2</sup> = 0,72, p = 2, df = 25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek ulang R<sup>2</sup><sub>adj</sub> dengan rumus MSE / MST bila SST diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek F soal B: F = (0,72/2) / (0,28/25) = 0,36 / 0,0112 = 32,14 (sangat signifikan). Ini juga sejalan dengan t<sub>1</sub> = 4,00 yang signifikan. Latihan: mengapa R<sup>2</sup><sub>adj</sub> akan naik tipis bila X<sub>2</sub> (t = -1,10) dipertahankan? (Kunci: karena |t<sub>2</sub>| = 1,10 &gt; 1.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dan validasi silang Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi hubungan t, F, dan R<sup>2</sup><sub>adj</sub>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung R<sup>2</sup><sub>adj</sub> memakai (n - 2) alih-alih (n - 3) untuk dua penjelas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menulis model dua penjelas termasuk merancang contoh di mana peubah kedua menjadi pengendali penting (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun persamaan populasi dua penjelas</li>
    <li>Menulis dua kalimat tafsiran bersyarat</li>
    <li>Menyebutkan kombinasi X yang tidak boleh diekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan menulis spesifikasi model yang tepat sama pentingnya dengan keterampilan menghitung angkanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap peubah memiliki satuan jelas dan peran substantif (prediktor utama atau pengendali).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus: konsumsi bahan bakar mobil (Y, liter/100 km) dimodelkan terhadap berat kendaraan (X<sub>1</sub>, ton) dan kapasitas mesin (X<sub>2</sub>, liter). Persamaan: Y = &beta;<sub>0</sub> + &beta;<sub>1</sub>X<sub>1</sub> + &beta;<sub>2</sub>X<sub>2</sub> + &varepsilon;. Latihan: sebutkan kombinasi (X<sub>1</sub>, X<sub>2</sub>) yang termasuk ekstrapolasi tak realistis. (Kunci: misalnya mobil sangat berat 3 ton bermesin 0,6 liter atau mobil ringan 0,7 ton bermesin 6,0 liter.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan perumusan dan batas domain model.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis rumus model populasi tanpa menyertakan suku galat acak &varepsilon;<sub>i</sub>.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah kesimpulan uji t parsial pada soal latihan tetap stabil jika ada kolinearitas atau pencilan (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai kembali signifikansi saat VIF &gt; 5</li>
    <li>Mengingat syarat sisaan untuk validitas p</li>
    <li>Menyusun catatan kehati-hatian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil uji t parsial selalu bersyarat pada dua hal: tidak ada pelanggaran berat asumsi sisaan dan tidak ada kolinearitas ekstrem yang merusak presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan catatan singkat status VIF dan sisaan pada setiap kesimpulan dua penjelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal C (VIF = 6,51), bila b<sub>2</sub> tidak signifikan, jangan langsung menyimpulkan X<sub>2</sub> tak berguna sebelum mencoba model hanya dengan X<sub>2</sub> dan membandingkan R<sup>2</sup><sub>adj</sub> serta s. Latihan: bila X<sub>1</sub> dan X<sub>2</sub> sangat berkorelasi, mana yang lebih terganggu, akurasi prediksi dalam rentang atau tafsiran efek unik tiap peubah? (Kunci: tafsiran efek unik tiap peubah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengingat integrasi diagnostik kolinearitas dan sisaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan uji parsial dan simultan di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selesai begitu nilai t dan R<sup>2</sup> selesai dihitung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan uji parsial dan simultan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah keterampilan melakukan dan membandingkan uji t parsial serta uji F simultan pada berbagai skenario regresi berganda.</p>

  <details>
  <summary><h3>A. Soal uji t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan rangkaian uji t parsial dan selang kepercayaan pada model dengan 3 sampai 4 peubah penjelas (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung t_j = b_j / SE(b_j)</li>
    <li>Menentukan df = n - p - 1</li>
    <li>Menyusun keputusan pada alpha = 0,05</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap koefisien diuji terhadap derajat bebas galat yang sama yaitu n - p - 1, dengan syarat semua peubah lain sudah berada dalam model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai peubah mana yang lolos dan mana yang belum lolos pada taraf nyata yang ditetapkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: model p = 3, n = 24 (df = 20, t<sub>0,025;20</sub> = 2,086). Diberikan b<sub>1</sub>=4,2 (SE=1,4), b<sub>2</sub>=0,8 (SE=0,5), b<sub>3</sub>=-2,6 (SE=0,8). Mana yang signifikan? (Kunci: t<sub>1</sub>=3,00 [tolak H<sub>0</sub>], t<sub>2</sub>=1,60 [gagal tolak H<sub>0</sub>], t<sub>3</sub>=-3,25 [tolak H<sub>0</sub>]. Jadi X<sub>1</sub> dan X<sub>3</sub> signifikan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan terfokus uji t parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai df = n - 2 untuk uji t parsial padahal ada 3 peubah penjelas.</p>
  </details>

  <details>
  <summary><h3>B. Soal uji F</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi tabel ANOVA regresi berganda dan memutuskan uji F simultan pada taraf nyata 5% (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung SSR, SSE, MSR, MSE, dan F</li>
    <li>Membandingkan F terhadap F kritis (p; n - p - 1)</li>
    <li>Menghitung R^2 dan R^2_adj dari tabel yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji F simultan memberi penilaian global sebelum kita menelusuri satu per satu koefisien individual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jumlah JK dan db terlebih dahulu sebelum membagi untuk mendapat MSR dan MSE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: n = 30, p = 4, SST = 900, SSE = 400. Hitung SSR, df<sub>reg</sub>, df<sub>galat</sub>, MSR, MSE, F, dan R<sup>2</sup>. (Kunci: SSR = 500; df<sub>reg</sub> = 4; df<sub>galat</sub> = 25; MSR = 125; MSE = 16; F = 125/16 = 7,8125; R<sup>2</sup> = 500/900 = 0,5556. Karena F = 7,81 &gt; F<sub>0,05;4,25</sub> = 2,76, tolak H<sub>0</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan tabel ANOVA dan uji F simultan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi SSE dengan 29 (n - 1) alih-alih 25 (n - p - 1).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kasus paradoks ketika uji F sangat signifikan tetapi semua uji t parsial tidak signifikan, dan sebaliknya (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario F signifikan tetapi semua t gagal tolak</li>
    <li>Skenario uji F tidak signifikan tetapi satu t kebetulan p = 0,04</li>
    <li>Merumuskan diagnosis dan tindakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai dua skenario paradoks ini menghindarkan analis dari kesalahan interpretasi yang paling kerap muncul di laporan regresi berganda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa VIF pada skenario pertama dan periksa jumlah penjelas p vs ukuran contoh n pada skenario kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: n = 40, p = 3 menghasilkan F = 24,5 (p &lt; 0,001), R<sup>2</sup> = 0,67, tetapi nilai p ketiga uji t adalah 0,18; 0,24; dan 0,31. Apa penyebab paling mungkin dan langkah pertama? (Kunci: kolinearitas kuat antar penjelas; langkah pertama adalah menghitung VIF tiap peubah dan memeriksa matriks korelasi.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan skenario paradoks uji t vs uji F.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5, Bab 6, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus semua tiga peubah dari contoh di atas karena nilai p masing-masing &gt; 0,05.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pembahasan dan kunci cek silang lengkap untuk latihan uji parsial dan simultan (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang F dari R^2 pada soal B</li>
    <li>Penjelasan skenario F tak signifikan dengan satu t = 0,04</li>
    <li>Konsistensi bahasa kesimpulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal B, R<sup>2</sup> = 0,5556 dengan p = 4, df = 25 memberi F = (0,5556/4)/(0,4444/25) = 0,1389/0,01778 = 7,81, tepat cocok dengan tabel ANOVA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biasakan selalu melakukan cek silang F-R<sup>2</sup> pada setiap soal ANOVA berganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skenario kedua (F tidak signifikan, tapi 1 dari 10 uji t punya p = 0,04): peluang menemukan minimal satu hasil positif palsu secara kebetulan pada taraf 5% meningkat tajam saat melakukan 10 uji serentak, sehingga temuan itu tidak kuat. Latihan: berapa R<sup>2</sup><sub>adj</sub> soal B (n=30, p=4, R<sup>2</sup>=0,5556)? (Kunci: 1 - (0,4444)(29/25) = 0,4844.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sistematis Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi pelaporan statistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu t signifikan sudah cukup meski uji F keseluruhan gagal tolak pada model banyak penjelas.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan perlunya mengecek perubahan koefisien dan galat baku saat berpindah dari model penuh ke model hasil penyederhanaan (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan b_j dan SE(b_j) model penuh vs ringkas</li>
    <li>Amati apakah SE(b_j) menyusut saat peubah redundan dibuang</li>
    <li>Verifikasi tidak ada pergeseran tanda tak terduga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika penghapusan satu peubah redundan menyebabkan SE peubah yang tersisa langsung menyusut drastis sementara s tidak memburuk, itu tanda kuat bahwa peubah yang dibuang memang memicu kolinearitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat rasio penurunan SE(b<sub>j</sub>) untuk mendokumentasikan manfaat penyederhanaan model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal A, membuang X<sub>2</sub> (t = 1,60) layak diuji. Setelah dibuang, periksa kembali apakah t<sub>1</sub> dan t<sub>3</sub> tetap kuat serta apakah s dan R<sup>2</sup><sub>adj</sub> membaik atau tetap setara. Latihan: jika membuang X<sub>2</sub> justru membuat s melonjak besar, apa keputusan terbaik? (Kunci: pertahankan kembali X<sub>2</sub> karena ia berkontribusi menurunkan galat model.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan stabilitas koefisien pasca uji parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah menaksir ulang model setelah menghapus satu peubah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita model nilai ujian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan seluruh langkah regresi berganda pada satu soal cerita terpadu: memodelkan nilai ujian mahasiswa dari jam belajar dan kehadiran.</p>

  <details>
  <summary><h3>A. Membaca data nilai ujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak peubah respon, dua peubah penjelas, satuan, dan konteks kasus dari narasi nilai ujian (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Y = nilai ujian akhir (0 sampai 100)</li>
    <li>X_1 = jam belajar mandiri per minggu (jam)</li>
    <li>X_2 = persentase kehadiran kuliah (%) pada n = 23 mahasiswa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus ini mempelajari faktor penentu nilai ujian akhir (Y) pada n = 23 mahasiswa menggunakan jam belajar per minggu (X<sub>1</sub>, rentang 2 sampai 14 jam) dan persentase kehadiran (X<sub>2</sub>, rentang 50% sampai 100%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi batas fisik respon Y (tidak bisa di atas 100 atau di bawah 0) serta derajat bebas df = 23 - 2 - 1 = 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang nilai Y yang masuk akal adalah 0 sampai 100 poin. Setiap prediksi model yang menembus 100 poin menandakan batas model linier atau ekstrapolasi. Latihan: berapa banyak parameter yang ditaksir pada model dua penjelas berintersep ini? (Kunci: 3 parameter, yaitu &beta;<sub>0</sub>, &beta;<sub>1</sub>, dan &beta;<sub>2</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pemahaman konteks dan batas fisik kasus nilai ujian.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 1 pada domain pendidikan.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa skor ujian memiliki batas atas 100 sehingga menerima prediksi 108 tanpa catatan.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun matriks rancangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis bentuk umum matriks rancangan X (23 x 3) dan vektor y (23 x 1) serta tiga baris sampelnya (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom 1 berisi angka 1, kolom 2 jam belajar, kolom 3 kehadiran</li>
    <li>Cek dimensi X^T X (3 x 3) dan b (3 x 1)</li>
    <li>Menjaga kesesuaian urutan baris mahasiswa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks rancangan <strong>X</strong> berukuran 23&times;3 dengan baris ke-i = [1, x<sub>i1</sub>, x<sub>i2</sub>], vektor <strong>y</strong> berukuran 23&times;1, dan vektor parameter <strong>&beta;</strong> = [&beta;<sub>0</sub>, &beta;<sub>1</sub>, &beta;<sub>2</sub>]<sup>T</sup> berukuran 3&times;1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tiga baris pertama secara konkret untuk memverifikasi kesesuaian satuan dan urutan kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal 3 mahasiswa pertama: (x<sub>1</sub>=4, x<sub>2</sub>=70, y=62), (x<sub>1</sub>=10, x<sub>2</sub>=90, y=85), (x<sub>1</sub>=6, x<sub>2</sub>=80, y=71). Baris <strong>X</strong> adalah [1, 4, 70], [1, 10, 90], [1, 6, 80] dan entri awal <strong>y</strong> adalah [62, 85, 71]<sup>T</sup>. Latihan: berapa dimensi hasil perkalian <strong>X<sup>T</sup>X</strong>? (Kunci: 3&times;3.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penyusunan notasi matriks pada kasus nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai persen kehadiran sebagai 0,70 di satu baris dan 70 di baris lain.</p>
  </details>

  <details>
  <summary><h3>C. Menafsirkan koefisien ujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan hasil taksiran b_0, b_1, b_2 serta hasil uji t parsial masing-masing koefisien nilai ujian (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan y_hat = 22,0 + 2,8 x_1 + 0,40 x_2</li>
    <li>Uji t parsial dengan df = 20</li>
    <li>Tafsiran perubahan 10% kehadiran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari analisis diperoleh &ycirc; = 22,0 + 2,8x<sub>1</sub> + 0,40x<sub>2</sub> dengan SE(b<sub>1</sub>) = 0,70 (t<sub>1</sub> = 4,00; p &lt; 0,001) dan SE(b<sub>2</sub>) = 0,16 (t<sub>2</sub> = 2,50; p = 0,021). Nilai t kritis dua arah (df = 20, &alpha; = 0,05) adalah 2,086.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perubahan 10 poin persen untuk X<sub>2</sub> agar tafsiran lebih terasa secara praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tafsiran: dengan kehadiran sama, tiap tambahan 1 jam belajar per minggu berkaitan dengan kenaikan rata-rata nilai 2,8 poin. Dengan jam belajar sama, tiap tambahan 10% kehadiran berkaitan dengan kenaikan rata-rata nilai 4,0 poin (0,40 &times; 10). Latihan: prediksi nilai mahasiswa yang belajar 8 jam/minggu dengan kehadiran 85%. (Kunci: 22,0 + 2,8(8) + 0,40(85) = 22,0 + 22,4 + 34,0 = 78,4 poin.)</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi parsial dan prediksi kasus nilai ujian.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan b<sub>0</sub> = 22,0 sebagai prediksi pasti nilai mahasiswa yang tidak pernah hadir dan tidak pernah belajar (padahal ekstrapolasi jauh).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan daya jelas model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai daya jelas gabungan model nilai ujian melalui uji F, R-kuadrat, R-kuadrat terkoreksi, s, dan VIF (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi R^2 = 0,76 dan R^2_adj = 0,736</li>
    <li>Cek F = (0,76/2)/(0,24/20) = 31,67</li>
    <li>Cek VIF rendah (1,25) dan batas klaim kausal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan R<sup>2</sup> = 0,76, diperoleh R<sup>2</sup><sub>adj</sub> = 1 - (0,24)(22/20) = 0,736 dan F = 31,67 (df = 2; 20; p &lt; 0,001). Korelasi antara X<sub>1</sub> dan X<sub>2</sub> adalah r<sub>12</sub> = 0,45 sehingga VIF = 1/(1 - 0,2025) = 1,25 (sangat aman).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan bahwa sisa 24% variasi nilai berasal dari faktor lain yang belum diukur seperti kemampuan awal dan tingkat kesulitan soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesimpulan: kedua peubah bersama-sama menjelaskan 76% variasi nilai ujian (R<sup>2</sup><sub>adj</sub> = 73,6%), tanpa masalah kolinearitas (VIF = 1,25). Karena data bersifat observasional, ini menunjukkan hubungan kuat, bukan bukti kausal mutlak. Latihan: mengapa menaikkan X<sub>1</sub> ke 30 jam/minggu tidak boleh diprediksi langsung dengan persamaan ini? (Kunci: karena ekstrapolasi jauh di luar rentang 2 sampai 14 jam dan hasil bisa menembus 100.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan menyeluruh kasus nilai ujian.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 6 sampai Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mahasiswa yang tidak belajar sama sekali pasti akan lulus hanya dengan mengandalkan kehadiran 100%.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat seluruh ringkasan kasus nilai ujian beserta batas pemakaian dan saran pengumpulan peubah tambahan (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsip: n, p, persamaan pas, t, F, R^2, R^2_adj, VIF</li>
    <li>Batas rentang X_1 [2; 14] dan X_2 [50; 100]</li>
    <li>Usulan peubah berikut: nilai prasyarat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencatatan ringkas memastikan pengajar atau analis akademik dapat membandingkan model antar semester secara konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lengkapi angka utama dengan rentang validitas X<sub>1</sub> dan X<sub>2</sub> serta catatan status sisaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan arsip: Model Nilai v1.0 | n=23, p=2 | &ycirc;=22,0+2,8x<sub>1</sub>+0,40x<sub>2</sub> | R<sup>2</sup>=0,76; R<sup>2</sup><sub>adj</sub>=0,736 | F<sub>2,20</sub>=31,67 | VIF=1,25 | Rentang sah: x<sub>1</sub> [2;14], x<sub>2</sub> [50;100]. Usulan revisi: pertimbangkan nilai mata kuliah prasyarat. Latihan: apa manfaat mencatat rentang sah kedua peubah sekaligus? (Kunci: mencegah ekstrapolasi pada mahasiswa di luar profil historis kelas.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pengarsipan kajian kasus berganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan menaksir sumbangan peubah di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan persamaan regresi tanpa mencatat rentang data latih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir sumbangan peubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara menilai sumbangan relatif tiap peubah penjelas melalui tambahan R-kuadrat, selisih SSE, dan perbandingan hati-hati koefisien terstandar.</p>

  <details>
  <summary><h3>A. Contoh banding sumbangan peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan sumbangan R-kuadrat (semi-parsial) ketika masing-masing peubah ditambahkan terakhir ke model (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Delta R^2 saat X_1 ditambahkan setelah X_2</li>
    <li>Delta R^2 saat X_2 ditambahkan setelah X_1</li>
    <li>Perbedaan urutan masuk bila X_1 dan X_2 berkorelasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbangan tambahan (<em>incremental contribution</em>) sebuah peubah diukur dari penurunan SSE atau kenaikan R<sup>2</sup> saat peubah itu ditambahkan terakhir ke model yang sudah memuat semua peubah lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan &Delta;R<sup>2</sup> masing-masing peubah terhadap total R<sup>2</sup> model penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model penuh (X<sub>1</sub>+X<sub>2</sub>) memberi R<sup>2</sup> = 0,76; model X<sub>2</sub> saja memberi 0,46; model X<sub>1</sub> saja memberi 0,61. Maka sumbangan tambahan X<sub>1</sub> setelah X<sub>2</sub> = 0,76 - 0,46 = 0,30 (30%), sedangkan sumbangan tambahan X<sub>2</sub> setelah X<sub>1</sub> = 0,76 - 0,61 = 0,15 (15%). Latihan: mengapa 0,30 + 0,15 = 0,45 lebih kecil daripada total R<sup>2</sup> = 0,76? (Kunci: karena sisa 0,31 adalah variasi bersama yang tumpang tindih antara X<sub>1</sub> dan X<sub>2</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran sumbangan tambahan antar peubah penjelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep partisi variasi saat penjelas berkorelasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut jumlah sumbangan tambahan selalu tepat sama dengan R<sup>2</sup> total.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran sumbangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan koefisien regresi terstandar (beta*) untuk membandingkan skala pengaruh secara bebas satuan (Kutner et al., 2005, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus b_j* = b_j * (s_xj / s_y)</li>
    <li>Tafsiran dalam satuan simpangan baku</li>
    <li>Keterbatasan b_j* saat sampel berubah atau ada kolinearitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Koefisien terstandar</em> b<sub>j</sub>* = b<sub>j</sub> &middot; (s<sub>xj</sub> / s<sub>y</sub>) menyatakan seberapa banyak simpangan baku Y berubah ketika X<sub>j</sub> naik 1 simpangan baku, dengan peubah lain tetap. Ukuran ini meniadakan perbedaan satuan antar X<sub>j</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koefisien terstandar hanya untuk membandingkan di dalam dataset yang sama, bukan antar penelitian dengan sebaran berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika s<sub>y</sub> = 10, b<sub>1</sub> = 2,8 (s<sub>x1</sub> = 2,5), dan b<sub>2</sub> = 0,40 (s<sub>x2</sub> = 12,0): maka b<sub>1</sub>* = 2,8 &times; 2,5/10 = 0,70 dan b<sub>2</sub>* = 0,40 &times; 12,0/10 = 0,48. Jadi per 1 simpangan baku, X<sub>1</sub> memberi efek lebih besar. Latihan: bila X<sub>1</sub> diubah satuannya dari jam ke menit, apakah b<sub>1</sub>* berubah? (Kunci: tidak berubah, karena bebas satuan.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan koefisien terstandar untuk perbandingan bebas satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan pada Bab 12 subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung b<sub>1</sub>* dari dua sampel yang memiliki simpangan baku s<sub>x</sub> sangat berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan sumbangan peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan peubah mana yang memberi sumbangan unik terbesar sambil mengakui bagian variasi bersama (Weisberg, 2014, Bab 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan variasi unik vs variasi bersama</li>
    <li>Jangan hanya mengandalkan satu ukuran</li>
    <li>Kaitkan dengan biaya pengumpulan data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menilai pentingnya sebuah peubah sebaiknya mempertimbangkan tiga sudut: (1) sumbangan unik &Delta;R<sup>2</sup>, (2) koefisien terstandar |b<sub>j</sub>*|, dan (3) kemudahan/biaya memperoleh data peubah tersebut di dunia nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan secara jujur bila ada tumpang tindih variasi yang besar antara dua peubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus nilai ujian, jam belajar memiliki sumbangan unik lebih besar (30%) daripada kehadiran (15%), namun variasi bersama sebesar 31% menunjukkan mahasiswa yang rajin hadir juga cenderung belajar lebih lama. Latihan: jika biaya mengukur X<sub>3</sub> sangat mahal namun &Delta;R<sup>2</sup> hanya 0,01, apakah layak dipertahankan? (Kunci: biasanya tidak layak untuk efisiensi operasional.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan praktis peringkat sumbangan peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pengambilan keputusan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu peubah pasti penyebab utama hanya karena &Delta;R<sup>2</sup>-nya terbesar.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat tabel sumbangan peubah yang menyandingkan b_j, b_j*, Delta R^2, dan biaya/kemudahan ukur (Draper &amp; Smith, 1998, Bab 15).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Peubah, b_j, b_j*, Delta R^2, t_j, p</li>
    <li>Menuliskan R^2 penuh dan bagian tumpang tindih</li>
    <li>Catatan praktis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyandingkan keempat indikator dalam satu tabel membuat perbandingan antar peubah transparan bagi pembaca teknis maupun manajerial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan baris jumlah &Delta;R<sup>2</sup> tidak melebihi R<sup>2</sup> penuh (bila tidak ada penekanan khusus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: X<sub>1</sub> (b=2,8 | b*=0,70 | &Delta;R<sup>2</sup>=0,30 | t=4,00) | X<sub>2</sub> (b=0,40 | b*=0,48 | &Delta;R<sup>2</sup>=0,15 | t=2,50) | R<sup>2</sup> penuh = 0,76 (tumpang tindih = 0,31). Latihan: jika dua peubah benar-benar tidak berkorelasi (r<sub>12</sub> = 0), berapa nilai bagian tumpang tindih? (Kunci: tepat nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Format pencatatan peringkat sumbangan peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel ringkasan model Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya |b<sub>j</sub>| mentah tanpa satuan atau sumbangan tambahan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun model berganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih menghitung sumbangan tambahan Delta R^2 dan koefisien terstandar dari satu set ringkasan data dua penjelas (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung Delta R^2 masing-masing peubah</li>
    <li>Hitung b_1* dan b_2*</li>
    <li>Tentukan peubah dengan sumbangan unik lebih besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memadukan rumus R<sup>2</sup> bersarang dan pembakuan simpangan baku dalam satu perhitungan ringkas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satuan sebelum membagi s<sub>xj</sub> dengan s<sub>y</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: model penuh R<sup>2</sup> = 0,80; X<sub>1</sub> saja 0,55; X<sub>2</sub> saja 0,45. Diketahui s<sub>y</sub>=20, s<sub>x1</sub>=5, s<sub>x2</sub>=4, b<sub>1</sub>=2,0, b<sub>2</sub>=3,0. Hitung &Delta;R<sup>2</sup> dan b* tiap peubah. (Kunci: &Delta;R<sup>2</sup> X<sub>1</sub> = 0,35; &Delta;R<sup>2</sup> X<sub>2</sub> = 0,25. b<sub>1</sub>* = 2,0&times;5/20 = 0,50; b<sub>2</sub>* = 3,0&times;4/20 = 0,60. X<sub>1</sub> unggul pada &Delta;R<sup>2</sup>, sedangkan X<sub>2</sub> sedikit unggul pada b*.)</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan numerik perbandingan sumbangan peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa dua ukuran sumbangan bisa berbeda peringkat tipis saat data berkorelasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira b<sub>j</sub>* selalu menghasilkan urutan yang sama persis dengan &Delta;R<sup>2</sup> pada setiap data.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah kolinearitas tinggi membuat nilai sumbangan unik Delta R^2 tampak kecil meski total R^2 besar (Kutner et al., 2005, Bab 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbangan unik mengecil saat tumpang tindih membesar</li>
    <li>Membandingkan model dengan dan tanpa pasangan peubah</li>
    <li>Menandai kebutuhan pemeriksaan VIF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat dua peubah sangat berkorelasi (misal r = 0,97), keduanya bisa sama-sama mencatat &Delta;R<sup>2</sup> kecil (misal 0,02) padahal bersama-sama menghasilkan R<sup>2</sup> = 0,85. Ini bukan berarti keduanya tidak penting, melainkan informasi keduanya saling menggantikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan &Delta;R<sup>2</sup> selalu bersamaan dengan VIF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada r<sub>12</sub> = 0,97, variasi bersama bisa mencapai 0,81 sementara sumbangan unik masing-masing hanya 0,02. Latihan: mengapa salah bila kedua peubah itu langsung dianggap tidak berguna? (Kunci: karena jika keduanya dibuang sekaligus, R<sup>2</sup> langsung jatuh dari 0,85 mendekati nol.)</p>

  <h4>Batas Cakupan</h4>
  <p>Kewaspadaan terhadap sumbangan unik di bawah kolinearitas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman Bab 9 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu peubah tidak berpengaruh hanya karena &Delta;R<sup>2</sup>-nya kecil saat berpasangan dengan kembarannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel ringkasan model</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh hasil regresi berganda (koefisien, galat baku, t, p, SK, VIF, ANOVA, R-kuadrat, dan diagnostik) dalam satu tabel ringkasan siap pakai.</p>

  <details>
  <summary><h3>A. Kolom peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan daftar baris dan kolom identitas peubah pada tabel ringkasan model berganda (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris: Intersep, setiap penjelas X_1 sampai X_p</li>
    <li>Kolom identitas: Nama peubah, Simbol, Satuan, Rentang data</li>
    <li>Baris catatan kaki: n, p, df_galat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyertakan kolom satuan dan rentang data langsung di sebelah nama peubah mencegah pembaca salah menafsirkan skala atau melakukan ekstrapolasi di luar batas data latih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris penjelas berurutan secara logis (prediktor utama terlebih dahulu, lalu pengendali).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris identitas: Luas bangunan (X<sub>1</sub> | m<sup>2</sup> | [45; 220]) | Jarak pusat kota (X<sub>2</sub> | km | [1; 18]) | Umur bangunan (X<sub>3</sub> | tahun | [0; 35]). Latihan: mengapa menyertakan rentang data pada tabel ringkasan model sangat membantu pengguna? (Kunci: agar pengguna langsung mengetahui wilayah interpolasi yang sah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Desain kolom identitas peubah pada tabel ringkasan.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum kebutuhan pelaporan dari Bab 1 sampai Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis kode X1, X2, X3 tanpa nama, satuan, atau rentang nilai.</p>
  </details>

  <details>
  <summary><h3>B. Kolom koefisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kolom angka statistik wajib di sebelah setiap baris peubah pada tabel ringkasan model (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: b_j, SE(b_j), t_j, nilai p, SK 95%, VIF</li>
    <li>Baris footer: F, df, p-F, R^2, R^2_adj, s</li>
    <li>Status pemeriksaan sisaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gabungan enam kolom statistik per peubah plus satu baris footer kecocokan global memberikan gambaran lengkap tanpa harus membuka berkas keluaran mentah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda titik koma pada selang kepercayaan dan pembulatan konsisten 2 sampai 3 angka signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Header standar: Peubah (Satuan) | b<sub>j</sub> | SE | t | p | SK 95% [L; U] | VIF. Catatan kaki: F<sub>p, n-p-1</sub>, p, R<sup>2</sup>, R<sup>2</sup><sub>adj</sub>, s, dan status sisaan. Latihan: kolom mana yang tidak memiliki nilai VIF bermakna? (Kunci: baris Intersep.)</p>

  <h4>Batas Cakupan</h4>
  <p>Standar kolom statistik tabel ringkasan model.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan audit cepat di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan SE, SK 95%, atau VIF dan hanya mencetak b<sub>j</sub> serta tanda bintang signifikansi.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi satu contoh tabel ringkasan model lengkap untuk kasus tiga peubah penjualan ritel (Weisberg, 2014, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian 3 peubah + intersep</li>
    <li>Footer lengkap ANOVA dan R^2</li>
    <li>Ringkasan status sisaan dan VIF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh terisi memberi templat konkret yang dapat langsung digunakan ulang dalam laporan tugas akhir, riset, maupun proyek bisnis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh angka pada tabel saling konsisten (t = b / SE dan SK simetris di sekitar b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (n=32, p=3, df=28): Intersep 10,0 (SE 3,0) | Iklan 2,40 (SE 0,60; t=4,00; p&lt;0,001; SK [1,17; 3,63]; VIF=1,4) | Diskon 1,50 (SE 0,50; t=3,00; p=0,006; SK [0,48; 2,52]; VIF=1,6) | Tenaga 3,10 (SE 1,00; t=3,10; p=0,004; SK [1,05; 5,15]; VIF=1,3). Footer: R<sup>2</sup>=0,78; R<sup>2</sup><sub>adj</sub>=0,756; F<sub>3,28</sub>=33,1; s=4,2. Latihan: cek apakah t<sub>iklan</sub> = 4,00 tepat sama dengan b/SE. (Kunci: ya, 2,40 / 0,60 = 4,00.)</p>

  <h4>Batas Cakupan</h4>
  <p>Templat pengisian lengkap tabel ringkasan model.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi angka t yang tidak cocok dengan rasio b / SE akibat salah salin baris.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi silang seluruh kolom tabel ringkasan model sebelum disertakan dalam laporan akhir (Draper &amp; Smith, 1998, Bab 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek t_j = b_j / SE(b_j)</li>
    <li>Cek b_j tepat di tengah SK 95%</li>
    <li>Cek F = (R^2/p) / ((1 - R^2)/df_galat)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pemeriksaan hitung cepat tersebut dapat menangkap sebagian besar kesalahan salin tempel antar perangkat lunak dan dokumen laporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa pula kesesuaian tanda antara b<sub>j</sub>, t<sub>j</sub>, dan batas SK 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh C di atas: cek F = (0,78/3) / (0,22/28) = 0,26 / 0,007857 = 33,09 &approx; 33,1 (cocok). Cek R<sup>2</sup><sub>adj</sub> = 1 - (0,22)(31/28) = 0,7564 (cocok). Latihan: jika p = 0,004 sementara SK 95% tertulis [-1,0; 5,2], kesalahan apa yang terjadi? (Kunci: SK memuat 0 tidak mungkin sejalan dengan p &lt; 0,05 dua arah; ada salah salin angka.)</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur audit konsistensi tabel ringkasan model.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi laporan akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerbitkan tabel ringkasan tanpa pernah mengecek konsistensi dualitas SK dan nilai p.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa koefisien parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyertakan satu catatan ringkas tentang kestabilan koefisien parsial, kolinearitas, dan asumsi sisaan di bawah tabel (Montgomery et al., 2021, Bab 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status VIF maksimum</li>
    <li>Status plot sisaan (linearitas, ragam, Q-Q)</li>
    <li>Status analisis sensitivitas bila ada titik berpengaruh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu paragraf pendek tepat di bawah tabel sudah cukup memberi jaminan penuh bahwa angka di dalam tabel telah melewati pemeriksaan diagnostik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan temuan maksimum VIF, nilai sisaan terstandar terbesar, dan ada tidaknya pola grafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh catatan: 'Seluruh VIF &le; 1,6 (kolinearitas rendah). Plot sisaan terhadap nilai pas acak dan merata; Q-Q plot mendekati lurus; |e/s| maks = 2,1. Tidak ditemukan titik berpengaruh ekstrem.' Latihan: mengapa catatan tiga kalimat ini sangat menaikkan kepercayaan pembaca? (Kunci: karena membuktikan bahwa seluruh syarat keabsahan inferensi telah diperiksa.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penutupan standar tabel ringkasan model.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk kajian kasus penutup Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan tabel penuh angka tanpa satu kalimat pun tentang status diagnostik sisaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus model penjualan tiga peubah</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memandu kajian kasus utuh model regresi linier berganda penjualan dengan tiga peubah penjelas hingga laporan rekomendasi akhir.</p>

  <details>
  <summary><h3>A. Membaca data penjualan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca konteks bisnis, satuan, rentang data, dan tujuan keputusan pada studi kasus penjualan tiga peubah (Montgomery et al., 2021, Bab 3).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n = 34 gerai ritel</li>
    <li>Y = penjualan bulanan (juta rupiah)</li>
    <li>X_1 = biaya iklan (juta), X_2 = jumlah staf (orang), X_3 = luas gerai (m^2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus penutup menganalisis n = 34 gerai ritel serupa. Peubah respon Y adalah penjualan bulanan (juta rupiah) dengan kandidat X<sub>1</sub> = biaya iklan (rentang 2 sampai 12 juta), X<sub>2</sub> = jumlah staf (rentang 4 sampai 15 orang), dan X<sub>3</sub> = luas gerai (rentang 60 sampai 240 m<sup>2</sup>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat derajat bebas galat model penuh df = 34 - 3 - 1 = 30 dan periksa potensi kolinearitas antara jumlah staf dan luas gerai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gerai yang lebih luas biasanya juga mempekerjakan lebih banyak staf, sehingga kolinearitas antara X<sub>2</sub> dan X<sub>3</sub> wajar untuk diperiksa sejak awal. Latihan: mengapa penting memastikan seluruh 34 gerai berada dalam kategori produk serupa? (Kunci: agar variasi penjualan tidak tercampur oleh perbedaan jenis bisnis gerai.)</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap pemahaman data kasus penjualan tiga peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Buku 21 Bab 1 sampai Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur gerai kecil dan hypermarket besar dalam satu model linier sederhana tanpa indikator kategori.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun model tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis model populasi dan notasi matriks rancangan serta mengevaluasi hasil taksiran model penuh tiga peubah (Kutner et al., 2005, Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model Y = beta_0 + beta_1 X_1 + beta_2 X_2 + beta_3 X_3 + epsilon</li>
    <li>Matriks X berukuran 34 x 4</li>
    <li>Evaluasi b_j, SE, t, p, dan VIF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran model penuh (df = 30, t<sub>0,025;30</sub> = 2,042): &ycirc; = 18,0 + 3,20x<sub>1</sub> + 2,50x<sub>2</sub> + 0,12x<sub>3</sub>. Nilai SE masing-masing: SE(b<sub>1</sub>)=0,64 (t=5,00; p&lt;0,001; VIF=1,2), SE(b<sub>2</sub>)=1,00 (t=2,50; p=0,018; VIF=2,9), SE(b<sub>3</sub>)=0,08 (t=1,50; p=0,144; VIF=2,8). Nilai R<sup>2</sup> = 0,810; R<sup>2</sup><sub>adj</sub> = 0,791; s = 6,4 juta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun hasil ke dalam tabel ringkasan model format Bab 17 dan cek konsistensi F dari R<sup>2</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek F simultan = (0,810/3) / (0,190/30) = 0,270 / 0,006333 = 42,63 (p &lt; 0,001). Model keseluruhan sangat signifikan dan seluruh VIF di bawah 3,0. Latihan: mengapa X<sub>3</sub> (luas gerai) gagal signifikan (p = 0,144) pada model penuh? (Kunci: kemungkinan besar karena variasi luas sebagian sudah diwakili oleh jumlah staf X<sub>2</sub>.)</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi model penuh tiga peubah penjualan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2, Bab 5, Bab 6, Bab 8, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan luas gerai sama sekali tidak berkaitan dengan penjualan tanpa memeriksa hubungannya bersama jumlah staf.</p>
  </details>

  <details>
  <summary><h3>C. Menganalisis penjualan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan model penuh tiga peubah dengan kandidat model ringkas dua peubah serta memeriksa sisaan (Weisberg, 2014, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi eliminasi X_3 (p = 0,144)</li>
    <li>Bandingkan R^2, R^2_adj, s, dan VIF kedua model</li>
    <li>Verifikasi plot sisaan dan prediksi satu gerai baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah mengeluarkan X<sub>3</sub>, model dua peubah (df = 31) menghasilkan: &ycirc; = 22,5 + 3,25x<sub>1</sub> + 3,40x<sub>2</sub>, R<sup>2</sup> = 0,796, R<sup>2</sup><sub>adj</sub> = 0,783, s = 6,5 juta, VIF = 1,18. Selisih R<sup>2</sup><sub>adj</sub> hanya 0,008 (0,791 vs 0,783) dan s hanya berbeda 0,1 juta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pertukaran antara ketepatan tipis (+0,008 R<sup>2</sup><sub>adj</sub>) dan kesederhanaan model 2 peubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koefisien b<sub>1</sub> (iklan) hampir tidak berubah (3,20 menjadi 3,25), menandakan kestabilan tinggi. Koefisien b<sub>2</sub> (staf) naik dari 2,50 menjadi 3,40 karena kini juga menyerap sebagian efek ukuran gerai. Latihan: prediksi penjualan gerai baru dengan iklan Rp6 juta dan 8 staf menurut model 2 peubah. (Kunci: 22,5 + 3,25(6) + 3,40(8) = 22,5 + 19,5 + 27,2 = 69,2 juta rupiah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis perbandingan model dan pemeriksaan stabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10 (seleksi peubah) dan Bab 16 (sumbangan peubah).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memilih model tanpa membandingkan pergeseran koefisien b<sub>2</sub> dan nilai s.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan model penjualan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dan menyimpulkan model akhir penjualan berdasarkan prinsip parsimoni, ketepatan, dan kewajaran operasional (Draper &amp; Smith, 1998, Bab 15).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan model ringkas 2 peubah vs 3 peubah disertai alasan</li>
    <li>Tafsiran parsial dengan satuan juta rupiah</li>
    <li>Batas rentang interpolasi dan kehati-hatian kausal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tujuan operasional adalah perencanaan bulanan gerai eksisting (di mana luas gerai jarang berubah), model dua peubah (biaya iklan dan jumlah staf) lebih praktis, lebih ringkas, dan memiliki VIF sangat rendah (1,18), dengan kehilangan daya jelas sangat kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan secara eksplisit bahwa dalam model 2 peubah, koefisien jumlah staf ikut mewakili kapasitas fisik gerai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesimpulan: setiap tambahan Rp1 juta iklan berkaitan dengan kenaikan rata-rata penjualan Rp3,25 juta (dengan jumlah staf tetap), sedangkan tiap tambahan 1 staf (bersama skala gerai terkait) berkaitan dengan Rp3,40 juta. Model berlaku pada rentang iklan 2 sampai 12 juta dan staf 4 sampai 15 orang. Latihan: kapan model tiga peubah tetap lebih baik dilaporkan? (Kunci: saat ingin merencanakan pembangunan gerai baru di mana keputusan luas gerai dan jumlah staf ditentukan terpisah.)</p>

  <h4>Batas Cakupan</h4>
  <p>Pengambilan keputusan model akhir yang kontekstual.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan evaluasi statistik dan kebutuhan bisnis nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hanya ada satu jawaban benar mutlak tanpa mempertimbangkan tujuan pemakaian model.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun laporan eksekutif lengkap satu halaman beserta lampiran tabel model dan jembatan ke topik lanjutan Buku 29 (Montgomery et al., 2021, Bab 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan eksekutif keputusan utama</li>
    <li>Tabel ringkasan model (2 dan 3 peubah) + status sisaan</li>
    <li>Keterbatasan dan transisi ke model lanjutan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan penutup memuat empat blok ringkas: (1) tujuan dan ruang lingkup 34 gerai, (2) perbandingan model 3 peubah vs 2 peubah, (3) bukti diagnostik sisaan dan VIF, dan (4) rekomendasi alokasi iklan/staf beserta batas rentang interpolasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup laporan dengan catatan bahwa untuk respon biner (misal gerai mencapai target ya/tidak) atau data cacah (jumlah transaksi), gunakan model linier terumumkan pada Buku 29.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Struktur akhir: Ringkasan Eksekutif | Tabel Perbandingan Model | Bukti Diagnostik (VIF &le; 2,9; sisaan acak; Q-Q normal; |e/s| maks 2,2) | Rekomendasi &amp; Batasan | Catatan Tindak Lanjut (eksperimen A/B iklan untuk menguji kausalitas). Latihan: mengapa saran uji A/B iklan bernilai tambah di akhir laporan? (Kunci: karena regresi data observasional hanya membuktikan asosiasi, bukan sebab-akibat pasti.)</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup lengkap kajian kasus dan seluruh Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian regresi linier (Buku 19 sampai 21) dan mengantar ke model lanjutan (Buku 29).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan penjualan tanpa menyebut batasan observasional dan rentang data sah.</p>
  </details>

</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Draper, N. R., &amp; Smith, H. (1998). <em>Applied Regression Analysis</em> (ed. ke-3). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-ca/Applied+Regression+Analysis,+3rd+Edition-p-9780471170822">https://www.wiley.com/en-ca/Applied+Regression+Analysis,+3rd+Edition-p-9780471170822</a></li>
  <li>Kutner, M. H., Nachtsheim, C. J., Neter, J., &amp; Li, W. (2005). <em>Applied Linear Statistical Models</em> (ed. ke-5). McGraw-Hill/Irwin. <a href="https://books.google.com/books/about/Applied_Linear_Statistical_Models.html?hl=id&amp;id=0xqCAAAACAAJ">https://books.google.com/books/about/Applied_Linear_Statistical_Models.html?hl=id&amp;id=0xqCAAAACAAJ</a></li>
  <li>Montgomery, D. C., Peck, E. A., &amp; Vining, G. G. (2021). <em>Introduction to Linear Regression Analysis</em> (ed. ke-6). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-jp/Introduction+to+Linear+Regression+Analysis%2C+6th+Edition-p-9781119578727">https://www.wiley.com/en-jp/Introduction+to+Linear+Regression+Analysis%2C+6th+Edition-p-9781119578727</a></li>
  <li>Wackerly, D. D., Mendenhall, W., &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (ed. ke-7). Cengage Learning. <a href="https://www.cengage.com/c/mathematical-statistics-with-applications-7e-wackerly-mendenhall-scheaffer/9780495110811">https://www.cengage.com/c/mathematical-statistics-with-applications-7e-wackerly-mendenhall-scheaffer/9780495110811</a></li>
  <li>Weisberg, S. (2014). <em>Applied Linear Regression</em> (ed. ke-4). John Wiley &amp; Sons. <a href="https://www.wiley.com/en-us/shop/general-introductory-statistics/applied-linear-regression-4th-edition-p-9781118386088">https://www.wiley.com/en-us/shop/general-introductory-statistics/applied-linear-regression-4th-edition-p-9781118386088</a></li>
</ul>
</details>
