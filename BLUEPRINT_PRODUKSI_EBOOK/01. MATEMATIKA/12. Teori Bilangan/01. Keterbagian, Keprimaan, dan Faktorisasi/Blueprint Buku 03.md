<h1>Algoritma Euclid dan Identitas Bezout</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 12. Teori Bilangan / 01. Keterbagian, Keprimaan, dan Faktorisasi / Buku 03</p>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Buku 03 membahas algoritma Euclid klasik dan diperluas, teorema Lamé serta analisis langkah terburuk Fibonacci, identitas Bézout, struktur teoritis FPB dan KPK dalam $\mathbb{Z}$, invers modular, persamaan Diophantine linier dasar, algoritma Euclid biner (Stein), serta perluasan ke gelanggang polinomial $F[x]$ dan bilangan bulat Gauss $\mathbb{Z}[i]$. Perhitungan FPB/KPK tingkat sekolah dibahas pada Aritmatika Buku 11, kriptografi faktorisasi RSA pada Aljabar Buku 35, dan algoritma faktorisasi bilangan besar komputasional pada cabang Ilmu Komputer.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (5th ed.). Wiley (Ch. 1.2–1.3, Divisibility &amp; Euclidean Algorithm; Ch. 2.1, Congruences).</li>
  <li><strong>[S2]</strong> Burton, D. M. (2011). <em>Elementary Number Theory</em> (7th ed.). McGraw-Hill (Ch. 2.2–2.5, Division Algorithm, GCD, Euclidean Algorithm, &amp; Linear Diophantine Equations).</li>
  <li><strong>[S3]</strong> Stein, W. A. (2009). <em>Elementary Number Theory: Primes, Congruences, and Secrets</em>. Springer (Ch. 1.1–1.2, Algorithm 1.1.12 Extended Euclid &amp; Modular Inverses).</li>
  <li><strong>[S4]</strong> Knuth, D. E. (1997). <em>The Art of Computer Programming, Vol. 2: Seminumerical Algorithms</em> (3rd ed.). Addison-Wesley (Section 4.5.2, The Greatest Common Divisor &amp; Lamé's Theorem).</li>
</ul>

<details>
<summary><h2>Bab 1: Algoritma Pembagian dan Keterbagian</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi eksistensi dan ketunggalan hasil bagi serta sisa sebelum melangkah ke Euclid.</p>

  <details>
  <summary><h3>A. Relasi keterbagian pada bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti $a \mid b$ dan sifat dasarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu bilangan bulat membagi bilangan bulat lain dengan bukti eksistensial.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $a \mid b \iff \exists k \in \mathbb{Z}$ dengan $b = ak$, sifat refleksif, transitif, dan kombinasi linier. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol $a \mid b$ dibaca '$a$ membagi $b$' dengan $a \ne 0$; $a \nmid b$ berarti tidak ada $k \in \mathbb{Z}$ sedemikian hingga $b=ak$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa $a \ne 0$. 2) Cari bilangan bulat $k = b/a$. 3) Bila $k \in \mathbb{Z}$, simpulkan $a \mid b$; gunakan $a \mid b \land a \mid c \implies a \mid (bx+cy)$ untuk kombinasi linier.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $126 = 9 \times 14$, maka $9 \mid 126$. Karena $9 \mid 18$ dan $9 \mid 27$, maka $9 \mid (5\cdot 18 - 2\cdot 27) = 36$. Latihan: Buktikan jika $7 \mid (3n+2)$ dan $7 \mid (5n+1)$ maka $7 \mid 13$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada domain bilangan bulat $\mathbb{Z}$, bukan bilangan rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan pembuktian invarian FPB pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara notasi relasi $a \mid b$ dan pecahan $a/b$.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip urutan baik (Well-Ordering Principle)</h3></summary>
  <p><strong>Catatan:</strong> Aksioma bahwa setiap himpunan tak kosong bilangan bulat tak negatif memiliki unsur terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai prinsip urutan baik untuk membuktikan eksistensi sisa minimum dan FPB.</p>
  <h4>Poin bahasan</h4>
  <p>Pernyataan WOP, hubungannya dengan induksi matematika, serta penerapannya pada pembuktian eksistensi. Rujukan: [S2] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S \subseteq \mathbb{Z}_{\ge 0}$ dan $S \ne \emptyset$, maka terdapat $m \in S$ sehingga $m \le s$ untuk semua $s \in S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan himpunan $S$ berisi kandidat tak negatif. 2) Tunjukkan $S$ tidak kosong dengan satu saksi eksplisit. 3) Pilih elemen terkecil $m \in S$. 4) Gunakan kontradiksi untuk membuktikan sifat optimal $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a=25, b=7$, himpunan $S = \{25-7q \ge 0 : q \in \mathbb{Z}\} = \{4, 11, 18, 25, 32, \dots\}$ memiliki unsur terkecil $r=4$. Latihan: Tentukan unsur terkecil himpunan $S = \{31-6q \ge 0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada $\mathbb{Z}$ penuh tanpa batas bawah atau pada bilangan riil positif.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membuktikan Algoritma Pembagian dan Identitas Bézout.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa himpunan $S$ benar-benar tak kosong.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Algoritma Pembagian</h3></summary>
  <p><strong>Catatan:</strong> Bukti eksistensi dan ketunggalan $a = bq + r$ dengan $0 \le r \lt  |b|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pasangan tunggal hasil bagi $q$ dan sisa $r$ termasuk untuk bilangan bulat negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Eksistensi via WOP dan ketunggalan via ketidaksamaan $|b||q_1-q_2| = |r_2-r_1| \lt  |b|$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $a \in \mathbb{Z}$ dan $b \in \mathbb{Z}_{\gt 0}$, terdapat tunggal $q, r \in \mathbb{Z}$ dengan $a = bq + r$ dan $0 \le r \lt  b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan nilai lantai $q = \lfloor a/b \rfloor$. 2) Hitung $r = a - bq$. 3) Pastikan $0 \le r \lt  b$. 4) Jika $a \lt  0$, bulatkan $q$ ke bawah agar sisa tetap tak negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a = -37$ dan $b = 8$, dipilih $q = -5$ sehingga $-37 = 8(-5) + 3$ dengan $0 \le 3 \lt  8$. Latihan: Tentukan $(q, r)$ untuk $a = -100$ dan $b = 13$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagi $b$ wajib tak nol; konvensi buku ini menjaga sisa $r$ selalu tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah tunggal berulang di dalam Algoritma Euclid.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $-37 = 8(-4) - 5$ dengan sisa negatif.</p>
  </details>

  <details>
  <summary><h3>D. Pembulatan negatif dan kongruensi awal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sisa Euclidean dengan operator modulo bahasa pemrograman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah kesalahan tanda saat menghitung $a \bmod b$ untuk $a \lt  0$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan pembulatan ke nol (<em>truncation</em>) dan pembulatan ke bawah (<em>floor</em>) pada berbagai bahasa pemrograman. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa Euclidean memenuhi $0 \le r \lt  |b|$, sedangkan sisa <em>truncated</em> bisa bernilai negatif saat $a \lt  0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung sisa bahasa pemrograman $r_{\text{raw}}$. 2) Jika $r_{\text{raw}} \lt  0$, tambahkan $|b|$. 3) Verifikasi hasil akhir $r \in [0, |b|-1]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di C/Java, $-17 \% 5 = -2$; penyesuaian Euclidean memberi $-2 + 5 = 3$, cocok dengan $-17 = 5(-4) + 3$. Latihan: Konversi sisa <em>truncated</em> $-53 \% 9$ ke sisa Euclidean.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi tanda; sistem aritmatika modular dibahas lengkap di Rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan implementasi kode Euclid di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap operator <code>%</code> selalu menghasilkan bilangan non-negatif.</p>
  </details>

  <details>
  <summary><h3>E. Sifat FPB sebagai pembagi persekutuan terbesar</h3></summary>
  <p><strong>Catatan:</strong> Definisi formal $\gcd(a,b)$ dan kondisi kasus tepi $\gcd(a,0)=|a|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan syarat ganda definisi $\gcd(a,b)$ serta menangani bilangan negatif dan nol.</p>
  <h4>Poin bahasan</h4>
  <p>FPB $d = \gcd(a,b)$ harus memenuhi $d \mid a$, $d \mid b$, serta setiap $c$ dengan $c \mid a, c \mid b$ memenuhi $c \le d$. Rujukan: [S2] Ch. 2.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $(a,b) \ne (0,0)$, $\gcd(a,b) = \max\{d \in \mathbb{Z}_{\gt 0} : d \mid a \text{ dan } d \mid b\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ganti nilai negatif dengan $|a|, |b|$. 2) Jika salah satu nol, kembalikan nilai mutlak yang lain. 3) Verifikasi kedua syarat: pembagi bersama dan sifat maksimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\gcd(-18, 24) = \gcd(18, 24) = 6$, dan $\gcd(0, -15) = 15$. Latihan: Jelaskan mengapa $\gcd(0, 0)$ didefinisikan $0$ dalam konvensi keterbagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang latihan daftar faktor tingkat sekolah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sasaran utama komputasi Euclid di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan $\gcd(a, 0) = 0$ atau bernilai negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Algoritma Euclid Klasik</h2></summary>
<p><strong>Catatan:</strong> Konstruksi iteratif dan bukti kebenaran invarian $\gcd(a,b) = \gcd(b, a \bmod b)$.</p>

  <details>
  <summary><h3>A. Lemma invarian Euclid</h3></summary>
  <p><strong>Catatan:</strong> Bukti bahwa himpunan pembagi persekutuan $(a,b)$ identik dengan $(b, a - bq)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa satu langkah pembagian tidak mengubah nilai FPB.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti dua arah: jika $d \mid a$ dan $d \mid b$ maka $d \mid r$; sebaliknya jika $d \mid b$ dan $d \mid r$ maka $d \mid a$. Rujukan: [S1] Ch. 1.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a = bq + r$, berlaku $\gcd(a, b) = \gcd(b, r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tuliskan $r = a - bq$ untuk menunjukkan setiap pembagi $(a,b)$ juga membagi $r$. 2) Tuliskan $a = bq + r$ untuk arah sebaliknya. 3) Simpulkan himpunan pembagi persekutuan kedua pasangan identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $252 = 198 \cdot 1 + 54$, maka $\gcd(252, 198) = \gcd(198, 54) = 18$. Latihan: Tunjukkan himpunan pembagi positif bersama $(48, 18)$ dan $(18, 12)$ sama persis.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $b \ne 0$ di semua gelanggang Euclidean.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti kebenaran algoritma Euclid.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\gcd(a,b)=\gcd(q,r)$ alih-alih $\gcd(b,r)$.</p>
  </details>

  <details>
  <summary><h3>B. Rangkaian pembagian berulang</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan langkah demi langkah Euclid hingga mencapai sisa nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan FPB pasangan bilangan bulat besar secara sistematis tanpa memfaktorkan.</p>
  <h4>Poin bahasan</h4>
  <p>Penulisan tabel $(a_k, b_k, q_k, r_k)$ hingga $r_n = 0$ sehingga FPB sama dengan $r_{n-1}$. Rujukan: [S2] Ch. 2.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan sisa memenuhi $b = r_0 \gt  r_1 \gt  r_2 \gt  \dots \gt  r_{n-1} \gt  r_n = 0$, dan $\gcd(a,b) = r_{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Urutkan pasangan dengan $a \ge b \gt  0$. 2) Bagi $a$ dengan $b$ untuk memperoleh sisa $r$. 3) Geser $(a, b) \leftarrow (b, r)$. 4) Ulangi sampai $r = 0$; sisa tak nol terakhir adalah FPB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(252, 198)$: $252=1\cdot 198+54$; $198=3\cdot 54+36$; $54=1\cdot 36+18$; $36=2\cdot 18+0 \implies \gcd=18$. Latihan: Hitung $\gcd(1071, 462)$ dan catat seluruh hasil bagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan faktorisasi prima; murni operasi pembagian.</p>
  <h4>Keterkaitan</h4>
  <p>Data hasil bagi $q_k$ disimpan untuk substitusi balik Bézout di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil hasil bagi terakhir sebagai FPB alih-alih sisa tak nol terakhir.</p>
  </details>

  <details>
  <summary><h3>C. Bukti penghentian algoritma</h3></summary>
  <p><strong>Catatan:</strong> Mengapa barisan sisa bulat tak negatif yang turun tegas pasti berakhir di nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun argumen terminasi formal memakai Prinsip Urutan Baik.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidaksamaan tegas $r_0 \gt  r_1 \gt  r_2 \gt  \dots \ge 0$ membatasi jumlah langkah maksimal sebesar $b$. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap himpunan tak kosong bilangan bulat tak negatif tidak dapat memuat barisan turun tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat $0 \le r_{k+1} \lt  r_k$ pada tiap iterasi. 2) Simpulkan panjang barisan terbatas oleh $r_0 = b$. 3) Karenanya suatu $r_n$ wajib bernilai $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memulai dari $b=198$, sisa turun $198 \to 54 \to 36 \to 18 \to 0$ dalam 4 langkah, jauh di bawah batas kasar 198. Latihan: Mengapa terminasi gagal jika domain diganti ke $\mathbb{R}$?</p>
  <h4>Batas Cakupan</h4>
  <p>Batas ketat $O(\log b)$ dibahas khusus pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kebenaran parsial menjadi kebenaran total algoritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira terminasi hanya dapat dibuktikan lewat faktorisasi prima.</p>
  </details>

  <details>
  <summary><h3>D. Versi rekursif versus iteratif</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan keterbacaan, penggunaan memori tumpukan, dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih implementasi rekursif atau iteratif sesuai batasan memori dan ukuran bilangan.</p>
  <h4>Poin bahasan</h4>
  <p>Kompleksitas waktu sama $O(\log b)$, tetapi ruang tumpukan rekursif $O(\log b)$ dibandingkan iteratif $O(1)$. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{gcd}(a,b) = a$ jika $b=0$, selain itu $\text{gcd}(b, a \bmod b)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan kasus dasar $b = 0 \to \text{return } |a|$. 2) Untuk iteratif, gunakan <code>while b != 0: a, b = b, a % b</code>. 3) Untuk rekursif, panggil <code>gcd(b, a % b)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(1071, 462)$: iteratif cukup menyimpan 2 variabel di tiap putaran (<code>462,147</code> $\to$ <code>147,21</code> $\to$ <code>21,0</code>), mengembalikan <code>21</code>. Latihan: Gambar jejak tumpukan rekursif untuk $\gcd(89, 55)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis komputasi bilangan raksasa multi-presisi dibahas lanjut di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola dasar untuk versi Extended Euclid di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasang kondisi henti $b = 0$ sehingga terjadi <em>stack overflow</em>.</p>
  </details>

  <details>
  <summary><h3>E. Algoritma Euclid dengan sisa terkecil mutlak</h3></summary>
  <p><strong>Catatan:</strong> Varian yang memilih sisa di rentang $(-b/2, b/2]$ untuk memangkas langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan pembagian sisa terdekat guna mengurangi rata-rata jumlah iterasi.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $r \gt  b/2$, ganti $r' = r - b$ dengan $|r'| \lt  b/2$, sehingga nilai mutlak sisa mengecil lebih cepat. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a = bq' + r'$ dengan $-\frac{b}{2} \lt  r' \le \frac{b}{2}$ dan $\gcd(a,b) = \gcd(b, |r'|)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung sisa biasa $r = a \bmod b$. 2) Jika $r \gt  b/2$, kurangi $b$ agar $|r'|$ kecil. 3) Gunakan $|r'|$ pada langkah berikutnya dan jaga tanda untuk Bézout.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(89, 55)$: biasa $89=1\cdot 55+34$, varian sisa terkecil $89=2\cdot 55-21$, mempercepat terminasi dari 9 ke tepat 5 langkah. Latihan: Jalankan varian ini untuk $(252, 198)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghemat sekitar 30% langkah, tetapi tidak mengubah orde asimtotik $O(\log b)$.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke pecahan lanjut nearest-integer.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda negatif sebelum memanggil langkah berikutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Teorema Lamé dan Kompleksitas Langkah</h2></summary>
