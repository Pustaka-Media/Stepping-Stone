<h1>Kongruensi: Sifat, Sistem Residu, dan Ciri Habis-Bagi</h1>

<p>Cetak biru ini merancang buku <strong>Kongruensi: Sifat, Sistem Residu, dan Ciri Habis-Bagi</strong> (Buku 06, Cabang 12. Teori Bilangan, Rumpun 02. Kongruensi dan Teorema Sisa). Buku ini membangun fondasi lengkap aritmetika modular tingkat S1: definisi dan sifat ekuivalensi kongruensi, partisi kelas residu, sistem residu lengkap (SRL) dan tereduksi (SRT), tabel operasi dan kuadrat berulang, pembuktian ciri habis-bagi untuk 2–37 serta 99 dan 1001, daftar kesalahan umum, latihan terpadu, aplikasi digit cek barcode/ISBN, serta kajian kasus penentuan angka terakhir pangkat raksasa.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Konsep dasar keterbagian, algoritma pembagian, dan FPB berada pada Buku 01–05. Persamaan kongruensi linier ax ≡ b (mod m) dibahas pada Buku 07, sedangkan Teorema Sisa Tiongkok umum berada pada Buku 08. Teorema Fermat, Euler, dan fungsi aritmetik berada pada Rumpun 03.</p>

