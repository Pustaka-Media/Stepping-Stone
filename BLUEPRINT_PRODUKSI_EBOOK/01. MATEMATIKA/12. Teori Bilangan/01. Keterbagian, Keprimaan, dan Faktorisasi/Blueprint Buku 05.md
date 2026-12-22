<h1>Pseudoprime, Bilangan Carmichael, dan Uji Fermat-Euler</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 12. Teori Bilangan — Rumpun 01. Keterbagian, Keprimaan, dan Faktorisasi — Buku 05.</p>

<p><strong>Batas Cakupan:</strong> pseudoprime Fermat, bilangan Carmichael, serta uji Fermat-Euler beserta sifatnya; pseudoprime kuadratik beserta kriteria Euler-Jacobi menjadi milik rumpun 04, uji primasitas komputasional lanjutannya menjadi milik cabang Ilmu Komputer, keamanan faktorisasi RSA menjadi milik cabang Aljabar Buku 35.</p>

<p><strong>Peta Ringkas 18 Bab (92 Subbab):</strong> Bab 1–2 membangun gagasan uji Fermat, saksi, pembohong, basis, dan residu; Bab 3–4 mengkaji pseudoprime basis dua dan basis lain (termasuk konstruksi Malo dan Cipolla); Bab 5–6 membedah bilangan Carmichael dan pembuktian dua arah Kriteria Korselt beserta seluruh ciri strukturalnya; Bab 7–8 meningkatkan ketajaman ke uji Euler dan uji prima kuat Miller–Rabin; Bab 9–12 menganalisis peluang salah simpul, perbandingan metode, tabel referensi, dan kesalahan umum; Bab 13–16 menyajikan latihan terpecahkan, soal cerita, dan manajemen risiko; Bab 17–18 menutup dengan pangkat modular cepat serta kajian kasus batch 12 bilangan representatif.</p>

<details>
<summary><h2>Bab 1: Gagasan uji keprimaan berbasis Fermat</h2></summary>
<p><strong>Catatan:</strong> Membuka peran Teorema Kecil Fermat sebagai saringan komposit yang cepat tanpa faktorisasi.</p>

  <details>
  <summary><h3>A. Teorema kecil Fermat sebagai saringan komposit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kegagalan kongruensi Fermat membuktikan kekompositan, tetapi keberhasilannya belum membuktikan keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan Teorema Kecil Fermat dan menerapkannya sebagai uji satu arah untuk menyaring bilangan komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Teorema Kecil Fermat: bila p prima dan gcd(a, p) = 1, maka a^(p−1) ≡ 1 (mod p)</li>
    <li>Kontraposisi logis: jika a^(n−1) ≢ 1 (mod n) untuk suatu gcd(a, n) = 1, maka n pasti komposit</li>
    <li>Perbedaan uji pembagian percobaan O(√n) dengan saringan Fermat O(log³ n)</li>
    <li>Istilah saksi Fermat (Fermat witness) dan pembohong Fermat (Fermat liar)</li>
    <li>Rujukan: Burton (2010), Bab 5; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Kecil Fermat (FLT) menyatakan bahwa untuk setiap prima p dan bilangan bulat a dengan gcd(a, p) = 1 berlaku a^(p−1) ≡ 1 (mod p) (Burton, 2010). Bilangan a disebut saksi Fermat bagi n jika a^(n−1) ≢ 1 (mod n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih basis a dengan 2 ≤ a ≤ n − 2. 2) Hitung g = gcd(a, n); jika g > 1, n komposit. 3) Hitung r = a^(n−1) mod n. 4) Jika r ≠ 1, simpulkan n komposit; jika r = 1, tandai n mungkin prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji n = 91 dengan basis a = 2. Didapat 2^90 mod 91 = 64 ≠ 1, sehingga a = 2 adalah saksi Fermat dan 91 terbukti komposit tanpa mencari 7 × 13. Latihan: Ulangi untuk n = 15 dengan basis a = 2 (2^14 mod 15 = 4) dan a = 4 (4^14 mod 15 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Kecil Fermat dari nol menggunakan kombinatorika gelang; bukti dasar dirujuk ke Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi seluruh uji basis, pseudoprime, bilangan Carmichael, dan uji prima kuat pada Bab 2–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'n prima' hanya karena 2^(n−1) ≡ 1 (mod n).</p>
  </details>

  <details>
  <summary><h3>B. Konsep saksi dan pembohong dalam pengujian modular</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan pembagian bilangan bulat koprima ke dalam himpunan saksi komposit dan pembohong Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menafsirkan ukuran himpunan pembohong Fermat L_F(n) dan saksi Fermat W_F(n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi subgrup pembohong L_F(n) = {a ∈ (Z/nZ)* : a^(n−1) ≡ 1 (mod n)}</li>
    <li>Teorema Lagrange pada grup perkalian (Z/nZ)* berorde φ(n)</li>
    <li>Jika ada minimal satu saksi di (Z/nZ)*, maka |L_F(n)| ≤ φ(n)/2</li>
    <li>Hubungan jumlah saksi dengan keberhasilan saringan acak satu putaran</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L_F(n) adalah subgrup dari (Z/nZ)* yang memuat semua basis a koprima dengan n sehingga a^(n−1) ≡ 1 (mod n). Kardinalitasnya membagi φ(n) (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n kecil: 1) Daftar semua a ∈ {1, …, n−1} dengan gcd(a, n) = 1. 2) Evaluasi a^(n−1) mod n. 3) Pisahkan himpunan L_F(n) (hasil 1) dan W_F(n) (hasil ≠ 1). 4) Hitung rasio pembohong |L_F(n)| / φ(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 15, φ(15) = 8 dan |L_F(15)| = 4 (yaitu a = 1, 4, 11, 14), sehingga tepat 4/8 = 50% basis berbohong. Untuk n = 91, φ(91) = 72 dan |L_F(91)| = 36 (rasio 50,0%). Latihan: Tentukan |L_F(21)| dari φ(21) = 12 (jawab: 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur abstrak gelang kuosien Z/nZ secara umum (milik cabang Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat subgrup Bab 1 ini dengan batas peluang salah simpul di Bab 9 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan basis dengan gcd(a, n) > 1 ke dalam perhitungan rasio |L_F(n)|/φ(n).</p>
  </details>

  <details>
  <summary><h3>C. Kegagalan konvers Teorema Kecil Fermat</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan contoh penyangkal historis terhadap konvers FLT yang diyakini Leibniz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan dengan satu contoh konkret bahwa kondisi a^(n−1) ≡ 1 (mod n) tidak cukup menjamin keprimaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dugaan Leibniz (abad ke-17): 2^n ≡ 2 (mod n) hanya dipenuhi prima</li>
    <li>Penyangkal terkecil untuk basis 2 adalah n = 341 = 11 × 31</li>
    <li>Verifikasi 2^340 ≡ 1 (mod 11) dan 2^340 ≡ 1 (mod 31) lewat Teorema Sisa Cina</li>
    <li>Perbedaan bentuk a^(n−1) ≡ 1 (mod n) dan a^n ≡ a (mod n) saat gcd(a, n) > 1</li>
    <li>Rujukan: Pomerance (1992); Hardy &amp; Wright (2008), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvers FLT berbunyi: jika a^(n−1) ≡ 1 (mod n) maka n prima. Pernyataan ini salah; komposit yang memenuhinya disebut pseudoprime Fermat basis a (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan 2^340 ≡ 1 (mod 341): 1) Hitung orde 2 mod 11 (ord₁₁(2) = 10) dan cek 10 | 340. 2) Hitung orde 2 mod 31 (ord₃₁(2) = 5) dan cek 5 | 340. 3) Gabungkan dengan gcd(11, 31) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena 2^10 = 1.024 = 93×11 + 1 ≡ 1 (mod 11) dan 340 = 34×10, maka 2^340 ≡ 1 (mod 11). Karena 2^5 = 32 ≡ 1 (mod 31) dan 340 = 68×5, maka 2^340 ≡ 1 (mod 31). Jadi 2^340 ≡ 1 (mod 341) meski 341 = 11 × 31. Latihan: Cek apakah 3^340 ≡ 1 (mod 341).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma faktorisasi Pollard's rho atau ECM untuk memfaktorkan 341 secara otomatis (rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung pembahasan pseudoprime basis 2 pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap n = 341 juga lolos untuk basis a = 3, padahal 3^340 mod 341 = 56 ≠ 1.</p>
  </details>

  <details>
  <summary><h3>D. Peran orde perkalian dalam uji Fermat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterkaitan langsung antara ord_p(a) dan kelolosan bilangan komposit dalam uji Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggunakan orde perkalian modulo faktor prima untuk meramalkan apakah n lolos uji Fermat basis a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi orde perkalian ord_m(a): bilangan bulat positif terkecil k dengan a^k ≡ 1 (mod m)</li>
    <li>Kriteria keterbagian: a^(n−1) ≡ 1 (mod p) jika dan hanya jika ord_p(a) | (n − 1)</li>
    <li>Untuk komposit bebas kuadrat n = p₁…p_r, syarat lolos adalah lcm(ord_{p_i}(a)) | (n − 1)</li>
    <li>Mengapa faktor prima dengan orde kecil mempermudah terciptanya pseudoprime</li>
    <li>Rujukan: Rosen (2011), Bab 9; Burton (2010), Bab 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ord_m(a) adalah pangkat positif terkecil sehingga a^ord_m(a) ≡ 1 (mod m) (Rosen, 2011). Dalam uji Fermat, n lolos basis a tepat ketika ord_p(a) membagi n − 1 untuk setiap faktor p^e || n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan n. 2) Untuk tiap p | n dengan gcd(a, p) = 1, cari ord_p(a) di antara pembagi p − 1. 3) Hitung L = lcm dari semua orde tersebut. 4) Uji apakah L | (n − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 645 = 3 × 5 × 43 dengan a = 2: ord₃(2) = 2, ord₅(2) = 4, ord₄₃(2) = 14. Nilai lcm(2, 4, 14) = 28. Karena 644 = 23 × 28, maka 2^644 ≡ 1 (mod 645). Latihan: Periksa n = 1.387 = 19 × 73 pada basis a = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sistematis akar primitif dan sifat umum ord_m(a) menjadi milik rumpun 03 Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat analisis utama saat menurunkan ciri bilangan Carmichael di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan p − 1 alih-alih ord_p(a) saat hanya menguji satu basis tertentu.</p>
  </details>

  <details>
  <summary><h3>E. Posisi buku dalam peta pengujian keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan batas cakupan uji Fermat–Euler terhadap metode kuadratik dan algoritma komputasional modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rujukan yang tepat antara uji Fermat, Euler–Jacobi, Miller–Rabin, dan uji deterministik lanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Fermat: syarat perlu paling dasar, rentan terhadap bilangan Carmichael</li>
    <li>Uji Euler dan Miller–Rabin: memperkuat saringan dengan akar kuadrat satuan</li>
    <li>Perbedaan uji probabilistik dengan uji deterministik seperti AKS</li>
    <li>Peta serah-terima materi ke rumpun 04, cabang Ilmu Komputer, dan Aljabar Buku 35</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji keprimaan dibagi menjadi uji probabilistik (Fermat, Euler, Miller–Rabin) yang mendeteksi komposit dengan probabilitas tinggi dan uji deterministik yang membuktikan keprimaan secara mutlak (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan saringan faktor prima kecil (trial division). 2) Terapkan uji Fermat atau Miller–Rabin untuk menyaring komposit besar. 3) Bila butuh bukti deterministik, rujuk metode di luar buku ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menyaring calon prima 10-digit secara manual/skrip dasar, saringan pembagian 2, 3, 5, 7 dilanjutkan Miller–Rabin basis 2, 3, 5 cukup kuat; untuk verifikasi deterministik modern, pembaca diarahkan ke cabang Ilmu Komputer. Latihan: Klasifikasikan 4 kebutuhan pengujian ke kategori uji Fermat, Euler–Jacobi, AKS, atau faktorisasi RSA.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pseudoprime kuadratik/Lucas (rumpun 04), kompleksitas AKS (Ilmu Komputer), atau keamanan RSA (Aljabar Buku 35).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang orientasi sebelum memasuki mekanisme teknis basis dan sisa pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan uji 'mungkin prima' probabilistik dengan bukti matematis keprimaan mutlak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Basis uji dan sisa</h2></summary>