<p><strong>Catatan:</strong> Menentukan batas atas eksak jumlah pembagian Euclid menggunakan barisan Fibonacci.</p>

  <details>
  <summary><h3>A. Barisan Fibonacci sebagai kasus terburuk</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pasangan $(F_{n+1}, F_n)$ selalu memiliki semua hasil bagi $q_k = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji dan menjelaskan struktur iterasi maksimum pada bilangan Fibonacci berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $F_{n+1} = 1\cdot F_n + F_{n-1}$ memaksa penyusutan sisa paling lambat yang mungkin. Rujukan: [S2] Ch. 2.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{steps}(F_{n+1}, F_n) = n - 1$ untuk $n \ge 2$ (dengan $F_1=1, F_2=1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari $(F_{n+1}, F_n)$. 2) Setiap pembagian menghasilkan $q_k=1$ dan $r_k=F_{n-k}$. 3) Ulangi hingga pasangan $(2,1)$ berakhir dengan sisa nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(F_8, F_7) = (21, 13)$: langkah menghasilkan sisa $8, 5, 3, 2, 1, 0$, tepat 6 pembagian. Latihan: Tunjukkan $(89, 55)$ memerlukan 9 langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $n=1$ nilai $(1,1)$ selesai dalam 1 langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pondasi pembuktian Teorema Lamé di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengindeks $F_0=0$ sehingga meleset satu langkah.</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah nilai $b$ untuk $k$ langkah</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian induksi bahwa $k$ langkah Euclid menuntut $b \ge F_{k+1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan batas bawah ukuran masukan minimum agar Euclid membutuhkan $k$ langkah.</p>
  <h4>Poin bahasan</h4>
  <p>Jika algoritma memerlukan $k$ langkah, maka $r_{k-1} \ge 1 = F_2$, $r_{k-2} \ge 2 = F_3$, hingga $b = r_0 \ge F_{k+1}$. Rujukan: [S1] Ch. 1.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$k \text{ langkah} \implies b \ge F_{k+1}$ dan $a \ge F_{k+2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $r_k = 0$ dan $r_{k-1} \ge 1$. 2) Gunakan $q_i \ge 1$ pada $r_{i-1} = q_i r_i + r_{i+1} \ge r_i + r_{i+1}$. 3) Bandingkan dengan rekurensi Fibonacci via induksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Agar Euclid perlu 5 langkah, pasangan terkecil adalah $(13, 8)$ karena $F_6 = 8$ dan $F_7 = 13$. Latihan: Tentukan pasangan bilangan terkecil yang butuh tepat 7 langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan langkah dihitung mulai $r_1 = a \bmod b$ dengan $a \gt  b \gt  0$.</p>
  <h4>Keterkaitan</h4>
  <p>Dibalik secara logaritmik menjadi batas atas Lamé.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $q_i$ boleh bernilai 0 pada pembagian dengan $a \gt  b$.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Lamé (1844)</h3></summary>
  <p><strong>Catatan:</strong> Batas atas langkah Euclid tidak melebihi $5$ kali jumlah digit desimal $b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir jumlah maksimum pembagian Euclid dari panjang digit desimal bilangan terkecil.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan batas $F_{k+1} \ge \phi^{k-1}$ dengan $\phi = (1+\sqrt{5})/2$ dan $\log_{10}(\phi) \approx 0{,}20899 \gt  1/5$. Rujukan: [S4] Sec. 4.5.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{steps}(a, b) \le 5 \cdot d(b)$, dengan $d(b) = \lfloor \log_{10} b \rfloor + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah digit desimal $d = d(b)$. 2) Kalikan dengan 5 untuk memperoleh batas kasar Lamé. 3) Untuk batas lebih tajam, gunakan $k \le \lfloor \log_\phi(\sqrt{5} b) \rfloor$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $b$ sepanjang 100 digit desimal, Euclid pasti selesai dalam paling banyak 500 langkah pembagian. Latihan: Bandingkan batas $5d$ dengan jumlah langkah aktual $(987, 610)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan batas terburuk; rata-rata langkah jauh lebih kecil (sekitar $0{,}84 \ln b$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin efisiensi kriptografi kunci besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jumlah digit $a$ (yang besar) alih-alih $b$ (yang kecil).</p>
  </details>

  <details>
  <summary><h3>D. Kompleksitas bit untuk bilangan besar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jumlah pembagian $O(\log b)$ dari total biaya operasi bit $O((\log a)(\log b))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung biaya komputasi nyata saat bilangan memiliki ribuan bit.</p>
  <h4>Poin bahasan</h4>
  <p>Pada setiap pembagian, biaya operasi pembagian <em>schoolbook</em> sebanding dengan kuadrat panjang kata, atau secara kumulatif $O(n^2)$ untuk $n$-bit. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{bit}}(a,b) = O\bigl(\log a \cdot \log b\bigr)$ (pembagian sekolah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung panjang bit $n = \lceil \log_2 a \rceil$. 2) Kalikan jumlah iterasi $O(n)$ dengan biaya pengurangan bit rata-rata. 3) Catat bahwa biaya total kuadratik, bukan kubik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua bilangan 2048-bit (RSA), jumlah langkah sekitar 1.200 dan operasi bit tetap selesai di bawah 1 milidetik. Latihan: Bandingkan rasio waktu saat panjang bit digandakan dari 1024 ke 2048.</p>
  <h4>Batas Cakupan</h4>
  <p>Varian <em>half-GCD</em> subkuadratik $O(M(n)\log n)$ berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bilangan dengan algoritma komputasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $O(\log b)$ berarti waktu berjalan selalu linear terhadap jumlah bit.</p>
  </details>

  <details>
  <summary><h3>E. Rata-rata langkah dan konstanta Porter/Dixon</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan singkat perilaku tipikal Euclid pada pasangan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mengapa performa nyata Euclid jauh lebih cepat dibanding kasus terburuk Fibonacci.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Heilbronn–Dixon menyatakan jumlah langkah rata-rata mendekati $\frac{12 \ln 2}{\pi^2} \ln b \approx 0{,}8427 \ln b$. Rujukan: [S4] Sec. 4.5.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[\text{steps}] \approx \frac{12 \ln 2}{\pi^2} \ln b \approx 1{,}9405 \log_{10} b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\log_{10} b$. 2) Kalikan $1{,}9405$ untuk taksiran rata-rata. 3) Bandingkan dengan batas Lamé $5\log_{10} b$ (rasio sekitar $39\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bilangan 100 digit, rata-rata langkah Euclid hanya sekitar 194, bukan 500. Latihan: Estimasi rata-rata langkah untuk bilangan 50 digit.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap konstanta Porter melibatkan teori ergodik pecahan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran batas terburuk dengan perilaku tipikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan konstanta rata-rata dengan kasus terburuk Lamé.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan efisiensi terhadap metode pemfaktoran</h3></summary>
  <p><strong>Catatan:</strong> Kontras waktu eksponensial faktorisasi prima dengan waktu polinomial Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa Euclid tetap cepat meski faktorisasi tak terjangkau.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian percobaan butuh $O(\sqrt{b})$ langkah, sedangkan Euclid hanya $O(\log b)$. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\sqrt{b}}{\log_2 b} \to \infty$ secara eksponensial terhadap panjang bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $b \approx 10^{18}$. 2) Hitung perkiraan langkah <em>trial division</em> $\sqrt{b} \approx 10^9$. 3) Bandingkan dengan batas Lamé $5 \cdot 19 = 95$ langkah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua bilangan 18 digit, faktorisasi percobaan butuh miliaran cek, Euclid selesai kurang dari 95 pembagian. Latihan: Hitung selisih orde untuk bilangan 30 digit.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan asimtotik dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan praktis FPB dipakai di seluruh kriptografi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajar siswa mencari FPB bilangan besar dengan pohon faktor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Identitas Bézout dan Algoritma Euclid Diperluas</h2></summary>
<p><strong>Catatan:</strong> Menyatakan FPB sebagai kombinasi linier bulat $ax + by = \gcd(a,b)$.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti Identitas Bézout</h3></summary>
  <p><strong>Catatan:</strong> Eksistensi koefisien bulat $x, y$ sehingga $ax + by = \gcd(a,b)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa $\gcd(a,b)$ adalah bilangan bulat positif terkecil dari himpunan kombinasi linier $ax+by$.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi $S = \{ax+by \gt  0 : x,y \in \mathbb{Z}\}$ dan pemakaian WOP serta Algoritma Pembagian. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d = \gcd(a,b) = \min\{ax + by \gt  0 : x, y \in \mathbb{Z}\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan $S \ne \emptyset$. 2) Ambil elemen terkecil $d = ax_0 + by_0$. 3) Buktikan $d \mid a$ dan $d \mid b$ lewat sisa pembagian (jika $r \gt  0$, maka $r \in S$ kontradiksi). 4) Tunjukkan setiap pembagi bersama membagi $d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(252, 198)$, kombinasi linier positif terkecil adalah $252(4) + 198(-5) = 1008 - 990 = 18 = \gcd(252, 198)$. Latihan: Verifikasi $1071(3) + 462(-7) = -21$ sehingga $1071(-3)+462(7)=21$.</p>
  <h4>Batas Cakupan</h4>
  <p>Koefisien $(x,y)$ tidak tunggal; karakterisasi penuh dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Teorema paling sentral dalam seluruh teori keterbagian.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien Bézout $(x,y)$ bersifat tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi mundur (<em>back-substitution</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengonstruksi pasangan $(x,y)$ dengan membalik persamaan sisa Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan koefisien Bézout eksplisit dari jejak pembagian klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap persamaan sisa $r_k = r_{k-2} - q_k r_{k-1}$ disubstitusikan mundur mulai dari baris FPB. Rujukan: [S2] Ch. 2.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d = r_{n-1} = r_{n-3} - q_{n-1} r_{n-2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isolasi sisa di setiap baris Euclid. 2) Mulai dari baris $d = r_{n-1}$. 3) Ganti sisa terbesar yang muncul dengan ekspresi dari baris di atasnya. 4) Kelompokkan koefisien $a$ dan $b$ di tiap langkah hingga selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $252=1\cdot 198+54$, $198=3\cdot 54+36$, $54=1\cdot 36+18$: $18 = 54 - 1(198-3\cdot 54) = 4\cdot 54 - 198 = 4(252-198) - 198 = 4(252) - 5(198)$. Latihan: Cari $(x,y)$ untuk $1071x + 462y = 21$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentan salah aljabar bila tidak dikerjakan dalam tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada perhitungan manual dan verifikasi ujian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan koefisien hasil bagi langsung alih-alih sisa.</p>
  </details>

  <details>
  <summary><h3>C. Metode tabel maju (Extended Euclidean Algorithm)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga invarian $r_i = a x_i + b y_i$ secara iteratif dalam satu kali jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\gcd(a,b)$ sekaligus $(x,y)$ tanpa menyimpan seluruh sejarah pembagian.</p>
  <h4>Poin bahasan</h4>
  <p>Inisiasi $(r_0,x_0,y_0)=(a,1,0)$ dan $(r_1,x_1,y_1)=(b,0,1)$, lalu perbarui dengan pengali $q_i = \lfloor r_{i-1}/r_i \rfloor$. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$x_{i+1} = x_{i-1} - q_i x_i, \quad y_{i+1} = y_{i-1} - q_i y_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Siapkan baris 0: $(a, 1, 0)$ dan baris 1: $(b, 0, 1)$. 2) Hitung $q = r_{i-1} // r_i$. 3) Kurangkan baris $i-1$ dengan $q$ kali baris $i$. 4) Berhenti saat $r=0$; baris tepat sebelumnya memberi $(d, x, y)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(252,198)$: baris 2 $(54,1,-1)$; baris 3 $(36,-3,4)$; baris 4 $(18,4,-5)$; baris 5 $(0,\dots)$ $\implies 4(252)-5(198)=18$. Latihan: Susun tabel maju untuk $(17, 43)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jauh lebih hemat memori $O(1)$ dibanding substitusi mundur.</p>
  <h4>Keterkaitan</h4>
  <p>Algoritma standar industri untuk invers modular.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah urutan indeks atau tanda minus saat memperbarui $x_{i+1}$.</p>
  </details>

  <details>
  <summary><h3>D. Bézout untuk tiga atau lebih bilangan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas identitas menjadi $\sum_{i=1}^k a_i x_i = \gcd(a_1,\dots,a_k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari kombinasi linier bulat untuk tiga bilangan bulat atau lebih.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat asosiatif $\gcd(a,b,c) = \gcd(\gcd(a,b), c)$ memungkinkan penerapan Euclid berantai. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a_1, a_2, \dots, a_k) = \gcd\bigl(\gcd(a_1,\dots,a_{k-1}), a_k\bigr)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $d_{12} = \gcd(a_1,a_2)$ beserta $a_1 u + a_2 v = d_{12}$. 2) Hitung $d = \gcd(d_{12}, a_3)$ beserta $d_{12} w + a_3 z = d$. 3) Kalikan $w$ ke $u$ dan $v$ untuk koefisien akhir $(wu, wv, z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(6, 10, 15)$: $\gcd(6,10)=2=6(2)+10(-1)$, lalu $\gcd(2,15)=1=2(8)+15(-1)=6(16)+10(-8)+15(-1)$. Latihan: Cari kombinasi bulat $12x + 18y + 25z = 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan bahwa sepasang demi sepasang tidak perlu koprima agar ketiganya koprima.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka analisis himpunan bilangan koprima mutual.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\gcd(a,b,c)=1$ menuntut $\gcd(a,b)=1$.</p>
  </details>

  <details>
  <summary><h3>E. Karakterisasi bilangan koprima</h3></summary>
  <p><strong>Catatan:</strong> Ekuivalensi $\gcd(a,b)=1 \iff \exists x,y \in \mathbb{Z}$ dengan $ax + by = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan eksistensi kombinasi bernilai 1 sebagai syarat cukup dan perlu kekoprimaan.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak cukup $ax+by=d$ untuk menyimpulkan $d=\gcd(a,b)$, kecuali saat $d=1$. Rujukan: [S2] Ch. 2.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a,b) = 1 \iff \exists x, y \in \mathbb{Z},\; ax + by = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk arah maju, terapkan langsung Identitas Bézout. 2) Untuk arah balik, misalkan $d=\gcd(a,b)$; karena $d \mid a$ dan $d \mid b$, maka $d \mid (ax+by)=1 \implies d=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n$ dan $n+1$: $1(n+1) + (-1)n = 1$, sehingga dua bilangan berurutan selalu koprima. Latihan: Buktikan $\gcd(2k+1, 3k+1) = 1$ untuk setiap $k \in \mathbb{Z}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati: $ax+by=6$ hanya menjamin $\gcd(a,b) \mid 6$, belum tentu sama dengan $6$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembuktian Lemma Euclid di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\gcd(a,b) = d$ hanya dari persamaan $ax+by=d$ saat $d \gt  1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Lemma Euclid dan Konsekuensi Teoritis</h2></summary>
