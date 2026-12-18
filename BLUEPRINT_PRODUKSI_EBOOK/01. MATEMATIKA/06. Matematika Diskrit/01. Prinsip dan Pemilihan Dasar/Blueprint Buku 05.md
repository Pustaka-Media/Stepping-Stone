<h1>Kombinasi dan Pemilihan dengan Pengulangan</h1>

<h2>Daftar Bab Buku 05</h2>
<p><strong>Batas Cakupan:</strong> kombinasi tanpa pengulangan C(n,r), kombinasi dengan pengulangan H(n,r), teknik bintang dan garis (stars and bars), multiset ringkas, pembatasan batas atas dan bawah, syarat wajib serta larangan, pembagian dua kelompok, penaksiran magnitudo kombinasi, kombinasi berlapis, dan kajian kasus pemilihan pengurus. Permutasi berada di Buku 03 sampai Buku 04, sedangkan prinsip sarang merpati berada di Buku 06.</p>
<ol>
<li>Bab 1: Gagasan kombinasi</li>
<li>Bab 2: Notasi kombinasi</li>
<li>Bab 3: Kombinasi dan permutasi</li>
<li>Bab 4: Kombinasi dengan pengulangan</li>
<li>Bab 5: Teknik bintang dan garis</li>
<li>Bab 6: Multiset ringkas</li>
<li>Bab 7: Kombinasi dengan pembatasan</li>
<li>Bab 8: Kombinasi pada pemilihan tim</li>
<li>Bab 9: Kombinasi dengan syarat wajib</li>
<li>Bab 10: Kombinasi dengan syarat larangan</li>
<li>Bab 11: Memilih dua kelompok sekaligus</li>
<li>Bab 12: Kesalahan umum kombinasi</li>
<li>Bab 13: Latihan kombinasi dasar</li>
<li>Bab 14: Latihan bintang garis</li>
<li>Bab 15: Soal cerita pemilihan anggota</li>
<li>Bab 16: Menaksir besar kombinasi</li>
<li>Bab 17: Gabungan kombinasi berlapis</li>
<li>Bab 18: Kajian kasus pemilihan pengurus</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan kombinasi sebagai seleksi r objek berbeda dari n objek tanpa memperhatikan urutan terpilihnya.</p>
<details>
<summary><h3>A. Urutan tidak dihitung</h3></summary>
<p><strong>Catatan:</strong> Membedakan situasi ketika susunan {A, B} dan {B, A} dianggap satu kelompok yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu masalah seleksi mengabaikan urutan sehingga menggunakan model kombinasi.</p>
<h4>Poin bahasan</h4><p>Himpunan tak terurut {x, y}; perbedaan jabatan unik vs anggota setara.</p>
<h4>Definisi &amp; notasi</h4><p>Dua seleksi r objek sama bila himpunan anggotanya identik, tanpa memandang urutan pengambilannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji balik: tukar urutan dua objek yang sudah terpilih. Bila hasilnya tetap kelompok yang sama, gunakan kombinasi.</p>
<h4>Contoh &amp; latihan</h4><p>Memilih 2 perwakilan kelas {Dina, Rafi} sama dengan {Rafi, Dina}, sehingga dihitung 1 cara. Latihan: Tentukan mana yang memakai kombinasi: (a) memilih ketua dan wakil, (b) memilih 2 anggota piket. Kunci: (a) permutasi (urutan berarti), (b) kombinasi (urutan tak berarti).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada seleksi tanpa pengulangan dari himpunan berhingga.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh numerik tiga dari lima di Subbab B. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Mengira {A, B, C} dan {C, B, A} adalah dua tim berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh tiga dari lima</h3></summary>
<p><strong>Catatan:</strong> Mencacah manual seluruh subhimpunan berukuran 3 dari himpunan 5 elemen {A, B, C, D, E}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendaftar kesepuluh kombinasi 3-elemen dari 5 objek tanpa melewatkan satu pun.</p>
<h4>Poin bahasan</h4><p>Daftar leksikografis 10 himpunan bagian; verifikasi kelengkapan.</p>
<h4>Definisi &amp; notasi</h4><p>Banyak subhimpunan 3-elemen dari {A, B, C, D, E} adalah C(5, 3) = 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun selalu secara urut abjad agar tidak ada kelompok yang tercatat dua kali.</p>
<h4>Contoh &amp; latihan</h4><p>Daftar lengkap 3 dari 5 huruf {A,B,C,D,E}: ABC, ABD, ABE, ACD, ACE, ADE, BCD, BCE, BDE, CDE (total 10). Latihan: Sebutkan semua kombinasi 2 huruf dari {A, B, C, D}. Kunci: AB, AC, AD, BC, BD, CD (total 6).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada n = 5 dan r = 3 tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan intuisi faktorial untuk rumus umum pada Subbab C. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menulis ABC sekaligus BAC sehingga jumlah kelompok membengkak di atas 10.</p>
</details>
<details>
<summary><h3>C. Rumusnya</h3></summary>
<p><strong>Catatan:</strong> Menurunkan dan menuliskan rumus kombinasi C(n, r) = n! / [r!(n - r)!] untuk 0 &lt;= r &lt;= n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung C(n, r) dengan menyederhanakan faktor pembilang dan penyebut sebelum mengalikan.</p>
<h4>Poin bahasan</h4><p>Pembagi faktorial r!; syarat 0 &lt;= r &lt;= n; penyederhanaan pecahan.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) = n! / [r!(n - r)!] untuk bilangan bulat n &gt;= 0 dan 0 &lt;= r &lt;= n.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis r faktor terbesar dari n! di pembilang, lalu bagi dengan r! di penyebut.</p>
<h4>Contoh &amp; latihan</h4><p>Hitung C(7, 3) = (7 x 6 x 5) / (3 x 2 x 1) = 35. Latihan: Hitung C(8, 2) dan C(6, 4). Kunci: C(8, 2) = (8 x 7)/2 = 28; C(6, 4) = C(6, 2) = (6 x 5)/2 = 15.</p>
<h4>Batas Cakupan</h4><p>Khusus kombinasi tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Merumuskan pola Subbab B sebelum uji hasil Subbab D. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan faktor (n - r)! di penyebut sehingga menghitung P(n, r) / r! saja? Justru itu benar, yang salah adalah lupa membagi r!.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil kombinasi dengan memastikan nilainya bilangan bulat positif dan &lt;= P(n, r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil C(n, r) lewat perkalian balik C(n, r) x r! = P(n, r).</p>
<h4>Poin bahasan</h4><p>Uji integritas bilangan bulat; batas 1 &lt;= C(n, r) &lt;= P(n, r).</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) x r! = n! / (n - r)! = P(n, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan hasil C(n, r) dengan r! dan cocokkan apakah tepat sama dengan r faktor turun dari n.</p>
<h4>Contoh &amp; latihan</h4><p>Cek C(6, 3) = 20: 20 x 3! = 20 x 6 = 120 = 6 x 5 x 4 (benar!). Latihan: Verifikasi klaim C(7, 2) = 42. Kunci: 42 x 2! = 84 != 7 x 6 = 42; klaim salah (42 adalah P(7,2)), benar 21.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk validasi kombinasi tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Mengunci ketelitian Subbab C sebelum latihan Subbab E. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Membiarkan hasil pecahan karena salah mencoret faktor di penyebut.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Melatih pemilihan r objek dari n objek pada beragam konteks seperti menu, buku, dan kartu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal dasar pemilihan tanpa pengulangan secara cepat.</p>
<h4>Poin bahasan</h4><p>Penerjemahan cerita ke pasangan (n, r); penghitungan C(n, r).</p>
<h4>Definisi &amp; notasi</h4><p>Kata kunci 'memilih k dari n', 'tanpa memperhatikan urutan', menandakan C(n, k).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat n total, catat r yang diambil, pastikan tanpa ulang dan tak berurut, lalu hitung C(n, r).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kafetaria menyediakan 6 lauk; pembeli memilih 2 lauk berbeda: C(6, 2) = 15 paket. Latihan: Dari 9 judul novel, siswa memilih 3 judul untuk dipinjam. Berapa cara? Kunci: C(9, 3) = (9 x 8 x 7)/6 = 84 cara.</p>
<h4>Batas Cakupan</h4><p>Belum melibatkan syarat wajib, larangan, atau pengulangan.</p>
<h4>Keterkaitan</h4><p>Memantapkan Bab 1 sebelum pengecekan urutan tak penting Subbab F. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Memasukkan pengali 2 atau 6 padahal tidak ada perbedaan peran antar-objek terpilih.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Menguji pasangan daftar pilihan untuk membuktikan bahwa keduanya membentuk satu kombinasi sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyortir dua daftar panjang secara abjad atau numerik guna memastikan kesamaan himpunan.</p>
<h4>Poin bahasan</h4><p>Normalisasi urutan kanonik; uji kesamaan dua himpunan.</p>
<h4>Definisi &amp; notasi</h4><p>Himpunan S1 dan S2 sama bila setelah diurutkan, elemen ke-i S1 sama dengan elemen ke-i S2 untuk semua i.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan kedua daftar dari kecil ke besar lalu bandingkan tiap posisi.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan (R, K, M) dengan (M, R, K): setelah diurutkan keduanya menjadi (K, M, R), maka satu kombinasi. Latihan: Apakah {2, 7, 5} dan {5, 7, 3} sama? Kunci: Berbeda, setelah diurutkan menjadi {2, 5, 7} vs {3, 5, 7}.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada pengecekan kesamaan subhimpunan kecil.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar notasi baku di Bab 2. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menganggap daftar dengan jumlah elemen sama otomatis merupakan kombinasi sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Notasi kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membakukan berbagai lambang koefisien binomial beserta sifat simetri dan nilai-nilai batas untuk bilangan kecil.</p>
<details>
<summary><h3>A. Lambang yang dipakai</h3></summary>
<p><strong>Catatan:</strong> Mengenali kesetaraan penulisan C(n, r), nCr, dan koefisien binomial (n atas r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca dan menuliskan notasi kombinasi yang lazim dipakai di buku teks dan kalkulator ilmiah.</p>
<h4>Poin bahasan</h4><p>C(n, r); nCr; notasi kurung vertikal binom(n, r); indeks atas-bawah.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) = nCr = binom(n, r) = n! / [r!(n - r)!].</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan menulis tanda pecahan di dalam binom(n, r); tanda itu bukan pembagian n dibagi r.</p>
<h4>Contoh &amp; latihan</h4><p>Ketiga notasi C(10, 3), 10C3, dan binom(10, 3) sama-sama bernilai 120. Latihan: Ubah 'pilih 4 dari 9' ke dua notasi baku lalu hitung. Kunci: C(9, 4) = binom(9, 4) = 126.</p>
<h4>Batas Cakupan</h4><p>Hanya meninjau notasi standar kombinasi tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju sifat simetri di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membaca binom(6, 2) sebagai pecahan 6/2 = 3 (nilai benar 15).</p>
</details>
<details>
<summary><h3>B. Sifat simetri koefisien</h3></summary>
<p><strong>Catatan:</strong> Memahami identitas C(n, r) = C(n, n - r) sebagai keseimbangan antara 'yang dipilih' dan 'yang ditinggal'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan simetri binomial untuk memperpendek perhitungan ketika r &gt; n/2.</p>
<h4>Poin bahasan</h4><p>Bukti bijeksi komplemen; penghematan langkah hitung.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) = C(n, n - r) karena memilih r anggota tepat sama dengan memilih (n - r) anggota untuk tidak ikut.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila r &gt; n/2, ganti r dengan n - r sebelum menghitung faktorial.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menghitung C(10, 8), gunakan simetri C(10, 8) = C(10, 2) = (10 x 9)/2 = 45. Latihan: Hitung C(12, 10) menggunakan sifat simetri. Kunci: C(12, 2) = (12 x 11)/2 = 66.</p>
<h4>Batas Cakupan</h4><p>Khusus untuk identitas komplemen dasar.</p>
<h4>Keterkaitan</h4><p>Menerapkan notasi Subbab A sebelum nilai batas Subbab C. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Mengira C(10, 8) = C(10, 10 - 8) tidak berlaku karena beda ukuran r.</p>
</details>
<details>
<summary><h3>C. Nilai untuk bilangan kecil</h3></summary>
<p><strong>Catatan:</strong> Menguasai nilai-nilai batas C(n, 0) = 1, C(n, n) = 1, C(n, 1) = n, dan C(n, r) = 0 untuk r &gt; n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung menyebut nilai kasus batas tanpa perlu menjabarkan faktorial.</p>
<h4>Poin bahasan</h4><p>Kasus r = 0 (himpunan kosong), r = 1, r = n, dan r &gt; n.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, 0) = 1, C(n, n) = 1, C(n, 1) = n, dan C(n, r) = 0 jika r &lt; 0 atau r &gt; n.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan 0! = 1 untuk memverifikasi C(n, 0) = n! / (0! n!) = 1.</p>
<h4>Contoh &amp; latihan</h4><p>C(5, 0) = 1 (hanya 1 cara tidak memilih apa pun); C(5, 1) = 5; C(5, 5) = 1; C(5, 7) = 0. Latihan: Tentukan nilai C(9, 0) + C(9, 9) + C(9, 10). Kunci: 1 + 1 + 0 = 2.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup perluasan binomial Newton untuk pangkat negatif/pecahan.</p>
<h4>Keterkaitan</h4><p>Melengkapi sifat Subbab B sebelum uji Subbab D. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menulis C(n, 0) = 0 padahal himpunan kosong tetap dihitung 1 subhimpunan.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memakai identitas Pascal C(n, r) = C(n - 1, r - 1) + C(n - 1, r) untuk memverifikasi angka baris segitiga Pascal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa suatu nilai C(n, r) menggunakan dua nilai di baris sebelumnya.</p>
<h4>Poin bahasan</h4><p>Identitas rekurensi Pascal; jumlah satu baris Σ C(n, r) = 2^n.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) = C(n - 1, r - 1) + C(n - 1, r) untuk 1 &lt;= r &lt;= n - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah penjumlahan dua sel tepat di atasnya sama dengan sel yang diuji.</p>
<h4>Contoh &amp; latihan</h4><p>C(6, 2) = 15 cocok dengan C(5, 1) + C(5, 2) = 5 + 10 = 15. Latihan: Periksa C(7, 3) menggunakan baris n = 6 (C(6,2)=15, C(6,3)=20). Kunci: 15 + 20 = 35 = C(7, 3).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi baris kecil segitiga Pascal.</p>
<h4>Keterkaitan</h4><p>Menguji ketepatan Subbab B dan C sebelum penutup Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Salah menjumlahkan C(n-1, r) + C(n-1, r+1) sehingga bergeser satu kolom.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Mengaitkan jumlah total subhimpunan Σ_{r=0}^n C(n, r) = 2^n dengan ketidakpedulian terhadap urutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa memilih atau tidak memilih tiap elemen memberi 2^n subhimpunan unik.</p>
<h4>Poin bahasan</h4><p>Peta biner 0/1; identitas jumlah baris Pascal.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap elemen memiliki 2 status (masuk/tidak), sehingga Σ_{r=0}^n C(n, r) = 2^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan semua C(n, r) dari r = 0 sampai n; bandingkan dengan 2^n.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 4: C(4,0)+C(4,1)+C(4,2)+C(4,3)+C(4,4) = 1+4+6+4+1 = 16 = 2^4. Latihan: Berapa jumlah seluruh kombinasi tak kosong dari 5 buah berbeda? Kunci: 2^5 - 1 = 31.</p>
<h4>Batas Cakupan</h4><p>Khusus jumlah seluruh ukuran subhimpunan tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum perbandingan dengan permutasi di Bab 3. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan C(n, 0) = 1 saat soal meminta subhimpunan 'tidak kosong'.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Kombinasi dan permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menghubungkan langsung kombinasi dengan permutasi melalui pembagian r! sehingga pembaca tidak pernah tertukar antara keduanya.</p>
<details>
<summary><h3>A. Membagi dengan faktorial urutan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa P(n, r) = C(n, r) x r! sehingga C(n, r) = P(n, r) / r!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memfaktorkan proses permutasi menjadi 'pilih dulu (kombinasi)' lalu 'urutkan (faktorial)'.</p>
<h4>Poin bahasan</h4><p>Aturan dua tahap: pilih r anggota C(n, r), susun r anggota r!.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) = P(n, r) / r! = [n! / (n - r)!] / r!.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan ini untuk menurunkan C(n, r) dari P(n, r) dan sebaliknya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 6 pelari, ambil 3 besar: pilih 3 orang = C(6,3) = 20; urutkan juara 1-2-3 = 3! = 6; maka P(6,3) = 20 x 6 = 120. Latihan: Jika C(8, 3) = 56, tentukan P(8, 3) langsung tanpa faktorial penuh. Kunci: 56 x 3! = 56 x 6 = 336.</p>
<h4>Batas Cakupan</h4><p>Khusus objek berbeda tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju contoh pembanding di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Membagi P(n, r) dengan r bukan r!.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menyandingkan pasangan soal identik angkanya tetapi berbeda status urutan (jabatan vs anggota).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung menghitung selisih rasio r! pada kedua versi soal.</p>
<h4>Poin bahasan</h4><p>Dua kasus sejajar: P(n, r) (ketua-sekretaris-bendahara) vs C(n, r) (3 panitia setara).</p>
<h4>Definisi &amp; notasi</h4><p>Rasio P(n, r) / C(n, r) selalu tepat sama dengan r!.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca ulang apakah tiap kursi/jabatan memiliki label berbeda; jika ya pakai P, jika tidak pakai C.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 7 kandidat: (a) membentuk tim 3 orang setara -&gt; C(7, 3) = 35; (b) memilih ketua, wakil, sekretaris -&gt; P(7, 3) = 210 (tepat 3! = 6x lebih banyak). Latihan: Bandingkan 2 kata sandi huruf unik vs 2 huruf acak dari 5 huruf {A..E}. Kunci: P(5, 2) = 20 vs C(5, 2) = 10.</p>
<h4>Batas Cakupan</h4><p>Memisahkan dua model inti secara kontras.</p>
<h4>Keterkaitan</h4><p>Memperjelas Subbab A sebelum verifikasi Subbab C. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Mengira pemilihan jabatan berbeda sama saja dengan tim setara.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memastikan hubungan C(n, r) &lt;= P(n, r) dan rasio bilangan bulat r! selalu terpenuhi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi tertukarnya rumus P dan C dari besarnya hasil.</p>
<h4>Poin bahasan</h4><p>Uji kesamaan untuk r = 0 dan r = 1 (P = C); uji r &gt;= 2 (P &gt; C).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk r &gt;= 2 dan n &gt;= r: C(n, r) &lt; P(n, r) secara tegas.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah P / C menghasilkan nilai r!. Bila tidak, salah satu hitungannya keliru.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 9, r = 4: P(9,4) = 3.024, C(9,4) = 126, rasio 3.024 / 126 = 24 = 4! (tepat). Latihan: Kapan P(n, r) = C(n, r)? Kunci: Ketika r = 0 atau r = 1 (karena 0! = 1! = 1).</p>
<h4>Batas Cakupan</h4><p>Khusus perbandingan tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B menuju simpulan Subbab D. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap P(n, 1) lebih besar daripada C(n, 1).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum panduan keputusan 10 detik untuk memisahkan masalah permutasi dari kombinasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan dua pertanyaan uji: 'Boleh berulang?' dan 'Apakah urutan mengubah hasil?'.</p>
<h4>Poin bahasan</h4><p>Tabel 2x2 awal: urutan penting (P) vs tidak penting (C) untuk tanpa ulang.</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa ulang + urutan ya = P(n, r); Tanpa ulang + urutan tidak = C(n, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dengan menukar dua objek terpilih di dalam cerita soal; jika maknanya berubah maka permutasi, jika tetap sama maka kombinasi.</p>
<h4>Contoh &amp; latihan</h4><p>Tukar dua pemenang lomba lari (juara 1 &lt;-&gt; juara 2) -&gt; berubah (permutasi). Tukar dua penerima hadiah doorprize sama -&gt; tetap sama (kombinasi). Latihan: Klasifikasikan 'menyusun 3 angka dari {1..6}' dan 'mengambil 3 bola sekaligus dari kantong'. Kunci: Permutasi P(6,3)=120 dan kombinasi C(6,3)=20.</p>
<h4>Batas Cakupan</h4><p>Menutup perbandingan tanpa pengulangan sebelum masuk ke pengulangan di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan dari Bab 1-3 ke Bab 4 (dengan pengulangan). Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hanya menghafal kata 'pilih' = kombinasi padahal 'pilih ketua dan wakil' adalah permutasi.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merekam tabel komparatif P(n, r) vs C(n, r) untuk pasangan (n, r) yang sering muncul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat catatan acuan cepat yang memadukan rumus, kata kunci, dan contoh.</p>
<h4>Poin bahasan</h4><p>Tabel nilai P(n,r), r!, dan C(n,r) untuk n = 5, 6, 7.</p>
<h4>Definisi &amp; notasi</h4><p>C(n, r) = P(n, r) / r! terverifikasi untuk seluruh baris tabel.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan tiga kolom angka dan satu kolom konteks soal.</p>
<h4>Contoh &amp; latihan</h4><p>Baris (6, 3): P = 120, 3! = 6, C = 20. Latihan: Lengkapi baris (6, 2) dan (6, 4). Kunci: (6,2): P=30, 2!=2, C=15; (6,4): P=360, 4!=24, C=15.</p>
<h4>Batas Cakupan</h4><p>Menutup bagian kombinasi dasar (Bab 1-3).</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca memasuki kombinasi dengan pengulangan pada Bab 4. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa C(6, 2) = C(6, 4) sedangkan P(6, 2) != P(6, 4).</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Kombinasi dengan pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab 4 memperkenalkan pemilihan r objek dari n jenis ketika setiap jenis boleh diambil berulang kali tanpa memperhatikan urutan.</p>
<details>
<summary><h3>A. Boleh memilih ulang</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa pengulangan mengizinkan nilai r lebih besar dari n asalkan n &gt;= 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan multiset seperti {A, A, B} dari kombinasi biasa tanpa ulang.</p>
<h4>Poin bahasan</h4><p>Pemilihan berulang; multiset berunsur kembar; urutan tetap tidak dihitung.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kombinasi dengan pengulangan, {cokelat, cokelat, vanila} sama dengan {vanila, cokelat, cokelat}, tetapi berbeda dari {cokelat, vanila, vanila}.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah persediaan tiap jenis cukup untuk diambil hingga r kali.</p>
<h4>Contoh &amp; latihan</h4><p>Membeli 4 es krim dari 2 rasa {C, V} (boleh rasa sama): kombinasi mungkin {CCCC, CCCV, CCVV, CVVV, VVVV} (total 5). Latihan: Mengapa kombinasi biasa C(2, 4) tidak dapat dipakai di sini? Kunci: Karena C(2, 4) = 0 (tidak boleh mengulang), padahal soal mengizinkan pengulangan.</p>
<h4>Batas Cakupan</h4><p>Setiap jenis dianggap tak terbatas stoknya (minimal r unit tersedia).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju rumus H(n, r) pada Subbab B. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai rumus C(n, r) ketika soal secara eksplisit membolehkan pilihan sama.</p>
</details>
<details>
<summary><h3>B. Rumus bintang dan garis</h3></summary>
<p><strong>Catatan:</strong> Menurunkan rumus kombinasi dengan pengulangan H(n, r) = C(n + r - 1, r) = C(n + r - 1, n - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung banyak cara memilih r benda dari n jenis dengan pengulangan.</p>
<h4>Poin bahasan</h4><p>Notasi resmi H(n, r) = C(n + r - 1, r); jumlah bintang r, jumlah garis pemisah n - 1.</p>
<h4>Definisi &amp; notasi</h4><p>H(n, r) = C(n + r - 1, r) = (n + r - 1)! / [r!(n - 1)!] untuk n &gt;= 1 dan r &gt;= 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan n (banyak jenis/kategori) dan r (banyak benda diambil), hitung total simbol n + r - 1, lalu pilih r (atau n - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Membeli 4 buah dari 3 jenis {apel, jeruk, mangga}: n = 3, r = 4 -&gt; H(3, 4) = C(3 + 4 - 1, 4) = C(6, 4) = 15 cara. Latihan: Hitung banyak cara memilih 5 donat dari 4 rasa tersedia. Kunci: n = 4, r = 5 -&gt; H(4, 5) = C(8, 5) = C(8, 3) = 56 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus kombinasi dengan pengulangan tanpa batas atas per jenis.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab A ke contoh eksplisit tiga rasa di Subbab C. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Menukar n dan r sehingga menulis C(n + r - 1, n) alih-alih C(n + r - 1, n - 1).</p>
</details>
<details>
<summary><h3>C. Contoh tiga rasa</h3></summary>
<p><strong>Catatan:</strong> Mencacah manual seluruh kombinasi 2 bola es krim dari 3 rasa {C, V, S} untuk membuktikan H(3, 2) = 6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenumerasi semua pilihan berulang dan mencocokkannya dengan C(3 + 2 - 1, 2).</p>
<h4>Poin bahasan</h4><p>Enumerasinya: 3 kembar (CC, VV, SS) + 3 campuran (CV, CS, VS) = 6.</p>
<h4>Definisi &amp; notasi</h4><p>H(3, 2) = C(4, 2) = 6 (lebih besar dari C(3, 2) = 3 karena menambah 3 pilihan rasa ganda).</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan kasus 'semua sama' dan 'semua berbeda' untuk mengecek nilai H(n, 2).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 3 rasa {Cokelat, Vanila, Stroberi}, membeli 2 skop: CC, VV, SS, CV, CS, VS (total 6). Rumus: H(3, 2) = C(3 + 2 - 1, 2) = C(4, 2) = 6. Latihan: Hitung H(3, 3) dan pisahkan menjadi 3 sama, 2 sama 1 beda, dan 3 beda. Kunci: H(3, 3) = C(5, 3) = 10 (rincian: 3 + 6 + 1 = 10).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada n = 3 rasa untuk verifikasi langsung.</p>
<h4>Keterkaitan</h4><p>Mengonfirmasi rumus Subbab B sebelum uji Subbab D. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Mengira H(3, 2) = 3^2 = 9 (itu permutasi dengan pengulangan karena menghitung CV dan VC berbeda).</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi batas H(n, r) &gt;= C(n, r) dan kesetaraan C(n + r - 1, r) = C(n + r - 1, n - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan menggunakan C(n, r) atau n^r sebagai pengganti H(n, r).</p>
<h4>Poin bahasan</h4><p>Uji batas: C(n, r) &lt;= H(n, r) &lt;= n^r untuk n &gt;= 1, r &gt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Karena pengulangan menambah opsi tetapi urutan tetap diabaikan, H(n, r) berada di antara C(n, r) dan n^r.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jawaban Anda dengan C(n, r) (bawah) dan n^r (atas); cek pula kedua bentuk binomial.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 3, r = 4: C(3,4) = 0, H(3,4) = C(6,4) = C(6,2) = 15, n^r = 81 (0 &lt;= 15 &lt;= 81, wajar). Latihan: Cek apakah H(2, 5) = 6 memenuhi batas. Kunci: C(2,5)=0 &lt;= 6 &lt;= 2^5=32, dan C(6,5)=C(6,1)=6 (benar).</p>
<h4>Batas Cakupan</h4><p>Fokus pada verifikasi kewajaran rumus H(n, r).</p>
<h4>Keterkaitan</h4><p>Memantapkan Subbab C sebelum latihan Subbab E. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangi 1 sehingga menghitung C(n + r, r) yang terlalu besar.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Melatih identifikasi nilai n (jenis) dan r (jumlah diambil) pada soal koin, roti, dan rasa minuman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal pengulangan dengan benar meski r &gt; n maupun r &lt; n.</p>
<h4>Poin bahasan</h4><p>Soal r &lt; n (2 dari 5 jenis), r = n (3 dari 3 jenis), dan r &gt; n (6 dari 3 jenis).</p>
<h4>Definisi &amp; notasi</h4><p>Waspadai jebakan bahasa: angka yang lebih besar tidak selalu menjadi n!</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: 'Mana yang menjadi wadah/kategori (n) dan mana yang menjadi benda yang didistribusikan (r)?'.</p>
<h4>Contoh &amp; latihan</h4><p>Memilih 6 kue dari 3 rasa: n = 3 (rasa), r = 6 (kue) -&gt; H(3, 6) = C(8, 2) = 28. Latihan: Memilih 3 kartu ucapan dari 5 motif berbeda (boleh motif sama). Kunci: n = 5, r = 3 -&gt; H(5, 3) = C(7, 3) = 35.</p>
<h4>Batas Cakupan</h4><p>Belum mencakup kendala minimal/maksimal per kategori (dibahas di Bab 5-7).</p>
<h4>Keterkaitan</h4><p>Menguji penerapan penuh Bab 4 sebelum pengecekan urutan Subbab F. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Menukar n dan r sehingga menghitung C(6 + 3 - 1, 6 - 1) = C(8, 5) = 56 (salah! seharusnya C(8, 2) = 28).</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan kombinasi berulang seperti {A, B, A} dan {A, A, B} terhitung sebagai satu vektor frekuensi (2, 1, 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah daftar pilihan berulang menjadi vektor jumlah per jenis.</p>
<h4>Poin bahasan</h4><p>Representasi vektor frekuensi (x1, x2, ..., xn) dengan Σ x_i = r, x_i &gt;= 0.</p>
<h4>Definisi &amp; notasi</h4><p>Dua multiset sama jika dan hanya jika vektor frekuensi (x1, ..., xn)-nya identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kemunculan tiap jenis; abaikan urutan kemunculannya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari jenis {A, B, C}: {A, B, A, C} dan {C, A, A, B} keduanya memiliki vektor (2, 1, 1) sehingga identik. Latihan: Tuliskan vektor frekuensi untuk {B, C, B, B, A} pada jenis {A, B, C}. Kunci: (1, 3, 1).</p>
<h4>Batas Cakupan</h4><p>Menyiapkan jembatan langsung ke persamaan bulat bintang dan garis pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka Bab 5 (Teknik bintang dan garis). Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Memperlakukan urutan (2, 1, 1) sama dengan (1, 2, 1) padahal jenis yang berjumlah 2 berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Teknik bintang dan garis</h2></summary>
<p><strong>Catatan:</strong> Bab 5 menyajikan pemodelan visual bintang (*) sebagai benda identik dan garis (|) sebagai pemisah jenis untuk menyelesaikan persamaan bulat nonnegatif.</p>
<details>
<summary><h3>A. Bintang sebagai objek</h3></summary>
<p><strong>Catatan:</strong> Memahami peran r buah bintang identik (*) untuk mewakili total benda yang didistribusikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan total r benda atau konstanta ruas kanan persamaan ke jumlah bintang.</p>
<h4>Poin bahasan</h4><p>r bintang identik; solusi bulat tak negatif x1 + x2 + ... + xk = r.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah bintang selalu tepat sama dengan jumlah total benda r yang harus dibagi (tidak bergantung pada banyak jenis k).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai r terlebih dahulu, lalu bayangkan r buah tanda '*' berjajar yang akan dipotong.</p>
<h4>Contoh &amp; latihan</h4><p>Persamaan x1 + x2 + x3 = 5 menggunakan 5 bintang: * * * * *. Latihan: Berapa bintang diperlukan untuk membagikan 8 koin identik ke 3 kotak? Kunci: 8 bintang.</p>
<h4>Batas Cakupan</h4><p>Khusus benda identik (tidak dibedakan satu sama lain).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju fungsi garis pemisah di Subbab B. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Menyamakan jumlah bintang dengan jumlah variabel k alih-alih total r.</p>
</details>
<details>
<summary><h3>B. Garis sebagai pemisah jenis</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa membagi ke k kategori/wadah hanya membutuhkan tepat (k - 1) garis pemisah (|).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan diagram bintang-garis menjadi vektor solusi (x1, ..., xk) dan sebaliknya.</p>
<h4>Poin bahasan</h4><p>k wadah &lt;-&gt; k - 1 sekat; dua garis berdempetan menandakan wadah bernilai 0.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan k - 1 garis di antara r bintang, terbentuk k ruang: sebelum garis 1, antar garis, dan sesudah garis ke-(k-1).</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar k - 1 tanda '|', lalu hitung jumlah '*' di setiap ruang dari kiri ke kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Diagram * * | | * * * memiliki 5 bintang dan 2 garis (k = 3 wadah), mewakili solusi (2, 0, 3). Latihan: Terjemahkan diagram | * * * | * ke dalam vektor (x1, x2, x3). Kunci: (0, 3, 1).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk solusi tak negatif (x_i &gt;= 0); bila x_i &gt;= 1 maka kurangkan 1 tiap variabel dulu.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A untuk dihitung pada contoh dua jenis Subbab C. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Memakai k garis pemisah sehingga menghasilkan k + 1 wadah.</p>
</details>
<details>
<summary><h3>C. Contoh dua jenis</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan distribusi r bintang ke k = 2 jenis menggunakan tepat 1 garis pemisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara visual bahwa solusi x1 + x2 = r berjumlah tepat r + 1.</p>
<h4>Poin bahasan</h4><p>1 garis di antara r bintang -&gt; C(r + 1, 1) = r + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk k = 2: jumlah solusi bulat tak negatif x1 + x2 = r adalah H(2, r) = C(r + 1, 1) = r + 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftar semua pasangan (x1, r - x1) untuk x1 = 0, 1, ..., r.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x1 + x2 = 4 (4 bintang, 1 garis): |**** (0,4), *|*** (1,3), **|** (2,2), ***|* (3,1), ****| (4,0); total = 5 = C(5, 1). Latihan: Hitung solusi bulat tak negatif x1 + x2 = 10. Kunci: C(11, 1) = 11 solusi.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada k = 2 kategori tanpa batas atas tambahan.</p>
<h4>Keterkaitan</h4><p>Mengonfirmasi metode bintang-garis sebelum pengecekan Subbab D. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Menjawab r bukan r + 1 karena lupa menghitung solusi nol (0, r).</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menyertakan uji batas bawah positif (x_i &gt;= 1) menggunakan substitusi y_i = x_i - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah soal mengizinkan nilai nol atau mewajibkan tiap wadah minimal 1.</p>
<h4>Poin bahasan</h4><p>x_i &gt;= 0: C(r + k - 1, k - 1); x_i &gt;= 1: C(r - 1, k - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Dengan memberikan 1 bintang ke tiap wadah dulu, sisa bintang menjadi r - k sehingga solusi positif berjumlah C(r - 1, k - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bunyi soal: bila ada kata 'minimal satu tiap jenis', kurangkan k dari r sebelum menerapkan rumus.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x1 + x2 + x3 = 7: solusi tak negatif = C(9, 2) = 36; solusi bulat positif (x_i &gt;= 1) = C(6, 2) = 15. Latihan: Hitung solusi bulat positif x1 + x2 + x3 = 10. Kunci: Sisa 7 -&gt; C(9, 2) = 36 solusi.</p>
<h4>Batas Cakupan</h4><p>Khusus syarat minimal seragam (x_i &gt;= 1); batas atas dibahas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Membedakan kedua rumus bintang-garis sebelum penutup Subbab E. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan C(r + k - 1, k - 1) padahal soal mewajibkan setiap wadah terisi minimal satu.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa menukar dua bintang atau dua garis tidak mengubah vektor solusi (x1, ..., xk).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa yang dihitung adalah kombinasi C(r + k - 1, k - 1), bukan permutasi (r + k - 1)!.</p>
<h4>Poin bahasan</h4><p>Permutasi objek sama: (r + k - 1)! / [r!(k - 1)!] = C(r + k - 1, k - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Semua r bintang identik dan semua (k - 1) garis identik, sehingga hanya posisi garis yang menentukan solusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang hasil kali faktorial permutasi dengan pengulangan untuk membuktikan kesamaannya dengan koefisien binomial.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 3 bintang dan 2 garis (total 5 posisi): 5! / (3! 2!) = 10 = C(5, 2). Latihan: Mengapa solusi (2, 1, 0) dan (1, 2, 0) tetap dianggap BERBEDA dalam bintang-garis? Kunci: Karena wadah 1 dan wadah 2 berbeda identitasnya (misalnya apel vs jeruk).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 5 dan menyiapkan pemodelan multiset di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menghubungkan bintang-garis dengan multiset ringkas di Bab 6. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Mengira karena bintang identik, maka wadah x1 dan x2 juga tidak dibedakan.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Multiset ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab 6 memperkenalkan multiset (himpunan yang mengizinkan elemen berulang) serta cara menghitung jumlah r-kombinasi dari multiset dasar.</p>
<details>
<summary><h3>A. Menghitung objek sejenis</h3></summary>
<p><strong>Catatan:</strong> Membedakan kardinalitas total multiset dari banyaknya jenis elemen unik yang dikandungnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan multiset dalam notasi multiplisitas {m1·a1, m2·a2, ..., mk·ak}.</p>
<h4>Poin bahasan</h4><p>Notasi multiplisitas m_i; istilah tak terhingga (∞) bila stok tidak membatasi r.</p>
<h4>Definisi &amp; notasi</h4><p>Multiset M = {∞·a1, ∞·a2, ..., ∞·ak} memiliki k jenis unik; banyak r-kombinasinya adalah H(k, r) = C(r + k - 1, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis jenis unik di dalam himpunan dan cantumkan banyak kemunculannya di depan masing-masing jenis.</p>
<h4>Contoh &amp; latihan</h4><p>Kantong berisi 3 apel, 4 jeruk, dan 2 pisang ditulis M = {3·A, 4·J, 2·P}; kardinalitas total = 9, jumlah jenis k = 3. Latihan: Jika sebuah keranjang berisi {∞·M, ∞·B, ∞·H}, berapa 4-kombinasinya? Kunci: H(3, 4) = C(6, 4) = 15.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengantar multiset tak terbatas/cukup besar (multiplisitas terbatas di Bab 7).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju contoh kotak buah di Subbab B. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap kardinalitas multiset {3·A, 4·J} hanya 2 (tercampur dengan himpunan biasa).</p>
</details>
<details>
<summary><h3>B. Contoh kotak buah</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus praktis menyusun kotak buah isi r dari k jenis buah menggunakan rumus multiset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan H(k, r) dengan benar pada variasi kotak buah berkapasitas berbeda.</p>
<h4>Poin bahasan</h4><p>Pemetaan jenis buah = k, isi kotak = r; kasus bebas dan kasus tiap jenis minimal 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk kotak isi r dari k jenis buah (stok melimpah): H(k, r) = C(r + k - 1, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan mana k dan mana r; jika tiap jenis wajib minimal 1 buah, kurangkan k dari r lebih dulu.</p>
<h4>Contoh &amp; latihan</h4><p>Menyusun parsel berisi 6 buah dari 4 jenis {apel, pir, jeruk, anggur}: k = 4, r = 6 -&gt; H(4, 6) = C(9, 3) = 84 komposisi. Latihan: Jika tiap jenis buah wajib ada minimal 1 dalam parsel 6 buah itu, berapa komposisi tersisa? Kunci: Sisa 2 buah bebas ke 4 jenis -&gt; H(4, 2) = C(5, 2) = 10 komposisi.</p>
<h4>Batas Cakupan</h4><p>Stok setiap jenis buah diasumsikan minimal sebanyak r.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Subbab A sebelum verifikasi Subbab C. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Menghitung 4^6 = 4.096 (permutasi berulang) padahal buah di dalam parsel tidak berurut.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kebenaran r-kombinasi multiset dengan mencocokkan nilai r = 1, r = 2, dan jumlah batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi H(k, 1) = k dan H(k, 2) = k(k + 1)/2.</p>
<h4>Poin bahasan</h4><p>Uji r = 1 memberi k; uji r = 2 memberi C(k+1, 2) = k(k+1)/2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk k = 4: H(4, 1) = 4, H(4, 2) = 10 (4 kembar + 6 pasangan berbeda).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji rumus Anda pada r = 1 dan r = 2; bila tidak menghasilkan k dan k(k+1)/2, berarti k dan r tertukar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kotak 4 jenis buah isi 2: 4 kotak sejenis + C(4,2)=6 kotak campuran = 10 = C(5,2) (cocok!). Latihan: Hitung H(5, 2) dengan menjumlahkan kembar + campuran. Kunci: 5 + C(5, 2) = 5 + 10 = 15 = C(6, 2).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi cepat model multiset dasar.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B menuju simpulan Subbab D. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menghitung kasus kembar saat memeriksa H(k, 2).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyatukan tiga bahasa yang ekuivalen: kombinasi berulang, bintang-garis, dan r-kombinasi multiset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan satu soal yang sama ke dalam ketiga sudut pandang tersebut.</p>
<h4>Poin bahasan</h4><p>Tiga representasi ekuivalen: H(n, r) = solusi tak negatif Σ x_i = r = r-kombinasi multiset ∞.</p>
<h4>Definisi &amp; notasi</h4><p>Semua tiga model menghasilkan tepat C(n + r - 1, r) = C(n + r - 1, n - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih representasi yang paling memudahkan membaca syarat tambahan (misalnya batas bawah/atas paling mudah pada bentuk persamaan x1 + ... + xn = r).</p>
<h4>Contoh &amp; latihan</h4><p>Memilih 5 bola dari 3 warna = solusi x1+x2+x3=5 = 5-kombinasi dari {∞·M, ∞·B, ∞·H} = C(7, 2) = 21. Latihan: Tulis tiga bentuk ekuivalen untuk membeli 4 buku dari 3 judul. Kunci: H(3,4), x1+x2+x3=4, dan 4-kombinasi {∞·J1, ∞·J2, ∞·J3}; semuanya bernilai 15.</p>
<h4>Batas Cakupan</h4><p>Menutup blok Bab 4-6 sebelum pembatasan batas atas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 4-6 dan mengantar ke kendala batas atas Bab 7. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Mengira ketiga istilah tersebut memiliki rumus yang berbeda satu sama lain.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merekam tabel nilai H(k, r) kecil (k = 2..4, r = 1..5) berdampingan dengan C(k, r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat perbandingan langsung pertumbuhan kombinasi berulang terhadap kombinasi biasa.</p>
<h4>Poin bahasan</h4><p>Tabel matriks H(k, r) untuk referensi cepat.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan sifat rekursif: H(k, r) = H(k - 1, r) + H(k, r - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi baris dan kolom tabel lalu cek apakah sel di kanan-bawah sama dengan jumlah sel di atas dan di kirinya.</p>
<h4>Contoh &amp; latihan</h4><p>H(3, 4) = 15 = H(2, 4) + H(3, 3) = 5 + 10. Latihan: Gunakan sifat rekursif untuk menghitung H(4, 4) dari H(3, 4) = 15 dan H(4, 3) = 20. Kunci: 15 + 20 = 35 (= C(7, 4)).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum pembatasan atas pada Bab 7.</p>
<h4>Keterkaitan</h4><p>Menyambung ke kombinasi dengan pembatasan batas atas di Bab 7. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Menyamakan rekursi H(k, r) dengan rekursi Pascal tanpa menyesuaikan indeks k - 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Kombinasi dengan pembatasan</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membahas pembatasan batas atas per jenis (misalnya x_i &lt;= u_i) pada kombinasi dengan pengulangan menggunakan komplemen dan pengurangan pelanggaran.</p>
<details>
<summary><h3>A. Batas maksimal per jenis</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa ketika stok tiap jenis dibatasi atas (x_i &lt;= u_i), beberapa solusi bintang-garis menjadi tidak sah dan harus dibuang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan syarat batas maksimal tunggal (satu variabel x1 &lt;= u1) dengan komplemen.</p>
<h4>Poin bahasan</h4><p>Kendala atas x1 &lt;= u1; komplemen pelanggaran x1 &gt;= u1 + 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk x1 + ... + xk = r dengan x1 &lt;= u1: Total sah = H(k, r) - H(k, r - u1 - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total bebas, bentuk kejadian gagal dengan menetapkan x1 &gt;= u1 + 1 (beri u1 + 1 benda ke x1 dulu), lalu kurangkan.</p>
<h4>Contoh &amp; latihan</h4><p>Solusi bulat tak negatif x1 + x2 + x3 = 8 dengan syarat x1 &lt;= 3: total bebas = C(10, 2) = 45. Pelanggaran (x1 &gt;= 4): sisa 4 -&gt; C(6, 2) = 15. Hasil sah = 45 - 15 = 30 solusi. Latihan: Hitung solusi x1 + x2 + x3 = 7 dengan batas atas x1 &lt;= 2. Kunci: C(9, 2) - C(6, 2) = 36 - 15 = 21 solusi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas maksimal per jenis; syarat wajib minimal tunggal ada di Bab 9.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju contoh batas atas pada tiga jenis di Subbab B. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan x1 &gt;= u1 (bukan u1 + 1) saat menghitung komplemen pelanggaran.</p>
</details>
<details>
<summary><h3>B. Contoh tiga jenis</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan batas atas pada tiga variabel serentak (misalnya 0 &lt;= x_i &lt;= u) menggunakan komplemen dan inklusi-eksklusi sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuang kasus satu pelanggaran dan menambahkan kembali kasus dua pelanggaran.</p>
<h4>Poin bahasan</h4><p>Tiga jenis x1 + x2 + x3 = r dengan 0 &lt;= x_i &lt;= u; koreksi ganda.</p>
<h4>Definisi &amp; notasi</h4><p>Total sah = |S| - (|A1| + |A2| + |A3|) + (|A1∩A2| + |A1∩A3| + |A2∩A3|) - |A1∩A2∩A3|.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total bebas, kurangkan tiap pelanggaran tunggal x_i &gt;= u + 1, lalu tambahkan kembali pasangan yang sama-sama melanggar (bila 2(u+1) &lt;= r).</p>
<h4>Contoh &amp; latihan</h4><p>Solusi x1 + x2 + x3 = 10 dengan 0 &lt;= x_i &lt;= 4: |S| = C(12, 2) = 66. Satu pelanggaran (x_i &gt;= 5, sisa 5): 3 x C(7, 2) = 3 x 21 = 63. Dua pelanggaran (sisa 0): 3 x C(2, 2) = 3. Total sah = 66 - 63 + 3 = 6 solusi! Latihan: Hitung solusi x1 + x2 + x3 = 9 dengan 0 &lt;= x_i &lt;= 4. Kunci: C(11,2) - 3·C(6,2) + 0 = 55 - 45 = 10 solusi.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada 3 jenis agar inklusi-eksklusi tetap ringkas.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip Subbab A pada tiga variabel sekaligus sebelum uji Subbab C. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan kembali irisan dua pelanggaran sehingga memperoleh angka terlalu kecil atau negatif.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil batas atas dengan mencacah manual sisa distribusi kecil atau menggunakan substitusi balik y_i = u - x_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan substitusi komplemen y_i = u - x_i untuk menguji hasil dengan cepat.</p>
<h4>Poin bahasan</h4><p>Substitusi balik x_i = u - y_i; persamaan baru y1 + y2 + y3 = 3u - r.</p>
<h4>Definisi &amp; notasi</h4><p>Jika 0 &lt;= x_i &lt;= u dan x1+x2+x3 = r, maka y_i = u - x_i memenuhi y_i &gt;= 0 dan y1+y2+y3 = 3u - r.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila 3u - r &lt;= u, tidak ada batas atas baru yang terlanggar sehingga langsung terjawab H(3, 3u - r)!</p>
<h4>Contoh &amp; latihan</h4><p>Pada Subbab B (x1+x2+x3=10, 0&lt;=x_i&lt;=4): ganti y_i = 4 - x_i -&gt; y1+y2+y3 = 12 - 10 = 2. Total = H(3, 2) = C(4, 2) = 6 (persis cocok!). Latihan: Verifikasi soal latihan Subbab B (r=9, u=4) dengan y_i = 4 - x_i. Kunci: y1+y2+y3 = 12 - 9 = 3 -&gt; H(3, 3) = C(5, 3) = 10 (cocok!).</p>
<h4>Batas Cakupan</h4><p>Substitusi balik sah selama 3u - r &lt;= u (atau dengan pemotongan lanjut bila masih melebihi).</p>
<h4>Keterkaitan</h4><p>Memvalidasi Subbab B sebelum simpulan Subbab D. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa syarat y_i &lt;= u tetap berlaku jika 3u - r &gt; u.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyandingkan penanganan kendala bawah (geser langsung) vs kendala atas (komplemen/substitusi balik).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih strategi terpendek begitu melihat tanda pertidaksamaan &lt;= atau &gt;=.</p>
<h4>Poin bahasan</h4><p>Kendala bawah x_i &gt;= l_i: substitusi y_i = x_i - l_i. Kendala atas x_i &lt;= u_i: komplemen atau y_i = u_i - x_i.</p>
<h4>Definisi &amp; notasi</h4><p>Mengubah kendala bawah tidak pernah membutuhkan inklusi-eksklusi; kendala atas membutuhkannya bila banyak variabel ketat.</p>
<h4>Rumus &amp; prosedur</h4><p>Tangani seluruh kendala bawah terlebih dahulu untuk mengecilkan r, baru tangani kendala atas.</p>
<h4>Contoh &amp; latihan</h4><p>Jika x1+x2+x3=12 dengan x_i &gt;= 1 dan x_i &lt;= 5: geser dulu (y1+y2+y3=9, 0&lt;=y_i&lt;=4), lalu pakai substitusi balik (z1+z2+z3=3) -&gt; C(5,2) = 10. Latihan: Untuk x1+x2+x3=10 dengan x1&gt;=2 dan x2&lt;=3, langkah mana dulu? Kunci: Geser x1 &gt;= 2 dulu (sisa 8), lalu komplemen x2 &gt;= 4 -&gt; C(10,2) - C(6,2) = 30.</p>
<h4>Batas Cakupan</h4><p>Fokus pada efisiensi penggabungan batas bawah dan batas atas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mandiri Subbab E. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Menerapkan komplemen atas terlebih dahulu sebelum mengurangi batas bawah.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan variasi soal paket barang dengan stok terbatas tiap rak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan stok terbatas pada soal logistik nyata menggunakan batas atas.</p>
<h4>Poin bahasan</h4><p>Soal 3 jenis stok terbatas; soal batas tunggal; soal tak ada solusi (r &gt; Σ u_i).</p>
<h4>Definisi &amp; notasi</h4><p>Jika total r melebihi jumlah seluruh kapasitas maksimum Σ u_i, banyak cara selalu 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek selalu apakah r &lt;= Σ u_i sebelum mulai menghitung.</p>
<h4>Contoh &amp; latihan</h4><p>Toko punya 4 apel, 4 jeruk, 4 mangga; pembeli mengambil 11 buah. Dengan y_i = 4 - x_i -&gt; y1+y2+y3 = 1 -&gt; C(3, 1) = 3 cara. Latihan: Berapa cara membeli 13 buah dari stok tersebut? Kunci: 0 cara karena total stok hanya 12 &lt; 13.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada 2 atau 3 jenis stok terbatas.</p>
<h4>Keterkaitan</h4><p>Menguji penerapan Subbab A-D sebelum pengecekan urutan Subbab F. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Menghitung rumus tanpa menyadari r &gt; jumlah stok maksimum.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa saat membuang kasus pelanggaran, setiap solusi tidak sah hanya dibuang tepat satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji contoh batas ekstrem di mana dua variabel sama-sama menyentuh u + 1.</p>
<h4>Poin bahasan</h4><p>Identifikasi pelanggaran ganda pada vektor (u+1, u+1, 0).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap solusi yang melanggar tepat dua syarat terhitung dua kali di pengurangan tunggal sehingga wajib ditambah kembali satu kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis 1 contoh vektor pelanggaran ganda dan hitung bobotnya (+1 - 2 + 1 = 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada r = 10, u = 4: vektor (5, 5, 0) dihitung +1 di S, -1 di A1, -1 di A2, lalu +1 di A1∩A2; total bobot = 0 (terbuang tepat sekali). Latihan: Hitung bobot vektor (5, 4, 1) pada rumus tersebut. Kunci: +1 (S) - 1 (A1) = 0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketepatan bobot pencacahan batas atas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum aplikasi pemilihan tim di Bab 8. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap solusi (5, 5, 0) hanya melanggar x1 &lt;= 4 saja.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Kombinasi pada pemilihan tim</h2></summary>
<p><strong>Catatan:</strong> Bab 8 menerapkan kombinasi tanpa pengulangan pada pembentukan tim, panitia, dan regu dari satu atau dua kelompok anggota.</p>
<details>
<summary><h3>A. Memilih anggota tim</h3></summary>
<p><strong>Catatan:</strong> Mengenali ciri pemilihan tim setara di mana tidak ada pembedaan jabatan antar-anggota terpilih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerjemahkan syarat ukuran tim dan kelompok asal ke ekspresi kombinasi.</p>
<h4>Poin bahasan</h4><p>Kandidat n; ukuran tim r; kasus satu kelompok vs dua kelompok (aturan perkalian).</p>
<h4>Definisi &amp; notasi</h4><p>Membentuk tim r orang dari n kandidat setara: C(n, r). Bila r1 dari grup A dan r2 dari grup B: C(n1, r1) x C(n2, r2).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh anggota tim berstatus setara dan tidak merangkap dua peran berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Memilih 4 pemain dari 9 siswa: C(9, 4) = 126 tim. Latihan: Memilih 2 putra dari 5 dan 2 putri dari 6. Kunci: C(5, 2) x C(6, 2) = 10 x 15 = 150 tim.</p>
<h4>Batas Cakupan</h4><p>Khusus komposisi tim tanpa syarat wajib/larangan (dibahas di Bab 9-10).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju contoh tim tiga orang di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan C(n1, r1) + C(n2, r2) padahal kedua kelompok dipilih serentak (seharusnya dikali).</p>
</details>
<details>
<summary><h3>B. Contoh tim tiga orang</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan kasus pembentukan tim 3 orang dengan berbagai komposisi (bebas, minimal 1 putri, tepat 2 putra).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membagi soal tim 3 orang ke dalam kasus-kasus saling lepas berdasarkan komposisi.</p>
<h4>Poin bahasan</h4><p>Kelompok 4 putra dan 3 putri; tim 3 orang (bebas, tepat 2P-1W, minimal 1W).</p>
<h4>Definisi &amp; notasi</h4><p>Cek jumlah partisi: (3P-0W) + (2P-1W) + (1P-2W) + (0P-3W) = C(7, 3) = 35.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tiap komposisi dengan aturan perkalian lalu jumlahkan kasus saling lepas.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 4 putra dan 3 putri, dibentuk tim 3 orang: bebas = C(7, 3) = 35; tepat 2P-1W = C(4,2)xC(3,1) = 6 x 3 = 18; minimal 1 putri = 35 - C(4, 3) = 35 - 4 = 31 tim. Latihan: Hitung banyak tim 3 orang dengan tepat 1 putra dan 2 putri. Kunci: C(4, 1) x C(3, 2) = 4 x 3 = 12 tim.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada ukuran tim tepat 3 orang.</p>
<h4>Keterkaitan</h4><p>Menunjukkan penerapan Subbab A sebelum verifikasi Subbab C. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Memakai cara 'pilih 1 putri dulu, lalu 2 bebas dari sisa 6' (3 x C(6,2) = 45) yang menggandakan tim dengan 2 atau 3 putri.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menggunakan identitas jumlah partisi komposisi (identitas Vandermonde) untuk memvalidasi seluruh kasus tim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan jumlah seluruh komposisi selalu tepat sama dengan C(n1 + n2, r).</p>
<h4>Poin bahasan</h4><p>Identitas Vandermonde: Σ C(n1, k) C(n2, r - k) = C(n1 + n2, r).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Subbab B (4P, 3W, r=3): 4 + 18 + 12 + 1 = 35 = C(7, 3).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan semua kasus (0, 1, 2, 3 putri); bila tidak sama dengan 35, ada komposisi yang ganda hitung.</p>
<h4>Contoh &amp; latihan</h4><p>Hasil salah 45 (dari 3 x C(6,2)) langsung terbongkar karena 45 &gt; 35 = C(7, 3). Latihan: Verifikasi 5P dan 4W untuk tim 3 orang: 3P(10) + 2P1W(40) + 1P2W(30) + 3W(4). Kunci: Total 84 = C(9, 3) (valid!).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi partisi tim dua kelompok.</p>
<h4>Keterkaitan</h4><p>Mengunci ketepatan Subbab B sebelum simpulan Subbab D. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan jawaban benar tanpa mengecek apakah melebihi C(n1 + n2, r).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan perbedaan 'minimal 1' (komplemen atau jumlah kasus) vs 'tepat k' pada pemilihan tim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghindari jebakan ganda hitung yang sering muncul pada kata 'minimal satu'.</p>
<h4>Poin bahasan</h4><p>Kontras 'tepat 1' vs 'minimal 1' = Total - Tanpa.</p>
<h4>Definisi &amp; notasi</h4><p>Minimal 1 anggota W = C(n1 + n2, r) - C(n1, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan komplemen setiap kali kata 'minimal satu' muncul agar tidak tergoda memilih 1 lalu sisa bebas.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 5 pria dan 4 wanita, tim 4 orang dengan minimal 1 wanita: C(9,4) - C(5,4) = 126 - 5 = 121 tim. Latihan: Mengapa 4 x C(8,3) = 224 salah? Kunci: Karena melebihi total semesta 126 dan menghitung ganda tim beranggotakan &gt;= 2 wanita.</p>
<h4>Batas Cakupan</h4><p>Khusus strategi memilih komposisi dua kategori.</p>
<h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju syarat wajib anggota tertentu di Bab 9. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai strategi 'pilih 1 wajib dulu, sisa bebas' untuk syarat 'minimal 1 dari kelompok'.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada pelabelan tersembunyi (seperti 'kapten') ketika memakai kombinasi pada tim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan rumus bila ada 1 kapten + (r - 1) anggota setara.</p>
<h4>Poin bahasan</h4><p>Tim biasa C(n, r) vs tim dengan kapten n x C(n - 1, r - 1).</p>
<h4>Definisi &amp; notasi</h4><p>Memilih tim r orang lalu menunjuk 1 kapten menghasilkan r x C(n, r) = n x C(n - 1, r - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan tahap pemilihan anggota setara dari tahap penunjukan peran unik.</p>
<h4>Contoh &amp; latihan</h4><p>Tim 3 orang dari 6 siswa tanpa kapten = C(6, 3) = 20. Dengan 1 kapten + 2 anggota biasa = 6 x C(5, 2) = 60. Latihan: Hitung banyak tim 4 orang dari 7 siswa jika ada 1 kapten. Kunci: 7 x C(6, 3) = 7 x 20 = 140 tim.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum syarat anggota wajib di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dengan syarat anggota wajib pada Bab 9. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Mengalikan r! penuh padahal hanya satu peran kapten yang dibedakan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Kombinasi dengan syarat wajib</h2></summary>
<p><strong>Catatan:</strong> Bab 9 memfokuskan kasus ketika satu atau beberapa anggota tertentu harus masuk ke dalam kelompok pilihan.</p>
<details>
<summary><h3>A. Satu anggota harus ikut</h3></summary>
<p><strong>Catatan:</strong> Menangani syarat 1 anggota spesifik wajib terpilih dengan memasukkannya terlebih dahulu lalu memilih sisa r - 1 dari n - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereduksi masalah (n, r) dengan w anggota wajib menjadi C(n - w, r - w).</p>
<h4>Poin bahasan</h4><p>Pengurangan n dan r secara serentak; rumus C(n - w, r - w).</p>
<h4>Definisi &amp; notasi</h4><p>Jika w anggota tertentu wajib masuk tim berukuran r dari n kandidat: banyak cara = C(n - w, r - w).</p>
<h4>Rumus &amp; prosedur</h4><p>Keluarkan w anggota wajib dari daftar kandidat dan kurangi kuota tim sebesar w, lalu hitung kombinasi sisanya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 8 kandidat dipilih 4 orang, tetapi ketua kelas wajib ikut: sisa memilih 3 dari 7 orang = C(7, 3) = 35 cara. Latihan: Jika 2 anggota tertentu wajib ikut dalam tim 5 orang dari 10 kandidat, berapa cara? Kunci: C(10 - 2, 5 - 2) = C(8, 3) = 56 cara.</p>
<h4>Batas Cakupan</h4><p>Syarat wajib menunjuk orang/objek spesifik (berbeda dari 'minimal 1 dari kelompok' di Bab 8).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju verifikasi Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengurangi r saja tanpa mengurangi n (atau sebaliknya).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi C(n - 1, r - 1) melalui identitas Pascal C(n, r) = C(n - 1, r - 1) + C(n - 1, r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa kasus 'A wajib ikut' + 'A tidak ikut' selalu sama dengan C(n, r).</p>
<h4>Poin bahasan</h4><p>Partisi biner atas satu anggota A: ikut vs tidak ikut.</p>
<h4>Definisi &amp; notasi</h4><p>C(n - 1, r - 1) + C(n - 1, r) = C(n, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kasus A ikut dengan kasus A tidak ikut; pastikan hasilnya tepat sama dengan C(n, r).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 8, r = 4: A ikut = C(7, 3) = 35; A tidak ikut = C(7, 4) = 35; jumlah = 70 = C(8, 4) (cocok!). Latihan: Verifikasi untuk n = 7, r = 3. Kunci: C(6,2) + C(6,3) = 15 + 20 = 35 = C(7,3).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada verifikasi satu anggota wajib.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab A menuju simpulan Subbab C. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Salah mengira proporsi A ikut selalu 1/2 (hanya benar saat r = n/2; umumnya r/n).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan kasus 'dua anggota wajib bersama-sama atau tidak sama sekali' (all-or-nothing).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung gabungan C(n - 2, r - 2) + C(n - 2, r).</p>
<h4>Poin bahasan</h4><p>Dua kasus saling lepas: keduanya ikut vs keduanya absen.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A dan B sepakat harus selalu bersama: total = C(n - 2, r - 2) + C(n - 2, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Pecah jadi dua cabang terpisah lalu jumlahkan hasilnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 7 siswa dipilih 4 orang, namun Ani dan Budi sepakat bersama atau absen: keduanya ikut = C(5, 2) = 10; keduanya absen = C(5, 4) = 5; total = 15 cara. Latihan: Hitung untuk 8 siswa memilih 3 orang dengan syarat sama. Kunci: C(6, 1) + C(6, 3) = 6 + 20 = 26 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus syarat wajib berpasangan all-or-nothing.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A sebelum penulisan rapi Subbab D. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan kasus 'keduanya tidak ikut' sehingga hanya menghitung C(n - 2, r - 2).</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Menyusun format solusi syarat wajib yang memisahkan sisa kandidat, sisa kuota, dan alasan pengurangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis langkah reduksi n - w dan r - w secara eksplisit dan mudah diperiksa.</p>
<h4>Poin bahasan</h4><p>Format 3 baris: Daftar Wajib -&gt; Sisa (n - w, r - w) -&gt; Evaluasi C.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kali ada w anggota wajib, tulis 'w wajib = 1 cara penguncian'.</p>
<h4>Rumus &amp; prosedur</h4><p>Hindari mengalikan w! karena anggota wajib sudah dikunci masuk himpunan tak berurut.</p>
<h4>Contoh &amp; latihan</h4><p>Memilih 5 dari 9 orang, 2 wajib: (1) 2 wajib terkunci; (2) sisa n' = 7, r' = 3; (3) C(7, 3) = 35. Latihan: Tulis rapi untuk memilih 4 dari 11 orang dengan 3 orang wajib. Kunci: n'=8, r'=1 -&gt; C(8, 1) = 8 cara.</p>
<h4>Batas Cakupan</h4><p>Menekankan kerapian langkah reduksi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan penutup Bab 9 di Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengalikan 2! pada 2 anggota wajib padahal kombinasi tidak memperhatikan urutan.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum pola syarat wajib dalam satu tabel sebelum memasuki syarat larangan di Bab 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan nilai C(n - w, r - w) untuk w = 0, 1, 2, dan w = r.</p>
<h4>Poin bahasan</h4><p>Kasus batas w = r memberi C(n - r, 0) = 1 cara.</p>
<h4>Definisi &amp; notasi</h4><p>Semakin banyak anggota wajib, semakin kecil ruang pilihan yang tersisa.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan contoh n = 8, r = 4 untuk w = 0..4 sebagai pegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk (8, 4): w=0 -&gt; 70, w=1 -&gt; 35, w=2 -&gt; 15, w=3 -&gt; 5, w=4 -&gt; 1. Latihan: Berapa banyak cara memilih 3 orang dari 9 bila 3 orang tertentu sudah wajib masuk? Kunci: C(6, 0) = 1 cara.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum beralih ke syarat larangan di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menghubungkan syarat wajib (Bab 9) dengan syarat larangan (Bab 10). Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menulis C(6, 0) = 0 ketika w = r.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Kombinasi dengan syarat larangan</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membahas pemilihan kombinasi saat satu atau beberapa anggota tertentu dilarang terpilih, baik secara tunggal maupun sebagai pasangan yang tidak boleh bersama.</p>
<details>
<summary><h3>A. Satu anggota tak boleh ikut</h3></summary>
<p><strong>Catatan:</strong> Mengeluarkan anggota terlarang dari daftar kandidat tanpa mengurangi kuota tim r.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung C(n - d, r) ketika d anggota spesifik dilarang ikut serta.</p>
<h4>Poin bahasan</h4><p>Pengurangan n saja; kuota r tetap; rumus C(n - d, r).</p>
<h4>Definisi &amp; notasi</h4><p>Jika d anggota tertentu dilarang masuk tim r orang dari n kandidat: hasil = C(n - d, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Hapus d orang terlarang dari himpunan kandidat, pastikan n - d &gt;= r, lalu hitung C(n - d, r).</p>
<h4>Contoh &amp; latihan</h4><p>Dari 9 siswa dipilih 4 orang, tetapi Andi sedang sakit sehingga tidak bisa ikut: sisa 8 siswa, kuota tetap 4 -&gt; C(8, 4) = 70 cara. Latihan: Jika 2 dari 10 kandidat mengundurkan diri saat memilih 3 orang, berapa cara tersisa? Kunci: C(8, 3) = 56 cara.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada larangan individu tertentu; larangan pasangan bersama dibahas di Subbab C.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 setelah syarat wajib di Bab 9. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengurangi n sekaligus r (seharusnya r tetap karena kuota tim tidak berkurang).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi C(n - 1, r) dengan memastikan jumlahnya ditambah syarat wajib C(n - 1, r - 1) sama dengan C(n, r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek rasio (n - r) / n antara kasus dilarang vs total semesta.</p>
<h4>Poin bahasan</h4><p>Rasio komplemen: C(n - 1, r) / C(n, r) = (n - r) / n.</p>
<h4>Definisi &amp; notasi</h4><p>Peluang acak satu anggota A tidak terpilih adalah (n - r) / n.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan C(n, r) dengan (n - r) / n untuk memastikan hasil sama dengan C(n - 1, r).</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 9, r = 4: C(9, 4) = 126; rasio (9 - 4)/9 = 5/9; 126 x 5/9 = 70 = C(8, 4) (cocok!). Latihan: Verifikasi n = 10, r = 3 dengan rasio komplemen. Kunci: C(10,3)=120; 120 x 7/10 = 84 = C(9, 3).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi larangan satu anggota.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab A sebelum larangan pasangan di Subbab C. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Salah memakai rasio r / n (itu untuk anggota wajib ikut).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan kasus 'dua anggota tertentu (A dan B) tidak boleh terpilih bersama-sama'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan komplemen C(n, r) - C(n - 2, r - 2) untuk larangan berpasangan.</p>
<h4>Poin bahasan</h4><p>Komplemen pasangan terlarang; perbandingan dengan jumlah tiga kasus terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Total sah = C(n, r) - C(n - 2, r - 2) = C(n - 2, r) + 2·C(n - 2, r - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total bebas, kurangkan kasus ketika A dan B keduanya terpilih sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 8 kandidat dipilih 4 orang, namun Rani dan Sinta tidak boleh sama-sama terpilih: total = C(8,4) = 70; keduanya ikut = C(6,2) = 15; hasil sah = 70 - 15 = 55 cara. Latihan: Hitung untuk 7 kandidat memilih 3 orang bila dua orang tertentu tak boleh bersama. Kunci: C(7,3) - C(5,1) = 35 - 5 = 30 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus satu pasangan yang tidak boleh bersama.</p>
<h4>Keterkaitan</h4><p>Membedakan larangan tunggal vs berpasangan sebelum penulisan rapi Subbab D. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan C(n - 2, r - 1) alih-alih C(n - 2, r - 2) untuk kasus keduanya ikut.</p>
</details>
<details>
<summary><h3>D. Menuliskan rapi</h3></summary>
<p><strong>Catatan:</strong> Menyusun struktur jawaban kombinasi dengan syarat larangan agar terhindar dari tumpang tindih kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih antara metode langsung (buang anggota terlarang) vs komplemen (buang pasangan terlarang).</p>
<h4>Poin bahasan</h4><p>Larangan tunggal -&gt; langsung reduksi n; larangan berpasangan -&gt; komplemen.</p>
<h4>Definisi &amp; notasi</h4><p>Tulis himpunan kandidat tersisa atau kejadian yang dikurangkan secara tegas sebelum menghitung angka.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan baris Total, baris Dilarang, dan baris Selisih agar mudah dicek ulang.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 10 orang dipilih 4 dengan (X, Y) tidak boleh bersama: Total = C(10,4) = 210; (X,Y ikut) = C(8,2) = 28; Sah = 210 - 28 = 182. Latihan: Tulis rapi untuk 9 orang dipilih 3 dengan 1 orang dilarang dan 1 orang lain wajib. Kunci: Buang 1 larangan (n'=8), kunci 1 wajib (n''=7, r''=2) -&gt; C(7, 2) = 21.</p>
<h4>Batas Cakupan</h4><p>Menekankan kejelasan alur penyelesaian.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan mandiri Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan kedua syarat tanpa memeriksa apakah orang yang dilarang adalah orang yang sama.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Melatih variasi soal larangan tunggal, ganda, dan berpasangan pada pemilihan menu, buku, dan delegasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan berbagai konteks larangan tanpa salah memilih rumus.</p>
<h4>Poin bahasan</h4><p>Soal larangan 2 individu; soal 1 pasangan bentrok; soal kombinasi wajib + larangan.</p>
<h4>Definisi &amp; notasi</h4><p>Cek selalu batas bawah n - d &gt;= r agar hasil tidak bernilai 0 tanpa disadari.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan larangan satu per satu; terapkan komplemen bila larangan berbunyi 'tidak boleh bersamaan'.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 6 buku fiksi dan 4 nonfiksi dipilih 4 buku tanpa boleh menyertakan 2 buku nonfiksi yang sudah dibaca: kandidat efektif = 6 + 2 = 8 -&gt; C(8, 4) = 70. Latihan: Dari 8 siswa dipilih 3 orang, A dan B menolak satu tim. Berapa cara? Kunci: C(8,3) - C(6,1) = 56 - 6 = 50 cara.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada maksimal dua pasangan terlarang.</p>
<h4>Keterkaitan</h4><p>Menguji penerapan penuh Bab 10 sebelum cek urutan Subbab F. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap 'A dan B tidak boleh bersama' sama dengan 'A tidak boleh ikut dan B tidak boleh ikut'.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan saat menghitung komplemen pasangan bentrok {A, B}, tim {A, B, C} dan {B, A, C} hanya dikurangkan sekali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan metode komplemen terhadap penjumlahan tiga kasus saling lepas.</p>
<h4>Poin bahasan</h4><p>Tiga kasus sah: (A saja), (B saja), (keduanya absen).</p>
<h4>Definisi &amp; notasi</h4><p>C(n - 2, r - 1) + C(n - 2, r - 1) + C(n - 2, r) = C(n, r) - C(n - 2, r - 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek contoh kecil Subbab C memakai ketiga kasus tersebut; pastikan hasilnya tepat sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 8, r = 4: A saja = C(6,3)=20; B saja = C(6,3)=20; keduanya absen = C(6,4)=15; jumlah = 20+20+15 = 55 (sama dengan komplemen!). Latihan: Verifikasi n = 7, r = 3 dengan cara tiga kasus. Kunci: C(5,2)+C(5,2)+C(5,3) = 10+10+10 = 30 (sama dengan 35 - 5!).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum pembagian menjadi dua kelompok di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 10 dengan pembagian tim di Bab 11. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menghitung kasus 'A dan B keduanya ikut' sebesar 2 x C(n - 2, r - 2) karena menganggap urutan AB dan BA berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Memilih dua kelompok sekaligus</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membahas pembagian himpunan beranggota n menjadi dua tim berbeda (berlabel atau tidak berlabel) menggunakan perkalian kombinasi.</p>
<details>
<summary><h3>A. Membagi menjadi dua tim</h3></summary>
<p><strong>Catatan:</strong> Membedakan pembagian ke dua tim bernama (Tim A dan Tim B) dari dua tim setara tanpa nama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kapan harus membagi 2! pada pembagian dua tim berukuran sama.</p>
<h4>Poin bahasan</h4><p>Tim berlabel: C(n, k) x C(n - k, n - k) = C(n, k). Tim tak berlabel berukuran sama (n = 2k): C(2k, k) / 2!.</p>
<h4>Definisi &amp; notasi</h4><p>Jika k != n - k, ukuran membedakan kedua tim secara alami sehingga tidak dibagi 2!.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah menukar seluruh isi Tim 1 dengan Tim 2 menghasilkan pembagian yang sama? Jika ya, bagi 2!.</p>
<h4>Contoh &amp; latihan</h4><p>Membagi 6 orang ke Tim Merah (3 orang) dan Tim Biru (3 orang): C(6, 3) = 20. Jika kedua tim tanpa nama (hanya dipasangkan tanding): 20 / 2 = 10 pembagian. Latihan: Membagi 7 orang ke grup isi 3 dan grup isi 4 (tanpa nama). Kunci: C(7, 3) = 35 (tidak dibagi 2 karena ukuran berbeda!).</p>
<h4>Batas Cakupan</h4><p>Khusus pembagian menjadi tepat dua kelompok.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju contoh enam orang di Subbab B. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Membagi C(7, 3) dengan 2 padahal grup isi 3 dan grup isi 4 tidak bisa saling tertukar.</p>
</details>
<details>
<summary><h3>B. Contoh enam orang</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan berbagai skenario membagi tepat 6 orang menjadi dua tim (2-4, 3-3 berlabel, dan 3-3 tak berlabel).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan angka 15, 20, dan 10 pada pemisahan 6 orang.</p>
<h4>Poin bahasan</h4><p>Partisi 6 = 2 + 4 (15 cara), 6 = 3 + 3 berlabel (20 cara), 6 = 3 + 3 tak berlabel (10 cara).</p>
<h4>Definisi &amp; notasi</h4><p>Cek langsung: C(6, 2) = 15, C(6, 3) = 20, C(6, 3) / 2 = 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan contoh 1 pasangan pembagian {1,2,3} vs {4,5,6} untuk melihat apakah pertukarannya identik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 6 orang {1..6}: {1,2,3} melawan {4,5,6} sama saja dengan {4,5,6} melawan {1,2,3}, sehingga pembagian tanpa label berjumlah 20 / 2 = 10. Latihan: Bila 6 orang dibagi menjadi tim jaga pagi (2), siang (2), dan malam (2), 3 tim berlabel, berapa caranya? Kunci: C(6,2) x C(4,2) x C(2,2) = 15 x 6 x 1 = 90 cara.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada tepat n = 6 orang.</p>
<h4>Keterkaitan</h4><p>Memperjelas Subbab A sebelum verifikasi Subbab C. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menjawab 20 untuk pertandingan 3 vs 3 sehingga menghitung setiap laga dua kali.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil pembagian dua kelompok dengan memilih grup kedua lebih dulu atau mendaftar pasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfirmasi kesamaan C(n, k) = C(n, n - k) dan menguji rumus koefisien multinomial.</p>
<h4>Poin bahasan</h4><p>Koefisien multinomial n! / (k1! k2!); pembagian m grup sama ukuran: bagi m!.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 3 grup berukuran sama k (n = 3k) tanpa label: (3k)! / [(k!)^3 x 3!].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung dari sisi pertama lalu dari sisi kedua; periksa faktor pembagi untuk grup berukuran sama.</p>
<h4>Contoh &amp; latihan</h4><p>Membagi 8 orang ke 2 tim sama besar tanpa nama: C(8,4) / 2 = 70 / 2 = 35. Cek rumus multinomial: 8! / (4! 4! 2!) = 40.320 / 1.152 = 35 (cocok!). Latihan: Hitung banyak cara membagi 4 orang menjadi 2 pasangan tanpa label. Kunci: C(4, 2) / 2 = 6 / 2 = 3 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus validasi pembagian grup berlabel dan tak berlabel.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Membagi 2 grup isi 2 dengan 2! lalu lupa bahwa C(4,2) sudah berisi pasangan.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun aturan praktis pemilihan dua kelompok sekaligus (baik dari satu sumber maupun dua sumber berbeda).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dua konteks: partisi 1 himpunan vs pemilihan 2 himpunan terpisah (Bab 8).</p>
<h4>Poin bahasan</h4><p>Partisi 1 himpunan: C(n, k1) x C(n - k1, k2); 2 himpunan terpisah: C(n1, r1) x C(n2, r2).</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan utama terletak pada apakah n berkurang setelah pemilihan pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai apakah kandidat tim kedua berasal dari 'sisa orang' atau dari 'kelompok berbeda sama sekali'.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 10 orang, pilih 3 untuk panitia inti dan 2 dari sisanya untuk seksi acara: C(10,3) x C(7,2) = 120 x 21 = 2.520. Latihan: Mengapa di sini tidak dibagi 2!? Kunci: Karena panitia inti dan seksi acara memiliki peran/label berbeda.</p>
<h4>Batas Cakupan</h4><p>Menyatukan aturan perkalian kombinasi Bab 8 dan Bab 11.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan urutan Subbab E. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan C(10, 3) x C(10, 2) sehingga membolehkan seseorang masuk kedua panitia sekaligus.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan urutan di dalam tiap kelompok maupun antar-kelompok tak bernama tidak terhitung ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi ganda hitung ketika ada dua tingkat kesetaraan.</p>
<h4>Poin bahasan</h4><p>Faktor k! untuk urutan internal dan m! untuk m grup identik.</p>
<h4>Definisi &amp; notasi</h4><p>Membagi 6 orang menjadi 3 pasangan tak bernama: 6! / (2^3 x 3!) = 720 / 48 = 15 cara.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dengan orang pertama (1): pasangkan 1 dengan 5 opsi; orang sisa pertama dengan 3 opsi; terakhir 1 opsi -&gt; 5 x 3 x 1 = 15.</p>
<h4>Contoh &amp; latihan</h4><p>Dua metode memberi 15 pasangan (cocok!). Latihan: Gunakan metode 'pasangkan elemen pertama' untuk membagi 8 orang menjadi 4 pasang tak bernama. Kunci: 7 x 5 x 3 x 1 = 105 cara.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum katalog kesalahan umum kombinasi di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori ke analisis kesalahan di Bab 12. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menghitung 6! / 2^3 = 90 untuk 3 pasangan tak bernama (lupa membagi 3! untuk urutan ketiga pasangan).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mengidentifikasi tiga kesalahan tersering dalam kombinasi (memakai permutasi, salah pengulangan, dan lupa pembatasan) beserta cara memperbaikinya.</p>
<details>
<summary><h3>A. Memakai rumus permutasi</h3></summary>
<p><strong>Catatan:</strong> Mengenali kelebihan faktor r! ketika P(n, r) keliru digunakan pada soal pemilihan tanpa urutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu langsung mendeteksi dan memperbaiki kesalahan memakai P(n, r) alih-alih C(n, r).</p>
<h4>Poin bahasan</h4><p>Rasio kesalahan P(n, r) / C(n, r) = r!.</p>
<h4>Definisi &amp; notasi</h4><p>Bila jawaban melebihi batas masuk akal untuk pemilihan grup, periksa apakah pembagian r! terlewat.</p>
<h4>Rumus &amp; prosedur</h4><p>Tukar dua anggota terpilih pada contoh konkret; bila sama saja, bagi jawaban Anda dengan r!.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim keliru: 'Memilih 3 anggota piket dari 8 siswa ada P(8, 3) = 336 cara.' Perbaikan: urutan tidak penting, jadi bagi 3! = 6 -&gt; C(8, 3) = 56 cara. Latihan: Koreksi klaim 'memilih 2 buku dari 7 ada 42 cara'. Kunci: Salah pakai P(7,2); hasil benar C(7, 2) = 21 cara.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kesalahan urutan (tanpa pengulangan).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju kesalahan pengulangan di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Langsung mengalikan 8 x 7 x 6 tanpa membagi 3! pada soal tim.</p>
</details>
<details>
<summary><h3>B. Salah menerapkan pengulangan</h3></summary>
<p><strong>Catatan:</strong> Mengenali kesalahan memakai C(n, r) pada soal yang membolehkan pengulangan, atau memakai H(n, r) pada soal yang melarang pengulangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kedua kasus serta menghitung selisih akibat pengulangan (H(n, r) - C(n, r)).</p>
<h4>Poin bahasan</h4><p>Kesalahan 1: lupa pengulangan (kurang kasus kembar). Kesalahan 2: memakai H(n, r) saat stok unik.</p>
<h4>Definisi &amp; notasi</h4><p>H(n, r) = C(n + r - 1, r) hanya sah jika tiap jenis boleh dipilih lebih dari sekali.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kalimat soal: adakah kata 'boleh sama', 'stok melimpah', atau r &gt; n? Jika tidak, gunakan C(n, r).</p>
<h4>Contoh &amp; latihan</h4><p>Klaim keliru: 'Membeli 3 donat dari 4 rasa (boleh rasa sama) ada C(4, 3) = 4 cara.' Kesalahan: lupa pengulangan sehingga membuang pilihan seperti (C,C,V) dan (C,C,C). Perbaikan: H(4, 3) = C(4 + 3 - 1, 3) = C(6, 3) = 20 cara. Latihan: Sebaliknya, mengapa klaim 'memilih 2 siswa dari 5 untuk lomba menghasilkan H(5, 2) = 15 cara' salah? Kunci: Satu siswa tidak bisa dipilih dua kali; hasil benar C(5, 2) = 10 cara.</p>
<h4>Batas Cakupan</h4><p>Khusus kesalahan status pengulangan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab A menuju kesalahan pembatasan di Subbab C. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Menukar n dan r di dalam rumus H(n, r) = C(n + r - 1, r).</p>
</details>
<details>
<summary><h3>C. Lupa pembatasan</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kesalahan mengabaikan syarat batas bawah (minimal), batas atas (maksimal), atau anggota wajib/larangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan jumlah solusi ilegal yang masih masuk ke dalam hitungan awal.</p>
<h4>Poin bahasan</h4><p>Pelanggaran batas bawah x_i &gt;= 1; pelanggaran batas atas x_i &lt;= u_i; lupa reduksi w wajib.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap solusi yang melanggar kendala harus dibuang melalui geser variabel atau komplemen.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil 1 solusi ekstrem dari rumus awal (misalnya semua benda di 1 jenis: (r, 0, 0)), lalu uji terhadap seluruh syarat soal.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: 'Solusi bulat x1 + x2 + x3 = 8 dengan syarat x_i &gt;= 1 dan x1 &lt;= 3.' Klaim keliru: menjawab C(10, 2) = 45 (lupa kedua batas!). Perbaikan: geser x_i &gt;= 1 dulu menjadi y1 + y2 + y3 = 5 dengan y1 &lt;= 2. Total bebas = C(7, 2) = 21; pelanggaran (y1 &gt;= 3, sisa 2) = C(4, 2) = 6; hasil sah = 21 - 6 = 15 solusi. Latihan: Cek mengapa jawaban C(7, 2) = 21 masih salah pada soal tersebut. Kunci: Masih memuat 6 solusi ilegal dengan x1 &gt;= 4 (misalnya (4, 2, 2) dan (6, 1, 1)).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada kesalahan lupa menerapkan syarat pembatas.</p>
<h4>Keterkaitan</h4><p>Melengkapi tiga kesalahan inti Bab 12 sebelum panduan perbaikan Subbab D. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Menerapkan hanya satu syarat (misalnya batas bawah saja) lalu melupakan batas atas.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan protokol 4 pertanyaan diagnostik sebelum menyimpulkan hasil akhir soal kombinasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangkap kesalahan jenis rumus, pengulangan, dan pembatasan dalam satu kali pemeriksaan.</p>
<h4>Poin bahasan</h4><p>Protokol: (1) Urut? (2) Boleh ulang? (3) Mana n, mana r? (4) Semua batas terpenuhi?</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban sah harus selalu berupa bilangan bulat tak negatif dan berada dalam rentang batasnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji 1 kasus paling ekstrem dari rumus yang Anda pilih untuk memastikan ia legal menurut soal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal memilih 2 dari 4 rasa (boleh sama), uji (cokelat, cokelat) -&gt; legal (pakai H). Jika jawaban Anda 4 (C(4,2)=6 atau C(4,3)=4), cek ulang n dan r. Latihan: Pertanyaan nomor berapa yang langsung menggagalkan rumus P(6, 3) pada soal membentuk tim 3 orang? Kunci: Pertanyaan 1 ('Apakah urutan penting? Tidak').</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh soal Buku 05.</p>
<h4>Keterkaitan</h4><p>Menyatukan Subbab A-C menuju catatan ringkas Subbab E. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Langsung mengevaluasi angka faktorial sebelum menjawab keempat pertanyaan protokol.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum tabel diagnostik kesalahan Buku 05 beserta satu contoh koreksi untuk tiap baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyiapkan pegangan anti-salah sebelum masuk ke latihan intensif Bab 13 dan 14.</p>
<h4>Poin bahasan</h4><p>Tabel 4 baris: Salah P vs C, Salah H vs C, Tukar n-r di H, Lupa batas atas/bawah.</p>
<h4>Definisi &amp; notasi</h4><p>Rangkuman ringkas satu halaman siap pakai untuk verifikasi latihan.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi tiap baris dengan rumus salah, gejala hasil, dan rumus koreksinya.</p>
<h4>Contoh &amp; latihan</h4><p>Baris 'Tukar n-r di H': memilih 5 kue dari 3 rasa -&gt; Salah C(7,4)=35; Benar C(7,2)=21. Latihan: Lengkapi baris 'Lupa batas atas' untuk x1+x2=6 dengan x1&lt;=2. Kunci: Salah C(7,1)=7; Benar 7 - C(4,1)=3 (yaitu (0,6),(1,5),(2,4)).</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum latihan kombinasi dasar di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori ke paket latihan Bab 13-14. Sumber: Brualdi (2010), §2.4-2.5.</p>
<h4>Kesalahan umum</h4><p>Menulis rumus H(n, r) dan C(n, r) tanpa keterangan syarat pengulangan.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan kombinasi dasar</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menyajikan paket latihan kombinasi tanpa pengulangan secara terstruktur, mulai dari hitungan langsung hingga pembandingan dengan permutasi.</p>
<details>
<summary><h3>A. Soal memilih r</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan cepat C(n, r) menggunakan sifat simetri dan penyederhanaan faktorial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan paket soal dasar n = 6..12 tanpa kesalahan aritmetika.</p>
<h4>Poin bahasan</h4><p>Penyederhanaan r faktor; pemanfaatan C(n, r) = C(n, n - r).</p>
<h4>Definisi &amp; notasi</h4><p>Bila r &gt; n/2, selalu ubah menjadi C(n, n - r).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis pembilang dan penyebut dalam bentuk faktor sebelum mengalikan agar dapat dicoret silang.</p>
<h4>Contoh &amp; latihan</h4><p>Hitung C(10, 3) = (10 x 9 x 8) / (3 x 2 x 1) = 120; C(11, 9) = C(11, 2) = 55. Latihan: Hitung C(9, 4) dan C(12, 10). Kunci: C(9, 4) = 126; C(12, 10) = C(12, 2) = 66.</p>
<h4>Batas Cakupan</h4><p>Khusus kombinasi tanpa pengulangan dan tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju perbandingan dengan permutasi di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung 11! secara penuh saat mencari C(11, 9).</p>
</details>
<details>
<summary><h3>B. Soal pembanding dengan permutasi</h3></summary>
<p><strong>Catatan:</strong> Menguji ketepatan memilih P(n, r) vs C(n, r) pada pasangan soal cerita berpasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan mana yang memakai permutasi dan mana yang memakai kombinasi serta rasionya.</p>
<h4>Poin bahasan</h4><p>Kata kunci peran/jabatan/kode vs himpunan/tim/kartu.</p>
<h4>Definisi &amp; notasi</h4><p>P(n, r) = r! x C(n, r).</p>
<h4>Rumus &amp; prosedur</h4><p>Beri label tiap soal (P atau C), hitung, lalu jelaskan alasan pemilihan dalam satu kalimat.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 8 foto: (a) memilih 3 untuk dicetak -&gt; C(8,3) = 56; (b) memajang 3 berjajar di dinding -&gt; P(8,3) = 336. Latihan: Dari 6 rasa jus: (a) mengambil 2 sekaligus, (b) memilih jus pagi dan jus sore. Kunci: (a) C(6,2) = 15, (b) P(6,2) = 30.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemisahan P vs C tanpa pengulangan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran Subbab C. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menganggap kata 'berjajar' atau 'pagi dan sore' tetap memakai kombinasi.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan kombinasi dasar, syarat wajib, syarat larangan, dan pemilihan dua tim dalam satu set latihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilah strategi yang tepat bagi tiap soal campuran tanpa panduan awal.</p>
<h4>Poin bahasan</h4><p>Gabungan materi Bab 1, 2, 8, 9, 10, dan 11.</p>
<h4>Definisi &amp; notasi</h4><p>Pilih rumus berdasarkan syarat teks, bukan berdasarkan nomor bab terakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan soal 1 sampai selesai sebelum beralih ke soal berikutnya dengan memeriksa apakah syarat wajib/larangan aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 5 pria dan 4 wanita dipilih 3 orang dengan minimal 1 pria: C(9,3) - C(4,3) = 84 - 4 = 80. Latihan: Dari 8 siswa dipilih 3, Budi wajib ikut tetapi Cica tidak boleh ikut. Kunci: Sisa 2 dari 6 -&gt; C(6, 2) = 15 cara.</p>
<h4>Batas Cakupan</h4><p>Belum melibatkan bintang-garis atau pengulangan (dibahas di Bab 14).</p>
<h4>Keterkaitan</h4><p>Menguji integrasi kombinasi tanpa ulang sebelum pembahasan Subbab D. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Mengurangi kedua orang (Budi dan Cica) dari kuota padahal hanya Budi yang wajib masuk.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menguraikan langkah koreksi dan titik rawan pada soal-soal Subbab A, B, dan C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit ulang kunci jawaban dan menjelaskan sumber kesalahan alternatif.</p>
<h4>Poin bahasan</h4><p>Cek pembagian r!; cek batas komplemen; cek reduksi (n - w, r - w).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap langkah dicocokkan kembali terhadap bunyi syarat soal.</p>
<h4>Rumus &amp; prosedur</h4><p>Bila jawaban Anda berbeda sebesar faktor 2 atau 6, periksa apakah urutan masih terbawa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal wajib Budi + larang Cica (15 cara), jawaban 21 (C(7,2)) berarti lupa mengeluarkan Cica; jawaban 20 (C(6,3)) berarti lupa mengurangi kuota untuk Budi. Latihan: Mengapa jawaban 84 pada soal minimal 1 pria salah? Kunci: Lupa mengurangkan 4 tim yang seluruhnya wanita.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pembahasan formatif latihan Bab 13.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab A-C sebelum latihan tambahan Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hanya melihat angka akhir kunci tanpa mengecek alasan pengurangan kandidat.</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Menyediakan latihan tambahan pada kasus geometri sederhana (garis dari titik, diagonal segi-n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan C(n, 2) pada masalah titik, jabat tangan, dan pertandingan.</p>
<h4>Poin bahasan</h4><p>Segmen garis = C(n, 2); diagonal segi-n = C(n, 2) - n; jabat tangan = C(n, 2).</p>
<h4>Definisi &amp; notasi</h4><p>Dua titik menentukan 1 garis unik tanpa memandang urutan (C(n, 2)).</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah objek 'pasangan dua benda' menjadi model C(n, 2), lalu kurangkan sisi luar bila mencari diagonal.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam segi-8 beraturan, banyak garis penghubung titik sudut = C(8, 2) = 28; banyak diagonal = 28 - 8 = 20. Latihan: Jika 12 peserta rapat masing-masing berjabat tangan sekali, berapa total jabat tangan? Kunci: C(12, 2) = 66 jabat tangan.</p>
<h4>Batas Cakupan</h4><p>Khusus aplikasi C(n, 2) dan pengurangan sisi.</p>
<h4>Keterkaitan</h4><p>Memperluas wawasan aplikasi sebelum pengecekan Subbab F. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menjawab n(n - 1) untuk jabat tangan sehingga menghitung tiap salaman dua kali.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan diagonal AB dan diagonal BA pada poligon terhitung tepat satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil poligon lewat enumerasi manual segi-4 dan segi-5.</p>
<h4>Poin bahasan</h4><p>Uji segi-4: 2 diagonal; segi-5: 5 diagonal.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus diagonal n(n - 3)/2 setara dengan C(n, 2) - n.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan kedua rumus pada n = 4, 5, dan 6.</p>
<h4>Contoh &amp; latihan</h4><p>Pada segi-6: C(6,2) - 6 = 15 - 6 = 9; cek 6(3)/2 = 9 (cocok!). Latihan: Verifikasi segitiga (n = 3). Kunci: C(3,2) - 3 = 3 - 3 = 0 diagonal.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 13 sebelum latihan bintang-garis di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 13 ke latihan pengulangan Bab 14. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Menulis 6 diagonal untuk segi-4 karena menghitung sisi luar juga.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan bintang garis</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan latihan terfokus pada pemodelan bintang dan garis untuk 2 jenis, 3 jenis, dan soal campuran dengan kendala batas bawah/atas.</p>
<details>
<summary><h3>A. Soal dua jenis</h3></summary>
<p><strong>Catatan:</strong> Melatih berbagai bentuk soal distribusi r benda identik ke 2 kategori/variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung H(2, r) = r + 1 untuk syarat &gt;= 0 dan r - 1 untuk syarat &gt;= 1.</p>
<h4>Poin bahasan</h4><p>x1 + x2 = r dengan x_i &gt;= 0 vs x_i &gt;= 1 vs batas atas.</p>
<h4>Definisi &amp; notasi</h4><p>Total tak negatif = C(r + 1, 1) = r + 1; positif = C(r - 1, 1) = r - 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai batas terkecil dan terbesar bagi x1; hitung banyak bilangan bulat dalam selang itu.</p>
<h4>Contoh &amp; latihan</h4><p>Membagikan 9 permen identik ke 2 anak (boleh dapat 0): C(10, 1) = 10 cara. Bila tiap anak minimal 2: sisa 5 -&gt; C(6, 1) = 6 cara. Latihan: Jika tiap anak minimal 1 dan maksimal 6 dari 9 permen? Kunci: x1 in {3, 4, 5, 6} -&gt; 4 cara.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada tepat 2 jenis/variabel.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju soal tiga jenis di Subbab B. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menghitung ujung batas bawah atau atas saat mencacah selang x1.</p>
</details>
<details>
<summary><h3>B. Soal tiga jenis</h3></summary>
<p><strong>Catatan:</strong> Melatih solusi bulat x1 + x2 + x3 = r dengan 2 garis pemisah dalam berbagai variasi batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung C(r + 2, 2) serta menerapkan geser variabel batas bawah.</p>
<h4>Poin bahasan</h4><p>Tiga variabel x1 + x2 + x3 = r; variasi x_i &gt;= 0, x_i &gt;= 1, dan batas berbeda (x1&gt;=2, x2&gt;=1, x3&gt;=0).</p>
<h4>Definisi &amp; notasi</h4><p>Setelah menggeser batas bawah dengan jumlah total L = l1 + l2 + l3, hasil = C(r - L + 2, 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan L dari r terlebih dahulu, cek sisa r' = r - L &gt;= 0, lalu hitung C(r' + 2, 2).</p>
<h4>Contoh &amp; latihan</h4><p>Solusi x1 + x2 + x3 = 10 dengan x1 &gt;= 2, x2 &gt;= 1, x3 &gt;= 0: L = 3, r' = 7 -&gt; C(9, 2) = 36 solusi. Latihan: Hitung solusi bulat positif (semua &gt;= 1) dari x1 + x2 + x3 = 12. Kunci: L = 3, r' = 9 -&gt; C(11, 2) = 55 solusi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada tepat 3 kategori/variabel.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab A menuju soal campuran Subbab C. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Mengira semua batas bawah selalu 1 sehingga keliru mengurangi L.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan persamaan bintang-garis dengan kendala pertidaksamaan (&lt;=) menggunakan variabel sisa (slack).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah x1 + x2 + x3 &lt;= r menjadi x1 + x2 + x3 + s = r dengan s &gt;= 0.</p>
<h4>Poin bahasan</h4><p>Variabel sisa s &gt;= 0; menambah 1 kategori wadah baru.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi tak negatif x1 + ... + xk &lt;= r setara dengan x1 + ... + xk + s = r -&gt; C(r + k, k).</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan satu variabel nonnegatif s untuk menampung sisa, lalu terapkan bintang-garis dengan k + 1 wadah.</p>
<h4>Contoh &amp; latihan</h4><p>Membeli paling banyak 5 kue dari 3 rasa: x1 + x2 + x3 &lt;= 5 &lt;-&gt; x1 + x2 + x3 + s = 5 -&gt; C(5 + 3, 3) = C(8, 3) = 56 pilihan (termasuk beli 0 kue). Latihan: Hitung solusi bulat tak negatif x1 + x2 &lt;= 6. Kunci: x1 + x2 + s = 6 -&gt; C(8, 2) = 28 solusi.</p>
<h4>Batas Cakupan</h4><p>Khusus teknik variabel sisa pada pertidaksamaan &lt;=.</p>
<h4>Keterkaitan</h4><p>Menaikkan level pemodelan sebelum pembahasan Subbab D. Sumber: Brualdi (2010), §2.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan variabel sisa s sehingga hanya menghitung tepat sama dengan r.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menguraikan langkah pemeriksaan dan koreksi untuk Subbab A, B, dan C.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan antara nilai r', jumlah garis (k - 1), dan koefisien binomial.</p>
<h4>Poin bahasan</h4><p>Audit nilai C(r' + k - 1, k - 1); verifikasi bahwa r' &gt;= 0.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kasus pertidaksamaan dengan minimal 1 kue total, kurangkan 1 (kasus membeli 0 kue).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek secara manual untuk r kecil (misalnya r = 2) sebelum percaya pada hasil r besar.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal x1 + x2 + x3 &lt;= 5 (56 cara termasuk 0 kue), jika soal meminta 'beli minimal 1 kue', jawabannya 56 - 1 = 55 cara. Latihan: Cek x1 + x2 &lt;= 2 secara manual. Kunci: (0,0),(1,0),(0,1),(2,0),(1,1),(0,2) = 6 = C(4, 2) (valid!).</p>
<h4>Batas Cakupan</h4><p>Fokus pada verifikasi hasil latihan bintang-garis.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan Subbab A-C sebelum uji Subbab E. Sumber: Levin (2019), §1.5.</p>
<h4>Kesalahan umum</h4><p>Lupa membuang solusi (0, 0, 0) bila soal mensyaratkan pembelian tidak kosong.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa dalam bintang-garis, vektor (2, 1, 0) dan (0, 1, 2) tetap berbeda jika jenis objek berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan 'urutan pengambilan tak penting' dari 'identitas jenis tak penting'.</p>
<h4>Poin bahasan</h4><p>Jenis berbeda (wadah berlabel) vs benda identik (bintang).</p>
<h4>Definisi &amp; notasi</h4><p>Bintang identik -&gt; tidak dibedakan; wadah/rasa berbeda -&gt; posisi dalam vektor tetap penting.</p>
<h4>Rumus &amp; prosedur</h4><p>Beri nama tiap slot vektor (misalnya apel, jeruk, mangga) agar tidak tertukar saat membaca (2, 1, 0).</p>
<h4>Contoh &amp; latihan</h4><p>2 apel + 1 jeruk (2, 1, 0) jelas berbeda dari 1 jeruk + 2 mangga (0, 1, 2). Latihan: Apakah (2, 1, 0) sama dengan (2, 1, 0) bila apel diambil lebih dulu vs jeruk diambil lebih dulu? Kunci: Ya sama, karena urutan pengambilan diabaikan.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum soal cerita pemilihan anggota di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menghubungkan bintang-garis ke soal cerita umum Bab 15. Sumber: Rosen (2019), §6.5.</p>
<h4>Kesalahan umum</h4><p>Membagi hasil bintang-garis dengan k! padahal kategori rasa/wadah berbeda.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita pemilihan anggota</h2></summary>
<p><strong>Catatan:</strong> Bab 15 memandu pembaca menerjemahkan soal cerita pemilihan panitia, regu, dan delegasi ke dalam langkah solusi yang runtut.</p>
<details>
<summary><h3>A. Membaca syarat</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak ukuran total kandidat, komposisi subgrup, kuota terpilih, serta syarat wajib atau larangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan semua batasan soal cerita dalam daftar poin singkat tanpa melewatkan satu pun.</p>
<h4>Poin bahasan</h4><p>Pemilahan data relevan vs pengecoh; identifikasi kata 'dan' (kali) vs 'atau' (tambah).</p>
<h4>Definisi &amp; notasi</h4><p>Pernyataan 'tepat', 'minimal', 'maksimal', 'wajib', 'tidak boleh bersamaan' menentukan cabang rumus.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai setiap angka di soal dengan label: total kandidat, kuota, wajib, larang, atau pengecoh.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: 'Dari 6 guru dan 5 siswa dipilih delegasi 4 orang, minimal 2 guru.' Ekstraksi: grup A = 6, grup B = 5, kuota r = 4, syarat = (2G,2S) atau (3G,1S) atau (4G,0S). Latihan: Ekstrak kasus untuk 'minimal 3 siswa' dari grup sama. Kunci: (1G,3S) atau (0G,4S).</p>
<h4>Batas Cakupan</h4><p>Fokus pada membaca teks soal pemilihan anggota.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju pemilihan rumus Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan kata 'minimal' sehingga hanya menghitung kasus 'tepat'.</p>
</details>
<details>
<summary><h3>B. Memilih rumus</h3></summary>
<p><strong>Catatan:</strong> Memetakan setiap kasus hasil ekstraksi ke perkalian kombinasi atau pengurangan komplemen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih strategi terpendek antara penjumlahan kasus langsung vs komplemen.</p>
<h4>Poin bahasan</h4><p>Bila kasus sah lebih banyak daripada kasus gagal, selalu pilih komplemen.</p>
<h4>Definisi &amp; notasi</h4><p>Total = C(11, 4) = 330; kasus gagal untuk 'minimal 2 guru' adalah (0G,4S) dan (1G,3S).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah baris kasus yang harus dijumlah; pilih jalur dengan jumlah suku paling sedikit.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk minimal 2 guru (Subbab A): komplemen hanya 2 suku (0G,4S) + (1G,3S), lebih ringkas daripada 3 suku langsung. Latihan: Untuk 'minimal 1 siswa', berapa suku komplemennya? Kunci: Hanya 1 suku, yaitu (4G,0S) = C(6, 4) = 15.</p>
<h4>Batas Cakupan</h4><p>Dibatasi pada pemilihan tanpa jabatan unik.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A ke perhitungan eksak Subbab C. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan semua kasus padahal cukup mengurangkan 1 kasus komplemen.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi tiap suku kombinasi dan menjumlahkan atau mengurangkannya secara teliti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan perhitungan delegasi multi-kasus hingga hasil akhir eksak.</p>
<h4>Poin bahasan</h4><p>Evaluasi kasus gagal vs kasus langsung sebagai cross-check.</p>
<h4>Definisi &amp; notasi</h4><p>Pada soal Subbab A: Komplemen = C(11,4) - [C(5,4) + C(6,1)C(5,3)] = 330 - (5 + 60) = 265.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tiap kombinasi terpisah dalam kurung, lalu gabungkan di baris terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Verifikasi langsung soal Subbab A: C(6,2)C(5,2) + C(6,3)C(5,1) + C(6,4) = (15x10) + (20x5) + 15 = 150 + 100 + 15 = 265 (cocok!). Latihan: Hitung banyak delegasi dengan minimal 1 siswa. Kunci: 330 - 15 = 315 cara.</p>
<h4>Batas Cakupan</h4><p>Perhitungan eksak bilangan bulat.</p>
<h4>Keterkaitan</h4><p>Mengonfirmasi perhitungan sebelum penulisan simpulan Subbab D. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Salah mengalikan C(6,1)C(5,3) menjadi 6 + 10 = 16 alih-alih 6 x 10 = 60.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan hasil akhir dalam kalimat lengkap sesuai konteks pertanyaan dan memeriksa batas wajarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis kesimpulan jelas dengan menyebutkan total delegasi dan syarat yang dipenuhi.</p>
<h4>Poin bahasan</h4><p>Uji batas 0 &lt;= jawaban &lt;= C(n, r); satuan ('delegasi berbeda').</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban 265 memenuhi 0 &lt;= 265 &lt;= 330 (wajar).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang hasil akhir beserta syaratnya dalam satu kalimat berita lengkap.</p>
<h4>Contoh &amp; latihan</h4><p>Simpulan: 'Terdapat 265 susunan delegasi beranggotakan 4 orang yang memuat minimal 2 guru.' Latihan: Tulis simpulan untuk kasus minimal 1 siswa (315). Kunci: 'Terdapat 315 susunan delegasi beranggotakan 4 orang yang memuat minimal 1 siswa.'</p>
<h4>Batas Cakupan</h4><p>Menekankan komunikasi jawaban soal cerita.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab C sebelum rangkuman Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menulis hasil 265 tanpa menyertakan satuan atau tanpa mengecek terhadap batas 330.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum template 4 tahap soal cerita pemilihan anggota untuk dipakai ulang pada Bab 17 dan 18.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan soal cerita apa pun ke alur Ekstrak -&gt; Pilih Strategi -&gt; Hitung &amp; Cek -&gt; Simpulkan.</p>
<h4>Poin bahasan</h4><p>Ringkasan 4 kotak langkah; satu contoh kasus lengkap.</p>
<h4>Definisi &amp; notasi</h4><p>Kunci kecepatan dan akurasi adalah memilih komplemen vs kasus langsung di langkah kedua.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan perbandingan waktu antara dua strategi sebagai catatan pribadi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal 'minimal 1', komplemen selalu memangkas hitungan menjadi 1 suku. Latihan: Tentukan strategi tercepat untuk 'dari 7 laki-laki dan 5 perempuan dipilih 5 orang, minimal 1 perempuan'. Kunci: Komplemen: C(12,5) - C(7,5) = 792 - 21 = 771.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum penaksiran magnitudo kombinasi di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca memahami besar kombinasi di Bab 16. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Melewatkan langkah pengecekan silang dengan batas atas C(n, r).</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir besar kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab 16 melatih pembaca menaksir urutan besar (magnitudo) C(n, r) tanpa selalu menghitung faktorial penuh, dengan membandingkannya terhadap P(n, r) dan n^r.</p>
<details>
<summary><h3>A. Membandingkan dengan permutasi</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa C(n, r) lebih kecil dari P(n, r) sebesar tepat faktor r!, dan lebih kecil dari n^r / r!.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan batas atas cepat C(n, r) &lt;= n^r / r! untuk menaksir nilai besar.</p>
<h4>Poin bahasan</h4><p>Pertidaksamaan (n/r)^r &lt;= C(n, r) &lt;= P(n, r)/r! &lt;= n^r / r!.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 1 &lt;= r &lt;= n: C(n, r) = [n(n-1)...(n-r+1)] / r! &lt; n^r / r! (untuk r &gt;= 2).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung n^r / r! secara mental sebagai batas atas cepat sebelum menghitung nilai eksak.</p>
<h4>Contoh &amp; latihan</h4><p>Menaksir C(20, 3): batas atas cepat = 20^3 / 3! = 8.000 / 6 ≈ 1.333. Nilai eksak = (20x19x18)/6 = 1.140 (jauh lebih dekat daripada P(20,3)=6.840). Latihan: Tentukan batas atas cepat n^r / r! untuk C(10, 3) dan bandingkan dengan eksaknya. Kunci: Batas atas 1.000 / 6 ≈ 167; nilai eksak = 120.</p>
<h4>Batas Cakupan</h4><p>Tidak menggunakan aproksimasi Stirling penuh (cukup batas elementer).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju contoh pembanding nilai besar di Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan n^r tanpa membagi r! sebagai taksiran kombinasi.</p>
</details>
<details>
<summary><h3>B. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menyandingkan nilai eksak C(n, r) dengan batas bawah (n/r)^r dan batas atas n^r / r! pada beberapa n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca kerapatan taksiran untuk r kecil terhadap n besar.</p>
<h4>Poin bahasan</h4><p>Batas bawah (n/r)^r &lt;= C(n, r); perbandingan untuk n = 10, 20, 50 dengan r = 2 atau 3.</p>
<h4>Definisi &amp; notasi</h4><p>Saat r jauh lebih kecil dari n, nilai C(n, r) sangat dekat dengan n^r / r!.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua batas dan hitung persentase galat taksiran atas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk C(50, 2): n^2 / 2! = 2.500 / 2 = 1.250; eksak = 50 x 49 / 2 = 1.225 (selisih hanya 2%). Latihan: Taksir C(100, 2) dengan n^2 / 2 lalu bandingkan dengan nilai eksaknya. Kunci: Taksiran 5.000; eksak 4.950 (selisih 1%).</p>
<h4>Batas Cakupan</h4><p>Fokus pada r kecil (r = 2, 3) dibanding n.</p>
<h4>Keterkaitan</h4><p>Memperjelas Subbab A sebelum verifikasi nilai tengah Subbab C. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Mengira taksiran n^r / r! sama akuratnya ketika r = n/2.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menilai besarnya koefisien binomial tengah C(2m, m) menggunakan batas 2^(2m)/(2m + 1) &lt;= C(2m, m) &lt;= 2^(2m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir urutan besar C(12, 6) atau C(10, 5) dari pangkat 2.</p>
<h4>Poin bahasan</h4><p>Jumlah satu baris Pascal = 2^n; suku terbesar ada di tengah r = floor(n/2).</p>
<h4>Definisi &amp; notasi</h4><p>Karena Σ C(n, r) = 2^n terdiri dari n + 1 suku dan yang terbesar di tengah, maka 2^n / (n + 1) &lt;= C(n, floor(n/2)) &lt; 2^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 2^n untuk mendapatkan batas atas dan bagi (n + 1) untuk batas bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk C(10, 5): 2^10 = 1.024 -&gt; 1.024/11 ≈ 93 &lt;= C(10, 5) &lt;= 1.024. Nilai eksaknya = 252 (masuk di rentang!). Latihan: Tentukan rentang batas untuk C(12, 6) menggunakan 2^12 = 4.096. Kunci: 4.096/13 ≈ 315 &lt;= C(12, 6) &lt;= 4.096 (eksak = 924).</p>
<h4>Batas Cakupan</h4><p>Khusus penaksiran koefisien binomial terbesar (tengah).</p>
<h4>Keterkaitan</h4><p>Melengkapi batas r kecil (Subbab B) dengan batas r tengah (Subbab C). Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Menyangka C(12, 6) hanya sekitar 12 x 6 = 72.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa kombinasi tumbuh jauh lebih lambat daripada permutasi/eksponen tetapi memuncak cepat di sekitar r = n/2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan taksiran sebagai filter sanity check dalam setiap soal hitung.</p>
<h4>Poin bahasan</h4><p>Uji kelayakan nilai: C(n, r) &lt; 2^n selalu benar untuk n &gt;= 1.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n &gt;= 1 dan sembarang r, C(n, r) tidak pernah mencapai 2^n.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebelum mempercayai hasil akhir C(n, r), bandingkan sejenak dengan 2^n dan n^r/r!.</p>
<h4>Contoh &amp; latihan</h4><p>Bila hasil hitungan C(8, 3) tertulis 336, langsung tertolak karena 336 &gt; 2^8 = 256 (nilai benar 56). Latihan: Mengapa klaim C(10, 4) = 2.100 langsung mencurigakan? Kunci: 2.100 &gt; 2^10 = 1.024 (mustahil!); nilai benar 210.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penaksiran sebagai alat verifikasi mandiri.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan penaksiran Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Tidak memiliki patokan nilai pangkat 2 kecil (2^6=64, 2^8=256, 2^10=1.024).</p>
</details>
<details>
<summary><h3>E. Latihan memilih objek</h3></summary>
<p><strong>Catatan:</strong> Melatih pemilihan taksiran cepat untuk menentukan mana di antara dua kombinasi yang lebih besar tanpa menghitung penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan ukuran C(n1, r1) vs C(n2, r2) secara intuitif maupun aljabar.</p>
<h4>Poin bahasan</h4><p>Perbandingan C(n, r) mendekati tengah vs dekat pinggir.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n sama, nilai C(n, r) naik menuju tengah r = n/2 lalu turun simetris.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan sifat unimodal baris Pascal dan batas n^r / r! untuk membandingkan dua suku.</p>
<h4>Contoh &amp; latihan</h4><p>Tanpa menghitung penuh, C(12, 5) &gt; C(12, 3) karena 5 lebih dekat ke 6 (puncak). Latihan: Manakah lebih besar, C(20, 2) atau C(10, 5)? Kunci: C(20, 2) = 190, sedangkan C(10, 5) = 252 (C(10,5) lebih besar!).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada perbandingan nilai binomial dasar.</p>
<h4>Keterkaitan</h4><p>Menguji pemahaman Subbab A-D sebelum cek urutan Subbab F. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Langsung menduga n lebih besar (20 vs 10) pasti selalu menghasilkan C lebih besar.</p>
</details>
<details>
<summary><h3>F. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan lewat perbandingan pertumbuhan bahwa menghapus faktor r! adalah penyebab C(n, r) jauh di bawah P(n, r).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan laju tumbuh r! terhadap P(n, r) untuk r = 2..5.</p>
<h4>Poin bahasan</h4><p>Tabel selisih P(10, r) vs C(10, r) untuk r = 1..5.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk r = 5, P(10, 5) = 30.240 sedangkan C(10, 5) = 252 (lebih kecil 120 kali!).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio P(n, r) / C(n, r) dan lihat betapa cepat r! menekan besar hasil kombinasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 10: r=2 rasio 2; r=3 rasio 6; r=4 rasio 24; r=5 rasio 120. Latihan: Berapa rasio P(10, 6) / C(10, 6)? Kunci: 6! = 720 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum soal berlapis di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 16 ke soal gabungan berlapis Bab 17. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Mengira selisih P dan C bertambah secara linear, bukan faktorial.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan kombinasi berlapis</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menyatukan syarat wajib, syarat larangan, dan pemilihan multi-grup sekaligus dalam satu persoalan berlapis.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Membedah soal berlapis yang memuat 2-3 syarat berbeda secara bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan syarat tingkat grup (kuota putra/putri) dari syarat tingkat individu (wajib/larang).</p>
<h4>Poin bahasan</h4><p>Hierarki syarat: (1) kunci wajib, (2) buang larangan, (3) atur kuota grup.</p>
<h4>Definisi &amp; notasi</h4><p>Penanganan syarat individu terlebih dahulu menyederhanakan ukuran n_i dan r_i tiap grup.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel mini per grup: Total Awal, Dibuang (larang), Dikunci (wajib), dan Sisa Tersedia/Sisa Kuota.</p>
<h4>Contoh &amp; latihan</h4><p>Soal: 'Dari 6 putra (A wajib) dan 5 putri (B dilarang), dipilih 4 orang terdiri atas tepat 2 putra dan 2 putri.' Grup putra: 6 -&gt; kunci A -&gt; sisa 1 dari 5. Grup putri: 5 -&gt; buang B -&gt; sisa 2 dari 4. Latihan: Jika B justru juga wajib ikut, tentukan sisa tiap grup. Kunci: Putra 1 dari 5; Putri 1 dari 4.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada dua atau tiga syarat yang jelas dan konsisten.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemecahan tahap Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Langsung mengalikan C(6,2) x C(5,2) sebelum menerapkan syarat wajib A dan larang B.</p>
</details>
<details>
<summary><h3>B. Memecah tahap</h3></summary>
<p><strong>Catatan:</strong> Menyusun urutan tahap independen sehingga kaidah perkalian dapat diterapkan tanpa tumpang tindih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memecah soal berlapis menjadi 2-3 tahap kombinasi yang saling bebas.</p>
<h4>Poin bahasan</h4><p>Tahap 1: pilih sisa grup A; Tahap 2: pilih sisa grup B; koreksi pasangan bentrok bila ada.</p>
<h4>Definisi &amp; notasi</h4><p>Jika dua syarat saling bertentangan (misal satu orang wajib sekaligus dilarang), hasil langsung 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis setiap tahap secara eksplisit beserta batas atas dan bawahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab A: Tahap 1 (putra) = C(5, 1) = 5; Tahap 2 (putri) = C(4, 2) = 6; Total = 5 x 6 = 30. Latihan: Tambah syarat bahwa C dan D (keduanya dari sisa 4 putri) tidak boleh bersama. Ubah Tahap 2! Kunci: C(4, 2) - C(2, 0) = 6 - 1 = 5 -&gt; Total baru = 5 x 5 = 25.</p>
<h4>Batas Cakupan</h4><p>Fokus pada soal berlapis multi-grup.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perhitungan lengkap Subbab C. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa apakah pasangan bentrok (C, D) berada di grup yang sama atau berbeda.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan perhitungan berlapis lengkap yang juga memuat kasus 'minimal' plus pasangan bentrok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi penjumlahan kasus berlapis maupun pengurangan komplemen tanpa selisih.</p>
<h4>Poin bahasan</h4><p>Studi soal: 5 pria dan 4 wanita dipilih 4 orang, minimal 2 wanita, serta (P1, W1) tidak boleh bersama.</p>
<h4>Definisi &amp; notasi</h4><p>Strategi: hitung per komposisi (2W2P, 3W1P, 4W0P) lalu buang yang memuat (P1, W1) bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada tiap komposisi, kurangkan jumlah tim yang berisi P1 dan W1 sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 5P, 4W dipilih 4 (min 2W, P1-W1 tak bersama): (2W,2P): C(4,2)C(5,2) - C(3,1)C(4,1) = 60 - 12 = 48. (3W,1P): C(4,3)C(5,1) - C(3,2)C(4,0) = 20 - 3 = 17. (4W,0P): C(4,4) - 0 = 1. Total = 48 + 17 + 1 = 66! Latihan: Hitung total bila syarat 'P1-W1 tak bersama' dihapus. Kunci: 60 + 20 + 1 = 81 tim.</p>
<h4>Batas Cakupan</h4><p>Perhitungan eksak dengan cross-check tiap komposisi.</p>
<h4>Keterkaitan</h4><p>Menunjukkan implementasi penuh Subbab B sebelum uji Subbab D. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Hanya mengurangi pasangan bentrok pada satu komposisi (2W,2P) dan lupa menguranginya di (3W,1P).</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil Subbab C lewat metode kebalikan (hitung Total min 2W dulu, lalu kurangkan seluruh kasus P1-W1 bersama).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek hasil berlapis menggunakan jalur kedua yang independen.</p>
<h4>Poin bahasan</h4><p>Total min 2W = 81; Kasus (P1, W1 ikut bersama dan min 2W) = sisa 2 dari {4P, 3W} min 1W = C(7,2) - C(4,2) = 21 - 6 = 15.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi: 81 - 15 = 66 (persis sama dengan Subbab C!).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih urutan penerapan syarat yang berbeda dari perhitungan pertama; kedua hasil wajib identik.</p>
<h4>Contoh &amp; latihan</h4><p>Jalur kedua langsung menemukan angka 15 kasus gagal tanpa memecah 3 komposisi: 81 - 15 = 66. Latihan: Mengapa di jalur kedua syaratnya turun dari 'minimal 2W' menjadi 'minimal 1W'? Kunci: Karena W1 sudah masuk ke tim sehingga cukup 1 wanita lagi dari sisa 3W.</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi silang soal berlapis.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab C sebelum pengecekan urutan Subbab E. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Lupa menurunkan kuota 'minimal wanita' ketika W1 ikut terkunci di kasus gagal.</p>
</details>
<details>
<summary><h3>E. Memeriksa urutan tak penting</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak ada pelabelan berlebih atau pengali r! tersembunyi saat menggabungkan beberapa tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah pertukaran antar-tahap mengubah hasil tim.</p>
<h4>Poin bahasan</h4><p>Dua tahap memilih dua grup berbeda tidak menghasilkan ganda hitung karena anggota grup saling lepas.</p>
<h4>Definisi &amp; notasi</h4><p>Memilih P dulu lalu W sama saja dengan memilih W dulu lalu P (C(n1,r1)C(n2,r2) = C(n2,r2)C(n1,r1)).</p>
<h4>Rumus &amp; prosedur</h4><p>Tukar urutan tahap di soal; pastikan angka akhirnya tetap sama.</p>
<h4>Contoh &amp; latihan</h4><p>Bila syaratnya 'memilih 2 pria lalu 2 wanita', tidak perlu dibagi 2! karena pria dan wanita berbeda grup. Latihan: Kapan perlu dibagi 2!? Kunci: Ketika dua tahap memilih kuota sama dari satu himpunan homogen tanpa label peran.</p>
<h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum studi kasus puncak Bab 18.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk kajian kasus pengurus di Bab 18. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Membagi hasil C(4,2) x C(5,2) dengan 2 karena kedua kuota sama-sama bernilai 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pemilihan pengurus</h2></summary>
<p><strong>Catatan:</strong> Bab 18 memadukan seluruh konsep Buku 05 dalam satu kajian kasus terpadu: memilih susunan pengurus inti dan anggota komisi dari calon yang tersedia.</p>
<details>
<summary><h3>A. Membaca syarat jabatan</h3></summary>
<p><strong>Catatan:</strong> Memetakan skenario lengkap pemilihan pengurus organisasi berisi 10 kandidat (6 senior, 4 junior).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan bagian berurutan (1 ketua + 1 sekretaris dari senior) dan bagian tak berurut (3 anggota komisi setara dari sisa 8 kandidat, minimal 2 junior, serta kandidat X dan Y tidak boleh sama-sama di komisi).</p>
<h4>Poin bahasan</h4><p>Peran unik (P) + anggota setara (C) + minimal grup + larangan berpasangan.</p>
<h4>Definisi &amp; notasi</h4><p>Gabungan dua model: Tahap 1 = P(6, 2) (jabatan unik), Tahap 2 = kombinasi bersyarat dari sisa 8 kandidat (4 senior, 4 junior).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan terlebih dahulu apakah X dan Y termasuk senior atau junior; tetapkan X dan Y keduanya adalah junior agar kasus tegas.</p>
<h4>Contoh &amp; latihan</h4><p>Kandidat: 6 senior, 4 junior (termasuk X dan Y). Tahap 1: pilih ketua &amp; sekretaris (keduanya senior) -&gt; P(6, 2) = 30 cara. Sisa kandidat: 4 senior dan 4 junior. Latihan: Mengapa Tahap 1 tidak memengaruhi jumlah junior yang tersisa? Kunci: Karena ketua dan sekretaris wajib diambil dari senior saja.</p>
<h4>Batas Cakupan</h4><p>Satu skenario konsisten dari Subbab A sampai E.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju eksekusi perhitungan Subbab B. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Memakai C(6, 2) pada Tahap 1 padahal jabatan ketua dan sekretaris berbeda.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi Tahap 2 (3 anggota komisi dari 4 senior &amp; 4 junior, minimal 2 junior, X-Y tak bersama) lalu mengalikan dengan Tahap 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung tiap komposisi dan mengurangkan kasus bentrok (X, Y) secara tepat.</p>
<h4>Poin bahasan</h4><p>Komposisi Tahap 2: (2J, 1S) dan (3J, 0S).</p>
<h4>Definisi &amp; notasi</h4><p>(2J, 1S): C(4,2)C(4,1) - C(2,0)C(4,1) = 24 - 4 = 20. (3J, 0S): C(4,3) - C(2,1) = 4 - 2 = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kedua komposisi Tahap 2 (20 + 2 = 22), lalu kalikan dengan Tahap 1 (30).</p>
<h4>Contoh &amp; latihan</h4><p>Tahap 2 = 22 cara. Total susunan pengurus lengkap = 30 x 22 = 660 susunan berbeda! Latihan: Hitung total bila syarat larangan X-Y tidak berlaku. Kunci: Tahap 2 = 24 + 4 = 28 -&gt; Total = 30 x 28 = 840 susunan.</p>
<h4>Batas Cakupan</h4><p>Khusus skenario terpadu pengurus organisasi.</p>
<h4>Keterkaitan</h4><p>Menyelesaikan perhitungan sebelum audit silang Subbab C. Sumber: Brualdi (2010), §2.4.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan kasus (X, Y, + 1 junior lain) = C(2,1) = 2 pada komposisi (3J, 0S).</p>
</details>
<details>
<summary><h3>C. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil 660 menggunakan jalur komplemen langsung pada Tahap 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan hasil 22 pada Tahap 2 tanpa memecah ke dua kasus terpisah.</p>
<h4>Poin bahasan</h4><p>Tanpa bentrok = 28; kasus bentrok (X, Y ikut + 1 bebas dari sisa 6) = C(6, 1) = 6.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi: 28 - 6 = 22; lalu 30 x 22 = 660 (cocok 100%!).</p>
<h4>Rumus &amp; prosedur</h4><p>Perhatikan mengapa seluruh 6 pilihan sisa (4 senior + 2 junior) otomatis memenuhi syarat 'minimal 2 junior' (karena X dan Y sudah 2 junior!).</p>
<h4>Contoh &amp; latihan</h4><p>Hasil jalur kedua: 30 x (28 - 6) = 30 x 22 = 660 (terverifikasi identik!). Latihan: Cek batas atas absolut tanpa syarat minimal maupun larangan. Kunci: P(6, 2) x C(8, 3) = 30 x 56 = 1.680; hasil 660 &lt;= 1.680 (wajar).</p>
<h4>Batas Cakupan</h4><p>Fokus pada validasi silang hasil kasus puncak.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab B sebelum simpulan Subbab D. Sumber: Levin (2019), §1.2.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan C(4, 1) saja dan melupakan 2 junior tersisa dalam kasus bentrok.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan proporsi susunan yang sah (660 dari 1.680) terhadap seluruh batas awal pengurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan dampak masing-masing syarat terhadap penyempitan ruang pilihan.</p>
<h4>Poin bahasan</h4><p>Tanpa syarat komisi: 1.680; + minimal 2 junior: 840 (50%); + larang X-Y: 660 (39,3%).</p>
<h4>Definisi &amp; notasi</h4><p>Rasio lolos akhir: 660 / 1.680 = 11 / 28 ≈ 39,3%.</p>
<h4>Rumus &amp; prosedur</h4><p>Sederhanakan pecahan dengan FPB(660, 1.680) = 60.</p>
<h4>Contoh &amp; latihan</h4><p>Dari 1.680 kemungkinan pengurus, syarat minimal 2 junior memangkas tepat separuhnya (840), lalu larangan X-Y memangkas 180 lagi sehingga tersisa 660 (11/28 ≈ 39,3%). Latihan: Berapa persen pengurangan yang disebabkan khusus oleh larangan X-Y dari 840? Kunci: 180 / 840 = 3 / 14 ≈ 21,4%.</p>
<h4>Batas Cakupan</h4><p>Interpretasi kuantitatif hasil kasus puncak.</p>
<h4>Keterkaitan</h4><p>Menutup analisis kasus sebelum rangkuman akhir buku di Subbab E. Sumber: Rosen (2019), §6.3.</p>
<h4>Kesalahan umum</h4><p>Menghitung persentase akhir tanpa menyebut pembaginya (840 vs 1.680).</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum peta konsep menyeluruh Buku 05 dan transisi menuju Prinsip Sarang Merpati (Buku 06).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan keempat alat pencacahan: P(n, r), C(n, r), H(n, r), dan syarat pembatasan atas/bawah.</p>
<h4>Poin bahasan</h4><p>Empat pilar Buku 05: kombinasi biasa, bintang-garis/multiset, batas atas/bawah, serta kombinasi berlapis.</p>
<h4>Definisi &amp; notasi</h4><p>Buku 05 menjawab pertanyaan 'berapa banyak cara memilih'; Buku 06 menjawab 'apa yang pasti terjadi'.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun satu lembar ringkasan berisi rumus, kata kunci, dan contoh 1 baris untuk masing-masing pilar.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir: C(n,r) untuk tanpa ulang tak berurut, H(n,r) = C(n+r-1,r) untuk dengan ulang tak berurut, geser variabel untuk batas bawah, dan komplemen untuk batas atas atau larangan. Latihan: Pertanyaan kunci apa yang membedakan soal Buku 05 dari soal Buku 06? Kunci: Buku 05 menanyakan jumlah pilihan/susunan, sedangkan Buku 06 menanyakan jaminan eksistensi minimal.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 05.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 05 dan mengantar ke Buku 06 (Prinsip Sarang Merpati). Sumber: Brualdi (2010), §2.4-2.5.</p>
<h4>Kesalahan umum</h4><p>Mengakhiri catatan tanpa menegaskan pembedaan notasi C(n, r) dan H(n, r).</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks kombinatorika dan matematika diskrit resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed., §2.4 Combinations of Sets &amp; §2.5 Permutations and Combinations of Multisets). Pearson Education.</li>
<li>Levin, O. (2019). <em>Discrete Mathematics: An Open Introduction</em> (§1.2 Binomial Coefficients &amp; §1.5 Stars and Bars). University of Northern Colorado. <a href="https://discrete.openmathbooks.org/dmoi2/">https://discrete.openmathbooks.org/dmoi2/</a></li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., §6.3 Permutations and Combinations &amp; §6.5 Generalized Permutations and Combinations). McGraw-Hill Education.</li>
</ul>
</details>