<p><strong>Catatan:</strong> Membahas pemilihan basis uji koprima, faktor persekutuan terbesar, dan sifat sisa eksponensiasi.</p>

  <details>
  <summary><h3>A. Syarat koprima antara basis dan bilangan uji</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gcd(a, n) > 1 langsung mengungkap faktor nontrivial tanpa perlu menghitung pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring basis uji yang valid dan memanfaatkan faktor persekutuan terbesar sebagai jalan pintas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya basis dengan gcd(a, n) = 1 yang masuk ke grup perkalian (Z/nZ)*</li>
    <li>Jika 1 < gcd(a, n) < n, maka n langsung terbukti komposit</li>
    <li>Algoritma Euclidean menghitung gcd(a, n) lebih cepat daripada pangkat modular</li>
    <li>Rentang basis nontrivial yang lazim: 2 ≤ a ≤ n − 2</li>
    <li>Rujukan: Burton (2010), Bab 2; Rosen (2011), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bilangan bulat a dan n disebut koprima jika gcd(a, n) = 1 (Burton, 2010). Basis trivial adalah a ≡ 1 atau a ≡ −1 (mod n) karena selalu memenuhi Fermat untuk setiap n ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih a dengan 2 ≤ a ≤ n − 2. 2) Hitung g = gcd(a, n). 3) Bila g > 1, hentikan uji dan laporkan faktor g. 4) Bila g = 1, lanjutkan perhitungan a^(n−1) mod n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji n = 221 dengan basis a = 13: gcd(13, 221) = 13 > 1, langsung memfaktorkan 221 = 13 × 17 tanpa menghitung 13^220 mod 221. Latihan: Periksa gcd(a, 143) untuk a = 2, 11, dan 22.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian kompleksitas algoritma Euclidean penuh (milik Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langkah pertama pada semua pseudocode uji Fermat, Euler, dan Miller–Rabin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kegagalan Fermat pada a = 13 untuk n = 221 sebagai bukti saksi pangkat padahal gcd(13, 221) = 13.</p>
  </details>

  <details>
  <summary><h3>B. Basis trivial dan alasan mengabaikannya</h3></summary>
  <p><strong>Catatan:</strong> Mengapa a = 1 dan a = n − 1 tidak pernah mampu mendeteksi bilangan komposit ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa a = 1 dan a = n − 1 selalu lolos uji Fermat pada setiap bilangan ganjil n > 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk a = 1: 1^(n−1) = 1 ≡ 1 (mod n) untuk semua n</li>
    <li>Untuk a = n − 1 ≡ −1 (mod n): karena n ganjil, n − 1 genap sehingga (−1)^(n−1) = 1</li>
    <li>Akibatnya, memilih basis di [2, n − 2] wajib agar uji bermakna</li>
    <li>Pengecualian untuk n genap: bila n > 2 genap, langsung komposit</li>
    <li>Rujukan: Rosen (2011), Bab 6; Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis trivial pada uji Fermat untuk n ganjil adalah kelas residu 1 dan −1 (mod n). Keduanya selalu menjadi pembohong Fermat (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membangkitkan basis acak: batasi generator acak seragam pada interval bilangan bulat [2, n − 2] (mensyaratkan n ≥ 5 dan ganjil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 15 (komposit ganjil), a = 14 ≡ −1 (mod 15) memberi 14^14 ≡ (−1)^14 = 1 (mod 15), sehingga tampak seolah prima padahal 15 = 3 × 5. Latihan: Tunjukkan basis trivial pada n = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan basis deterministik optimal untuk rentang 64-bit (milik cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari pemborosan putaran uji pada analisis peluang salah simpul di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan a = n − 1 dalam pengujian acak sehingga menaikkan peluang salah simpul semu.</p>
  </details>

  <details>
  <summary><h3>C. Membaca sisa a^(n−1) mod n di luar angka 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan informasi diagnostik dari residu r = a^(n−1) mod n ketika r ≠ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menafsirkan residu r ≠ 1 dan memahami kapan ia langsung mengonfirmasi kekompositan tanpa faktorisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika r ∈ {2, …, n − 1}, n pasti komposit tetapi r umumnya bukan faktor dari n</li>
    <li>Residu r = 0 hanya mungkin jika a mengandung semua faktor prima n dengan kelipatan cukup</li>
    <li>Sifat unik: pada n = 341, 3^340 mod 341 = 56 ≠ 1</li>
    <li>Tidak perlu mengulang basis yang sama atau kelipatannya modulo n</li>
    <li>Rujukan: Burton (2010), Bab 5; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa uji Fermat adalah r ∈ {0, 1, …, n − 1} sehingga a^(n−1) ≡ r (mod n). Nilai r ≠ 1 menjamin n komposit (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung r = a^(n−1) mod n. 2) Cek apakah r = 1. 3) Bila r ≠ 1, catat a sebagai saksi Fermat; faktor nontrivial hanya opsional dicari lewat gcd(r − 1, n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 341 dengan a = 3, 3^340 mod 341 = 56. Perhatikan gcd(55, 341) = 11, yang kebetulan menemukan faktor 11. Latihan: Hitung 2^90 mod 91 dan gcd(r − 1, 91).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengembangkan metode faktorisasi Pollard p−1 yang mengeksploitasi gcd(a^M − 1, n) (rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pembacaan hasil uji numerik sebelum masuk ke pseudoprime basis dua di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sisa r = 56 berarti 56 adalah pembagi dari 341.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan multiplikatif antar-basis uji</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa himpunan pembohong Fermat tertutup terhadap perkalian dan invers modulo n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan basis pembohong atau saksi baru dari kombinasi dua basis yang sudah diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a, b ∈ L_F(n), maka ab mod n ∈ L_F(n) dan a^(−1) mod n ∈ L_F(n)</li>
    <li>Jika a ∈ L_F(n) dan b ∈ W_F(n), maka ab mod n pasti merupakan saksi di W_F(n)</li>
    <li>Konsekuensi: bila ada satu saksi b, perkalian b dengan setiap elemen L_F(n) menghasilkan koset saksi</li>
    <li>Bukti singkat |L_F(n)| ≤ φ(n)/2 bagi setiap non-Carmichael komposit</li>
    <li>Rujukan: Rosen (2011), Bab 6; Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan pembohong Fermat L_F(n) membentuk subgrup di dalam (Z/nZ)* karena (ab)^(n−1) = a^(n−1) b^(n−1) ≡ 1·1 = 1 (mod n) (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misal b adalah saksi Fermat (b^(n−1) ≢ 1 mod n). 2) Untuk setiap a ∈ L_F(n), hitung c = (a·b) mod n. 3) Maka c^(n−1) ≡ 1·b^(n−1) ≢ 1 (mod n), sehingga c juga saksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 341, a = 2 adalah pembohong (2^340 ≡ 1 mod 341) dan b = 3 adalah saksi (3^340 ≡ 56 mod 341). Maka c = 6 juga pasti saksi (6^340 mod 341 = 56). Latihan: Verifikasi apakah a = 4 = 2² merupakan pembohong pada n = 341.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke pembuktian umum teorema Lagrange di luar konteks (Z/nZ)*.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teorema batas 50% bagi uji Fermat non-Carmichael pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil kali dua saksi b₁ dan b₂ selalu menjadi saksi (bisa saja saling membatalkan menjadi pembohong).</p>
  </details>

  <details>
  <summary><h3>E. Menggunakan basis prima kecil secara berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menilai efektivitas praktis penggunaan basis tetap a = 2, 3, 5, 7, 11 dalam pengujian manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan basis prima kecil dan mengenali kapan penambahan basis tetap tidak lagi ekonomis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis prima kecil memudahkan perhitungan tangan karena sifat perkalian biner dan kecil</li>
    <li>Banyak pseudoprime basis 2 langsung gugur oleh basis 3 (mis. 341, 645, 1.387)</li>
    <li>Komposit seperti 561 tetap lolos untuk SEMUA basis koprima (bilangan Carmichael)</li>
    <li>Menggabungkan saringan pembagian kecil sebelum uji Fermat</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Burton (2010), Bab 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian basis bertahap memeriksa a^(n−1) ≡ 1 (mod n) untuk daftar berurut basis kecil a ∈ {2, 3, 5, 7, …} dengan gcd(a, n) = 1 (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah n habis dibagi 2, 3, 5, 7. 2) Jalankan uji Fermat pada a = 2. 3) Bila lolos, lanjutkan a = 3, lalu a = 5. 4) Bila semua lolos, waspadai kemungkinan bilangan Carmichael.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 1.387 = 19 × 73, basis a = 2 lolos (2^1386 mod 1387 = 1), tetapi basis a = 3 gagal (3^1386 mod 1387 = 875). Latihan: Uji n = 645 pada basis a = 2 dan a = 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel basis deterministik optimal 64-bit milik Jaeschke/Sorenson–Webster (cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari uji basis tunggal ke perbandingan multi-basis di Bab 4 dan 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai bahwa lolos uji Fermat pada 10 basis prima pertama sudah menjamin n bukan komposit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pseudoprime basis dua</h2></summary>
<p><strong>Catatan:</strong> Mengkaji himpunan bilangan komposit ganjil yang menipu uji Fermat pada basis paling populer, yaitu a = 2.</p>

  <details>
  <summary><h3>A. Definisi dan daftar awal pseudoprime basis dua</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pseudoprime Fermat basis 2 (psp(2)) beserta contoh-contoh terkecil di bawah 2.000.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali definisi psp(2) dan memverifikasi empat contoh terkecilnya secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: komposit ganjil n sehingga 2^(n−1) ≡ 1 (mod n)</li>
    <li>Lima psp(2) terkecil: 341, 561, 645, 1.105, 1.387</li>
    <li>Faktorisasi masing-masing: 11×31, 3×11×17, 3×5×43, 5×13×17, 19×73</li>
    <li>Perbedaan psp(2) biasa (341, 645, 1.387) dengan bilangan Carmichael (561, 1.105)</li>
    <li>Rujukan: Pomerance (1992); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pseudoprime basis dua, ditulis psp(2) atau bilangan Poulet/Sarrus, adalah bilangan bulat komposit n > 1 yang memenuhi 2^(n−1) ≡ 1 (mod n) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan n komposit ganjil (n > 2). 2) Hitung 2^(n−1) mod n. 3) Jika hasilnya 1, catat n ∈ psp(2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima elemen terkecil psp(2) adalah 341, 561, 645, 1105, 1387. Pada n = 341 = 11×31, 2^340 mod 341 = 1. Pada n = 645 = 3×5×43, 2^644 mod 645 = 1. Latihan: Verifikasi apakah n = 1.905 = 3×5×127 termasuk psp(2) (nilai 2^1904 mod 1905 = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi super-Poulet yang seluruh pembaginya ikut memenuhi 2^d ≡ 2 (mod d).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi daftar contoh acuan untuk Bab 4, 7, 8, dan 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua psp(2) adalah bilangan Carmichael; nyatanya 341, 645, dan 1.387 bukan Carmichael.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi M_p = 2^p − 1 sebagai sumber pseudoprime</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika p prima ganjil dan M_p = 2^p − 1 komposit, maka M_p pasti merupakan psp(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun psp(2) baru yang berukuran besar dari bilangan Mersenne komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n = 2^p − 1 dengan p prima ganjil, ord_n(2) = p</li>
    <li>Oleh FLT, p | (2^p − 2) = n − 1</li>
    <li>Akibatnya 2^(n−1) = (2^p)^((n−1)/p) ≡ 1 (mod n)</li>
    <li>Contoh klasik: M₁₁ = 2^11 − 1 = 2.047 = 23 × 89 adalah psp(2)</li>
    <li>Rujukan: Burton (2010), Bab 5; Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Mersenne adalah M_p = 2^p − 1 dengan p prima. Bila M_p komposit, M_p pasti merupakan psp(2) (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih prima ganjil p. 2) Hitung n = 2^p − 1. 3) Bila n komposit, verifikasi p | (2^p − 2) oleh FLT. 4) Karena 2^p ≡ 1 (mod n) dan p | (n − 1), simpulkan 2^(n−1) ≡ 1 (mod n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk p = 11, M₁₁ = 2.047 = 23 × 89 (komposit). Oleh FLT, 11 | (2^11 − 2) = 2.046 (2.046 = 11 × 186). Maka 2^2046 = (2^11)^186 ≡ 1^186 = 1 (mod 2.047). Latihan: Terapkan bukti yang sama pada p = 23 (M₂₃ = 8.388.607 = 47 × 178.481).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Lucas–Lehmer untuk menentukan keprimaan M_p (rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konstruksi eksponensial ini dengan bukti tak berhingganya psp(2) di subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa semua bilangan Mersenne komposit pasti menjadi bilangan Carmichael; faktanya 2.047 bukan Carmichael.</p>
  </details>

  <details>
  <summary><h3>C. Bukti tak berhingganya pseudoprime basis dua</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bukti konstruktif klasik Malo (1903) bahwa jumlah psp(2) tidak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan tak hingga banyaknya psp(2) dengan konstruksi berulang n_{k+1} = 2^{n_k} − 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika n adalah psp(2), maka m = 2^n − 1 juga komposit karena punya faktor nontrivial</li>
    <li>Bukti m komposit: jika n = ab dengan 1 < a, b < n, maka (2^a − 1) | (2^n − 1)</li>
    <li>Bukti n | (m − 1): karena n ∈ psp(2), maka n | (2^n − 2) = m − 1</li>
    <li>Akibatnya 2^(m−1) = (2^n)^((m−1)/n) ≡ 1 (mod m), sehingga m ∈ psp(2)</li>
    <li>Rujukan: Pomerance (1992); Hardy &amp; Wright (2008), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Malo (1903): Himpunan pseudoprime Fermat basis 2 bersifat tak berhingga (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari n₀ = 341 ∈ psp(2). 2) Definisikan n_{k+1} = 2^{n_k} − 1. 3) Buktikan n_{k+1} komposit via faktorisasi (2^a − 1). 4) Buktikan 2^{n_{k+1}−1} ≡ 1 (mod n_{k+1}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari n₀ = 341 = 11 × 31, dibentuk n₁ = 2^341 − 1. Bilangan n₁ pasti komposit karena habis dibagi 2^11 − 1 = 2.047 (dan 2^31 − 1), sekaligus memenuhi 341 | (2^341 − 2) = n₁ − 1 sehingga 2^(n₁−1) ≡ 1 (mod n₁). Latihan: Tunjukkan dua pembagi nontrivial dari 2^645 − 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke bukti analitik asimtotik kerapatan ψ₂(x) oleh Pomerance.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara teoretis bahwa uji Fermat basis 2 tidak pernah bebas dari jebakan komposit di rentang mana pun.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bagian 'komposit' dalam induksi Malo — padahal tanpa itu m bisa saja prima.</p>
  </details>

  <details>
  <summary><h3>D. Struktur faktor prima dari pseudoprime basis dua</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan faktor prima p dan q sehingga n = p·q menjadi psp(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek syarat orde perkalian agar hasil kali dua prima menjadi psp(2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n = p·q (prima ganjil berbeda), psp(2) tepat bila ord_p(2) | (q − 1) dan ord_q(2) | (p − 1)</li>
    <li>Bukti memakai q − 1 ≡ n − 1 (mod p − 1) karena n − 1 = p(q−1) + (p−1)</li>
    <li>Pola n = 341 = 11×31: ord₁₁(2) = 10 | 30 dan ord₃₁(2) = 5 | 10</li>
    <li>Pola n = 1.387 = 19×73: ord₁₉(2) = 18 | 72 dan ord₇₃(2) = 9 | 18</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semiprima ganjil n = p·q, identitas n − 1 = p(q − 1) + (p − 1) menyederhanakan syarat 2^(n−1) ≡ 1 (mod p) menjadi 2^(q−1) ≡ 1 (mod p) karena gcd(p, ord_p(2)) = 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ord_p(2) dan ord_q(2). 2) Cek apakah ord_p(2) membagi q − 1. 3) Cek apakah ord_q(2) membagi p − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 1.387 = 19 × 73: ord₁₉(2) = 18 membagi 73 − 1 = 72, dan ord₇₃(2) = 9 membagi 19 − 1 = 18. Maka 1.387 adalah psp(2). Latihan: Cek n = 2.047 = 23 × 89 memakai ord₂₃(2) = 11 dan ord₈₉(2) = 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi pseudoprime dengan lebih dari 3 faktor prima secara analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan pembaca membedakan pseudoprime dua faktor (non-Carmichael) dari bilangan Carmichael (≥ 3 faktor).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ord_p(2) | (q − 1) saja sudah cukup tanpa memeriksa syarat simetris ord_q(2) | (p − 1).</p>
  </details>

  <details>
  <summary><h3>E. Mengapa psp(2) tetap jarang pada rentang kecil</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan frekuensi kemunculan psp(2) dengan jumlah bilangan prima pada interval yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menafsirkan secara kuantitatif seberapa jarang psp(2) muncul dibanding bilangan prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di bawah 1.000: ada 168 bilangan prima, tetapi hanya 3 psp(2) (341, 561, 645)</li>
    <li>Di bawah 3.000: jumlah psp(2) terhitung tepat dan jauh di bawah jumlah prima</li>
    <li>Mengapa kelangkaan di rentang kecil sering menipu intuisi awal pemula</li>
    <li>Perbandingan risiko ketika n membesar tanpa saringan tambahan</li>
    <li>Rujukan: Pomerance (1992); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan pseudoprime basis 2 jauh lebih kecil daripada kerapatan bilangan prima π(x) ≈ x/ln x pada rentang yang sama (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung cacah psp(2) pada interval [1, N] melalui daftar terverifikasi. 2) Bandingkan dengan cacah prima π(N). 3) Catat rasio salah-lolos bila hanya mengandalkan basis 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bawah 3.000, tercatat tepat 11 bilangan psp(2) yaitu 341, 561, 645, 1105, 1387, 1729, 1905, 2047, 2465, 2701, 2821, dibandingkan ratusan bilangan prima. Pada [1, 1.000] hanya 3 dari 168 kandidat prima yang merupakan psp(2) (1,8%). Latihan: Hitung persentase psp(2) di bawah 1.500.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi batas atas asimtotik analitik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi mengapa pengujian praktis membutuhkan basis lain (Bab 4) dan uji kuat (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jarang berarti tidak ada — dalam kriptografi atau pengujian massal, kasus langka pasti tercapai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pseudoprime basis lain</h2></summary>
<p><strong>Catatan:</strong> Memperluas konsep pseudoprime ke basis a = 3, 5, 7, serta menguji irisan beberapa basis sekaligus.</p>

  <details>
  <summary><h3>A. Pseudoprime basis tiga dan basis lima</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan daftar awal psp(3) dan psp(5) dengan psp(2) untuk melihat kemandirian antar-basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan dan memverifikasi elemen awal psp(3) dan psp(5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima psp(3) terkecil: 91, 121, 286, 671, 703 (termasuk komposit genap seperti 286)</li>
    <li>Mengapa bilangan komposit genap bisa menjadi psp(3) bila gcd(3, n) = 1</li>
    <li>Lima psp(5) terkecil menurut definisi umum (termasuk genap dan Carmichael): 4, 124, 217, 561, 781</li>
    <li>Perbandingan faktor prima kecil pada psp(3) dan psp(5)</li>
    <li>Rujukan: Rosen (2011), Bab 6; Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pseudoprime Fermat basis a, ditulis psp(a), adalah bilangan komposit n > 1 dengan gcd(a, n) = 1 yang memenuhi a^(n−1) ≡ 1 (mod n) (Rosen, 2011). Untuk basis ganjil a, n tidak harus ganjil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan n komposit dan gcd(a, n) = 1. 2) Hitung a^(n−1) mod n. 3) Cek apakah hasilnya 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima psp(3) terkecil di bawah 1.500 adalah 91, 121, 286, 671, 703; perhatikan 91 = 7 × 13 (3^90 mod 91 = 1) dan 121 = 11² (3^120 mod 121 = 1). Untuk basis 5, elemen di bawah 1.500 adalah 4, 124, 217, 561, 781. Latihan: Verifikasi 3^120 ≡ 1 (mod 121) lewat ord₁₂₁(3) = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi pseudoprime berbasis parameter keluarga kuadratik (rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung terhadap psp(2) dari Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pseudoprime basis 3 selalu harus bilangan ganjil; faktanya 286 = 2×11×13 lolos basis 3.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Cipolla untuk sembarang basis a ≥ 2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk setiap basis bulat a ≥ 2 terdapat tak hingga banyaknya pseudoprime basis a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan rumus Cipolla (1903) untuk menghasilkan psp(a) dari bilangan prima cukup besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Cipolla untuk basis a ≥ 2 dan prima ganjil p dengan p ∤ a(a²−1):</li>
    <li>n = [(a^p − 1)/(a − 1)] · [(a^p + 1)/(a + 1)] = (a^(2p) − 1)/(a² − 1)</li>
    <li>Bukti bahwa kedua faktor > 1 dan ganjil sehingga n pasti komposit</li>
    <li>Bukti bahwa 2p | (n − 1) sehingga a^(n−1) ≡ 1 (mod n)</li>
    <li>Rujukan: Pomerance (1992); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Cipolla (1903): Untuk setiap bilangan bulat a ≥ 2, terdapat tak hingga banyaknya pseudoprime Fermat basis a (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih prima ganjil p yang tidak membagi a(a² − 1). 2) Bentuk u = (a^p − 1)/(a − 1) dan v = (a^p + 1)/(a + 1). 3) Set n = u·v. 4) Verifikasi 2p | (n − 1) dan a^(2p) ≡ 1 (mod n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a = 2 dan p = 5 (5 ∤ 2·3 = 6): u = (32−1)/1 = 31 dan v = (32+1)/3 = 11, sehingga n = 31 × 11 = 341. Latihan: Hitung hasil rumus Cipolla untuk a = 3, p = 5 (u = 121, v = 61, n = 7381).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke pembuktian kepadatan asimtotik Cipolla untuk basis majemuk.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat teorema Malo (Bab 3.C) dari kasus khusus a = 2 menjadi semua basis bulat a ≥ 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih prima p yang membagi a² − 1 sehingga faktor pembilang gagal terbagi habis atau gagal memberi 2p | (n − 1).</p>
  </details>

  <details>
  <summary><h3>C. Irisan pseudoprime dua basis sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah pengujian ganda dengan basis 2 dan basis 3 menyingkirkan sebagian besar jebakan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung irisan psp(2) ∩ psp(3) dan membedakannya dari bilangan Carmichael.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ganda: n lolos bila 2^(n−1) ≡ 1 (mod n) dan 3^(n−1) ≡ 1 (mod n)</li>
    <li>n = 341 ∈ psp(2) gugur di basis 3; n = 91 ∈ psp(3) gugur di basis 2</li>
    <li>Irisan psp(2) ∩ psp(3) tetap memuat bilangan Carmichael yang koprima dengan 6 (mis. 1.105, 1.729)</li>
    <li>Perhatikan: 561 dan 645 tidak masuk psp(3) karena habis dibagi 3</li>
    <li>Rujukan: Rosen (2011), Bab 6; Burton (2010), Bab 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan psp(a) ∩ psp(b) adalah himpunan komposit n dengan gcd(ab, n) = 1 yang memenuhi sekaligus a^(n−1) ≡ 1 dan b^(n−1) ≡ 1 (mod n) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil kandidat n dari psp(2). 2) Uji gcd(3, n) = 1 dan 3^(n−1) ≡ 1 (mod n). 3) Pisahkan yang lolos menjadi Carmichael vs non-Carmichael dengan memeriksa kriteria Korselt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di antara lima psp(2) pertama (341, 561, 645, 1.105, 1.387), yang juga masuk psp(3) adalah [1105] — perhatikan 561 dan 645 gagal karena gcd(3, n) = 3! Latihan: Cek n = 1.105 dan n = 1.729 pada basis 2, 3, dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tabel seluruh irisan basis 2, 3, 5, 7 di atas 10^6.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas batas uji Fermat multi-basis dan mengantar ke definisi bilangan Carmichael di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 561 lolos uji Fermat basis 3 dengan residu 1, padahal gcd(3, 561) = 3 sehingga 3^560 mod 561 = 375 ≠ 1.</p>
  </details>

  <details>
  <summary><h3>D. Pseudoprime pada basis kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa basis a = b² bukan basis independen dari basis b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap pseudoprime basis b otomatis menjadi pseudoprime basis b².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika b^(n−1) ≡ 1 (mod n), maka (b²)^(n−1) = (b^(n−1))² ≡ 1² = 1 (mod n)</li>
    <li>Basis a = 4 = 2² tidak memberi informasi tambahan atas basis a = 2</li>
    <li>Kemungkinan sebaliknya: b^(n−1) ≡ −1 (mod n) tetap menghasilkan (b²)^(n−1) ≡ 1 (mod n)</li>
    <li>Implikasi praktis: hindari memilih basis kuadrat sempurna dalam uji Fermat</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ≥ 1, psp(b) ⊆ psp(b^k). Pemilihan basis pangkat sempurna a = b^k selalu lebih lemah atau setara dengan basis dasarnya b (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah basis a dapat ditulis sebagai b^k dengan k ≥ 2. 2) Bila ya, ganti basis a dengan b untuk memperoleh saringan yang lebih ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 15, basis 2 gagal (2^14 mod 15 = 4 ≠ 1), tetapi basis 4 = 2² malah lolos (4^14 mod 15 = 1). Latihan: Uji n = 21 pada basis 2 dan basis 4 (4^20 mod 21 = 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan basis bebas-kuadrat secara umum dalam ruang vektor F_2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan praktis bagi pemilihan basis pada Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai basis 2 dan 4 secara berpasangan dan menganggapnya setara dengan dua uji independen.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan psp(2), psp(3), dan psp(5)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan struktur faktor, paritas, dan irisan untuk tiga basis prima terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan perilaku uji Fermat pada basis 2, 3, dan 5 secara ringkas dan akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paritas: psp(2) selalu ganjil; psp(3) dan psp(5) dapat berupa komposit genap</li>
    <li>Contoh terkecil: 341 (basis 2), 91 (basis 3), 217 (basis 5)</li>
    <li>Semua Carmichael ganjil yang koprima dengan a selalu masuk psp(a)</li>
    <li>Kombinasi 3 basis prima kecil menyingkirkan banyak jebakan tetapi tetap gagal pada Carmichael</li>
    <li>Rujukan: Pomerance (1992); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komparasi multi-basis menunjukkan himpunan psp(a) bergantung kuat pada basis a, namun berbagi inti bersama berupa himpunan bilangan Carmichael yang koprima dengan a (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk setiap kandidat n, hitung r_a = a^(n−1) mod n bagi a ∈ {2, 3, 5}. 2) Tandai status lolos/gagal dan catat nilai gcd(a, n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 91 gagal di basis 2 (r=64), lolos di basis 3 (r=1), dan gagal di basis 5 (r=64). Sementara n = 217 gagal di basis 2 (r=64) dan 3 (r=78), tetapi lolos di basis 5 (r=1). Latihan: Lengkapi tabel serupa untuk n = 121 dan n = 341.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Solovay–Strassen penuh berbasis simbol Jacobi (diperkenalkan ringkas di Bab 7, dibahas dalam di rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian pseudoprime basis tunggal dan mempersiapkan masuk ke bilangan Carmichael (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap n = 1.729 pasti gagal di salah satu basis prima kecil antara 2, 3, dan 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Bilangan Carmichael</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan komposit 'penipu mutlak' yang lolos uji Fermat untuk setiap basis yang koprima dengannya.</p>

  <details>
  <summary><h3>A. Definisi bilangan Carmichael dan sifat penipu mutlak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi formal bilangan Carmichael serta bentuk ekuivalen a^n ≡ a (mod n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan bilangan Carmichael dan menjelaskan mengapa uji Fermat tidak pernah bisa mendeteksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: komposit n > 1 dengan a^(n−1) ≡ 1 (mod n) untuk semua a dengan gcd(a, n) = 1</li>
    <li>Bentuk ekuivalen: a^n ≡ a (mod n) untuk semua bilangan bulat a ∈ Z</li>
    <li>Mengapa tidak ada saksi Fermat di dalam grup (Z/nZ)*</li>
    <li>Perbedaan cara mendeteksi Carmichael: gcd(a, n) > 1 atau beralih ke uji Miller–Rabin</li>
    <li>Rujukan: Carmichael (1910); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Carmichael (pseudoprime mutlak) adalah bilangan bulat komposit n > 1 sehingga a^(n−1) ≡ 1 (mod n) untuk setiap bilangan bulat a yang koprima dengan n (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah n komposit. 2) Secara definisi, verifikasi bahwa setiap elemen (Z/nZ)* memiliki orde yang membagi n − 1 (disederhanakan via Korselt di Bab 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 561 = 3 × 11 × 17 memiliki φ(561) = 320 basis koprima. Seluruh 320 basis tersebut memenuhi a^560 ≡ 1 (mod 561). Satu-satunya cara uji Fermat menangkap 561 adalah memilih basis yang punya faktor 3, 11, atau 17. Latihan: Buktikan bahwa 'a^n ≡ a mod n untuk semua a' berimplikasi 'a^(n−1) ≡ 1 mod n bila gcd(a, n) = 1'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi Carmichael untuk polinomial atau lapangan hingga (di luar cakupan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pusat kajian teori Bab 5–6 dan kasus uji utama di Bab 8 dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa 'tidak ada basis sama sekali' yang menggagalkan 561; basis a = 3 menggagalkannya karena gcd(3, 561) = 3.</p>
  </details>

  <details>
  <summary><h3>B. Anatomi 561: bilangan Carmichael terkecil</h3></summary>
  <p><strong>Catatan:</strong> Membedah n = 561 = 3 × 11 × 17 secara tuntas dari sisi faktor, eksponen Carmichael λ(n), dan pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan langkah demi langkah bahwa 561 adalah bilangan Carmichael.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi prima: 561 = 3 × 11 × 17 (tiga faktor prima ganjil berbeda)</li>
    <li>Hitung p − 1: 2, 10, dan 16</li>
    <li>Hitung λ(561) = lcm(2, 10, 16) = 80</li>
    <li>Karena 560 = 7 × 80, maka λ(561) | (561 − 1)</li>
    <li>Rujukan: Carmichael (1910); Burton (2010), Bab 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Carmichael λ(n) menyatakan eksponen positif terkecil sehingga a^λ(n) ≡ 1 (mod n) untuk semua gcd(a, n) = 1. Untuk n bebas kuadrat, λ(n) = lcm(p_i − 1) (Carmichael, 1910).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan 561 = 3 × 11 × 17. 2) Cek bebas kuadrat. 3) Hitung λ(561) = lcm(2, 10, 16) = 80. 4) Bagi 560 dengan 80: 560 / 80 = 7 (habis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk setiap a dengan gcd(a, 561) = 1, berlaku a^2 ≡ 1 (mod 3), a^10 ≡ 1 (mod 11), dan a^16 ≡ 1 (mod 17). Karena 560 habis dibagi 2, 10, dan 16, maka a^560 ≡ 1 (mod 561). Latihan: Tunjukkan 2^560 ≡ 1 (mod 561) hanya memakai 2^80 ≡ 1 (mod 561).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sifat umum λ(n) pada pangkat prima genap 2^k menjadi milik rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan pola pembuktian konkret yang langsung digeneralisasi oleh kriteria Korselt di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 561 gagal menjadi Carmichael hanya karena 3 | 561 dan gcd(3, 561) > 1.</p>
  </details>

  <details>
  <summary><h3>C. Tujuh bilangan Carmichael terkecil</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan dan memverifikasi tabel tujuh bilangan Carmichael pertama di bawah 10.000.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan memverifikasi ketujuh bilangan Carmichael terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar: 561, 1.105, 1.729, 2.465, 2.821, 6.601, 8.911</li>
    <li>Faktorisasi: 3·11·17; 5·13·17; 7·13·19; 5·17·29; 7·13·31; 7·23·41; 7·19·67</li>
    <li>Verifikasi n = 1.729 (bilangan Hardy–Ramanujan) sebagai Carmichael ketiga</li>
    <li>Nilai λ(n) dan hasil bagi (n − 1)/λ(n) untuk masing-masing</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh bilangan Carmichael pertama semuanya ganjil, bebas kuadrat, dan memiliki tepat tiga faktor prima (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap n di daftar: 1) Faktorkan menjadi tiga prima p, q, r. 2) Cek p−1, q−1, r−1 semuanya membagi n − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 1.105 = 5 × 13 × 17 → n−1 = 1.104 habis dibagi 4 (276), 12 (92), dan 16 (69). n = 1.729 = 7 × 13 × 19 → n−1 = 1.728 habis dibagi 6 (288), 12 (144), dan 18 (96). Latihan: Verifikasi n = 2.465 = 5 × 17 × 29 dan n = 2.821 = 7 × 13 × 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar bilangan Carmichael empat faktor terkecil (41.041) kecuali sebagai catatan pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bank kasus uji utama pada latihan Bab 14 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bahwa 1.729 = 1³ + 12³ = 9³ + 10³ adalah bilangan prima karena sulit difaktorkan di kepala.</p>
  </details>

  <details>
  <summary><h3>D. Konstruksi Chernick (6k+1)(12k+1)(18k+1)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keluarga parametrik Chernick (1939) yang menghasilkan bilangan Carmichael tiga faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai formula Chernick untuk membangun dan menguji kandidat bilangan Carmichael.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika 6k+1, 12k+1, dan 18k+1 semuanya prima, maka n = (6k+1)(12k+1)(18k+1) adalah Carmichael</li>
    <li>Bukti aljabar: n − 1 = 36k(36k² + 11k + 1) selalu habis dibagi 6k, 12k, dan 18k</li>
    <li>Nilai k = 1 menghasilkan 7 × 13 × 19 = 1.729</li>
    <li>Nilai k = 6 menghasilkan 37 × 73 × 109 = 294.409</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga Chernick menghasilkan produk tiga prima berbentuk U₃(k) = (6k+1)(12k+1)(18k+1) yang otomatis memenuhi syarat Korselt (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih bilangan bulat positif k. 2) Cek apakah p = 6k+1, q = 12k+1, r = 18k+1 ketiganya prima. 3) Bila ya, kalikan untuk memperoleh Carmichael.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 1: p = 7, q = 13, r = 19 (ketiganya prima) → n = 1.729. Untuk k = 2: 13, 25 (bukan prima), 37 → gagal. Untuk k = 6: 37, 73, 109 (ketiganya prima) → n = 294.409. Latihan: Periksa k = 3, 4, dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Konjektur bahwa terdapat tak hingga banyaknya k demikian belum terbukti; dicatat sebagai catatan singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar sederhana dengan sifat pembagian kriteria Korselt di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap formula Chernick selalu menghasilkan Carmichael untuk setiap k tanpa mengecek keprimaan ketiga faktornya.</p>
  </details>

  <details>
  <summary><h3>E. Sejarah penemuan dan teorema Alford–Granville–Pomerance (1994)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perjalanan historis dari dugaan hingga bukti tak berhingganya bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami signifikansi teorema Alford–Granville–Pomerance (1994) bagi teori pengujian keprimaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korselt (1899) menemukan kriterianya tetapi belum menemukan contoh konkret</li>
    <li>Carmichael (1910) menemukan 561 dan beberapa contoh awal</li>
    <li>Alford, Granville, dan Pomerance (1994) membuktikan ada tak hingga banyaknya bilangan Carmichael</li>
    <li>Batas bawah C(x) > x^(2/7) untuk x cukup besar</li>
    <li>Rujukan: Alford, Granville, &amp; Pomerance (1994), Ann. of Math. 139(3):703–722; Korselt (1899)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C(x) menyatakan banyaknya bilangan Carmichael yang tidak melebihi x. Pada tahun 1994, Alford, Granville, dan Pomerance membuktikan C(x) > x^(2/7) untuk semua x yang cukup besar (Alford dkk., 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca dan interpretasikan implikasi batas C(x) > x^(2/7): untuk setiap batas atas N betapapun besarnya, selalu ada bilangan Carmichael > N sehingga uji Fermat murni tidak akan pernah menjadi uji deterministik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bawah 10^4 terdapat 7 bilangan Carmichael, dan batas bawah x^(2/7) memastikan pertumbuhan polinomial tak terbatas seiring x → ∞. Latihan: Bandingkan kontribusi Korselt (1899), Carmichael (1910), dan Alford dkk. (1994) dalam satu tabel kronologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan pembuktian analitik penuh makalah 20 halaman Annals of Mathematics (1994).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup konseptual Bab 5 sebelum masuk ke pembuktian teknis sifat Carmichael di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan Carmichael hanya ada sejumlah berhingga dan habis di atas batas 10^12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Ciri bilangan Carmichael</h2></summary>
<p><strong>Catatan:</strong> Membuktikan kriteria Korselt (1899) dan seluruh konsekuensi strukturalnya terhadap bilangan Carmichael.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti arah 'jika' Kriteria Korselt</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa bilangan komposit bebas kuadrat dengan (p − 1) | (n − 1) pasti merupakan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan arah kecukupan Kriteria Korselt menggunakan FLT dan Teorema Sisa Cina.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat (i): n bebas kuadrat (p² ∤ n untuk setiap prima p)</li>
    <li>Syarat (ii): untuk setiap prima p | n berlaku (p − 1) | (n − 1)</li>
    <li>Dari gcd(a, n) = 1 didapat gcd(a, p) = 1, sehingga a^(p−1) ≡ 1 (mod p)</li>
    <li>Karena (p − 1) | (n − 1), maka a^(n−1) ≡ 1 (mod p) untuk setiap p | n, lalu gabung via CRT</li>
    <li>Rujukan: Korselt (1899); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Korselt: bilangan bulat komposit n > 1 adalah bilangan Carmichael jika dan hanya jika (i) n bebas kuadrat dan (ii) (p − 1) | (n − 1) untuk setiap prima p | n (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan n = p₁ p₂ … p_r dengan p_i berbeda. 2) Untuk setiap i, tulis n − 1 = k_i (p_i − 1). 3) Hitung a^(n−1) = (a^(p_i−1))^(k_i) ≡ 1 (mod p_i). 4) Terapkan Teorema Sisa Cina.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan 2.465 = 5 × 17 × 29 adalah Carmichael: bebas kuadrat; n − 1 = 2.464. Cek 2.464 / 4 = 616, 2.464 / 16 = 154, dan 2.464 / 28 = 88. Maka 2.465 lolos untuk semua basis koprima. Latihan: Terapkan pembuktian arah 'jika' pada n = 6.601 = 7 × 23 × 41.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti arah 'hanya jika' dipisahkan ke subbab B agar alur pembuktian terstruktur jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh numerik Bab 5 dengan landasan teoretis lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat bebas kuadrat ketika hanya mengecek (p − 1) | (n − 1).</p>
  </details>

  <details>
  <summary><h3>B. Bukti arah 'hanya jika' Kriteria Korselt</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa setiap bilangan Carmichael wajib bebas kuadrat dan memenuhi (p − 1) | (n − 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan akar primitif modulo p dan CRT untuk membuktikan perlunya kedua syarat Korselt.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bebas kuadrat via kontradiksi: misalkan p² | n, tulis n = p^k m dengan k ≥ 2, gcd(p, m) = 1</li>
    <li>Bangun a via CRT sehingga a ≡ 1 + p (mod p²) dan a ≡ 1 (mod m)</li>
    <li>Tunjukkan (1 + p)^(n−1) ≡ 1 + (n−1)p ≡ 1 − p ≢ 1 (mod p²)</li>
    <li>Bukti (p − 1) | (n − 1) dengan memilih a ≡ g (mod p) untuk akar primitif g modulo p</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika n Carmichael, tidak mungkin p² | n dan tidak mungkin ord_p(g) = p − 1 gagal membagi n − 1 (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk bebas kuadrat, konstruksi a ≡ 1 + p (mod p²) dan a ≡ 1 (mod m) lalu ekspansi binomial. 2) Untuk (p − 1) | (n − 1), pilih g akar primitif mod p dan terapkan CRT untuk mendapat a koprima dengan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengapa 45 = 3² × 5 tidak mungkin Carmichael? Ambil a ≡ 1 + 3 = 4 (mod 9) dan a ≡ 1 (mod 5), yakni a = 31 (gcd(31, 45) = 1). Didapat 31^44 mod 9 = 7 ≠ 1, sehingga gagal! Latihan: Cari saksi konkret bagi n = 27 = 3³ memakai a = 4 (4^26 mod 27 = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Eksistensi akar primitif modulo prima ganjil dipakai sebagai fakta standar (dibuktikan di rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti dua arah Kriteria Korselt bersama Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih a = 1 + p tanpa menyelaraskan modulo m lewat CRT sehingga gcd(a, n) bisa > 1.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa semua bilangan Carmichael ganjil</h3></summary>
  <p><strong>Catatan:</strong> Bukti singkat dan elegan bahwa tidak ada bilangan Carmichael genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dalam tiga baris bahwa setiap bilangan Carmichael selalu ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n > 2, pilih basis a = n − 1 ≡ −1 (mod n) yang jelas koprima dengan n</li>
    <li>Karena n Carmichael, (−1)^(n−1) ≡ 1 (mod n)</li>
    <li>Karena n > 2, −1 ≢ 1 (mod n), sehingga pangkat n − 1 harus genap</li>
    <li>Akibatnya n = (n − 1) + 1 harus ganjil</li>
    <li>Rujukan: Conrad (2012); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada bilangan bulat genap yang memenuhi definisi Carmichael; semua bilangan Carmichael berbentuk 2m + 1 dengan m ≥ 280 (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi a = n − 1 ke a^(n−1) ≡ 1 (mod n). 2) Sederhanakan menjadi (−1)^(n−1) ≡ 1 (mod n). 3) Simpulkan n − 1 genap, jadi n ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 6, basis a = 5 ≡ −1 (mod 6) menghasilkan 5^5 ≡ −1 ≡ 5 ≠ 1 (mod 6), sehingga 6 langsung gugur. Hal yang sama berlaku untuk semua bilangan genap n ≥ 4. Latihan: Buktikan pernyataan yang sama langsung memakai Kriteria Korselt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas psp(3) genap seperti 286 yang tetap mungkin pada basis tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat basis trivial Bab 2.B dengan ciri struktural bilangan Carmichael.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyebut syarat n > 2 ketika menyimpulkan −1 ≢ 1 (mod n).</p>
  </details>

  <details>
  <summary><h3>D. Minimal tiga faktor prima berbeda</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tidak ada semiprima n = p·q yang dapat menjadi bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap bilangan Carmichael memiliki ω(n) ≥ 3 faktor prima berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Andaikan n = p·q dengan p > q prima ganjil berbeda</li>
    <li>Tulis n − 1 = pq − 1 = q(p − 1) + (q − 1)</li>
    <li>Oleh Korselt, (p − 1) | (n − 1), sehingga (p − 1) harus membagi (q − 1)</li>
    <li>Kontradiksi dengan 0 < q − 1 < p − 1</li>
    <li>Rujukan: Carmichael (1910); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ω(n) menghitung banyaknya faktor prima berbeda dari n. Bagi setiap bilangan Carmichael n, berlaku ω(n) ≥ 3 (Carmichael, 1910).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan n = p·q dengan p > q. 2) Reduksi n − 1 modulo (p − 1) menghasilkan sisa q − 1. 3) Karena 0 < q − 1 < p − 1, tidak mungkin (p − 1) | (q − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pseudoprime dua faktor n = 341 = 11 × 31, cek apakah (31 − 1) = 30 membagi (11 − 1) = 10: tidak! Maka 341 langsung terbukti bukan Carmichael. Latihan: Sangkal n = 1.387 = 19 × 73 sebagai Carmichael.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas jumlah faktor prima untuk bilangan Carmichael di atas 10^15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi saringan cepat dalam menentukan apakah sebuah pseudoprime mungkin Carmichael.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik urutan ketaksamaan sehingga mengecek (q − 1) | (p − 1) (yang kadang memang benar, mis. 10 | 30 pada 341).</p>
  </details>

  <details>
  <summary><h3>E. Batas atas faktor prima p < √n</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketaksamaan ukuran faktor prima pada setiap bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap faktor prima p dari bilangan Carmichael n selalu memenuhi p < √n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis n = p·m dengan m komposit (minimal hasil kali 2 prima lain)</li>
    <li>Gunakan fakta n − 1 = p·m − 1 ≡ m − 1 (mod p − 1) sehingga (p − 1) | (m − 1)</li>
    <li>Karena m − 1 ≥ p − 1, maka m ≥ p</li>
    <li>Karena n bebas kuadrat, m ≠ p, sehingga m > p dan p² < p·m = n</li>
    <li>Rujukan: Conrad (2012); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan Carmichael n dan setiap prima p | n, berlaku p < √n (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis n = p·m. 2) Reduksi n − 1 modulo (p − 1) menjadi m − 1. 3) Dari (p − 1) | (m − 1) dan m − 1 > 0, simpulkan m ≥ p. 4) Karena n bebas kuadrat, p² < n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 561 = 3 × 11 × 17, √561 ≈ 23,69 dan faktor terbesarnya 17 < 23,69. Pada n = 8.911 = 7 × 19 × 67, √8.911 ≈ 94,40 dan 67 < 94,40. Latihan: Periksa batas √n bagi ketujuh Carmichael pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan batas bawah faktor prima terkecil p₁ < n^(1/3).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan besar antara Carmichael dan semiprima RSA yang punya satu faktor > √n.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat p < √n hanya berlaku pada faktor prima terkecil, padahal berlaku pada semua faktor prima p | n.</p>
  </details>

  <details>
  <summary><h3>F. Sifat koprima gcd(n, φ(n)) = 1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema struktural bahwa bilangan Carmichael selalu koprima dengan nilai fungsi Euler-nya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan gcd(n, φ(n)) = 1 bagi setiap bilangan Carmichael dan memanfaatkannya untuk mengeliminasi kandidat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n bebas kuadrat, φ(n) = ∏(p_i − 1)</li>
    <li>Jika suatu p_i | φ(n), maka p_i | (p_j − 1) untuk suatu j</li>
    <li>Oleh Korselt, (p_j − 1) | (n − 1), sehingga p_i | (n − 1)</li>
    <li>Kontradiksi dengan p_i | n (sebab p_i tidak mungkin membagi n dan n − 1 sekaligus)</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan n disebut bersifat siklik jika gcd(n, φ(n)) = 1. Setiap bilangan Carmichael bersifat siklik, sehingga tidak dapat memiliki faktor p dan q dengan p | (q − 1) (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan n. 2) Periksa apakah ada dua faktor prima p, q | n dengan p | (q − 1). 3) Bila ya, n mustahil bilangan Carmichael.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan komposit n = 3 × 7 × 13 = 273 langsung gugur sebagai kandidat Carmichael karena 3 | (7 − 1) = 6 (sehingga 3 | gcd(273, φ(273))). Pada n = 561 = 3 × 11 × 17, φ(561) = 320, jelas gcd(561, 320) = 1. Latihan: Periksa gcd(n, φ(n)) untuk n = 1.105 dan n = 1.729.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi lengkap grup siklik tunggal (milik cabang Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi keenam ciri utama bilangan Carmichael sebelum beralih ke uji Euler (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap bilangan dengan gcd(n, φ(n)) = 1 pasti Carmichael — padahal semua prima juga memenuhi sifat itu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Uji Euler dan kriteria terkait</h2></summary>
<p><strong>Catatan:</strong> Memperkuat saringan Fermat dengan membelah eksponen n − 1 menjadi (n − 1)/2 melalui simbol Jacobi.</p>

  <details>
  <summary><h3>A. Kriteria Euler untuk modulus prima</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk a^((p−1)/2) ≡ ±1 (mod p) dari Teorema Kecil Fermat untuk prima ganjil p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria Euler sebagai syarat perlu yang lebih ketat dari uji Fermat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk prima ganjil p, x² ≡ 1 (mod p) hanya punya solusi x ≡ ±1 (mod p)</li>
    <li>Karena (a^((p−1)/2))² = a^(p−1) ≡ 1 (mod p), maka a^((p−1)/2) ≡ ±1 (mod p)</li>
    <li>Hubungan dengan simbol Legendre: a^((p−1)/2) ≡ (a/p) (mod p)</li>
    <li>Jika hasil pangkat bukan 1 maupun p − 1, n pasti komposit</li>
    <li>Rujukan: Rosen (2011), Bab 11; Burton (2010), Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Euler menyatakan bahwa bagi prima ganjil p dan gcd(a, p) = 1 berlaku a^((p−1)/2) ≡ (a/p) (mod p), dengan (a/p) ∈ {−1, +1} sebagai simbol Legendre (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan n ganjil > 2 dan gcd(a, n) = 1. 2) Hitung e = (n − 1)/2. 3) Hitung r = a^e mod n. 4) Jika r ∉ {1, n − 1}, simpulkan n komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji n = 341 pada basis a = 2 meski ia psp(2): hitung 2^170 mod 341 = 1. Nilai 1 ini lalu dibandingkan dengan simbol Jacobi (2/341) di subbab berikut. Pada n = 561 basis a = 2: 2^280 mod 561 = 1. Latihan: Hitung 2^552 mod 1.105 (= 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema resiprositas kuadratik penuh dan bukti simbol Legendre menjadi milik rumpun 04 Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan dari uji Fermat (Bab 1–6) ke uji Miller–Rabin (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap n = 341 pasti lolos Euler hanya karena 2^170 mod 341 = 1 tanpa mengecek nilai (2/341).</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan a^((n−1)/2) mod n dengan simbol Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan uji Solovay–Strassen secara ringkas sebagai penyempurnaan langsung dari uji Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan membandingkan residu a^((n−1)/2) mod n terhadap simbol Jacobi (a/n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat uji Solovay–Strassen (1977): a^((n−1)/2) ≡ (a/n) (mod n)</li>
    <li>Jika residu = 1 padahal (a/n) = −1, n langsung terbongkar sebagai komposit</li>
    <li>Batas atas pembohong Euler: paling banyak φ(n)/2 untuk SETIAP komposit ganjil n (termasuk Carmichael!)</li>
    <li>Contoh klasik: n = 341 basis a = 2 → 2^170 ≡ 1 (mod 341) tetapi (2/341) = −1</li>
    <li>Rujukan: Solovay &amp; Strassen (1977); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pseudoprime Euler (Euler–Jacobi) basis a adalah komposit ganjil n dengan gcd(a, n) = 1 sehingga a^((n−1)/2) ≡ (a/n) (mod n) (Solovay &amp; Strassen, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung r = a^((n−1)/2) mod n. 2) Hitung J = (a/n) mod n (1 atau n − 1). 3) Jika r ≠ J, n pasti komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 341 = 11 × 31 dan a = 2: 2^170 mod 341 = 1, sedangkan simbol Jacobi (2/341) = -1 ≡ 340 (mod 341). Karena 1 ≢ 340 (mod 341), 341 terbongkar! Latihan: Uji n = 561 pada basis a = 2 (2^280 mod 561 = 1, (2/561) = 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan penuh pseudoprime kuadratik dan kriteria Euler–Jacobi menjadi milik rumpun 04 Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa tidak ada 'bilangan Carmichael' untuk uji Euler–Jacobi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan simbol Jacobi (a/n) = 1 sebagai bukti bahwa a adalah residu kuadratik modulo n komposit.</p>
  </details>

  <details>
  <summary><h3>C. Akar kuadrat nontrivial dari 1 modulo n</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep akar kuadrat nontrivial x² ≡ 1 (mod n) dengan x ≢ ±1 (mod n) sebagai kunci pembongkaran Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali akar kuadrat nontrivial dari 1 dan memanfaatkannya untuk menemukan faktor dari n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika n prima, x² ≡ 1 (mod n) tepat punya 2 solusi: 1 dan −1</li>
    <li>Jika n komposit ganjil dengan r faktor prima berbeda, ada 2^r solusi</li>
    <li>Setiap x dengan x² ≡ 1 (mod n) dan x ≢ ±1 (mod n) memenuhi n | (x − 1)(x + 1)</li>
    <li>Sehingga gcd(x − 1, n) dan gcd(x + 1, n) langsung menghasilkan faktor nontrivial n</li>
    <li>Rujukan: Rosen (2011), Bab 6; Miller (1976)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kuadrat nontrivial dari 1 modulo n adalah bilangan bulat x sehingga x² ≡ 1 (mod n) namun x ≢ 1 (mod n) dan x ≢ −1 (mod n) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Temukan x dengan x² ≡ 1 (mod n) dan x ∉ {1, n − 1}. 2) Hitung p = gcd(x − 1, n) dan q = gcd(x + 1, n). 3) Keduanya pasti faktor nontrivial dari n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 561 basis a = 2, ketika membagi pangkat 560 → 280 → 140 → 70 → 35, kita menemukan 2^140 mod 561 = 67, dan 67² mod 561 = 1 = 1! Nilai gcd(67 − 1, 561) = 33 dan gcd(67 + 1, 561) = 17. Latihan: Cek x = 103 pada n = 561 (103² mod 561 = 511).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke metode faktorisasi kuadratik Dixon/QS (rumpun 04 / Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mekanisme inti yang melandasi uji prima kuat Miller–Rabin pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa solusi x² ≡ 1 (mod n) hanya tepat dua buah jika n adalah prima (atau pangkat prima ganjil).</p>
  </details>

  <details>
  <summary><h3>D. Kelemahan uji Euler dibanding uji kuat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kasus di mana uji Euler–Jacobi lolos tetapi uji Miller–Rabin langsung menangkap komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa setiap strong pseudoprime pasti Euler–Jacobi pseudoprime, tetapi tidak sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Euler hanya memeriksa satu tingkat pembagian pangkat (n − 1)/2</li>
    <li>Uji kuat (Miller–Rabin) membelah semua faktor 2: n − 1 = 2^s · d</li>
    <li>Teorema: spsp(a) ⊆ epsp(a) ⊆ psp(a) untuk setiap basis koprima a</li>
    <li>Batas pembohong: Fermat ≤ φ(n) (Carmichael), Euler ≤ φ(n)/2, Miller–Rabin ≤ φ(n)/4</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang komposit ganjil n, himpunan pembohong memenuhi inklusi ketat S_L(n) ⊆ E_L(n) ⊆ L_F(n) (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek r = a^((n−1)/2) mod n dan bandingkan dengan (a/n). 2) Jika lolos, lanjutkan pembelahan pangkat genap hingga d ganjil untuk melihat apakah muncul akar kuadrat nontrivial dari 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan n = 561 lolos uji Euler pada basis a = 2 (2^280 mod 561 = 1 dan (2/561) = 1), tetapi langsung gugur pada uji kuat basis 2! Latihan: Cek n = 1.729 pada basis a = 2: bandingkan 2^864 mod 1.729 (1) terhadap (2/1729) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara mendalam rasio tepat pembohong Euler pada kelas khusus (rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung yang memotivasi peralihan ke uji prima kuat pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap uji Euler lebih ketat daripada uji Miller–Rabin karena memakai simbol Jacobi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan hierarki syarat perlu keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur penguatan dari FLT → uji Euler → uji Miller–Rabin beserta biaya komputasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat pengujian yang sesuai antara kecepatan dan keandalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fermat: 1 pangkat modular, gagal mutlak pada Carmichael</li>
    <li>Euler–Jacobi: 1 pangkat modular + 1 simbol Jacobi, bebas Carmichael (peluang salah ≤ 1/2)</li>
    <li>Miller–Rabin: 1 pangkat modular + hingga s−1 pengkuadratan, bebas Carmichael (peluang salah ≤ 1/4)</li>
    <li>Biaya komputasi ketiganya sama-sama O(k · log³ n) per putaran</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki uji probabilistik klasik: Fermat ≺ Euler–Jacobi ≺ Miller–Rabin berdasarkan kekuatan saringan pada kompleksitas asimtotik yang serupa (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks perbandingan 3 uji terhadap: (a) syarat pangkat, (b) deteksi Carmichael, (c) batas atas peluang salah per putaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan 20 putaran acak, Fermat gagal total pada 561, Euler menekan risiko menjadi ≤ 2^(−20) ≈ 9,54×10^(−7), sedangkan Miller–Rabin menekan risiko menjadi ≤ 4^(−20) ≈ 9,09×10^(−13). Latihan: Berapa putaran uji Euler agar peluang salah menyamai 10 putaran Miller–Rabin? (20 putaran).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Baillie–PSW gabungan dengan uji Lucas (milik cabang Ilmu Komputer / rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 7 langsung ke algoritma formal uji prima kuat pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari Miller–Rabin karena mengira jauh lebih lambat dari Fermat; padahal pengkuadratan sudah menjadi bagian pangkat modular.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Uji prima kuat</h2></summary>
<p><strong>Catatan:</strong> Menjabarkan algoritma Miller–Rabin, definisi pseudoprime kuat (strong pseudoprime), dan penangkapan Carmichael.</p>

  <details>
  <summary><h3>A. Dekomposisi n − 1 = 2^s · d dan syarat uji kuat</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan langkah pra-proses uji Miller–Rabin dengan mengeluarkan seluruh faktor 2 dari n − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan n − 1 = 2^s · d dan menuliskan kedua kondisi kelolosan uji prima kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis n − 1 = 2^s · d dengan s ≥ 1 dan d ganjil</li>
    <li>Kondisi 1: a^d ≡ 1 (mod n)</li>
    <li>Kondisi 2: ada r ∈ {0, 1, …, s − 1} sehingga a^(2^r · d) ≡ −1 (mod n)</li>
    <li>Interpretasi: dalam barisan kuadrat a^d, a^(2d), …, a^(2^s d), angka 1 hanya boleh muncul di awal atau tepat sesudah −1</li>
    <li>Rujukan: Miller (1976); Rabin (1980)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan komposit ganjil n adalah pseudoprime kuat basis a (spsp(a)) jika memenuhi a^d ≡ 1 (mod n) atau a^(2^r d) ≡ −1 (mod n) untuk suatu 0 ≤ r < s (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d = n − 1, s = 0. Selama d genap, d ← d/2 dan s ← s + 1. 2) Hitung x = a^d mod n. 3) Jika x = 1 atau x = n − 1, lolos. 4) Ulangi s − 1 kali: x ← x² mod n; jika x = n − 1, lolos. 5) Jika tidak, komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 561, 560 = 2^4 × 35 (s = 4, d = 35). Pada basis a = 2, barisan kuadratnya adalah 263 → 166 → 67 → 1 → 1. Karena 1 muncul setelah 67 (bukan 560), 561 langsung terbukti komposit! Latihan: Tulis dekomposisi 2^s·d untuk n = 1.729 dan n = 2.047.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian hipotesis Riemann tergeneralisasi (GRH) pada versi deterministik Miller (1976).</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah pengamatan akar kuadrat nontrivial (Bab 7.C) menjadi prosedur uji baku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pengkuadratan terlalu awal atau melewati r = 0 sehingga salah menilai saat a^d ≡ −1 (mod n).</p>
  </details>

  <details>
  <summary><h3>B. Melacak eksekusi Miller–Rabin pada bilangan Carmichael</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konkret bagaimana 561, 1.105, dan 1.729 tumbang di putaran pertama Miller–Rabin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pelacakan baris kuadrat Miller–Rabin secara manual pada bilangan Carmichael.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji n = 561 = 2^4·35 + 1 pada basis a = 2</li>
    <li>Uji n = 1.105 = 2^4·69 + 1 pada basis a = 2</li>
    <li>Uji n = 1.729 = 2^6·27 + 1 pada basis a = 2</li>
    <li>Mengapa faktor pangkat 2 pada n − 1 sangat membantu menangkap Carmichael</li>
    <li>Rujukan: Rabin (1980); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Miller–Rabin membongkar bilangan Carmichael dengan mendeteksi akar kuadrat nontrivial dari 1 sebelum mencapai eksponen n − 1 (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung a^d mod n. 2) Kuadratkan berturut-turut mod n. 3) Segera tandai saksi bila muncul angka 1 setelah nilai selain ±1, atau bila suku terakhir bukan 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) n = 1.105 (s = 4, d = 69), basis a = 2: 967 → 259 → 781 → 1 → 1. (2) n = 1.729 (s = 6, d = 27), basis a = 2: 645 → 1065 → 1 → 1 → 1 → 1 → 1 → akar nontrivial 1.065 membongkar 1.729! Latihan: Hitung gcd(1.065 − 1, 1.729) = 133 dan gcd(1.065 + 1, 1.729) = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian deterministik untuk n < 3,3×10^24 (milik cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi studi Carmichael Bab 5–6 dengan algoritma yang benar-benar mampu menyaringnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan langkah pengecekan suku x = 1: jika x berubah dari 67 ke 1, n bukan lolos melainkan terbukti komposit.</p>
  </details>

  <details>
  <summary><h3>C. Pseudoprime kuat terkecil: n = 2.047</h3></summary>
  <p><strong>Catatan:</strong> Membongkar spsp(2) terkecil, yakni 2.047 = 23 × 89, dan mengujinya pada basis a = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa 2.047 adalah spsp(2) namun bukan spsp(3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi: 2.046 = 2^1 × 1.023 (s = 1, d = 1.023)</li>
    <li>Basis a = 2: 2^1023 mod 2.047 = 1 → lolos sebagai spsp(2)</li>
    <li>Basis a = 3: 3^1023 mod 2.047 ≠ ±1 → gagal pada basis 3</li>
    <li>Empat spsp(2) terkecil: 2.047, 3.277, 4.033, 4.681</li>
    <li>Rujukan: Pomerance (1992); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pseudoprime kuat basis dua terkecil adalah 2.047 = 23 × 89 (bilangan Mersenne M₁₁), diikuti 3.277, 4.033, dan 4.681 (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urai 2.046 = 2 × 1.023. 2) Hitung 2^1023 mod 2.047 (= 1). 3) Hitung 3^1023 mod 2.047 dan verifikasi nilainya bukan 1 maupun 2.046.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 2.047 (s = 1, d = 1023): basis 2 memberi 1 → 1 (lolos!), sedangkan basis 3 memberi 1565 → 1013 (gagal!). Latihan: Cek n = 3.277 = 29 × 113 pada basis 2 (128 → 3276 → 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi keluarga tak hingga spsp(2) di luar catatan ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur standar untuk menguji keakuratan implementasi algoritma Miller–Rabin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap spsp(2) selalu gagal pada Fermat; justru semua spsp(2) pasti merupakan psp(2).</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan psp(2) biasa dengan spsp(2)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung bilangan yang menipu Fermat basis 2 dengan yang menipu Miller–Rabin basis 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan psp(2) biasa dari spsp(2) menggunakan satu pelacakan kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di bawah 2.000 ada beberapa psp(2) tetapi NOL spsp(2)</li>
    <li>spsp(2) pertama baru muncul di 2.047</li>
    <li>Tabel perbandingan pangkat pertama a^d mod n dan baris kuadratnya</li>
    <li>Pengamatan praktis: Miller–Rabin jauh lebih selektif pada basis yang sama</li>
    <li>Rujukan: Rosen (2011), Bab 6; Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan spsp(a) adalah subhimpunan sejati yang jauh lebih jarang dibandingkan psp(a) (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil elemen dari psp(2). 2) Jalankan uji kuat basis 2. 3) Catat suku akar kuadrat nontrivial yang menggugurkannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 341 (s=2, d=85) memberi baris 32 → 1 → 1. n = 645 (s=2, d=161) memberi baris 257 → 259 → 1. n = 1.387 (s=1, d=693) memberi baris 512 → 1. Baru pada 2.047 baris menjadi 1 → 1. Latihan: Cek apakah ada elemen psp(2) < 3.000 selain 2.047 yang masuk spsp(2) (semua: [2047]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas statistik asimtotik rasio |spsp(2)| / |psp(2)| di atas 10^12.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 3 dan Bab 7.D dengan verifikasi kuantitatif langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 341 adalah pseudoprime kuat karena 2^340 ≡ 1 (mod 341).</p>
  </details>

  <details>
  <summary><h3>E. Tidak adanya bilangan Carmichael kuat</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dan menguraikan inti teorema Rabin (1980) bahwa paling banyak 1/4 basis berbohong pada uji kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan batas Rabin 1/4 dan menjelaskan mengapa tidak ada komposit yang menipu seluruh basis Miller–Rabin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Rabin (1980): untuk setiap komposit ganjil n > 9, paling banyak φ(n)/4 basis di (Z/nZ)* adalah strong liar</li>
    <li>Berbeda dengan Fermat, tidak ada himpunan Carmichael kuat (setiap komposit pasti punya ≥ 3/4 saksi)</li>
    <li>Contoh ekstrem yang mendekati batas 1/4: bilangan p·(2p − 1) atau Carmichael 3 faktor</li>
    <li>Implikasi: k putaran acak independen menjamin peluang salah ≤ (1/4)^k</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Rabin (1980): Jika n > 1 adalah bilangan komposit ganjil, maka banyaknya strong liar S_L(n) memenuhi |S_L(n)| ≤ φ(n)/4 (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio ρ_S(n) = |S_L(n)| / φ(n) untuk n kecil. 2) Bandingkan dengan batas teoritis 0,25. 3) Gunakan batas 4^(−k) sebagai batas aman kasus terburuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 561 (φ = 320), |S_L(561)| = 10 (3,12% << 25%). Pada n = 1.729 (φ = 1296), |S_L(1.729)| = 162 (12,50%). Pada n = 2.047 (φ = 1936), |S_L(2.047)| = 242 (12,50%). Latihan: Hitung |S_L(1.105)|/φ(1.105) = 30/768 (3,91%).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap teorema penghitungan eksponen Monier–Rabin untuk semua n diserahkan sebagai bacaan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan peluang salah simpul pada Bab 9 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa tepat 25% basis selalu berbohong pada setiap komposit; pada kebanyakan bilangan, rasio aslinya jauh lebih kecil dari 25%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Peluang salah simpul pada uji berulang</h2></summary>
<p><strong>Catatan:</strong> Menerapkan hukum peluang dasar untuk menghitung risiko salah meloloskan komposit pada pengujian acak independen.</p>

  <details>
  <summary><h3>A. Peluang kesalahan satu putaran vs k putaran</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pengujian independen k basis acak sebagai deret percobaan Bernoulli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung batas atas peluang salah meloloskan komposit setelah k putaran independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu putaran Miller–Rabin: P(salah) ≤ 1/4</li>
    <li>k putaran independen dengan pengembalian: P(salah) ≤ (1/4)^k = 4^(−k)</li>
    <li>Uji satu arah: peluang salah menyimpulkan prima menjadi komposit = 0 (tidak ada false negative)</li>
    <li>Perhitungan contoh: k = 1, 5, 10, 20, 40 putaran</li>
    <li>Rujukan: Rabin (1980); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k pemilihan basis a₁, …, a_k secara acak seragam dan independen dari [2, n − 2], peluang semua basis gagal membongkar komposit n adalah P(E_k) ≤ 4^(−k) (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan target batas atas kesalahan ε (mis. 10^(−6)). 2) Selesaikan 4^(−k) ≤ ε → k ≥ −log₄(ε) = (1/2) log₂(1/ε). 3) Bulatkan ke atas ke bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 5: 4^(−5) = 1/1.024 ≈ 9,77×10^(−4). Untuk k = 10: 4^(−10) = 1/1.048.576 ≈ 9,54×10^(−7). Untuk k = 20: 4^(−20) ≈ 9,09×10^(−13). Latihan: Tentukan k minimum agar P(salah) ≤ 10^(−9) (jawab: k = 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan implementasi generator angka acak kriptografis (CSPRNG) di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas Rabin (Bab 8.E) dengan manajemen risiko praktis di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 4^(−k) sebagai peluang salah bahwa suatu bilangan yang lulus uji benar-benar komposit (kekeliruan inversi Bayes).</p>
  </details>

  <details>
  <summary><h3>B. Membedakan P(lolos | komposit) dan P(komposit | lolos)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kekeliruan laju dasar (base-rate fallacy) memakai Teorema Bayes sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang posterior bahwa kandidat acak yang lolos k uji benar-benar prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Miller–Rabin mengukur likelihood P(lolos | komposit) ≤ 4^(−k), bukan P(komposit | lolos)</li>
    <li>Peluang awal (prior) n prima di sekitar x kira-kira 1/ln(x) oleh Teorema Bilangan Prima</li>
    <li>Rumus Bayes: P(komposit | lolos) = [P(komposit)·p_err] / [P(prima) + P(komposit)·p_err]</li>
    <li>Mengapa untuk kandidat acak besar, laju dasar menggeser peluang posterior</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Rabin (1980)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Probabilitas posterior adalah P(komposit | lolos) berdasarkan laju dasar keprimaan di rentang pencarian x (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir prior p₁ ≈ 2/ln(x) untuk bilangan ganjil acak. 2) Gunakan p_err = 4^(−k). 3) Substitusi ke rumus Bayes.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan kandidat ganjil diambil di sekitar x = 10^10 (prior prima ≈ 2/ln(10^10) ≈ 0,087; komposit ≈ 0,913). Bila k = 5 (p_err = 1/1.024 ≈ 0,000977), maka P(komposit | lolos) = (0,913×0,000977)/(0,087 + 0,913×0,000977) ≈ 0,0101 (1,01%). Latihan: Ulangi untuk k = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis penuh estimasi rata-rata Damgård–Landrock–Pomerance dirujuk ke literatur lanjutan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir statistik yang sering terjadi pada penerapan uji probabilistik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan P(lolos | komposit) = 1/4 langsung dengan 'ada 25% peluang bilangan ini komposit'.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa pemilihan basis acak berbeda dengan basis tetap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan pemilihan basis tetap rawan terhadap kasus terburuk yang sengaja dirancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan basis acak dari basis tetap pada rentang tak terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk basis tetap (mis. 2, 3, 5), selalu ada musuh komposit yang menipu seluruh basis tersebut</li>
    <li>Contoh: Carmichael menipu semua basis tetap uji Fermat yang koprima</li>
    <li>Pada uji kuat, basis acak membuat tidak ada satu pun input tetap yang bisa mengalahkan algoritma dengan peluang > 1/4</li>
    <li>Kapan basis tetap boleh dipakai: hanya pada rentang n terbatas yang sudah terverifikasi tuntas</li>
    <li>Rujukan: Rabin (1980); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma acak (Monte Carlo) melindungi terhadap input terburuk (adversarial input) dengan menggeser ketidakpastian ke sumber keacakan internal (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika input berasal dari pihak luar yang tidak dipercaya, gunakan basis acak. 2) Jika rentang input sangat kecil dan sudah diketahui batasnya, daftar basis tetap terverifikasi dapat digunakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang penguji hanya selalu memakai basis 2 dan 3 pada Miller–Rabin, komposit 1.373.653 (= 829 × 1.657) selalu lolos 100% setiap kali diuji. Dengan basis acak, peluang 1.373.653 lolos jatuh di bawah 1/4 per putaran. Latihan: Jelaskan perbedaan risiko pada pengujian data acak vs data adversarial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar lengkap batas Jaeschke/Sorenson–Webster di luar contoh klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan pemilihan basis Bab 2.E dan Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 10 basis prima tetap pertama punya jaminan kesalahan 4^(−10) untuk semua input besar yang dirancang khusus.</p>
  </details>

  <details>
  <summary><h3>D. Independensi putaran dan uji tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan praktis memilih basis acak dengan vs tanpa pengembalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami alasan pengujian tanpa pengembalian sedikit menurunkan peluang salah pada n kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengulang basis yang sama tidak menambah informasi sama sekali</li>
    <li>Dengan pengembalian: P(salah) = (|S_L|/φ(n))^k</li>
    <li>Tanpa pengembalian: peluang menurun karena setiap pembohong yang terambil mengurangi ruang sampel</li>
    <li>Untuk n besar, perbedaan keduanya hampir nol karena n ≫ k</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sampling tanpa pengembalian (without replacement) memilih k basis berbeda dari [2, n − 2] sehingga menghindari pengujian ganda basis identik (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk k putaran tanpa pengembalian pada ruang M = n − 3 basis dan L pembohong: P(salah) = [L/M] · [(L−1)/(M−1)] · … · [(L−k+1)/(M−k+1)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang M = 12 dengan L = 2 pembohong, peluang salah 2 putaran dengan pengembalian adalah (2/12)² = 1/36 ≈ 2,78%, sedangkan tanpa pengembalian adalah (2/12)(1/11) = 1/66 ≈ 1,52%. Latihan: Bandingkan untuk k = 3 bila L = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi caching basis pada pustaka komputasi besar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas asumsi independensi rumus (1/4)^k di Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus (1/4)^k bila ternyata generator acak mengeluarkan basis kembar (atau b dan b²).</p>
  </details>

  <details>
  <summary><h3>E. Merancang jumlah putaran sesuai kebutuhan aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Memberi panduan praktis memilih k berdasarkan toleransi kesalahan dari tugas kuliah hingga pengujian massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jumlah putaran k yang rasional untuk skenario uji tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tugas manual/demonstrasi kelas: k = 2–3 basis</li>
    <li>Pemfilteran dataset umum 10^6–10^9: k = 5–10 putaran acak</li>
    <li>Standar keamanan tinggi: k = 40–64 putaran (batas 2^(−80) hingga 2^(−128))</li>
    <li>Trade-off antara waktu komputasi linier terhadap k dan penurunan risiko eksponensial</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Rabin (1980)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan jumlah putaran k merupakan keseimbangan antara biaya waktu O(k) dan jaminan ketelitian ε = 4^(−k) (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan ambang ε yang diterima. 2) Hitung k = ⌈−log₄(ε)⌉. 3) Tambahkan saringan faktor prima kecil di depan untuk memangkas waktu rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menargetkan ε ≤ 2^(−80), selesaikan 4^(−k) = 2^(−2k) ≤ 2^(−80) → k = 40 putaran. Untuk ε ≤ 10^(−12), dibutuhkan k = ⌈12 / log₁₀(4)⌉ = ⌈19,93⌉ = 20 putaran. Latihan: Tentukan k untuk ε ≤ 10^(−18) (jawab: k = 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberi resep implementasi kriptografi produksi penuh (milik Aljabar Buku 35 &amp; Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis peluang Bab 9 dan menyiapkan perbandingan langsung di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah k dari 10 ke 1.000 tanpa memahami bahwa biaya membengkak 100× padahal risiko 10^(−6) sudah sangat memadai untuk aplikasi non-kriptografi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Membandingkan beberapa uji</h2></summary>
<p><strong>Catatan:</strong> Membandingkan pembagian percobaan, Fermat, Euler–Jacobi, dan Miller–Rabin pada metrik yang sama.</p>

  <details>
  <summary><h3>A. Pembagian percobaan vs uji modular</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan dan kepastian antara trial division dan saringan berbasis pangkat modular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapan uji modular mulai mengalahkan pembagian percobaan secara drastis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian percobaan: deterministik 100%, kompleksitas O(√n)</li>
    <li>Uji Fermat / Miller–Rabin: probabilistik, kompleksitas O(k · log³ n)</li>
    <li>Titik potong praktis: untuk n sekitar 10^6–10^7, trial division masih cepat; di atas 10^12, uji modular wajib</li>
    <li>Strategi hibrida terbaik: buang kelipatan prima kecil dulu, baru uji Miller–Rabin</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian percobaan menguji semua pembagi prima ≤ √n; uji modular mengevaluasi kongruensi eksponensial dalam waktu polinomial terhadap panjang bit log₂(n) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah digit d = ⌊log₁₀(n)⌋ + 1. 2) Taksir jumlah langkah trial division ≈ 10^(d/2)/ln(10^(d/2)). 3) Bandingkan dengan ≈ d·log²(d) langkah pangkat modular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n ≈ 10^6, √n = 1.000 (168 prima, masih instan). Untuk n ≈ 10^16, √n = 10^8 (≈ 5,7 juta prima, lambat), sedangkan 10 putaran Miller–Rabin hanya butuh ~540 perkalian modular (instan). Latihan: Bandingkan jumlah langkah untuk n = 10^10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma sieve of Eratosthenes untuk membangkitkan daftar prima (milik Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan seluruh isi buku dalam konteks efisiensi praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan trial division hingga √n pada bilangan 20 digit sebelum mencoba uji Fermat.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan ketajaman: Fermat vs Euler vs Miller–Rabin</h3></summary>
  <p><strong>Catatan:</strong> Menguji tiga metode pada himpunan bilangan jebakan yang sama (341, 561, 645, 1.105, 1.729, 2.047).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan mana saja bilangan yang lolos atau gugur pada masing-masing uji di basis a = 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pada basis a = 2 untuk keenam komposit klasik</li>
    <li>Fermat meloloskan keenamnya (6/6 lolos salah)</li>
    <li>Euler–Jacobi memeriksa a^((n−1)/2) ≡ (a/n) (mod n)</li>
    <li>Miller–Rabin menangkap 5 dari 6 komposit; hanya 2.047 yang lolos</li>
    <li>Rujukan: Rabin (1980); Solovay &amp; Strassen (1977)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketajaman uji diukur dari kemampuan menggagalkan bilangan komposit pada basis dan jumlah putaran yang sama (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks 6 bilangan × 3 uji (basis a = 2), isi 'LOLOS' (gagal mendeteksi) atau 'TANGKAP' (berhasil membuktikan komposit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada basis a = 2: n=341 [F:LOLOS, E:TANGKAP, MR:TANGKAP]; n=561 [F:LOLOS, E:LOLOS, MR:TANGKAP]; n=645 [F:LOLOS, E:TANGKAP, MR:TANGKAP]; n=1.105 [F:LOLOS, E:LOLOS, MR:TANGKAP]; n=1.729 [F:LOLOS, E:LOLOS, MR:TANGKAP]; n=2.047 [F:LOLOS, E:LOLOS, MR:LOLOS]. Latihan: Lengkapi baris untuk n = 1.387 basis 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tabel statistik di atas 10^6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman pembuktian praktis atas hierarki Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap n = 561 dan n = 1.729 otomatis tertangkap oleh uji Euler basis 2 — keduanya justru lolos Euler basis 2!</p>
  </details>

  <details>
  <summary><h3>C. Uji multi-basis Fermat vs satu putaran Miller–Rabin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efektivitas beberapa basis uji Fermat terhadap 1 putaran Miller–Rabin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa 1 putaran Miller–Rabin sering lebih unggul daripada banyak putaran Fermat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima basis Fermat (2, 3, 5, 7, 11) membutuhkan 5 pangkat modular penuh</li>
    <li>Pada bilangan Carmichael (mis. 6.601 = 7×23×41), basis 2, 3, 5, dan 11 semuanya koprima sehingga gagal menangkapnya</li>
    <li>Bandingkan kekuatan saringan Miller–Rabin basis 2 terhadap Carmichael tersebut</li>
    <li>Rasio usaha vs keamanan sangat memihak Miller–Rabin</li>
    <li>Rujukan: Rabin (1980); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji Fermat multi-basis tetap gagal pada bilangan Carmichael yang tidak habis dibagi basis yang dipilih, berbeda dari Miller–Rabin yang kebal terhadapnya (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih kandidat Carmichael n = 6.601. 2) Cek gcd(a, 6.601) untuk a ∈ {2, 3, 5, 11}. 3) Bandingkan biaya 4 uji Fermat terhadap 1 uji Miller–Rabin basis 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 6.601 = 7 × 23 × 41, basis 2, 3, 5, dan 11 semuanya koprima sehingga keempat uji Fermat meloloskannya. Sementara Miller–Rabin basis 2: status spsp(2) = False, sehingga langsung tertangkap! Latihan: Periksa n = 8.911 = 7 × 19 × 67 (spsp(2) = False).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi vektorisasi uji multi-basis pada perangkat keras modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan pengambilan keputusan saat memilih metode pengujian pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 4 putaran Fermat selalu lebih aman daripada 1 putaran Miller–Rabin hanya karena jumlah putarannya lebih banyak.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria memilih strategi uji berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja (pipeline) saringan bertingkat agar cepat untuk komposit dan teliti untuk calon prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alur pengujian bertingkat 3 lapis untuk menyaring sekumpulan bilangan acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapis 1: Saringan pembagian prima kecil (2, 3, 5, 7, 11, 13, …, 97)</li>
    <li>Lapis 2: Uji Miller–Rabin basis 2 (menghilangkan hampir seluruh komposit tersisa)</li>
    <li>Lapis 3: Uji Miller–Rabin lanjutan k putaran acak (atau deterministik sesuai rentang)</li>
    <li>Penghematan waktu rata-rata: > 75% bilangan acak gugur di Lapis 1</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipeline pengujian prima memadukan saringan murah di depan untuk menolak komposit umum dengan uji kuat di belakang untuk kandidat tangguh (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek pembagian dengan prima ≤ 100. 2) Jalankan Miller–Rabin basis 2. 3) Bila lolos, jalankan k − 1 putaran tambahan dengan basis acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000 bilangan bulat acak, sekitar 500 gugur oleh 2, 167 lagi oleh 3, 67 lagi oleh 5 — sekitar 73% tersaring sebelum menyentuh satu pun pangkat modular! Latihan: Hitung persentase komposit tersaring oleh prima {2, 3, 5, 7} (1 − (1/2)(2/3)(4/5)(6/7) = 77,1%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi sieve tersegmentasi untuk membangkitkan rentang prima besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cetakan biru bagi kajian kasus pengujian batch 12 bilangan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan 40 putaran Miller–Rabin pada bilangan genap atau kelipatan 3.</p>
  </details>

  <details>
  <summary><h3>E. Kapan hasil uji boleh disebut 'prima terbuktikan'</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas semantik antara 'kemungkinan prima' (probable prime) dan 'prima terbuktikan' (provable prime).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaporkan hasil uji secara jujur dan ilmiah sesuai standar matematika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Istilah baku: 'komposit' (pasti), 'mungkin prima basis a' (probable prime), 'prima terbuktikan'</li>
    <li>Sertifikat komposit (saksi Fermat/Miller–Rabin) mudah diverifikasi secara langsung</li>
    <li>Sertifikat keprimaan memerlukan uji deterministik (trial division hingga √n, Pratt, ECPP, AKS)</li>
    <li>Standar pelaporan: selalu sebut nama uji, basis yang dipakai, atau jumlah putaran k</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3–4; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan mungkin prima (probable prime, PRP) adalah bilangan yang lolos uji probabilistik; status prima terbuktikan hanya sah bila dilengkapi bukti deterministik (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Laporkan 'komposit' jika gagal salah satu uji atau gcd > 1. 2) Jika lolos k putaran Miller–Rabin, laporkan 'mungkin prima (lolos k putaran Miller–Rabin, P(salah) ≤ 4^(−k))'. 3) Gunakan klaim 'prima' hanya jika didukung bukti deterministik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menulis 'n = 1.000.003 lolos 10 putaran Miller–Rabin (kemungkinan salah ≤ 4^(−10) ≈ 9,54×10^(−7))' akurat secara akademik; menulis 'n = 1.000.003 terbukti prima oleh Fermat basis 2' tidak sah. Latihan: Perbaiki 3 kalimat laporan uji prima yang melebih-lebihkan kepastian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan konstruksi sertifikat Pratt maupun ECPP (milik cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian perbandingan uji dan membuka daftar tabel referensi serta kelemahan di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kata 'mungkin' dalam pelaporan hasil uji probabilistik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel uji dan kelemahan</h2></summary>
<p><strong>Catatan:</strong> Menyajikan katalog referensi ringkas mengenai sifat uji, bilangan jebakan klasik, dan titik kegagalan tiap metode.</p>

  <details>
  <summary><h3>A. Tabel ringkas sifat empat metode uji keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat input, rumus uji, batas salah, dan kelemahan utama dalam satu tabel referensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan mengecek kembali spesifikasi setiap metode uji tanpa mencampur rumus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: Pembagian percobaan (pasti, O(√n))</li>
    <li>Baris 2: Uji Fermat (gagal pada Carmichael, O(k log³ n))</li>
    <li>Baris 3: Uji Euler–Jacobi / Solovay–Strassen (batas 1/2, O(k log³ n))</li>
    <li>Baris 4: Uji Miller–Rabin (batas 1/4, O(k log³ n))</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks spesifikasi memetakan keempat uji berdasarkan kepastian, penanganan bilangan Carmichael, kompleksitas per putaran, dan kebutuhan pra-syarat (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan empat kolom baku: Uji | Kondisi Lolos | Batas Pembohong | Kelemahan Utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembagian percobaan unggul untuk n ≤ 10^6 tetapi terlalu lambat untuk n > 10^12; Fermat paling sederhana tetapi buta terhadap Carmichael; Miller–Rabin menjadi standar baku probabilistik. Latihan: Tentukan uji yang gagal paling cepat saat menerima input n = 561 dan n = 2.047.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan uji akselerasi polinomial AKS ke dalam tabel inti (dicatat sebagai rujukan luar).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lembar contekan teknis sebelum mengerjakan latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus eksponen Fermat (n − 1), Euler ((n − 1)/2), dan Miller–Rabin (d ganjil).</p>
  </details>

  <details>
  <summary><h3>B. Katalog pseudoprime penting di bawah 10.000</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar kurasi bilangan jebakan klasik lengkap dengan faktorisasi dan uji penggugurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memiliki katalog contoh terverifikasi untuk uji coba skrip maupun latihan mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fermat basis 2 saja: 341, 645, 1.387, 1.905</li>
    <li>Fermat basis 3 saja: 91, 121, 286, 671, 703</li>
    <li>Carmichael: 561, 1.105, 1.729, 2.465, 2.821, 6.601, 8.911</li>
    <li>Strong pseudoprime basis 2: 2.047, 3.277, 4.033, 4.681</li>
    <li>Rujukan: Pomerance (1992); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Katalog jebakan klasik menghimpun komposit yang wajib dipakai untuk menguji apakah suatu implementasi algoritma benar-benar bekerja (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap entri, cantumkan 4 kolom: n | Faktorisasi | Kategori Jebakan | Basis Penggugur Terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 341 = 11×31 | psp(2) | Fermat basis 3 (r=56); 561 = 3×11×17 | Carmichael | MR basis 2 (akar 67); 2.047 = 23×89 | spsp(2) | MR basis 3 (r=1565). Latihan: Tambahkan baris lengkap untuk 3.277 = 29×113.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar ratusan entri di atas 10.000 agar tetap ringkas dan dapat diverifikasi tangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber data soal untuk Bab 13, 14, dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menggolongkan 2.047 sebagai bilangan Carmichael; 2.047 hanya punya dua faktor prima (23 × 89).</p>
  </details>

  <details>
  <summary><h3>C. Kelemahan khusus pada bilangan komposit kecil</h3></summary>
  <p><strong>Catatan:</strong> Membahas anomali kasus batas seperti n ≤ 4, bilangan genap, dan n = 9 dalam algoritma pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis penjaga kasus batas (edge-case guard) yang benar sebelum menjalankan loop pengujian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>n < 2 bukan prima maupun komposit</li>
    <li>n = 2 dan n = 3 adalah prima (tidak ada rentang [2, n − 2] yang valid)</li>
    <li>n genap > 2 langsung komposit</li>
    <li>n = 9 adalah komposit ganjil terkecil (λ(9) = 6, bukan Carmichael; uji a ∈ [2, 7])</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus batas uji modular adalah nilai n ≤ 4 atau n genap di mana interval basis nontrivial [2, n − 2] menjadi kosong atau rumus (n − 1)/2 tidak relevan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika n < 2: tolak (bukan prima). 2) Jika n ∈ {2, 3}: terima (prima). 3) Jika n genap: tolak (komposit). 4) Baru jalankan uji modular pada basis [2, n − 2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanpa guard n ∈ {2, 3}, fungsi random(2, n − 2) akan menghasilkan error pada n = 2 (rentang [2, 0]) dan n = 3 (rentang [2, 1]). Pada n = 9, basis a = 2 langsung menggagalkannya (2^8 mod 9 = 4 ≠ 1). Latihan: Telusuri perilaku guard untuk input n = 0, 1, 2, 3, 4, 5, 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas masalah overflow bilangan bulat 64-bit pada perkalian (a·b) mod n (dibahas di Bab 17.D).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bug pemrograman klasik saat mengimplementasikan algoritma Bab 8 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji Fermat basis 2 pada n = 2 dan menyimpulkan 2 komposit karena 2^1 mod 2 = 0 ≠ 1.</p>
  </details>

  <details>
  <summary><h3>D. Kelemahan pada bilangan sangat besar dan biaya pangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kapan biaya eksponensiasi dan pengelolaan aritmetika presisi ganda menjadi kendala utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali faktor pembatas praktis ketika n melampaui kapasitas integer mesin standar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dua bilangan k-bit tanpa FFT memakan waktu O(k²)</li>
    <li>Eksponensiasi modular membutuhkan O(k) perkalian sehingga total O(k³)</li>
    <li>Peluang overflow ketika menghitung (x * x) sebelum diambil mod n</li>
    <li>Pentingnya reduksi modulo pada setiap langkah antara</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3 &amp; 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompleksitas bit adalah jumlah operasi dasar pada digit biner sebagai fungsi panjang input b = ⌈log₂(n)⌉ (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan perkalian bertahap dengan modulo langsung di setiap langkah, serta batasi nilai intermediate agar tidak melampaui batas tipe data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 10^9 + 7 (≈ 30 bit), kuadrat (n − 1)² ≈ 10^18 muat dalam integer 64-bit bertanda (maks ≈ 9,2×10^18), tetapi untuk n = 10^10 (≈ 34 bit), (n − 1)² ≈ 10^20 langsung overflow! Latihan: Tentukan ukuran bit maksimum n agar (n − 1)² aman pada integer 64-bit tak bertanda (n < 4,29×10^9).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perkalian Montgomery atau algoritma Karatsuba/FFT (milik cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki teknis pangkat modular cepat di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung a^(n−1) penuh sebagai bilangan raksasa baru mengambil modulo n di akhir.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi hasil pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 6 butir pemeriksaan cepat sebelum mempercayai hasil uji keprimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit hasil pengujian sendiri secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Pastikan kasus batas n ≤ 3 dan n genap sudah tertangani</li>
    <li>2) Pastikan gcd(a, n) = 1 dan 2 ≤ a ≤ n − 2</li>
    <li>3) Pastikan eksponen benar (n − 1 untuk Fermat; d ganjil untuk Miller–Rabin)</li>
    <li>4) Pastikan tidak ada overflow pada perkalian antara</li>
    <li>5) Pastikan tidak ada basis duplikat atau kuadrat sempurna (mis. 2 dan 4)</li>
    <li>6) Laporkan status secara akurat ('komposit' vs 'mungkin prima')</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi pengujian adalah pemeriksaan independen terhadap prasyarat, aritmetika modular, dan terminologi kesimpulan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang keenam butir secara berurutan setiap kali menyelesaikan satu soal uji keprimaan manual maupun skrip.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang siswa melaporkan 'n = 15 prima karena 4^14 mod 15 = 1', butir 5 langsung menangkap kesalahan (basis 4 = 2² tidak sekuat basis 2) dan butir 6 melarang klaim 'prima'. Latihan: Audit satu catatan uji n = 341 yang memakai basis 2 dan 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit kriptografis FIPS 186-4 penuh (di luar cakupan pengantar).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 dengan katalog kesalahan umum yang dibedah di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati verifikasi gcd(a, n) = 1 ketika menguji bilangan kelipatan 3 atau 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum uji prima</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi dan memperbaiki kekeliruan logika, hitungan, serta interpretasi yang paling sering terjadi.</p>

  <details>
  <summary><h3>A. Salah arah implikasi (membalik konvers FLT)</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kekeliruan paling umum: menganggap implikasi 'prima ⇒ lolos Fermat' berlaku dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pernyataan implikasi, konvers, dan kontraposisi pada Teorema Kecil Fermat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi benar: n prima ⇒ a^(n−1) ≡ 1 (mod n)</li>
    <li>Kontraposisi benar: a^(n−1) ≢ 1 (mod n) ⇒ n komposit</li>
    <li>Konvers SALAH: a^(n−1) ≡ 1 (mod n) ⇒ n prima (disangkal 341, 561, dll.)</li>
    <li>Invers SALAH: n komposit ⇒ a^(n−1) ≢ 1 (mod n)</li>
    <li>Rujukan: Burton (2010), Bab 5; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan konvers (affirming the consequent) terjadi ketika syarat perlu dianggap sebagai syarat cukup (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah klaim ke bentuk 'jika P maka Q'. 2) Bila sedang memakai 'Q benar maka P benar', hentikan dan cari contoh penyangkal (seperti 341 atau 561).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan '2^340 mod 341 = 1 maka 341 prima' adalah affirming the consequent. Kalimat yang sah: '3^340 mod 341 = 56 ≠ 1 maka 341 komposit'. Latihan: Tandai mana yang sah/tidak sah dari 4 pernyataan logika Fermat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aturan logika proposisional secara umum (milik cabang Logika Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan fondasi Bab 1.A dan Bab 1.C melalui analisis kesalahan langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan frasa 'gagal menjadi saksi' seolah setara dengan 'terbukti prima'.</p>
  </details>

  <details>
  <summary><h3>B. Melupakan syarat gcd(a, n) = 1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kekacauan kesimpulan ketika basis yang dipakai memiliki faktor persekutuan dengan n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki perhitungan uji yang terlanjur memakai basis tidak koprima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada a^(n−1) ≡ 1 (mod n), syarat gcd(a, n) = 1 mutlak diperlukan</li>
    <li>Bahkan untuk n prima p, jika a = p maka p^(p−1) ≡ 0 (mod p) — bukan 1</li>
    <li>Untuk n komposit, gcd(a, n) > 1 justru hadiah gratis: langsung memberi faktor nontrivial</li>
    <li>Perbedaan dengan bentuk a^n ≡ a (mod n) yang tetap berlaku meski gcd(a, n) > 1</li>
    <li>Rujukan: Rosen (2011), Bab 6; Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi koprima gcd(a, n) = 1 menjamin keberadaan invers perkalian dari a modulo n sehingga pembatalan a dari a^n ≡ a menjadi a^(n−1) ≡ 1 sah (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung pangkat, cek g = gcd(a, n). Jika g = n, basis ≡ 0 (mod n) tidak sah; jika 1 < g < n, n langsung komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji n = 7 (prima) dengan basis a = 7 memberi 7^6 mod 7 = 0 ≠ 1 — salah besar jika disimpulkan 7 komposit. Menguji n = 561 dengan a = 3 memberi 3^560 mod 561 = 375 karena gcd(3, 561) = 3. Latihan: Periksa a = 11 pada n = 11 dan n = 341.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang algoritma Euclidean diperpanjang (milik Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan Bab 2.A dengan pencegahan error pada tabel uji Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan bentuk a^(n−1) ≡ 1 dengan a^n ≡ a saat basis membagi n.</p>
  </details>

  <details>
  <summary><h3>C. Mengira Carmichael hanya kebetulan pada basis 2</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah paham tentang perbedaan pseudoprime biasa dengan bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa mengganti basis 2 ke basis 3, 5, 7, atau 101 tetap gagal pada 561 (selama koprima).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pseudoprime biasa (341, 645, 1.387) mudah gugur di basis lain</li>
    <li>Bilangan Carmichael (561, 1.105, 1.729) lolos di SEMUA basis yang koprima</li>
    <li>Faktor 3, 11, 17 adalah satu-satunya celah Fermat bagi 561</li>
    <li>Solusi sejati: beralih ke Miller–Rabin, bukan sekadar memperbanyak basis Fermat</li>
    <li>Rujukan: Carmichael (1910); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahpahaman skala Carmichael terjadi bila seseorang mengira menambah jumlah basis Fermat mampu menghilangkan semua penipu komposit (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah n memenuhi Kriteria Korselt. 2) Bila ya, catat bahwa tidak ada basis koprima yang bisa menjadi saksi Fermat bagi n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 1.729 = 7 × 13 × 19, uji Fermat basis 2, 3, 5, 11, 17, 23, 29, 31 semuanya menghasilkan 1! Satu-satunya cara Fermat menggagalkannya adalah mengenai kelipatan 7, 13, atau 19. Latihan: Hitung peluang memilih basis acak yang tidak koprima dengan 1.729: (1.728 − 1296)/1.728 = 25,00%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode analitik pencarian Carmichael berfaktor besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5–6 kembali dengan alasan memilih Miller–Rabin di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan '561 tertangkap Fermat jika kita menguji cukup banyak basis acak' tanpa menyadari peluangnya sangat kecil untuk Carmichael raksasa.</p>
  </details>

  <details>
  <summary><h3>D. Salah menangani langkah 'keluar dari 1' di Miller–Rabin</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki bug implementasi paling berbahaya pada algoritma Miller–Rabin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa menemukan x = 1 sesudah x² mod n dari nilai x ≠ ±1 berarti komposit, bukan lolos.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika x_0 = a^d mod n ≡ 1, maka n LOLOS</li>
    <li>Jika x_{j} = x_{j−1}² mod n ≡ 1 dengan x_{j−1} ∉ {1, n − 1}, maka n PASTI KOMPOSIT</li>
    <li>Bug umum: menulis 'if x == 1: return probable_prime' di dalam loop pengkuadratan</li>
    <li>Akibat bug: Miller–Rabin berubah menjadi uji Fermat biasa dan ikut tertipu 561</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi penghentian dini (early exit) di dalam loop pengkuadratan Miller–Rabin hanya boleh menerima x = n − 1; kemunculan x = 1 di dalam loop adalah bukti komposit (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di dalam loop r = 1 … s − 1: 1) x ← x² mod n. 2) Jika x == n − 1: kembalikan LOLOS. 3) Jika x == 1: kembalikan KOMPOSIT (akar kuadrat nontrivial ditemukan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 561 (s = 4, d = 35, basis a = 2), x₀ = 263, x₁ = 166, x₂ = 67, x₃ = 1. Jika kode keliru mengembalikan LOLOS saat x₃ == 1, maka 561 lolos! Kode yang benar melihat x₂ = 67 ≠ 560 sehingga mengembalikan KOMPOSIT. Latihan: Perbaiki 3 baris pseudocode Miller–Rabin yang mengandung bug ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian unit otomatis dalam bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari jebakan implementasi algoritma Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pemeriksaan 'x == 1' sebelum loop dengan pemeriksaan 'x == 1' di dalam loop.</p>
  </details>

  <details>
  <summary><h3>E. Salah tafsir probabilitas dan kesalahan pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki dua kesalahan pelaporan: mengklaim kepastian 100% dan keliru menghitung 4^(−k) vs 2^(−k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kesalahan dengan basis pangkat yang benar dan merumuskan kesimpulan tanpa klaim berlebih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah basis pangkat: Miller–Rabin memakai (1/4)^k = 2^(−2k), bukan (1/2)^k</li>
    <li>Salah arah Bayes: P(lolos | komposit) bukan P(komposit | lolos)</li>
    <li>Salah hitung aritmetika manual pada pangkat besar (lupa reduksi mod n)</li>
    <li>Menyajikan klaim 'hampir pasti' dengan angka batas eksplisit</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian pelaporan menuntut kesesuaian antara algoritma uji, eksponen batas salah, dan interpretasi bersyarat peluangnya (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek uji: Fermat non-Carmichael/Euler → 2^(−k); Miller–Rabin → 4^(−k) = 2^(−2k). 2) Tulis nilai batas eksplisit (mis. ≤ 9,54×10^(−7) untuk k = 10 MR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seseorang menghitung k = 10 putaran Miller–Rabin sebagai 'peluang salah 1/1.024' (seharusnya 1/1.048.576 ≈ 9,54×10^(−7)). Selisihnya faktor 1.024! Latihan: Hitung selisih rasio antara (1/2)^20 dan (1/4)^20.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi kesalahan spesifik bagi generator bilangan prima kriptografis RSA.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian teori dan analisis kesalahan (Bab 1–12) sebelum masuk ke blok latihan intensif (Bab 13–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'peluang salah = 0,0000' hanya karena hasil desimal terpotong di empat angka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pseudoprime</h2></summary>
<p><strong>Catatan:</strong> Seri latihan bertahap untuk menguasai verifikasi, konstruksi, dan pengklasifikasian pseudoprime Fermat.</p>

  <details>
  <summary><h3>A. Latihan memverifikasi psp(2) secara manual</h3></summary>
  <p><strong>Catatan:</strong> Latihan terpecahkan memverifikasi apakah n = 341, 645, dan 1.387 benar-benar psp(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pangkat modular 2^(n−1) mod n memakai dekomposisi faktor prima dan CRT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan faktorisasi dan orde perkalian untuk menghindari perhitungan 2^1386 langsung</li>
    <li>Latihan 1: verifikasi 2^340 ≡ 1 (mod 341)</li>
    <li>Latihan 2: verifikasi 2^644 ≡ 1 (mod 645)</li>
    <li>Latihan 3: verifikasi 2^1386 ≡ 1 (mod 1.387)</li>
    <li>Rujukan: Rosen (2011), Bab 6; Burton (2010), Bab 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi modular lewat CRT memeriksa a^(n−1) ≡ 1 (mod p) pada setiap faktor prima p | n secara terpisah lalu menggabungkannya (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan n. 2) Cari ord_p(2) bagi tiap faktor prima p. 3) Cek apakah ord_p(2) membagi n − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: n = 645 = 3 × 5 × 43. ord₃(2) = 2 | 644; ord₅(2) = 4 | 644; ord₄₃(2) = 14 | 644 (sebab 2^7 = 128 = 3×43 − 1 ≡ −1 mod 43, sehingga 2^14 ≡ 1 mod 43). Jadi 2^644 ≡ 1 (mod 645). Latihan mandiri: Kerjakan langkah yang sama untuk n = 1.387 = 19 × 73.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas soal pangkat modular dengan faktor berulang p² (lihat subbab B untuk 121).</p>
  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan rumus orde Bab 1.D dan daftar Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 2^7 ≡ 1 (mod 43) padahal 128 ≡ −1 (mod 43), sehingga salah memperoleh ord₄₃(2) = 7.</p>
  </details>

  <details>
  <summary><h3>B. Latihan pseudoprime berfaktor kuadrat (121 basis 3)</h3></summary>
  <p><strong>Catatan:</strong> Menguji kasus menarik bahwa pseudoprime basis tunggal (non-Carmichael) bisa memiliki faktor kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan 121 = 11² adalah psp(3) sekaligus membuktikan bukan Carmichael.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 3^5 = 243 = 2×121 + 1 ≡ 1 (mod 121)</li>
    <li>Karena 120 = 24 × 5, maka 3^120 = (3^5)^24 ≡ 1 (mod 121)</li>
    <li>Kontras dengan Carmichael: 121 gagal karena tidak bebas kuadrat (Kriteria Korselt)</li>
    <li>Tunjukkan saksi basis 2: 2^120 mod 121 = 56 ≠ 1</li>
    <li>Rujukan: Rosen (2011), Bab 6; Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pseudoprime Fermat tidak wajib bebas kuadrat; bilangan berbentuk p² yang lolos basis a berkaitan dengan prima Wieferich basis a (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ord_{p²}(a). 2) Jika membagi p² − 1, maka p² ∈ psp(a). 3) Pastikan apakah p² lolos basis lain untuk membedakannya dari Carmichael.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Pada n = 121 = 11², 3^5 = 243 ≡ 1 (mod 121). Karena 5 | 120, maka 3^120 ≡ 1 (mod 121), jadi 121 ∈ psp(3). Namun 2^120 mod 121 = 56 ≠ 1. Latihan mandiri: Verifikasi bahwa n = 121 juga gagal di basis 5 (5^120 mod 121 = 78).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam tentang bilangan prima Wieferich (2^(p−1) ≡ 1 mod p²) berada di luar cakupan inti buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam antara psp(a) tunggal (boleh punya p²) dan bilangan Carmichael (wajib bebas kuadrat, Bab 6.B).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pseudoprime harus bebas kuadrat hanya karena bilangan Carmichael wajib bebas kuadrat.</p>
  </details>

  <details>
  <summary><h3>C. Latihan mencari saksi bagi pseudoprime</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilihan basis yang membongkar komposit yang lolos basis 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan saksi Fermat dan saksi Miller–Rabin terkecil bagi beberapa psp(2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saksi Fermat bagi 341: a = 3 (3^340 mod 341 = 56)</li>
    <li>Saksi Fermat bagi 645: a = 7 (koprima terkecil)</li>
    <li>Saksi Fermat bagi 1.387: a = 3</li>
    <li>Saksi Miller–Rabin bagi 2.047: a = 3</li>
    <li>Rujukan: Pomerance (1992); Rabin (1980)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saksi terkecil adalah basis bulat a ≥ 2 terkecil dengan gcd(a, n) = 1 yang gagal memenuhi kondisi uji (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari a = 2. 2) Naikkan a = 3, 5, … dengan melewati basis kelipatan faktor n (atau catat sebagai faktor langsung). 3) Berhenti pada saksi pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Untuk n = 645 = 3×5×43: a = 2 lolos (r=1), a = 3 memberi gcd = 3, a = 4 = 2² lolos (r=1), a = 5 memberi gcd = 5, a = 7 memberi 7^644 mod 645 = 436 ≠ 1. Jadi saksi koprima terkecilnya a = 7. Latihan mandiri: Cari saksi Fermat koprima terkecil bagi n = 1.905 = 3×5×127.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung saksi terkecil untuk bilangan > 10^9.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.B, Bab 2.D, dan Bab 4.A lewat praktik langsung.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba basis a = 4 untuk mencari saksi bagi psp(2), padahal 4 = 2² pasti ikut lolos.</p>
  </details>

  <details>
  <summary><h3>D. Latihan membangun psp(2) baru dengan Malo dan Cipolla</h3></summary>
  <p><strong>Catatan:</strong> Latihan konstruksi parametrik untuk menghasilkan pseudoprime baru yang lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus Malo dan Cipolla pada parameter kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Malo: n = 2^341 − 1 (komposit &amp; psp(2))</li>
    <li>Rumus Cipolla basis 2, p = 7: [(2^7 − 1)/1] · [(2^7 + 1)/3]</li>
    <li>Rumus Cipolla basis 3, p = 5: [(3^5 − 1)/2] · [(3^5 + 1)/4]</li>
    <li>Verifikasi bahwa kedua faktor > 1 dan ganjil</li>
    <li>Rujukan: Pomerance (1992); Hardy &amp; Wright (2008), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi parametrik menghasilkan komposit terjamin yang lolos uji Fermat tanpa pencarian coba-coba (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih prima ganjil p ∤ a(a² − 1). 2) Hitung u = (a^p − 1)/(a − 1) dan v = (a^p + 1)/(a + 1). 3) Kalikan n = u·v dan verifikasi 2p | (n − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Untuk a = 2, p = 7: u = 127 dan v = 129/3 = 43, sehingga n = 127 × 43 = 5461. Cek: 2^7 = 128 ≡ 1 (mod 127) dan 2^7 ≡ −1 (mod 43) → 2^14 ≡ 1 (mod 43). Karena 14 | 5.460 (390×14), maka 5.461 ∈ psp(2). Latihan mandiri: Verifikasi penuh hasil Cipolla a = 3, p = 5 (n = 7381).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi pseudoprime tiga faktor secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung teorema Bab 3.C dan Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira v = (2^7 + 1)/3 = 43 selalu harus bilangan prima (padahal cukup ganjil > 1 agar produk n komposit).</p>
  </details>

  <details>
  <summary><h3>E. Latihan campuran identifikasi pseudoprime</h3></summary>
  <p><strong>Catatan:</strong> Paket soal evaluasi untuk membedakan prima, komposit biasa, psp(2), psp(3), dan spsp(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan enam bilangan uji secara cepat dengan alasan matematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat: 91, 121, 217, 341, 645, 2.047</li>
    <li>Alur: cek pembagian kecil → cek Fermat basis 2 &amp; 3 → cek Miller–Rabin basis 2</li>
    <li>Latihan menilai kebenaran klaim satu kalimat</li>
    <li>Refleksi pola faktorisasi</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi campuran menyatukan seluruh kriteria Fermat, Euler, dan uji kuat pada satu himpunan bilangan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buat tabel 6 baris dengan kolom: n | Faktorisasi | Fermat-2 | Fermat-3 | MR-2 | Kelas. 2) Isi setiap sel berdasarkan perhitungan eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: n = 217 = 7 × 31 → Fermat-2 gagal (r=64), Fermat-3 gagal (r=78), Fermat-5 lolos (r=1) → kelas: komposit biasa / psp(5). Latihan mandiri: Lengkapi 5 baris tersisa (91, 121, 341, 645, 2.047).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan bilangan Carmichael ke blok ini (dikhususkan pada Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi evaluasi penutup bagi blok pseudoprime sebelum latihan Carmichael di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'psp(2)' padahal belum memeriksa bahwa n benar-benar komposit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Carmichael</h2></summary>
<p><strong>Catatan:</strong> Seri latihan khusus membuktikan, menyangkal, dan mengkonstruksi bilangan Carmichael memakai Kriteria Korselt.</p>

  <details>
  <summary><h3>A. Latihan membuktikan Carmichael via Korselt</h3></summary>
  <p><strong>Catatan:</strong> Latihan sistematis membuktikan n = 1.105, 1.729, 2.465, dan 2.821 adalah bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bukti formal ringkas bahwa suatu bilangan terfaktor adalah Carmichael.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: nyatakan semua faktor prima dan pastikan berbeda (bebas kuadrat)</li>
    <li>Langkah 2: hitung n − 1</li>
    <li>Langkah 3: tunjukkan hasil bagi (n − 1)/(p_i − 1) bilangan bulat untuk setiap i</li>
    <li>Tarik kesimpulan berdasarkan Kriteria Korselt</li>
    <li>Rujukan: Korselt (1899); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian Korselt adalah cara terpendek membuktikan suatu komposit n lolos uji Fermat di semua basis koprima tanpa menghitung φ(n) pangkat modular (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan n = p₁·p₂·…·p_r. 2) Cek p_i berbeda. 3) Verifikasi (n − 1) mod (p_i − 1) == 0 untuk tiap i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: n = 2.821 = 7 × 13 × 31 (tiga prima berbeda, bebas kuadrat). Nilai n − 1 = 2.820. Cek: 2.820/6 = 470, 2.820/12 = 235, 2.820/30 = 94. Ketiganya bulat, maka 2.821 adalah bilangan Carmichael. Latihan mandiri: Buktikan n = 6.601 = 7 × 23 × 41 dan n = 8.911 = 7 × 19 × 67 adalah Carmichael.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pembuktian ulang teorema Korselt (sudah di Bab 6.A–B).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Kriteria Korselt pada daftar Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi keprimaan faktor (mis. mengira 15 adalah prima saat memfaktorkan kandidat).</p>
  </details>

  <details>
  <summary><h3>B. Latihan menyangkal kandidat Carmichael</h3></summary>
  <p><strong>Catatan:</strong> Melatih penolakan cepat kandidat yang melanggar salah satu ciri struktural Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyangkal kandidat Carmichael dalam hitungan detik menggunakan 6 ciri Bab 6.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek paritas (genap → gugur)</li>
    <li>Cek ω(n) ≥ 3 (semiprima → gugur)</li>
    <li>Cek bebas kuadrat (p² | n → gugur)</li>
    <li>Cek gcd(n, φ(n)) = 1 (ada p | q − 1 → gugur)</li>
    <li>Cek (p − 1) | (n − 1)</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penolakan cepat memakai kontraposisi dari ciri-ciri perlu bilangan Carmichael (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan daftar cek 5 langkah berurutan dan berhenti segera saat satu syarat gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: (a) 341 = 11×31 gugur karena ω = 2 < 3. (b) 1.001 = 7×11×13 gugur karena n − 1 = 1.000 tidak habis dibagi 6 (sisa 4). (c) 273 = 3×7×13 gugur karena 3 | (7 − 1). Latihan mandiri: Sangkal 518, 645 = 3×5×43, dan 2.047 = 23×89.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji faktorisasi untuk kandidat tanpa faktorisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan seluruh ciri struktural pada Bab 6.C–F.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengecek pembagian (n − 1)/(p − 1) untuk bilangan genap yang sudah jelas bukan Carmichael.</p>
  </details>

  <details>
  <summary><h3>C. Latihan keluarga Chernick dan perluasannya</h3></summary>
  <p><strong>Catatan:</strong> Latihan mencari parameter k kecil pada (6k+1)(12k+1)(18k+1) serta variasi 4 faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji beberapa nilai k pada keluarga Chernick untuk menemukan bilangan Carmichael baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluarga 3 faktor: (6k+1)(12k+1)(18k+1)</li>
    <li>Cek k = 1 (1.729) dan k = 6 (294.409)</li>
    <li>Perluasan 4 faktor: (6k+1)(12k+1)(18k+1)(36k+1) — jika keempatnya prima</li>
    <li>Latihan aljabar membuktikan syarat Korselt bagi perluasan 4 faktor</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perluasan Chernick berbentuk U_r(k) dengan r ≥ 3 faktor linear (6k+1)(12k+1)(18k+1)… menghasilkan Carmichael bila semua faktor prima (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusi k ke tiap faktor linear. 2) Uji keprimaan semua faktor. 3) Bila semua prima, kalikan dan cek n − 1 modulo tiap faktor dikurangi 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Untuk k = 1, keempat angka (6k+1, 12k+1, 18k+1, 36k+1) adalah 7, 13, 19, dan 37 — keempatnya prima! Produknya 7 × 13 × 19 × 37 = 63.973. Cek Korselt: 63.972 / 6 = 10.662, 63.972 / 12 = 5.331, 63.972 / 18 = 3.554, 63.972 / 36 = 1.777 (semua bulat!). Latihan mandiri: Verifikasi k = 11 untuk keluarga 3 faktor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi umum Löh–Niebuhr untuk bilangan Carmichael berjuta-juta faktor.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembangkan rumus Chernick Bab 5.D ke tingkat pembuktian aljabar dan eksplorasi mandiri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 36k+1 tidak harus prima agar produk 4 faktor tetap menjadi Carmichael.</p>
  </details>

  <details>
  <summary><h3>D. Latihan membongkar Carmichael dengan Miller–Rabin</h3></summary>
  <p><strong>Catatan:</strong> Latihan pelacakan lengkap algoritma Miller–Rabin untuk membongkar 561, 1.105, 1.729, dan 2.465.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan langkah demi langkah pembongkaran Carmichael dan mengekstrak faktor nontrivialnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi n − 1 = 2^s · d</li>
    <li>Pelacakan kuadrat x ← x² mod n hingga muncul akar nontrivial dari 1</li>
    <li>Ekstraksi faktor dengan gcd(x − 1, n) dan gcd(x + 1, n)</li>
    <li>Verifikasi hasil kali kedua faktor membagi n</li>
    <li>Rujukan: Rabin (1980); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar kuadrat nontrivial x yang ditemukan Miller–Rabin pada bilangan Carmichael sekaligus berfungsi sebagai kunci faktorisasi parsial n (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d, s dari n − 1. 2) Jalankan x = a^d mod n dan kuadratkan mod n. 3) Begitu x² ≡ 1 dan x ≢ ±1, hitung gcd(x − 1, n) dan gcd(x + 1, n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Pada n = 2.465 = 5×17×29, n−1 = 2.464 = 2^5 × 77 (s=5, d=77). Basis a = 2 memberi baris: 1902 → 1449 → 1886 → 1 → 1 → 1. Latihan mandiri: Lakukan pelacakan serupa untuk n = 2.821 = 7×13×31 pada basis a = 2 (s=2, d=705, baris: 2605 → 1520 → 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengembangkan teknik faktorisasi umum berbasis faktor acak (rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5, Bab 7.C, dan Bab 8.B dalam satu alur soal utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti tepat setelah menemukan akar nontrivial tanpa mencatat bahwa ia sudah membuktikan kekompositan n.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari Carmichael berbentuk 3·p·q</h3></summary>
  <p><strong>Catatan:</strong> Eksplorasi aljabar menentukan pasangan prima (p, q) sehingga n = 3·p·q menjadi bilangan Carmichael.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi nilai p dan q dengan syarat Korselt pada masalah kompetisi/olimpiade dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>n − 1 = 3pq − 1 harus habis dibagi 2, p − 1, dan q − 1</li>
    <li>Dari gcd(n, φ(n)) = 1, p dan q tidak boleh berbentuk 3k + 1</li>
    <li>Sehingga p ≡ q ≡ 2 (mod 3)</li>
    <li>Jika p = 11, syarat (q − 1) | 32 memberi q = 17 → 561</li>
    <li>Rujukan: Conrad (2012); Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis modulo faktor tetap membatasi pencarian Carmichael tiga faktor menjadi persamaan kongruensi linear sederhana (Conrad, 2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan gcd(n, φ(n)) = 1 untuk membatasi sisa p, q mod 3. 2) Reduksi 3pq − 1 ≡ 0 mod (p − 1) menjadi 3q ≡ 1 mod (p − 1). 3) Cari solusi q prima yang ikut memenuhi (q − 1) | (3pq − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Untuk p = 5: syarat (q − 1) | (15q − 1) ⇒ (q − 1) | 14 ⇒ q − 1 ∈ {1, 2, 7, 14} ⇒ q ∈ {2, 3, 8, 15} (tidak ada prima > 5). Untuk p = 11: syarat (q − 1) | (33q − 1) ⇒ (q − 1) | 32 ⇒ q − 1 = 16 ⇒ q = 17 ⇒ 3·11·17 = 561! Latihan mandiri: Cari semua solusi q untuk p = 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas masalah terbuka tak hingga banyaknya Carmichael 3 faktor.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan praktis kongruensi dan Kriteria Korselt dalam pemecahan masalah kreatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa syarat (p − 1) | (3pq − 1) ekivalen dengan (p − 1) | (3q − 1) dan harus disertai syarat simetris untuk q.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menyaring calon prima</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pengujian Fermat, Euler, dan Miller–Rabin pada skenario nyata penyaringan angka berukuran besar.</p>

  <details>
  <summary><h3>A. Menyaring kode verifikasi ganjil untuk simulasi lab</h3></summary>
  <p><strong>Catatan:</strong> Skenario kelas: memilih bilangan kandidat prima 4-digit dari daftar berurutan tanpa faktorisasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur saringan tiga tahap dan mencatat keputusan tiap kandidat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dataset 6 kode: 1.009, 1.105, 1.387, 1.499, 1.729, 2.047</li>
    <li>Tahap 1: saring pembagian 3, 5, 7</li>
    <li>Tahap 2: uji Fermat basis 2</li>
    <li>Tahap 3: uji Miller–Rabin basis 2 dan 3</li>
    <li>Rujukan: Rosen (2011), Bab 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyaringan praktis adalah penerapan berurutan kriteria komposit paling murah ke paling ketat pada daftar kandidat (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Coret kelipatan 3, 5, 7. 2) Jalankan Fermat basis 2 pada yang tersisa. 3) Jalankan Miller–Rabin basis 2 lalu 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: Dari 6 kode, 1.105 gugur di pembagian 5 (Tahap 1) dan 1.729 gugur di pembagian 7 (Tahap 1). Tersisa 4 angka: 1.009 (prima=True), 1.387 (gugur MR-2), 1.499 (prima=True), 2.047 (lolos MR-2 tapi gugur MR-3). Hasil akhir: 1.009 dan 1.499 lolos seluruh tahap. Latihan: Ulangi pada [1.201, 1.219, 1.223, 1.247, 1.291].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan kunci RSA nyata (milik cabang Aljabar Buku 35).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pipeline Bab 10.D ke konteks soal cerita nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung meloloskan 2.047 sebagai kode prima hanya karena lolos Miller–Rabin basis 2.</p>
  </details>

  <details>
  <summary><h3>B. Kasus penipuan uji tunggal pada modul pengujian lama</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis bug ketika perangkat lunak lawas melaporkan 561 dan 1.729 sebagai bilangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala sistem yang memakai uji Fermat murni dan mengusulkan perbaikan minimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: perangkat lunak meloloskan 561, 1.105, 1.729, 2.465 meski diuji dengan 10 basis acak</li>
    <li>Diagnosis akar masalah: algoritma yang terpasang adalah Fermat, bukan Miller–Rabin</li>
    <li>Solusi minimal: tambahkan dekomposisi n − 1 = 2^s·d dan cek akar kuadrat nontrivial dari 1</li>
    <li>Uji regresi: verifikasi modul baru menolak 341, 561, 1.729, 2.047</li>
    <li>Rujukan: Rabin (1980); Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji regresi keprimaan wajib memuat minimal satu psp(2), satu Carmichael, dan satu spsp(2) (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah bug muncul hanya pada Carmichael (ciri Fermat) atau juga pada psp(2) (ciri basis tetap tunggal). 2) Ganti ke Miller–Rabin k putaran. 3) Jalankan ulang suite regresi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah modul internal meloloskan 561 setelah 15 putaran Fermat acak. Mengingat 561 adalah Carmichael, 15 putaran Fermat tetap gagal jika tidak menyentuh kelipatan 3, 11, atau 17. Mengganti ke Miller–Rabin langsung menangkap 561 pada basis 2. Latihan: Rancang 4 kasus uji regresi untuk modul baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit keamanan kode produksi bahasa C/Rust (milik cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5 dan Bab 12.D dalam skenario pemeliharaan sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba 'memperbaiki' kegagalan 561 dengan menaikkan putaran Fermat dari 15 ke 50 putaran.</p>
  </details>

  <details>
  <summary><h3>C. Mengestimasi waktu penyaringan 10.000 kandidat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan waktu total antara langsung memakai 20 putaran Miller–Rabin vs saringan awal prima kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung penghematan waktu komputasi yang dihasilkan saringan awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi: 10.000 kandidat ganjil acak; 1 putaran MR membutuhkan 10 satuan waktu; saringan {3,5,7} berbiaya 0,15</li>
    <li>Tanpa saringan: tiap komposit rata-rata berhenti di putaran ≤ 1,33 (karena ≥ 3/4 saksi)</li>
    <li>Dengan saringan {3, 5, 7}: lebih dari setengah kandidat ganjil berhenti sebelum MR</li>
    <li>Memahami mengapa optimasi terbesar ada pada kandidat komposit, bukan prima</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspektasi putaran uji komposit E[K] ≤ ∑(1/4)^j ≈ 1,33 putaran; seluruh beban k putaran hanya ditanggung oleh kandidat prima sejati (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung peluang gugur di saringan awal p_s. 2) Hitung biaya rata-rata komposit: c_s + (1 − p_s)·1,33·c_MR. 3) Tambahkan biaya kandidat prima: c_s + k·c_MR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal 90% dari 10.000 kandidat adalah komposit dan 10% prima (k = 20). Tanpa saringan: 9.000×13,3 + 1.000×200 = 319.700 satuan. Dengan saringan {3, 5, 7} (membuang 1 − (2/3)(4/5)(6/7) = 54,3% ganjil di biaya 0,15): biaya komposit turun drastis ke ≈ 56.000 satuan! Latihan: Ulangi jika rasio prima hanya 2% (khas bilangan besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi paralelisme GPU atau SIMD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis biaya Bab 10.A dengan angka konkret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua 9.000 bilangan komposit harus melewati seluruh 20 putaran Miller–Rabin.</p>
  </details>

  <details>
  <summary><h3>D. Menilai klaim keprimaan dalam artikel populer</h3></summary>
  <p><strong>Catatan:</strong> Melatih literasi kritis terhadap klaim numerik 'ditemukan prima baru' berbasis uji Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kecukupan bukti pada laporan publik mengenai pengujian bilangan besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek apakah artikel membedakan PRP (probable prime) dengan prima terbuktikan</li>
    <li>Cek apakah metode yang disebut memadai (Fermat vs Miller–Rabin vs Lucas–Lehmer/ECPP)</li>
    <li>Cek apakah eksponen atau jumlah putaran disebutkan</li>
    <li>Catatan penting: tidak pernah cukup hanya 'lolos uji Fermat basis 2'</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3–4; Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi klaim keprimaan memeriksa tiga bukti: jenis uji, parameter keacakan/basis, dan keberadaan sertifikat deterministik bila mengklaim rekor (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ajukan tiga pertanyaan uji: (1) Apa algoritma ujinya? (2) Berapa putaran/basis yang digunakan? (3) Apakah sudah dibuktikan deterministik?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 'N = 2^1024 − 1 terbukti prima karena lolos uji Fermat basis 2' langsung gagal total: 1024 = 2 × 512 komposit sehingga 2^512 − 1 membagi N! Latihan: Evaluasi dua klaim keprimaan fiktif dengan daftar cek 3 pertanyaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meninjau rekor prima Mersenne terbaru GIMPS secara spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin pelaporan Bab 10.E pada konteks komunikasi publik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai klaim keprimaan tanpa memeriksa apakah n merupakan bilangan pangkat/hasil kali aljabar sederhana.</p>
  </details>

  <details>
  <summary><h3>E. Memilih ambang toleransi untuk pengujian massal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas putaran k ketika ribuan kandidat akan diuji dalam satu sesi eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengendalikan risiko kumulatif (union bound) saat menguji M kandidat sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika 1 kandidat punya risiko salah ≤ 4^(−k), maka untuk M komposit risiko 'minimal 1 lolos' ≤ M · 4^(−k)</li>
    <li>Pertidaksamaan Boole (union bound): M · 4^(−k) ≤ ε_total</li>
    <li>Contoh: untuk M = 10.000 dan ε_total = 10^(−6), butuh k ≥ ⌈log₄(10^10)⌉ = 17 putaran</li>
    <li>Mengapa pengujian massal memerlukan k sedikit lebih besar daripada uji tunggal</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas gabungan (union bound) menyatakan bahwa peluang terjadinya setidaknya satu kesalahan dari M pengujian terbatas oleh jumlah peluang masing-masing pengujian: P(⋃ E_i) ≤ ∑ P(E_i) ≤ M·4^(−k) (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan jumlah maksimum komposit M. 2) Tetapkan risiko total yang diizinkan ε_total. 3) Hitung k = ⌈log₄(M / ε_total)⌉.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk M = 1.000.000 (10^6) dan target ε_total ≤ 10^(−6), selesaikan 4^k ≥ 10^12 → k ≥ 12 / log₁₀(4) = 19,93 → k = 20 putaran (dibandingkan k = 10 jika hanya 1 kandidat). Latihan: Hitung k untuk M = 10^5 dan ε_total ≤ 10^(−9).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi statistik kompleks dari generator prima berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani soal cerita Bab 15 ke perhitungan risiko kuantitatif formal di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai k = 10 untuk 1.000.000 pengujian dan mengira risiko totalnya tetap 10^(−6).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir risiko salah simpul</h2></summary>
<p><strong>Catatan:</strong> Membahas perhitungan eksplisit peluang salah, batas Rabin, efek laju dasar, dan tabel k terhadap target risiko.</p>

  <details>
  <summary><h3>A. Tabel keputusan putaran k vs batas kesalahan 4^(−k)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel acuan langsung untuk nilai k = 1, 5, 10, 15, 20, 30, 40, 64.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung membaca batas atas kesalahan Miller–Rabin tanpa menghitung logaritma ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>k = 1 → 0,25 (1/4)</li>
    <li>k = 5 → 9,77×10^(−4) (1/1.024)</li>
    <li>k = 10 → 9,54×10^(−7) (1/1.048.576)</li>
    <li>k = 20 → 9,09×10^(−13) dan k = 40 → 8,27×10^(−25)</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel konversi k ke 4^(−k) memetakan jumlah putaran uji Miller–Rabin ke batas atas probabilitas salah kasus terburuk (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hubungan 4^(−k) = 2^(−2k) ≈ 10^(−0,60206·k) untuk konversi cepat ke notasi ilmiah basis 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada k = 15, 2^(−30) ≈ 9,31×10^(−10); pada k = 30, 2^(−60) ≈ 8,67×10^(−19); pada k = 64, 2^(−128) ≈ 2,94×10^(−39). Latihan: Perkirakan nilai 4^(−25) dalam notasi 10^(−m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke analisis presisi tinggi lebih dari k = 64.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat bagi Bab 9.E dan Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan 4^(−10) menjadi 10^(−7) padahal 9,54×10^(−7) hampir sepuluh kali lebih besar dari 10^(−7).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung rasio pembohong sejati vs batas atas 1/4</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio pembohong aktual |S_L(n)|/φ(n) dengan batas konservatif Rabin 0,25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa batas 1/4 bersifat sangat aman pada mayoritas bilangan komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung eksak |S_L(n)|/φ(n) untuk 341, 561, 1.105, 1.729, 2.047</li>
    <li>Bandingkan dengan rasio Fermat |L_F(n)|/φ(n)</li>
    <li>Mengapa hanya kasus khusus berfaktor tertentu yang mendekati rasio 1/4</li>
    <li>Batas 1/4 tetap diperlukan untuk perlindungan kasus terburuk</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pembohong kuat aktual ρ_S(n) = |S_L(n)|/φ(n) sering kali berada jauh di bawah batas atas teoritis 0,25 (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung φ(n) dan |S_L(n)| untuk komposit kecil. 2) Hitung ρ_S(n) = |S_L(n)|/φ(n). 3) Bandingkan dengan 0,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 341: Fermat = 100/300 (33,33%), MR = 50/300 (16,67%). Pada n = 561: Fermat = 320/320 (100%), MR = 10/320 (3,12%). Pada n = 1.729: Fermat = 100%, MR = 162/1296 (12,50%). Latihan: Bandingkan n = 645 (Fermat = 112/336, MR = 14/336).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan formula eksak Monier–Rabin untuk semua bentuk faktorisasi prima.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti kuantitatif bagi klaim keamanan Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa bila rasio pembohong aktual pada 561 hanya beberapa persen, kita boleh mengganti batas 1/4 untuk sembarang n.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas laju dasar terhadap ukuran bilangan x</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana penurunan kerapatan prima 1/ln(x) memengaruhi peluang posterior Bayes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek perubahan ukuran x (dari 10^6 ke 10^100) terhadap peluang posterior salah simpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di x = 10^6, prior prima ganjil ≈ 2/ln(10^6) ≈ 14,5%</li>
    <li>Di x = 10^30, prior prima ganjil ≈ 2/ln(10^30) ≈ 2,9%</li>
    <li>Di x = 10^100, prior prima ganjil ≈ 2/ln(10^100) ≈ 0,87%</li>
    <li>Penurunan prior sedikit menaikkan risiko posterior namun cepat dikalahkan eksponen 4^(−k)</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Hardy &amp; Wright (2008), Bab 22</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Bilangan Prima memperkirakan peluang sebuah bilangan bulat acak di sekitar x bersifat prima sebesar π(x)/x ≈ 1/ln(x) (Hardy &amp; Wright, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung prior p₁ = 2/ln(x) untuk bilangan ganjil acak. 2) Substitusi ke Bayes: P(komp | lolos) = [(1−p₁)·4^(−k)] / [p₁ + (1−p₁)·4^(−k)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan k = 10 (4^(−10) ≈ 9,54×10^(−7)): di x = 10^6, P(komp | lolos) ≈ 5,6×10^(−6); di x = 10^100, P(komp | lolos) ≈ 1,1×10^(−4). Untuk menjaga posterior ≤ 10^(−9) di x = 10^100, cukup naikkan k menjadi 18. Latihan: Hitung untuk x = 10^20 dan k = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas koreksi suku kedua Li(x) dari Teorema Bilangan Prima.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pengantar Bayes Bab 9.B ke analisis sensitivitas ukuran input.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa karena bilangan 100 digit jarang prima, maka dibutuhkan ratusan putaran MR; nyatanya ln(x) tumbuh jauh lebih lambat dari 4^k.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir risiko kesalahan pada uji Fermat vs Euler</h3></summary>
  <p><strong>Catatan:</strong> Menghitung mengapa uji Fermat tidak punya batas atas seragam sementara uji Euler punya batas 1/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan jaminan matematis antara uji Fermat, Euler–Jacobi, dan Miller–Rabin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Fermat: untuk Carmichael, peluang salah di (Z/nZ)* = 1 (tidak bisa diturunkan oleh k)</li>
    <li>Uji Euler–Jacobi: untuk semua komposit ganjil, peluang salah ≤ (1/2)^k</li>
    <li>Uji Miller–Rabin: untuk semua komposit ganjil, peluang salah ≤ (1/4)^k</li>
    <li>Perbandingan jumlah putaran untuk mencapai ε = 10^(−9): Euler butuh 30 putaran, MR butuh 15 putaran</li>
    <li>Rujukan: Solovay &amp; Strassen (1977); Rabin (1980)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jaminan terburuk (worst-case guarantee) mengikat probabilitas kesalahan di atas seluruh himpunan komposit ganjil tanpa pengecualian (Solovay &amp; Strassen, 1977).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus k = ⌈log_{1/ρ}(1/ε)⌉ dengan ρ = 1/2 (Euler) atau ρ = 1/4 (Miller–Rabin); untuk Fermat, tidak ada k terhingga yang valid bila menyertakan Carmichael.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar peluang salah ≤ 2^(−40) ≈ 9,09×10^(−13), Solovay–Strassen membutuhkan k = 40 putaran, sedangkan Miller–Rabin hanya membutuhkan k = 20 putaran (setengah waktu komputasi!). Latihan: Bandingkan jumlah putaran Euler dan MR untuk target ε = 2^(−64).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan faktor koreksi tambahan pada uji Lucas–Miller (Baillie–PSW).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi komparatif tiga metode dengan angka presisi tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas (1/2)^k pada uji Fermat untuk sembarang komposit tanpa mengecualikan bilangan Carmichael.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan manajemen risiko uji keprimaan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan akhir pelaporan risiko untuk praktisi, pendidik, dan pengembang perangkat lunak dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan satu blok ringkasan risiko yang ringkas dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebutkan nama algoritma dan jumlah putaran k</li>
    <li>Tulis batas atas kesalahan kasus terburuk (4^(−k))</li>
    <li>Bedakan antara risiko tunggal dan risiko gabungan union bound (M·4^(−k))</li>
    <li>Catat bahwa kesalahan bersifat satu arah (komposit mungkin lolos; prima tidak pernah gagal)</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan risiko uji menyatakan batasan matematis secara transparan tanpa mengklaim kepastian mutlak di luar lingkup bukti (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format baku satu baris: '[Uji], k = [n], batas kesalahan ≤ [nilai], diuji pada rentang [batas]' disertai catatan apakah sudah melalui saringan awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Miller–Rabin acak tanpa pengembalian, k = 20 putaran, saringan prima ≤ 100, batas kesalahan kasus terburuk ≤ 9,09×10^(−13) per kandidat.' Latihan: Tulis blok ringkasan risiko untuk eksperimen 100.000 kandidat dengan target kesalahan total ≤ 10^(−6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar audit keamanan internasional FIPS/NIST.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar metodologis sebelum masuk ke implementasi hitungan cepat di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan risiko satu arah sebagai alasan tidak perlu mengecek bug kode (bug kode bisa membuat prima ditolak!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pangkat modular cepat</h2></summary>
<p><strong>Catatan:</strong> Membahas algoritma pemangkatan biner (square-and-multiply) agar seluruh perhitungan uji dapat dikerjakan dalam O(log e) langkah.</p>

  <details>
  <summary><h3>A. Prinsip pengkuadratan berulang (square-and-multiply)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan eksponen e ke basis 2 sehingga a^e mod n dapat dihitung dalam paling banyak 2⌊log₂ e⌋ perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi eksponen e ke bentuk biner dan menjalankan tabel pengkuadratan berulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi biner: e = ∑ b_i · 2^i dengan b_i ∈ {0, 1}</li>
    <li>Prinsip: a^(2^i) = (a^(2^(i−1)))² mod n</li>
    <li>Akumulasi hasil hanya saat bit b_i = 1</li>
    <li>Jumlah operasi: O(log₂ e), dibandingkan O(e) perkalian naif</li>
    <li>Rujukan: Rosen (2011), Bab 4; Crandall &amp; Pomerance (2005), Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemangkatan biner (binary exponentiation / square-and-multiply) menghitung a^e mod n dalam ⌊log₂ e⌋ pengkuadratan dan paling banyak ⌊log₂ e⌋ perkalian tambahan (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis e dalam biner. 2) Set res = 1, cur = a mod n. 3) Ulangi untuk setiap bit b_i dari kanan ke kiri: jika b_i = 1, res = (res·cur) mod n; lalu cur = (cur·cur) mod n. 4) Kembalikan res.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung 2^340 mod 341. Biner 340 = 101010100 (256 + 64 + 16 + 4). Hanya butuh 8 langkah pengkuadratan dan 3 perkalian penggabungan (bukan 339 perkalian!), menghasilkan 1. Latihan: Tuliskan representasi biner bagi e = 560 dan e = 1.023.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik jendela geser (sliding window) atau rantai penjumlahan (addition chains).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung yang membuat uji Fermat, Euler, dan Miller–Rabin efisien secara praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung a^e terlebih dahulu sebelum menerapkan modulo n, yang memicu bilangan jutaan digit.</p>
  </details>

  <details>
  <summary><h3>B. Pelacakan tangan: 2^340 mod 341 dan 3^340 mod 341</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan tabel langkah penuh pemangkatan biner untuk memverifikasi psp(2) terkecil secara transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel pengkuadratan berulang tanpa kesalahan aritmetika antara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel berisi kolom: i | 2^i | bit b_i | cur = a^(2^i) mod n | res</li>
    <li>Verifikasi 2^340 mod 341 = 1 (menipu Fermat)</li>
    <li>Verifikasi 3^340 mod 341 = 56 (saksi Fermat)</li>
    <li>Tips pengecekan: ganti cur > n/2 dengan bilangan negatif cur − n agar mudah dikuadratkan</li>
    <li>Rujukan: Rosen (2011), Bab 4; Burton (2010), Bab 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pelacakan biner mendokumentasikan setiap nilai cur dan akumulator res secara bertahap agar mudah diaudit (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung pangkat dua 2^0, 2^1, …, 2^8 mod 341. 2) Pilih suku sesuai bit '1' pada 340 = 256 + 64 + 16 + 4. 3) Kalikan keempat suku tersebut modulo 341.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a = 2, n = 341: 2^1=2, 2^2=4, 2^4=16, 2^8=256, 2^16≡64, 2^32≡4, 2^64≡16, 2^128≡256, 2^256≡64 (mod 341). Bit '1' ada pada pangkat 2^2 = 4, 2^4 = 16, 2^6 = 64, dan 2^8 = 256 (nilai 2^4 ≡ 16, 2^16 ≡ 64, 2^64 ≡ 16, 2^256 ≡ 64 mod 341): maka 16 × 64 × 16 × 64 mod 341 = 1.048.576 mod 341 = 1! Latihan: Lakukan tabel identik untuk 3^340 mod 341 (hasil akhir = 56).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas aritmetika Montgomery untuk pemangkatan di perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi langsung hitungan manual yang sebelumnya dikutip pada Bab 1.C dan Bab 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung satu nilai cur² mod 341 di tengah tabel sehingga seluruh sisa pangkat berikutnya meleset.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan pangkat modular dengan dekomposisi Miller–Rabin</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi perhitungan a^d mod n dilanjutkan s − 1 pengkuadratan di tempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis alur hitung gabungan yang tidak menghitung ulang pangkat yang sama dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi n − 1 = 2^s · d</li>
    <li>Langkah 1: hitung x ← a^d mod n memakai pemangkatan biner</li>
    <li>Langkah 2: gunakan hasil x tersebut untuk s − 1 pengkuadratan mod n berikutnya</li>
    <li>Total biaya: tepat sama dengan menghitung a^(n−1) mod n satu kali</li>
    <li>Rujukan: Rabin (1980); Crandall &amp; Pomerance (2005), Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemangkatan biner secara alami dapat diintegrasikan dengan pelacakan akar kuadrat nontrivial dari 1 (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung d, s. 2) Hitung x = modexp(a, d, n). 3) Jika x ∈ {1, n − 1}, lolos. 4) Ulangi s − 1 kali: x = (x*x) mod n; cek x == n − 1 (lolos) atau x == 1 (komposit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 561 (s = 4, d = 35, a = 2): modexp(2, 35, 561) = 263. Pengkuadratan berikutnya: 263² mod 561 = 166, 166² mod 561 = 67, 67² mod 561 = 1. Latihan: Hitung biaya total dalam jumlah perkalian modular untuk 2^560 mod 561.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kode tingkat assembly.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan secara teknis klaim Bab 7.E bahwa Miller–Rabin secepat uji Fermat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang modexp(a, 2^r * d, n) dari nol di setiap iterasi r alih-alih sekadar mengkuadratkan x sebelumnya.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari overflow pada perkalian modular</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas tipe data integer dan trik perkalian modular aman (mulmod).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami kapan (a·b) mod n dapat meluap dan bagaimana menanganinya secara matematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika n ≥ 2^32, hasil (n − 1)² ≥ 2^64 meluap pada integer 64-bit tak bertanda</li>
    <li>Trik sederhana: gunakan tipe data presisi ganda / BigInt bila tersedia</li>
    <li>Alternatif algoritma: perkalian biner modular (double-and-add mod n) O(log b)</li>
    <li>Bahaya diam-diam: overflow menghasilkan residu palsu sehingga prima terbuang sebagai komposit</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 9; Rosen (2011), Bab 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Overflow aritmetika adalah kondisi ketika hasil antara a·b melampaui nilai maksimum representasi integer sehingga terpotong modulo 2^W (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengalikan a·b mod n tanpa overflow: 1) Set res = 0, a = a mod n. 2) Selama b > 0: jika b ganjil, res = (res + a) mod n; a = (2a) mod n; b = ⌊b/2⌋.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan sistem memakai integer 16-bit (maks 65.535). Saat menguji n = 341, 340² = 115.600 > 65.535 langsung meluap menjadi 115.600 mod 65.536 = 50.064, merusak seluruh perhitungan! Dengan double-and-add mod 341, nilai antara tak pernah melebihi 2×340 = 680. Latihan: Cek batas aman n untuk integer 32-bit bertanda (n < 46.341).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa pemrograman spesifik di luar pseudocode umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi catatan kelemahan komputasi Bab 11.D dengan solusi konkret.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operasi '% n' mencegah overflow pada '(a * b) % n' — padahal perkalian terjadi sebelum modulo.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat pangkat modular pada kasus jebakan</h3></summary>
  <p><strong>Catatan:</strong> Empat soal latihan pemangkatan biner yang langsung memperkuat perhitungan buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memverifikasi empat pangkat modular penting dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: 2^1023 mod 2.047 (= 1)</li>
    <li>Soal 2: 3^1023 mod 2.047</li>
    <li>Soal 3: 2^1386 mod 1.387 (= 1)</li>
    <li>Soal 4: 2^170 mod 341 (= 1)</li>
    <li>Rujukan: Rosen (2011), Bab 4 &amp; 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemangkatan terukur memastikan pembaca menguasai transisi antara teori uji prima dan eksekusi numerik (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urai eksponen e ke biner. 2) Susun tabel cur dan res. 3) Verifikasi hasil akhir dengan sifat faktor prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpecahkan: 2^1023 mod 2.047. Perhatikan 2^11 = 2.048 ≡ 1 (mod 2.047) dan 1.023 = 93 × 11! Maka 2^1023 = (2^11)^93 ≡ 1^93 = 1 (mod 2.047). Nilai soal lainnya: 3^1023 mod 2.047 = 1565; 2^1386 mod 1.387 = 1; 2^170 mod 341 = 1. Latihan mandiri: Kerjakan Soal 2 menggunakan tabel pemangkatan biner penuh (biner 1.023 = 1111111111).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan eksponen di atas 10^4 agar tetap dapat diverifikasi manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teknis perhitungan sebelum memasuki kajian kasus menyeluruh Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memfaktorkan 1.023 = 93 × 11 ketika terdapat pangkat sederhana 2^11 ≡ 1 (mod 2.047).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengujian sekumpulan bilangan</h2></summary>
<p><strong>Catatan:</strong> Studi kasus ujung-ke-ujung (end-to-end) menyaring, menguji, mengklasifikasi, dan melaporkan satu batch berisi 12 bilangan ganjil.</p>

  <details>
  <summary><h3>A. Merancang batch uji berisi 12 bilangan representatif</h3></summary>
  <p><strong>Catatan:</strong> Memilih 12 bilangan ganjil yang mewakili semua kategori: prima, komposit biasa, psp(2), Carmichael, dan spsp(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang himpunan data uji seimbang yang menguji seluruh kekuatan dan kelemahan tiap metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batch 12 bilangan: 91, 137, 221, 341, 403, 561, 645, 997, 1.105, 1.387, 1.729, 2.047</li>
    <li>Komposisi tepat: 2 prima, 3 komposit biasa, 3 psp(2) non-Carmichael, 3 Carmichael, 1 spsp(2)</li>
    <li>Semua bilangan ganjil ≥ 91 agar bebas kasus batas trivial</li>
    <li>Tujuan: menguji alur kerja pipeline 3 lapis secara penuh</li>
    <li>Rujukan: Rosen (2011), Bab 6; Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batch pengujian representatif (benchmark set) memuat setiap kelas kasus tepi agar kelemahan algoritma langsung terlihat (Pomerance, 1992).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun 12 bilangan secara menaik. 2) Catat hipotesis awal tanpa melihat faktorisasi. 3) Tetapkan aturan uji (Tahap 1: trial division ≤ 11; Tahap 2: Fermat-2 &amp; 3; Tahap 3: Miller–Rabin-2 &amp; 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batch 12 bilangan memuat 137 dan 997 (prima sejati), 91, 221, 403 (komposit biasa), 341, 645, 1.387 (psp(2)), 561, 1.105, 1.729 (Carmichael), serta 2.047 (spsp(2)). Latihan: Tambahkan 3 bilangan baru di atas 3.000 yang mewakili 1 prima, 1 Carmichael, dan 1 spsp(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan data di atas 10^4 agar pembaca dapat memverifikasi ulang dengan kalkulator saku atau tabel manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi skenario puncak yang mengikat Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun batch yang hanya berisi komposit kecil kelipatan 3 atau 5 sehingga gagal menguji ketajaman Miller–Rabin.</p>
  </details>

  <details>
  <summary><h3>B. Tahap 1: Saringan pembagian prima kecil (3, 5, 7, 11)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan saringan murah terlebih dahulu untuk memangkas komposit berfaktor kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat mana saja bilangan dari batch 12 yang langsung gugur di Tahap 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keterbagian terhadap prima {3, 5, 7, 11}</li>
    <li>91 habis dibagi 7 (7×13); 341 habis dibagi 11 (11×31)</li>
    <li>561 habis dibagi 3 (dan 11); 645 habis dibagi 3 (dan 5)</li>
    <li>1.105 habis dibagi 5; 1.729 habis dibagi 7</li>
    <li>Tersisa 6 kandidat: 137, 221, 403, 997, 1.387, 2.047</li>
    <li>Rujukan: Rosen (2011), Bab 3 &amp; 6; Crandall &amp; Pomerance (2005), Bab 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saringan Tahap 1 membuang seluruh elemen yang memiliki faktor prima di dalam himpunan P = {3, 5, 7, 11} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek jumlah digit (habis dibagi 3). 2) Cek digit akhir 5 (habis dibagi 5). 3) Cek pembagian 7 dan 11. 4) Tandai yang gugur sebagai 'komposit (faktor kecil)' dan teruskan sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tepat 6 dari 12 bilangan (50%) langsung gugur di Tahap 1 — termasuk ketiga bilangan Carmichael (561, 1.105, 1.729) dan dua psp(2) (341, 645)! Enam yang lolos: 137, 221, 403, 997, 1.387, 2.047. Latihan: Jika P diperluas menjadi {3, 5, 7, 11, 13}, bilangan mana lagi yang gugur? (221 = 13×17 dan 403 = 13×31!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan pembagian percobaan hingga √n agar peran uji modular tetap teramati jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan pipeline berjenjang Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan 7 dan 11 padahal biayanya jauh lebih murah dari satu pangkat modular.</p>
  </details>

  <details>
  <summary><h3>C. Tahap 2: Uji Fermat basis 2 dan basis 3</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji Fermat pada 6 kandidat tersisa dan mengevaluasi efektivitas basis ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung residu Fermat basis 2 dan 3 serta mencatat kandidat yang menipu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 6 kandidat: 137, 221, 403, 997, 1.387, 2.047</li>
    <li>221 dan 403 langsung gugur pada basis 2</li>
    <li>1.387 dan 2.047 MENIPU Fermat basis 2 (2^(n−1) ≡ 1 mod n)</li>
    <li>Keduanya gugur pada basis 3</li>
    <li>Rujukan: Burton (2010), Bab 5; Pomerance (1992)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi Tahap 2 mencatat r₂ = 2^(n−1) mod n dan r₃ = 3^(n−1) mod n untuk tiap kandidat yang lolos Tahap 1 (Burton, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung r₂ = 2^(n−1) mod n. Jika r₂ ≠ 1, tandai komposit. 2) Bila r₂ = 1, hitung r₃ = 3^(n−1) mod n. Jika r₃ ≠ 1, tandai komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil eksak Tahap 2: 137 (r₂=1, r₃=1) lolos; 221 (r₂=16) gugur; 403 (r₂=376) gugur; 997 (r₂=1, r₃=1) lolos; 1.387 (r₂=1, r₃=875) gugur di basis 3; 2.047 (r₂=1, r₃=1013) gugur di basis 3. Latihan: Apa jadinya bila Tahap 1 dilewati dan kita langsung menjalankan Fermat-2 pada seluruh 12 bilangan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji Euler–Jacobi di tahap ini (perbandingan terpisah ada di Bab 10.B).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara langsung kekuatan dan kelemahan uji Fermat basis ganda.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjalankan basis 2 tanpa basis 3 sehingga 1.387 dan 2.047 ikut lolos sebagai calon prima.</p>
  </details>

  <details>
  <summary><h3>D. Tahap 3: Uji Miller–Rabin pada seluruh 12 bilangan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung performa Miller–Rabin basis 2 dan basis 3 terhadap seluruh batch 12 bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa Miller–Rabin basis 2 langsung memisahkan 1.387 dan seluruh Carmichael, hanya meloloskan 2.047.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil MR basis 2 pada seluruh 12 bilangan</li>
    <li>Gugur langsung: 91, 221, 341, 403, 561, 645, 1.105, 1.387, 1.729 (9 dari 10 komposit)</li>
    <li>Lolos MR basis 2: 137, 997, dan 2.047</li>
    <li>MR basis 3 menggugurkan 2.047; tersisa tepat 2 prima sejati (137 dan 997)</li>
    <li>Rujukan: Rabin (1980); Rosen (2011), Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji regresi penuh Miller–Rabin mengevaluasi hasil deteksi terhadap seluruh spektrum kelas komposit pada basis a = 2 dan a = 3 (Rabin, 1980).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk tiap n di batch, jalankan dekomposisi n − 1 = 2^s·d. 2) Cek MR basis 2. 3) Untuk yang lolos, cek MR basis 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 10 bilangan komposit di batch, MR basis 2 menangkap 9/10 (90%) dalam satu putaran! Hanya n = 2.047 (spsp(2)) yang lolos MR-2, dan langsung tumbang oleh MR-3 (1565 → 1013). Dua bilangan prima sejati (137 dan 997) lolos tanpa cacat. Latihan: Ubah urutan menjadi basis 3 dulu lalu basis 2 dan cek berapa komposit yang langsung gugur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim MR basis 2 &amp; 3 selalu deterministik untuk semua n (hanya valid pada rentang kecil ini).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan perbandingan praktis dari Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil akurat pada batch 12 bilangan ini membuktikan bahwa 2 basis saja sudah cukup untuk bilangan 100 digit.</p>
  </details>

  <details>
  <summary><h3>E. Rekapitulasi klasifikasi akhir dan tabel bukti</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel audit final berisi seluruh 12 bilangan, faktorisasi, status tiap uji, dan klasifikasi resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan hasil audit komposit/prima yang lengkap, akurat, dan dapat diverifikasi ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: n | r₂ (Fermat) | r₃ (Fermat) | MR-2 | MR-3 | Klasifikasi Akhir</li>
    <li>Ringkasan cacah: 2 Prima, 3 Komposit biasa, 3 psp(2), 3 Carmichael, 1 spsp(2)</li>
    <li>Seluruh 10 komposit teridentifikasi tepat tanpa satu pun salah simpul</li>
    <li>Verifikasi deterministik khusus untuk 137 dan 997 (cek prima ≤ 11 dan ≤ 31)</li>
    <li>Rujukan: Crandall &amp; Pomerance (2005), Bab 3; Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekapitulasi akhir menyatukan seluruh bukti komputasional dan faktorisasi menjadi satu tabel audit definitif (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi silang setiap sel tabel. 2) Hitung total tiap kategori dan pastikan berjumlah tepat 12. 3) Konfirmasi keprimaan 137 dan 997 via trial division hingga √n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukti deterministik tambahan: √137 ≈ 11,7 (prima 2, 3, 5, 7, 11 tidak membagi 137 → 137 prima). √997 ≈ 31,6 (prima ≤ 31 tidak membagi 997 → 997 prima). Ringkasan batch: Prima = 2, Komposit biasa = 3, psp(2) = 3, Carmichael = 3, spsp(2) = 1. Latihan: Susun tabel bukti serupa untuk 6 bilangan baru pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggeneralisasi pembuktian trial division untuk bilangan di luar 4 digit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus batch 12 dan menyambung ke refleksi lintas buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan jumlah seluruh kategori di ringkasan cocok dengan total baris tabel (12).</p>
  </details>

  <details>
  <summary><h3>F. Refleksi dan peta transisi ke buku berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menarik benang merah seluruh buku serta memetakan batas transisi yang bersih ke rumpun 04, Ilmu Komputer, dan Aljabar Buku 35.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum apa yang sudah dikuasai dan memilih kelanjutan belajar sesuai kebutuhan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Benang merah: FLT → pseudoprime → Carmichael (Korselt) → Euler–Jacobi → Miller–Rabin → risiko &amp; pangkat cepat</li>
    <li>Batas ke rumpun 04: pseudoprime kuadratik, Lucas, dan kriteria Euler–Jacobi lanjutan</li>
    <li>Batas ke Ilmu Komputer: uji deterministik AKS, ECPP, dan basis 64-bit optimal</li>
    <li>Batas ke Aljabar Buku 35: faktorisasi RSA, pembangkitan kunci, dan protokol keamanan</li>
    <li>Rujukan: Alford, Granville, &amp; Pomerance (1994); Crandall &amp; Pomerance (2005), Bab 3; Conrad (2012)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta transisi memisahkan ruang lingkup pengantar Teori Bilangan dari pendalaman kuadratik, algoritmik, dan kriptografis di buku-buku berikutnya (Crandall &amp; Pomerance, 2005).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek pencapaian: dapat membuktikan 341 psp(2), 561 Carmichael, dan menjalankan Miller–Rabin pada 2.047. 2) Pilih jalur lanjutan sesuai tujuan (teori bilangan analitik vs pemrograman vs kriptografi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang ingin mendalami simbol Jacobi dan uji Baillie–PSW melanjutkan ke rumpun 04; pembaca yang ingin menulis generator kunci aman melanjutkan ke Aljabar Buku 35 dan cabang Ilmu Komputer. Latihan: Tulis satu paragraf rencana belajar lanjutan berdasarkan 1 tujuan praktis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memindahkan isi dari rumpun 04, Ilmu Komputer, maupun Aljabar Buku 35 ke dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci batas cakupan awal berkas sehingga konsisten dari pengantar hingga halaman terakhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira telah menguasai seluruh kriptografi kunci publik hanya dengan memahami uji Fermat dan Miller–Rabin.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Alford, W. R., Granville, A., &amp; Pomerance, C. (1994). There are infinitely many Carmichael numbers. <em>Annals of Mathematics</em>, 139(3), 703–722.</li>
  <li>Burton, D. M. (2010). <em>Elementary Number Theory</em> (ed. ke-7). McGraw-Hill.</li>
  <li>Carmichael, R. D. (1910). Note on a new number theory function. <em>Bulletin of the American Mathematical Society</em>, 16(5), 232–238.</li>
  <li>Conrad, K. (2012). <em>Carmichael numbers and Korselt's criterion</em>. Expository paper, University of Connecticut.</li>
  <li>Crandall, R., &amp; Pomerance, C. (2005). <em>Prime Numbers: A Computational Perspective</em> (ed. ke-2). Springer.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (ed. ke-6). Oxford University Press.</li>
  <li>Korselt, A. (1899). Problème chinois. <em>L'Intermédiaire des Mathématiciens</em>, 6, 142–143.</li>
  <li>Miller, G. L. (1976). Riemann's hypothesis and tests for primality. <em>Journal of Computer and System Sciences</em>, 13(3), 300–317.</li>
  <li>Pomerance, C. (1992). <em>Carmichael numbers</em>. Survey lecture notes, Dartmouth College / University of Georgia.</li>
  <li>Rabin, M. O. (1980). Probabilistic algorithm for testing primality. <em>Journal of Number Theory</em>, 12(1), 128–138.</li>
  <li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (ed. ke-6). Pearson.</li>
  <li>Solovay, R., &amp; Strassen, V. (1977). A fast Monte-Carlo test for primality. <em>SIAM Journal on Computing</em>, 6(1), 84–85.</li>
</ul>