<p><strong>Catatan:</strong> Menurunkan pilar utama Teorema Dasar Aritmatika dari Identitas Bézout.</p>

  <details>
  <summary><h3>A. Lemma Euclid Umum</h3></summary>
  <p><strong>Catatan:</strong> Jika $a \mid bc$ dan $\gcd(a,b)=1$, maka $a \mid c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat keterbagian silang dengan memanfaatkan koefisien Bézout.</p>
  <h4>Poin bahasan</h4>
  <p>Tulis $ax+by=1$, kalikan dengan $c$ menghasilkan $acx + bcy = c$, lalu gunakan $a \mid acx$ dan $a \mid bcy$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a \mid bc \land \gcd(a,b) = 1 \implies a \mid c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan Bézout pada $\gcd(a,b)=1$ untuk memperoleh $ax+by=1$. 2) Kalikan kedua ruas dengan $c$. 3) Tunjukkan $a$ membagi kedua suku ruas kiri sehingga $a \mid c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $7 \mid 15n$, karena $\gcd(7,15)=1$, maka $7 \mid n$. Sebaliknya $6 \mid 3\cdot 4$ tetapi $6 \nmid 3$ dan $6 \nmid 4$ karena $\gcd(6,3)=3 \ne 1$. Latihan: Buktikan jika $p$ prima dan $p \mid ab$, maka $p \mid a$ atau $p \mid b$.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat $\gcd(a,b)=1$ mutlak dan tidak boleh dihilangkan.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan ketunggalan faktorisasi prima.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan $a \mid bc \implies a \mid b$ atau $a \mid c$ untuk $a$ komposit.</p>
  </details>

  <details>
  <summary><h3>B. Hukum pencoretan kongruensi awal</h3></summary>
  <p><strong>Catatan:</strong> Kapan $ca \equiv cb \pmod m$ boleh disederhanakan menjadi $a \equiv b \pmod m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan keterbagian dengan faktor persekutuan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Secara umum, $ca \equiv cb \pmod m \iff a \equiv b \pmod{m / \gcd(c, m)}$. Rujukan: [S2] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$m \mid c(a-b) \implies \frac{m}{\gcd(c,m)} \mid (a-b)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah kongruensi ke bentuk $m \mid c(a-b)$. 2) Bagi $m$ dan $c$ dengan $d=\gcd(c,m)$. 3) Terapkan Lemma Euclid karena $m/d$ dan $c/d$ koprima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $6a \equiv 6b \pmod{10}$, karena $\gcd(6,10)=2$, disimpulkan $a \equiv b \pmod 5$ (bukan mod 10). Latihan: Sederhanakan $12x \equiv 18 \pmod{30}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian sistem kongruensi dibahas penuh pada Rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan peran langsung Lemma Euclid dalam aljabar modular.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor bersama tanpa membagi modulus dengan $\gcd(c,m)$.</p>
  </details>

  <details>
  <summary><h3>C. Keterbagian oleh dua bilangan koprima</h3></summary>
  <p><strong>Catatan:</strong> Jika $a \mid n$ dan $b \mid n$ dengan $\gcd(a,b)=1$, maka $ab \mid n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan syarat keterbagian simultan secara sah.</p>
  <h4>Poin bahasan</h4>
  <p>Dari $n=ak$ dan $b \mid ak$ dengan $\gcd(a,b)=1$, Lemma Euclid memberi $b \mid k$, sehingga $ab \mid n$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a \mid n \land b \mid n \land \gcd(a,b) = 1 \implies ab \mid n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kedua pembagi saling koprima. 2) Substitusi $n = ak$. 3) Terapkan Lemma Euclid pada $b \mid ak$. 4) Simpulkan $n = abt$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan yang habis dibagi $3$ dan $8$ pasti habis dibagi $24$ karena $\gcd(3,8)=1$. Namun habis dibagi $4$ dan $6$ hanya menjamin habis dibagi $12$, bukan $24$. Latihan: Tentukan syarat gabungan keterbagian oleh $6$ dan $10$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika tidak koprima, hasil yang benar adalah $\operatorname{lcm}(a,b) \mid n$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam penyusunan uji keterbagian bilangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua pembagi yang tidak koprima.</p>
  </details>

  <details>
  <summary><h3>D. Bukti sifat koprima terhadap hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Jika $\gcd(a,b)=1$ dan $\gcd(a,c)=1$, maka $\gcd(a,bc)=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekekalan sifat koprima di bawah operasi perkalian.</p>
  <h4>Poin bahasan</h4>
  <p>Kalikan dua identitas Bézout $(ax+by)(au+cv) = 1$ sehingga menghasilkan $a(\dots) + bc(yv) = 1$. Rujukan: [S2] Ch. 2.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a,b)=1 \land \gcd(a,c)=1 \implies \gcd(a,bc)=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $ax+by=1$ dan $au+cv=1$. 2) Kalikan kedua persamaan. 3) Faktorkan $a$ dari tiga suku pertama, sisakan suku $bc(yv)$. 4) Simpulkan $\gcd(a,bc)=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $\gcd(5,6)=1$ dan $\gcd(5,11)=1$, maka otomatis $\gcd(5, 66)=1$. Latihan: Gunakan induksi untuk membuktikan $\gcd(a,b)=1 \implies \gcd(a^m, b^n)=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika tanda perkalian diganti penjumlahan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada bukti multiplikativitas fungsi Euler $\varphi(n)$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\gcd(a,b+c)=1$ dari $\gcd(a,b)=\gcd(a,c)=1$.</p>
  </details>

  <details>
  <summary><h3>E. Sifat multiplikatif $\gcd(ma, mb) = m\gcd(a,b)$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan perilaku homogenitas positif FPB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengeluarkan faktor skala positif dari dalam operasi $\gcd$ untuk menyederhanakan hitungan.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan karakterisasi Bézout minimal: $\min\{max+mby \gt  0\} = m \min\{ax+by \gt  0\}$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(ma, mb) = |m|\gcd(a, b), \quad m \in \mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Faktorkan $|m|$ keluar dari $ma$ dan $mb$. 2) Hitung $\gcd(a,b)$ yang jauh lebih kecil. 3) Kalikan kembali dengan $|m|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\gcd(2520, 1980) = 10\cdot\gcd(252, 198) = 10\cdot 18 = 180$. Latihan: Buktikan bahwa $\gcd(a/d, b/d) = 1$ untuk $d = \gcd(a,b)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila $m$ negatif, wajib diambil $|m|$ agar hasil tetap positif.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penyederhanaan pecahan ke bentuk paling sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil nilai mutlak ketika mengeluarkan faktor negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Persamaan Diophantine Linier Dasar</h2></summary>
<p><strong>Catatan:</strong> Menyelesaikan $ax + by = c$ secara menyeluruh melalui Identitas Bézout.</p>

  <details>
  <summary><h3>A. Syarat eksistensi solusi bulat</h3></summary>
  <p><strong>Catatan:</strong> Persamaan $ax + by = c$ punya solusi bulat jika dan hanya jika $\gcd(a,b) \mid c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa keberadaan solusi sebelum memulai perhitungan Extended Euclid.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema eksistensi ini langsung menghubungkan solvable/unsolvable dengan sisa $c \bmod d$. Rujukan: [S2] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\exists x,y \in \mathbb{Z},\; ax+by=c \iff \gcd(a,b) \mid c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $d = \gcd(a,b)$. 2) Cek apakah $c \bmod d = 0$. 3) Jika tidak, hentikan karena tidak ada solusi bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$12x + 18y = 25$ tidak punya solusi bulat karena $\gcd(12,18)=6 \nmid 25$, sedangkan $12x+18y=30$ punya solusi karena $6 \mid 30$. Latihan: Periksa eksistensi solusi $21x + 35y = 140$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan Diophantine kuadratik/nonlinier ada di Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung pertama dari Identitas Bézout.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari solusi tanpa memeriksa $\gcd(a,b) \mid c$.</p>
  </details>

  <details>
  <summary><h3>B. Menemukan satu solusi partikular $(x_0, y_0)$</h3></summary>
  <p><strong>Catatan:</strong> Menskalakan koefisien Bézout dengan faktor $c/d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah solusi $au+bv=d$ menjadi solusi $ax_0+by_0=c$.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $au+bv=d$, maka $x_0 = u(c/d)$ dan $y_0 = v(c/d)$. Rujukan: [S2] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$x_0 = u \cdot \frac{c}{d}, \quad y_0 = v \cdot \frac{c}{d}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan Extended Euclid untuk memperoleh $au + bv = d$. 2) Hitung pengali bulat $k = c/d$. 3) Kalikan $(u, v)$ dengan $k$ untuk memperoleh $(x_0, y_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $4(252) - 5(198) = 18$, untuk $252x+198y=54$ ($k=3$), diperoleh $(x_0, y_0) = (12, -15)$. Latihan: Cari satu solusi partikular $1071x + 462y = 63$.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi partikular tidak tunggal; ini hanya titik jangkar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan solusi umum di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien Bézout dengan $c/d$.</p>
  </details>

  <details>
  <summary><h3>C. Bentuk solusi umum berparameter $t$</h3></summary>
  <p><strong>Catatan:</strong> Karakterisasi seluruh tak hingga banyaknya solusi bulat melalui parameter $t \in \mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan seluruh himpunan solusi tanpa ada satu pun yang terlewat.</p>
  <h4>Poin bahasan</h4>
  <p>Dari $a(x-x_0) = -b(y-y_0)$ dan Lemma Euclid pada $(a/d, b/d)$, muncul pergeseran periodik. Rujukan: [S2] Ch. 2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$x = x_0 + \frac{b}{d}t, \quad y = y_0 - \frac{a}{d}t, \quad t \in \mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung langkah $dx = b/d$ dan $dy = a/d$. 2) Pastikan tanda $dx$ dan $dy$ berlawanan. 3) Substitusi balik ke $ax+by$ untuk mengonfirmasi $c$ konstan untuk semua $t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $252x+198y=54$ ($d=18, b/d=11, a/d=14$): $x=12+11t, y=-15-14t$. Cek $t=-1$: $x=1, y=-1 \implies 252-198=54$. Latihan: Tulis solusi umum $6x+10y=14$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika $a$ dan $b$ berbeda tanda, tetap jaga agar $ax+by$ konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan cara sistematis menghitung solusi terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $b$ dan $a$ penuh alih-alih $b/d$ dan $a/d$.</p>
  </details>

  <details>
  <summary><h3>D. Mencari solusi positif atau terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang nilai parameter $t$ yang memenuhi $x \gt  0$ dan $y \gt  0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung banyak solusi bulat positif dari persamaan linier dua variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Mengubah dua pertidaksamaan $x_0 + (b/d)t \gt  0$ dan $y_0 - (a/d)t \gt  0$ menjadi interval tertutup bagi $t$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$-\frac{x_0 d}{b} \lt  t \lt  \frac{y_0 d}{a}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun dua pertidaksamaan linear dalam $t$. 2) Selesaikan batas bawah dan atas untuk $t$. 3) Ambil semua bilangan bulat $t$ di dalam interval (perhatikan tanda $\lt $ vs $\le$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $5x + 7y = 100$ (solusi $(20,0)$): $x=20-7t \gt  0 \implies t \le 2$, $y=5t \gt  0 \implies t \ge 1$; ada 2 solusi positif: $(13,5)$ dan $(6,10)$. Latihan: Hitung jumlah solusi tak negatif $3x+5y=50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berhati-hati membedakan 'positif' ($\gt 0$) dengan 'tak negatif' ($\ge 0$).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bilangan dengan masalah koin/kombinatorika.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membulatkan batas pecahan saat mencari integer $t$.</p>
  </details>

  <details>
  <summary><h3>E. Masalah Frobenius dua koin</h3></summary>
  <p><strong>Catatan:</strong> Mengapa nilai terbesar yang tak dapat dibentuk dari $ax+by$ ($x,y \ge 0$) adalah $ab - a - b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas tepat representasi non-negatif dua bilangan koprima.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk $\gcd(a,b)=1$, setiap $n \gt  ab - a - b$ dapat ditulis $ax+by$ dengan $x,y \ge 0$. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g(a, b) = ab - a - b$ untuk $\gcd(a,b)=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $a,b$ koprima. 2) Hitung $ab - a - b$ sebagai nilai terbesar yang mustahil. 3) Buktikan dengan mereduksi solusi umum ke rentang $0 \le x \lt  b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan koin $5$ dan $7$, nilai terbesar yang tak dapat dibentuk adalah $35-5-7=23$; setiap nilai $\ge 24$ pasti dapat dibentuk. Latihan: Tentukan bilangan terbesar yang tak dapat dibentuk dari koin $8$ dan $11$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup hanya berlaku untuk dua koin ($k=2$).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik batas ekstrem solusi non-negatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $ab - a - b$ berlaku bila $\gcd(a,b) \gt  1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Struktur Teoritis FPB dan KPK</h2></summary>
<p><strong>Catatan:</strong> Sifat aljabar kisi keterbagian $(\mathbb{Z}_{\gt 0}, \mid)$ beserta identitas $\gcd \cdot \operatorname{lcm}$.</p>

  <details>
  <summary><h3>A. Definisi universal FPB dan KPK</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $\gcd$ sebagai batas bawah terbesar (<em>infimum</em>) dan $\operatorname{lcm}$ sebagai batas atas terkecil (<em>supremum</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memandang FPB dan KPK sebagai operasi kisi, bukan sekadar prosedur hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Pada poset $(\mathbb{Z}_{\gt 0}, \mid)$, $d = \gcd(a,b) \iff d\mid a, d\mid b$ dan $(c\mid a \land c\mid b \implies c\mid d)$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a,b) = \inf_{\mid}(a,b), \qquad \operatorname{lcm}(a,b) = \sup_{\mid}(a,b)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan $\gcd$ memenuhi definisi universal menggunakan Bézout. 2) Nyatakan sifat dual untuk $\operatorname{lcm}$. 3) Manfaatkan sifat universal untuk membuktikan identitas aljabar tanpa faktorisasi prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a=12, b=18$, setiap pembagi bersama ($1,2,3,6$) membagi $6$, dan $36$ membagi setiap kelipatan bersama ($36,72,108,\dots$). Latihan: Buktikan $\gcd(a,b)=\gcd(b,a)$ langsung dari definisi universal.</p>
  <h4>Batas Cakupan</h4>
  <p>Memandang dari sudut pandang aljabar, bukan sekadar aritmatika sekolah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke gelanggang PID di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'terbesar' harus selalu diukur dengan urutan biasa $\le$.</p>
  </details>

  <details>
  <summary><h3>B. Teorema $\gcd(a,b)\cdot\operatorname{lcm}(a,b) = |ab|$</h3></summary>
  <p><strong>Catatan:</strong> Bukti lengkap tanpa bergantung pada eksponen prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas fundamental antara FPB dan KPK dua bilangan.</p>
  <h4>Poin bahasan</h4>
  <p>Tunjukkan $m = ab/d$ adalah kelipatan bersama, lalu gunakan Lemma Euclid untuk membuktikan $m \mid M$ bagi setiap kelipatan bersama $M$. Rujukan: [S2] Ch. 2.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a, b) \cdot \operatorname{lcm}(a, b) = |ab|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $d = \gcd(a,b)$ dengan Euclid. 2) Bagi salah satu bilangan dulu: $(a/d)\cdot b$ agar menghindari <em>overflow</em>. 3) Verifikasi hasil tetap tepat sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a=24, b=36$: $d=12$, sehingga $\operatorname{lcm}(24,36) = (24/12)\cdot 36 = 72$, dan $12 \cdot 72 = 864 = 24 \cdot 36$. Latihan: Hitung $\operatorname{lcm}(252, 198)$ menggunakan FPB dari Bab 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk <strong>dua</strong> bilangan ($k=2$); gagal untuk tiga bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada algoritma efisien komputasi KPK.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan $\gcd(a,b,c)\operatorname{lcm}(a,b,c) = abc$ untuk tiga bilangan.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa rumus hasil kali gagal untuk $k \ge 3$</h3></summary>
  <p><strong>Catatan:</strong> Contoh tandingan dan rumus inklusi-eksklusi eksponen prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara tepat hubungan $\gcd$ dan $\operatorname{lcm}$ pada tiga bilangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada tiga bilangan berlaku $\operatorname{lcm}(a,b,c) = \frac{abc \cdot \gcd(a,b,c)}{\gcd(a,b)\gcd(b,c)\gcd(a,c)}$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\max(x,y,z) = x+y+z - \min(x,y) - \min(y,z) - \min(x,z) + \min(x,y,z)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji dengan $(a,b,c)=(2,4,8)$ atau $(6,10,15)$. 2) Bandingkan $abc$ dengan $\gcd \cdot \operatorname{lcm}$. 3) Gunakan identitas tiga himpunan inklusi-eksklusi pada eksponen tiap prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(6,10,15)$: $\gcd=1, \operatorname{lcm}=30$, tetapi $abc=900 \ne 30$. Dengan koreksi: $900 \cdot 1 / (2\cdot 5\cdot 3) = 30$. Latihan: Verifikasi rumus koreksi pada $(12, 18, 30)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mengira kegagalan hanya karena tidak koprima.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan fatal saat bekerja dengan banyak modulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\operatorname{lcm}(a,b,c)$ sebagai $abc/\gcd(a,b,c)$.</p>
  </details>

  <details>
  <summary><h3>D. Sifat distributif $\gcd$ dan $\operatorname{lcm}$</h3></summary>
  <p><strong>Catatan:</strong> Bukti hukum distributif pada kisi keterbagian bilangan bulat positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan ekspresi campuran FPB dan KPK dengan hukum distributif.</p>
  <h4>Poin bahasan</h4>
  <p>Eksponen prima memenuhi $\min(x, \max(y,z)) = \max(\min(x,y), \min(x,z))$. Rujukan: [S1] Ch. 1.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a, \operatorname{lcm}(b,c)) = \operatorname{lcm}(\gcd(a,b), \gcd(a,c))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sembarang prima $p$ dan nyatakan valuasi $p$-adiknya $(x,y,z)$. 2) Cek identitas min-max secara terpisah. 3) Tarik kesimpulan kesetaraan kedua bilangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(a,b,c)=(12,18,20)$: $\gcd(12, 180)=12$, dan $\operatorname{lcm}(\gcd(12,18),\gcd(12,20))=\operatorname{lcm}(6,4)=12$. Latihan: Verifikasi sifat distributif dual untuk $\operatorname{lcm}(a,\gcd(b,c))$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum ini istimewa untuk kisi distributif seperti $(\mathbb{Z}_{\gt 0}, \mid)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke aljabar Boolean dan kisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara sifat distributif dan asosiatif.</p>
  </details>

  <details>
  <summary><h3>E. FPB dan KPK pada valuasi $p$-adik</h3></summary>
  <p><strong>Catatan:</strong> Menulis $v_p(\gcd(a,b)) = \min(v_p(a), v_p(b))$ dan $v_p(\operatorname{lcm}(a,b)) = \max(v_p(a), v_p(b))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan pembuktian kisi menjadi ketidaksamaan sederhana pada eksponen.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi valuasi $p$-adik membuat pembuktian hubungan $\gcd$-$\operatorname{lcm}$ menjadi ringkas dan bebas kasus. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a,b) = \prod_p p^{\min(v_p(a), v_p(b))}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan $v_p(n)$ sebagai pangkat tertinggi prima $p$ yang membagi $n$. 2) Terapkan $\min$ untuk FPB dan $\max$ untuk KPK. 3) Manfaatkan $\min(x,y)+\max(x,y)=x+y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $a=2^3\cdot 3^1, b=2^1\cdot 3^2$: $\min=(1,1) \to 6$, $\max=(3,2) \to 72$. Latihan: Buktikan $\gcd(a^k, b^k) = \gcd(a,b)^k$ menggunakan valuasi $p$-adik.</p>
  <h4>Batas Cakupan</h4>
  <p>Valuasi efektif untuk bukti teoritis, bukan untuk menghitung FPB bilangan raksasa.</p>
  <h4>Keterkaitan</h4>
  <p>Alat standar pada buku teori bilangan modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membandingkan $\min$ dan $\max$ saat salah satu eksponen nol.</p>
  </details>

  <details>
  <summary><h3>F. FPB dari bilangan berpola khusus</h3></summary>
  <p><strong>Catatan:</strong> Identitas $\gcd(a^m-1, a^n-1) = a^{\gcd(m,n)}-1$ dan $\gcd(F_m, F_n) = F_{\gcd(m,n)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan FPB bilangan raksasa berstruktur eksponensial atau rekursif tanpa menghitung nilainya.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat invarian Euclid bekerja langsung pada eksponen $m$ dan $n$. Rujukan: [S2] Ch. 2.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a^m-1, a^n-1) = a^{\gcd(m,n)}-1 \quad (a \ge 2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan $a^m-1 = (a^n-1)Q + (a^{m \bmod n}-1)$. 2) Jalankan Algoritma Euclid pada pasangan eksponen $(m, n)$. 3) Hentikan saat salah satu eksponen nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\gcd(2^{12}-1, 2^{18}-1) = 2^{\gcd(12,18)}-1 = 2^6 - 1 = 63$. Latihan: Hitung $\gcd(F_{12}, F_{18})$ tanpa menguraikan $F_{18}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan beda tanda untuk $\gcd(a^m+1, a^n-1)$.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh dramatis kekuatan lemma Euclid di luar angka biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai $2^{18}-1$ terlebih dahulu sebelum membagi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Invers Modular melalui Extended Euclid</h2></summary>