<h2>Daftar Bab Buku 06</h2>
<ol>
<li>Bab 1: Gagasan kongruensi (6 subbab)</li>
<li>Bab 2: Sifat kongruensi (5 subbab)</li>
<li>Bab 3: Kelas residu (5 subbab)</li>
<li>Bab 4: Sistem residu lengkap (6 subbab)</li>
<li>Bab 5: Sistem residu tereduksi (5 subbab)</li>
<li>Bab 6: Aritmetika modulo (5 subbab)</li>
<li>Bab 7: Ciri habis dibagi dua dan lima (5 subbab)</li>
<li>Bab 8: Ciri habis dibagi tiga dan sembilan (5 subbab)</li>
<li>Bab 9: Ciri habis dibagi sebelas (5 subbab)</li>
<li>Bab 10: Menyusun ciri habis-bagi baru (6 subbab)</li>
<li>Bab 11: Tabel ciri habis-bagi (5 subbab)</li>
<li>Bab 12: Kesalahan umum kongruensi (5 subbab)</li>
<li>Bab 13: Latihan sifat kongruensi (6 subbab)</li>
<li>Bab 14: Latihan ciri habis-bagi (5 subbab)</li>
<li>Bab 15: Soal cerita sisa pembagian barang (5 subbab)</li>
<li>Bab 16: Menaksir sisa besar (6 subbab)</li>
<li>Bab 17: Kongruensi dan penomoran berulang (5 subbab)</li>
<li>Bab 18: Kajian kasus pola angka terakhir suatu pangkat (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kongruensi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan relasi kongruensi modulo m sebagai cara sistematis mengelompokkan bilangan bulat berdasarkan sisa pembagiannya yang sama.</p>

  <details>
  <summary><h3>A. Definisi a ≡ b (mod m) melalui keterbagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan arti a kongruen b modulo m menggunakan definisi keterbagian m | (a − b).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat modulus m adalah bilangan bulat positif (m ≥ 1)</li>
    <li>Kesetaraan a ≡ b (mod m) ⇔ m | (a − b)</li>
    <li>Arti geometris sebagai jarak kelipatan m pada garis bilangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan m bilangan bulat positif. Bilangan bulat a disebut kongruen terhadap b modulo m, ditulis a ≡ b (mod m), jika m membagi habis selisih a − b (yakni a − b = k·m untuk suatu k ∈ ℤ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kongruensi: hitung selisih a − b lalu periksa apakah hasilnya habis dibagi m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>17 ≡ 5 (mod 12) karena 17 − 5 = 12 habis dibagi 12. Sebaliknya −3 ≡ 9 (mod 12) karena −3 − 9 = −12 juga habis dibagi 12. Namun 17 ≢ 6 (mod 12) sebab 11 tidak habis dibagi 12. Latihan: uji apakah 43 ≡ 11 (mod 8) dan −15 ≡ 6 (mod 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas definisi dan pengujian dasar; persamaan kongruensi linier berada di Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep keterbagian Buku 01–02 ke bahasa modular. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira a dan b wajib positif untuk dapat diuji kongruensinya modulo m.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan kongruensi dengan sisa algoritma pembagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa a ≡ b (mod m) jika dan hanya jika a dan b meninggalkan sisa yang sama saat dibagi m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma pembagian a = q·m + r dengan 0 ≤ r &lt; m</li>
    <li>Sifat a ≡ r (mod m)</li>
    <li>Pencarian residu nonnegatif terkecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a = q_1 m + r_1 dan b = q_2 m + r_2 dengan 0 ≤ r_1, r_2 &lt; m, maka a ≡ b (mod m) tepat ketika r_1 = r_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menemukan sisa kanonik dari bilangan negatif a, tambahkan kelipatan positif m terkecil hingga hasilnya jatuh di [0, m−1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 7: 53 = 7(7) + 4 → 53 ≡ 4 (mod 7); −10 = (−2)(7) + 4 → −10 ≡ 4 (mod 7). Maka 53 ≡ −10 (mod 7). Latihan: tentukan residu nonnegatif terkecil untuk −37 mod 9 dan 100 mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya bilangan bulat; kongruensi polinomial berada pada buku aljabar lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan algoritma pembagian Buku 01 ke aritmetika modulo Bab 6. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis sisa pembagian −10 dibagi 7 sebagai −3 alih-alih 4 pada residu nonnegatif [0, 6].</p>

  </details>

  <details>
  <summary><h3>C. Analogi jam dinding dan fenomena siklik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan hitungan jam (mod 12), hari dalam pekan (mod 7), dan sudut lingkaran (mod 360) ke dalam notasi kongruensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jam 10 ditambah 5 jam = jam 3 (mod 12)</li>
    <li>Hari ke-100 setelah Senin (mod 7)</li>
    <li>Menghubungkan intuisi sehari-hari dengan rumus formal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fenomena berulang dengan periode m dimodelkan alami oleh kongruensi modulo m karena setiap kelipatan m mengembalikan posisi ke titik awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah pergeseran maju/mundur sebanyak d langkah menjadi t_akhir ≡ t_awal ± d (mod m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sekarang hari Rabu (3): 100 hari lagi adalah 3 + 100 = 103 ≡ 5 (mod 7) karena 103 = 14(7) + 5 → hari Jumat! Latihan: jam 22:00 ditambah 47 jam menunjukkan pukul berapa dalam sistem 24 jam (mod 24)?</p>

  <h4>Batas Cakupan</h4>
  <p>Analogi siklik dasar; jadwal gabungan multi-periode berada di Buku 08 (Teorema Sisa Tiongkok).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pintu aplikasi Bab 17. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan mod 12 untuk menentukan pukul 00:00 tanpa mengonversi 0 menjadi 12.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan notasi '≡ (mod m)' dan operator '%'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan relasi ekuivalensi matematika a ≡ b (mod m) dari operasi pemrograman a mod m yang menghasilkan satu sisa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>a ≡ b (mod m) bernilai benar/salah (relasi)</li>
    <li>a mod m menghasilkan bilangan tunggal di {0, ..., m−1}</li>
    <li>Perilaku tanda negatif pada operator % di bahasa pemrograman tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi a ≡ b (mod m) menghubungkan dua bilangan bulat yang bersisa sama, sedangkan fungsi residu (a mod m) memetakan a ke tepat satu nilai r ∈ {0, 1, ..., m−1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menulis '(a mod m) = b' bila yang dimaksud adalah relasi kongruensi; gunakan tanda tiga garis ≡.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kita benar menulis 27 ≡ 15 (mod 12) karena keduanya bersisa 3, tetapi salah bila menulis 27 mod 12 = 15 (nilai 27 mod 12 adalah 3). Latihan: ubah tiga pernyataan campur aduk menjadi notasi relasi ≡ atau nilai mod yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya klarifikasi notasi dasar; kode pemrograman berada di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketepatan penulisan di seluruh Bab 2 hingga Bab 18. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda ≡ dan = sehingga muncul kalimat keliru seperti 17 ≡ 5 mod 12 = 2.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menguji pasangan kongruensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengujian benar/salah pada enam pasangan bilangan bulat termasuk bilangan negatif dan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji langsung lewat m | (a − b)</li>
    <li>Uji lewat kesamaan sisa algoritma pembagian</li>
    <li>Verifikasi kasus m = 1 (semua bilangan saling kongruen)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m = 1, setiap bilangan bulat a dan b memenuhi 1 | (a − b), sehingga semua bilangan kongruen modulo 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode tercepat: bila selisih mudah dihitung, pakai m | (a−b); bila angka besar, cari sisa masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji: 121 ≡ 1 (mod 10) benar (120 = 12×10); −23 ≡ 17 (mod 8) benar (−40 = −5×8); 30 ≡ 12 (mod 7) salah (18 tak habis dibagi 7). Latihan: uji 2026 ≡ 1 (mod 9) dan −50 ≡ 20 (mod 14).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengujian definisi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembuktian sifat aljabar Bab 2. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa tanda negatif saat mengurangkan b negatif: a − (−b) = a + b.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah modulus m dapat diganti faktornya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat bahwa kongruensi modulo m selalu menurunkan kongruensi modulo d untuk setiap pembagi positif d | m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi a ≡ b (mod m) dan d | m ⇒ a ≡ b (mod d)</li>
    <li>Arah sebaliknya tidak berlaku secara umum</li>
    <li>Aplikasi cepat memeriksa sisa terhadap 2, 3, 4, atau 6 dari mod 12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika m | (a − b) dan d | m, maka menurut transitivitas keterbagian d | (a − b), sehingga a ≡ b (mod d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pembagi positif d dari m untuk menarik kesimpulan kongruensi lebih lemah secara instan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 29 ≡ 5 (mod 12) dan 4 | 12, otomatis 29 ≡ 5 ≡ 1 (mod 4) dan 29 ≡ 5 ≡ 2 (mod 3). Sebaliknya 9 ≡ 5 (mod 4) tetapi 9 ≢ 5 (mod 12). Latihan: tarik semua kongruensi turunan dari 53 ≡ 17 (mod 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan cepat; penyederhanaan modulus persamaan dibahas di Buku 07 Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 01 (transitivitas bagi) ke Bab 2 buku ini. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap a ≡ b (mod 4) sudah cukup untuk menyimpulkan a ≡ b (mod 12).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sifat kongruensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan dan menerapkan sifat ekuivalensi (refleksif, simetris, transitif), kelestarian terhadap penjumlahan, pengurangan, perkalian, perpangkatan, serta aturan pencoretan (cancellation) bersyarat.</p>

  <details>
  <summary><h3>A. Sifat ekuivalensi: refleksif, simetris, transitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketiga aksioma relasi ekuivalensi bagi relasi kongruensi modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Refleksif: a ≡ a (mod m)</li>
    <li>Simetris: a ≡ b ⇒ b ≡ a (mod m)</li>
    <li>Transitif: a ≡ b dan b ≡ c ⇒ a ≡ c (mod m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu relasi disebut relasi ekuivalensi bila bersifat refleksif, simetris, dan transitif. Sifat ini mempartisi ℤ menjadi kelas residu saling lepas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bukti 1 baris berbasis m | (a − a), m | −(a − b), dan m | [(a − b) + (b − c)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 31 ≡ 10 (mod 7) dan 10 ≡ −4 (mod 7), transitivitas langsung memberi 31 ≡ −4 (mod 7) tanpa membagi 31 dengan 7 ulang. Latihan: tuliskan bukti formal sifat simetris menggunakan a − b = k·m.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bilangan bulat modulo m.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan partisi kelas residu Bab 3. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat transitif tetap berlaku walau kedua kongruensi memiliki modulus m berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Kesesuaian terhadap tambah, kurang, dan kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kongruensi dapat dijumlahkan, dikurangkan, dan dikalikan ruas demi ruas pada modulus sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>a ≡ b dan c ≡ d ⇒ a ± c ≡ b ± d (mod m)</li>
    <li>a ≡ b dan c ≡ d ⇒ a·c ≡ b·d (mod m)</li>
    <li>Trik aljabar ac − bd = a(c − d) + d(a − b)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi penjumlahan, pengurangan, dan perkalian bersifat terdefinisi baik (well-defined) terhadap relasi kongruensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi setiap suku ke residu terkecil (termasuk residu negatif kecil seperti −1 atau −2) sebelum mengalikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 98 × 103 (mod 10): karena 98 ≡ −2 dan 103 ≡ 3, maka 98×103 ≡ (−2)(3) = −6 ≡ 4 (mod 10). Jauh lebih cepat daripada mengalikan 10.094! Latihan: hitung (47 × 82 + 19) mod 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembagian umum tanpa syarat FPB.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung seluruh Bab 6–10. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua kongruensi dengan modulus berbeda (misal mod 5 dan mod 7) secara langsung.</p>

  </details>

  <details>
  <summary><h3>C. Sifat perpangkatan a^k ≡ b^k (mod m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan induksi matematika atas sifat perkalian untuk menurunkan aturan pangkat pada basis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>a ≡ b (mod m) ⇒ a^k ≡ b^k (mod m) untuk k ≥ 1</li>
    <li>Peringatan: TIDAK berlaku mereduksi pangkat k mod m secara langsung!</li>
    <li>Trik memakai basis −1 saat a ≡ −1 (mod m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang bilangan bulat k ≥ 1, mereduksi basis a mod m mempertahankan nilai a^k mod m, tetapi mereduksi eksponen k mod m secara umum salah!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi basis terlebih dahulu (misal 13 ≡ −1 mod 7), baru pangkatkan dengan k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 13^{2026} (mod 7): karena 13 ≡ −1 (mod 7), maka 13^{2026} ≡ (−1)^{2026} = 1 (mod 7)! Sebaliknya 2^5 = 32 ≡ 2 (mod 5), tetapi 2^{5 mod 5} = 2^0 = 1 ≠ 2! Latihan: hitung 17^{99} (mod 6) dan 19^{40} (mod 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi eksponen menggunakan Teorema Fermat/Euler berada di Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci hitung cepat Bab 16 dan Bab 18. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen k modulo m alih-alih mereduksi basisnya.</p>

  </details>

  <details>
  <summary><h3>D. Hukum pencoretan (cancellation) bersyarat FPB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ac ≡ bc (mod m) ⇔ a ≡ b (mod m / gcd(c, m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencoretan penuh hanya sah jika gcd(c, m) = 1</li>
    <li>Jika d = gcd(c, m) &gt; 1, modulus wajib dibagi d</li>
    <li>Contoh tandingan kegagalan pencoretan naif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan d = gcd(c, m). Maka a·c ≡ b·c (mod m) setara dengan a ≡ b (mod m/d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mencoret faktor bersama c dari kedua ruas, hitung d = gcd(c, m) lalu perbarui modulus menjadi m/d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 12 (mod 9): d = gcd(6, 9) = 3, sehingga mencoret 6 menghasilkan x ≡ 2 (mod 3), BUKAN x ≡ 2 (mod 9)! Cek: x = 2, 5, 8 semuanya memenuhi 6x ≡ 12 (mod 9). Latihan: sederhanakan 4x ≡ 12 (mod 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pencoretan faktor pengali bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan paling fatal di Bab 12 dan Buku 07. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor bersama c seperti pada aljabar real tanpa membagi modulus dengan gcd(c, m).</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat pembuktian sifat dan pencoretan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat perkalian, pangkat, dan pencoretan pada tiga masalah pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat polinomial: a ≡ b ⇒ P(a) ≡ P(b) (mod m)</li>
    <li>Pencoretan saat gcd(c, m) = 1 vs. &gt; 1</li>
    <li>Pemanfaatan residu −1 dan +1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena polinomial koefisien bulat P(x) hanya tersusun dari tambah, kurang, kali, dan pangkat, berlaku P(a) ≡ P(b) (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan basis tereduksi ke polinomial atau periksa FPB sebelum mencoret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P(x) = 3x² − 5x + 2, karena 10 ≡ 1 (mod 9), maka P(10) = 252 ≡ P(1) = 0 (mod 9) — inilah benih ciri habis dibagi 9! Latihan: sederhanakan 15a ≡ 35 (mod 20) dengan hukum pencoretan tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sifat dasar sebelum kelas residu Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani sifat aljabar menuju ciri habis-bagi Bab 8–9. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui modulus saat mencoret faktor 5 pada 15a ≡ 35 (mod 20).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kelas residu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan partisi bilangan bulat ℤ menjadi m kelas ekuivalensi yang disebut kelas residu modulo m ([a]_m) serta sifat himpunan ℤ_m.</p>

  <details>
  <summary><h3>A. Pengertian kelas residu [a]_m sebagai himpunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan anggota kelas residu [a]_m = {a + k·m | k ∈ ℤ} dan membedakan wakil dari kelasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi [a]_m atau ā untuk himpunan semua bilangan kongruen a mod m</li>
    <li>Setiap bilangan bulat termasuk tepat satu kelas</li>
    <li>Banyaknya kelas residu berbeda mod m adalah tepat m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas residu dari a modulo m adalah himpunan [a]_m = {x ∈ ℤ | x ≡ a (mod m)} = {..., a − m, a, a + m, ...}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendaftar anggota [a]_m, ambil wakil terkecil r ∈ [0, m−1] lalu tambahkan kelipatan m ke kiri dan kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 4: [0]_4 = {..., −4, 0, 4, 8, ...}, [1]_4 = {..., −3, 1, 5, 9, ...}, [2]_4 = {..., −2, 2, 6, ...}, [3]_4 = {..., −1, 3, 7, ...}. Perhatikan [1]_4 = [5]_4 = [−3]_4. Latihan: tuliskan 5 anggota dari [2]_6 termasuk dua bilangan negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada himpunan kelas residu; struktur grup/gelanggang abstrak dibahas di aljabar abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan akibat langsung sifat ekuivalensi Bab 2A. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap [1]_4 dan [5]_4 adalah dua kelas residu yang berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Sifat partisi: saling lepas dan gabungan penuh ℤ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dua kelas residu [a]_m dan [b]_m selalu identik atau saling lepas (disjoint).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika [a]_m ∩ [b]_m ≠ ∅, maka [a]_m = [b]_m</li>
    <li>Gabungan seluruh m kelas tepat sama dengan ℤ</li>
    <li>Hubungan dengan kongruensi genap/ganjil (mod 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partisi membagi ℤ menjadi tepat m 'keranjang' tanpa tumpang tindih dan tanpa bilangan yang tertinggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan [a]_m = [b]_m, cukup tunjukkan satu anggota bersama c ∈ [a]_m ∩ [b]_m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 2, ℤ terpartisi menjadi tepat dua kelas: [0]_2 (genap) dan [1]_2 (ganjil). Tidak ada bilangan bulat yang sekaligus genap dan ganjil. Latihan: buktikan bahwa jika c ∈ [a]_5 dan c ∈ [b]_5 maka a ≡ b (mod 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep partisi diskrit dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan definisi sistem residu lengkap Bab 4. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua kelas residu bisa beririsan sebagian tanpa seluruh anggotanya sama.</p>

  </details>

  <details>
  <summary><h3>C. Operasi penjumlahan dan perkalian pada kelas residu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan [a]_m + [b]_m = [a + b]_m dan [a]_m · [b]_m = [a·b]_m serta membuktikan sifat well-defined.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa hasil tidak bergantung pada pilihan wakil</li>
    <li>Himpunan ℤ_m = {[0], [1], ..., [m−1]}</li>
    <li>Contoh perhitungan pada ℤ_5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi pada ℤ_m dikatakan terdefinisi baik jika mengganti wakil a menjadi a' ∈ [a]_m dan b menjadi b' ∈ [b]_m tidak mengubah kelas hasilnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil wakil paling sederhana dari masing-masing kelas, operasikan, lalu kembalikan ke tanda kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℤ_5: [3] + [4] = [7] = [2], dan [3]·[4] = [12] = [2]. Cek dengan wakil lain (−2 ∈ [3], 9 ∈ [4]): (−2)(9) = −18 ≡ 2 (mod 5) → tetap [2]! Latihan: hitung ([2] + [4])·[3] di ℤ_5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan aksioma lapangan GF(p) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kelas residu dengan aritmetika modulo Bab 6. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil ke wakil kanonik saat menyajikan tabel operasi ℤ_m.</p>

  </details>

  <details>
  <summary><h3>D. Wakil kanonik nonnegatif vs. wakil mutlak terkecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih wakil paling nyaman sesuai situasi: [0, m−1] atau [−⌊(m−1)/2⌋, ⌊m/2⌋].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wakil nonnegatif standar: 0, 1, ..., m−1</li>
    <li>Wakil simetris/mutlak terkecil: misal mod 5 → {−2, −1, 0, 1, 2}</li>
    <li>Manfaat wakil negatif (−1, −2) untuk hitung pangkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Wakil mutlak terkecil memilih anggota dengan |r| minimum dari setiap kelas residu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mod 7, gunakan {−3, −2, −1, 0, 1, 2, 3} bila ingin menyederhanakan perkalian angka mendekati 7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 9, kelas [8]_9 diwakili −1 yang jauh lebih mudah dipangkatkan: 8^{25} ≡ (−1)^{25} = −1 ≡ 8 (mod 9). Latihan: tuliskan daftar wakil mutlak terkecil untuk mod 6 dan mod 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Pilihan penyajian praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu perhitungan cepat Bab 2C, Bab 16, dan Bab 18. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung ketika akhir perhitungan memberi angka −1 lalu lupa mengembalikannya ke m − 1.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mengelompokkan himpunan bilangan ke ℤ_m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan 12 bilangan bulat acak ke dalam kelas residunya masing-masing modulo 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi m = 5 kelas ([0] hingga [4])</li>
    <li>Penempatan bilangan positif, nol, dan negatif</li>
    <li>Cek jumlah total seluruh anggota tetap 12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan memastikan keakuratan konversi bilangan negatif ke kelas residu yang benar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari sisa pembagian masing-masing angka terhadap 5 lalu kelompokkan ke lima kotak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan {−7, −3, 0, 2, 5, 8, 11, 14, 15, 19, 21, 27} mod 5 → [0]: {0,5,15}; [1]: {11,21}; [2]: {2,−3,27}; [3]: {−7,8}; [4]: {14,19}. Cek total: 3+2+3+2+2 = 12. Latihan: ulangi pengelompokan untuk modulo 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan partisi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebelum sistem residu lengkap Bab 4. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan −7 ke kelas [2]_5 alih-alih [3]_5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sistem residu lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas sistem residu lengkap (SRL/CSR) modulo m: kriteria himpunan berisi tepat satu wakil dari setiap kelas residu dan sifat penggeseran/penskalaannya.</p>

  <details>
  <summary><h3>A. Definisi dan uji sistem residu lengkap (SRL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu himpunan m bilangan bulat membentuk sistem residu lengkap modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: kardinalitas tepat m elemen</li>
    <li>Syarat 2: tidak ada dua elemen berbeda yang kongruen mod m</li>
    <li>Contoh standar {0, 1, ..., m−1} dan contoh non-standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan R = {r_1, r_2, ..., r_m} disebut sistem residu lengkap (complete residue system) modulo m jika setiap bilangan bulat kongruen terhadap tepat satu elemen di R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyaknya elemen (harus = m), lalu reduksi tiap elemen mod m dan pastikan hasilnya tepat memuat {0, 1, ..., m−1} tanpa duplikat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 5: {10, 6, −3, 18, 4} → mod 5 menjadi {0, 1, 2, 3, 4} → merupakan SRL! Sebaliknya {0, 1, 2, 3, 8} mod 5 → {0, 1, 2, 3, 3} (duplikat 3, tidak ada 4) → bukan SRL. Latihan: uji {−4, −1, 2, 5, 8} mod 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada himpunan terhingga m elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep kelas residu Bab 3. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan berukuran m sudah pasti SRL tanpa mengecek adanya sisa kembar.</p>

  </details>

  <details>
  <summary><h3>B. Sifat penggeseran a + r_i membentuk SRL baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa menambah konstanta tetap a ke setiap elemen SRL tetap menghasilkan SRL modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bijectivity dari x ↦ x + a pada kelas residu</li>
    <li>Bukti kontradiksi: jika r_i + a ≡ r_j + a maka r_i ≡ r_j</li>
    <li>Contoh konstruksi SRL berawal dari angka besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika {r_1, ..., r_m} adalah SRL mod m dan a ∈ ℤ sembarang, maka {r_1 + a, ..., r_m + a} juga SRL mod m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan a ke seluruh elemen SRL standar {0, ..., m−1} untuk membentuk m bilangan berurutan mana pun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap 7 bilangan bulat berurutan, seperti {100, 101, 102, 103, 104, 105, 106}, selalu membentuk SRL mod 7 sehingga tepat satu di antaranya habis dibagi 7! Latihan: temukan anggota yang habis dibagi 7 dari himpunan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi translasi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung sifat penskalaan Bab 4C. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menggeser tiap elemen dengan konstanta berbeda lalu berharap hasilnya tetap SRL.</p>

  </details>

  <details>
  <summary><h3>C. Sifat transformasi linear a·r_i + b saat gcd(a, m) = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan teorema kunci bahwa {a·r_1 + b, ..., a·r_m + b} adalah SRL mod m bila dan hanya bila gcd(a, m) = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran hukum pencoretan saat gcd(a, m) = 1</li>
    <li>Contoh gagal saat gcd(a, m) &gt; 1</li>
    <li>Penerapan membangun SRL dari kelipatan bilangan prima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika {r_1, ..., r_m} adalah SRL mod m, maka {a·r_1 + b, ..., a·r_m + b} kembali menjadi SRL mod m tepat ketika gcd(a, m) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa FPB(a, m) terlebih dahulu: jika 1, pasti SRL; jika &gt; 1, pasti terjadi tabrakan residu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 5 dengan R = {0,1,2,3,4}: 2R + 1 = {1, 3, 5, 7, 9} ≡ {1, 3, 0, 2, 4} (SRL karena gcd(2,5)=1). Pada mod 6: 2R = {0,2,4,6,8,10} ≡ {0,2,4,0,2,4} (gagal karena gcd(2,6)=2). Latihan: uji 3R + 2 mod 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan jembatan menuju sistem residu tereduksi Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan hukum pencoretan Bab 2D. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa gcd(a, m) = 1 saat mengalikan SRL dengan konstanta a.</p>

  </details>

  <details>
  <summary><h3>D. Jumlah seluruh elemen SRL modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa jumlah Σr_i (mod m) untuk SRL standar {0, 1, ..., m−1} dan membedakan m ganjil vs. genap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jumlah deret m(m−1)/2</li>
    <li>m ganjil ⇒ Σr_i ≡ 0 (mod m)</li>
    <li>m genap ⇒ Σr_i ≡ m/2 (mod m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang SRL {r_1, ..., r_m} mod m, jumlahnya memenuhi Σr_i ≡ m(m − 1)/2 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika m ganjil, (m−1)/2 bulat sehingga Σr_i ≡ 0 (mod m). Jika m genap, m/2 bulat sehingga Σr_i ≡ m/2 (mod m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 5 (ganjil): 0+1+2+3+4 = 10 ≡ 0 (mod 5). Pada mod 6 (genap): 0+1+2+3+4+5 = 15 ≡ 3 = 6/2 (mod 6). Latihan: tentukan sisa jumlah dari sebarang 9 bilangan berurutan saat dibagi 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas dasar jumlah SRL.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai trik pembuktian cepat pada soal olimpiade dan latihan Bab 13. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah SRL selalu ≡ 0 (mod m) termasuk untuk modulus m genap.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membangun tiga SRL berbeda untuk mod 7</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tiga contoh SRL mod 7: standar, berpusat nol, dan hasil transformasi 3r + 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SRL standar {0, ..., 6}</li>
    <li>SRL mutlak terkecil {−3, ..., 3}</li>
    <li>SRL transformasi 3r + 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengukuhkan fleksibilitas memilih SRL paling sederhana untuk perhitungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tiap hasil dengan mereduksi seluruh 7 elemennya mod 7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari {0..6}, 3r+2 memberi {2, 5, 8, 11, 14, 17, 20} ≡ {2, 5, 1, 4, 0, 3, 6} mod 7 (semua 7 residu muncul tepat sekali!). Latihan: bangun SRL mod 8 memakai transformasi 5r − 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konstruksi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengenalan SRL sebelum beralih ke tereduksi Bab 5. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji ulang apakah seluruh residu benar-benar berbeda.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah suatu himpunan kehilangan satu residu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan umum pada daftar calon SRL dengan mengecek jumlah Σr_i dan pasangan kembar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji duplikat dua angka yang selisihnya kelipatan m</li>
    <li>Contoh deteksi cepat lewat jumlah elemen mod m</li>
    <li>Catatan bahwa uji jumlah hanya syarat perlu, bukan cukup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Σr_i ≢ m(m−1)/2 (mod m), himpunan itu dipastikan bukan SRL; namun bila cocok, tetap wajib cek tidak ada duplikat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jumlah mod m sebagai filter cepat, lalu konfirmasi dengan reduksi tiap elemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kandidat {0, 1, 2, 2, 4} mod 5 berjumlah 9 ≢ 0 (mod 5) → langsung gugur. Kandidat {0, 0, 2, 4, 4} berjumlah 10 ≡ 0 (mod 5) namun tetap bukan SRL karena duplikat! Latihan: cari satu pasangan kembar pada {3, 7, 11, 13, 18} mod 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit daftar residu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian sebelum sistem residu tereduksi Bab 5. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cocoknya jumlah Σr_i mod m sudah cukup membuktikan himpunan adalah SRL.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem residu tereduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem residu tereduksi (SRT/RRS) modulo m yang hanya memuat wakil-wakil relatif prima terhadap m, sebagai jembatan menuju fungsi Euler φ(m) dan invers modulo.</p>

  <details>
  <summary><h3>A. Definisi sistem residu tereduksi dan syarat gcd(r, m) = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring SRL menjadi SRT dengan membuang semua kelas residu yang memiliki faktor persekutuan &gt; 1 dengan m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: gcd(r_i, m) = 1 untuk semua i</li>
    <li>Syarat 2: elemen saling tidak kongruen mod m</li>
    <li>Syarat 3: maksimal sebanyak φ(m) elemen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem residu tereduksi (reduced residue system) modulo m adalah himpunan φ(m) bilangan bulat yang masing-masing relatif prima terhadap m dan saling tak kongruen modulo m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari SRL standar {0, 1, ..., m−1}, lalu simpan hanya elemen r dengan gcd(r, m) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 12: dari {0..11}, elemen yang relatif prima dengan 12 adalah {1, 5, 7, 11} (ada φ(12) = 4 elemen). Modulo 7 (prima): {1, 2, 3, 4, 5, 6} (ada 6 elemen). Latihan: tentukan SRT standar untuk m = 9 dan m = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat multiplikatif penuh fungsi Euler φ(m) dibahas di Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 4 khusus elemen invertible mod m. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 0 ke dalam sistem residu tereduksi (untuk m &gt; 1, gcd(0, m) = m ≠ 1).</p>

  </details>

  <details>
  <summary><h3>B. Sifat perkalian a·r_i saat gcd(a, m) = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa mengalikan setiap anggota SRT dengan konstanta a relatif prima terhadap m kembali menghasilkan SRT mod m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ketertutupan: gcd(a,m)=1 &amp; gcd(r_i,m)=1 ⇒ gcd(ar_i,m)=1</li>
    <li>Bukti ketidakkongruenan lewat hukum pencoretan</li>
    <li>Benih pembuktian Teorema Euler di rumpun berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika {r_1, ..., r_k} adalah SRT mod m dan gcd(a, m) = 1, maka {ar_1, ..., ar_k} kembali merupakan SRT mod m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh elemen SRT dengan a lalu reduksi tiap hasil mod m untuk melihat permutasinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 10, SRT = {1, 3, 7, 9}. Kalikan dengan a = 3 (gcd(3,10)=1): {3, 9, 21, 27} ≡ {3, 9, 1, 7} (tepat permutasi dari SRT semula!). Latihan: uji dengan a = 7 pada mod 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus transformasi perkalian tanpa pergeseran +b.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung Teorema Fermat &amp; Euler (Rumpun 03). Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menggeser SRT dengan +1 lalu menyangka hasilnya tetap SRT.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa hasil perkalian dua anggota SRT tetap di SRT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep invers perkalian modulo m secara intuitif lewat permutasi SRT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena 1 berada di dalam SRT, selalu ada tepat satu r_j sehingga r_i·r_j ≡ 1 (mod m)</li>
    <li>Angka dengan gcd(a, m) &gt; 1 tidak memiliki invers modulo m</li>
    <li>Pengantar menuju Buku 07 Bab 4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap anggota a dalam SRT modulo m mempunyai invers perkalian unik a^{-1} (mod m) sehingga a·a^{-1} ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari pasangan dua angka dalam SRT yang hasil kalinya bersisa 1 saat dibagi m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada SRT mod 10 = {1, 3, 7, 9}: 1·1 ≡ 1, 3·7 = 21 ≡ 1, 9·9 = 81 ≡ 1 (mod 10). Maka invers 3 adalah 7, invers 9 adalah 9 sendiri. Latihan: pasangkan invers setiap elemen pada SRT mod 12 = {1, 5, 7, 11}.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma Euclid untuk invers besar dirinci pada Buku 07 Bab 4–5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 06 langsung ke persamaan linier Buku 07. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari invers perkalian untuk angka 2 pada modulo 10 padahal gcd(2, 10) = 2 ≠ 1.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung banyaknya anggota SRT (nilai kecil φ(m))</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan φ(m) secara langsung untuk bilangan prima p, pangkat prima p^k, dan bilangan kecil komposit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk prima p: φ(p) = p − 1</li>
    <li>Untuk pangkat prima: φ(p^k) = p^k − p^{k−1}</li>
    <li>Perhitungan langsung untuk m = 6, 8, 9, 10, 12, 15</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi totien Euler φ(m) menghitung banyaknya bilangan bulat r ∈ {1, 2, ..., m} yang memenuhi gcd(r, m) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk m kecil, hitung manual elemen relatif prima; untuk p prima langsung kurangi 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ(7) = 6; φ(8) = φ(2³) = 8 − 4 = 4 ({1,3,5,7}); φ(9) = 9 − 3 = 6; φ(15) = 8 ({1,2,4,7,8,11,13,14}). Latihan: daftar anggota SRT mod 16 dan verifikasi jumlahnya = 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus umum multiplikatif φ(mn) berada pada Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman ukuran himpunan SRT. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap φ(8) = 7 padahal seluruh bilangan genap memiliki FPB ≥ 2 dengan 8.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membedakan SRL vs. SRT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan isi, ukuran, dan sifat kedua sistem residu pada m = 8 dan m = 11.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan ukuran m vs. φ(m)</li>
    <li>Untuk prima p: SRT = SRL tanpa {0}</li>
    <li>Pengujian sebuah himpunan kandidat SRT</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai pembedaan keduanya mencegah salah hitung jumlah wakil yang invertible.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai dua kolom untuk tiap m: daftar lengkap (SRL) dan daftar relatif prima (SRT).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 8: SRL = {0,1,2,3,4,5,6,7} (8 elemen); SRT = {1,3,5,7} (4 elemen). Untuk m = 11 (prima): SRT = {1..10} (10 elemen). Latihan: uji apakah {1, 7, 13, 19} membentuk SRT mod 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan deskriptif dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum aritmetika modulo praktis Bab 6. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan {1, 3, 5, 7} merupakan SRL mod 8 (padahal ia SRT).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aritmetika modulo</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun keterampilan operasional penuh menghitung penjumlahan, pengurangan, perkalian, tabel Cayley, serta perpangkatan modular berulang (square-and-multiply).</p>

  <details>
  <summary><h3>A. Tabel penjumlahan dan perkalian modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel Cayley penjumlahan dan perkalian pada ℤ_5 dan ℤ_6 untuk mengamati pola nol-pembagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan nol-pembagi (zero divisor) pada modulus komposit</li>
    <li>Tidak ada nol-pembagi pada modulus prima</li>
    <li>Pengamatan baris yang merupakan permutasi penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan tak nol a ∈ ℤ_m disebut pembagi nol jika terdapat b ≠ 0 sehingga a·b ≡ 0 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel baris × kolom lalu reduksi setiap hasil ke {0, ..., m−1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℤ_6: 2·3 ≡ 0 dan 3·4 ≡ 0 (2, 3, 4 adalah pembagi nol!). Pada ℤ_5 (prima): tidak ada dua elemen tak nol yang hasil kalinya ≡ 0. Latihan: lengkapi tabel perkalian ℤ_4 dan tandai pembagi nolnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan tabel konkret kecil; teori ring/field abstrak berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas secara visual mengapa pencoretan Bab 2D gagal di modulus komposit. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari ab ≡ 0 (mod 6) bahwa pasti a ≡ 0 atau b ≡ 0 (mod 6).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung jumlah dan hasil kali deret mod m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi setiap suku di sepanjang proses penjumlahan/perkalian agar angka tidak pernah membengkak besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan reduksi per langkah (running reduction)</li>
    <li>Penggunaan pasangan yang menghasilkan +1 atau −1</li>
    <li>Aplikasi menghitung faktorial besar mod m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena kongruensi melestarikan tambah dan kali, mereduksi di setiap langkah perantara menghasilkan sisa akhir yang persis sama dengan mereduksi di akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menghitung angka jutaan terlebih dahulu; ambil sisa mod m pada tiap operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 12! (mod 13): pasangkan (2×7=14≡1), (3×9=27≡1), (4×10=40≡1), (5×8=40≡1), (6×11=66≡1), sisa 12 ≡ −1 (mod 13)! Latihan: hitung (1×3×5×7×9) mod 11 dengan reduksi bertahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan modular tangan; Teorema Wilson formal berada di Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih efisiensi aritmetika untuk Bab 16 &amp; Bab 18. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung 12! = 479.001.600 secara penuh sebelum membagi dengan 13.</p>

  </details>

  <details>
  <summary><h3>C. Metode kuadrat berulang (repeated squaring)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung a^k (mod m) secara efisien dengan menguraikan pangkat k ke dalam bentuk biner (jumlah pangkat dua).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung a^1, a^2, a^4, a^8, ... masing-masing mod m</li>
    <li>Uraikan k = 2^{i_1} + 2^{i_2} + ...</li>
    <li>Kalikan faktor-faktor terpilih sambil mereduksi mod m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode kuadrat berulang memangkas jumlah perkalian dari k langkah menjadi hanya sekitar 2·log_2(k) langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tabel kuadrat berulang a^{2^j} mod m, lalu kalikan hanya suku yang bit binernya bernilai 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 3^{13} (mod 11): 13 = 8+4+1. 3^1≡3, 3^2≡9, 3^4≡81≡4, 3^8≡16≡5. Maka 3^{13} ≡ 5×4×3 = 60 ≡ 5 (mod 11)! Latihan: hitung 2^{19} (mod 13) dengan metode sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur manual tingkat S1; optimasi kriptografi RSA berada di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode utama pada kajian kasus Bab 18. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan pangkat secara salah: menulis 3^{13} = 3^8 + 3^4 + 3^1 (seharusnya dikali, bukan ditambah!).</p>

  </details>

  <details>
  <summary><h3>D. Menemukan pola periode angka terakhir dan sisa pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati siklus berulang barisan a^1, a^2, a^3, ... (mod m) untuk melompati pangkat raksasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip sangkar merpati menjamin siklus pada residu berhingga</li>
    <li>Pencarian panjang siklus d sehingga a^d ≡ 1 (mod m)</li>
    <li>Pemanfaatan sisa k mod d pada pangkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1, barisan a^k mod m selalu kembali ke angka 1 secara periodik sehingga a^k ≡ a^{k mod d} (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis barisan pangkat berurutan mod m hingga menemukan residu berulang pertama, lalu bagi eksponen k dengan panjang siklusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pangkat 7 mod 10: 7^1≡7, 7^2≡9, 7^3≡3, 7^4≡1 (siklus 4). Maka 7^{2026} ≡ 7^{2026 mod 4} = 7^2 ≡ 9 (mod 10)! Latihan: tentukan angka terakhir dari 3^{105}.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori orde formal dan akar primitif berada pada Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti kajian kasus Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk angka yang tidak relatif prima terhadap m (misal 2^k mod 10), siklus tidak selalu mulai dari a^0 = 1.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat gabungan operasi dan kuadrat berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan dua perhitungan panjang modular tanpa kalkulator besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung (7^{10} + 5×11^4) mod 8</li>
    <li>Hitung 5^{21} mod 17 dengan kuadrat berulang</li>
    <li>Verifikasi dua cara berbeda bila memungkinkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan reduksi basis, residu negatif, dan kuadrat berulang melatih kelincahan hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan tiap suku terpisah mod m lalu jumlahkan di langkah paling akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 8: 7≡−1 ⇒ 7^{10}≡1; 11≡3 ⇒ 3^2=9≡1 ⇒ 11^4≡1. Maka total ≡ 1 + 5(1) = 6 (mod 8)! Latihan: selesaikan 5^{21} mod 17 (hasil: 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan operasional aritmetika modular.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori Bab 1–6 sebelum ciri habis-bagi Bab 7–11. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan reduksi mod 8 terlalu awal sebelum mengalikan koefisien negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ciri habis dibagi dua dan lima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan secara formal ciri habis dibagi 2, 5, 10, serta perluasan pangkat 2^k dan 5^k (4, 8, 25, 125) dari ekspansi desimal modulo 10.</p>

  <details>
  <summary><h3>A. Ekspansi desimal n = Σ d_i · 10^i dan mod 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis bilangan bulat positif sebagai polinomial dalam basis 10 untuk membuktikan semua ciri habis dibagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi digit d_k ... d_1 d_0 = d_0 + 10d_1 + 100d_2 + ...</li>
    <li>Sifat 10 ≡ 0 (mod 2) dan 10 ≡ 0 (mod 5)</li>
    <li>Bukti 2 | n ⇔ 2 | d_0 dan 5 | n ⇔ 5 | d_0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10 ≡ 0 (mod 2) dan 10 ≡ 0 (mod 5), semua suku 10^i untuk i ≥ 1 kongruen 0 sehingga n ≡ d_0 (mod 2) dan n ≡ d_0 (mod 5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa hanya digit satuan d_0 untuk mengetahui sisa pembagian terhadap 2, 5, dan 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4.738: n ≡ 8 ≡ 0 (mod 2) (habis dibagi 2) dan n ≡ 8 ≡ 3 (mod 5) (sisa 3). Latihan: tentukan sisa 9.874 saat dibagi 2, 5, dan 10 sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sistem basis 10.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka blok aplikasi ciri habis-bagi Bab 7–11. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghafal aturan digit terakhir tanpa tahu alasan 10^i ≡ 0.</p>

  </details>

  <details>
  <summary><h3>B. Perluasan ciri habis dibagi 4 dan 25 (mod 100)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sisa mod 4 dan mod 25 cukup ditentukan oleh dua digit terakhir bilangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta kunci: 10² = 100 habis dibagi 4 maupun 25</li>
    <li>n ≡ 10d_1 + d_0 (mod 4) dan (mod 25)</li>
    <li>Aplikasi cepat tahun kabisat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 4 | 100 dan 25 | 100, seluruh suku 10^i untuk i ≥ 2 lenyap modulo 4 dan modulo 25.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil dua digit terakhir bilangan lalu bagi dengan 4 atau 25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 7.368, dua digit terakhir 68 habis dibagi 4 (sisa 0) dan bersisa 18 saat dibagi 25. Tahun 2028 berakhiran 28 (habis dibagi 4) sehingga tahun kabisat! Latihan: cari sisa 19.475 dibagi 4 dan 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhatikan pengecualian abad pada kalender Gregorian (habis dibagi 400).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 7A ke pangkat dua 2² dan 5². Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek hanya satu digit terakhir untuk menentukan keterbagian oleh 4.</p>

  </details>

  <details>
  <summary><h3>C. Perluasan ciri habis dibagi 8 dan 125 (mod 1000)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tiga digit terakhir menentukan sisa pembagian terhadap 8 dan 125.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta kunci: 10³ = 1000 = 8 × 125</li>
    <li>n ≡ 100d_2 + 10d_1 + d_0 (mod 8) dan (mod 125)</li>
    <li>Pola umum 2^k dan 5^k memerlukan k digit terakhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum, karena 2^k | 10^k dan 5^k | 10^k, keterbagian n oleh 2^k maupun 5^k ditentukan tepat oleh k digit terakhirnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan k digit paling kanan lalu hitung sisanya terhadap 2^k atau 5^k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 54.624: tiga digit terakhir 624 = 8×78 → habis dibagi 8! Saat dibagi 125: 624 = 4(125) + 124 → sisa 124. Latihan: uji keterbagian 88.375 oleh 8 dan 125.</p>

  <h4>Batas Cakupan</h4>
  <p>Umum untuk semua pangkat k ≥ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pola seluruh keluarga pembagi 2^k·5^k. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya 2 digit terakhir sudah cukup untuk menguji habis dibagi 8.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung sisa cepat tanpa membagi seluruh digit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengombinasikan aturan k digit terakhir untuk mencari sisa n mod 2^k dengan cepat (termasuk trik 4d_2 + 2d_1 + d_0 mod 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena 100 ≡ 4 dan 10 ≡ 2 (mod 8), tiga digit cukup dihitung 4d_2 + 2d_1 + d_0</li>
    <li>Contoh mempercepat uji 8 tanpa pembagian panjang</li>
    <li>Aplikasi mod 4: 2d_1 + d_0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada mod 8, ekspansi tiga digit terakhir disederhanakan menjadi 4d_2 + 2d_1 + d_0 (mod 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan digit ratusan dengan 4, puluhan dengan 2, tambah satuan, lalu ambil sisa mod 8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 624: 4(6) + 2(2) + 4 = 24 + 4 + 4 = 32 ≡ 0 (mod 8). Jauh lebih cepat! Latihan: cari sisa 91.573 mod 8 dengan rumus 4d_2 + 2d_1 + d_0.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus mod 4 dan mod 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan reduksi polinomial Bab 2E. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar menempatkan bobot 4 pada digit satuan dan 1 pada ratusan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat keluarga pembagi 2^k dan 5^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sisa beberapa bilangan besar mod 4, 8, 25, dan 125 secara serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji digit akhir 1, 2, dan 3 digit</li>
    <li>Pencarian digit hilang agar habis dibagi 4 atau 8</li>
    <li>Verifikasi dengan pembagian singkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan melatih kecepatan pengenalan pola 2^k dan 5^k pada soal pencarian digit hilang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isolasikan k digit terakhir terlebih dahulu untuk membentuk kongruensi sederhana atas digit yang hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari digit x agar 73.5x2 habis dibagi 8: tiga digit 5x2 harus ≡ 0 (mod 8) → 4(5) + 2x + 2 = 22 + 2x ≡ 0 (mod 8) → x = 1, 5, atau 9! Latihan: cari semua digit y agar 48.2y5 habis dibagi 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual ciri habis-bagi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum ciri 3 dan 9 di Bab 8. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu solusi digit x = 1 padahal ada solusi lain x = 5 dan x = 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ciri habis dibagi tiga dan sembilan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan ciri habis dibagi 3 dan 9 melalui sifat 10 ≡ 1 (mod 9), serta memaparkan penerapannya pada uji cepat aritmetika (casting out nines).</p>

  <details>
  <summary><h3>A. Bukti kongruensi n ≡ jumlah digit (mod 9 dan mod 3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap bilangan bulat kongruen terhadap jumlah seluruh digit desimalnya modulo 9 maupun modulo 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta 10 ≡ 1 (mod 9) ⇒ 10^i ≡ 1 (mod 9) untuk semua i ≥ 0</li>
    <li>Implikasi langsung: n ≡ Σd_i (mod 9) dan n ≡ Σd_i (mod 3)</li>
    <li>Kemampuan mencari sisa, bukan sekadar ya/tidak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10 ≡ 1 (mod 9), ekspansi desimal n = Σd_i·10^i tereduksi langsung menjadi n ≡ Σd_i (mod 9), dan otomatis pula mod 3 karena 3 | 9.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh digit (ulangi hingga satu digit bila perlu) untuk memperoleh sisa mod 9 dan mod 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 85.427: jumlah digit = 8+5+4+2+7 = 26 → 2+6 = 8. Maka 85.427 ≡ 8 (mod 9) dan ≡ 2 (mod 3). Latihan: cari sisa 1.234.567 saat dibagi 9 dan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sistem basis 10 (di basis b, aturan ini berlaku untuk b − 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat polinomial Bab 2E secara langsung. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah digit harus persis 9 (bukan kelipatan 9) agar habis dibagi 9.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung akar digital dan pengulangan cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan teknik coret-sembilan (mencoret pasangan digit berjumlah 9) untuk menyederhanakan penjumlahan panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap digit 9 atau pasangan berjumlah 9 bernilai 0 mod 9</li>
    <li>Penghematan hitung pada bilangan 10+ digit</li>
    <li>Perbedaan sisa 0 vs. akar digital 9</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses membuang kelipatan 9 dari jumlah digit tidak mengubah nilai kongruensinya modulo 9.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret semua digit 9 dan pasangan seperti (1,8), (2,7), (3,6), (4,5) lalu jumlahkan sisa digitnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 93.648.172: coret 9, (3,6), (8,1), (7,2), tersisa 4 → langsung tahu sisa = 4 (mod 9)! Latihan: gunakan teknik coret-sembilan pada 592.746.183.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik hitung manual cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pemeriksaan hasil hitung Bab 8C. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai akar digital 9 dengan angka sisa 9 (sisa sah mod 9 adalah 0–8).</p>

  </details>

  <details>
  <summary><h3>C. Uji 'casting out nines' untuk mendeteksi salah hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji hasil penjumlahan dan perkalian manual menggunakan kekongruenan modulo 9.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a × b = c benar, wajib berlaku (a mod 9)(b mod 9) ≡ c (mod 9)</li>
    <li>Kondisi gagal menjamin pasti salah hitung</li>
    <li>Kondisi lolos belum menjamin pasti benar (contoh salah tukar digit)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Casting out nines adalah filter syarat perlu berbasis sifat kelestarian tambah dan kali mod 9.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah digit masing-masing operan, operasikan, lalu cocokkan sisanya mod 9 dengan jumlah digit jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim: 347 × 58 = 20.126. Cek mod 9: 347≡5, 58≡4 → 5×4=20≡2. Jumlah digit 20.126 = 11 ≡ 2 (cocok!). Sebaliknya jika tertulis 20.226 (≡3), pasti salah! Latihan: uji klaim 648 × 73 = 47.404.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mampu menangkap kesalahan transposisi digit (seperti 126 vs. 162).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sifat Bab 2B ke audit aritmetika. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lolos uji casting out nines membuktikan perhitungan 100% pasti benar.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa menukar posisi digit selalu menyisakan kelipatan 9</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa selisih bilangan asli dan hasil permutasi digitnya selalu habis dibagi 9.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n ≡ Σd_i ≡ n' (mod 9) ⇒ 9 | (n − n')</li>
    <li>Aplikasi pada audit kesalahan pembukuan (transposition error)</li>
    <li>Penggunaan cepat saat selisih neraca habis dibagi 9</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena penjumlahan bersifat komutatif, menukar urutan digit sembarang tidak mengubah jumlah digit sehingga n' − n selalu kelipatan 9.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat neraca atau total anggaran berselisih, bagi selisihnya dengan 9: bila habis, curigai salah tukar dua digit!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah ketik Rp83.000 menjadi Rp38.000 menghasilkan selisih Rp45.000 (habis dibagi 9!). Latihan: buktikan selisih bilangan dua digit ab − ba = 9(a − b).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi praktis pembukuan dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan uji Bab 8C sekaligus memanfaatkannya. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih kelipatan 9 selalu disebabkan salah tukar dua digit bersebelahan (bisa juga salah ketik geser nol!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan mencari digit hilang untuk pembagi 3 dan 9</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan seluruh nilai digit x agar bilangan memenuhi keterbagian 3, 9, atau kombinasi 6 dan 18.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan 6 = 2 × 3 (harus genap dan jumlah digit mod 3 = 0)</li>
    <li>Gabungan 18 = 2 × 9</li>
    <li>Pencarian semua kandidat digit 0–9</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ciri gabungan untuk modulus komposit saling prima (a, b) diperoleh dengan menguji kedua syarat secara bersamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan syarat digit terakhir (genap) untuk menyaring kandidat, lalu gunakan jumlah digit untuk sisanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Agar 4x72 habis dibagi 6: digit akhir 2 sudah genap; jumlah digit 13 + x ≡ 0 (mod 3) → x ∈ {2, 5, 8}. Agar habis dibagi 18: 13 + x ≡ 0 (mod 9) → hanya x = 5! Latihan: cari semua digit y agar 5y48 habis dibagi 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual ciri habis-bagi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum ciri 11 di Bab 9. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat genap saat menguji keterbagian oleh 6 atau 18.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ciri habis dibagi sebelas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan ciri habis dibagi 11 melalui sifat 10 ≡ −1 (mod 11) dan jumlah digit berselang-seling, serta memanfaatkannya pada pengecekan kesalahan transposisi digit.</p>

  <details>
  <summary><h3>A. Bukti n ≡ jumlah digit berselang-seling (mod 11)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa n ≡ d_0 − d_1 + d_2 − d_3 + ... (mod 11) dari 10 ≡ −1 (mod 11).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta 10^i ≡ (−1)^i (mod 11)</li>
    <li>Tanda + dimulai dari digit satuan (paling kanan!)</li>
    <li>Uji cepat keterbagian dan pencarian sisa mod 11</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10 ≡ −1 (mod 11), berlaku 10^i ≡ +1 untuk i genap dan −1 untuk i ganjil, sehingga n ≡ Σ (−1)^i d_i (mod 11).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S = (d_0 + d_2 + d_4 + ...) − (d_1 + d_3 + d_5 + ...) lalu ambil residu nonnegatif S mod 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 91.825: S = (5 + 8 + 9) − (2 + 1) = 22 − 3 = 19 ≡ 8 (mod 11). Untuk n = 91.828: S = (8+8+9) − (2+1) = 22 ≡ 0 (mod 11) → habis dibagi 11! Latihan: cari sisa 47.291 mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sistem basis 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan basis negatif Bab 2C ke ciri habis-bagi. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai tanda positif dari digit paling kiri padahal pada jumlah digit ganjil atau mencari sisa itu akan membalik tanda sisanya!</p>

  </details>

  <details>
  <summary><h3>B. Menghindari jebakan salah tanda saat mencari sisa negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi hasil jumlah berselang-seling negatif ke residu sah di {0, 1, ..., 10}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika S = −4, sisa mod 11 adalah 7 (bukan 4 atau −4)</li>
    <li>Perbedaan menguji habis dibagi (=0) vs. mencari sisa tepat</li>
    <li>Pentingnya disiplin mulai tanda '+' dari satuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda negatif pada S hanya boleh diabaikan saat menguji apakah 11 | n (karena 0 = −0); saat mencari sisa sejati, tanda wajib tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu mulai dari d_0 bertanda '+' dan tambahkan 11 berulang bila S &lt; 0 hingga 0 ≤ r ≤ 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2.915: mulai kanan (5 − 1 + 9 − 2 = 11 ≡ 0). Untuk n = 29: 9 − 2 = 7 (benar: 29 = 2×11 + 7). Bila salah mulai kiri: 2 − 9 = −7 ≡ 4 (salah!). Latihan: cari sisa tepat 1.947 mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin tanda khusus sisa mod 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian perhitungan Bab 14 &amp; Bab 12. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai pengurangan dari digit terkiri saat mencari sisa pembagian 11.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa ciri 11 menangkap tukar dua digit bersebelahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa menukar dua digit bersebelahan yang berbeda selalu mengubah residu modulo 11.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih ab − ba = 9(a − b) tidak habis dibagi 11 selama a ≠ b</li>
    <li>Keunggulan terhadap uji 9 (casting out nines)</li>
    <li>Alasan modulo 11 populer dalam kode cek ISBN-10</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena gcd(9, 11) = 1 dan 0 &lt; |a − b| ≤ 9 &lt; 11, maka 11 ∤ 9(a − b), sehingga pertukaran dua digit bersebelahan selalu terdeteksi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pengujian mod 11 sebagai pendeteksi kesalahan tukar posisi bersebelahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menukar 47 menjadi 74 mengubah sisa mod 9 (tetap 2, lolos!), tetapi mengubah sisa mod 11 dari 3 menjadi 8 (tertangkap!). Latihan: buktikan mengapa pertukaran digit terpisah dua langkah (abc vs. cba) tidak selalu terdeteksi mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan singkat kode cek ISBN-10 berlanjut di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pendamping kritis uji casting out nines Bab 8C. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ciri 11 menangkap semua jenis pertukaran digit tanpa syarat jarak posisi.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan ciri habis dibagi 22, 33, 55, dan 99</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan ciri 11 dengan ciri 2, 3, 5, dan 9 untuk menguji pembagi komposit yang relatif prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>33 = 3 × 11; 99 = 9 × 11</li>
    <li>Trik blok 2 digit untuk 99 karena 100 ≡ 1 (mod 99)</li>
    <li>Uji simultan dua syarat saling prima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena gcd(11, 9) = 1, bilangan habis dibagi 99 bila dan hanya bila habis dibagi 9 sekaligus habis dibagi 11.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji masing-masing faktor prima/relatif prima secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan 47.619: jumlah digit = 27 (habis dibagi 9); berselang-seling (9+6+4) − (1+7) = 11 (habis dibagi 11) → maka 47.619 habis dibagi 99! Latihan: periksa apakah 54.780 habis dibagi 55.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan cepat menuju ciri blok Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7, Bab 8, dan Bab 9. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan ciri 3 dan 6 untuk menguji habis dibagi 18 (salah karena gcd(3, 6) = 3 ≠ 1!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan mencari digit hilang untuk pembagi 11 dan 99</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan digit x agar suatu bilangan memenuhi keterbagian 11 maupun 99.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis persamaan jumlah berselang-seling mengandung x</li>
    <li>Menyelesaikan −x atau +x ≡ c (mod 11) di [0, 9]</li>
    <li>Cek ulang hasil akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena x berada pada satu digit 0–9, setiap kongruensi mod 11 hanya punya paling banyak satu solusi digit valid.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S dalam bentuk x + k atau k − x, lalu cari x ∈ {0, ..., 9} yang membuat S kelipatan 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Agar 8x419 habis dibagi 11: (9+4+8) − (1+x) = 20 − x ≡ 0 (mod 11) → x = 9! Cek: 89.419 = 11 × 8.129. Latihan: cari digit a dan b agar 6a45b habis dibagi 99.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual pencarian digit.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum perancangan ciri habis-bagi baru Bab 10. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa angka 10 tidak sah untuk mengisi satu slot digit desimal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Menyusun ciri habis-bagi baru</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan metode umum merancang ciri habis-bagi sendiri untuk pembagi ganjil tak terkelola (7, 13, 19, 37, dan 1001) melalui bobot residu pangkat 10 dan pemotongan digit ekor.</p>

  <details>
  <summary><h3>A. Metode blok 3 digit untuk 7, 11, dan 13 (1001)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ciri bersama 7, 11, dan 13 dari fakta 10³ = 1000 ≡ −1 (mod 1001) dan 1001 = 7 × 11 × 13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan bilangan per 3 digit dari kanan</li>
    <li>Hitung selisih berselang-seling blok 3 digit</li>
    <li>Uji hasil kecil terhadap 7, 11, dan 13 sekaligus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 1000 ≡ −1 (mod 1001), suatu bilangan n kongruen modulo 7, 11, maupun 13 dengan jumlah berselang-seling blok 3 digitnya dari kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah n menjadi blok 3 digit B_0, B_1, B_2, ... dari kanan → hitung B_0 − B_1 + B_2 − ... → bagi dengan 7, 11, atau 13.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji 12.345.678: blok = 678, 345, 12. Hitung 678 − 345 + 12 = 345. Bagi 7 (345≡2), bagi 11 (345≡4), bagi 13 (345≡7). Jadi ketiganya langsung diketahui sekaligus! Latihan: uji keterbagian 182.910 oleh 7 dan 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat efisien untuk bilangan ≥ 5 digit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pola 10 ≡ −1 (Bab 9) ke pangkat 10³. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan blok 3 digit dari kiri alih-alih dari kanan.</p>

  </details>

  <details>
  <summary><h3>B. Metode potong digit ekor (osculator) untuk 7, 13, 19</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan pemotongan digit terakhir u dengan pengali k sehingga 10k ≡ ±1 (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mod 7: 10t + u ≡ 0 ⇔ t − 2u ≡ 0 (mod 7)</li>
    <li>Mod 13: 10t + u ≡ 0 ⇔ t + 4u ≡ 0 (mod 13)</li>
    <li>Mod 19: 10t + u ≡ 0 ⇔ t + 2u ≡ 0 (mod 19)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(m, 10) = 1 dan dipilih pengali k dengan 10k ≡ ±1 (mod m), maka m | (10t + u) jika dan hanya jika m | (t ± k·u).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Potong digit satuan u dari n = 10t + u, hitung t ± k·u, lalu ulangi hingga tersisa angka kecil yang mudah diuji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji 3.192 oleh 7 (aturan t − 2u): 319 − 4 = 315 → 31 − 10 = 21 (habis dibagi 7!). Uji 364 oleh 13 (aturan t + 4u): 36 + 16 = 52 = 4×13 (habis dibagi 13!). Latihan: turunkan aturan potong ekor untuk pembagi 17 (t − 5u).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode potong ekor hanya untuk menguji ya/tidak (sisa dapat berubah faktor setiap langkah).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hukum pencoretan Bab 2D dalam merancang uji baru. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai akhir dari metode potong ekor sebagai sisa asli pembagian!</p>

  </details>

  <details>
  <summary><h3>C. Metode bobot pangkat 10 untuk mencari sisa tepat mod 7</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun barisan bobot periodik 10^i mod 7: (1, 3, 2, −1, −3, −2, ...) untuk menghitung sisa eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>10^0≡1, 10^1≡3, 10^2≡2, 10^3≡−1, 10^4≡−3, 10^5≡−2 (mod 7)</li>
    <li>Perkalian titik digit dengan bobot dari kanan</li>
    <li>Menjaga nilai sisa tetap eksak tanpa faktor pengali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari metode potong ekor, metode bobot pangkat 10 menjaga kesetaraan kongruensi sehingga menghasilkan sisa eksak n mod m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan digit d_0, d_1, d_2, ... dengan bobot w_0, w_1, w_2, ... dari kanan lalu jumlahkan dan reduksi mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari sisa 2.541 mod 7: 1(1) + 4(3) + 5(2) + 2(−1) = 1 + 12 + 10 − 2 = 21 ≡ 0 (mod 7). Cari sisa 2.543 mod 7: hasil bertambah 2 → sisa 2! Latihan: cari barisan bobot periodik untuk mod 13 (1, −3, −4, −1, 3, 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sembarang modulus m.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan bentuk paling umum ciri habis-bagi desimal. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode potong ekor Bab 10B dan metode bobot Bab 10C sama-sama mempertahankan sisa.</p>

  </details>

  <details>
  <summary><h3>D. Ciri pembagi khusus 37 dan 27 (mod 999)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ciri blok 3 digit penjumlahan biasa untuk 27 dan 37 dari fakta 999 = 27 × 37.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1000 ≡ 1 (mod 999) ⇒ 1000 ≡ 1 (mod 27 &amp; 37)</li>
    <li>Jumlahkan seluruh blok 3 digit (tanpa selang-seling!)</li>
    <li>Aplikasi cepat memeriksa bilangan berulang seperti 111, 222, ..., 999</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10³ = 1000 ≡ 1 (mod 999), setiap bilangan bulat kongruen dengan jumlah blok 3 digitnya modulo 27 maupun modulo 37.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah n menjadi blok 3 digit dari kanan lalu jumlahkan biasa; uji terhadap 27 atau 37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 123.456.789: 789 + 456 + 123 = 1.368 → 368 + 1 = 369. Bagi 37: 369 = 10(37) − 1 ≡ 36 (mod 37); bagi 27: 369 = 13(27) + 18 ≡ 18 (mod 27). Latihan: buktikan setiap bilangan 3 digit kembar aaa selalu habis dibagi 37.</p>

  <h4>Batas Cakupan</h4>
  <p>Memanfaatkan pemfaktoran 999 = 27 × 37.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan kembar yang cantik bagi aturan 1001 Bab 10A. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda minus berselang-seling pada blok 3 digit saat menguji 37 (itu untuk 1001, bukan 999!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan merancang aturan untuk pembagi 29 dan 31</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun sendiri aturan potong ekor untuk pembagi 29 (10·3 ≡ 1) dan 31 (10·(−3) ≡ 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mod 29: 29 | (10t + u) ⇔ 29 | (t + 3u)</li>
    <li>Mod 31: 31 | (10t + u) ⇔ 31 | (t − 3u)</li>
    <li>Pengujian langsung pada dua bilangan contoh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siapa pun yang memahami kongruensi dasar dapat merakit ciri habis-bagi untuk pembagi prima mana pun yang relatif prima terhadap 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari bilangan bulat kecil k positif atau negatif sedemikian hingga 10k ≡ 1 (mod m), lalu uji 10t + u → t + ku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 29, pilih k = 3 (10×3 = 30 ≡ 1). Uji 1.247: 124 + 3(7) = 145 → 14 + 15 = 29 (habis dibagi 29!). Untuk m = 31, pilih k = −3. Uji 1.147: 114 − 21 = 93 = 3×31 (habis dibagi 31!). Latihan: rancang aturan untuk m = 41.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pembagi yang berakhir digit 1, 3, 7, atau 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan kreatif metode Bab 10B. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan potong ekor pada pembagi genap atau kelipatan 5 (di mana gcd(10, m) &gt; 1).</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah ciri baru berlaku di basis selain 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan prinsip umum bahwa pada basis b, ciri jumlah digit berlaku untuk b − 1 dan selang-seling untuk b + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada basis 8 (oktal): jumlah digit menguji habis dibagi 7</li>
    <li>Pada basis 16 (heksadesimal): jumlah digit menguji 15 (3 &amp; 5)</li>
    <li>Selang-seling di basis 16 menguji 17</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua ciri habis-bagi klasik sesungguhnya sifat basis b, bukan keajaiban angka 9 atau 11 semata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti angka 10 pada bukti Bab 8–9 dengan basis b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan oktal (156)_8 memiliki jumlah digit 1+5+6 = 12 (bukan kelipatan 7; cek desimal 110 = 15×7 + 5, dan 12 ≡ 5 mod 7!). Latihan: tentukan pembagi apa saja yang memakai aturan 'jumlah digit' pada basis 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual lintas basis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan wawasan umum sebelum tabel rangkuman Bab 11. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan ciri habis dibagi 9 pada bilangan yang ditulis dalam basis biner atau oktal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel ciri habis-bagi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh ciri habis-bagi untuk pembagi 2 hingga 37 (beserta 99, 125, dan 1001) dalam satu matriks referensi siap pakai.</p>

  <details>
  <summary><h3>A. Matriks pembagi 2, 3, 4, 5, 6, 8, 9, 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun baris lengkap aturan uji, jenis output (sisa eksak vs. ya/tidak), dan contoh singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom Pembagi, Aturan Uji, Jenis Hasil, Contoh</li>
    <li>Seluruh pembagi keluarga ini menghasilkan sisa eksak</li>
    <li>Pemisahan jelas aturan digit akhir vs. jumlah digit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kompak meminimalkan salah pilih aturan saat menyederhanakan pecahan atau memfaktorkan bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan tabel sebagai halaman rujukan latihan Bab 14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris 8: '3 digit terakhir (4d_2+2d_1+d_0) | Sisa eksak'. Baris 9: 'Jumlah seluruh digit | Sisa eksak'. Latihan: lengkapi baris 6 dan 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus sistem bilangan desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 7 dan Bab 8. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggabungkan dua syarat relatif prima untuk pembagi 6 dan 12.</p>

  </details>

  <details>
  <summary><h3>B. Matriks pembagi 7, 11, 13, 17, 19, 25, 29, 31, 37</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan blok 3 digit, bobot periodik, maupun potong ekor (osculator) bagi pembagi prima dan khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan tegas mana metode yang menjaga sisa eksak dan mana yang hanya ya/tidak</li>
    <li>Penandaan pengali k pada metode potong ekor</li>
    <li>Catatan blok 999 vs. 1001</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menandai kolom 'Menjaga Sisa Eksak?' mencegah kekeliruan terbesar saat memakai metode potong ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan blok 3 digit untuk bilangan panjang dan potong ekor untuk bilangan 3–5 digit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris 7: potong ekor t−2u (Ya/Tidak saja) atau blok 1001 / bobot (1,3,2,−1,−3,−2) (Sisa eksak). Baris 37: jumlah blok 3 digit (Sisa eksak). Latihan: tambahkan baris 13 dengan dua metodenya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman Bab 9 dan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua ciri tingkat lanjut buku ini. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode potong ekor t + 4u (mod 13) untuk melaporkan sisa pembagian.</p>

  </details>

  <details>
  <summary><h3>C. Matriks aturan gabungan bilangan komposit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dekomposisi faktor saling prima untuk 12, 15, 18, 22, 24, 33, 36, 44, 45, 55, 72, 99.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip: m = a·b dengan gcd(a, b) = 1</li>
    <li>Contoh 72 = 8 × 9 (bukan 6 × 12!)</li>
    <li>Cara memilih pasangan faktor paling mudah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji gabungan hanya sah bila semua faktor pembentuknya saling relatif prima berpasangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan m menjadi faktorisasi prima lalu kelompokkan setiap pangkat prima p^e sebagai satu uji mandiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menguji 72 = 2³ × 3², uji sekaligus 8 dan 9. Untuk 360 = 8 × 9 × 5, uji 8, 9, dan 5 sekaligus. Latihan: uraikan faktor uji yang benar untuk 88 dan 120.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi faktorisasi prima Buku 03 ke ciri habis-bagi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 03 ke Bab 11. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji keterbagian 24 memakai syarat 4 dan 6 (keduanya berbagi faktor 2, sehingga angka 12 lolos palsu!).</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa ketepatan rumus bobot dan tanda minus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tabel rujukan terhadap satu bilangan uji standar (misal 1.001 atau 999).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji cepat: 1001 wajib memberi sisa 0 pada 7, 11, 13</li>
    <li>Uji cepat: 999 wajib memberi sisa 0 pada 27 dan 37</li>
    <li>Verifikasi arah baca digit dari kanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu angka uji sederhana mendeteksi salah cetak tanda plus/minus dalam tabel dalam hitungan detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan 1.001 dan 999 ke masing-masing baris yang relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek baris 11 pada 1.001: (1−0+0−1 = 0, benar!). Cek baris 13 potong ekor pada 1.001: 100 + 4(1) = 104 = 8×13 (benar!). Latihan: cek baris 37 pada 999 dan 1.001.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit internal dokumen rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas sebelum kesalahan umum Bab 12. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda + dan − pada aturan 7 (t − 2u) dan 19 (t + 2u).</p>

  </details>

  <details>
  <summary><h3>E. Contoh penggunaan matriks dalam penyederhanaan pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan penyederhanaan pecahan besar menggunakan pemindaian cepat tabel ciri habis-bagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memindai pembilang dan penyebut terhadap 2, 3, 5, 9, 11, 7, 13</li>
    <li>Memangkas faktor bersama bertahap hingga FPB = 1</li>
    <li>Verifikasi hasil akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ciri habis-bagi mengubah penyederhanaan pecahan besar dari tebakan menjadi prosedur sistematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai faktor kecil dulu (2, 3, 5, 9, 11), baru lanjutkan ke 7, 13, 37 bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sederhanakan 462/1.001: keduanya habis dibagi 11 (42/91), lalu keduanya habis dibagi 7 → <strong>6/13</strong> (sederhana!). Latihan: sederhanakan 819/1.155 memakai matriks Bab 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi praktis aritmetika pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyerah mengira 462/1.001 sudah paling sederhana karena keduanya tak habis dibagi 2, 3, atau 5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kongruensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi empat kekeliruan tersering dalam manipulasi kongruensi dan ciri habis-bagi beserta cara koreksinya.</p>

  <details>
  <summary><h3>A. Mencoret faktor bersama tanpa membagi modulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan pencoretan ac ≡ bc (mod m) menjadi a ≡ b (mod m / gcd(c, m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gagal: 2x ≡ 4 (mod 6) disimpulkan x ≡ 2 (mod 6)</li>
    <li>Hilangnya solusi x = 5</li>
    <li>Perbaikan wajib hitung gcd(c, m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencoret faktor yang berbagi pembagi dengan m menghilangkan solusi sah lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bagi modulus dengan d = gcd(c, m) setiap kali membagi kedua ruas dengan c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2x ≡ 4 (mod 6), d = 2 sehingga menjadi x ≡ 2 (mod 3), yang memberi dua solusi di [0, 5]: x = 2 dan x = 5. Latihan: temukan semua solusi hilang pada 3x ≡ 6 (mod 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan fatal utama kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang Bab 2D menuju Buku 07. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan pencoretan bilangan real berlaku penuh di aritmetika modulo.</p>

  </details>

  <details>
  <summary><h3>B. Mereduksi eksponen langsung modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dengan contoh konkret bahwa a^k mod m ≠ a^{k mod m} mod m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan 2^6 mod 7 = 1 vs. 2^6 mod 7 ≠ 2^0? (ambil contoh gagal: 2^5 mod 5 = 2 vs. 2^0 = 1!)</li>
    <li>Bedakan reduksi basis (sah) dari reduksi eksponen (harus mod periode/φ(m))</li>
    <li>Rujukan ke Teorema Fermat di Rumpun 03</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi melestarikan pangkat pada basisnya, bukan pada eksponennya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mereduksi eksponen, selalu cari panjang siklus d sehingga a^d ≡ 1 (mod m), bukan membagi eksponen dengan m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3^6 (mod 5): nilai asli 729 ≡ 4 (mod 5), tetapi jika eksponen direduksi mod 5 didapat 3^1 = 3 ≠ 4! Panjang siklus 3 mod 5 adalah 4, sehingga 3^6 ≡ 3^{6 mod 4} = 3^2 = 9 ≡ 4 (mod 5). Latihan: uji kesalahan ini pada 2^{10} mod 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan untuk perhitungan pangkat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah hitung Bab 6C–6D dan Bab 18. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis a^m ≡ a^0 = 1 (mod m) secara umum.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan faktor uji yang tidak relatif prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan angka tandingan untuk pasangan uji palsu seperti (4, 6) untuk 24 atau (2, 4) untuk 8.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>12 habis dibagi 4 dan 6 tetapi tidak habis dibagi 24</li>
    <li>8 habis dibagi 2 dan 4 tetapi 4 habis dibagi 2 dan 4 namun bukan 8</li>
    <li>Syarat wajib: gcd(a, b) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema keterbagian gabungan a | n &amp; b | n ⇒ ab | n hanya berlaku jika gcd(a, b) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa FPB kedua penguji terlebih dahulu sebelum mengalikannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Angka 18 habis dibagi 3 dan 6 namun gagal dibagi 18? (benar 18; ambil 12: habis dibagi 3 dan 6? Ya, tapi tidak habis dibagi 18!). Latihan: cari satu bilangan terkecil yang habis dibagi 4 dan 6 tetapi tidak habis dibagi 24.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit aturan gabungan Bab 11C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep KPK Buku 01 dengan ciri habis-bagi. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis syarat habis dibagi 12 adalah 'habis dibagi 2 dan 6'.</p>

  </details>

  <details>
  <summary><h3>D. Mengira nilai akhir metode potong ekor adalah sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dengan contoh mengapa metode potong ekor hanya memberi putusan habis/tidak habis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada 10t + u → t − 2u (mod 7), setiap langkah mengalikan sisa dengan faktor −2^{-1} ≡ 3 (mod 7)</li>
    <li>Sisa berubah walau keterbagian tetap</li>
    <li>Solusi: pakai bobot pangkat 10 bila mencari sisa eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena operasi pemotongan mengalikan ekspresi dengan suatu invers modulo m, residu tak nol ikut berubah nilainya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode potong ekor hanya untuk pertanyaan 'habis dibagi atau tidak?'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji 23 oleh 7: sisa asli adalah 2. Dengan t − 2u: 2 − 6 = −4 ≡ 3 (mod 7) ≠ 2! Latihan: cari sisa asli 31 mod 7 dan bandingkan dengan hasil satu langkah t − 2u.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit metode Bab 10B.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan saat mengerjakan Bab 14 &amp; Bab 16. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil akhir t − 2u sebagai sisa pembagian terhadap 7.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa perbaikan empat titik kongruensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan cek cepat empat titik sebelum menutup setiap penyelesaian soal kongruensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Modulus sama saat menambah/mengali?</li>
    <li>2. Modulus sudah dibagi gcd(c, m) saat mencoret?</li>
    <li>3. Eksponen direduksi mod siklus, bukan mod m?</li>
    <li>4. Sisa akhir berada di rentang [0, m−1]?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit empat titik melindungi penyelesaian manual dari kekeliruan tanda maupun modulus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat cek pada setiap soal Bab 13–15.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jawaban akhir menulis 'sisa pembagian oleh 11 adalah −3', cek 4 langsung mengoreksi menjadi 8. Latihan: audit tiga langkah solusi buatan sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu manual tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum latihan Bab 13–15. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan residu negatif atau ≥ m sebagai jawaban akhir pertanyaan sisa pembagian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan sifat kongruensi</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpadu ini mengasah pengujian definisi, sifat aljabar, pencoretan bersyarat, SRL/SRT, dan pembuktian pendek.</p>

  <details>
  <summary><h3>A. Paket soal pengujian definisi dan sisa negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan residu nonnegatif terkecil untuk bilangan positif dan negatif besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji −100 mod 7, −45 mod 8, dan 250 mod 13</li>
    <li>Pembuktian pasangan kongruen via m | (a − b)</li>
    <li>Verifikasi 0 ≤ r &lt; m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengukuhkan akurasi transformasi negatif ke residu kanonik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan algoritma pembagian a = qm + r dengan 0 ≤ r &lt; m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>−100 = (−15)(7) + 5 → sisa 5; −45 = (−6)(8) + 3 → sisa 3; 250 = 19(13) + 3 → sisa 3. Latihan: tentukan residu terkecil −2026 mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan definisi Bab 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1A–1B. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis −100 ≡ −2 ≡ 2 (mod 7) karena lupa membalik tanda sisa.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal hitung cepat tambah, kali, dan pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ekspresi modular majemuk dengan mereduksi setiap suku sejak awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(47×53 − 29²) mod 9</li>
    <li>19^{50} mod 10 dan 23^{41} mod 6</li>
    <li>Penggunaan wakil −1 dan +1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan wakil mutlak terkecil memotong beban perkalian drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi tiap basis dulu sebelum mengalikan atau memangkatkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 9: 47≡2, 53≡−1, 29≡2 → 2(−1) − 2² = −6 ≡ 3 (mod 9). Pada mod 6: 23≡−1 → (−1)^{41} = −1 ≡ 5 (mod 6). Latihan: hitung (99^7 + 101^7) mod 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan operasional Bab 2 dan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2B–2C. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung angka ratusan ribu sebelum mengambil sisa mod 9.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal pencoretan bersyarat FPB</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan tiga kongruensi linier menggunakan aturan pencoretan yang benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>6x ≡ 18 (mod 15)</li>
    <li>10x ≡ 20 (mod 14)</li>
    <li>7x ≡ 21 (mod 16)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tentukan gcd(c, m) terlebih dahulu sebelum membagi koefisien dan modulus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagilah kedua ruas dengan c (atau faktor bersama) dan bagi modulus dengan gcd(c, m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>6x ≡ 18 (mod 15): bagi 6? d=gcd(6,15)=3 → bagi 3 dulu: 2x ≡ 6 (mod 5) → kini gcd(2,5)=1 → x ≡ 3 (mod 5)! (Tiga solusi di mod 15: 3, 8, 13.) Latihan: selesaikan 10x ≡ 20 (mod 14).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar penyelesaian kongruensi Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2D. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis x ≡ 3 (mod 15) sehingga menghilangkan solusi x = 8 dan x = 13.</p>

  </details>

  <details>
  <summary><h3>D. Paket soal pembuktian identitas kuadrat mod 4 dan 8</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa n² ≡ 0 atau 1 (mod 4) dan untuk n ganjil n² ≡ 1 (mod 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji seluruh anggota SRL mod 4: 0², 1², 2², 3²</li>
    <li>Uji seluruh anggota SRT mod 8: 1², 3², 5², 7²</li>
    <li>Implikasi: tak ada jumlah dua kuadrat bersisa 3 (mod 4)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji seluruh wakil SRL/SRT cukup untuk membuktikan sifat bagi seluruh tak hingga bilangan bulat!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua kasus kelas residu lalu kuadratkan masing-masing mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mod 4: 0²≡0, 1²≡1, 2²≡0, 3²≡1 → hanya {0, 1}! Untuk n ganjil mod 8: 1²≡1, 3²≡9≡1, 5²≡25≡1, 7²≡49≡1 (selalu 1!). Latihan: buktikan 2027 tidak bisa ditulis sebagai jumlah dua bilangan kuadrat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap berbasis kasus residu.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan besar SRL Bab 4 &amp; SRT Bab 5. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji beberapa contoh kecil tanpa menjamin semua kelas residu tercakup.</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan terstruktur dan cek balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil Bab 13A–13D memakai substitusi balik ke kongruensi asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi seluruh 3 solusi x = 3, 8, 13 ke 6x ≡ 18 (mod 15)</li>
    <li>Cek keselarasan hasil 13B lewat pembagian langsung pada contoh kecil</li>
    <li>Ringkasan pola kuadrat mod 3 (0, 1) dan mod 4 (0, 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi balik adalah cara paling aman membuktikan tak ada solusi yang salah atau hilang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan kembali tiap jawaban ke ruas kiri dan cocokkan sisanya terhadap ruas kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek 6x ≡ 18 (mod 15): x=3 → 18≡3; x=8 → 48≡3; x=13 → 78≡3 (cocok dengan 18≡3!). Latihan: buktikan pola kuadrat modulo 3 hanya menghasilkan {0, 1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin verifikasi Bab 12E. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa solusi tambahan setelah membagi modulus.</p>

  </details>

  <details>
  <summary><h3>F. Latihan cepat SRL/SRT pada modulus komposit 12</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi dua himpunan kandidat SRL dan SRT modulo 12 serta menghitung jumlah residunya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kardinalitas 12 (SRL) vs. 4 (SRT)</li>
    <li>Cek jumlah residu SRL mod 12 ≡ 6</li>
    <li>Cek permutasi perkalian oleh 5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengulangan pada m = 12 menegaskan seluruh sifat Bab 4–5 sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi tiap elemen ke [0, 11] lalu hitung jumlah dan periksa FPB dengan 12.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>SRT mod 12 = {1, 5, 7, 11}. Kalikan 5: {5, 25, 35, 55} ≡ {5, 1, 11, 7} (permutasi!). Jumlah SRT = 24 ≡ 0 (mod 12). Latihan: kalikan SRT mod 12 dengan 7 dan amati hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan verifikasi residu.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum latihan ciri habis-bagi Bab 14. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 3 atau 9 ke dalam calon SRT mod 12.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan ciri habis-bagi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan seluruh ciri habis-bagi Bab 7–11: menentukan sisa eksak, mencari digit hilang, menguji faktor gabungan, serta menyederhanakan pecahan besar.</p>

  <details>
  <summary><h3>A. Paket soal sisa pembagian 4, 8, 9, 11</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa eksak satu bilangan 8 digit saat dibagi 4, 8, 9, dan 11 tanpa pembagian panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bilangan uji: 54.827.364</li>
    <li>Terapkan aturan 2 digit, 3 digit, jumlah digit, dan selang-seling</li>
    <li>Cek konsistensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu bilangan besar dapat diaudit serentak menggunakan empat ciri berbeda dalam satu menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan memakai rumus yang menjaga sisa eksak untuk keempat pembagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 54.827.364: mod 4 (64≡0); mod 8 (364=45×8+4 → sisa 4); mod 9 (jumlah=39≡3); mod 11 ((4+3+2+4)−(6+7+8+5)=13−26=−13≡9). Latihan: ulangi untuk 71.936.425.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual ciri sisa eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 7–9. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis sisa mod 11 sebagai −13 atau 13 (bukan 9).</p>

  </details>

  <details>
  <summary><h3>B. Paket soal ciri 7, 13, 37 (blok 3 digit)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan keterbagian dan sisa bilangan 9 digit terhadap 7, 13, dan 37 memakai blok 999 dan 1001.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok 1001 berselang-seling untuk 7 dan 13</li>
    <li>Blok 999 penjumlahan untuk 37</li>
    <li>Perbandingan efisiensi terhadap pembagian panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengelompokkan 3 digit dari kanan memangkas 9 digit menjadi satu angka 3 digit dalam satu langkah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan tertukar: 1001 (−, +) untuk 7/11/13; 999 (+, +) untuk 27/37.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 148.273.592: 1001 → 592 − 273 + 148 = 467 (÷7 sisa 5; ÷13 sisa 12). 999 → 592 + 273 + 148 = 1.013 → 13+1 = 14 (÷37 sisa 14). Latihan: uji 259.259.259 oleh 7, 13, dan 37.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ciri blok 3 digit.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 10A &amp; 10D. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai penjumlahan biasa untuk menguji 7 atau 13.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal pencarian dua digit hilang (gabungan 72 &amp; 99)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pasangan digit (a, b) agar 4a72b habis dibagi 72 maupun 99.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 72: uji 8 (tiga digit akhir 72b) terlebih dulu, baru 9</li>
    <li>Untuk 99: uji 9 dan 11 secara simultan</li>
    <li>Pencatatan seluruh solusi digit valid</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji pembagi ujung kanan (8) terlebih dulu langsung memangkas jumlah kandidat b menjadi 1–2 angka saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan b dari syarat 8, lalu substitusikan b ke syarat 9 untuk mencari a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Agar 4a72b habis dibagi 72: 72b habis dibagi 8 → b ∈ {0, 8}. Bila b=0: 13+a≡0 (mod 9) → a=5 (45.720). Bila b=8: 21+a≡0 (mod 9) → a=6 (46.728)! Latihan: cari (a, b) agar 3a54b habis dibagi 45.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan gabungan relatif prima.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 11C. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kandidat kedua b = 8 sehingga hanya menemukan satu jawaban 45.720.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek balik pembagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil Bab 14A–14C dengan perkalian/pembagian kecil untuk memastikan akurasi 100%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>45.720 = 72 × 635 dan 46.728 = 72 × 649</li>
    <li>Cek silang 14A untuk mod 9 dan mod 11</li>
    <li>Uji kesalahan umum yang harus dihindari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kali pembagian verifikasi menutup peluang salah hitung tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tiap hasil digit hilang dengan membagi bilangan lengkapnya secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: 45.720 ÷ 72 = 635 (tepat!); 46.728 ÷ 72 = 649 (tepat!). Latihan: verifikasi bahwa 259.259.259 habis dibagi 37 dan 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan kendali mutu Bab 12E. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mengecek ulang jawaban digit hilang dengan memasukkan kembali ke bilangan aslinya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat menyederhanakan pecahan dengan tabel ciri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan dua pecahan berangka besar sampai bentuk paling sederhana (FPB = 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1.188 / 1.485</li>
    <li>Uji 3.003 / 2.310</li>
    <li>Pencatatan urutan faktor yang dicoret</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemindaian terurut menggunakan ciri habis-bagi menemukan faktor bersama jauh lebih cepat daripada tebakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Coret faktor mudah (2, 3, 5, 9, 11) dahulu lalu periksa 7 dan 13.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>1.188/1.485: bagi 9 → 132/165; bagi 11 → 12/15; bagi 3 → <strong>4/5</strong>! 3.003/2.310: bagi 3 → 1.001/770; bagi 11 → 91/70; bagi 7 → <strong>13/10</strong>! Latihan: sederhanakan 1.332 / 1.850.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi praktis pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 11E. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di 91/70 karena mengira keduanya tidak lagi memiliki faktor bersama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita sisa pembagian barang</h2></summary>

<p><strong>Catatan:</strong> Bab studi soal cerita ini memodelkan masalah pengemasan barang gudang ke dalam sistem kongruensi sederhana, menggunakan ciri habis-bagi dan pencoretan untuk menyelesaikannya.</p>

  <details>
  <summary><h3>A. Membaca konteks pengemasan dan memodelkan kongruensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kalimat 'bila dikemas per 8 bersisa 3, per 9 bersisa 6' menjadi n ≡ 3 (mod 8) dan n ≡ 6 (mod 9).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi batas jumlah barang (misal 100 ≤ n ≤ 200)</li>
    <li>Ubah setiap pernyataan kemasan menjadi kongruensi</li>
    <li>Tentukan apakah ada syarat tambahan habis dibagi 5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah terpenting soal cerita teori bilangan adalah menerjemahkan bahasa Indonesia ke sistem kongruensi tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap syarat sebagai satu baris n ≡ r_i (mod m_i) diikuti rentang batas n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gudang memiliki 100–200 botol. Dikemas per 8 sisa 3 (n ≡ 3 mod 8), per 9 sisa 6 (n ≡ 6 mod 9), dan bila dikemas per 5 tidak bersisa (n ≡ 0 mod 5). Latihan: tuliskan model untuk sisa 1 saat dibagi 4 dan sisa 4 saat dibagi 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian coba-sistematis/substitusi ringan; Teorema Sisa Tiongkok umum berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kongruensi Bab 1–2 ke pemecahan masalah nyata. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar letak sisa dan pembagi (misal menulis n ≡ 8 mod 3).</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan dua kongruensi dengan substitusi bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari bentuk umum n dari n ≡ 3 (mod 8) dan n ≡ 6 (mod 9) menggunakan substitusi n = 8k + 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi 8k + 3 ≡ 6 (mod 9)</li>
    <li>Sederhanakan −k ≡ 3 (mod 9) ⇒ k ≡ 6 (mod 9)</li>
    <li>Bentuk umum n = 72t + 51</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode substitusi satu variabel menyelesaikan dua kongruensi sederhana secara elegan tanpa rumus panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis n = m_1 k + r_1 → masukkan ke kongruensi kedua → selesaikan k mod m_2 → kembalikan ke n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>8k + 3 ≡ 6 (mod 9) ⇒ −k ≡ 3 (mod 9) ⇒ k ≡ 6 (mod 9). Substitusi k = 9t + 6 memberi n = 8(9t+6) + 3 = 72t + 51. Cek: 51 mod 8 = 3, 51 mod 9 = 6! Latihan: cari dua bilangan terkecil positif dari rumus tersebut (51 dan 123).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus dua–tiga kongruensi sederhana; sistem besar berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar alami menuju Buku 07–08. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan 8 dengan 9t saat memasukkan k = 9t + 6 kembali ke n = 8k + 3.</p>

  </details>

  <details>
  <summary><h3>C. Memasukkan syarat ketiga dan rentang batas [100, 200]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring seluruh kandidat n = 72t + 51 pada rentang 100–200 untuk memenuhi n ≡ 0 (mod 5).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji t = 1 → n = 123 (mod 5 = 3, gagal)</li>
    <li>Uji t = 2 → n = 195 (mod 5 = 0, cocok!)</li>
    <li>Uji t = 3 → n = 267 (di luar batas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan syarat ketiga langsung dengan rentang batas meminimalkan langkah perhitungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua nilai n = 72t + 51 yang berada di dalam [100, 200] lalu uji digit terakhirnya (0 atau 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu-satunya solusi pada rentang 100–200 yang berakhiran 0 atau 5 adalah <strong>n = 195 botol</strong>! Latihan: cari solusi terkecil di atas 500.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyaringan diskrit berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan ciri habis dibagi 5 Bab 7A ke sistem kongruensi. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada solusi terkecil positif 51 padahal soal membatasi 100 ≤ n ≤ 200.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa ulang semua syarat cerita pada jawaban akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan verifikasi silang n = 195 terhadap seluruh pernyataan kemasan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>195 = 24×8 + 3 (sisa 3 ✓)</li>
    <li>195 = 21×9 + 6 (sisa 6 ✓)</li>
    <li>195 = 39×5 + 0 (habis dibagi 5 ✓)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan balik langsung ke teks soal memastikan tidak ada kesalahan interpretasi di langkah awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi jawaban akhir dengan setiap pembagi yang disebut soal dan catat sisanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh tiga syarat terverifikasi eksak pada 195, dan 100 ≤ 195 ≤ 200 terpenuhi. Latihan: cek apakah ada solusi kedua di dalam [100, 200] (tidak, karena langkah 360 &gt; 100).</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi manual soal cerita.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketelitian akhir sebagaimana Bab 12E. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah mengecek ulang jawaban terhadap ketiga syarat kemasan.</p>

  </details>

  <details>
  <summary><h3>E. Merumuskan solusi umum dan periodenya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis seluruh solusi sebagai 195 + 360m dan memahami mengapa periodenya tepat KPK(8, 9, 5) = 360.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>KPK(8, 9, 5) = 360 karena ketiganya saling prima</li>
    <li>Semua solusi positif berikutnya: 555, 915, 1.275, ...</li>
    <li>Jembatan menuju Teorema Sisa Tiongkok Buku 08</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena ketiga modulus saling prima berpasangan, solusi selalu unik modulo hasil kalinya 8×9×5 = 360.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kelipatan 360 pada satu solusi dasar untuk mendaftar semua solusi lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solusi umum gudang adalah n ≡ 195 (mod 360), yakni {195, 555, 915, ...}. Latihan: ubah syarat ketiga menjadi habis dibagi 4 lalu selidiki mengapa tidak mungkin ada solusi bersama n ≡ 3 (mod 8)!</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup soal cerita barang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus ke Buku 07 dan Buku 08. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira periode pengulangan hanya 8 + 9 + 5 = 22 bukan KPK 360.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir sisa besar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengasah strategi mengurai perpangkatan raksasa dan ekspresi faktorial agar sisanya dapat ditaksir dalam beberapa langkah mental tanpa komputer.</p>

  <details>
  <summary><h3>A. Strategi mencari pangkat dekat +1 atau −1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari eksponen kecil e sedemikian hingga a^e ≡ ±1 (mod m) lalu memecah eksponen besar k = e·q + r.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 2³ = 8 ≡ 1 (mod 7)</li>
    <li>Contoh 3³ = 27 ≡ −1 (mod 28)</li>
    <li>Pemangkasan eksponen k menjadi r &lt; e</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a^e ≡ 1 (mod m), maka a^{eq+r} ≡ (1)^q · a^r = a^r (mod m). Jika a^e ≡ −1 (mod m), tanda bergantung pada paritas q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji e = 2, 3, 4, 5, 6 hingga menemukan residu +1 atau −1 sebelum mengurai k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 2^{100} (mod 7): karena 2³ = 8 ≡ 1 (mod 7) dan 100 = 3(33) + 1, maka 2^{100} ≡ (1)^{33}·2¹ = <strong>2</strong> (mod 7)! Hitung 2^{100} (mod 9): 2³ ≡ −1 → (−1)^{33}·2 = −2 ≡ <strong>7</strong> (mod 9). Latihan: hitung 5^{61} (mod 13).</p>

  <h4>Batas Cakupan</h4>
  <p>Trik dasar sebelum Teorema Fermat/Euler (Rumpun 03).</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat aplikasi Bab 2C dan Bab 6C. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan tanda (−1)^q ketika q ganjil pada basis a^e ≡ −1.</p>

  </details>

  <details>
  <summary><h3>B. Mengurai basis dengan faktor bersama modulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus ketika gcd(a, m) &gt; 1 (misal 2^{100} mod 12 atau 6^{50} mod 15) melalui pola siklus berekor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak pernah kembali ke 1 saat gcd(a, m) &gt; 1</li>
    <li>Pencarian pola siklus mulai indeks k ≥ 1</li>
    <li>Trik pemisahan faktor m = p·q relatif prima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika gcd(a, m) &gt; 1, barisan a^k mod m memiliki awalan sementara (pre-period) lalu masuk siklus yang tidak melewati 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 5–6 pangkat pertama mod m untuk menemukan kapan nilai mulai berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pangkat 2 mod 12: 2^1≡2, 2^2≡4, 2^3≡8, 2^4≡4, 2^5≡8 (siklus {4, 8} panjang 2 untuk k ≥ 2!). Maka untuk k genap ≥ 2, 2^k ≡ 4 (mod 12), sehingga 2^{100} ≡ <strong>4</strong> (mod 12). Latihan: hitung 3^{50} (mod 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan pola siklus umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6D yang khusus gcd(a, m) = 1. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari panjang siklus d dengan memaksa a^d ≡ 1 (mod m) padahal gcd(a, m) &gt; 1 (mustahil!).</p>

  </details>

  <details>
  <summary><h3>C. Trik pembagian dua tahap memakai mod 2 dan mod 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan dua digit terakhir atau angka terakhir dari pangkat besar dengan memisahkan faktor 10 = 2 × 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pisahkan mod 10 menjadi mod 2 dan mod 5</li>
    <li>Pisahkan mod 100 menjadi mod 4 dan mod 25</li>
    <li>Menyatukan kembali dengan cek singkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghitung pada modulus kecil (4 dan 25) jauh lebih cepat daripada langsung bekerja di modulo 100.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari sisa mod 4 dan mod 25 secara terpisah, lalu temukan satu bilangan di [0, 99] yang cocok keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua digit terakhir 7^{2026}: mod 4 → (−1)^{2026} = 1; mod 25 → 7^2 = 49 ≡ −1 ⇒ 7^{2026} = (7^2)^{1013} ≡ (−1)^{1013} = −1 ≡ 24 (mod 25). Angka di [0,99] yang ≡ 24 (mod 25) dan ≡ 1 (mod 4) adalah <strong>49</strong>! Latihan: cari dua digit terakhir dari 3^{100}.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan ringan prinsip CRT (Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung kajian kasus Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghafal seluruh siklus panjang pangkat modulo 100 secara langsung.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir sisa jumlah pangkat simetris a^k + b^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai identitas a + b ≡ 0 (mod m) untuk melenyapkan pasangan suku jumlah pangkat ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk k ganjil: a^k + (−a)^k ≡ 0 (mod m)</li>
    <li>Pemanfaatan pada 1^k + 2^k + ... + (p−1)^k</li>
    <li>Contoh pada jumlah 1^5 + 2^5 + 3^5 + 4^5 + 5^5 (mod 6)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memasangkan suku pertama dengan terakhir yang berjumlah m langsung melenyapkan seluruh suku berpangkat ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah paruh kedua menjadi (−1)^k kali paruh pertama lalu jumlahkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung S = 1^5 + 2^5 + 3^5 + 4^5 (mod 5): pasangkan (1^5+4^5)≡(1−1)=0 dan (2^5+3^5)≡(2^5−2^5)=0 → S ≡ <strong>0</strong> (mod 5)! Latihan: hitung 1^3 + 2^3 + 3^3 + 4^3 + 5^3 + 6^3 (mod 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Trik simetri pangkat ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan wakil negatif Bab 3D. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan pembatalan simetris ini pada eksponen k genap (pada k genap hasilnya justru menjadi 2·a^k!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menaksir empat sisa pangkat besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan empat tantangan sisa pangkat besar menggunakan gabungan strategi Bab 16A–16D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>3^{100} mod 7</li>
    <li>4^{25} mod 15</li>
    <li>9^{99} mod 10</li>
    <li>(2^{50} + 3^{50}) mod 5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan melatih kemampuan memilih trik tercepat dalam 15 detik pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan strategi paling singkat sebelum menulis perkalian pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>9^{99} ≡ (−1)^{99} = −1 ≡ <strong>9</strong> (mod 10). 4^{25} = 4·(16)^{12} ≡ 4·1^{12} = <strong>4</strong> (mod 15). Latihan: selesaikan 3^{100} mod 7 (hasil: 4) dan (2^{50}+3^{50}) mod 5 (hasil: 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual tanpa kalkulator.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca menghadapi aplikasi Bab 17 dan Bab 18. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan perkalian bertahap panjang saat tersedia trik a^e ≡ ±1.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran hasil sisa memakai dua jalur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji hasil sisa pangkat besar melalui pembagian modulus atau perbandingan dua metode reduksi berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi mod d untuk pembagi d | m (misal mod 2 &amp; mod 5 untuk mod 10)</li>
    <li>Pencocokan hasil kuadrat berulang vs. metode siklus</li>
    <li>Pengecekan batas 0 ≤ r &lt; m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua jalur berbeda memberi sisa sama, risiko salah hitung mendekati nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek minimal paritas (mod 2) atau mod 3 pada setiap jawaban akhir pangkat besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh 7^{2026} ≡ 49 (mod 100), cek cepat: mod 10 memberi 9 (cocok: 7^2 ≡ 9) dan mod 4 memberi 1 (cocok: 49≡1). Latihan: verifikasi hasil 2^{100} mod 12 menggunakan mod 4 dan mod 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kewajaran aritmetika modular.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum aplikasi penomoran berulang Bab 17. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah memeriksa paritas genap/ganjil dari hasil sisa pangkat genap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kongruensi dan penomoran berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penerapan nyata kongruensi dalam sistem kehidupan modern: kalender dan hari (mod 7), digit cek ISBN-10 (mod 11), EAN-13/barcode (mod 10), dan nomor identifikasi sederhana.</p>

  <details>
  <summary><h3>A. Menentukan hari dalam sepekan dengan mod 7</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hari dari jarak d hari menggunakan pengkodean 0 = Minggu hingga 6 = Sabtu (mod 7).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggeseran maju +d dan mundur −d</li>
    <li>Penghitungan dampak satu tahun biasa (+1 mod 7) dan kabisat (+2 mod 7)</li>
    <li>Menjaga konsistensi pengkodean hari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 365 = 52(7) + 1 ≡ 1 (mod 7) dan 366 ≡ 2 (mod 7), hari suatu tanggal bergeser +1 setiap tahun biasa dan +2 melewati 29 Februari tahun kabisat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan pergeseran hari tiap tahun dan bulan lalu reduksi modulo 7.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 Januari 2025 hari Rabu (3), maka 1 Januari 2026 bergeser +1 → Kamis (4), dan 1 Januari 2027 → Jumat (5). Latihan: jika 10 Maret hari Selasa, hari apa 100 hari sebelumnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Aritmetika kalender dasar tanpa rumus penuh Zeller.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas analogi siklik Bab 1C ke perhitungan tahun. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +2 pada pergantian tahun yang melewati tanggal 29 Februari.</p>

  </details>

  <details>
  <summary><h3>B. Digit cek barcode EAN-13 (modulo 10)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keabsahan barcode ritel 13 digit menggunakan bobot bergantian 1 dan 3 modulo 10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot 1 untuk posisi ganjil dan 3 untuk posisi genap (dari kiri)</li>
    <li>Syarat sah: Σ w_i d_i ≡ 0 (mod 10)</li>
    <li>Mencari digit cek ke-13 yang hilang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kode produk EAN-13 memenuhi d_1 + 3d_2 + d_3 + 3d_4 + ... + d_{13} ≡ 0 (mod 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan digit ke-1 hingga ke-12 dengan bobot (1,3,1,3,...), lalu pilih d_{13} ∈ {0..9} agar total kelipatan 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misal 12 digit awal 899100210123: jumlah bobot = (8+9+0+2+0+2) + 3(9+1+0+1+1+3) = 21 + 3(15) = 66. Agar kelipatan 10, digit cek d_{13} = 4 (total 70 ≡ 0 mod 10). Latihan: uji keabsahan barcode buatan sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem cek ritel standar; tidak membahas kode QR Reed–Solomon.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan bobot kongruensi Bab 10C ke dunia nyata. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar bobot 1 dan 3 antara posisi ganjil dan genap.</p>

  </details>

  <details>
  <summary><h3>C. Digit cek buku ISBN-10 (modulo 11)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kevalidan ISBN-10 dengan persamaan Σ_{i=1}^{10} i·d_i ≡ 0 (mod 11) dan makna huruf X = 10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot menaik 1, 2, ..., 10 dari kiri</li>
    <li>Mengapa mod 11 memerlukan karakter 'X' untuk nilai 10</li>
    <li>Deteksi otomatis satu salah ketik atau tukar dua digit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ISBN-10 dinyatakan valid bila d_1 + 2d_2 + ... + 10d_{10} ≡ 0 (mod 11), dengan X mewakili angka 10 pada digit cek terakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah berbobot 10 digit lalu periksa apakah habis dibagi 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek ISBN 0-306-40615-2: 1(0)+2(3)+3(0)+4(6)+5(4)+6(0)+7(6)+8(1)+9(5)+10(2) = 0+6+0+24+20+0+42+8+45+20 = 165 = 15×11 ≡ 0 (mod 11, valid!). Latihan: cari digit cek X pada 0-19-852663-?.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus format ISBN-10 klasik (ISBN-13 mengikuti aturan EAN-13 Bab 17B).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keunggulan prima mod 11 Bab 9C. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 'X' pada akhir ISBN adalah huruf sembarang dan mengabaikannya dari penjumlahan.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi kesalahan input pada nomor akun sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa penggunaan modulus prima (seperti 11) menangkap seluruh salah ketik 1 digit sekaligus tukar dua digit bersebelahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti 1 digit salah: w_i(d'_i − d_i) ≢ 0 (mod 11) karena gcd(w_i, 11) = 1</li>
    <li>Perbandingan ketangguhan mod 10 vs. mod 11</li>
    <li>Kapan suatu kesalahan lolos tak terdeteksi (2 digit berubah saling meniadakan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan bobot relatif prima terhadap modulus prima p memastikan setiap kesalahan tunggal pada satu posisi pasti terdeteksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa gcd(|w_{i+1} − w_i|, m) untuk mengetahui apakah tukar dua posisi bersebelahan dapat tertangkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada EAN-13 (mod 10), selisih bobot |3 − 1| = 2. Jika dua digit bersebelahan berselisih 5 (misal 27 vs. 72), 2×5 = 10 ≡ 0 (mod 10) sehingga lolos! Mod 11 tidak punya kelemahan ini. Latihan: uji apakah 38 vs. 83 lolos pada EAN-13.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan teori kode deteksi galat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat FPB Bab 2D dengan desain sistem informasi. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira barcode EAN-13 mampu menangkap 100% kesalahan tukar dua digit bersebelahan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat merancang aturan cek 6 digit sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa dan melengkapi satu digit cek hilang pada simulasi nomor seri tiket menggunakan mod 7.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot 1, 2, 3, 4, 5, 6 mod 7</li>
    <li>Pencarian digit cek di posisi ke-6</li>
    <li>Verifikasi deteksi satu kesalahan ubah digit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan menunjukkan penerapan langsung kongruensi dalam rekayasa sistem validasi data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan Σ i·d_i ≡ 0 (mod 7) lalu selesaikan untuk digit cek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiket 5 digit 3-1-4-2-0 dengan bobot (1,2,3,4,5): 3+2+12+8+0 = 25 ≡ 4 (mod 7). Ditambah 6·d_6 ≡ −d_6 ≡ −4 (mod 7) → d_6 = 3? Cek: 25 + 18 = 43 ≡ 1 (salah!); 6·d_6 ≡ 3 ⇒ −d_6 ≡ 3 ⇒ <strong>d_6 = 4</strong> (25+24=49≡0!). Latihan: cari d_6 untuk 2-5-1-3-4.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi desain digit cek sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus penutup Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan koefisien bobot 6 (≡ −1 mod 7) di depan digit cek d_6.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pola angka terakhir suatu pangkat</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alat aritmetika modulo Buku 06 untuk menentukan satu, dua, bahkan tiga angka terakhir dari pangkat raksasa seperti 7^{2026} dan 3^{2026}.</p>

  <details>
  <summary><h3>A. Pola satu angka terakhir (mod 10) untuk semua basis 0–9</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan panjang siklus satu digit terakhir dari seluruh 10 digit dasar 0 hingga 9.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus 1: basis 0, 1, 5, 6</li>
    <li>Siklus 2: basis 4 (4, 6) dan 9 (9, 1)</li>
    <li>Siklus 4: basis 2, 3, 7, 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka terakhir a^k sama dengan a^k mod 10, sehingga seluruh bilangan bulat hanya mengikuti pola 10 digit satuannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi basis ke satuan → tentukan panjang siklus (1, 2, atau 4) → reduksi eksponen k mod siklus (ganti 0 dengan panjang siklus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 7^{2026}: siklus 7 adalah {7, 9, 3, 1} (panjang 4). Karena 2026 ≡ 2 (mod 4), angka terakhirnya adalah <strong>9</strong>. Untuk 2^{2026}: siklus {2, 4, 8, 6}, 2026 ≡ 2 (mod 4) → <strong>4</strong>. Latihan: tentukan angka terakhir dari 8^{1000} dan 4^{999}.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus eksponen bulat positif k ≥ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2C, Bab 6D, dan Bab 16A. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan indeks ke-0 (menulis 2^0 = 1) saat k mod 4 = 0 untuk basis 2 (seharusnya 2^4 ≡ 6!).</p>

  </details>

  <details>
  <summary><h3>B. Menentukan dua angka terakhir (mod 100) dengan mod 4 &amp; 25</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah masalah mod 100 menjadi dua sub-masalah kecil (mod 4 dan mod 25) lalu menggabungkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus ganjil berakhir 1, 3, 7, 9 → siklus pangkat ≤ 20 di mod 25</li>
    <li>Kasus berakhir 7: 7^4 = 2401 ≡ 1 (mod 100) langsung!</li>
    <li>Contoh lengkap 3^{2026} mod 100</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fakta 7^4 = 2.401 ≡ 1 (mod 100) dan 3^{20} ≡ 1 (mod 100) membuat penentuan dua digit terakhir menjadi hitungan kilat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari pangkat kecil dengan residu 1 (atau −1) mod 100, atau pecah ke mod 4 dan mod 25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 7^{2026} mod 100: karena 7^4 ≡ 1 (mod 100) dan 2026 = 4(506) + 2, langsung 7^{2026} ≡ 7^2 = <strong>49</strong>! Hitung 3^{2026} mod 100: 3^{20} ≡ 1 (mod 100), jadi 3^{2026} ≡ 3^6 = 729 ≡ <strong>29</strong>! Latihan: cari dua angka terakhir dari 9^{2026}.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus basis relatif prima terhadap 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7B dan Bab 16C dalam satu kajian kasus. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua angka ganjil juga memiliki siklus 4 pada mod 100 seperti halnya mod 10.</p>

  </details>

  <details>
  <summary><h3>C. Menangani basis genap berakhir 2, 4, 6, 8 (mod 100)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus gcd(a, 100) &gt; 1 pada penentuan dua angka terakhir menggunakan pola 2^{20} ≡ 76 (mod 100).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat istimewa 76² = 5.776 ≡ 76 (mod 100) (idempoten!)</li>
    <li>2^{20} ≡ 76 (mod 100) dan untuk k ≥ 2, 2^{20+r} ≡ 76·2^r</li>
    <li>Contoh 2^{2026} mod 100</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka 76 adalah elemen idempoten modulo 100 yang juga habis dibagi 4, sehingga 76·2^r langsung menyelesaikan seluruh pangkat 2 besar!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis k = 20q + r dengan r ≥ 2, lalu hitung 76·2^r (mod 100).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 2^{2026} mod 100: 2026 = 20(101) + 6 → 2^{2026} = (2^{20})^{101}·2^6 ≡ 76 × 64 = 4.864 ≡ <strong>64</strong>! Cek: mod 4 = 0 (benar), mod 25 = 2^{2026}≡2^6=64≡14 (benar!). Latihan: cari dua angka terakhir dari 2^{100}.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik khusus dua digit terakhir bilangan genap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kajian kasus Bab 16B ke mod 100. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 2^{2026} ≡ 2^6 (mod 100) tanpa menyertakan faktor 76 (secara kebetulan 64 sama, tetapi pada 2^{22}: 76×4=4 ≠ 4? Cek 2^{22} ≡ 4, sedangkan 2^{23} ≡ 8, dan 2^{24} ≡ 16 — cek 2^{20} = 76 ≠ 1!).</p>

  </details>

  <details>
  <summary><h3>D. Menentukan tiga angka terakhir (mod 1000) memakai kuadrat berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan metode kuadrat berulang (Bab 6C) atau pemecahan mod 8 &amp; 125 untuk menemukan 3 digit terakhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta 7^4 = 2.401 ⇒ 7^{20} ≡ 1 (mod 1000) (cek: 401×5 = 2005? tidak, gunakan binom!)</li>
    <li>Kuadrat berulang tetap ringkas untuk 3 digit terakhir</li>
    <li>Verifikasi hasil mod 100 cocok dengan Bab 18B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi binomial (2400 + 1)^5 ≡ 1 + 5(2400) = 12.001 ≡ 1 (mod 1000) membuktikan 7^{20} ≡ 1 (mod 1000) tanpa perkalian panjang!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi pangkat 7 dengan kelipatan 20, lalu cocokkan dua digit terakhirnya dengan hasil Bab 18B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 7^{2026} mod 1000: karena 7^{20} ≡ 1 (mod 1000) dan 2026 ≡ 6 (mod 20), maka 7^{2026} ≡ 7^6 = 7^4·7^2 = 2401×49 ≡ 401×49 = 19.649 ≡ <strong>649</strong>! Cocok: dua digit akhirnya 49! Latihan: cari 3 angka terakhir 7^{2027}.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup teknis mod 1000; sistem penuh CRT berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan ekspansi binomial dan kuadrat berulang Bab 6C. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sisa mod 100 sebagai jawaban tiga digit terakhir tanpa memperhitungkan angka ratusan.</p>

  </details>

  <details>
  <summary><h3>E. Arsip verifikasi dan jembatan menuju Buku 07</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh hasil kajian kasus serta memperkenalkan langkah lanjut ke persamaan kongruensi linier Buku 07.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas 1, 2, dan 3 digit terakhir 7^{2026} (9, 49, 649)</li>
    <li>Cek konsistensi berurutan (649 → 49 → 9)</li>
    <li>Transisi ke penyelesaian ax ≡ b (mod m) di Buku 07</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan berjenjang mod 1000 → mod 100 → mod 10 menjadi kendali mutu akhir yang sangat kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan digit akhir dari tiap baris sesuai satu sama lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsip: 7^{2026} mod 1000 = 649 → mod 100 = 49 → mod 10 = 9 (selaras!). Status: Buku 06 selesai dan siap melangkah ke Buku 07 (*Persamaan Kongruensi Linier*). Latihan: susun tabel serupa untuk 3^{2026}.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 06 langsung ke pembuka Buku 07. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan uji konsistensi antara hasil 3 digit, 2 digit, dan 1 digit terakhir.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Edisi ke-6). Boston: Addison-Wesley.</li>
</ul>
