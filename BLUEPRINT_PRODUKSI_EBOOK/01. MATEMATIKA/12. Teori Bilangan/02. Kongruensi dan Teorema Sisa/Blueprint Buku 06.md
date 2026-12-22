<h1>Kongruensi: Sifat, Sistem Residu, dan Ciri Habis-Bagi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 02. Kongruensi dan Teorema Sisa | Berkas: Blueprint Buku 06.md | Level: SMA Olimpiade / Sarjana Awal | Struktur: 18 Bab, 92 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan penguasaan menyeluruh atas bahasa kongruensi modulo m, pembuktian sifat-sifat aljabar dan aturan pencoretan bersyarat, struktur kelas residu, sistem residu lengkap (SRL) dan tereduksi (SRT), teknik aritmetika modulo dan pangkat cepat, penurunan serta penerapan seluruh ciri habis-bagi klasik (2, 3, 4, 5, 7, 8, 9, 11, 13, 25, 37, 99, 101, 125, hingga basis bukan sepuluh), serta analisis pola angka terakhir suatu pangkat.</p>

<p><strong>Batas Cakupan:</strong> Kongruensi dasar, sifat aljabar, sistem residu lengkap dan tereduksi, aritmetika modulo, dan ciri habis-bagi beserta kajian kasus pola digit akhir pangkat. Penyelesaian umum persamaan kongruensi linier dibahas pada Buku 07, sistem kongruensi simultan / Teorema Sisa Cina pada Buku 08, dan teorema Fermat/Euler penuh pada Rumpun 03.</p>

<h2>Daftar Bab Buku 06</h2>