<p><strong>Catatan:</strong> Eksistensi, ketunggalan, dan perhitungan cepat $a^{-1} \bmod m$.</p>

  <details>
  <summary><h3>A. Definisi dan syarat eksistensi invers modular</h3></summary>
  <p><strong>Catatan:</strong> Bilangan $a$ punya invers modulo $m$ jika dan hanya jika $\gcd(a,m)=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu elemen memiliki invers perkalian di $\mathbb{Z}/m\mathbb{Z}$.</p>
  <h4>Poin bahasan</h4>
  <p>Kongruensi $ax \equiv 1 \pmod m$ ekuivalen dengan persamaan Bézout $ax + my = 1$. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\exists x,\; ax \equiv 1 \pmod m \iff \gcd(a, m) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $d = \gcd(a, m)$. 2) Bila $d = 1$, invers ada dan tunggal modulo $m$. 3) Bila $d \gt  1$, nyatakan tidak punya invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$17$ punya invers mod $43$ karena $\gcd(17,43)=1$, sedangkan $14$ tak punya invers mod $21$ karena $\gcd(14,21)=7$. Latihan: Daftar semua elemen yang punya invers modulo $12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Euler/Fermat sebagai alternatif hitung dibahas di Rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi kriptografi paling penting dari Extended Euclid.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari invers mod $m$ padahal $a$ dan $m$ tidak koprima.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung $a^{-1} \bmod m$ dengan tabel maju</h3></summary>
  <p><strong>Catatan:</strong> Mengambil koefisien $x$ dari $ax + my = 1$ lalu mereduksinya ke $[0, m-1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung invers modular secara cepat dan bebas salah hitung.</p>
  <h4>Poin bahasan</h4>
  <p>Reduksi $x \bmod m$ selalu memberi wakil kanonik positif. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$ax + my = 1 \implies a^{-1} \equiv x \pmod m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan Extended Euclid untuk $(a, m)$. 2) Pastikan FPB sama dengan 1. 3) Ambil koefisien $x$ dari $a$. 4) Sesuaikan $x \leftarrow ((x \bmod m) + m) \bmod m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $17^{-1} \bmod 43$: Extended Euclid memberi $17(-5) + 43(2) = 1$, sehingga $x = -5 \equiv 38 \pmod{43}$. Cek: $17 \cdot 38 = 646 = 15 \cdot 43 + 1$. Latihan: Hitung $19^{-1} \bmod 50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak butuh tahu faktorisasi prima $m$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membentuk kunci privat RSA $d = e^{-1} \bmod \varphi(n)$.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan hasil invers negatif atau lupa menguji $a \cdot a^{-1} \equiv 1$.</p>
  </details>

  <details>
  <summary><h3>C. Ketunggalan invers modulo $m$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua invers modulo $m$ pasti kongruen satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti ketunggalan invers dengan sifat asosiatif perkalian modular.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $ax \equiv 1$ dan $ay \equiv 1$, maka $x \equiv x(ay) = (xa)y \equiv y \pmod m$. Rujukan: [S1] Ch. 2.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$ax \equiv ay \equiv 1 \pmod m \implies x \equiv y \pmod m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan $x$ dan $y$ keduanya invers $a$. 2) Kalikan $x$ dengan $ay \equiv 1$. 3) Gunakan sifat asosiatif dan komutatif untuk mereduksi ke $y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo $43$, setiap invers $17$ pasti berbentuk $38 + 43k$, sehingga satu-satunya wakil di $[0,42]$ adalah $38$. Latihan: Tunjukkan bahwa $x^2 \equiv 1 \pmod p$ hanya punya solusi $\pm 1$ untuk $p$ prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketunggalan berlaku pada kelas ekuivalensi, bukan sebagai bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin operasi pembagian modular terdefinisi baik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka mungkin ada dua invers berbeda di rentang $[1, m-1]$.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan kongruensi linier $ax \equiv b \pmod m$</h3></summary>
  <p><strong>Catatan:</strong> Reduksi umum menjadi kasus koprima dengan membagi $d = \gcd(a,m)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari seluruh $d$ solusi tak kongruen modulo $m$.</p>
  <h4>Poin bahasan</h4>
  <p>Kongruensi punya solusi $\iff d \mid b$, dan tepat memiliki $d$ solusi berbeda modulo $m$. Rujukan: [S2] Ch. 4.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$x \equiv x_0 + k\frac{m}{d} \pmod m, \quad k = 0, 1, \dots, d-1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $d = \gcd(a,m)$ dan cek $d \mid b$. 2) Bagi seluruh persamaan ($a, b, m$) dengan $d$. 3) Kalikan $b'$ dengan $(a')^{-1} \bmod m'$ untuk mendapat $x_0$. 4) Daftar semua $d$ solusi modulo $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $6x \equiv 9 \pmod{15}$: $d=3 \mid 9$, bagi 3 menjadi $2x \equiv 3 \pmod 5 \implies x \equiv 4 \pmod 5$. Solusi mod 15: $4, 9, 14$. Latihan: Selesaikan $10x \equiv 6 \pmod{14}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem beberapa kongruensi simultan dibahas pada Teorema Sisa Tiongkok.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung gabungan hukum pencoretan dan invers modular.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan satu solusi $x_0$ saat $d \gt  1$.</p>
  </details>

  <details>
  <summary><h3>E. Komputasi invers saat modulus komposit vs prima</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi Extended Euclid terhadap Teorema Fermat $a^{p-2} \bmod p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode terbaik menghitung invers untuk berbagai jenis modulus.</p>
  <h4>Poin bahasan</h4>
  <p>Extended Euclid bekerja untuk semua $m$ tanpa syarat prima dan seringkali lebih cepat dari eksponensiasi modular. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Euclid: $O(\log^2 m)$ bit tanpa syarat prima; Fermat: hanya bila $m = p$ prima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika $m$ komposit (seperti $\varphi(n)$), gunakan Extended Euclid. 2) Jika $m$ prima dan perangkat keras sudah punya modul eksponensiasi cepat, bandingkan waktu keduanya. 3) Selalu verifikasi dengan perkalian balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m = 43$ prima, $17^{41} \bmod 43 = 38$, sama dengan hasil Extended Euclid namun dengan lebih banyak perkalian bit. Latihan: Mengapa $a^{m-2} \bmod m$ gagal jika $m = 15$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembahasan perpangkatan modular di Rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Keputusan praktis di pustaka kriptografi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $a^{m-2} \bmod m$ secara buta pada modulus komposit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Algoritma Euclid Biner (Stein)</h2></summary>
<p><strong>Catatan:</strong> Menghitung FPB hanya dengan geser bit (<em>shift</em>) dan pengurangan tanpa pembagian.</p>

  <details>
  <summary><h3>A. Aturan reduksi genap-ganjil Stein</h3></summary>
  <p><strong>Catatan:</strong> Empat kasus paritas $(a,b)$ yang menjaga nilai $\gcd(a,b)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan aturan reduksi FPB berbasis faktor 2.</p>
  <h4>Poin bahasan</h4>
  <p>Jika keduanya genap, $\gcd(2u,2v)=2\gcd(u,v)$; jika satu genap, $\gcd(2u,v)=\gcd(u,v)$; jika keduanya ganjil, $\gcd(u,v)=\gcd(|u-v|/2, \min(u,v))$. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(2u, 2v) = 2\gcd(u, v), \quad \gcd(2u, 2v+1) = \gcd(u, 2v+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tarik semua faktor persekutuan 2 ke dalam penghitung $k$. 2) Hapus faktor 2 tersisa dari $a$ dan $b$ sehingga keduanya ganjil. 3) Ganti yang lebih besar dengan selisih dibagi 2 hingga salah satu nol. 4) Kalikan hasil dengan $2^k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(48, 18)$: tarik $2^1 \to (24,9)$; buang faktor 2 pada $24$ ($24=2^3\cdot 3$) $\to (3,9)$; selisih $|9-3|/2 = 3 \to (3,3)$; selisih $|3-3|/2 = 0 \to (0,3)$; hasil $2^1 \cdot 3 = 6$. Latihan: Jalankan Stein pada $(108, 72)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat cepat pada CPU yang tidak memiliki instruksi pembagian murah.</p>
  <h4>Keterkaitan</h4>
  <p>Varian algoritmik utama di samping Euclid klasik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali faktor $2^k$ di akhir.</p>
  </details>

  <details>
  <summary><h3>B. Bukti kebenaran pengurangan selisih genap</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua bilangan ganjil selalu memiliki selisih genap dan FPB tak berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa membagi $|u-v|$ dengan 2 tidak menghilangkan pembagi ganjil.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $u,v$ ganjil, $\gcd(u,v)$ pasti ganjil sehingga koprima dengan $2$, maka Lemma Euclid memberi $\gcd(u-v,v)=\gcd((u-v)/2,v)$. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$u,v \text{ ganjil} \implies \gcd(u,v) = \gcd\bigl((u-v)/2, v\bigr)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tunjukkan $u-v$ habis dibagi 2. 2) Catat $\gcd(u,v)$ ganjil sehingga $\gcd(2, v) = 1$. 3) Terapkan sifat eliminasi faktor 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(15, 9)$: $15-9=6$, bagi 2 menjadi $3$; $\gcd(3, 9) = 3 = \gcd(15, 9)$. Latihan: Buktikan algoritma Stein selalu berhenti dalam paling banyak $O(\log a + \log b)$ langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah kelas kompleksitas asimtotik dibanding Euclid.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi penggunaan paritas biner.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan 2 padahal salah satu bilangan masih genap.</p>
  </details>

  <details>
  <summary><h3>C. Analisis kompleksitas dan keuntungan perangkat keras</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan biaya operasi geser bit dan pengurangan terhadap pembagian integer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan algoritma Stein mengungguli Euclid klasik di sistem nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Pada bilangan sangat besar (<em>bignum</em>), pembagian mahal sedangkan <code>>> 1</code> dan <code>sub</code> murah. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah biner $\le \log_2 a + \log_2 b + 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah bit masukan $n$. 2) Setiap iterasi memangkas minimal 1 bit dari $a+b$. 3) Gunakan instruksi <code>ctz</code> (<em>count trailing zeros</em>) untuk menghapus banyak bit nol sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bilangan 256-bit, instruksi perangkat keras <code>tzcnt</code> memangkas blok nol dalam 1 siklus CPU. Latihan: Tunjukkan bahwa Stein tanpa <code>ctz</code> tetap berakhir dalam waktu linear terhadap panjang bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Benchmark modern juga tergantung prediktor cabang prosesor.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke implementasi pustaka GMP/OpenSSL.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Stein mempunyai kompleksitas $O(1)$.</p>
  </details>

  <details>
  <summary><h3>D. Perluasan algoritma Stein ke bentuk Bézout</h3></summary>
  <p><strong>Catatan:</strong> Menjaga representasi $(a x + b y)$ saat membagi dengan 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah koefisien $(x,y)$ ketika membagi nilai antara dengan 2.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $x$ atau $y$ ganjil saat perlu dibagi 2, geser dengan $(x+b, y-a)$ sebelum membagi 2. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a x + b y = a(x + b) + b(y - a)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Keluarkan faktor $2^k$ persekutuan di awal. 2) Saat nilai genap dibagi 2, jika $(x,y)$ tidak keduanya genap, tambahkan $(b', -a')$ terlebih dahulu. 3) Bagi $(x,y)$ dengan 2 untuk menjaga kesetaraan. 4) Hentikan ketika nilai tersisa sama dengan FPB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pasangan $(2,3)$ dengan kombinasi awal $1(2)+0(3)=2$: untuk membagi $2$ dengan $2$, geser $(x,y)=(1,0)$ menjadi $(1+3, 0-2)=(4,-2)$, lalu bagi $2$ menjadi $(2,-1)$ sehingga $2(2)+(-1)(3)=1$. Latihan: Hitung invers $7^{-1} \bmod 16$ dengan Stein diperluas.</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih rumit dari Extended Euclid standar jika tidak dioptimalkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas kombinasi linier Bézout.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi koefisien ganjil dengan 2 sehingga keluar dari $\mathbb{Z}$.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Euclid, sisa terkecil, dan Stein</h3></summary>
  <p><strong>Catatan:</strong> Matriks pemilihan algoritma FPB sesuai lingkungan eksekusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih varian algoritma FPB terbaik berdasarkan ukuran bilangan dan dukungan pembagian.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap varian punya keunggulan berbeda dalam jumlah iterasi, biaya bit, dan kemudahan pembuktian. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria: ketersediaan instruksi <code>div</code>, kebutuhan Bézout, panjang bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk hitungan manual/buku ajar, pakai Euclid klasik + tabel maju. 2) Untuk <em>bignum</em> tanpa <code>div</code> cepat, pakai Stein. 3) Untuk memotong langkah pembagian, pakai sisa terkecil mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Implementasi RSA umumnya memakai Euclid/Lehmer untuk <code>modinv</code> dan Stein untuk FPB cepat. Latihan: Rekomendasikan varian FPB untuk mikrokontroler 8-bit tanpa unit pembagian perangkat keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma Lehmer dibahas sekilas sebagai rujukan lanjutan di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman taktis seluruh varian algoritma FPB.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih algoritma rumit ketika Euclid klasik sudah optimal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Algoritma Euclid pada Polinomial $F[x]$</h2></summary>
<p><strong>Catatan:</strong> Mengangkat seluruh struktur Euclid dan Bézout dari bilangan bulat ke polinomial atas lapangan.</p>

  <details>
  <summary><h3>A. Algoritma pembagian polinomial</h3></summary>
  <p><strong>Catatan:</strong> Eksistensi dan ketunggalan $A(x) = B(x)Q(x) + R(x)$ dengan $\deg R \lt  \deg B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan pembagian panjang polinomial atas lapangan $F$ seperti $\mathbb{Q}, \mathbb{R},$ atau $\mathbb{F}_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi derajat $\deg(P)$ menggantikan nilai mutlak $|n|$ sebagai ukuran Euclidean. Rujukan: [S1] Ch. 1.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A(x) = B(x)Q(x) + R(x), \quad R(x)=0 \text{ atau } \deg R \lt  \deg B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan koefisien berada pada suatu lapangan $F$ (agar pembagian koefisien utama selalu mungkin). 2) Hilangkan suku berderajat tertinggi secara bertahap. 3) Berhenti saat $\deg R \lt  \deg B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $\mathbb{Q}[x]$, $x^3-1 = (x-1)(x^2+x+1)+0$. Di $\mathbb{F}_2[x]$, $x^3+1 = (x+1)(x^2+x+1)$. Latihan: Bagi $x^4+x^2+1$ dengan $x^2+x+1$ di $\mathbb{F}_2[x]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Gagal di $\mathbb{Z}[x]$ karena tidak semua koefisien utama punya invers bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kesatuan konsep antara bilangan bulat dan polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pembagian polinomial di $\mathbb{Z}[x]$ dan memunculkan pecahan diam-diam.</p>
  </details>

  <details>
  <summary><h3>B. FPB polinomial dan normalisasi monik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa FPB polinomial dibuat unik dengan memilih koefisien utama sama dengan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\gcd(A(x), B(x))$ monik melalui algoritma Euclid berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Karena semua konstanta tak nol di $F$ adalah unit, FPB unik hingga kelipatan skalar; konvensi baku memilih polinomial monik. Rujukan: [S1] Ch. 1.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(A,B) \text{ adalah polinomial monik berderajat terbesar yang membagi } A \text{ dan } B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan pembagian polinomial berulang hingga sisa nol. 2) Ambil sisa tak nol terakhir $R_k(x)$. 3) Bagi $R_k(x)$ dengan koefisien utamanya agar menjadi monik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $\mathbb{Q}[x]$: $\gcd(x^3-1, x^2-1) = x-1$ (karena $x^3-1 = x(x^2-1)+(x-1)$ dan $x^2-1=(x+1)(x-1)+0$). Latihan: Hitung $\gcd(x^4-1, x^3-x^2+x-1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika koefisien tidak dalam lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada penyederhanaan pecahan rasional dan kode siklik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalisasi koefisien utama menjadi 1.</p>
  </details>

  <details>
  <summary><h3>C. Identitas Bézout pada $F[x]$</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan $A(x)U(x) + B(x)V(x) = \gcd(A(x), B(x))$ dengan derajat terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung polinomial Bézout $(U, V)$ untuk keperluan dekomposisi pecahan parsial.</p>
  <h4>Poin bahasan</h4>
  <p>Terdapat solusi unik dengan syarat $\deg U \lt  \deg B - \deg D$ dan $\deg V \lt  \deg A - \deg D$. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A(x)U(x) + B(x)V(x) = D(x) = \gcd(A(x), B(x))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan tabel maju Extended Euclid pada $(A, B)$. 2) Skalakan baris terakhir agar $D$ menjadi monik. 3) Verifikasi ekspansi aljabar $AU+BV=D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $A=x^2+1, B=x+1$ di $\mathbb{Q}[x]$: $x^2+1 = (x-1)(x+1) + 2 \implies 1 = \frac{1}{2}(x^2+1) - \frac{1}{2}(x-1)(x+1)$. Latihan: Cari Bézout untuk $x^2+x+1$ dan $x+1$ di $\mathbb{F}_2[x]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ekstensi lapangan abstrak dibahas di Aljabar Abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata pada invers polinomial di $\mathbb{F}_{2^8}$ (AES).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa ikut membagi $U$ dan $V$ saat menormalisasi $D$ menjadi monik.</p>
  </details>

  <details>
  <summary><h3>D. Invers polinomial pada medan hingga $\mathbb{F}_p[x]/(f(x))$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $g(x)^{-1} \bmod f(x)$ ketika $f(x)$ tak tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari invers elemen dalam aritmatika polinomial modular.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $f(x)$ irreducibel dan $g(x) \not\equiv 0$, otomatis $\gcd(f,g)=1$ sehingga invers dijamin ada. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g(x)U(x) + f(x)V(x) = 1 \implies g(x)^{-1} \equiv U(x) \pmod{f(x)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $\gcd(g, f)=1$ lewat Euclid polinomial. 2) Ambil koefisien $U(x)$ pada $g$. 3) Reduksi semua koefisien $U(x)$ modulo $p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $\mathbb{F}_2[x]/(x^3+x+1)$, invers $x$ adalah $x^2+1$ karena $x(x^2+1) = x^3+x \equiv 1$. Latihan: Tentukan invers $x+1$ modulo $x^3+x+1$ di $\mathbb{F}_2[x]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mendasari kotak-S kriptografi modern AES tanpa menyelam ke rincian sandi.</p>
  <h4>Keterkaitan</h4>
  <p>Paralel sempurna terhadap invers modular bulat di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi koefisien $2 \equiv 0$ di $\mathbb{F}_2[x]$.</p>
  </details>

  <details>
  <summary><h3>E. Akar berulang dan uji $\gcd(P, P')$</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi akar kembar polinomial secara aljabar tanpa mencari akarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai Euclid untuk mendeteksi dan memisahkan akar berlipat ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Akar $\alpha$ berlipat $k \ge 2$ merupakan akar bersama $P(x)$ dan turunannya $P'(x)$ berlipat $k-1$. Rujukan: [S1] Ch. 1.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P \text{ bebas kuadrat} \iff \gcd(P(x), P'(x)) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung turunan formal $P'(x)$. 2) Jalankan Euclid pada $(P(x), P'(x))$. 3) Bagian bebas kuadrat adalah $P(x)/\gcd(P,P')$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P(x) = (x-2)^2(x+1) = x^3-3x^2+4$, $P'(x)=3x^2-6x$, sehingga $\gcd(P,P') = x-2$, langsung mendeteksi akar ganda $2$. Latihan: Uji apakah $x^4-2x^2+1$ bebas kuadrat di $\mathbb{Q}[x]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati di karakteristik $p \gt  0$ karena turunan $x^p$ bernilai nol.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi cantik Euclid dalam aljabar komputer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan dengan aturan kalkulus biasa tanpa cek karakteristik lapangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Bilangan Bulat Gauss $\mathbb{Z}[i]$ dan Daerah Euclid</h2></summary>