<details>
<summary><h2>Bab 1: Gagasan kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan relasi kongruensi modulo m sebagai bahasa efisien untuk membandingkan sisa pembagian bilangan bulat.</p>
  <details>
  <summary><h3>A. Definisi kongruensi modulo m dan makna sisa sama</h3></summary>
  <p><strong>Catatan:</strong> Memaknai pernyataan a ≡ b (mod m) melalui keterbagian selisih a − b oleh m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah dua bilangan bulat kongruen modulo bilangan bulat positif m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi resmi m | (a − b)</li>
    <li>Arti modulus m ≥ 1</li>
    <li>Contoh positif dan negatif beserta bilangan negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ ℤ dan m ∈ ℤ⁺, ditulis a ≡ b (mod m) jika dan hanya jika m membagi (a − b) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih a − b. 2. Periksa apakah m membagi habis a − b. 3. Bila ya, nyatakan kongruen; bila tidak, tulis a ≢ b (mod m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena 47 − 12 = 35 = 7·5, maka 47 ≡ 12 (mod 7). Sebaliknya −3 ≡ 11 (mod 7) karena −3 − 11 = −14 habis dibagi 7. Latihan: uji apakah 83 ≡ 29 (mod 9) dan −15 ≡ 10 (mod 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini belum membahas penyelesaian persamaan kongruensi (lihat Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep keterbagian dari Rumpun 01 ke relasi modulo di seluruh Buku 06 (Burton, 2011; Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan negatif tidak boleh muncul di dalam relasi kongruensi.</p>
  </details>
  <details>
  <summary><h3>B. Kongruensi sebagai relasi ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat refleksif, simetris, dan transitif sehingga ℤ terpartisi rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketiga sifat relasi ekuivalensi kongruensi modulo m secara formal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksif: a ≡ a (mod m)</li>
    <li>Simetris: a ≡ b ⇒ b ≡ a (mod m)</li>
    <li>Transitif: a ≡ b dan b ≡ c ⇒ a ≡ c (mod m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi ≡ (mod m) adalah relasi ekuivalensi pada ℤ yang membagi himpunan bilangan bulat menjadi m kelas saling lepas (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis m | (a − a) = 0 untuk refleksif. 2. Gunakan m | −(a − b) untuk simetris. 3. Jumlahkan m | (a − b) dan m | (b − c) untuk transitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x ≡ 14 (mod 6) dan 14 ≡ 2 (mod 6), sifat transitif langsung menjamin x ≡ 2 (mod 6). Latihan: buktikan secara singkat bahwa kongruensi modulo 1 selalu benar untuk semua pasangan bilangan bulat.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep partisi abstrak tingkat lanjut diserahkan ke Aljabar Abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pendefinisian kelas residu pada Bab 3 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan transitivitas untuk dua relasi yang memiliki modulus berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan kongruensi dengan algoritma pembagian Euclid</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kongruen modulo m setara dengan memiliki sisa pembagian r ∈ {0, 1, ..., m−1} yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi bilangan bulat sebarang ke residu terkecil tak negatifnya modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk unik a = qm + r dengan 0 ≤ r &lt; m</li>
    <li>Sisa negatif pada kalkulator vs residu kanonik</li>
    <li>Notasi a mod m sebagai operasi sisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Algoritma Pembagian, a ≡ b (mod m) jika dan hanya jika a dan b memiliki sisa r yang sama saat dibagi m (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi a dengan m untuk mendapat hasil bagi q dan sisa r dengan 0 ≤ r &lt; m. 2. Lakukan hal sama pada b. 3. Bandingkan kedua sisa r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = −25 dan m = 7, tulis −25 = (−4)·7 + 3 sehingga sisa kanoniknya adalah 3 (bukan −4). Latihan: tentukan residu terkecil tak negatif dari −100 mod 11 dan 137 mod 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk modulus bilangan bulat positif m.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari teori pembagian menuju aritmetika cepat Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sisa pembagian sebagai bilangan negatif padahal definisi kanonik menuntut 0 ≤ r &lt; m.</p>
  </details>
  <details>
  <summary><h3>D. Analogi jam, kalender, dan siklus harian</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi visual bahwa kongruensi memodelkan perputaran melingkar berperiode m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan masalah jadwal berulang (jam 12, jam 24, hari ke-7) ke dalam notasi kongruensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jam dinding sebagai aritmetika modulo 12</li>
    <li>Hari dalam seminggu sebagai modulo 7</li>
    <li>Pencarian hari jatuh tempo setelah n hari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus berperiode m memetakan waktu t ke posisi t mod m pada lingkaran {0, 1, ..., m−1} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan panjang siklus m. 2. Beri indeks 0..m−1 pada tiap posisi. 3. Tambahkan selang t lalu reduksi modulo m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila sekarang pukul 09.00, 100 jam lagi jatuh pada 9 + 100 = 109 ≡ 13 (mod 24), yakni pukul 13.00. Latihan: jika hari ini Selasa, hari apakah 500 hari dari sekarang?</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah tahun kabisat kompleks hanya disebut singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi soal cerita Bab 15 dan Bab 17 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulo 12 ketika soal menuntut pembedaan pagi dan malam (modulo 24).</p>
  </details>
  <details>
  <summary><h3>E. Notasi kongruensi versus kesamaan biasa</h3></summary>
  <p><strong>Catatan:</strong> Melatih kehati-hatian membedakan tanda '=' (identik di ℤ) dari '≡ (mod m)' (setara sisa).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesalahan mencampurkan kesamaan aljabar biasa dengan kongruensi modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 5 ≡ 12 (mod 7) benar tetapi 5 = 12 salah</li>
    <li>Kapan boleh mengganti nilai dengan residunya</li>
    <li>Penulisan modulus yang wajib selalu konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda '≡ (mod m)' menyatakan kesamaan di dalam ruang sisa ℤ/mℤ, bukan kesamaan nilai absolut pada ℤ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu sertakan '(mod m)' pada setiap baris langkah. 2. Ganti angka besar dengan residu terkecil saat menjumlah/mengali. 3. Jangan pernah lupa bahwa eksponen tidak direduksi modulo m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 3^4 ≡ 81 ≡ 1 (mod 10), basis boleh direduksi modulo 10, tetapi pangkat 4 tidak boleh direduksi modulo 10. Latihan: tunjukkan dengan contoh tandingan bahwa a^m mod m ≠ a^(m mod m) mod m.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Fermat/Euler untuk reduksi eksponen dibahas pada rumpun selanjutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pagar peringatan menuju sifat aljabar Bab 2 dan kesalahan umum Bab 12 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen langsung dengan modulus dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sifat kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan melatih aturan penjumlahan, pengurangan, perkalian, perpangkatan, serta aturan pencoretan bersyarat.</p>
  <details>
  <summary><h3>A. Sifat penjumlahan dan pengurangan kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua kongruensi bermodulus sama dapat dijumlahkan atau dikurangkan suku demi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat aditif untuk menyederhanakan jumlah dan selisih bilangan besar modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ≡ b dan c ≡ d (mod m), maka a ± c ≡ b ± d (mod m)</li>
    <li>Pergeseran oleh kelipatan k·m</li>
    <li>Bukti aljabar singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi kompatibel dengan penjumlahan dan pengurangan: (a ± c) − (b ± d) = (a − b) ± (c − d) habis dibagi m (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi tiap suku secara terpisah modulo m. 2. Jumlahkan atau kurangkan residunya. 3. Reduksi kembali hasil akhir ke rentang 0..m−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari (103 + 208 − 57) mod 10, cukup hitung (3 + 8 − 7) = 4 mod 10. Latihan: hitung (998 + 1005 − 302) mod 9 tanpa menghitung jumlah penuhnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya bila seluruh suku memiliki modulus m sama.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi definisi Bab 1 sebelum perkalian pada subbab B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua kongruensi yang memakai modulus berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Sifat perkalian kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa hasil kali dua bilangan memiliki sisa sama dengan hasil kali sisa-sisanya modulo m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mereduksi faktor-faktor besar sebelum mengalikan agar hitungan tetap kecil dan bebas kesalahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ≡ b dan c ≡ d (mod m), maka ac ≡ bd (mod m)</li>
    <li>Bukti lewat identitas ac − bd = c(a − b) + b(c − d)</li>
    <li>Strategi reduksi bertahap untuk perkalian panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian pada kongruensi memenuhi ac ≡ bd (mod m) untuk setiap a, b, c, d ∈ ℤ dengan modulus sama m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti tiap faktor dengan residu terkecil (boleh negatif seperti −1). 2. Kalikan residu kecil tersebut. 3. Reduksi kembali modulo m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari angka satuan 17 × 23: 17 ≡ 7 dan 23 ≡ 3 (mod 10), sehingga 7 × 3 = 21 ≡ 1 (mod 10). Latihan: hitung sisa pembagian 98 × 103 × 97 oleh 100 memakai residu negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perkalian matriks modulo m.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perpangkatan pada subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dulu angka raksasa padahal bisa direduksi lebih awal.</p>
  </details>
  <details>
  <summary><h3>C. Sifat perpangkatan dan evaluasi polinomial modulo m</h3></summary>
  <p><strong>Catatan:</strong> Memperluas sifat perkalian ke pangkat bilangan bulat tak negatif serta suku banyak berkoefisien bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan a^k mod m dan P(a) ≡ P(b) (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ≡ b (mod m), maka a^k ≡ b^k (mod m) untuk k ≥ 0</li>
    <li>Sifat umum polinomial P(a) ≡ P(b) (mod m)</li>
    <li>Penggunaan residu −1 dan 1 untuk pangkat tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(x) ∈ ℤ[x] dan a ≡ b (mod m), maka P(a) ≡ P(b) (mod m) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti basis a dengan residu kecil (cari pangkat yang menghasilkan ±1). 2. Evaluasi pangkat atau polinomial dari residu tersebut. 3. Kembalikan ke residu 0..m−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena 3^3 = 27 ≡ −1 (mod 7) dan 3^6 ≡ 1 (mod 7), maka 3^50 = (3^6)^8 · 3^2 ≡ 1 · 9 ≡ 2 (mod 7). Latihan: hitung 5^99 mod 6 memakai fakta 5 ≡ −1 (mod 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Reduksi eksponen umum memakai fungsi Euler berada di Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan ciri habis-bagi Bab 7–10 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap a^k ≡ b^k (mod m) otomatis berarti a ≡ b (mod m).</p>
  </details>
  <details>
  <summary><h3>D. Aturan pencoretan (cancellation law) bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan kedua ruas kongruensi boleh dibagi faktor bersama c — dan mengapa syarat FPB mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan ca ≡ cb (mod m) menjadi a ≡ b (mod m / gcd(c, m)).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus umum: ca ≡ cb (mod m) ⇔ a ≡ b (mod m/gcd(c, m))</li>
    <li>Kasus khusus gcd(c, m) = 1: modulus tetap m</li>
    <li>Contoh tandingan saat gcd(c, m) &gt; 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = gcd(c, m), maka ca ≡ cb (mod m) jika dan hanya jika a ≡ b (mod m/d) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(c, m). 2. Bagi kedua ruas oleh c. 3. Bagi modulus m oleh d (wajib!). 4. Verifikasi dengan mensubstitusikan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 12 (mod 9), karena gcd(6, 9) = 3, membagi oleh 6 memberi x ≡ 2 (mod 3), bukan (mod 9). Latihan: selesaikan penyederhanaan 4a ≡ 4b (mod 10) menjadi bentuk modulo terkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian persamaan kongruensi linier penuh dibahas di Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pencegahan kesalahan paling vital di Bab 12 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor bersama c dari kedua ruas tanpa membagi modulus dengan gcd(c, m).</p>
  </details>
  <details>
  <summary><h3>E. Mengubah modulus menjadi pembagi d | m</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kongruensi modulo besar selalu mengimplikasikan kongruensi modulo setiap pembaginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan informasi sisa modulo pembagi dari kongruensi modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ≡ b (mod m) dan d | m, maka a ≡ b (mod d)</li>
    <li>Arah kebalikan berlaku lewat FPB/KPK</li>
    <li>Manfaat untuk mengecek jawaban secara cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika m | (a − b) dan d | m, sifat transitif keterbagian menjamin d | (a − b), yakni a ≡ b (mod d) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi faktor pembagi d dari m. 2. Turunkan kongruensi modulo d tanpa mengubah ruas kiri dan kanan. 3. Reduksi residu ke 0..d−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 37 ≡ 13 (mod 12), karena 4 | 12 dan 3 | 12, otomatis berlaku 37 ≡ 13 ≡ 1 (mod 4) dan 37 ≡ 13 ≡ 1 (mod 3). Latihan: apakah x ≡ 5 (mod 15) selalu berarti x ≡ 2 (mod 3)?</p>
  <h4>Batas Cakupan</h4>
  <p>Penggabungan kembali dua modulus menuju Teorema Sisa Cina (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat modulus dengan sistem residu pada Bab 3 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kebalikannya selalu benar tanpa syarat saling prima.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan pembuktian sifat aljabar kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua sifat Bab 2 dalam satu skema bukti yang siap dipakai pada soal pembuktian olimpiade maupun kuliah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti rapi sifat gabungan kongruensi memakai definisi m | (a − b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola bukti langsung dari definisi</li>
    <li>Penggabungan sifat aditif dan multiplikatif</li>
    <li>Penggunaan residu kecil untuk memeriksa klaim</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sifat aritmetika dasar pada ℤ/mℤ diwarisi dari homomorfisme kanonik π : ℤ → ℤ/mℤ (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan asumsi dengan m | (a − b). 2. Bentuk ekspresi target sebagai kombinasi kelipatan m. 3. Simpulkan dalam notasi kongruensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa untuk semua bilangan bulat ganjil n, berlaku n² ≡ 1 (mod 8): tulis n = 2k + 1 sehingga n² − 1 = 4k(k + 1), dan karena k(k + 1) selalu genap maka 8 | (n² − 1). Latihan: buktikan n³ − n ≡ 0 (mod 6) untuk semua n ∈ ℤ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori gelanggang kuosien formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum masuk ke struktur kelas residu Bab 3 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan teorema umum hanya dengan menguji satu atau dua angka contoh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kelas residu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pemartisian ℤ menjadi m kelas ekuivalensi residu serta penjumlahan dan perkalian antar-kelas.</p>
  <details>
  <summary><h3>A. Pengertian kelas residu [a]_m</h3></summary>
  <p><strong>Catatan:</strong> Memandang seluruh bilangan bulat bersisa sama sebagai satu himpunan utuh (kelas ekuivalensi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan elemen-elemen kelas residu [a]_m dan menentukan apakah dua representasi merujuk kelas yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi [a]_m = {a + km : k ∈ ℤ}</li>
    <li>Banyaknya kelas berbeda tepat m</li>
    <li>Perbedaan elemen representatif vs kelas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelas residu dari a modulo m adalah [a]_m = {x ∈ ℤ : x ≡ a (mod m)} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sisa kanonik r = a mod m. 2. Susun barisan aritmetika beda m: ..., r−m, r, r+m, r+2m, .... 3. Identifikasi kelas hanya melalui r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 4, [1]_4 = {..., −7, −3, 1, 5, 9, ...} dan [9]_4 = [1]_4 karena keduanya bersisa 1. Latihan: tuliskan 5 anggota positif dan 3 negatif dari [2]_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Himpunan kelas ℤ/mℤ dibahas elementer tanpa teori ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari sifat Bab 2 ke sistem residu Bab 4–5 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap [5]_4 dan [1]_4 sebagai dua kelas yang berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Representatif kanonik dan residu terkecil mutlak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua pilihan representatif paling populer: {0, ..., m−1} dan residu terpusat di sekitar nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih representatif residu terkecil mutlak untuk mempercepat hitungan manual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Residu tak negatif terkecil: 0, 1, ..., m−1</li>
    <li>Residu terkecil mutlak: −⌊(m−1)/2⌋ sampai ⌊m/2⌋</li>
    <li>Kapan residu negatif lebih menguntungkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas residu modulo m memiliki tepat satu representatif di {0, 1, ..., m−1} (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r ∈ {0, ..., m−1}. 2. Bila r &gt; m/2, ganti dengan r − m untuk mendapat nilai mutlak terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 7, representatif terkecil mutlak adalah {−3, −2, −1, 0, 1, 2, 3}. Untuk menghitung 6^5 mod 7, cukup pakai (−1)^5 = −1 ≡ 6 (mod 7). Latihan: tentukan himpunan residu terkecil mutlak modulo 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi akhir jawaban tetap diwajibkan pada rentang 0..m−1.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan perpangkatan pada Bab 6 dan Bab 16 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan hasil negatif akhir ke rentang 0..m−1 saat soal meminta sisa pembagian.</p>
  </details>
  <details>
  <summary><h3>C. Operasi penjumlahan dan perkalian pada kelas residu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa operasi kelas [a] + [b] = [a + b] dan [a]·[b] = [ab] terdefinisi dengan baik (well-defined).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan tidak bergantungnya hasil operasi pada representatif yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi [a] + [b] = [a + b] dan [a][b] = [ab]</li>
    <li>Makna 'terdefinisi baik' (well-defined)</li>
    <li>Sifat komutatif, asosiatif, dan distributif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi kelas residu bebas dari pemilihan representatif karena sifat aditif dan multiplikatif kongruensi pada Bab 2 (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti [a] dengan [a'] dan [b] dengan [b']. 2. Tunjukkan a' + b' ≡ a + b dan a'b' ≡ ab (mod m). 3. Simpulkan kelas hasilnya identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 5: [2] + [4] = [6] = [1] dan [7] + [9] = [16] = [1] (kelas identik). Latihan: verifikasi [3]·[4] sama hasilnya bila diwakili [8]·[9] modulo 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian hanya tersedia bagi kelas yang memiliki invers (Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel operasi aritmetika modulo di Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan sifat well-defined saat memperkenalkan operasi pada himpunan kelas.</p>
  </details>
  <details>
  <summary><h3>D. Partisi bilangan bulat dan kardinalitas</h3></summary>
  <p><strong>Catatan:</strong> Menekankan sifat saling lepas (disjoint) dan saling melengkapi dari ke-m kelas residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai prinsip partisi kelas residu untuk menyederhanakan pembuktian soal teori bilangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ℤ = [0]_m ⊔ [1]_m ⊔ ... ⊔ [m−1]_m</li>
    <li>Strategi bukti per kasus (casework modulo m)</li>
    <li>Pemilihan modulus m terbaik untuk soal kuadrat/kubik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap n ∈ ℤ berada dalam tepat satu kelas [r]_m sehingga klaim tentang semua n dapat diuji cukup pada m kasus (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih modulus kecil yang cocok (misalnya 3 atau 4 untuk kuadrat). 2. Evaluasi ekspresi untuk tiap r = 0..m−1. 3. Pastikan semua kasus memenuhi klaim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 4, kuadrat setiap bilangan bulat hanya berada di [0]_4 atau [1]_4 sehingga tidak ada bilangan berbentuk 4k + 3 yang merupakan kuadrat sempurna. Latihan: tentukan semua kemungkinan kelas residu n³ modulo 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan modulus tingkat olimpiade diulas lebih luas pada Rumpun 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik bukti kuat pada soal latihan Bab 13 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji n = 0, 1, 2 saja saat klaim membutuhkan modulus 4.</p>
  </details>
  <details>
  <summary><h3>E. Kelas residu nol dan pembagi nol modulo m</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fenomena dua kelas tak nol yang hasil kalinya justru kelas nol saat m komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi semua pembagi nol dalam ℤ/mℤ serta membedakannya dari bilangan prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pembagi nol: [a] ≠ [0], [b] ≠ [0], tetapi [a][b] = [0]</li>
    <li>Kondisi munculnya pembagi nol: m komposit</li>
    <li>Tidak adanya pembagi nol saat m prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulo m memiliki pembagi nol jika dan hanya jika m komposit; jika m prima maka ℤ/mℤ adalah lapangan tanpa pembagi nol (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah 1 &lt; gcd(a, m) &lt; m. 2. Bila ya, a adalah pembagi nol dengan pasangan m / gcd(a, m). 3. Bila m prima, tidak ada pembagi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 6, [2]·[3] = [6] = [0] dan [3]·[4] = [12] = [0], sehingga 2, 3, dan 4 adalah pembagi nol. Latihan: daftarkan semua pembagi nol modulo 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar singkat menuju invers modulo dan sistem residu tereduksi Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat alasan aturan pencoretan bersyarat Bab 2 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan ab ≡ 0 (mod m) selalu berarti a ≡ 0 atau b ≡ 0 (mod m).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem residu lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengertian sistem residu lengkap (SRL) modulo m, sifat permutasi linear, dan penerapannya dalam bukti.</p>
  <details>
  <summary><h3>A. Definisi dan syarat sistem residu lengkap (SRL)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria agar himpunan m bilangan mewakili tepat satu anggota dari setiap kelas residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah himpunan berukuran m merupakan SRL modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: kardinalitas tepat m</li>
    <li>Syarat 2: semua anggota saling tidak kongruen modulo m</li>
    <li>SRL baku {0, 1, ..., m−1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan R = {r_1, ..., r_m} adalah sistem residu lengkap modulo m jika berisi tepat satu elemen dari tiap kelas residu modulo m (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah elemen himpunan (harus m). 2. Reduksi tiap elemen modulo m. 3. Pastikan tidak ada dua residu yang kembar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 5, {−2, −1, 0, 1, 2} dan {1, 2, 3, 4, 5} keduanya adalah SRL. Sebaliknya {0, 2, 4, 6, 8} adalah SRL mod 5 tetapi bukan mod 4. Latihan: uji apakah {1, 4, 9, 16, 25} merupakan SRL mod 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk modulus m ∈ ℤ⁺.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep kelas residu Bab 3 menuju sistem tereduksi Bab 5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sebarang himpunan berisi m bilangan acak pasti menjadi SRL.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran dan penskalaan linier pada SRL</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema transformasi linear r ↦ ar + b mempertahankan sifat SRL ketika gcd(a, m) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan transformasi ar + b untuk membangun SRL baru dan membuktikan identitas penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika R adalah SRL dan gcd(a, m) = 1, maka {ar + b : r ∈ R} juga SRL</li>
    <li>Mengapa gcd(a, m) &gt; 1 merusak sifat SRL</li>
    <li>Penggunaan prinsip rumah merpati</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1 dan {r_1, ..., r_m} adalah SRL mod m, maka {ar_1 + b, ..., ar_m + b} juga merupakan SRL mod m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi gcd(a, m) = 1. 2. Gunakan aturan pencoretan untuk membuktikan ar_i + b ≢ ar_j + b (mod m) bila i ≠ j. 3. Karena jumlah elemen tetap m, himpunan baru pasti SRL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk SRL {0, 1, 2, 3, 4} mod 5, transformasi 2r + 1 menghasilkan {1, 3, 5, 7, 9} ≡ {1, 3, 0, 2, 4} mod 5 yang tetap SRL. Latihan: uji apa yang terjadi pada transformasi 2r + 1 mod 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemakaian untuk menyelesaikan persamaan kongruensi linier penuh dilanjutkan di Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan aturan pencoretan Bab 2 secara langsung (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mensyaratkan gcd(a, m) = 1 saat menyatakan {ar} adalah SRL.</p>
  </details>
  <details>
  <summary><h3>C. Barisan aritmetika sebagai sistem residu lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kondisi agar m suku berurutan dari barisan aritmetika membentuk tepat satu SRL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan m suku berurutan a, a+d, ..., a+(m−1)d mencakup seluruh sisa modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung dengan transformasi linier kd + a</li>
    <li>Syarat gcd(d, m) = 1</li>
    <li>Contoh aplikasi pada penjadwalan berputar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M suku berurutan dari barisan aritmetika beda d membentuk SRL modulo m jika dan hanya jika gcd(d, m) = 1 (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gcd(d, m). 2. Jika 1, seluruh m suku memiliki sisa berbeda. 3. Jika &gt; 1, sisa akan berulang dengan periode m / gcd(d, m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tujuh kelipatan 3 berurutan (3, 6, 9, 12, 15, 18, 21) memiliki gcd(3, 7) = 1 sehingga seluruhnya jatuh pada tujuh hari berbeda dalam seminggu. Latihan: berapa hari berbeda yang dikunjungi kelipatan 4 modulo 12?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup barisan geometrik atau kuadratik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analogi jadwal Bab 1 dengan teori SRL (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kelipatan genap dapat menyentuh sisa ganjil modulo 10.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah elemen dalam sistem residu lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sifat jumlah seluruh elemen SRL modulo m baik untuk m ganjil maupun m genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Σ_{r ∈ SRL} r mod m tanpa menjumlahkan satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus m ganjil: jumlah ≡ 0 (mod m)</li>
    <li>Kasus m genap: jumlah ≡ m/2 (mod m)</li>
    <li>Aplikasi cepat pada soal pembuktian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah seluruh anggota SRL modulo m kongruen dengan m(m−1)/2 (mod m), yaitu 0 bila m ganjil dan m/2 bila m genap (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan SRL sebarang dengan {0, 1, ..., m−1}. 2. Gunakan rumus jumlah deret m(m−1)/2. 3. Evaluasi paritas m untuk menentukan hasil mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 7 (ganjil), jumlah {0..6} = 21 ≡ 0 (mod 7); untuk m = 8 (genap), jumlah {0..7} = 28 ≡ 4 (mod 8). Latihan: tentukan sisa pembagian jumlah SRL modulo 100 oleh 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil kali seluruh anggota SRL selalu ≡ 0 (mod m) karena memuat kelas [0]_m.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju hasil kali pada sistem tereduksi Bab 5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan jumlah SRL selalu kongruen 0 untuk semua m (keliru bagi m genap).</p>
  </details>
  <details>
  <summary><h3>E. Contoh bukan SRL dan latihan verifikasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman mendeteksi kesalahan umum ketika dua elemen tersembunyi masuk ke kelas yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun contoh tandingan himpunan berukuran m yang gagal menjadi SRL.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kuadrat modulo m</li>
    <li>Uji pangkat dua 2^k modulo m</li>
    <li>Penerapan prinsip lubang merpati</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua anggota berbeda x ≠ y memenuhi x ≡ y (mod m), maka himpunan berukuran m gagal mencakup seluruh kelas (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi setiap elemen ke 0..m−1. 2. Cari pasangan duplikat. 3. Sebutkan minimal satu kelas sisa yang tidak terwakili.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan {0, 1, 4, 9, 16, 25} berukuran 6 tetapi modulo 6 mereduksi menjadi {0, 1, 4, 3, 4, 1}, gagal memuat kelas 2 dan 5. Latihan: cari satu SRL mod 6 yang hanya berisi bilangan prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan residu kuadratik penuh diserahkan ke Rumpun 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kontras sebelum mempelajari sistem residu tereduksi Bab 5 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah himpunan yang diberikan memiliki tepat m anggota.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sistem residu tereduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan unit modulo m, fungsi totien Euler φ(m) secara elementer, invers perkalian, dan sistem residu tereduksi.</p>
  <details>
  <summary><h3>A. Pengertian bilangan saling prima dan definisi SRT</h3></summary>
  <p><strong>Catatan:</strong> Memilih hanya kelas residu yang relatif prima terhadap modulus m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun sistem residu tereduksi (SRT) baku dari himpunan {1, ..., m−1}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat gcd(r, m) = 1</li>
    <li>Definisi fungsi totien φ(m) sebagai ukuran SRT</li>
    <li>SRT baku untuk bilangan prima: {1, ..., p−1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem residu tereduksi modulo m adalah himpunan φ(m) bilangan yang saling tidak kongruen mod m dan masing-masing memenuhi gcd(r, m) = 1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar {1, 2, ..., m−1}. 2. Buang setiap bilangan yang memiliki faktor bersama &gt; 1 dengan m. 3. Hitung banyaknya elemen sisa sebagai φ(m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 10, bilangan yang saling prima dengan 10 adalah {1, 3, 7, 9} sehingga φ(10) = 4. Untuk m = 7 (prima), SRT adalah {1, 2, 3, 4, 5, 6} dengan φ(7) = 6. Latihan: daftarkan SRT baku modulo 12 dan nilai φ(12).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus perkalian umum fungsi φ(m) dan sifat aritmetik lanjutan dibahas pada Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemahaman SRL Bab 4 menuju sifat invers perkalian (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 0 ke dalam sistem residu tereduksi saat m &gt; 1.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi linier a·r pada sistem residu tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa mengalikan SRT dengan a yang saling prima terhadap m hanya mengacak ulang SRT tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan permutasi a·r pada pembuktian dasar sifat perpangkatan modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika gcd(a, m) = 1, maka a·SRT tetap SRT</li>
    <li>Kewajiban b = 0 (berbeda dari SRL)</li>
    <li>Mengapa sifat ini mendasari pembuktian teorema Euler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika {r_1, ..., r_{φ(m)}} adalah SRT mod m dan gcd(a, m) = 1, maka {a·r_1, ..., a·r_{φ(m)}} juga merupakan SRT mod m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan gcd(a, m) = 1 dan gcd(r_i, m) = 1 sehingga gcd(a·r_i, m) = 1. 2. Gunakan pencoretan untuk memastikan tidak ada dua produk kongruen. 3. Simpulkan sifat SRT terjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada SRT mod 10 = {1, 3, 7, 9} dengan a = 3, perkalian memberi {3, 9, 21, 27} ≡ {3, 9, 1, 7} mod 10 — tepat permutasi himpunan semula! Latihan: uji dengan a = 7 mod 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh Teorema Euler berada di Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan sifat penskalaan Bab 4 subbab B (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser SRT dengan menambah b ≠ 0 dan mengira sifat relatif prima selalu terjaga.</p>
  </details>
  <details>
  <summary><h3>C. Invers perkalian modulo m</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep 'kebalikan' dalam aritmetika modulo beserta syarat keberadaan uniknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan invers perkalian a⁻¹ mod m untuk modulus kecil dengan pengujian langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi a·x ≡ 1 (mod m)</li>
    <li>Syarat tunggal keberadaan invers: gcd(a, m) = 1</li>
    <li>Keunikan invers di dalam kelas residu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat a memiliki invers perkalian modulo m jika dan hanya jika gcd(a, m) = 1, dan invers tersebut unik modulo m (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa gcd(a, m) = 1. 2. Cari x ∈ {1, ..., m−1} sehingga a·x ≡ 1 (mod m). 3. Bila m besar, gunakan Algoritma Euclid Diperluas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 26, gcd(15, 26) = 1; karena 15 × 7 = 105 ≡ 1 (mod 26), invers dari 15 adalah 7 mod 26. Sebaliknya 13 tidak memiliki invers mod 26. Latihan: cari invers dari 3 dan 5 modulo 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma Euclid Diperluas rinci dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembagian legal pada aritmetika modulo Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari invers dengan pecahan 1/a seperti di bilangan real.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan kunci antara SRL dan SRT</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keduanya secara tegas agar siswa tidak tertukar antara kardinalitas m dan φ(m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan himpunan dan syarat transformasi bagi SRL vs SRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran m vs φ(m)</li>
    <li>Boleh memuat 0 vs tidak boleh memuat 0</li>
    <li>Transformasi ar+b vs ar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap SRT selalu merupakan himpunan bagian dari satu SRL, dan keduanya memiliki kardinalitas berbeda (φ(m) &lt; m untuk m ≥ 2) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek keberadaan elemen yang berbagi faktor dengan m. 2. Hitung kardinalitas. 3. Tentukan apakah memenuhi syarat SRL, SRT, atau bukan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 8, {0,1,2,3,4,5,6,7} adalah SRL (8 elemen) sedangkan {1,3,5,7} adalah SRT (4 elemen). Latihan: untuk m berapa φ(m) = m − 1?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori grup perkalian abstrak (ℤ/mℤ)^×.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 4 dan Bab 5 sebelum masuk ke aritmetika modulo Bab 6 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua bilangan ganjil selalu saling prima terhadap setiap modulus genap.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah elemen dalam SRT dan simetri pasangan (r, m−r)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan simetri pasangan r dan m−r untuk menghitung jumlah anggota SRT dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk m &gt; 2, jumlah anggota SRT selalu habis dibagi m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan saling prima gcd(r, m) = gcd(m − r, m)</li>
    <li>Bukti tidak ada r = m − r untuk m &gt; 2</li>
    <li>Jumlah Σ r = (m/2)·φ(m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap m &gt; 2, jumlah elemen dalam SRT baku modulo m adalah (m·φ(m)) / 2 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan r dengan m − r. 2. Tiap pasangan berjumlah m. 3. Karena ada φ(m)/2 pasangan, jumlah totalnya tepat m·φ(m)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 10: SRT = {1, 3, 7, 9}, pasangan (1,9) dan (3,7) masing-masing berjumlah 10 sehingga total 20 = 10·4/2. Latihan: cek rumus ini untuk m = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk representatif baku {1, ..., m−1}.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian sistem residu sebelum praktik komputasi Bab 6 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus pasangan untuk m = 2 (di mana SRT hanya {1}).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aritmetika modulo</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguasaan operasi tambah, kali, tabel Cayley, dan teknik pangkat cepat (exponentiation by squaring).</p>
  <details>
  <summary><h3>A. Tabel penjumlahan dan perkalian modulo m</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel operasi lengkap ℤ/mℤ untuk melihat pola simetri, nol, dan invers secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat serta membaca tabel tambah dan kali modulo m kecil (m = 4, 5, 6, 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur persegi Latin pada tabel penjumlahan</li>
    <li>Kehadiran 0 di luar diagonal utama tabel kali bila m komposit</li>
    <li>Menemukan invers langsung dari sel bernilai 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel perkalian modulo prima p, setiap baris dan kolom tak nol membentuk permutasi dari {1, ..., p−1} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis header baris dan kolom 0..m−1. 2. Isi sel (i, j) dengan (i + j) mod m atau (i·j) mod m. 3. Tandai sel bernilai 1 untuk membaca semua pasangan invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel kali mod 5, baris 2 berisi [0, 2, 4, 1, 3] sehingga invers 2 adalah 3. Pada mod 6, baris 2 berisi [0, 2, 4, 0, 2, 4] tanpa angka 1. Latihan: susun tabel kali mod 7 dan daftar seluruh pasangan inversnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi untuk modulus kecil agar praktis dikerjakan tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan operasi kelas Bab 3 dalam bentuk tabel visual (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan hasil perkalian biasa tanpa mereduksi modulo m.</p>
  </details>
  <details>
  <summary><h3>B. Teknik pangkat cepat dengan pengkuadratan berulang</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan algoritma biner untuk menghitung a^n mod m tanpa pernah menyimpan angka raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pengkuadratan berulang (square-and-multiply) secara manual pada eksponen ratusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurai eksponen n ke dalam basis 2 (jumlah pangkat dua)</li>
    <li>Membentuk daftar a^(2^k) mod m</li>
    <li>Mengalikan suku-suku terpilih sambil selalu mereduksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengkuadratan berulang menghitung a^n mod m hanya dalam O(log n) langkah perkalian modulo (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis eksponen n sebagai jumlah pangkat dua. 2. Kuadratkan a berulang kali modulo m. 3. Kalikan hanya suku yang bit binernya bernilai 1 sambil mereduksi di tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 7^256 mod 100: 7^1 = 7, 7^2 = 49, 7^4 = 49^2 = 2401 ≡ 1 (mod 100), sehingga 7^256 = (7^4)^64 ≡ 1 (mod 100). Latihan: hitung 3^13 mod 11 dengan metode biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi implementasi kriptografi skala 2048-bit berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik andalan bagi Bab 16 dan Bab 18 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung 7^256 secara penuh di kalkulator sebelum mengambil sisa.</p>
  </details>
  <details>
  <summary><h3>C. Mencari siklus (periode) pada pangkat dan angka terakhir</h3></summary>
  <p><strong>Catatan:</strong> Mengamati pengulangan berpola pada barisan a^1, a^2, a^3, ... modulo m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan panjang siklus T dari a^k mod m untuk menghitung pangkat sangat besar secara instan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang siklus pangkat angka satuan (maksimal 4)</li>
    <li>Penggunaan prinsip lubang merpati menjamin pengulangan</li>
    <li>Pengecualian praperiode bila gcd(a, m) &gt; 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena hanya ada m kemungkinan sisa, barisan a^k mod m pasti mengulang dalam paling banyak m langkah (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung a^1, a^2, a^3, ... mod m hingga muncul nilai yang pernah keluar. 2. Catat panjang siklus L. 3. Reduksi eksponen k modulo L untuk pangkat besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Siklus angka terakhir 3^k mod 10 adalah 3, 9, 7, 1 (periode 4). Karena 2025 = 4·506 + 1, maka 3^2025 ≡ 3^1 = 3 (mod 10). Latihan: tentukan angka terakhir 7^999 dan 2^1000.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori formal orde perkalian ord_m(a) dibahas penuh pada Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti kajian kasus Bab 18 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap siklus pasti langsung dimulai dari pangkat 1 ketika gcd(a, m) &gt; 1 (misalnya 2^k mod 10).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung dua angka terakhir (modulo 100)</h3></summary>
  <p><strong>Catatan:</strong> Memadukan pemahaman pangkat cepat dan siklus untuk menemukan dua digit akhir sebuah bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung a^n mod 100 secara efisien dengan pengkuadratan atau pemecahan faktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan 100 = 4 × 25 bila perlu</li>
    <li>Pola khusus pangkat 5 (berakhir 25) dan pangkat 7</li>
    <li>Pengecekan dua digit dengan nol di depan (misalnya 07)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua angka terakhir bilangan positif n tepat sama dengan residu tak negatif terkecil dari n mod 100 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi basis modulo 100. 2. Gunakan pengkuadratan berulang atau siklus pendek mod 100. 3. Tulis selalu dua digit (tambahkan 0 di depan bila hasil &lt; 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari dua angka terakhir dari 7^102: karena 7^4 = 2401 ≡ 1 (mod 100) dan 102 = 4·25 + 2, diperoleh 7^102 = (7^4)^25 · 7^2 ≡ 1 · 49 = 49 (mod 100). Untuk 7^101 hasilnya 07 (tulis dua digit dengan nol di depan). Latihan: hitung dua angka terakhir dari 3^20 dan 11^15.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggabungan mod 4 dan mod 25 secara penuh merujuk ke Teorema Sisa Cina (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas subbab C ke analisis digit akhir yang lebih kaya (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan nol di depan ketika residu mod 100 bernilai satu digit.</p>
  </details>
  <details>
  <summary><h3>E. Alur pembagian aman menggunakan invers modulo</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa dalam aritmetika modulo kita 'membagi' dengan mengalikan invers perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan pecahan rasional formal a/b mod m ketika gcd(b, m) = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah a/b mod m menjadi a·b⁻¹ mod m</li>
    <li>Uji apakah b memiliki invers</li>
    <li>Verifikasi hasil dengan mengalikan balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian oleh b modulo m didefinisikan sah hanya saat gcd(b, m) = 1 melalui perkalian dengan invers b⁻¹ mod m (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan gcd(b, m) = 1. 2. Temukan b⁻¹ sehingga b·b⁻¹ ≡ 1 (mod m). 3. Hitung a·b⁻¹ mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung 4/3 mod 7: karena 3·5 = 15 ≡ 1 (mod 7), maka 3⁻¹ ≡ 5, sehingga 4·5 = 20 ≡ 6 (mod 7). Cek: 3·6 = 18 ≡ 4 (mod 7). Latihan: hitung 5/7 mod 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendefinisikan pembagian bila penyebut berbagi faktor dengan m.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan invers Bab 5 dengan persiapan persamaan linier Buku 07 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan hasil bagi biasa menjadi bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi ringkas: digit cek (check digit) ISBN dan barcode</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kegunaan langsung aritmetika modulo dalam mendeteksi kesalahan pengetikan nomor identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan memvalidasi digit cek menggunakan kongruensi modulo 10 atau modulo 11.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema bobot posisi modulo 10 (EAN-13)</li>
    <li>Skema bobot posisi modulo 11 (ISBN-10)</li>
    <li>Jenis kesalahan yang terdeteksi: salah satu digit dan tukar posisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Digit cek d_k dipilih sedemikian rupa sehingga jumlah terbobot Σ w_i·d_i ≡ 0 (mod m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan setiap digit dengan bobot posisinya. 2. Jumlahkan seluruh hasil kali. 3. Pilih digit cek agar totalnya habis dibagi m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ISBN-10, jumlah terbobot Σ_{i=1}^{10} i·d_i ≡ 0 (mod 11) dengan simbol 'X' melambangkan nilai 10. Latihan: periksa apakah urutan angka 0-321-50031-8 valid pada aturan ISBN-10 (gunakan cek cepat mod 11).</p>
  <h4>Batas Cakupan</h4>
  <p>Kode koreksi galat aljabar (Reed-Solomon) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum rangkaian ciri habis-bagi Bab 7–11 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan bobot seragam sehingga kesalahan tukar dua digit bersebelahan gagal terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ciri habis dibagi dua dan lima</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan ciri habis dibagi 2, 4, 8 serta 5, 25, 125 dari representasi basis sepuluh modulo 10^k.</p>
  <details>
  <summary><h3>A. Representasi desimal sebagai polinomial dalam 10</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan penguraian basis 10 sebagai alat tunggal untuk membuktikan seluruh ciri habis-bagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan setiap bilangan bulat n dalam bentuk Σ d_k·10^k lalu mereduksinya modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi satuan, puluhan, ratusan sebagai pangkat 10</li>
    <li>Reduksi suku demi suku modulo m</li>
    <li>Keseragaman pendekatan untuk semua m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap n ≥ 0 memiliki representasi desimal unik n = d_k·10^k + ... + d_1·10 + d_0 dengan 0 ≤ d_i ≤ 9 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis n dalam ekspansi pangkat 10. 2. Cari residu 10^j mod m untuk tiap j. 3. Sederhanakan ekspresi n mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena 10 ≡ 0 (mod 2) dan 10 ≡ 0 (mod 5), seluruh suku pangkat 10 lenyap sehingga n ≡ d_0 baik mod 2 maupun mod 5. Latihan: tuliskan ekspansi desimal untuk 4.308.</p>
  <h4>Batas Cakupan</h4>
  <p>Ciri habis-bagi pada basis selain 10 disinggung singkat di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka tunggal bagi Bab 7 sampai Bab 10 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal aturan ciri habis-bagi tanpa memahami asal-usul perpangkatan 10.</p>
  </details>
  <details>
  <summary><h3>B. Ciri habis dibagi 2 dan 5 (digit terakhir)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sisa pembagian oleh 2 dan 5 sepenuhnya ditentukan oleh angka satuan d_0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sisa pembagian bilangan berdigit banyak oleh 2 atau 5 seketika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10 ≡ 0 (mod 2) dan 10 ≡ 0 (mod 5)</li>
    <li>Cek sisa sekaligus (tidak hanya habis/tidak)</li>
    <li>Penerapan pada digit terakhir hasil kali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n ∈ ℤ⁺, n ≡ d_0 (mod 2) dan n ≡ d_0 (mod 5) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil hanya digit terakhir d_0. 2. Hitung d_0 mod 2 atau d_0 mod 5. 3. Nyatakan sisa tersebut sebagai sisa n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan 987.654.327 memiliki d_0 = 7, sehingga sisanya 1 mod 2 dan 2 mod 5. Latihan: tentukan nilai digit terakhir agar 5432d habis dibagi 5 sekaligus ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk basis sepuluh.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diperluas ke 2^k dan 5^k pada subbab C–D (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh digit saat menguji pembagi 2 atau 5.</p>
  </details>
  <details>
  <summary><h3>C. Ciri habis dibagi 4 dan 25 (dua digit terakhir)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan fakta 100 ≡ 0 (mod 4) dan 100 ≡ 0 (mod 25) untuk memangkas semua digit di depan puluhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian bilangan besar oleh 4 atau 25 cukup dari dua angka terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10^2 = 100 = 4 × 25</li>
    <li>Himpunan dua digit akhir kelipatan 25: 00, 25, 50, 75</li>
    <li>Uji cepat 4 | (10d_1 + d_0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10^j ≡ 0 baik mod 4 maupun mod 25 bagi semua j ≥ 2, maka n ≡ 10d_1 + d_0 (mod 4 dan mod 25) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Potong semua digit kecuali dua digit paling kanan. 2. Hitung sisanya terhadap 4 atau 25. 3. Gunakan hasil itu sebagai sisa penuh n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 123.456.792, dua digit akhir 92 = 4×23 habis dibagi 4 dan bersisa 17 mod 25. Latihan: cari sisa pembagian 888.888.875 oleh 4 dan 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagi gabungan seperti 20 = 4×5 memadukan dua aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penentuan tahun kabisat dan ciri 8 di subbab D (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa digit satuan saat menguji keterbagian oleh 4.</p>
  </details>
  <details>
  <summary><h3>D. Ciri habis dibagi 8 dan 125 (tiga digit terakhir)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan 1000 = 8 × 125 untuk menguji keterbagian hanya dari tiga digit paling kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sisa pembagian bilangan panjang oleh 8 atau 125 secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10^3 = 1000 ≡ 0 (mod 8 dan mod 125)</li>
    <li>Rumus cepat mod 8: 4d_2 + 2d_1 + d_0</li>
    <li>Pola umum pembagi 2^k dan 5^k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua k ≥ 1, 2^k | n dan 5^k | n masing-masing ditentukan tepat oleh k digit paling kanan dari n (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil k = 3 digit terakhir. 2. Untuk mod 8, cukup hitung 4d_2 + 2d_1 + d_0 (mod 8). 3. Untuk mod 125, uji tiga digit langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 55.128, tiga digit akhir 128 memberi 4(1)+2(2)+8 = 16 ≡ 0 (mod 8) dan bersisa 3 mod 125. Latihan: uji keterbagian 9.000.376 oleh 8 dan 125.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dibahas untuk k &gt; 4 secara terpisah karena aturan umumnya sudah identik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kontras dengan ciri jumlah digit pada Bab 8 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tiga digit terakhir hanya berlaku untuk habis dibagi 8 tetapi tidak untuk mencari sisa mod 8.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat gabungan pembagi 2^k dan 5^k</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan uji 2, 4, 8, 5, 25, dan 125 sekaligus menentukan jumlah nol di ujung akhir bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi banyaknya angka nol di akhir hasil kali dari pasangan faktor 2 dan 5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan 10^k = 2^k × 5^k</li>
    <li>Mengapa nol di belakang ditentukan oleh min(v_2, v_5)</li>
    <li>Uji cepat pembagi 20, 40, dan 50</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bilangan berakhir dengan tepat k angka nol jika dan hanya jika 10^k | n namun 10^{k+1} ∤ n (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji pangkat tertinggi 2 dan 5 yang membagi bilangan. 2. Ambil nilai minimum keduanya untuk jumlah nol di akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil kali 125 × 16 = 2^4 × 5^3 memiliki min(4, 3) = 3 angka nol di akhir (yakni 2.000). Latihan: berapa nol di akhir 25 × 24 × 50?</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Legendre untuk faktorial besar berada di Rumpun 01/03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ciri habis-bagi Bab 7 dengan pembagi komposit Bab 10 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah angka 5 saja tanpa mengecek ketersediaan faktor 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Ciri habis dibagi tiga dan sembilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan ciri jumlah digit modulo 3 dan 9 beserta penerapan pengecekan aritmetika (casting out nines).</p>
  <details>
  <summary><h3>A. Mengapa 10^k ≡ 1 (mod 3 dan mod 9)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan satu fakta kongruensi sederhana yang melahirkan seluruh aturan jumlah digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan n ≡ Σ d_k (mod 3) dan n ≡ Σ d_k (mod 9) menggunakan sifat perpangkatan Bab 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10 ≡ 1 (mod 9) ⇒ 10^k ≡ 1 (mod 9)</li>
    <li>Implikasi langsung ke mod 3 karena 3 | 9</li>
    <li>Arah dua arah (jika dan hanya jika)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10^k ≡ 1 (mod 9) untuk seluruh k ≥ 0, maka n = Σ d_k·10^k ≡ Σ d_k (mod 9) dan (mod 3) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis n dalam ekspansi desimal. 2. Ganti setiap 10^k dengan 1. 3. Jumlahkan seluruh digit dan reduksi mod 9 atau mod 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 47.259, jumlah digitnya 4+7+2+5+9 = 27 ≡ 0 (mod 9), sehingga pasti habis dibagi 9 dan 3. Latihan: tentukan sisa pembagian 123.456.789 oleh 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pembagi 3 dan 9 di basis 10 (tidak untuk 7 atau 6 langsung).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat Bab 2 subbab C dan E secara langsung (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aturan jumlah digit juga berlaku untuk habis dibagi 6 atau 27.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan sisa pembagian dan digital root</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pengulangan penjumlahan digit hingga satu angka untuk menghitung sisa modulo 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian bilangan raksasa oleh 3 dan 9 dengan sangat cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi berulang jumlah digit (casting out nines)</li>
    <li>Mencoret pasangan digit yang berjumlah 9</li>
    <li>Perbedaan sisa 0 dengan digital root 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa pembagian n oleh 9 sama dengan jumlah digit berulangnya kecuali bila hasilnya 9 (yang berarti sisa 0) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Coret setiap digit 9 dan pasangan yang berjumlah 9. 2. Jumlahkan sisa digit yang belum tercoret. 3. Reduksi mod 9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 819.274, coret (8,1), 9, dan (2,7); tersisa hanya 4 sehingga 819.274 ≡ 4 (mod 9) dan ≡ 1 (mod 3). Latihan: hitung sisa mod 9 dari 987.654.321.123.</p>
  <h4>Batas Cakupan</h4>
  <p>Digital root hanya identitas mod 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan teknik pemeriksaan hasil hitung di subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan sisa pembagian oleh 9 sebagai angka 9.</p>
  </details>
  <details>
  <summary><h3>C. Metode casting out nines untuk mengaudit hitungan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kebenaran penjumlahan dan perkalian manual memakai kongruensi modulo 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan hitung aritmetika secara instan dengan uji modulo 9.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a × b = c benar, wajib (a mod 9)(b mod 9) ≡ c mod 9</li>
    <li>Keunggulan cepat mendeteksi salah satu digit</li>
    <li>Keterbatasan: tidak mendeteksi tukar posisi digit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksesuaian modulo 9 membuktikan hasil hitung pasti salah; kesesuaian mod 9 belum menjamin pasti benar (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung residu mod 9 tiap operan. 2. Lakukan operasi pada residunya. 3. Bandingkan dengan residu mod 9 jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji apakah 347 × 52 = 18.044 masuk akal mod 9: 347 ≡ 5, 52 ≡ 7, 5×7 = 35 ≡ 8; sedangkan 18.044 → 1+8+0+4+4 = 17 ≡ 8 (lolos cek). Latihan: tunjukkan apakah 412 × 39 = 16.078 lolos cek mod 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan kelipatan 9 (misalnya salah tukar urutan digit) tidak terdeteksi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ciri 11 di Bab 9 yang mampu mendeteksi tukar posisi (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan hitungan pasti 100% benar hanya karena lolos uji mod 9.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan ke pembagi 6, 12, 15, dan 18</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan ciri jumlah digit (3 atau 9) dengan ciri digit akhir (2, 4, atau 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji keterbagian oleh bilangan komposit melalui pasangan faktor yang saling prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>6 = 2 × 3, 12 = 4 × 3, 15 = 5 × 3, 18 = 2 × 9</li>
    <li>Mengapa 12 bukan 2 × 6 (tidak saling prima)</li>
    <li>Strategi mencari digit yang hilang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(a, b) = 1, berlaku (a·b) | n jika dan hanya jika a | n dan b | n (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan pembagi menjadi dua faktor saling prima. 2. Terapkan uji masing-masing faktor. 3. Simpulkan habis dibagi hasil kalinya hanya bila keduanya lolos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari digit a, b agar 4a5b habis dibagi 36 (= 4×9), cukup cek 4 | 5b (b = 2 atau 6) dan 9 | (9 + a + b). Latihan: tentukan semua pasangan (a, b) yang memenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip ini tidak langsung memberi sisa mod 36 tanpa Teorema Sisa Cina (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dan Bab 8 menuju aturan umum Bab 10 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji habis dibagi 12 dengan memeriksa habis dibagi 2 dan habis dibagi 6.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa jumlah digit gagal untuk 27</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan miskonsepsi bahwa 10^k selalu ≡ 1 (mod 27).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh tandingan sederhana bahwa 27 | Σd_k tidak setara dengan 27 | n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai 10^1 = 10, 10^2 = 100 ≡ 19, 10^3 = 1000 ≡ 1 (mod 27)</li>
    <li>Ciri nyata mod 27: jumlah blok tiga digit</li>
    <li>Pentingnya memeriksa dulu 10^k mod m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 1000 − 1 = 999 = 27 × 37, maka 10^3 ≡ 1 (mod 27) sehingga uji 27 memakai jumlah blok tiga digit (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji contoh 271 (jumlah digit 10) vs 1.000 (habis/tidak). 2. Bagi angka menjadi blok 3 digit dari kanan. 3. Jumlahkan blok-blok tersebut lalu cek mod 27.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan 999 habis dibagi 27 (jumlah digit = 27), tetapi 909 memiliki jumlah digit 18 bukan 27; sementara 1.000 − 1 = 999 habis dibagi 27. Latihan: uji keterbagian 1.026.027 oleh 27 memakai blok 3 digit.</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan ke pembagi 37 dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong ketelitian matematis sebelum masuk ke ciri 11 di Bab 9 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi aturan 3 dan 9 begitu saja ke seluruh pangkat 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ciri habis dibagi sebelas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan ciri jumlah bergantian digit modulo 11 dari fakta 10 ≡ −1 (mod 11).</p>
  <details>
  <summary><h3>A. Fakta 10^k ≡ (−1)^k (mod 11) dan bukti ciri 11</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jumlah bergantian tanda langsung dari sifat perpangkatan negatif satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan n ≡ d_0 − d_1 + d_2 − d_3 + ... (mod 11) secara utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10 ≡ −1 (mod 11)</li>
    <li>Pola tanda +, −, +, − dari kanan ke kiri</li>
    <li>Mengapa urutan dari kanan menentukan sisa yang tepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10 ≡ −1 (mod 11), maka n = Σ d_k·10^k ≡ Σ (−1)^k·d_k (mod 11) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri tanda (+) pada satuan d_0, (−) pada puluhan d_1, (+) pada ratusan d_2, dan seterusnya. 2. Jumlahkan seluruh suku bertanda. 3. Reduksi hasilnya ke 0..10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 91.827: (+7 − 2 + 8 − 1 + 9) = 21 ≡ 10 (mod 11). Sebaliknya 91.828 memberi 22 ≡ 0 (mod 11). Latihan: hitung sisa pembagian 123.456 oleh 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengambilan arah tanda dari kiri dapat membalik tanda sisa bila jumlah digit genap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7 dan Bab 8 sebagai ciri habis-bagi klasik utama (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai tanda (+) dari digit paling kiri sehingga sisa pembagiannya terbalik menjadi 11 − r.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung sisa negatif dan konversi ke residu kanonik</h3></summary>
  <p><strong>Catatan:</strong> Melatih kehati-hatian saat jumlah bergantian tanda menghasilkan angka negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah hasil negatif modulo 11 menjadi sisa sejati dalam rentang 0..10.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh jumlah bergantian negatif</li>
    <li>Penambahan kelipatan 11 hingga masuk 0..10</li>
    <li>Verifikasi balik lewat selisih dua jumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika jumlah bergantian menghasilkan S &lt; 0, maka sisa kanonik mod 11 adalah (S mod 11) ∈ {0, 1, ..., 10} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung S = (jumlah posisi ganjil dari kanan) − (jumlah posisi genap dari kanan). 2. Tambahkan 11 berulang kali bila S &lt; 0 hingga 0 ≤ S ≤ 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 19.283: (3+2+1) − (8+9) = 6 − 17 = −11 ≡ 0 (mod 11). Pada 19.285: 8 − 17 = −9 ≡ 2 (mod 11). Latihan: hitung sisa mod 11 untuk 90.909.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus hanya pada basis 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan penanganan residu negatif Bab 1 subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sisa pembagian 11 sebagai −9 alih-alih 2.</p>
  </details>
  <details>
  <summary><h3>C. Uji gabungan 11 dengan 2, 3, 4, 5, dan 9 (22, 33, 44, 55, 99)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat saling prima 11 terhadap semua pembagi kecil lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun syarat lengkap keterbagian oleh 33, 44, 55, dan 99.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi 99 = 9 × 11 (juga blok 2 digit karena 100 ≡ 1 mod 99)</li>
    <li>Pencarian dua digit hilang dengan sistem 2 persamaan</li>
    <li>Uji cepat 1001 = 7 × 11 × 13</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena gcd(11, k) = 1 untuk seluruh 1 ≤ k ≤ 10, keterbagian oleh 11k setara dengan lolos uji 11 dan uji k secara terpisah (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji faktor lain terlebih dahulu (misalnya digit akhir untuk 5 atau 4). 2. Terapkan jumlah bergantian untuk faktor 11. 3. Selesaikan nilai digit yang hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Agar 3a4b habis dibagi 55 (= 5×11), b harus 0 atau 5. Jika b = 0: (0+a)−(4+3) = a − 7 ≡ 0 (mod 11) ⇒ a = 7 (3740). Latihan: temukan solusi untuk b = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem kongruensi umum 3 modulus (lihat Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7, 8, dan 9 secara utuh (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan blok dua digit ketika menguji 11 (seharusnya berlaku untuk 99, bukan 11).</p>
  </details>
  <details>
  <summary><h3>D. Deteksi kesalahan tukar posisi digit (transposition error)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan uji modulo 11 dibanding modulo 9 dalam mendeteksi dua digit bertukar tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa menukar dua digit berbeda bersebelahan selalu mengubah residu modulo 11.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih akibat menukar d_i dan d_{i+1} adalah 9(d_{i+1} − d_i)</li>
    <li>Karena gcd(9, 11) = 1, selisih tak pernah 0 mod 11</li>
    <li>Alasan ISBN-10 memilih modulo 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menukar dua digit berbeda bersebelahan selalu mengubah nilai modulo 11 karena |d_{i+1} − d_i| ∈ {1..9} dan 11 ∤ 9(d_{i+1} − d_i) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih nilai baru minus lama. 2. Faktorkan sebagai 9·(d_baru − d_lama)·10^k. 3. Cek bahwa tidak habis dibagi 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1.234 salah diketik menjadi 1.324, selisihnya +90 ≡ +2 (mod 11) sehingga langsung tertangkap. Sebaliknya mod 9 memberi selisih 0. Latihan: cek apakah menukar posisi ke-1 dan ke-3 juga terdeteksi mod 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kesalahan tukar tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke aplikasi check digit Bab 6 subbab F (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kesalahan pengetikan termasuk tukar jarak jauh (d_i dengan d_{i+2}) pasti terdeteksi mod 11.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat palindrom berdigit genap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat klasik bahwa setiap palindrom berjumlah digit genap selalu habis dibagi 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan posisi tanda bergantian untuk membuktikan 11 | palindrom genap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi simetris memiliki paritas berbeda saat panjang genap</li>
    <li>Pasangan digit identik saling meniadakan</li>
    <li>Contoh tandingan untuk palindrom ganjil (121, 131)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada palindrom sepanjang 2k digit, setiap pasang digit sama berada di indeks j dan 2k−1−j yang berparitas berlawanan sehingga totalnya 0 mod 11 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis pasangan digit dari luar ke dalam. 2. Tunjukkan satu bertanda (+) dan pasangannya (−). 3. Simpulkan jumlah bergantian tepat 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 123.321: (+1−2+3−3+2−1) = 0, sehingga pasti habis dibagi 11. Sebaliknya palindrom ganjil 131 bersisa 10 mod 11. Latihan: tentukan palindrom 4 digit terkecil yang habis dibagi 33.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus hanya pada palindrom basis 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum merancang ciri habis-bagi baru Bab 10 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi sifat habis dibagi 11 ke semua palindrom termasuk berdigit ganjil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Menyusun ciri habis-bagi baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca metode umum membangun ciri habis-bagi untuk sebarang pembagi m seperti 7, 13, 37, dan 101.</p>
  <details>
  <summary><h3>A. Metode blok tiga digit untuk 7, 11, dan 13 (fakta 1001)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pemfaktoran 1001 = 7 × 11 × 13 untuk menguji tiga pembagi sekaligus dalam satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan jumlah bergantian blok tiga digit guna mencari sisa modulo 7, 11, dan 13.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10^3 = 1000 ≡ −1 (mod 1001)</li>
    <li>Pemotongan bilangan besar per 3 digit dari kanan</li>
    <li>Pengujian satu angka sisa untuk 7, 11, dan 13</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 1000 ≡ −1 (mod 7, 11, 13), bilangan N dengan blok tiga digit B_0, B_1, B_2, ... memenuhi N ≡ B_0 − B_1 + B_2 − ... (mod 1001) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan digit per tiga dari kanan (B_0 satuan-ratusan, B_1 ribuan, dst.). 2. Hitung jumlah bergantian B_0 − B_1 + B_2 − .... 3. Cari sisa hasil ringkas tersebut mod 7, 11, atau 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4.005.002: B_0 = 2, B_1 = 5, B_2 = 4 → 2 − 5 + 4 = 1, sehingga sekaligus bersisa 1 mod 7, 1 mod 11, dan 1 mod 13! Latihan: uji keterbagian 123.456.789 oleh 7 dan 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Paling efisien untuk bilangan ≥ 6 digit.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ide tanda bergantian Bab 9 ke blok tiga digit (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong blok tiga digit mulai dari kiri alih-alih dari kanan.</p>
  </details>
  <details>
  <summary><h3>B. Metode pemotongan digit akhir (osculator) untuk 7, 13, 17, 19</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan algoritma reduksi satu digit berulang berbasis invers 10 mod m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus uji potong-digit seperti n' = a − 2b untuk 7 dan n' = a + 2b untuk 19.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis n = 10a + b</li>
    <li>Cari k kecil sehingga 10k ≡ ±1 (mod m)</li>
    <li>Ekuivalensi m | (10a + b) ⇔ m | (a + k·b)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(m, 10) = 1, pilih k sehingga 10k ≡ 1 (mod m); maka m | (10a + b) jika dan hanya jika m | (a + kb) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari nilai k paling kecil (positif atau negatif) sehingga 10k ≡ 1 (mod m). 2. Ganti 10a + b dengan a + kb berulang kali. 3. Uji angka kecil terakhir terhadap m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 7, 10(−2) = −20 ≡ 1 (mod 7) sehingga aturan menjadi a − 2b. Uji 371: 37 − 2(1) = 35 (habis dibagi 7). Untuk m = 19, 10(2) = 20 ≡ 1 sehingga aturannya a + 2b. Latihan: turunkan aturan potong-digit untuk m = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji status habis/tidak, bukan sisa langsung tanpa melacak faktor pengali.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan invers perkalian Bab 5 ke pembuatan ciri baru (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai a − 2b untuk mencari sisa pembagian 7 secara langsung (sisa berubah karena dikali k).</p>
  </details>
  <details>
  <summary><h3>C. Ciri blok untuk 37, 99, 101, dan 999</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa mencari pangkat terkecil 10^r ≡ ±1 (mod m) melahirkan ciri blok super ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang aturan uji cepat bagi 37 (blok 3 digit jumlah) dan 101 (blok 2 digit bergantian).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>10^3 ≡ 1 (mod 37) karena 999 = 27×37</li>
    <li>10^2 ≡ −1 (mod 101) karena 101 = 100+1</li>
    <li>10^2 ≡ 1 (mod 99)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 10^r ≡ 1 (mod m), uji memakai jumlah blok r-digit; jika 10^r ≡ −1 (mod m), uji memakai jumlah bergantian blok r-digit (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan r kecil sehingga 10^r ≡ 1 atau −1 (mod m). 2. Kelompokkan digit per r dari kanan. 3. Jumlahkan atau selang-selingkan blok lalu reduksi mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 101: pada 234.522, blok 2 digit dari kanan adalah 22, 45, 23 → (+22 − 45 + 23) = 0 sehingga habis dibagi 101! Latihan: uji keterbagian 111.222.333 oleh 37.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak optimal bila orde 10 mod m sangat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pola Bab 8, Bab 9, dan subbab A dalam satu prinsip umum (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan tanda (+) untuk 101 dengan (−) untuk 99.</p>
  </details>
  <details>
  <summary><h3>D. Ciri habis-bagi pada basis b selain sepuluh</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa aturan 'jumlah digit' adalah sifat b−1 di basis mana pun, bukan keistimewaan angka 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang ciri habis dibagi b−1 dan b+1 untuk bilangan biner (b=2), oktal (b=8), atau heksadesimal (b=16).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di basis b, b ≡ 1 (mod b−1) dan b ≡ −1 (mod b+1)</li>
    <li>Uji habis dibagi 3 dan 5 di basis 16</li>
    <li>Uji habis dibagi 7 di basis 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada basis b, jumlah digit menentukan sisa mod (b−1) dan jumlah bergantian digit menentukan sisa mod (b+1) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti basis 10 dengan basis b. 2. Identifikasi b−1 (jumlah digit) dan b+1 (bergantian). 3. Evaluasi aturan untuk basis soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam heksadesimal (b = 16), bilangan 1A3₁₆ memiliki jumlah digit 1 + 10 + 3 = 14 ≡ 4 (mod 5) dan ≡ 14 (mod 15). Latihan: uji apakah (110110)₂ habis dibagi 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan konsep dasar basis umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan pembaca melampaui sistem desimal harian (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan 'jumlah digit untuk habis dibagi 9' pada bilangan berbasis biner atau oktal.</p>
  </details>
  <details>
  <summary><h3>E. Merancang ciri bagi bilangan komposit sebarang</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah menggabungkan faktor saling prima saat menguji pembagi seperti 28, 36, 45, 72, atau 88.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah pembagi m menjadi faktor pangkat prima p_i^{e_i} untuk diuji secara paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran prima m = ∏ p_i^{e_i}</li>
    <li>Contoh 72 = 8 × 9 dan 88 = 8 × 11</li>
    <li>Sifat: tidak boleh ada faktor bersama antar-uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m = ∏ p_i^{e_i}, berlaku m | n jika dan hanya jika p_i^{e_i} | n untuk setiap i (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan m ke pangkat prima. 2. Terapkan ciri termudah pada masing-masing pangkat prima. 3. Pastikan semua lulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Agar 62a8b habis dibagi 72 (= 8×9), cek 8 | a8b dulu lalu 9 | (16+a+b). Latihan: rancang strategi uji lengkap untuk pembagi 132 = 4×3×11.</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian sisa tunggal gabungan diserahkan ke Teorema Sisa Cina (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju tabel ringkas Bab 11 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah 72 menjadi 6 × 12 sehingga gagal menjamin keterbagian penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel ciri habis-bagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan referensi ringkas seluruh ciri habis-bagi dari m = 2 hingga m = 101 beserta contoh, validitas sisa, dan asal kongruensinya.</p>
  <details>
  <summary><h3>A. Tabel utama pembagi kecil 2 sampai 13</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun aturan, dasar kongruensi, dan status apakah aturan langsung memberi sisa sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode uji tercepat untuk setiap pembagi dari 2 hingga 13.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13</li>
    <li>Penanda 'sisa langsung' vs 'hanya status ya/tidak'</li>
    <li>Contoh angka teruji untuk tiap baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan berbasis residu 10^k langsung melestarikan sisa modulo m, sedangkan metode osculator hanya menjaga status keterbagian 0 mod m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari nilai pembagi m di kolom pertama. 2. Periksa apakah soal meminta sisa atau hanya status habis dibagi. 3. Terapkan prosedur yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 10.015 mod 11 dipakai jumlah bergantian (memberi sisa langsung 5), sedangkan uji potong 7 hanya cocok untuk menjawab ya/tidak. Latihan: pilih metode paling cepat untuk 5 pertanyaan sisa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembagi prima besar di atas 101.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh Bab 7–10 dalam satu lembar referensi (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai akhir aturan potong-digit osculator sebagai sisa pembagian sejati.</p>
  </details>
  <details>
  <summary><h3>B. Tabel pembagi pangkat kecil dan blok (25, 27, 37, 99, 101, 125)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan blok dua/tiga digit agar perhitungan panjang dapat diselesaikan dalam satu tarikan napas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencocokkan pembagi m dengan ukuran blok r serta tanda jumlah (+ atau ±).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok potong kanan: 4, 8, 25, 125</li>
    <li>Kelompok jumlah blok: 9, 27, 37, 99</li>
    <li>Kelompok bergantian blok: 11, 13, 101</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi ciri blok bergantung pada kecilnya nilai r sehingga 10^r ≡ ±1 (mod m) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kelas aturan dari tabel. 2. Potong digit dari kanan sesuai lebar blok r. 3. Evaluasi jumlah atau jumlah bergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 99, 10^2 ≡ 1 sehingga 123.453 → 12 + 34 + 53 = 99 (habis dibagi 99). Latihan: uji 456.789 oleh 99 dan 101 menggunakan tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagi seperti 17 dan 19 lebih efisien memakai osculator.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A dengan pembagi berdigit dua–tiga (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua aturan blok memakai tanda selang-seling.</p>
  </details>
  <details>
  <summary><h3>C. Tabel pembagi komposit penting (12, 15, 18, 22, 33, 36, 45, 72, 88, 99)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan pemfaktoran saling prima standar untuk soal olimpiade dan tes masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada pemilihan pasangan faktor yang berbagi FPB &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar pemecahan baku pangkat prima</li>
    <li>Urutan uji paling menghemat kerja (digit akhir dahulu)</li>
    <li>Peringatan faktor tidak saling prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pemecahan m = a·b sah sebagai uji keterbagian gabungan jika dan hanya jika gcd(a, b) = 1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih baris pembagi m. 2. Uji faktor digit akhir terlebih dahulu untuk menyempitkan kandidat digit. 3. Selesaikan dengan uji jumlah digit/bergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 88 = 8 × 11, cek tiga digit akhir agar habis dibagi 8 sebelum menguji jumlah bergantian mod 11. Latihan: susun strategi uji terbaik untuk 198 = 2 × 9 × 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinasi lebih dari tiga faktor prima diuraikan dengan langkah identik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan terpadu pada Bab 14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji 36 dengan syarat habis dibagi 6 dan 6.</p>
  </details>
  <details>
  <summary><h3>D. Tabel residu 10^k untuk pembagi 2 hingga 19</h3></summary>
  <p><strong>Catatan:</strong> Memberikan matriks nilai 10^0..10^6 mod m agar pembaca dapat menurunkan sendiri aturan baru kapan saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca siklus pangkat 10 mod m langsung dari tabel dan membentuk rumus ciri khusus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola berhenti di 0 untuk 2, 4, 5, 8</li>
    <li>Pola periodik murni untuk gcd(m, 10) = 1</li>
    <li>Koefisien berbobot untuk uji cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pada rumus ciri habis-bagi selalu sama dengan residu terkecil mutlak 10^k mod m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca baris pembagi m dari k = 0..5. 2. Kalikan digit d_k dengan residu tersebut. 3. Jumlahkan dan reduksi mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baris m = 7 memuat [1, 3, 2, −1, −3, −2] sehingga n ≡ d_0 + 3d_1 + 2d_2 − d_3 − 3d_4 − 2d_5 (mod 7). Latihan: tulis rumus serupa untuk baris m = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga 6 posisi pangkat untuk kepraktisan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alat mandiri melampaui hafalan tabel (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca koefisien dari kiri ke kanan alih-alih mulai dari satuan d_0.</p>
  </details>
  <details>
  <summary><h3>E. Panduan cepat memilih teknik: langsung vs blok vs osculator</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca menentukan alat tercepat berdasarkan panjang digit dan jenis pertanyaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih strategi yang paling sedikit langkah hitungnya untuk soal tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan pendek (&lt;5 digit): bagi langsung</li>
    <li>Bilangan sangat panjang: ciri blok 2–3 digit</li>
    <li>Soal digit hilang: kombinasi uji akhir + jumlah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan teknik yang tepat memangkas waktu hitung sekaligus menurunkan risiko galat aritmetika (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lihat banyak digit n dan nilai m. 2. Bila diminta sisa, pilih metode yang melestarikan sisa. 3. Gunakan osculator hanya bila soal menanyakan habis atau tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari sisa 824 dibagi 7, pembagian langsung 824 = 7×117 + 5 jauh lebih cepat daripada membuat blok 3 digit. Latihan: pilih teknik terbaik untuk empat soal contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab referensi sebelum katalog kesalahan umum Bab 12 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus panjang pada bilangan kecil yang mudah dibagi mental.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas enam kesalahan konsep dan hitung paling sering muncul pada aritmetika modulo dan ciri habis-bagi.</p>
  <details>
  <summary><h3>A. Pencoretan faktor bersama tanpa membagi modulus</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan paling sering terjadi saat membagi kedua ruas kongruensi dengan bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan mengoreksi kesalahan pencoretan ilegal pada langkah aljabar modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh salah: 2x ≡ 6 (mod 10) ⇒ x ≡ 3 (mod 10)</li>
    <li>Solusi hilang akibat tidak membagi modulus dengan gcd</li>
    <li>Perbaikan: x ≡ 3 (mod 5) ⇒ 3 atau 8 (mod 10)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = gcd(c, m) &gt; 1, membagi kedua ruas oleh c wajib diikuti pembagian modulus m oleh d (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selalu d = gcd(c, m) sebelum mencoret. 2. Bila d &gt; 1, perbarui modulus ke m/d. 3. Daftar seluruh d solusi yang berbeda mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 2x ≡ 6 (mod 10), solusi sah mod 10 bukan hanya 3, melainkan 3 dan 8 karena 2×8 = 16 ≡ 6 (mod 10). Latihan: temukan solusi yang hilang bila seseorang menulis 3x ≡ 9 (mod 12) ⇒ x ≡ 3 (mod 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori umum banyak solusi linier diuraikan lengkap pada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingat kembali aturan Bab 2 subbab D (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua solusi bisa dicari cukup dengan satu pembagian biasa.</p>
  </details>
  <details>
  <summary><h3>B. Mereduksi eksponen modulo m</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa sifat kongruensi berlaku pada basis dan hasil, bukan pada pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh tandingan cepat untuk membantah klaim a^k ≡ a^(k mod m) (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah kaprah: 2^10 mod 10 = 2^0 mod 10 = 1</li>
    <li>Nilai benar: 2^10 = 1024 ≡ 4 (mod 10)</li>
    <li>Kapan eksponen boleh direduksi (siklus / φ(m))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum a^k ≢ a^(k mod m) (mod m); eksponen direduksi modulo panjang siklus L atau φ(m) saat gcd(a, m) = 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji contoh kecil seperti 2^5 mod 5 (= 2) vs 2^0 mod 5 (= 1). 2. Cari panjang siklus pangkat dulu sebelum mereduksi eksponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = 7, 3^7 mod 7 = 3 sedangkan 3^(7 mod 7) = 3^0 = 1. Perhatikan hanya 3^6 ≡ 1 (mod 7) yang benar. Latihan: beri satu contoh tandingan lagi untuk m = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam Teorema Euler ada di Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peringatan Bab 1 subbab E dengan Bab 6 subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat pangkat sama persis dengan sifat perkalian biasa.</p>
  </details>
  <details>
  <summary><h3>C. Mengira ab ≡ 0 (mod m) selalu berarti a ≡ 0 atau b ≡ 0</h3></summary>
  <p><strong>Catatan:</strong> Membongkar ketergantungan pada 'sifat hasil kali nol' yang hanya berlaku di bilangan prima atau real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan sifat hasil kali nol gagal beserta contoh pembagi nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berlaku jika m prima (Lemma Euclid)</li>
    <li>Gagal jika m komposit</li>
    <li>Pentingnya memeriksa apakah m prima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika m komposit m = u·v (1 &lt; u, v &lt; m), maka u·v ≡ 0 (mod m) meski u ≢ 0 dan v ≢ 0 (mod m) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa dulu apakah modulus m prima. 2. Bila komposit, carilah kemungkinan faktor m terpecah di antara a dan b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (x − 2)(x − 3) ≡ 0 (mod 6), selain x = 2 dan 3, nilai x = 0 (memberi (−2)(−3)=6≡0) dan x = 5 juga menjadi solusi! Latihan: cari seluruh solusi (x − 1)(x − 4) ≡ 0 (mod 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep integral domain dibahas pada aljabar abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan pembagi nol Bab 3 subbab E dengan penyelesaian persamaan (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya dua akar untuk persamaan kuadrat modulo bilangan komposit.</p>
  </details>
  <details>
  <summary><h3>D. Salah memaknai sisa negatif dan arah tanda ciri 11</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan dua kesalahan sepele namun fatal pada soal sisa pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi sisa negatif ke 0..m−1 dan selalu memulai tanda ciri 11 dari satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa negatif −3 mod 7 seharusnya 4</li>
    <li>Tanda ciri 11 mulai (+) di satuan paling kanan</li>
    <li>Pengecekan cepat dengan angka dua digit kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sisa kanonik r wajib dipenuhi 0 ≤ r &lt; m, dan indeks satuan selalu berpangkat 10^0 = +1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika hasil negatif, tambahkan m sampai non-negatif. 2. Selalu uji tanda ciri 11 pada angka 12: (+2 − 1) = +1 (benar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bilangan 25 mod 11: dari kanan (+5 − 2) = 3 (benar, 25 = 2×11+3); bila keliru dari kiri (+2 − 5) = −3 ≡ 8 (salah!). Latihan: cek 100 mod 11 dengan kedua arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh soal sisa pembagian bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1 subbab C dan Bab 9 subbab A (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada angka negatif sebagai jawaban akhir soal pilihan ganda.</p>
  </details>
  <details>
  <summary><h3>E. Memecah pembagi komposit menjadi faktor tak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan uji 12 lewat 2 &amp; 6 atau uji 36 lewat 6 &amp; 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih pasangan faktor ber-FPB 1 serta memberi contoh tandingan bagi yang gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gagal: 18 habis dibagi 2 dan 6 tetapi tidak habis dibagi 12</li>
    <li>Contoh gagal: 12 habis dibagi 6 dan 6 tetapi tidak habis dibagi 36</li>
    <li>Solusi: gunakan pemfaktoran prima m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Implemen gabungan (a | n dan b | n) ⇒ (a·b | n) berlaku hanya bila gcd(a, b) = 1; secara umum hanya menjamin lcm(a, b) | n (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gcd(a, b). 2. Bila gcd &gt; 1, pecah ulang menjadi pangkat prima. 3. Pastikan seluruh faktor saling prima berpasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Angka 18 lolos uji 2 dan uji 6, namun lcm(2, 6) = 6 bukan 12 sehingga 12 ∤ 18. Latihan: buat contoh bilangan yang lolos uji 4 dan 6 sekaligus tetapi tidak habis dibagi 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep FPB dan KPK dirujuk ke Rumpun 01.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketepatan aplikasi Bab 10 subbab E (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan lcm(a, b) dengan a·b tanpa memeriksa faktor persekutuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan sifat kongruensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi rangkaian latihan terhitung dan pembuktian pendek untuk memperkokoh penguasaan sifat dasar kongruensi.</p>
  <details>
  <summary><h3>A. Latihan konversi dan evaluasi sisa bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran menemukan residu terkecil tak negatif dari ekspresi penjumlahan, pengurangan, dan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa kanonik modulo m untuk 5 ekspresi campuran bertanda negatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanganan −a mod m</li>
    <li>Reduksi sebelum perkalian</li>
    <li>Verifikasi silang dengan definisi m | (a − b)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat a dan m &gt; 0, ada tepat satu r ∈ {0, ..., m−1} sehingga a ≡ r (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah setiap suku negatif ke residu 0..m−1. 2. Kerjakan operasi. 3. Reduksi hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung (−19 × 23 + 47) mod 7: (−19 ≡ 2), (23 ≡ 2), (47 ≡ 5) → 2×2 + 5 = 9 ≡ 2 (mod 7). Latihan: hitung (−100 × 17 − 25) mod 9 dan (14 − 53)^2 mod 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan invers pecahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1–2 ke latihan mandiri (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tanda minus terlewat saat mengalikan dua residu negatif.</p>
  </details>
  <details>
  <summary><h3>B. Latihan penyederhanaan aturan pencoretan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan membagi faktor bersama sekaligus menyesuaikan modulus dengan gcd(c, m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan lima kongruensi linier sederhana ke bentuk modulus terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung gcd(c, m) sebelum mencoret</li>
    <li>Daftar semua solusi ekuivalen mod m awal</li>
    <li>Verifikasi tiap solusi dengan substitusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ca ≡ cb (mod m) ⇔ a ≡ b (mod m / gcd(c, m)) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek d = gcd(c, m). 2. Bagi a, b oleh c dan m oleh d. 3. Tulis daftar lengkap d solusi mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10x ≡ 15 (mod 25): d = gcd(10, 25) = 5; bagi 5 menjadi 2x ≡ 3 (mod 5) → x ≡ 4 (mod 5), yakni 4, 9, 14, 19, 24 (mod 25). Latihan: selesaikan 6x ≡ 12 (mod 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan yang dapat dicoret langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 subbab D dengan pengantar Buku 07 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu solusi x ≡ 4 padahal soal meminta semua solusi mod 25.</p>
  </details>
  <details>
  <summary><h3>C. Latihan pembuktian sifat kuadrat dan kubik modulo kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan uji kasus kelas residu (mod 3, 4, 8, 9) untuk membuktikan klaim umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema keterbagian dan ketidakmungkinan solusi memakai analisis modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>n² mod 4 ∈ {0, 1}</li>
    <li>n² mod 3 ∈ {0, 1}</li>
    <li>n³ mod 9 ∈ {0, 1, 8}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis per kelas residu memeriksa seluruh kemungkinan tanpa celah dengan cukup menguji m nilai representatif (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih modulus kecil yang paling membatasi nilai pangkat. 2. Susun tabel nilai r dan r^k mod m. 3. Simpulkan apakah target muncul di tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan tidak ada bilangan bulat x, y yang memenuhi x² + y² = 403: karena 403 ≡ 3 (mod 4), sementara jumlah dua kuadrat mod 4 hanya mungkin 0, 1, atau 2. Latihan: buktikan x² − 3y² = 2 tidak punya solusi bulat (gunakan mod 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar metode bukti modulo sebelum persamaan Diophantine Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3 subbab D secara langsung (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih modulus terlalu besar tanpa memanfaatkan sifat khusus pangkat.</p>
  </details>
  <details>
  <summary><h3>D. Latihan sifat sistem residu lengkap dan tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengujian himpunan SRL/SRT serta penghitungan jumlah elemennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi himpunan SRL/SRT tak baku dan menghitung φ(m) kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keunikan kelas residu</li>
    <li>Penggunaan transformasi ar + b</li>
    <li>Perhitungan cepat jumlah elemen SRL/SRT</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi ar + b mempertahankan SRL bila gcd(a, m) = 1; ar mempertahankan SRT bila gcd(a, m) = 1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi tiap elemen mod m. 2. Hitung FPB tiap elemen bila menguji SRT. 3. Gunakan rumus jumlah untuk memeriksa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan {1, 3, 5, 7, 9, 11} bukan SRT mod 12 (karena 3 dan 9 berbagi faktor 3 dengan 12). Latihan: tentukan semua bilangan ganjil k ∈ {1..15} sehingga {k, 2k, ..., 10k} adalah SRL mod 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencarian akar primitif.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4 dan Bab 5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua himpunan bilangan prima selalu otomatis menjadi SRT.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji sifat polinomial P(a) ≡ P(b) (mod m)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aplikasi sifat polinomial dalam membuktikan tidak adanya akar bulat suatu suku banyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan evaluasi P(0)..P(m−1) mod m untuk membuktikan persamaan polinomial tak punya akar bulat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi memilih m kecil agar P(r) selalu tak nol mod m</li>
    <li>Uji P(x) = x² + 1 mod 4</li>
    <li>Kesimpulan logis: tak ada akar mod m ⇒ tak ada akar di ℤ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(x) ∈ ℤ[x] memiliki akar bulat x₀, maka P(x₀) ≡ 0 (mod m) wajib berlaku untuk semua m ≥ 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih modulus kecil m (misalnya 2, 3, 4, atau 5). 2. Evaluasi P(r) mod m untuk semua r ∈ {0..m−1}. 3. Jika tak ada yang menghasilkan 0, maka P tidak memiliki akar bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P(x) = x² − x + 1, evaluasi mod 2 memberi P(0) ≡ 1 dan P(1) ≡ 1 (keduanya tak nol), sehingga P tak mungkin punya akar bulat! Latihan: buktikan x³ − x + 1 = 0 tidak memiliki akar bulat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberikan kondisi perlu, bukan kondisi cukup bagi keberadaan akar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan ciri habis-bagi pada Bab 14 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pasti ada akar bulat hanya karena P(r) ≡ 0 (mod m) punya solusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan ciri habis-bagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur mencari sisa, menentukan digit hilang, dan memvalidasi pembagi komposit.</p>
  <details>
  <summary><h3>A. Latihan menentukan digit hilang dari syarat 3, 9, dan 11</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan persamaan linier kecil dari aturan jumlah digit dan jumlah bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan seluruh nilai digit a ∈ {0..9} agar bilangan memenuhi keterbagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat rentang digit 0 ≤ a ≤ 9</li>
    <li>Pengecualian digit terdepan a ≠ 0</li>
    <li>Uji multi-solusi pada pembagi 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap digit hilang a wajib memenuhi 0 ≤ a ≤ 9 (dan a ≥ 1 bila berada di posisi paling depan) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan ciri habis-bagi untuk membentuk kongruensi pada a. 2. Selesaikan a modulo m. 3. Saring semua nilai yang jatuh di {0..9}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Agar 5a7 habis dibagi 3: 12 + a ≡ 0 (mod 3) ⇒ a ∈ {0, 3, 6, 9}. Agar 5a7 habis dibagi 11: (7+5)−a = 12 − a ≡ 0 (mod 11) ⇒ a = 1. Latihan: cari semua a sehingga 7a42 habis dibagi 9 dan 11 masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi di luar rentang 0..9 wajib ditolak.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 dan Bab 9 secara langsung (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan semua solusi ketika pembagi adalah 3 (hanya memberi satu digit).</p>
  </details>
  <details>
  <summary><h3>B. Latihan dua digit hilang pada pembagi komposit (36, 45, 72, 88)</h3></summary>
  <p><strong>Catatan:</strong> Melatih strategi menyelesaikan syarat digit akhir dulu baru syarat jumlah/bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan semua pasangan digit (a, b) yang memenuhi keterbagian oleh m komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan ke dua faktor saling prima</li>
    <li>Penyaringan cepat nilai b di posisi satuan</li>
    <li>Pencatatan seluruh pasangan solusi yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemecahan m = u·v dengan gcd(u, v) = 1 memungkinkan penyelesaian bertahap satu digit per langkah (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji faktor digit akhir untuk membatasi b. 2. Untuk setiap b kandidat, selesaikan persamaan a dari faktor kedua. 3. Pastikan semua pasangan dicek ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4a6b habis dibagi 45 (= 5×9): b ∈ {0, 5}. Bila b = 0: 10+a ≡ 0 (mod 9) ⇒ a = 8 (4860). Bila b = 5: 15+a ≡ 0 (mod 9) ⇒ a = 3 (4365). Latihan: cari semua pasangan (a, b) agar 2a5b habis dibagi 36.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada maksimal dua digit yang hilang.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 10 subbab E dan Bab 11 subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu kasus b = 0 dan lupa memeriksa kasus b = 5.</p>
  </details>
  <details>
  <summary><h3>C. Latihan ciri blok tiga digit untuk 7, 11, 13, dan 37</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemotongan angka panjang menjadi blok tiga digit guna menjawab keterbagian dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian bilangan 9–12 digit oleh 7, 11, 13, dan 37.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan blok dari kanan</li>
    <li>Jumlah bergantian untuk 7, 11, 13</li>
    <li>Jumlah biasa untuk 37 dan 27</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>1000 ≡ −1 (mod 7, 11, 13) dan 1000 ≡ 1 (mod 27, 37) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan digit per 3 dari kanan. 2. Evaluasi jumlah blok (atau bergantian). 3. Reduksi hasilnya terhadap pembagi target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 105.210.105: blok dari kanan 105, 210, 105. Jumlah bergantian = 105 − 210 + 105 = 0, sehingga langsung habis dibagi 7, 11, sekaligus 13! Latihan: cari sisa 999.001.003 oleh 7, 13, dan 37.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak optimal bagi angka kurang dari 5 digit.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 10 subbab A dan C (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah biasa alih-alih selang-seling saat menguji 7 dan 13.</p>
  </details>
  <details>
  <summary><h3>D. Latihan validasi hasil hitung menggunakan casting out nines &amp; elevens</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan gabungan uji mod 9 dan mod 11 sebagai penyaring cepat kesalahan aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kebenaran operasi kali dan kuadrat besar tanpa menghitung ulang penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek mod 9 mendeteksi selisih digit</li>
    <li>Cek mod 11 mendeteksi tukar posisi bersebelahan</li>
    <li>Keputusan pasti salah vs mungkin benar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi uji mod 9 dan mod 11 setara dengan pemeriksaan modulo 99 karena gcd(9, 11) = 1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi kedua faktor dan hasil mod 9. 2. Ulangi mod 11. 3. Jika salah satu gagal, hasil hitung dipastikan salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji 123 × 456 = 56.088: mod 9 → 6×6=36≡0 dan 56088→27≡0; mod 11 → 2×5=10 dan 8−8+0−6+5=−1≡10 (keduanya lolos). Latihan: uji apakah 234 × 567 = 132.768 benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Masih tidak menangkap kesalahan kelipatan 99.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 8 subbab C dan Bab 9 subbab D (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lolos cek mod 99 memberi jaminan mutlak 100%.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan ciri habis-bagi pada basis bukan sepuluh</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan logika kongruensi untuk sistem biner, oktal, dan heksadesimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun aturan dan menguji keterbagian pada basis 2, 8, dan 16.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji mod 3 pada basis 2 (jumlah bergantian)</li>
    <li>Uji mod 7 pada basis 8 (jumlah digit)</li>
    <li>Uji mod 17 pada basis 16 (jumlah bergantian)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di basis b, aturan b−1 dan b+1 bersifat universal di seluruh sistem posisi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai basis b. 2. Evaluasi jumlah digit (untuk b−1) atau bergantian (untuk b+1). 3. Reduksi mod pembagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan biner 100101₂ memberi jumlah bergantian dari kanan: (+1−0+1−0+0−1) = 1, sehingga bersisa 1 mod 3 (cek desimal: 37 = 3×12+1). Latihan: uji apakah (2F1)₁₆ habis dibagi 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada basis bilangan bulat b ≥ 2.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 10 subbab D menuju soal cerita Bab 15 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah huruf A–F heksadesimal menjadi nilai 10–15 saat menjumlah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita sisa pembagian barang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah kontekstual pengepakan barang, pembagian rata, dan jadwal kerja menjadi model kongruensi.</p>
  <details>
  <summary><h3>A. Menerjemahkan narasi pengepakan menjadi kalimat kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengubahan kalimat sehari-hari ('tersisa r barang', 'kurang k barang') menjadi bentuk x ≡ r (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kalimat kongruensi tepat dari soal cerita pengepakan kotak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Frasa 'tersisa r' ⇒ x ≡ r (mod m)</li>
    <li>Frasa 'kurang k' ⇒ x ≡ −k ≡ m−k (mod m)</li>
    <li>Pemilihan variabel tunggal x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila x barang dibagi rata dalam kotak isi m menyisakan r, maka x ≡ r (mod m) dengan 0 ≤ r &lt; m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan x sebagai jumlah total barang. 2. Identifikasi ukuran kotak m dan sisa r (atau kekurangan −k). 3. Tulis kongruensi dalam rentang 0..m−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika jeruk dimasukkan ke kantong isi 12 ternyata kurang 3 buah untuk mengisi penuh kantong terakhir, maka x ≡ −3 ≡ 9 (mod 12). Latihan: tuliskan kongruensi untuk tiga frasa pembagian buku.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas pemecahan sistem multi-kongruensi (lihat Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 subbab D ke soal cerita operasional (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'kurang 3 buah mod 12' sebagai x ≡ 3 (mod 12) alih-alih 9.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung sisa hasil penggabungan beberapa kiriman</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi sifat aditif dan multiplikatif saat menghitung sisa gabungan tumpukan barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan sisa total setelah menggabungkan beberapa peti berisi barang tanpa menjumlahkan semuanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan sisa tiap jenis peti</li>
    <li>Pengurangan sisa barang rusak atau retur</li>
    <li>Penerapan modulo pada total kemasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa dari Σ n_i·q_i modulo m sama dengan (Σ n_i·(q_i mod m)) mod m (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari sisa per satu jenis kotak. 2. Kalikan dengan banyaknya kotak. 3. Jumlahkan dan reduksi kembali modulo m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gudang menerima 15 peti isi 100 botol dan 8 peti isi 75 botol, lalu mengemas ulang per dus isi 12: 100≡4, 75≡3, maka 15(4)+8(3) = 84 ≡ 0 (mod 12) — tidak ada sisa! Latihan: hitung sisa jika 2 peti isi 75 botol batal dikirim.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala dimensi fisik dus.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2 subbab A–B dalam situasi logistik (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jumlah peti dan hanya menjumlahkan isi per peti.</p>
  </details>
  <details>
  <summary><h3>C. Mencari jumlah barang terkecil atau terbesar di rentang tertentu</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerjemahan kelas residu [r]_m ke batas bawah dan atas inventaris nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan bilangan terkecil dan terbesar dalam selang [A, B] yang memenuhi x ≡ r (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis solusi umum x = km + r</li>
    <li>Mencari k minimum dan k maksimum dengan pertidaksamaan</li>
    <li>Memeriksa apakah ujung selang termasuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam interval [A, B], nilai x = km + r dicari melalui k ∈ [⌈(A−r)/m⌉, ⌊(B−r)/m⌋] (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x = km + r. 2. Substitusi ke A ≤ km + r ≤ B. 3. Hitung batas k bulat lalu kalikan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu stok antara 200 dan 250 barang memenuhi x ≡ 5 (mod 12). Maka 195/12 ≤ k ≤ 245/12 ⇒ 16,25 ≤ k ≤ 20,42 ⇒ k ∈ {17, 18, 19, 20}, memberi terkecil 209 dan terbesar 245. Latihan: cari banyaknya bilangan sah antara 100 dan 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu syarat kongruensi tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pembatasan rentang bagi Buku 08 Bab 10 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan batas bawah k ke bawah sehingga nilai x jatuh di bawah A.</p>
  </details>
  <details>
  <summary><h3>D. Masalah pembagian shift, jadwal obat, dan pemeliharaan mesin</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aritmetika modulo untuk menentukan kapan jadwal rutin berikutnya jatuh pada hari/jam target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tanggal atau jam terjadinya pengulangan berkala menggunakan kongruensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi selang jam/hari ke modulo 24 atau modulo 7</li>
    <li>Pemanfaatan KPK bila ada dua siklus bersamaan</li>
    <li>Uji validasi dengan penjumlahan manual singkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kejadian berperiode a dan b yang mulai serentak akan bertemu kembali tepat pada kelipatan lcm(a, b) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat periode masing-masing jadwal. 2. Hitung lcm(a, b) untuk pertemuan bersama. 3. Ambil modulo 7 (atau 24) untuk menentukan nama hari/jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin A diservis tiap 6 hari dan mesin B tiap 8 hari; keduanya bertemu tiap lcm(6,8) = 24 hari. Jika pertemuan terakhir hari Rabu, berikutnya jatuh pada 24 ≡ 3 hari setelah Rabu, yakni Sabtu. Latihan: tentukan hari pertemuan keempat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan pergeseran libur nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan analogi siklus Bab 1 subbab D (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan 6×8 = 48 tanpa membagi dengan gcd(6, 8) = 2.</p>
  </details>
  <details>
  <summary><h3>E. Audit kejanggalan klaim sisa pembagian</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan mendeteksi soal cerita mustahil yang bertentangan dengan sifat keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sebuah cerita pembagian tidak mungkin terjadi melalui kontradiksi modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa lebih besar dari pembagi</li>
    <li>Dua syarat ber-FPB &gt; 1 yang saling bertentangan</li>
    <li>Pemeriksaan paritas sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada x yang memenuhi sekaligus x ≡ r_1 (mod m_1) dan x ≡ r_2 (mod m_2) bila r_1 ≢ r_2 (mod gcd(m_1, m_2)) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari d = gcd(m_1, m_2). 2. Cek apakah r_1 dan r_2 memiliki sisa sama mod d. 3. Bila berbeda, simpulkan tidak ada solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang pedagang mengaku stoknya bersisa 2 saat dibagi 4 dan bersisa 3 saat dibagi 6. Karena gcd(4, 6) = 2, pernyataan pertama menuntut stok genap sedangkan pernyataan kedua menuntut ganjil — mustahil! Latihan: periksa klaim bersisa 1 mod 6 dan bersisa 4 mod 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan syarat konsistensi penuh dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi transisi mulus menuju pembahasan taksiran sisa besar Bab 16 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari angka terus-menerus tanpa memeriksa paritas atau gcd lebih dulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir sisa besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum strategi menemukan sisa pembagian bilangan berpangkat raksasa, faktorial, dan jumlah deret panjang modulo m.</p>
  <details>
  <summary><h3>A. Strategi bertahap: reduksi basis, cari ±1, lalu siklus</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan berpikir standar sebelum melakukan pengkuadratan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan soal a^n mod m secara hemat langkah tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas 1: reduksi basis mod m</li>
    <li>Prioritas 2: cari pangkat kecil k sehingga a^k ≡ ±1</li>
    <li>Prioritas 3: gunakan siklus atau pengkuadratan biner</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memanfaatkan a^k ≡ 1 (mod m) memangkas eksponen n menjadi n mod k secara sah (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi a mod m. 2. Uji a^2, a^3, a^4 mencari 1 atau −1. 3. Bila tak cepat muncul, jalankan pengkuadratan biner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 10^100 mod 7: karena 10 ≡ 3 dan 3^3 = 27 ≡ −1 (mod 7), maka 3^6 ≡ 1. Karena 100 = 6·16 + 4, diperoleh 3^4 = 81 ≡ 4 (mod 7). Latihan: hitung 5^200 mod 13 dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Fermat/Euler penuh baru diperkenalkan pada Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 2 dan Bab 6 secara praktis (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengkuadratkan angka besar sebelum mencoba pangkat kecil penghasil ±1.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir sisa pembagian jumlah pangkat panjang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemanfaatan pola siklus untuk mereduksi deret Σ a^k mod m dalam hitungan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian jumlah deret seperti 1 + 2 + 2^2 + ... + 2^100 modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan suku sepanjang periode siklus L</li>
    <li>Mengevaluasi jumlah satu blok penuh</li>
    <li>Mengurus sisa suku terakhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila a^k mod m berperiode L dengan jumlah satu periode S, maka N blok penuh menyumbang N·S mod m (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan sisa suku-suku awal hingga berulang. 2. Hitung panjang periode L dan jumlah satu periode S. 3. Kelompokkan total suku menjadi q·L + r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S = 1 + 3 + 3^2 + ... + 3^99 mod 10: siklus pangkat 3 berpanjang 4 yaitu (3, 9, 7, 1) berjumlah 20 ≡ 0 (mod 10). Mulai dari 3^1 hingga 3^99 terdapat 24 blok penuh dan 3 suku sisa (3+9+7 = 19), sehingga S ≡ 1 + 24(0) + 19 = 20 ≡ 0 (mod 10). Latihan: hitung (1 + 7 + 7^2 + ... + 7^50) mod 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup deret tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis siklus Bab 6 subbab C (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung suku awal pangkat nol (a^0 = 1) saat membagi panjang deret.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir sisa faktorial dan jumlah faktorial</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa semua suku n! otomatis kongruen 0 modulo m begitu n ≥ m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa pembagian 1! + 2! + ... + 100! modulo m dengan memangkas suku besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Begitu k ≥ m, m | k! sehingga k! ≡ 0 (mod m)</li>
    <li>Bahkan lebih awal saat m komposit (misalnya 4 | 4!)</li>
    <li>Evaluasi hanya suku-suku kecil di awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap m ≥ 1, seluruh faktorial k! dengan k ≥ m habis dibagi m sehingga tidak menyumbang sisa modulo m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan k terkecil sehingga m | k!. 2. Coret seluruh suku dari k! ke atas. 3. Jumlahkan dan reduksi suku-suku kecil tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari (1! + 2! + ... + 100!) mod 10: karena 5! = 120 ≡ 0 (mod 10), cukup hitung 1!+2!+3!+4! = 1+2+6+24 = 33 ≡ 3 (mod 10)! Latihan: hitung (1! + 2! + ... + 50!) mod 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Wilson untuk (p−1)! mod p dibahas pada Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat aditif Bab 2 pada faktorial besar (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemangkasan faktorial selalu menunggu k = m padahal untuk m = 12 cukup berhenti di 4! = 24.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung sisa dengan memecah modulus menjadi faktor saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal sisa mod 15 atau mod 100 dengan menghitung dua modulus kecil terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan faktorisasi m = u·v untuk memverifikasi sisa tanpa angka besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung x mod u dan x mod v secara terpisah</li>
    <li>Cek kandidat kecil di bawah m yang memenuhi keduanya</li>
    <li>Persiapan intuitif Teorema Sisa Cina</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu x mod (u·v) ditentukan secara tunggal oleh pasangan (x mod u, x mod v) bila gcd(u, v) = 1 (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah m menjadi dua faktor saling prima kecil. 2. Cari sisa pada masing-masing faktor. 3. Cocokkan angka tunggal 0..m−1 yang memenuhi keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2^100 mod 15: mod 3 → (−1)^100 = 1; mod 5 → 2^4 ≡ 1 ⇒ 2^100 ≡ 1. Angka tunggal 0..14 yang ≡ 1 mod 3 dan mod 5 adalah 1! Latihan: cari 3^50 mod 14 memakai mod 2 dan mod 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma umum banyak modulus dibahas lengkap di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 langsung menuju Teorema Sisa Cina di Buku 08 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba metode ini saat kedua faktor belum saling prima.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat memperkirakan sisa menggunakan binomial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemakaian ekspansi (km ± r)^n ≡ (±r)^n (mod m) secara langsung dan efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa pangkat bilangan dekat kelipatan m dengan teorema binomial sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis a = km ± 1</li>
    <li>Pemangkasan semua suku kelipatan m atau m^2</li>
    <li>Penggunaan mod m^2 bila perlu dua digit akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam (km + r)^n, seluruh suku kecuali r^n memuat faktor km sehingga (km + r)^n ≡ r^n (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah basis menjadi kelipatan m ditambah sisa kecil. 2. Bila mencari mod m^2, simpan dua suku terakhir saja: r^n + n·(km)·r^{n−1}. 3. Reduksi akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 11^10 mod 100 = (10 + 1)^10: hanya dua suku akhir yang tidak habis dibagi 100, yaitu 1 + 10·10 = 101 ≡ 1 (mod 100). Latihan: hitung dua angka terakhir dari 21^20.</p>
  <h4>Batas Cakupan</h4>
  <p>Ekspansi penuh lebih dari dua suku jarang diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis pola angka terakhir Bab 18 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang suku n·(km)·r^{n−1} saat modulusnya adalah m^2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kongruensi dan penomoran berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau penerapan nyata kongruensi dalam penomoran kursi, kode transaksi, kalender berulang, dan penyusunan tabel modular.</p>
  <details>
  <summary><h3>A. Pola penomoran kursi, rak, dan antrean berulang</h3></summary>
  <p><strong>Catatan:</strong> Memetakan label bernomor urut ke baris dan kolom menggunakan hasil bagi dan sisa modulo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan baris serta kolom suatu nomor tiket atau ID tanpa menggambar denah penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks mulai 0 vs mulai 1 (off-by-one)</li>
    <li>Rumus kolom = ((n−1) mod C) + 1</li>
    <li>Pemetaan bolak-balik (snake numbering)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kisi berisi C kolom bernomor mulai 1, nomor n terletak di baris ⌊(n−1)/C⌋ + 1 dan kolom ((n−1) mod C) + 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangkan 1 dari n agar cocok dengan indeks 0..C−1. 2. Hitung sisa mod C. 3. Tambahkan kembali 1 untuk posisi kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aula berisi 8 kursi per baris, kursi nomor 53 memiliki 52 = 6×8 + 4, sehingga berada di baris 7 kolom 5. Latihan: tentukan posisi kursi nomor 100 bila satu baris berisi 12 kursi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penomoran tidak seragam antar-baris memerlukan penjumlahan kumulatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1 subbab C pada sistem informasi praktis (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan 1 sehingga nomor kelipatan C tertulis berada di kolom 0.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan hari dan siklus kalender Gregorian sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perhitungan modulo 7 untuk menghitung selisih hari antar-tanggal dalam satu tahun atau lintas tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nama hari suatu tanggal dari tanggal acuan dengan menghitung total hari modulo 7.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahun biasa: 365 ≡ 1 (mod 7)</li>
    <li>Tahun kabisat: 366 ≡ 2 (mod 7)</li>
    <li>Akumulasi selisih bulan mod 7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tahun biasa menggeser hari tanggal yang sama maju 1 hari (mod 7), dan setiap tahun kabisat maju 2 hari (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu tanggal patokan yang diketahui harinya. 2. Hitung jumlah hari biasa dan kabisat yang terlewati. 3. Reduksi total geseran modulo 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 Januari 2025 jatuh pada Rabu, maka 1 Januari 2026 bergeser +1 menjadi Kamis, 1 Januari 2027 bergeser +1 menjadi Jumat, 1 Januari 2028 bergeser +1 menjadi Sabtu, dan 1 Januari 2029 bergeser +2 (karena melewati 29 Februari 2028) menjadi Senin. Latihan: hitung hari 17 Agustus bila 1 Januari diketahui Rabu (tahun bukan kabisat).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan abad kabisat (habis dibagi 400 vs 100) dicatat sebagai batas cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan aplikasi kalender Bab 15 subbab D (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan 1 hari ekstra sesudah 29 Februari pada tahun kabisat.</p>
  </details>
  <details>
  <summary><h3>C. Kode hash sederhana dan distribusi ember (bucketing)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemakaian fungsi h(x) = x mod m untuk menempatkan data ke m wadah memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa memilih m prima membantu mengurangi benturan (collision) pada data berpola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pemetaan h(k) = k mod m</li>
    <li>Arti benturan dua kunci berbeda ber-residu sama</li>
    <li>Mengapa m genap/kelipatan 10 buruk untuk ID berakhiran seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kunci k_1 dan k_2 mengalami benturan dalam tabel hash modulo m jika dan hanya jika k_1 ≡ k_2 (mod m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih modulus m (utamakan prima). 2. Hitung h(k) = k mod m tiap kunci. 3. Tandai pasangan kunci yang masuk ke ember sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seluruh ID transaksi berakhir angka 0, memilih m = 10 menumpuk 100% data ke ember 0. Mengganti ke m = 11 menyebarkan kunci ke seluruh ember. Latihan: petakan kunci {15, 26, 37, 48, 52} ke dalam hash mod 11 dan hitung jumlah benturan.</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi kriptografi hash (SHA-256) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sistem residu Bab 3–4 dengan komputasi dasar (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih m = 10 atau 100 untuk data bernomor kelipatan genap.</p>
  </details>
  <details>
  <summary><h3>D. Sandi geser Caesar sebagai aplikasi aritmetika mod 26</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh klasik enkripsi dan dekripsi yang seluruhnya bertumpu pada penjumlahan dan pengurangan mod 26.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan enkripsi dan dekripsi pesan pendek dengan fungsi C ≡ P + k (mod 26).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan A=0, B=1, ..., Z=25</li>
    <li>Enkripsi C ≡ P + k (mod 26) dan dekripsi P ≡ C − k (mod 26)</li>
    <li>Kerentanan terhadap pengujian semua 25 kunci</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sandi Caesar merupakan pergeseran linear pada SRL modulo 26 dengan kunci k ∈ {1, ..., 25} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah huruf ke angka 0..25. 2. Tambah k lalu ambil mod 26. 3. Ubah angka balik ke huruf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan kunci k = 3, huruf 'Y' (24) menjadi (24+3) mod 26 = 1 ('B'), dan 'Z' (25) menjadi 2 ('C'). Latihan: dekripsi kata 'KHOOR' untuk kunci k = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Sandi modern RSA membutuhkan teorema Euler (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi menarik dari pergeseran SRL Bab 4 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pemetaan A=1..Z=26 sehingga huruf Z menjadi 0 yang tak terpetakan.</p>
  </details>
  <details>
  <summary><h3>E. Penjadwalan round-robin turnamen menggunakan kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan cara menyusun jadwal pertandingan yang adil sehingga setiap tim bertemu tepat sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pasangan pertandingan antar-tim bernomor 0..n−1 dengan aritmetika modulo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pasangan (i + j) ≡ 2r (mod n−1) untuk putaran r</li>
    <li>Tim bayangan (bye) bila jumlah tim ganjil</li>
    <li>Jaminan keadilan pertemuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n genap, menyandingkan tim dengan kongruensi modulo n−1 menghasilkan n−1 putaran tanpa benturan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan 1 tim tetap di kursi khusus. 2. Putar n−1 tim sisanya memakai pergeseran +1 mod (n−1). 3. Pasangkan tim yang berhadapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turnamen 6 tim (0..5), putaran ke-r memasangkan tim 5 dengan r, dan sisa tim dengan pasangan yang berjumlah 2r mod 5. Latihan: susun jadwal lengkap 3 putaran pertama untuk 4 tim.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kendala jarak geografis kandang-tandang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi penomoran menuju kajian kasus akhir Bab 18 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulo n alih-alih modulo n−1 sehingga muncul tim yang melawan dirinya sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pola angka terakhir suatu pangkat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu penyelidikan lengkap satu, dua, dan pola siklus angka terakhir dari barisan pangkat a^n untuk seluruh digit 0–9.</p>
  <details>
  <summary><h3>A. Katalog siklus angka terakhir (mod 10) untuk semua digit 0–9</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta lengkap panjang periode dan daftar digit akhir bagi seluruh 10 kemungkinan basis satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan digit 0–9 ke periode 1, periode 2, dan periode 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode 1: {0, 1, 5, 6}</li>
    <li>Periode 2: {4, 9}</li>
    <li>Periode 4: {2, 3, 7, 8}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua n ≥ 1 dan setiap basis d ∈ {0..9}, berlaku d^{n+4} ≡ d^n (mod 10) karena 4 = lcm(1, 2, 4) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi basis ke digit satuan d. 2. Tentukan apakah n = 0 (kasus khusus) atau n ≥ 1. 3. Ambil residu eksponen dalam siklus panjang 4 (ganti sisa 0 dengan 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh digit akhir pangkat 8 berulang dalam siklus [8, 4, 2, 6]; karena 2026 mod 4 = 2, maka 8^2026 berakhir angka 4. Latihan: buktikan mengapa 2^n untuk n ≥ 1 tidak pernah berakhir 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan d^{n+4} ≡ d^n hanya sah untuk n ≥ 1 (bukan n = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh analisis siklus Bab 6 subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan n mod 4 = 0 menjadi 2^0 = 1 alih-alih 2^4 = 6.</p>
  </details>
  <details>
  <summary><h3>B. Penyelidikan menyeluruh pola d^n mod 100 (dua digit terakhir)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas kajian dari satu digit akhir menjadi pola dua digit terakhir untuk basis ganjil dan genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan siklus dua digit terakhir bagi pangkat 2, 3, 5, dan 7.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat 5 (n ≥ 2) selalu berakhir 25</li>
    <li>Pangkat 7 berperiode 4: 07, 49, 43, 01</li>
    <li>Pangkat 3 berperiode 20 dan pangkat 2 berperiode 20 (mulai n=2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap basis a yang saling prima terhadap 100, berlaku a^20 ≡ 1 (mod 100) sehingga periode dua digit akhir selalu membagi 20 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah basis habis dibagi 2 atau 5. 2. Untuk pangkat 7, gunakan siklus pendek 4. 3. Untuk pangkat 3 atau 2, reduksi eksponen mod 20 (hati-hati n ≥ 2 bagi pangkat 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena 7^4 = 2401 ≡ 1 (mod 100), dua digit terakhir dari 7^2025 adalah 7^1 = 07, sedangkan 7^2026 adalah 49. Latihan: tentukan dua digit terakhir dari 3^403 dan 5^99.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti teoretis fungsi Carmichael λ(100) = 20 berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 6 subbab D dan Bab 16 subbab E (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan praperiode n = 1 saat menerapkan siklus periode 20 pada 2^n mod 100.</p>
  </details>
  <details>
  <summary><h3>C. Pola angka terakhir pada menara pangkat (a^(b^c) mod 10)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi eksponen bertingkat dengan terlebih dahulu mencari nilai b^c mod 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung angka terakhir menara pangkat seperti 7^(7^7) atau 3^(2^100) secara rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi basis luar mod 10</li>
    <li>Reduksi eksponen tengah b^c mod 4 (karena periode ≤ 4)</li>
    <li>Penanganan kasus sisa 0 menjadi eksponen 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menentukan a^(b^c) mod 10 (dengan b^c ≥ 1), cukup hitung e = b^c mod 4 (bila 0 ganti 4), lalu evaluasi a^e mod 10 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi a mod 10. 2. Hitung b^c mod 4. 3. Ganti hasil 0 dengan 4 bila b^c &gt; 0. 4. Hitung a^e mod 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 7^(7^7) mod 10: karena 7 ≡ −1 (mod 4), maka 7^7 ≡ (−1)^7 = −1 ≡ 3 (mod 4), sehingga 7^(7^7) ≡ 7^3 = 343 ≡ 3 (mod 10). Latihan: hitung angka terakhir dari 3^(3^3) dan 2^(9^99).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk modulus luar 10 (untuk mod 100 perlu mod 20 di tingkat kedua).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan sifat bertahap Bab 16 dengan pola siklus subbab A (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen tengah b^c modulo 10 alih-alih modulo 4.</p>
  </details>
  <details>
  <summary><h3>D. Menyelidiki angka terakhir jumlah pangkat 1^k + 2^k + ... + 9^k</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi sifat simetri digit akhir saat sembilan digit pertama dipangkatkan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk k ganjil, jumlah 1^k + 2^k + ... + 9^k selalu berakhir angka 5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan d^k + (10−d)^k ≡ d^k − d^k = 0 (mod 10) saat k ganjil</li>
    <li>Tersisa suku tengah 5^k ≡ 5 (mod 10)</li>
    <li>Perhitungan kasus k genap (misalnya k = 2 dan k = 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ganjil, d^k + (10 − d)^k ≡ 0 (mod 10) sehingga Σ_{d=1}^9 d^k ≡ 5^k ≡ 5 (mod 10) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan (1,9), (2,8), (3,7), (4,6). 2. Cek tanda (−1)^k. 3. Jumlahkan hasilnya bersama 5^k mod 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 3: 1+8+7+4+5+6+3+2+9 = 45 ≡ 5 (mod 10). Untuk k = 2: 1+4+9+6+5+6+9+4+1 = 45 ≡ 5 (mod 10), sedangkan k = 4 memberi 1+6+1+6+5+6+1+6+1 = 33 ≡ 3 (mod 10). Latihan: hitung angka terakhir untuk k = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup jumlah pangkat hingga n besar (memakai formula Faulhaber).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan simetri pasangan Bab 5 subbab E dengan kajian digit akhir (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua pangkat genap juga selalu menghasilkan digit akhir 5.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan temuan kajian kasus dan transisi ke Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan seluruh perangkat kongruensi yang telah dikuasai sekaligus mengantar ke persamaan kongruensi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan sifat dasar, sistem residu, ciri habis-bagi, dan siklus pangkat sebagai bekal Buku 07.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar kompetensi tuntas di Buku 06</li>
    <li>Mengapa menyelesaikan ax ≡ b (mod m) menjadi langkah logis berikutnya</li>
    <li>Penghubung ke Algoritma Euclid Diperluas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan kongruensi, aturan pencoretan bersyarat, dan invers modulo menjadi prasyarat langsung bagi persamaan kongruensi linier ax ≡ b (mod m) pada Buku 07 (Rosen, 2011; Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kembali tabel ciri Bab 11 dan daftar kesalahan Bab 12. 2. Pastikan seluruh konsep invers Bab 5 dikuasai. 3. Lanjutkan ke teknik penyelesaian sistematis pada Buku 07.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kita sudah mengetahui bahwa 15·7 ≡ 1 (mod 26), langkah berikut di Buku 07 adalah menyelesaikan persamaan umum seperti 15x ≡ 19 (mod 26) secara sistematis. Latihan: prediksi satu solusi dari 15x ≡ 19 (mod 26) dengan mengalikan kedua ruas oleh 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum solusi jamak (dibahas penuh di Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 06 dan menjadi jembatan langsung menuju Buku 07 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke Teorema Sisa Cina tanpa menguasai penyelesaian satu kongruensi linier.</p>
  </details>
</details>

<section>
<h2>Daftar Pustaka</h2>
<ul>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill. ISBN 978-0-07-338314-9. https://www.mheducation.com/highered/product/elementary-number-theory-burton.html</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-0-471-62546-9. https://books.google.com/books/about/An_Introduction_to_the_Theory_of_Numbers.html?id=V52HIcKguJ4C</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (6th ed.). Pearson / Addison-Wesley. ISBN 978-0-321-50031-1.</li>
</ul>
</section>