<p><strong>Catatan:</strong> Memperluas Euclid ke bidang kompleks menggunakan norma $N(a+bi) = a^2+b^2$.</p>

  <details>
  <summary><h3>A. Norma dan unit pada $\mathbb{Z}[i]$</h3></summary>
  <p><strong>Catatan:</strong> Sifat multiplikatif $N(zw)=N(z)N(w)$ dan empat unit $\{\pm 1, \pm i\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung norma dan menentukan elemen unit di gelanggang bilangan bulat Gauss.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen $z \in \mathbb{Z}[i]$ adalah unit jika dan hanya jika $N(z) = 1$. Rujukan: [S1] Ch. 9.6. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N(a+bi) = a^2+b^2, \quad N(zw) = N(z)N(w)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $N(z) = a^2 + b^2$. 2) Pastikan hasil bulat tak negatif. 3) Gunakan $N(z)=1$ untuk menguji status unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$N(3+2i) = 9+4 = 13$, dan $N((3+2i)(1-i)) = N(5-i) = 26 = 13 \cdot 2$. Latihan: Tunjukkan $\mathbb{Z}[i]$ tidak memiliki elemen bernorma 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan faktorisasi prima Gauss lengkap ada di Rumpun 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fungsi ukuran Euclid di bidang kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira norma bilangan Gauss adalah $\sqrt{a^2+b^2}$ sehingga tidak bulat.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma pembagian di $\mathbb{Z}[i]$</h3></summary>
  <p><strong>Catatan:</strong> Membulatkan hasil bagi kompleks ke titik kisi bulat terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan $q, r \in \mathbb{Z}[i]$ dengan $w = qz + r$ dan $N(r) \lt  N(z)$.</p>
  <h4>Poin bahasan</h4>
  <p>Karena jarak maksimum titik bidang ke kisi $\mathbb{Z}^2$ adalah $\sqrt{2}/2$, diperoleh $N(r) \le \frac{1}{2} N(z) \lt  N(z)$. Rujukan: [S1] Ch. 9.6. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$q = \operatorname{round}(\operatorname{Re}(w/z)) + i\operatorname{round}(\operatorname{Im}(w/z))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung bilangan kompleks $w/z = (w\bar{z})/N(z)$. 2) Bulatkan bagian riil dan imajiner ke integer terdekat untuk mendapat $q$. 3) Hitung sisa $r = w - qz$. 4) Pastikan $N(r) \lt  N(z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $w=5+3i$ dan $z=2+i$: $w/z = (13+i)/5 = 2{,}6+0{,}2i \to q=3$, $r=(5+3i)-(6+3i)=-1$, dengan $N(r)=1 \lt  N(z)=5$. Latihan: Bagi $w=7+4i$ dengan $z=3-i$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sisa $r$ di $\mathbb{Z}[i]$ tidak selalu tunggal (boleh berbeda bila tepat di tengah persegi).</p>
  <h4>Keterkaitan</h4>
  <p>Kunci bahwa $\mathbb{Z}[i]$ adalah daerah Euclidean.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan ke bawah (<em>floor</em>) yang membuat $N(r) \ge N(z)$.</p>
  </details>

  <details>
  <summary><h3>C. Euclid dan Bézout di $\mathbb{Z}[i]$</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pembagian kompleks berulang hingga sisa nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan $\gcd(w, z)$ di $\mathbb{Z}[i]$ unik hingga asosiasi unit $\{\pm 1, \pm i\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan tegas $N(r_0) \gt  N(r_1) \gt  \dots \ge 0$ menjamin terminasi. Rujukan: [S1] Ch. 9.6. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(w, z) = r_{n-1} \text{ (unik hingga perkalian dengan } \pm 1, \pm i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan pembagian kisi kompleks berulang. 2) Cek norma sisa selalu turun tegas. 3) Normalisasi hasil akhir (mis. ke kuadran pertama) agar rapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(5+3i, 2+i)$: $r_1 = -1$, lalu $(2+i) = (-2-i)(-1)+0$, sehingga $\gcd = 1$ (koprima di $\mathbb{Z}[i]$). Latihan: Hitung $\gcd(11+3i, 1+8i)$ di $\mathbb{Z}[i]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menelusuri seluruh teori bilangan aljabar lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka contoh nyata FPB non-trivial pada bilangan kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $1$ dan $i$ adalah FPB yang berbeda secara struktural.</p>
  </details>

  <details>
  <summary><h3>D. Contoh gagalnya Euclid: $\mathbb{Z}[\sqrt{-5}]$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa norma tidak cukup jika ada titik bidang berjarak $\ge 1$ dari kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami batas berlakunya daerah Euclidean melalui contoh tandingan klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Pada $\mathbb{Z}[\sqrt{-5}]$, elemen $6 = 2\cdot 3 = (1+\sqrt{-5})(1-\sqrt{-5})$ memiliki dua faktorisasi berbeda sehingga gagal menjadi UFD. Rujukan: [S1] Ch. 9.7. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N(a+b\sqrt{-5}) = a^2 + 5b^2 \implies \text{selang jarak kisi } \sqrt{1/4 + 5/4} = \sqrt{3/2} \gt  1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa faktorisasi $6$ dalam $\mathbb{Z}[\sqrt{-5}]$. 2) Tunjukkan tidak ada elemen bernorma 2 atau 3. 3) Simpulkan keempat faktor tak tereduksi dan tidak berasosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan $a^2+5b^2=2$ dan $a^2+5b^2=3$ tidak punya solusi bulat, membuktikan 2, 3, $1\pm\sqrt{-5}$ tak tereduksi. Latihan: Tunjukkan $\gcd(6, 2(1+\sqrt{-5}))$ tidak ada di $\mathbb{Z}[\sqrt{-5}]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori ideal untuk memperbaiki faktorisasi dibahas di Rumpun 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa Algoritma Pembagian begitu berharga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap cincin bilangan kompleks kuadratik memiliki algoritma Euclid.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan syarat Daerah Euclid (<em>Euclidean Domain</em>)</h3></summary>
  <p><strong>Catatan:</strong> Abstraksi dua aksioma fungsi ukuran $d(r)$ yang memungkinkan Euclid bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali struktur aljabar umum tempat Euclid dan Bézout selalu berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>Domain integral $R$ adalah Euclidean Domain bila ada fungsi $v: R\setminus\{0\} \to \mathbb{Z}_{\ge 0}$ untuk pembagian bersisa. Rujukan: [S1] Ch. 9.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\forall a, b\ne 0,\; \exists q,r: a=bq+r \land (r=0 \lor v(r) \lt  v(b))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek $R$ adalah domain integral. 2) Definisikan fungsi ukuran $v$ bernilai bulat tak negatif. 3) Buktikan sifat pembagian bersisa. 4) Tarik kesimpulan: Euclid $\implies$ PID $\implies$ UFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\mathbb{Z}$ ($v=|n|$), $F[x]$ ($v=\deg P$), dan $\mathbb{Z}[i]$ ($v=a^2+b^2$) ketiganya Daerah Euclid. Latihan: Periksa mengapa $\mathbb{Q}$ adalah Daerah Euclid trivial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh bab aljabar abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak generalisasi konsep Euclid di dalam buku ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap UFD pasti Daerah Euclid (contoh tandingan: $\mathbb{Z}[(1+\sqrt{-19})/2]$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Hubungan dengan Pecahan Lanjut</h2></summary>
<p><strong>Catatan:</strong> Kaitan langsung barisan hasil bagi Euclid $[q_0; q_1, \dots, q_n]$ dengan pecahan lanjut berhingga.</p>

  <details>
  <summary><h3>A. Hasil bagi Euclid sebagai koefisien pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menulis rasional $a/b$ sebagai pecahan lanjut sederhana dari satu tabel Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah pecahan rasional menjadi bentuk $[q_0; q_1, q_2, \dots, q_n]$.</p>
  <h4>Poin bahasan</h4>
  <p>Barisan hasil bagi $q_0, q_1, \dots, q_n$ yang biasanya dibuang pada Euclid klasik ternyata tepat menjadi koefisien pecahan lanjut. Rujukan: [S1] Ch. 7.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{a}{b} = q_0 + \cfrac{1}{q_1 + \cfrac{1}{q_2 + \dots + \cfrac{1}{q_n}}} = [q_0; q_1, \dots, q_n]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan Euclid pada $(a, b)$ dan catat seluruh $q_i$. 2) Susun dari atas ke bawah menjadi $[q_0; q_1, \dots, q_n]$. 3) Verifikasi dengan melipat ulang dari belakang ke depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $252/198 = 14/11$: $14=1\cdot 11+3$, $11=3\cdot 3+2$, $3=1\cdot 2+1$, $2=2\cdot 1+0 \implies [1; 3, 1, 2]$. Cek: $1+1/(3+1/(1+1/2))=1+3/11=14/11$. Latihan: Tulis pecahan lanjut untuk $43/17$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pecahan lanjut tak hingga untuk irasional dibahas pada Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Mengungkap hubungan tersembunyi antara Euclid dan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang hasil bagi pertama $q_0=0$ ketika $a \lt  b$.</p>
  </details>

  <details>
  <summary><h3>B. Konvergen dan matriks $2\times 2$ Euclid</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan langkah Euclid sebagai perkalian matriks unimodular berdeterminan $\pm 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merekam seluruh proses Extended Euclid dalam bentuk matriks.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks konvergen memenuhi $p_k q_{k-1} - q_k p_{k-1} = (-1)^{k-1}$, langsung menghasilkan solusi Bézout! Rujukan: [S4] Sec. 4.5.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\begin{pmatrix} p_k & p_{k-1} \\ q_k & q_{k-1} \end{pmatrix} = \prod_{i=0}^k \begin{pmatrix} q_i & 1 \\ 1 & 0 \end{pmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari matriks identitas. 2) Untuk setiap hasil bagi $q_i$, kalikan di kanan dengan $\bigl(\begin{smallmatrix}q_i&1\\1&0\end{smallmatrix}\bigr)$. 3) Ambil determinan $\pm 1$ untuk membaca pasangan Bézout.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $14/11 = [1;3,1,2]$: konvergen kedua terakhir $5/4$, dan $14(4) - 11(5) = 1$ (determinan $1$). Latihan: Hitung konvergen $43/17$ untuk memperoleh $17^{-1} \bmod 43$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterkaitan determinan dan Bézout.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar algoritma <em>half-GCD</em> cepat modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar urutan perkalian matriks (kiri vs kanan).</p>
  </details>

  <details>
  <summary><h3>C. Ketunggalan hingga bentuk $[\dots, q_n-1, 1]$</h3></summary>
  <p><strong>Catatan:</strong> Dua ekspansi pecahan lanjut untuk setiap bilangan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa $[q_0; \dots, q_n]$ setara dengan $[q_0; \dots, q_n-1, 1]$.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $q_n = (q_n - 1) + 1/1$ selalu memberi opsi panjang genap atau ganjil. Rujukan: [S1] Ch. 7.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$[q_0; \dots, q_n] = [q_0; \dots, q_n - 1, 1] \quad (q_n \ge 2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika $q_n \ge 2$, pecah menjadi $(q_n-1)+1/1$. 2) Jika $q_n = 1$, gabungkan dengan $q_{n-1}$ menjadi $q_{n-1}+1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$14/11 = [1; 3, 1, 2] = [1; 3, 1, 1, 1]$. Latihan: Ubah $[2; 1, 4]$ ke bentuk panjang genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Kaidah standar memilih bentuk dengan $q_n \ge 2$ (terpendek).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu memahami sifat unik ekspansi rasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $[1; 2]$ dan $[1; 1, 1]$ mewakili bilangan berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Bézout langsung dari konvergen kedua terakhir</h3></summary>
  <p><strong>Catatan:</strong> Membaca solusi $|x| \lt  b$ dan $|y| \lt  a$ tanpa tabel mundur terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan $p_{n-1}/q_{n-1}$ untuk memecahkan $ax+by=1$ dengan ukuran koefisien minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $p_n q_{n-1} - q_n p_{n-1} = (-1)^{n-1}$ langsung memberi salah satu solusi terkecil. Rujukan: [S1] Ch. 7.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a q_{n-1} - b p_{n-1} = (-1)^{n-1} \gcd(a,b)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk pecahan lanjut $a/b = [q_0; \dots, q_n]$. 2) Hitung konvergen sebelum terakhir $p_{n-1}/q_{n-1}$. 3) Cek tanda $(-1)^{n-1}$ dan sesuaikan bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $14/11 = [1;3,1,2]$ ($n=3$), $p_2/q_2 = 5/4$, memberi $14(4) - 11(5) = (-1)^2 = +1$. Latihan: Gunakan konvergen untuk mencari solusi $29x - 12y = 1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan ini menjelaskan mengapa koefisien Bézout dari Euclid selalu kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat langkah pada soal olimpiade dan aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menentukan tanda $(-1)^{n-1}$ akibat salah hitung indeks $n$.</p>
  </details>

  <details>
  <summary><h3>E. Aproksimasi rasional terbaik sederhana</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pemotongan pecahan lanjut dari Euclid menghasilkan pecahan berpenyebut kecil paling dekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih aproksimasi rasional berpenyebut terbatas dari satu rasio besar.</p>
  <h4>Poin bahasan</h4>
  <p>Konvergen $p_k/q_k$ adalah aproksimasi terbaik jenis kedua sebelum $p_{k+1}/q_{k+1}$. Rujukan: [S1] Ch. 7.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\left|\frac{a}{b} - \frac{p_k}{q_k}\right| \lt  \frac{1}{q_k q_{k+1}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uraikan rasio ke pecahan lanjut lewat Euclid. 2) Hitung konvergen berturut-turut sampai penyebut mendekati batas yang diizinkan. 3) Hitung batas galat menggunakan $q_{k+1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rasio gigi roda $355/113 = [3; 7, 16]$, pemotongan pertama $[3; 7] = 22/7$ memiliki galat $\lt  1/(7\cdot 113) \approx 0{,}00126$. Latihan: Cari aproksimasi berpenyebut $\lt  20$ untuk $139/44$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Dirichlet dan Hurwitz penuh dibahas di Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi rekayasa rasio gir mekanik dan kalibrasi jam.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong di tengah dan mengira galat selalu lebih kecil dari $1/b$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Ideal Utama pada $\mathbb{Z}$</h2></summary>
<p><strong>Catatan:</strong> Interpretasi modern Identitas Bézout dalam bahasa ideal: $a\mathbb{Z} + b\mathbb{Z} = d\mathbb{Z}$.</p>

  <details>
  <summary><h3>A. Pengertian ideal $a\mathbb{Z}$ dan jumlah ideal $a\mathbb{Z} + b\mathbb{Z}$</h3></summary>
  <p><strong>Catatan:</strong> Himpunan semua kelipatan bulat dan semua kombinasi linier $ax+by$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan ulang Identitas Bézout dalam bahasa struktur gelanggang.</p>
  <h4>Poin bahasan</h4>
  <p>Ideal $a\mathbb{Z} + b\mathbb{Z} = \{ax + by : x,y \in \mathbb{Z}\}$ selalu sama dengan ideal utama $d\mathbb{Z}$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a\mathbb{Z} + b\mathbb{Z} = \gcd(a, b)\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan $I = a\mathbb{Z} + b\mathbb{Z}$. 2) Tunjukkan $I$ tertutup terhadap penjumlahan dan perkalian dengan $\mathbb{Z}$. 3) Gunakan Bézout untuk membuktikan $d \in I$ dan setiap elemen $I$ adalah kelipatan $d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$12\mathbb{Z} + 18\mathbb{Z} = 6\mathbb{Z}$ karena setiap $12x+18y$ habis dibagi 6 dan $12(-1)+18(1)=6$. Latihan: Sederhanakan ideal $15\mathbb{Z} + 25\mathbb{Z} + 35\mathbb{Z}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut teori modul atau cincin Noetherian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori bilangan elementer dengan aljabar abstrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan $a\mathbb{Z} + b\mathbb{Z} = (a+b)\mathbb{Z}$.</p>
  </details>

  <details>
  <summary><h3>B. Irisan ideal sebagai KPK</h3></summary>
  <p><strong>Catatan:</strong> Interpretasi struktur $a\mathbb{Z} \cap b\mathbb{Z} = \operatorname{lcm}(a,b)\mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan operasi himpunan irisan dengan kelipatan persekutuan terkecil.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen berada di kedua ideal tepat jika ia habis dibagi $a$ maupun $b$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a\mathbb{Z} \cap b\mathbb{Z} = \operatorname{lcm}(a, b)\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $n \in a\mathbb{Z} \cap b\mathbb{Z} \iff a\mid n \land b\mid n$. 2) Gunakan definisi universal KPK. 3) Simpulkan generator positif tunggalnya adalah $\operatorname{lcm}(a,b)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$4\mathbb{Z} \cap 6\mathbb{Z} = 12\mathbb{Z}$ karena kelipatan persekutuan positif terkecil dari $4$ dan $6$ adalah $12$. Latihan: Tunjukkan bahwa $a\mathbb{Z} \cdot b\mathbb{Z} = (ab)\mathbb{Z}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan beda antara hasil kali ideal $(ab)\mathbb{Z}$ dengan irisan ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pasangan dual jumlah–irisan pada $\mathbb{Z}$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $a\mathbb{Z} \cap b\mathbb{Z} = (ab)\mathbb{Z}$ padahal belum tentu koprima.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa setiap ideal di $\mathbb{Z}$ utama (PID)</h3></summary>
  <p><strong>Catatan:</strong> Bukti singkat memakai Algoritma Pembagian dan WOP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa $\mathbb{Z}$ adalah Daerah Ideal Utama (<em>Principal Ideal Domain</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap ideal tak nol $I \subseteq \mathbb{Z}$ dihasilkan oleh elemen positif terkecilnya $d$. Rujukan: [S2] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I = d\mathbb{Z}, \quad d = \min(I \cap \mathbb{Z}_{\gt 0})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika $I = \{0\}$, maka $I = 0\mathbb{Z}$. 2) Jika tak nol, ambil elemen positif terkecil $d \in I$. 3) Untuk sebarang $n \in I$, bagi $n=dq+r$; karena $r=n-dq \in I$ dan $0 \le r \lt  d$, wajib $r=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Subgrup aditif dari $\mathbb{Z}$ yang memuat $14$ dan $21$ pasti memuat $7$ sehingga identik dengan $7\mathbb{Z}$. Latihan: Buktikan pernyataan serupa berlaku di $F[x]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh gagal pada $\mathbb{Z}[x]$: ideal $(2, x)$ bukan utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kedudukan istimewa $\mathbb{Z}$ di aljabar.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kasus ideal nol $\{0\}$.</p>
  </details>

  <details>
  <summary><h3>D. Dualitas ideal dan syarat koprima</h3></summary>
  <p><strong>Catatan:</strong> Dua ideal disebut komaksimal jika $a\mathbb{Z} + b\mathbb{Z} = \mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kekoprimaan dengan kebertumpangtindihan ideal pada $\mathbb{Z}$.</p>
  <h4>Poin bahasan</h4>
  <p>$a\mathbb{Z} + b\mathbb{Z} = \mathbb{Z} \iff 1 \in a\mathbb{Z} + b\mathbb{Z} \iff \gcd(a,b)=1$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a\mathbb{Z} + b\mathbb{Z} = \mathbb{Z} \implies a\mathbb{Z} \cap b\mathbb{Z} = (ab)\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan sifat komaksimal untuk menulis $ax+by=1$. 2) Jika $n \in a\mathbb{Z} \cap b\mathbb{Z}$, kalikan $n = n(ax+by) = a(nx)+b(ny)$. 3) Karena $ab$ membagi kedua suku, $n \in (ab)\mathbb{Z}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $5\mathbb{Z}+7\mathbb{Z}=\mathbb{Z}$, maka otomatis $5\mathbb{Z}\cap 7\mathbb{Z} = 35\mathbb{Z}$. Latihan: Terapkan argumen sama untuk membuktikan Lemma Euclid.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip komaksimal adalah abstraksi langsung dari Teorema Sisa Tiongkok.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan bab ini dengan Teorema Sisa Tiongkok di Rumpun 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $a\mathbb{Z} \cup b\mathbb{Z}$ selalu berupa ideal.</p>
  </details>

  <details>
  <summary><h3>E. Isomorfisme cincin $\mathbb{Z}/(mn)\mathbb{Z}$ ketika $\gcd(m,n)=1$</h3></summary>
  <p><strong>Catatan:</strong> Pratinjau elegan Teorema Sisa Tiongkok via Bézout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun pemetaan invers eksplisit dari pasangan sisa $(r_1, r_2)$ ke modulo $mn$.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan $mu+nv=1$, bilangan $x = r_1 nv + r_2 mu$ memenuhi $x \equiv r_1 \pmod m$ dan $x \equiv r_2 \pmod n$. Rujukan: [S1] Ch. 2.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$x \equiv r_1(nv) + r_2(mu) \pmod{mn}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung koefisien Bézout $mu+nv=1$. 2) Bentuk elemen ortogonal $e_1 = nv$ dan $e_2 = mu$. 3) Gabungkan $x = r_1 e_1 + r_2 e_2 \bmod mn$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m=5, n=7$: $5(3)+7(-2)=1 \implies e_1=-14\equiv 21, e_2=15$. Bila $x \equiv 2\pmod 5, x\equiv 3\pmod 7$: $x \equiv 42+45=87\equiv 17\pmod{35}$. Latihan: Cari $x$ dengan $x\equiv 3\pmod 4$ dan $x\equiv 5\pmod 9$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menyeluruh CRT untuk $k$ modulus ada di Rumpun 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya bangun langsung dari Identitas Bézout.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan $\gcd(m,n)=1$ sebelum membuat elemen ortogonal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Strategi Penyelesaian Masalah Olimpiade</h2></summary>
<p><strong>Catatan:</strong> Trik klasik Euclid untuk FPB ekspresi aljabar, barisan, dan pembuktian kontradiksi.</p>

  <details>
  <summary><h3>A. Eliminasi variabel dengan kombinasi linier</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan FPB dua ekspresi linear dalam $n$ menjadi pembagi konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membatasi nilai $\gcd(an+b, cn+d)$ untuk seluruh $n \in \mathbb{Z}$.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap pembagi bersama membagi determinan $ad-bc$ setelah mengeliminasi $n$. Rujukan: [S2] Ch. 2.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d \mid (an+b) \land d \mid (cn+d) \implies d \mid (ad - bc)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kalikan ekspresi pertama dengan $c$ dan kedua dengan $a$. 2) Kurangkan untuk menghilangkan suku $acn$. 3) Faktor konstanta hasil pengurangan sebagai daftar kandidat FPB.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\gcd(21n+4, 14n+3)$: $3(14n+3) - 2(21n+4) = 1$, membuktikan keduanya selalu koprima (IMO 1959 No. 1!). Latihan: Tentukan semua nilai mungkin $\gcd(5n+2, 3n+1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati: $d \mid |ad-bc|$ hanya syarat perlu, harus dicek apakah setiap faktornya dapat dicapai.</p>
  <h4>Keterkaitan</h4>
  <p>Trik nomor satu untuk soal keterbagian kompetisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa nilai $n$ konkret untuk membuktikan nilai maksimum tercapai.</p>
  </details>

  <details>
  <summary><h3>B. FPB ekspresi kuadratik vs linier</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi pangkat $n$ menggunakan algoritma pembagian polinomial bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari $\gcd(n^2+a, n+b)$ dengan mengganti $n \equiv -b$.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $n^2+a = (n+b)(n-b) + (a+b^2)$, berlaku $\gcd(n^2+a, n+b) = \gcd(a+b^2, n+b)$. Rujukan: [S2] Ch. 2.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(n^2+a, n+b) = \gcd(a + b^2, n+b)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi polinomial berderajat lebih tinggi dengan $n+b$. 2) Ganti suku besar dengan sisanya. 3) Analisis faktor dari konstanta sisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\gcd(n^2+1, n+1) = \gcd(2, n+1)$, sehingga nilainya selalu $1$ (jika $n$ genap) atau $2$ (jika $n$ ganjil). Latihan: Cari nilai maksimum $\gcd(n^2+5, (n+1)^2+5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada pembagian polinomial, hati-hati terhadap faktor pecahan dari koefisien utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan lemma Euclid dengan sisa polinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konstanta sisa selalu langsung menjadi nilai FPB.</p>
  </details>

  <details>
  <summary><h3>C. Reduksi bertingkat pada pecahan tak tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah suatu pecahan aljabar sudah paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan pecahan $(an+b)/(cn+d)$ tak dapat disederhanakan untuk tak hingga $n$.</p>
  <h4>Poin bahasan</h4>
  <p>Pecahan paling sederhana tepat jika $\gcd(\text{pembilang}, \text{penyebut}) = 1$. Rujukan: [S2] Ch. 2.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{P(n)}{Q(n)} \text{ tereduksi} \iff \gcd(P(n), Q(n)) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan $d$ membagi pembilang dan penyebut. 2) Kombinasikan keduanya untuk memperoleh $d \mid 1$. 3) Jika $d \mid k$ dengan $k \gt  1$, cari kelas kongruensi $n$ yang membuat $\gcd=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pecahan $(14n+3)/(21n+4)$ tak pernah dapat disederhanakan untuk semua $n \in \mathbb{Z}$. Latihan: Untuk $n$ berapa saja pecahan $(5n+3)/(3n+2)$ dapat disederhanakan?</p>
  <h4>Batas Cakupan</h4>
  <p>Berguna untuk membuktikan rasio barisan selalu irreducibel.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung eliminasi kombinasi linier.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pecahan tak bisa disederhanakan hanya dari dua uji angka kecil.</p>
  </details>

  <details>
  <summary><h3>D. Masalah tangga dan lompatan (<em>stepping stones</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menginterpretasikan Bézout sebagai keterjangkauan posisi di garis bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh posisi yang dapat dicapai dengan dua ukuran langkah.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan posisi tercapai tanpa batas arah tepat sama dengan himpunan kelipatan $\gcd(a,b)$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Posisi tercapai} = \{ax+by : x,y \in \mathbb{Z}\} = d\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan gerakan maju/mundur sebagai kombinasi $ax+by$. 2) Hitung $d = \gcd(a,b)$. 3) Bila posisi terbatas pada $\ge 0$, pertimbangkan batas Frobenius $ab-a-b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melompat maju 6 satuan dan mundur 10 satuan hanya menjangkau bilangan genap ($\gcd(6,10)=2$). Latihan: Dengan ember 7 L dan 11 L, tunjukkan langkah memperoleh tepat 1 L air.</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah ember terbatas juga memakai batas kapasitas sebagai kendala.</p>
  <h4>Keterkaitan</h4>
  <p>Visualisasi paling intuitif Identitas Bézout.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas kapasitas wadah pada teka-teki takaran air.</p>
  </details>

  <details>
  <summary><h3>E. Metode <em>infinite descent</em> dan FPB</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketiadaan solusi menggunakan penurunan nilai mutlak FPB atau pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip bahwa tidak ada barisan bulat positif turun tanpa batas.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari Euclid yang berakhir di nol, <em>descent</em> mencari kontradiksi dari asumsi solusi terkecil. Rujukan: [S2] Ch. 2.4. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a_0 \gt  a_1 \gt  a_2 \gt  \dots \gt  0 \text{ mustahil di } \mathbb{Z}_{\gt 0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Asumsikan ada solusi dan pilih yang meminimalkan satu ukuran positif. 2) Gunakan keterbagian/FPB untuk membentuk solusi lebih kecil. 3) Simpulkan kontradiksi terhadap sifat minimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan $\sqrt{2}$ irasional: jika $a/b$ paling sederhana ($\gcd=1$) dan $a^2=2b^2$, maka $2\mid a$ dan $2\mid b$, kontradiksi. Latihan: Buktikan tidak ada solusi bilangan bulat tak nol $x^3+2y^3+4z^3=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk <em>descent</em> lanjutan digunakan di Persamaan Diophantine Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan WOP dari Bab 1 dengan bukti irasionalitas klasik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan solusi baru tetap positif tak nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Implementasi dan Validasi Kode</h2></summary>
<p><strong>Catatan:</strong> Menulis kode Euclid, Extended Euclid, dan invers modular yang bebas bug dan terverifikasi.</p>

  <details>
  <summary><h3>A. Pseudocode bersih Euclid dan Extended Euclid</h3></summary>
  <p><strong>Catatan:</strong> Rancangan fungsi murni tanpa risiko <em>division by zero</em> atau loop tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan algoritma tabel maju menjadi kode terstruktur rapi.</p>
  <h4>Poin bahasan</h4>
  <p>Menangani kasus masukan negatif dan nol di awal fungsi. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>extgcd(a, b) -> (g, x, y)</code> dengan $ax + by = g$ dan $g \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><span>1) Inisialisasi <code>old_r, r = a, b</code>, <code>old_s, s = 1, 0</code>, <code>old_t, t = 0, 1</code>. 2) Selama <code>r != 0</code>, hitung <code>q = old_r // r</code> dan perbarui tiga pasangan serentak. 3) Bila <code>old_r &lt; 0</code>, balik tanda ketiganya.</span></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan <code>extgcd(252, 198)</code> mengembalikan <code>(18, 4, -5)</code>; cek <code>252&ast;4 + 198&ast;(-5) == 18</code>. Latihan: Tulis fungsi <code>modinv(a, m)</code> yang memunculkan galat jika <code>g != 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada logika matematika; optimalisasi tingkat rendah CPU di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari teori ke perangkat lunak.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda <code>x</code> dan <code>y</code> ketika <code>g</code> dinegasikan dari negatif ke positif.</p>
  </details>

  <details>
  <summary><h3>B. Penjebakan bug tanda negatif pada <code>//</code> dan <code>%</code></h3></summary>
  <p><strong>Catatan:</strong> Menjaga invarian $q \cdot r + \text{sisa} = \text{old\_r}$ di semua bahasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji perilaku kode ketika $a \lt  0$ atau $b \lt  0$.</p>
  <h4>Poin bahasan</h4>
  <p>Python memakai pembagian <em>floor</em> sehingga <code>a % b</code> bertanda sama dengan <code>b</code>, sementara C/Rust/Go memakai <em>truncation</em>. Rujukan: [S3] Ch. 1.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a = b \cdot \lfloor a/b \rfloor + r, \quad 0 \le r \lt  b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><span>1) Selalu ambil <code>a = abs(a), b = abs(b)</code> sebelum loop utama, lalu simpan tanda asli <code>sa, sb</code>. 2) Setelah mendapat <code>(g, x, y)</code> positif, kalikan <code>x &ast;= sa</code> dan <code>y &ast;= sb</code>.</span></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan teknik pisah tanda, <code>extgcd(-252, 198)</code> mengembalikan <code>(18, -4, -5)</code> karena <code>(-252)(-4)+(198)(-5)=1008-990=18</code>. Latihan: Uji <code>extgcd(-17, -43)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari bug paling sering muncul saat porting antar bahasa.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan keandalan pustaka aritmatika modular.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan bilangan negatif masuk ke dalam pembagian loop.</p>
  </details>

  <details>
  <summary><h3>C. Uji sifat (<em>property-based testing</em>)</h3></summary>
  <p><strong>Catatan:</strong> Merancang kasus uji otomatis untuk memastikan kebenaran invarian di ribuan pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi implementasi secara menyeluruh melewati beberapa contoh manual.</p>
  <h4>Poin bahasan</h4>
  <p>Periksa empat invarian wajib: $g \ge 0$, $g \mid a$, $g \mid b$, dan $ax+by=g$. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Pass} \iff (g \ge 0) \land (a\%g==0) \land (b\%g==0) \land (ax+by==g)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p><span>1) Sertakan kasus tepi: <code>(0,0)</code>, <code>(0,5)</code>, <code>(5,0)</code>, <code>(1,1)</code>, <code>(a, -b)</code>. 2) Uji pasangan Fibonacci berurutan <code>(F_50, F_49)</code>. 3) Jalankan 10.000 pasangan acak dengan <em>assert</em> empat invarian.</span></p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <code>(0, 7)</code>, fungsi mengembalikan <code>(7, 0, 1)</code>; cek <code>0&ast;0 + 7&ast;1 == 7</code>. Latihan: Tambahkan <em>assert</em> <code>abs(x) <= abs(b)</code> saat <code>|b| > 1</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Pola uji ini dapat diadaptasi ke algoritma polinomial maupun Gauss.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik rekayasa perangkat lunak terbaik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu dua bilangan kecil lalu menganggap kode bebas bug.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari <em>integer overflow</em> saat menghitung KPK</h3></summary>
  <p><strong>Catatan:</strong> Mengapa <code>(a // gcd(a, b)) &ast; b</code> lebih aman daripada <code>(a &ast; b) // gcd(a, b)</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah luapan tipe bilangan bulat 64-bit saat menghitung KPK.</p>
  <h4>Poin bahasan</h4>
  <p>Membagi lebih dulu menjaga hasil perantara selalu sekecil mungkin. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\operatorname{lcm}(a, b) = (a / \gcd(a, b)) \cdot b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah $a=0$ atau $b=0$ (kembalikan 0). 2) Hitung $g = \gcd(a,b)$. 3) Lakukan <code>abs(a // g) &ast; abs(b)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tipe 64-bit bertanda, dua angka dekat $10^{12}$ akan meluap saat dikalikan dulu (<code>10^24 > 9.2e18</code>), tetapi pembagian lebih dulu bila $\gcd=10^6$ menjaga hasil tetap di $10^{18}$. Latihan: Tulis kode aman KPK untuk daftar bilangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk Python <code>int</code> presisi tak terbatas, cara ini tetap lebih cepat secara memori.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik krusial pada bahasa bertipe tetap seperti C++/Java/Rust.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan <code>a * b</code> di awal sebelum membagi dengan <code>gcd</code>.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar gagasan algoritma Lehmer untuk <em>bignum</em></h3></summary>
  <p><strong>Catatan:</strong> Cara memangkas biaya pembagian bilangan raksasa dengan memakai digit terdepan saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami intuisi percepatan Euclid pada bilangan ribuan bit.</p>
  <h4>Poin bahasan</h4>
  <p>Algoritma Lehmer mensimulasikan beberapa langkah Euclid memakai dua bilangan 64-bit teratas saja, lalu memperbarui bilangan raksasa lewat matriks $2\times 2$. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\begin{pmatrix} a' \\ b' \end{pmatrix} = \begin{pmatrix} u & v \\ w & z \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil 64 bit paling signifikan dari $(a, b)$. 2) Jalankan beberapa iterasi Euclid kecil hingga batas galat kuotien tercapai. 3) Terapkan matriks kombinasi ke bilangan penuh dalam satu kali jalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan 10–15 langkah Euclid kecil menjadi satu perkalian vektor besar mempercepat FPB 4096-bit hingga beberapa kali lipat. Latihan: Mengapa aproksimasi digit terdepan wajib dihentikan ketika $q$ dari batas bawah dan atas berbeda?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail kode Lehmer berada di ranah Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek implementasi dengan wawasan performa nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh langkah <em>bignum</em> harus membagi penuh di tiap iterasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Nyata di Luar Faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Penggunaan praktis FPB, Bézout, dan invers modular di berbagai bidang terapan.</p>

  <details>
  <summary><h3>A. Penyederhanaan pecahan dan aritmatika rasional eksak</h3></summary>
  <p><strong>Catatan:</strong> Menjaga representasi $(p, q)$ selalu dalam bentuk kanonik tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang struktur data pecahan eksak bebas galat titik-ambang.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap operasi tambah/kali pecahan langsung disederhanakan dengan membagi $p$ dan $q$ oleh $\gcd(|p|, q)$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{p}{q} \to \frac{p/g}{q/g}, \quad g = \gcd(|p|, q), \; q \gt  0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lakukan operasi aritmatika pecahan biasa. 2) Hitung $g = \gcd(|p|, q)$. 3) Bagi pembilang dan penyebut dengan $g$. 4) Pastikan tanda negatif hanya berada di pembilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjumlah $1/6 + 1/10 = 16/60$; dengan $g=4$ disederhanakan ke $4/15$. Latihan: Terapkan reduksi silang sebelum mengalikan $14/27 \times 45/28$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencegah pertumbuhan eksponensial panjang penyebut.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi sehari-hari paling luas dari algoritma Euclid.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan penyebut bernilai negatif atau tidak mereduksi tiap langkah.</p>
  </details>

  <details>
  <summary><h3>B. Penjadwalan siklik dan sinkronisasi periode</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan dua atau lebih kejadian periodik terjadi bersamaan kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan KPK untuk menyusun jadwal pemeliharaan dan analisis resonansi waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kejadian berperiode $T_1, T_2$ yang selaras di $t=0$ akan kembali selaras di kelipatan $\operatorname{lcm}(T_1, T_2)$. Rujukan: [S2] Ch. 2.3. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_{\text{selaras}} = \operatorname{lcm}(T_1, T_2, \dots, T_k)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah semua periode ke satuan dasar bulat yang sama. 2) Hitung $\operatorname{lcm}$ secara berantai memakai Euclid. 3) Konversi balik ke satuan waktu semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua sensor mengirim paket tiap $120$ ms dan $180$ ms; keduanya bertabrakan serentak setiap $\operatorname{lcm}(120,180) = 360$ ms. Latihan: Jika ada sensor ketiga berperiode $200$ ms, berapa periode tabrakan bersama ketiganya?</p>
  <h4>Batas Cakupan</h4>
  <p>Jika fase awal berbeda ($\phi \ne 0$), masalah bergeser ke CRT.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan struktur KPK dengan rekayasa sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan langsung semua periode tanpa membagi FPB.</p>
  </details>

  <details>
  <summary><h3>C. Desain algoritma Euclidean rhythm dalam musik</h3></summary>
  <p><strong>Catatan:</strong> Distribusi merata $k$ ketukan dalam $n$ slot waktu menggunakan alur Euclid (Bjorklund).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk pola ritme merata seperti <em>tresillo</em> atau <em>bossa nova</em> secara matematis.</p>
  <h4>Poin bahasan</h4>
  <p>Pengulangan penggabungan sisa pada algoritma Euclid menyebar ketukan sejauh mungkin satu sama lain. Rujukan: [S4] Sec. 4.5.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E(k, n)$: sebaran paling merata dari $k$ pulsa dalam $n$ langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari $k$ gugus <code>[1]</code> dan $n-k$ gugus <code>[0]</code>. 2) Pasangkan sisa gugus seperti langkah pengurangan Euclid. 3) Ulangi hingga sisa gugus $\le 1$ lalu gabungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$E(3, 8)$ menghasilkan <code>[10010010]</code> (pola <em>tresillo</em> Kuba). $E(5, 8)$ menghasilkan <code>[10110110]</code> (pola <em>cinquillo</em>). Latihan: Bangun pola $E(4, 12)$ dan cek kesimetriannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi kreatif non-numerik dari struktur langkah Euclid.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan universalitas algoritma di luar matematika murni.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pola selalu seragam sempurna ketika $k \nmid n$.</p>
  </details>

  <details>
  <summary><h3>D. Titik kisi pada segmen garis dan geometri diskret</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak titik berkoordinat bulat tepat di antara dua titik $(x_1, y_1)$ dan $(x_2, y_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan FPB selisih koordinat dalam grafik komputer dan geometri kisi.</p>
  <h4>Poin bahasan</h4>
  <p>Banyaknya titik kisi interior pada segmen garis adalah $\gcd(|\Delta x|, |\Delta y|) - 1$. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{interior}} = \gcd(|x_2-x_1|, |y_2-y_1|) - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\Delta x = |x_2-x_1|$ dan $\Delta y = |y_2-y_1|$. 2) Hitung $g = \gcd(\Delta x, \Delta y)$. 3) Titik kisi termasuk ujung adalah $g+1$, dan interior adalah $g-1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $(1, 2)$ ke $(13, 10)$: $\Delta x=12, \Delta y=8 \implies g=4$, terdapat $3$ titik kisi interior: $(4,4), (7,6), (10,8)$. Latihan: Hitung jumlah titik kisi pada segmen $(0,0)$ ke $(25, 35)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar teorema Pick untuk luas poligon kisi.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi visual dan intuitif FPB pada bidang Kartesius.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi 1 ketika diminta titik interior saja.</p>
  </details>

  <details>
  <summary><h3>E. Koreksi galat kode dan sandi geser/afin</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan invers modular pada dekripsi sandi afin $C \equiv aP + b \pmod{26}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan kunci pengali $a$ koprima dengan ukuran alfabet agar dekripsi tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Dekripsi sandi afin memerlukan $a^{-1} \bmod 26$, sehingga hanya ada $\varphi(26)=12$ pilihan kunci $a$ yang sah. Rujukan: [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P \equiv a^{-1}(C - b) \pmod{26}, \quad \gcd(a, 26)=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa $\gcd(a, 26) = 1$. 2) Cari $a^{-1} \bmod 26$ menggunakan Extended Euclid. 3) Dekripsi setiap huruf menggunakan $a^{-1}(C - b) \bmod 26$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kunci $(a=5, b=8)$, invers $5^{-1} \bmod 26 = 21$ (karena $105 = 4\cdot 26+1$), sehingga dekripsi adalah $21(C-8) \bmod 26$. Latihan: Tentukan mengapa $a=4$ tidak sah untuk alfabet 26 huruf.</p>
  <h4>Batas Cakupan</h4>
  <p>Sandi afin bersifat edukatif dan tidak aman untuk kriptografi modern.</p>
  <h4>Keterkaitan</h4>
  <p>Pengenalan ringan menuju kriptografi kunci publik di cabang lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $a$ genap atau $13$ sehingga dua huruf polos terpetakan ke huruf sandi sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Klasik dan Studi Kasus Audit Bukti</h2></summary>
<p><strong>Catatan:</strong> Melatih kepekaan memeriksa bukti keterbagian, Bézout, dan Diophantine yang tampak benar.</p>

  <details>
  <summary><h3>A. Salah mengira $ax+by=d \implies \gcd(a,b)=d$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan syarat perlu dan syarat cukup dalam identitas Bézout.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan logika paling sering pada pembuktian teori bilangan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika $ax+by=d$, kita hanya boleh menyimpulkan $\gcd(a,b) \mid d$, kecuali saat $d=1$. Rujukan: [S2] Ch. 2.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$ax + by = d \implies \gcd(a,b) \mid d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah $d = 1$. 2) Bila $d \gt  1$, cari contoh tandingan di mana $\gcd(a,b)$ adalah faktor sejati dari $d$. 3) Tambahkan bukti $d \mid a$ dan $d \mid b$ agar sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $6(2) + 9(-1) = 3$ hanya membuktikan $\gcd(6,9) \mid 3$, padahal $6(1)+9(0)=6$ tidak berarti $\gcd(6,9)=6$. Latihan: Perbaiki bukti salah yang menyimpulkan $\gcd(2n+3, n+1)=1$ dari persamaan yang menghasilkan $2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketajaman logika pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah cacat pembuktian fatal pada ujian dan jurnal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan arah kebalikan teorema Bézout tanpa memeriksa $d=1$.</p>
  </details>

  <details>
  <summary><h3>B. Mencoret faktor pada kongruensi tanpa membagi modulus</h3></summary>
  <p><strong>Catatan:</strong> Contoh nyata solusi palsu dan solusi hilang akibat pencoretan ceroboh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiagnosis kesalahan pada penyelesaian kongruensi linier.</p>
  <h4>Poin bahasan</h4>
  <p>Mencoret $c$ pada $ca \equiv cb \pmod m$ tanpa membagi $m$ oleh $\gcd(c,m)$ menghilangkan solusi sah. Rujukan: [S2] Ch. 4.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$ca \equiv cb \pmod m \iff a \equiv b \pmod{m/\gcd(c,m)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah $\gcd(c,m) = 1$. 2) Bila $\gt 1$, ganti modulus menjadi $m/\gcd(c,m)$. 3) Angkat kembali seluruh $d$ wakil solusi ke modulo $m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyelesaikan $4x \equiv 8 \pmod{12}$: mencoret 4 memberi hanya $x \equiv 2 \pmod{12}$, kehilangan solusi sah $5, 8,$ dan $11$. Latihan: Temukan seluruh solusi yang hilang dari $6x \equiv 12 \pmod{18}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan Lemma Euclid di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun disiplin aljabar modular.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan $\mathbb{Z}/m\mathbb{Z}$ komposit seperti lapangan $\mathbb{R}$.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap FPB dapat didistribusikan ke penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Uji contoh tandingan untuk kesalahan $\gcd(a+b, c) = \gcd(a,c) + \gcd(b,c)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi sifat palsu yang sering muncul pada penyederhanaan ekspresi.</p>
  <h4>Poin bahasan</h4>
  <p>Hanya berlaku $\gcd(a+kc, c) = \gcd(a,c)$ ketika satu argumen merupakan kelipatan argumen lainnya. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\gcd(a+b, c) \ne \gcd(a,c) + \gcd(b,c)$ secara umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji klaim aljabar dengan bilangan kecil $(1, 1, 2)$. 2) Bandingkan ruas kiri dan ruas kanan. 3) Ganti dengan sifat yang benar: $\gcd(a+b, c) = \gcd(a, c)$ hanya jika $c \mid b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $a=1, b=1, c=2$: $\gcd(2,2)=2$, sedangkan $\gcd(1,2)+\gcd(1,2)=1+1=2$ (kebetulan!), tetapi untuk $(1,2,3)$: $\gcd(3,3)=3 \ne 1+1=2$. Latihan: Cari contoh tandingan untuk $\gcd(ab, c) = \gcd(a,c)\gcd(b,c)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan penting memverifikasi klaim aljabar dengan contoh tandingan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian saat menyederhanakan soal olimpiade.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kecocokan kebetulan membuktikan identitas umum.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan urutan pembagian pada bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Audit kasus $a \lt  0$ atau $b \lt  0$ dalam hasil bagi dan sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan ketidakkonsistenan sisa negatif dalam bukti teoritis maupun kode.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Pembagian mensyaratkan $0 \le r \lt  |b|$ agar hasil $(q, r)$ tunggal. Rujukan: [S1] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a = bq + r, \quad 0 \le r \lt  |b|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa tanda $r$ yang dihasilkan. 2) Bila $r \lt  0$, kurangi $q$ sebesar $1$ (untuk $b\gt 0$) dan tambah $r$ sebesar $b$. 3) Uji ulang $bq + r = a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $a=-25, b=6$: menulis $-25 = 6(-4) - 1$ salah karena $-1 \lt  0$; yang sah adalah $-25 = 6(-5) + 5$. Latihan: Perbaiki $-41 = 7(-5) - 6$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menguatkan disiplin Bab 1.C–D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi antara definisi dan implementasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sifat $0 \le |r| \lt  |b|$ untuk mengklaim ketunggalan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit mandiri bukti Euclid–Bézout</h3></summary>
  <p><strong>Catatan:</strong> Lima pertanyaan verifikasi cepat sebelum menyerahkan solusi atau kode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan syarat tepi, tanda, dan validitas kesimpulan secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist mencakup: kasus nol/negatif, syarat $d \mid c$, normalisasi modulus, jumlah solusi, dan uji substitusi balik. Rujukan: [S2] Ch. 2.4–2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Sah} \iff \text{syarat terpenuhi} \land \text{uji balik benar}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan tak ada pembagian dengan nol. 2) Verifikasi setiap penggunaan Lemma Euclid menyebut syarat koprima. 3) Cek ketepatan tanda pada $ax+by=d$. 4) Substitusi balik satu jawaban numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit terhadap $17x \equiv 1 \pmod{43} \implies x=38$: cek $17\cdot 38 = 646$, $646 - 1 = 645 = 15\cdot 43$ (lolos!). Latihan: Gunakan checklist ini untuk memeriksa solusi $252x+198y=54$.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kontrol mutu penulisan bukti di seluruh seri Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh keterampilan teknis Bab 1–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan jawaban akhir tanpa substitusi balik sederhana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan Peta Lanjut Teori Bilangan</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh hasil Euclid, Bézout, FPB-KPK, dan invers modular dalam satu kajian terpadu.</p>

  <details>
  <summary><h3>A. Tabel terpadu Euclid, Bézout, dan pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Satu pasangan bilangan besar dianalisis lewat ketiga sudut pandang secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca satu proses pembagian Euclid sebagai FPB, kombinasi linier, sekaligus konvergen pecahan lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Studi kasus $(1071, 462)$ memadukan seluruh keluaran dari satu tabel perhitungan tunggal. Rujukan: [S1] Ch. 1.3 &amp; Ch. 7.1. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1071 = 2\cdot 462 + 147;\; 462 = 3\cdot 147 + 21;\; 147 = 7\cdot 21 + 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat semua hasil bagi $[2; 3, 7]$. 2) Baca sisa tak nol terakhir $\gcd = 21$. 3) Terapkan tabel maju untuk $1071(-3)+462(7)=21$. 4) Verifikasi konvergen kedua terakhir $7/3$ memenuhi $1071(3)-462(7)=-21$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari satu tabel untuk $(1071,462)$ diperoleh $\gcd=21$, $\operatorname{lcm}=23.562$, Bézout $(-3,7)$, dan pecahan lanjut $[2;3,7]$. Latihan: Buat tabel terpadu serupa untuk pasangan $(252, 198)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Merangkum benang merah Bab 2, 4, 7, dan 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan satu halaman untuk seluruh buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang Euclid secara terpisah untuk masing-masing pertanyaan.</p>
  </details>

  <details>
  <summary><h3>B. Diagram implikasi dari WOP ke UFD</h3></summary>
  <p><strong>Catatan:</strong> Rantai logika: WOP $\to$ Pembagian $\to$ Euclid $\to$ Bézout $\to$ Lemma Euclid $\to$ TFA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan deduktif antar teorema fundamental aritmatika.</p>
  <h4>Poin bahasan</h4>
  <p>Tidak ada teorema yang berdiri sendiri; masing-masing bergantung ketat pada tautan sebelumnya. Rujukan: [S2] Ch. 2.2–2.5. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{WOP} \implies \text{DivAlg} \implies \text{Bézout} \implies \text{Lemma Euclid} \implies \text{UFD}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Telusuri tiap panah implikasi dan sebutkan hipotesis yang dipakai. 2) Cek mengapa memutus satu panah (seperti gagalnya DivAlg di $\mathbb{Z}[\sqrt{-5}]$) meruntuhkan UFD. 3) Gunakan peta ini untuk meninjau ulang buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathbb{Z}[i]$, karena DivAlg berlaku, otomatis seluruh rantai hingga UFD berlaku tanpa bukti tambahan. Latihan: Jelaskan satu contoh gelanggang di mana rantai putus di langkah Pembagian.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta struktur pembuktian menyeluruh untuk tingkat sarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan Teori Bilangan dasar dengan Aljabar Abstrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Lemma Euclid dapat dibuktikan dari UFD tanpa membentuk argumen sirkular.</p>
  </details>

  <details>
  <summary><h3>C. Uji sintesis kasus komposit modular</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan gabungan invers modular, kongruensi, dan Diophantine dalam satu studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan semua perkakas buku pada soal terintegrasi multi-langkah.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh sintesis: cari bilangan bulat terkecil $n \gt  100$ yang memenuhi $n \equiv 5 \pmod{17}$ dan $n \equiv 8 \pmod{43}$. Rujukan: [S1] Ch. 2.3 &amp; [S3] Ch. 1.2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n = 5 + 17k \equiv 8 \pmod{43} \implies 17k \equiv 3 \pmod{43}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $n = 5 + 17k$. 2) Substitusi ke kongruensi kedua. 3) Gunakan $17^{-1} \bmod 43 = 38$ untuk memperoleh $k \equiv 114 \equiv 28 \pmod{43}$. 4) Hitung $n = 5 + 17(28) = 481$ lalu cek terhadap kedua modulus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi $481 = 28\cdot 17 + 5$ dan $481 = 11\cdot 43 + 8$, keduanya tepat! Latihan: Cari bilangan positif terkecil $n$ yang memenuhi $n \equiv 4 \pmod{11}$ dan $n \equiv 7 \pmod{19}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penguasaan alur solusi terpadu.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar alami menuju Rumpun 02 (Teorema Sisa Tiongkok).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mensubstitusi balik $k$ ke persamaan $n = 5 + 17k$.</p>
  </details>

  <details>
  <summary><h3>D. Ringkasan batas cakupan dan jembatan ke buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kesinambungan mulus dengan Buku 01, 02, 04, dan 05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui di buku mana lanjutan topik seperti prima, kongruensi, atau kriptografi berada.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan jelas: keterbagian/TFA di Buku 01–02, Euclid/Bézout di Buku 03, distribusi prima di Buku 04, pseudoprime di Buku 05. Rujukan: [S1] Ch. 1–2. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Rumpun 01}: \text{Buku 01} \to \text{Buku 02} \to \text{Buku 03} \to \text{Buku 04} \to \text{Buku 05}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Petakan konsep yang telah tuntas di Buku 03. 2) Identifikasi topik yang sengaja tidak dibahas (RSA penuh, faktorisasi besar). 3) Tentukan bacaan lanjut sesuai minat teori atau komputasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembaca yang ingin melanjutkan ke uji prima cepat dapat melompat ke Buku 05; yang ingin analisis sebaran prima menuju Buku 04. Latihan: Identifikasi dua prasyarat dari Buku 03 yang diperlukan saat mempelajari Teorema Sisa Tiongkok.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga kerapian batas kurikulum antar 39 buku Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup arsitektural buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari topik faktorisasi RSA atau uji Miller-Rabin di dalam Buku 03.</p>
  </details>

  <details>
  <summary><h3>E. Latihan komprehensif akhir (integer, polinomial, Gauss)</h3></summary>
  <p><strong>Catatan:</strong> Tiga soal puncak yang merangkai ketiga domain Euclid dalam buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketuntasan pemahaman lintas domain setelah menuntaskan seluruh bab.</p>
  <h4>Poin bahasan</h4>
  <p>Satu soal masing-masing untuk $\mathbb{Z}$, $\mathbb{F}_2[x]$, dan $\mathbb{Z}[i]$. Rujukan: [S1] Ch. 1.3 &amp; Ch. 9.6. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbb{Z} \; (v=|n|), \quad F[x] \; (v=\deg P), \quad \mathbb{Z}[i] \; (v=a^2+b^2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan versi integer memakai tabel maju. 2) Selesaikan versi polinomial dengan normalisasi monik. 3) Selesaikan versi Gauss dengan pembulatan kisi terdekat dan cek penurunan norma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Integer: $37x+100y=1 \implies x=-27, y=10$. Polinomial: $\gcd(x^4+x+1, x^2+1) = 1$ di $\mathbb{F}_2[x]$. Gauss: $\gcd(7+i, 3+i) = 1-i$ (atau asosiasinya $1+i$) di $\mathbb{Z}[i]$. Latihan: Kerjakan dan verifikasi ketiga domain dengan substitusi balik.</p>
  <h4>Batas Cakupan</h4>
  <p>Disarankan dikerjakan tanpa kalkulator simbolik terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Evaluasi puncak kompetensi Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan pembagian bilangan bulat pada domain $\mathbb{F}_2[x]$ atau $\mathbb{Z}[i]$.</p>
  </details>

  <details>
  <summary><h3>F. Lembar periksa dimensi dan validasi akhir buku</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan identitas numerik dan struktur untuk verifikasi akhir sebelum produksi naskah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kekeliruan notasi, syarat berlakunya teorema, atau inkonsistensi hitungan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecekan tiga identitas utama: $ax+by=d$, $\gcd \cdot \operatorname{lcm} = |ab|$, dan $a\cdot a^{-1} \equiv 1 \pmod m$. Rujukan: [S1]–[S4]. </p>
  <h4>Definisi &amp; notasi</h4>
  <p>$ax + by = d, \quad \gcd(a,b)\operatorname{lcm}(a,b)=|ab|, \quad a\cdot a^{-1} \equiv 1 \pmod m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa konsistensi tanda pada semua nilai negatif. 2) Pastikan seluruh contoh angka diuji ulang secara independen. 3) Konfirmasi setiap rujukan <code>[S1]</code>–<code>[S4]</code> selaras dengan bab yang dikutip. 4) Tutup naskah dengan glosarium ringkas notasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Validasi cepat: untuk $(252,198)$, $g=18$, $\operatorname{lcm}=2772$, $18\cdot 2772 = 49.896 = 252\cdot 198$, dan $252(4)+198(-5)=18$. Latihan: Lakukan validasi akhir serupa pada pasangan $(17, 43)$ dan inversnya $38$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup teknis kesiapan produksi ebook.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh daftar periksa sepanjang buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan kasus tepi $b=0$ atau $a\lt 0$.</p>
  </details>

</details>
