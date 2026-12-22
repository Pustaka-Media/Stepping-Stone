<h1>Akar Primitif, Ordo Bilangan, dan Teori Indeks</h1>

<p>Cetak biru ini merancang buku <strong>Akar Primitif, Ordo Bilangan, dan Teori Indeks</strong> (Buku 13, Cabang 12. Teori Bilangan, Rumpun 03. Fungsi Aritmetik dan Akar Primitif). Buku ini membahas secara sistematis ordo perkalian ord_m(a), sifat keterbagian eksponen, ordo pangkat dan hasil kali, definisi dan klasifikasi keberadaan akar primitif (Teorema Gauss: 2, 4, p^k, 2p^k), konstruksi dan penurunan seluruh akar primitif, teori indeks (logaritma diskret) beserta hukum aljabar dan ganti basis, penyelesaian kongruensi linier, pangkat, dan eksponensial via indeks, cacah akar primitif φ(φ(m)), kaitan ordo dengan residu kuadratik, daftar kesalahan umum, latihan bertingkat, aplikasi praktis (LCG, riffle shuffle, penjadwalan, pengkabelan), penaksiran proporsi akar primitif, serta kajian kasus lengkap tabel indeks modulo 17.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Fungsi aritmetik dasar, fungsi totien Euler, Teorema Fermat, Euler, dan Wilson berada pada Buku 10–12. Penerapan ordo 10 untuk pecahan desimal periodik dibahas pada Buku 14. Residu kuadratik formal, simbol Legendre/Jacobi, dan Hukum Resiprokusi Kuadratik berada pada Rumpun 04 (Buku 15–19).</p>

<h2>Daftar Bab Buku 13</h2>
<ol>
<li>Bab 1: Gagasan ordo bilangan (6 subbab)</li>
<li>Bab 2: Menghitung ordo (5 subbab)</li>
<li>Bab 3: Sifat ordo (5 subbab)</li>
<li>Bab 4: Gagasan akar primitif (6 subbab)</li>
<li>Bab 5: Keberadaan akar primitif (5 subbab)</li>
<li>Bab 6: Mencari akar primitif (5 subbab)</li>
<li>Bab 7: Teori indeks (6 subbab)</li>
<li>Bab 8: Menyelesaikan dengan indeks (5 subbab)</li>
<li>Bab 9: Jumlah akar primitif (5 subbab)</li>
<li>Bab 10: Ordo dan sisa kuadratik (5 subbab)</li>
<li>Bab 11: Tabel ordo dan akar (5 subbab)</li>
<li>Bab 12: Kesalahan umum ordo (5 subbab)</li>
<li>Bab 13: Latihan menghitung ordo (6 subbab)</li>
<li>Bab 14: Latihan akar primitif (5 subbab)</li>
<li>Bab 15: Soal cerita mencari pembangkit sisa (5 subbab)</li>
<li>Bab 16: Menaksir banyak akar primitif (5 subbab)</li>
<li>Bab 17: Indeks dan tabel logaritma (5 subbab)</li>
<li>Bab 18: Kajian kasus tabel indeks modulo prima kecil (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan ordo bilangan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan ordo perkalian bilangan bulat modulo m sebagai pangkat positif terkecil yang mengembalikan hasil kongruen 1 modulo m, lengkap dengan syarat relatif prima.</p>

  <details>
  <summary><h3>A. Pangkat terkecil yang bersisa satu modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan makna ordo perkalian ord_m(a) melalui deret pangkat a^1, a^2, a^3, ... modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib gcd(a, m) = 1 agar pangkat a^k bisa mencapai sisa 1</li>
    <li>Pembandingan deret pangkat modulo m untuk nilai basis berbeda</li>
    <li>Keterhubungan langsung dengan Teorema Euler a^{φ(m)} ≡ 1 (mod m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m ≥ 2 dan a ∈ ℤ dengan gcd(a, m) = 1, ordo perkalian a modulo m (ditulis ord_m(a)) adalah bilangan bulat positif terkecil k sedemikian sehingga a^k ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan gcd(a, m) = 1; jika tidak, ord_m(a) tidak terdefinisi.</li>
    <li>Hitung a^1, a^2, ... mod m secara berulang.</li>
    <li>Berhenti tepat saat hasil pertama kali sama dengan 1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 7, a = 2: 2^1 ≡ 2, 2^2 ≡ 4, 2^3 ≡ 1 (mod 7), sehingga ord_7(2) = 3. Latihan: tentukan ord_7(4) dengan cara yang sama (hasil: 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas definisi ordo secara komputasi dasar; pembuktian eksistensi akar primitif dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Teorema Fermat dan Euler pada Buku 10–12. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung ordo untuk bilangan yang berbagi faktor dengan m, misalnya mencari ord_6(2) padahal gcd(2, 6) = 2 ≠ 1.</p>

  </details>

  <details>
  <summary><h3>B. Syarat relatif prima dan ketiadaan ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan pangkat suatu basis tidak akan pernah mencapai sisa 1 modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh faktor persekutuan d = gcd(a, m) > 1 pada setiap pangkat a^k</li>
    <li>Mengapa a^k selalu kelipatan d untuk k ≥ 1</li>
    <li>Penggunaan algoritma Euclid untuk saringan awal sebelum menghitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = gcd(a, m) > 1, maka untuk setiap k ≥ 1 berlaku d | a^k dan d | m, sehingga a^k − 1 tidak mungkin habis dibagi m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung d = gcd(a, m).</li>
    <li>Jika d > 1, simpulkan langsung bahwa ord_m(a) tidak ada.</li>
    <li>Jika d = 1, lanjutkan pencarian pangkat terkecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = 12, hanya elemen {1, 5, 7, 11} yang memiliki ordo karena relatif prima dengan 12. Latihan: sebutkan semua elemen berordo di modulo 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat domain ordo; sistem residu tereduksi rinci berada di Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke fungsi totien Euler pada Buku 10. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap bilangan 1 ≤ a ≤ m−1 selalu memiliki ordo tanpa memeriksa apakah gcd(a, m) = 1.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan ordo dengan siklus pangkat berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa deret pangkat a^k (mod m) bersifat periodik murni dengan panjang periode tepat ord_m(a).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa a^i ≡ a^j (mod m) setara dengan i ≡ j (mod ord_m(a))</li>
    <li>Pola berulang pada sisa pangkat 2 mod 7: (2, 4, 1, 2, 4, 1, ...)</li>
    <li>Manfaat pengurangan eksponen besar modulo ord_m(a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika k = ord_m(a) dan gcd(a, m) = 1, maka barisan (a^n mod m)_{n≥0} memiliki tepat k nilai berbeda yang berulang terus-menerus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan k = ord_m(a).</li>
    <li>Bagi eksponen besar N dengan k untuk memperoleh sisa r = N mod k.</li>
    <li>Evaluasi a^N ≡ a^r (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena ord_7(2) = 3, maka 2^{100} ≡ 2^{100 mod 3} = 2^1 = 2 (mod 7). Latihan: hitung 2^{2026} mod 7 (hasil: 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas penyederhanaan pangkat via ordo; reduksi umum memakai φ(m) sudah diulas di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan analisis periode desimal di Buku 14. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen modulo m alih-alih modulo ord_m(a) saat menghitung a^N mod m.</p>

  </details>

  <details>
  <summary><h3>D. Ordo identitas satu dan elemen minus satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan nilai ordo dua elemen khusus yang selalu muncul di setiap modulus m ≥ 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakterisasi tunggal: ord_m(a) = 1 jika dan hanya jika a ≡ 1 (mod m)</li>
    <li>Untuk m ≥ 3, (−1)^1 ≡ m−1 dan (−1)^2 ≡ 1 sehingga ord_m(−1) = 2</li>
    <li>Kasus khusus m = 2 di mana −1 ≡ 1 (mod 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen identitas 1 selalu berordo 1. Untuk m ≥ 3, elemen m−1 ≡ −1 (mod m) selalu berordo 2 karena (−1)^2 ≡ 1 dan −1 ≢ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah a ≡ 1 (mod m); jika ya, ordo = 1.</li>
    <li>Periksa apakah a ≡ −1 (mod m) dan m ≥ 3; jika ya, ordo = 2.</li>
    <li>Untuk elemen lain, ordo selalu memenuhi k ≥ 3.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = 15, ord_15(1) = 1 dan ord_15(14) = ord_15(−1) = 2. Selain itu ord_15(4) = 2 karena 4^2 = 16 ≡ 1 (mod 15). Latihan: cari semua elemen berordo 2 mod 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengulas elemen berordo 1 dan 2; klasifikasi penuh solusi x^2 ≡ 1 (mod m) berada di Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 10 mengenai hubungan ordo dan sisa kuadratik. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya −1 yang mungkin berordo 2 pada modulus komposit, padahal mod 15 memiliki 4, 11, dan 14.</p>

  </details>

  <details>
  <summary><h3>E. Latihan penelusuran ordo modulo kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian komputasi menentukan ordo seluruh elemen residu tereduksi pada modulus kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar lengkap ordo modulo 7 dan modulo 9</li>
    <li>Pemeriksaan silang setiap hasil dengan pembagi φ(m)</li>
    <li>Interpretasi sebaran nilai ordo pada satu modulus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m = 7 (φ(7) = 6), himpunan ord_7(a) termuat dalam {1, 2, 3, 6}. Untuk m = 9 (φ(9) = 6), himpunan ord_9(a) juga termuat dalam {1, 2, 3, 6}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftarkan semua a dengan gcd(a, m) = 1.</li>
    <li>Daftarkan pembagi positif φ(m) terurut naik.</li>
    <li>Uji a^d ≡ 1 (mod m) mulai dari pembagi d terkecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 7: ord(1)=1, ord(6)=2, ord(2)=ord(4)=3, ord(3)=ord(5)=6. Latihan: lengkapi daftar ord_9(a) untuk a ∈ {1, 2, 4, 5, 7, 8}.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengantar; teknik optimasi untuk modulus sedang dikembangkan pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi menuju definisi akar primitif di Bab 4. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu elemen negatif atau lupa memverifikasi pembagian sisa saat berpindah pangkat.</p>

  </details>

  <details>
  <summary><h3>F. Mengenali ordo maksimum sebagai pintu akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kasus ord_m(a) = φ(m) dengan konsep pembangkit seluruh sistem residu tereduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara ordo pembagi sejati dan ordo penuh φ(m)</li>
    <li>Pengamatan bahwa ord_7(3) = 6 = φ(7) menghasilkan seluruh {1..6}</li>
    <li>Pratinjau perbedaan mod 7 (ada akar primitif) dan mod 8 (tidak ada)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan g dengan gcd(g, m) = 1 disebut memiliki ordo maksimum apabila ord_m(g) = φ(m); elemen inilah yang kelak disebut akar primitif modulo m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung nilai φ(m).</li>
    <li>Cari apakah ada a dengan ord_m(a) = φ(m).</li>
    <li>Bandingkan himpunan {a^1, ..., a^{φ(m)}} mod m dengan sistem residu tereduksi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 7, deret pangkat 3 mod 7 adalah {3, 2, 6, 4, 5, 1}, memuat seluruh 6 elemen. Latihan: buktikan tidak ada elemen mod 8 yang berordo φ(8) = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan awal; syarat lengkap keberadaan akar primitif dibahas tuntas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke Bab 4 dan Bab 5. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap modulus pasti memiliki minimal satu elemen berordo φ(m).</p>

  </details>

</details>
<details>
<summary><h2>Bab 2: Menghitung ordo</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan strategi cepat menghitung ord_m(a) dengan membatasi kandidat hanya pada pembagi positif φ(m) dan memakai kuadrat berulang.</p>

  <details>
  <summary><h3>A. Membatasi kandidat pada pembagi positif φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari perhitungan pangkat berurutan yang panjang dengan hanya menguji pembagi d | φ(m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ord_m(a) | φ(m) dari Teorema Euler</li>
    <li>Daftar pembagi φ(m) secara sistematis dari faktorisasi prima φ(m)</li>
    <li>Penghematan langkah uji untuk m prima besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Lagrange untuk (ℤ/mℤ)* menyatakan jika gcd(a, m) = 1, maka ord_m(a) | φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan φ(m) menjadi hasil kali prima.</li>
    <li>Susun semua pembagi positif d dari φ(m) dari kecil ke besar.</li>
    <li>Uji a^d ≡ 1 (mod m) secara berurutan; pembagi pertama yang berhasil adalah ord_m(a).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 13, φ(13) = 12 dengan pembagi {1, 2, 3, 4, 6, 12}. Uji a = 5: 5^1=5, 5^2≡12, 5^3≡8, 5^4≡1 (mod 13), jadi ord_13(5) = 4. Latihan: hitung ord_13(3) (hasil: 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembagi φ(m); penyederhanaan dengan faktor prima φ(m) diuraikan di Subbab 2B.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Teorema Euler pada Buku 10. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung a^5, a^7, a^9 mod 13 padahal 5, 7, 9 bukan pembagi dari 12.</p>

  </details>

  <details>
  <summary><h3>B. Algoritma penurunan pembagi prima φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari ordo secara sangat cepat dengan membagi φ(m) oleh setiap faktor primanya selama hasil tetap ≡ 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat: jika d adalah ordo, maka a^{φ(m)/q} ≢ 1 (mod m) untuk setiap prima q | d</li>
    <li>Langkah reduksi faktor demi faktor dari k = φ(m)</li>
    <li>Perbandingan jumlah uji dibanding pencacahan semua pembagi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan k = φ(m) = q_1^{e_1} ··· q_r^{e_r}, nilai ord_m(a) diperoleh dengan terus membagi k oleh q_i selama a^{k/q_i} ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan k = φ(m).</li>
    <li>Untuk setiap faktor prima q dari φ(m), ulangi: selama q | k dan a^{k/q} ≡ 1 (mod m), ganti k ← k/q.</li>
    <li>Kembalikan nilai k akhir sebagai ord_m(a).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 17 (φ = 16 = 2^4), uji a = 2: 2^8 = 256 ≡ 1 (mod 17) → k=8; 2^4 = 16 ≡ −1 ≢ 1 → berhenti, ord_17(2) = 8. Latihan: tentukan ord_17(4) (hasil: 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma manual efisien; optimasi pemrograman tingkat lanjut dibahas pada bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting untuk uji akar primitif cepat di Bab 6. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti membagi oleh prima q hanya setelah satu kali pengujian berhasil, padahal pangkat q bisa lebih dari 1.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan kuadrat berulang untuk pangkat besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung a^d mod m secara ringkas tanpa meluapnya nilai antara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi biner eksponen d</li>
    <li>Penyimpanan tabel pangkat dua a^{2^j} mod m</li>
    <li>Verifikasi aritmetika dengan angka kecil modulo prima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksponensiasi modular menghitung a^d mod m dengan menguraikan d = ∑ b_j 2^j dan mengalikan a^{2^j} mod m untuk setiap b_j = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah d ke bentuk biner.</li>
    <li>Hitung a^{2^j} mod m melalui pengkuadratan berulang.</li>
    <li>Kalikan nilai yang sesuai bit 1 sambil mereduksi mod m di tiap langkah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 3^6 mod 13: 3^1=3, 3^2=9, 3^4=81≡3 (mod 13). Karena 6 = 4+2, 3^6 ≡ 3·9 = 27 ≡ 1 (mod 13). Latihan: hitung 5^8 mod 17 menggunakan kuadrat berulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan kembali konsep kuadrat berulang dari Buku 06 khusus untuk verifikasi ordo.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar praktis pada Bab 13 dan Bab 14. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pangkat raksasa terlebih dahulu baru membagi m di akhir sehingga rawan salah hitung.</p>

  </details>

  <details>
  <summary><h3>D. Memanfaatkan invers perkalian ord_m(a^{-1})</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempercepat pengisian tabel ordo dengan sifat kesamaan ordo antara suatu elemen dan inversnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ord_m(a) = ord_m(a^{-1})</li>
    <li>Identifikasi pasangan invers (a, b) dengan ab ≡ 1 (mod m)</li>
    <li>Pemotongan separuh beban hitung saat mengisi tabel lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap a dengan gcd(a, m) = 1, berlaku ord_m(a^{-1}) = ord_m(a) karena (a^{-1})^k ≡ 1 ⇔ a^k ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Setelah menemukan k = ord_m(a), temukan invers b = a^{-1} mod m.</li>
    <li>Tetapkan langsung ord_m(b) = k tanpa menguji ulang.</li>
    <li>Catat pasangan elemen yang berinvers diri (a^2 ≡ 1 mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 11, pasangan invers meliputi (2, 6), (3, 4), (5, 9), (7, 8). Karena ord_11(2) = 10, langsung ord_11(6) = 10. Latihan: gunakan fakta ord_13(2) = 12 untuk menentukan ord_13(7).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada simetri ordo pasangan invers; pencarian invers rinci berada di Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penyusunan tabel ordo di Bab 11. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ord_m(m−a) selalu sama dengan ord_m(a), padahal pada mod 7 ord(2)=3 sedangkan ord(5)=6.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat ordo modulo prima 11 dan 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pemakaian saringan pembagi dan sifat invers pada dua prima kecil paling sering diujikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian tabel ord_11(a) lengkap</li>
    <li>Pengisian tabel ord_13(a) lengkap</li>
    <li>Pengecekan jumlah elemen untuk setiap nilai ordo d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada mod p prima, setiap pembagi d | (p−1) memiliki tepat φ(d) elemen berordo d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p−1.</li>
    <li>Hitung ordo satu elemen lalu pakai invers serta pangkatnya.</li>
    <li>Verifikasi ∑_{d | (p−1)} φ(d) = p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 11 (p−1 = 10): ord 1 ada φ(1)=1 elemen ({1}), ord 2 ada φ(2)=1 ({10}), ord 5 ada φ(5)=4 ({3,4,5,9}), ord 10 ada φ(10)=4 ({2,6,7,8}). Latihan: verifikasi cacah elemen setiap ordo mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan hitungan langsung; pembuktian umum cacah elemen berordo d ada di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan konsep sebelum Bab 3. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencocokkan total cacah elemen per ordo terhadap p−1 sebagai uji silang.</p>

  </details>

</details>
<details>
<summary><h2>Bab 3: Sifat ordo</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan teorema-teorema struktural utama ordo: kriteria keterbagian eksponen, ordo pangkat a^k, serta ordo hasil kali elemen dengan ordo relatif prima.</p>

  <details>
  <summary><h3>A. Kriteria keterbagian a^n ≡ 1 (mod m) ⇔ ord_m(a) | n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa ordo membagi setiap eksponen yang menghasilkan sisa 1 modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti menggunakan algoritma pembagian n = q·k + r</li>
    <li>Akibat langsung: a^i ≡ a^j (mod m) ⇔ i ≡ j (mod ord_m(a))</li>
    <li>Penerapan pada pembuktian bahwa setiap bilangan prima p yang membagi Fermat atau Mersenne memenuhi pola tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika k = ord_m(a) dan gcd(a, m) = 1, maka a^n ≡ 1 (mod m) jika dan hanya jika k | n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis n = q·k + r dengan 0 ≤ r < k.</li>
    <li>Gunakan a^n = (a^k)^q · a^r ≡ a^r (mod m).</li>
    <li>Karena k minimal dan 0 ≤ r < k, maka a^r ≡ 1 memaksa r = 0.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 3^8 ≡ 1 (mod 16) tidak memaksa ord=8, diketahui ord_16(3) harus membagi 8 (hasil sebenarnya: ord_16(3) = 4). Latihan: jika 2^p − 1 habis dibagi prima q ganjil, buktikan ord_q(2) = p.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat keterbagian dasar; aplikasi pada bilangan Mersenne/Fermat dirujuk ke Rumpun 01.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema fondasi seluruh Bab 3–9. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik implikasi secara salah: mengira a^n ≡ 1 berarti ord_m(a) = n, bukan ord_m(a) | n.</p>

  </details>

  <details>
  <summary><h3>B. Rumus ordo perpangkatan ord_m(a^k)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ordo setiap pangkat a^k dari ordo asal a tanpa mengulang uji pangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus baku ord_m(a^k) = ord_m(a) / gcd(ord_m(a), k)</li>
    <li>Kasus khusus: ord_m(a^k) = ord_m(a) ⇔ gcd(ord_m(a), k) = 1</li>
    <li>Penerapan cepat untuk mendaftar seluruh akar primitif dari satu akar primitif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila h = ord_m(a) dan k ≥ 1, maka ord_m(a^k) = h / gcd(h, k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan h = ord_m(a).</li>
    <li>Hitung d = gcd(h, k).</li>
    <li>Bagi h dengan d untuk memperoleh ord_m(a^k).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 13, ord_13(2) = 12, maka ord_13(2^4) = 12 / gcd(12, 4) = 3 (cek: 2^4 ≡ 3, dan 3^3 = 27 ≡ 1 mod 13). Latihan: cari ord_17(3^2) diketahui ord_17(3) = 16 (hasil: 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pangkat positif k; k negatif ditangani melalui sifat invers pada Bab 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 9 untuk menghitung jumlah akar primitif. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ord_m(a^k) = ord_m(a) / k padahal rumus yang benar membagi oleh gcd(ord_m(a), k).</p>

  </details>

  <details>
  <summary><h3>C. Ordo hasil kali dua elemen berordo relatif prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika ord_m(a) dan ord_m(b) relatif prima, maka ordo hasil kalinya adalah perkalian kedua ordo tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa ord_m(ab) | ord_m(a)·ord_m(b) selalu berlaku</li>
    <li>Syarat gcd(ord_m(a), ord_m(b)) = 1 agar kesamaan tepat tercapai</li>
    <li>Contoh tandingan saat ordo tidak relatif prima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(r, s) = 1 dengan r = ord_m(a) dan s = ord_m(b), maka ord_m(ab) = r · s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung r = ord_m(a) dan s = ord_m(b).</li>
    <li>Periksa apakah gcd(r, s) = 1.</li>
    <li>Jika ya, simpulkan ord_m(ab) = r·s; jika tidak, ord_m(ab) membagi lcm(r, s) namun bisa lebih kecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 7: ord_7(2) = 3 dan ord_7(6) = 2 dengan gcd(3, 2) = 1, sehingga ord_7(2·6) = ord_7(5) = 6. Latihan: beri contoh pada mod 7 di mana gcd(r, s) > 1 sehingga ord(ab) < lcm(r, s).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada grup perkalian komutatif (ℤ/mℤ)*; perluasan abstrak ada di cabang Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna saat membangun akar primitif dari faktor-faktor ordo pada Bab 6. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ord_m(ab) selalu sama dengan lcm(ord_m(a), ord_m(b)) meski gcd(r, s) > 1.</p>

  </details>

  <details>
  <summary><h3>D. Perilaku ordo pada modulus faktorisasi coprime</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan ord_{mn}(a) dengan ord_m(a) dan ord_n(a) apabila gcd(m, n) = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan Teorema Sisa Tiongkok pada pangkat a^k ≡ 1 (mod mn)</li>
    <li>Rumus ord_{mn}(a) = lcm(ord_m(a), ord_n(a))</li>
    <li>Mengapa modulus komposit mn ganjil tidak pernah punya akar primitif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(m, n) = 1 dan gcd(a, mn) = 1, maka ord_{mn}(a) = lcm(ord_m(a), ord_n(a)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan modulus m·n dengan gcd(m, n) = 1.</li>
    <li>Hitung r = ord_m(a) dan s = ord_n(a).</li>
    <li>Ambil kpk: lcm(r, s).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mod 15 = 3·5 dan a = 2: ord_3(2) = 2, ord_5(2) = 4, sehingga ord_15(2) = lcm(2, 4) = 4 < φ(15) = 8. Latihan: hitung ord_21(2) memakai faktor 3 dan 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan erat dengan fungsi Carmichael λ(m) sebagai pengantar; bahasan mendalam λ(m) ada di Buku 10–12.</p>

  <h4>Keterkaitan</h4>
  <p>Bukti langsung tidak adanya akar primitif mod p·q ganjil di Bab 5. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil kali ord_m(a)·ord_n(a) alih-alih lcm(ord_m(a), ord_n(a)) saat menghitung ord_{mn}(a).</p>

  </details>

  <details>
  <summary><h3>E. Latihan bukti dan penerapan sifat ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji penguasaan tiga teorema sifat ordo melalui pembuktian singkat dan kasus numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian pangkat saling berlainan {a^0, ..., a^{k-1}} modulo m</li>
    <li>Sifat ordo pangkat prima pada p^2</li>
    <li>Penggunaan sifat ordo untuk membatasi pembagi prima bilangan berbentuk 2^n − 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika k = ord_m(a), maka himpunan {1, a, a^2, ..., a^{k-1}} berisi tepat k residu saling tak kongruen modulo m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan a^i ≡ a^j (mod m) dengan 0 ≤ i < j < k.</li>
    <li>Gunakan pencoretan a^i untuk memperoleh a^{j-i} ≡ 1 (mod m).</li>
    <li>Dapatkan kontradiksi terhadap keminimalan k.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap pembagi prima q dari 2^{11} − 1 = 2.047 memenuhi ord_q(2) = 11, sehingga q ≡ 1 (mod 11) dan karena q ganjil, q ≡ 1 (mod 22). Uji q = 23: 2.047 = 23 × 89! Latihan: gunakan metode sama untuk 2^{13} − 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi sifat ordo; uji keprimaan penuh berada di Rumpun 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori ordo dengan aplikasi teori bilangan klasik. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat bahwa pembagi q harus bilangan prima saat memakai q ≡ 1 (mod 2p).</p>

  </details>

</details>
<details>
<summary><h2>Bab 4: Gagasan akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan akar primitif modulo m sebagai generator tunggal seluruh sistem residu tereduksi, sekaligus memperkenalkan perbedaan antara modulus siklik dan non-siklik.</p>

  <details>
  <summary><h3>A. Definisi akar primitif modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan definisi formal akar primitif sebagai elemen dengan ordo tepat sama dengan φ(m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat gcd(g, m) = 1 dan ord_m(g) = φ(m)</li>
    <li>Kesetaraan: {g^1, g^2, ..., g^{φ(m)}} membentuk sistem residu tereduksi mod m</li>
    <li>Pembandingan antara g = 3 (akar primitif mod 7) dan a = 2 (bukan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat g dengan gcd(g, m) = 1 disebut akar primitif modulo m apabila ord_m(g) = φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung nilai φ(m).</li>
    <li>Tentukan ord_m(g).</li>
    <li>Bandingkan: g adalah akar primitif jika dan hanya jika ord_m(g) = φ(m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 9 (φ(9) = 6), g = 2 menghasilkan {2, 4, 8, 7, 5, 1}, seluruh residu tereduksi mod 9; jadi 2 adalah akar primitif mod 9. Latihan: periksa apakah 5 juga akar primitif mod 9 (hasil: ya).</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi umum untuk semua m ≥ 2; teorema klasifikasi penuh m yang punya akar primitif ada di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung teori indeks di Bab 7. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira g adalah akar primitif mod m hanya karena g tidak kongruen ±1 mod m.</p>

  </details>

  <details>
  <summary><h3>B. Akar primitif sebagai pembangkit residu tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat unik bahwa setiap elemen yang relatif prima dengan m dapat ditulis sebagai g^k mod m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi satu-satu antara {0, 1, ..., φ(m)−1} dan (ℤ/mℤ)*</li>
    <li>Representasi g^k sebagai landasan logaritma diskret</li>
    <li>Sifat perkalian pangkat yang mengubah kali menjadi tambah eksponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g akar primitif mod m, maka untuk setiap a dengan gcd(a, m) = 1 terdapat tunggal k ∈ {0, 1, ..., φ(m)−1} sehingga g^k ≡ a (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih akar primitif g mod m.</li>
    <li>Susun daftar berurutan g^0, g^1, ..., g^{φ(m)−1} mod m.</li>
    <li>Pasangkan setiap a ∈ (ℤ/mℤ)* dengan eksponen k yang sesuai.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 11 dengan g = 2: 2^0=1, 2^1=2, 2^2=4, 2^3=8, 2^4=5, 2^5=10, 2^6=9, 2^7=7, 2^8=3, 2^9=6. Latihan: tulis 7 dan 9 sebagai pangkat dari 2 mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat pembangkit; penyelesaian persamaan menggunakan tabel indeks ada di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Inti dari seluruh Bab 7–8. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan pangkat eksponen modulo m, padahal kesamaan eksponen berlaku modulo φ(m).</p>

  </details>

  <details>
  <summary><h3>C. Nilai g^{φ(m)/2} ≡ −1 (mod m) pada modulus dengan akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat penting bahwa pada m ≥ 3 yang memiliki akar primitif g, selalu berlaku g^{φ(m)/2} ≡ −1 (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa g^{φ(m)/2} merupakan akar kuadrat dari 1 yang bukan +1</li>
    <li>Keunikan solusi x^2 ≡ 1 (mod p) pada prima ganjil</li>
    <li>Kegunaan uji cepat untuk menyingkirkan kandidat bukan akar primitif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g akar primitif modulo prima ganjil p, maka g^{(p−1)/2} ≡ −1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Misalkan y = g^{(p−1)/2}.</li>
    <li>Perhatikan y^2 = g^{p−1} ≡ 1 (mod p), sehingga y ≡ ±1 (mod p).</li>
    <li>Karena ord_p(g) = p−1, mustahil y ≡ 1, jadi y ≡ −1 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 13 (p−1 = 12): 2^6 = 64 ≡ 12 ≡ −1 (mod 13), sedangkan 3^6 ≡ 1 (mod 13) sehingga 3 langsung gugur sebagai akar primitif. Latihan: uji apakah 4 mungkin akar primitif mod 17 via 4^8 mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prima ganjil dan m berakar primitif; perluasan ke Kriteria Euler berada di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 10 dan Rumpun 04. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat g^{(p−1)/2} ≡ −1 (mod p) sudah cukup menjamin g akar primitif (padahal perlu cek pembagi ganjil p−1 juga).</p>

  </details>

  <details>
  <summary><h3>D. Akar primitif terkecil untuk prima kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan pola dan contoh akar primitif terkecil g(p) pada prima pertama hingga 29.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar g(p) untuk p = 2, 3, 5, 7, 11, 13, 17, 19, 23, 29</li>
    <li>Pengamatan mengapa 2 sering tetapi tidak selalu menjadi akar primitif (mis. gagal pada p = 7, 17, 23)</li>
    <li>Catatan konjektur Artin secara ringkas sebagai wawasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar primitif terkecil g(p) adalah bilangan bulat positif terkecil g ≥ 1 sehingga ord_p(g) = p−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji g = 2, 3, 4, ... berurutan.</li>
    <li>Gunakan saringan faktor prima p−1 dari Bab 2B.</li>
    <li>Hentikan segera saat akar primitif pertama ditemukan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk prima awal: g(3)=2, g(5)=2, g(7)=3, g(11)=2, g(13)=2, g(17)=3, g(19)=2, g(23)=5, g(29)=2. Latihan: buktikan 2 bukan akar primitif mod 23 karena 2^{11} ≡ 1 (mod 23).</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan konjektur Artin hanya sekilas; bukti analitik lanjutan di luar cakupan Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat pada Bab 11 dan Bab 18. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira g(p) selalu bilangan prima atau selalu bernilai 2 atau 3 untuk semua prima besar.</p>

  </details>

  <details>
  <summary><h3>E. Modulus tanpa akar primitif sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan contoh konkret m = 8, m = 12, dan m = 15 di mana ordo maksimum selalu kurang dari φ(m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar ordo lengkap pada mod 8 (maks 2 < 4)</li>
    <li>Daftar ordo lengkap pada mod 12 (maks 2 < 4)</li>
    <li>Daftar ordo lengkap pada mod 15 (maks 4 < 8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah modulus m dikatakan tidak memiliki akar primitif apabila max{ord_m(a) : gcd(a, m) = 1} < φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung φ(m) dan semua elemen relatif prima dengan m.</li>
    <li>Tentukan ord_m(a) untuk tiap elemen.</li>
    <li>Jika tidak satu pun mencapai φ(m), simpulkan m tidak memiliki akar primitif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 8: {1, 3, 5, 7} memiliki kuadrat 1^2=1, 3^2=9≡1, 5^2=25≡1, 7^2=49≡1, sehingga ordo maksimum hanya 2 < φ(8) = 4. Latihan: periksa mod 12 dengan cara yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar visual menuju bukti Teorema Akar Primitif di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke sifat faktorisasi coprime di Bab 3D. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan akar primitif disebabkan φ(m) yang kecil, bukan oleh struktur pangkat 2 atau dua faktor prima ganjil.</p>

  </details>

  <details>
  <summary><h3>F. Latihan verifikasi keanggotaan akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemeriksaan cepat apakah pasangan (g, m) yang diberikan merupakan akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saringan ganda: gcd(g, m) = 1 dan g^{φ(m)/q} ≢ 1 (mod m)</li>
    <li>Verifikasi 2 pada mod 9 dan 3 pada mod 14</li>
    <li>Mengapa g = 1 hanya akar primitif untuk m = 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan g adalah akar primitif mod m jika dan hanya jika gcd(g, m) = 1 serta untuk setiap faktor prima q | φ(m) berlaku g^{φ(m)/q} ≢ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan gcd(g, m) = 1.</li>
    <li>Faktorkan φ(m) menjadi prima-prima berbeda q_1, ..., q_r.</li>
    <li>Uji g^{φ(m)/q_i} mod m; bila semuanya ≠ 1, maka g adalah akar primitif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji g = 3 mod 14 (φ(14) = 6 = 2·3): 3^3 = 27 ≡ 13 ≠ 1 dan 3^2 = 9 ≠ 1 (mod 14), jadi 3 adalah akar primitif mod 14! Latihan: uji g = 5 mod 18 (hasil: ya).</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi keanggotaan; teknik konstruksi sistematis berada di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk Bab 14 (latihan akar primitif). Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji hanya satu faktor prima dari φ(m) lalu langsung menyimpulkan g adalah akar primitif.</p>

  </details>

</details>
<details>
<summary><h2>Bab 5: Keberadaan akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan Teorema Akar Primitif Gauss secara lengkap: m memiliki akar primitif jika dan hanya jika m ∈ {2, 4, p^k, 2p^k} untuk prima ganjil p dan k ≥ 1.</p>

  <details>
  <summary><h3>A. Ketiadaan akar primitif untuk m = 2^k (k ≥ 3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi bahwa a^{2^{k-2}} ≡ 1 (mod 2^k) untuk setiap bilangan ganjil a dan k ≥ 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus dasar k = 3: a^2 ≡ 1 (mod 8) untuk setiap a ganjil</li>
    <li>Langkah induksi: jika a^{2^{k-2}} = 1 + t·2^k, kuadratkan untuk mod 2^{k+1}</li>
    <li>Konsekuensi ord_{2^k}(a) ≤ 2^{k-2} < φ(2^k) = 2^{k-1}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan ganjil a dan setiap bilangan bulat k ≥ 3, berlaku a^{φ(2^k)/2} = a^{2^{k-2}} ≡ 1 (mod 2^k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Buktikan dasar k = 3 dengan memeriksa 1, 3, 5, 7 mod 8.</li>
    <li>Asumsikan a^{2^{k-2}} = 1 + t·2^k untuk suatu t ∈ ℤ.</li>
    <li>Kuadratkan kedua ruas: a^{2^{k-1}} = 1 + t·2^{k+1} + t^2·2^{2k} ≡ 1 (mod 2^{k+1}).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k = 4 (m = 16, φ = 8): setiap ganjil a memenuhi a^4 ≡ 1 (mod 16), misalnya 3^4 = 81 ≡ 1 dan 5^4 = 625 ≡ 1. Latihan: cek ord_16(7) (hasil: 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kasus 2^k; penggantian dengan struktur (ℤ/2^kℤ)* ≅ C_2 × C_{2^{k-2}} hanya disebutkan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian pertama Teorema Akar Primitif Gauss. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira m = 2^k juga tidak punya akar primitif untuk k = 1 dan k = 2 (padahal m = 2 punya g = 1 dan m = 4 punya g = 3).</p>

  </details>

  <details>
  <summary><h3>B. Ketiadaan akar primitif untuk hasil kali dua faktor coprime > 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika m = u·v dengan gcd(u, v) = 1 dan u, v ≥ 3, maka m tidak memiliki akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti φ(u) dan φ(v) keduanya genap untuk u, v ≥ 3</li>
    <li>Perbandingan lcm(φ(u), φ(v)) ≤ φ(u)φ(v)/2 < φ(uv)</li>
    <li>Ketiadaan akar primitif pada seluruh modulus komposit bernilai dua prima ganjil atau lebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(u, v) = 1 dan u, v ≥ 3, berlaku a^{φ(uv)/2} ≡ 1 (mod uv) bagi setiap a yang relatif prima dengan uv.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan φ(u) dan φ(v) sama-sama bilangan genap.</li>
    <li>Hitung L = lcm(φ(u), φ(v)); karena 2 | gcd(φ(u), φ(v)), maka L ≤ φ(u)φ(v)/2 = φ(uv)/2.</li>
    <li>Berdasarkan Teorema Euler, a^L ≡ 1 (mod u) dan (mod v), jadi a^L ≡ 1 (mod uv).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 21 = 3·7: φ(3) = 2, φ(7) = 6, sehingga lcm(2, 6) = 6 < φ(21) = 12; tidak ada akar primitif mod 21. Latihan: buktikan mod 35 tidak punya akar primitif.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat perlu; bagian cukup untuk p^k dan 2p^k dibahas pada Subbab 5C–5E.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sisi negatif klasifikasi Gauss. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mod 2·p^k tidak punya akar primitif karena merupakan perkalian dua faktor (padahal φ(2) = 1 ganjil!).</p>

  </details>

  <details>
  <summary><h3>C. Keberadaan akar primitif modulo prima ganjil p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan garis besar bukti Lagrange tentang akar polinomial modulo p yang menjamin adanya φ(p−1) akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Lagrange: polinomial derajat d mod p memiliki paling banyak d akar</li>
    <li>Pencacahan ψ(d) = jumlah elemen berordo d: ψ(d) = 0 atau ψ(d) = φ(d)</li>
    <li>Identitas ∑_{d|(p-1)} ψ(d) = p−1 = ∑_{d|(p-1)} φ(d) memaksa ψ(p−1) = φ(p−1) > 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan prima p, terdapat tepat φ(p−1) akar primitif modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jika suatu elemen berordo d, buktikan pangkatnya menghasilkan φ(d) elemen berordo d yang merupakan akar x^d − 1 ≡ 0 (mod p).</li>
    <li>Dengan batas Lagrange paling banyak d akar, ψ(d) tidak boleh melebihi φ(d).</li>
    <li>Karena jumlah keduanya sama dengan p−1, maka ψ(d) = φ(d) untuk setiap d | (p−1), termasuk d = p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 19, p−1 = 18: pembagi {1, 2, 3, 6, 9, 18} memiliki ψ(d) = φ(d) berturut-turut {1, 1, 2, 2, 6, 6} dengan jumlah 18. Latihan: hitung ψ(d) untuk p = 23.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti ringkas dan intuitif; pendekatan teori lapangan abstrak berada di cabang Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Inti paling terkenal dari Rumpun 03. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema akar polinomial Lagrange pada modulus komposit (misalnya x^2 − 1 ≡ 0 mod 8 punya 4 akar!).</p>

  </details>

  <details>
  <summary><h3>D. Mengangkat akar primitif dari p ke p^2 dan p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara menaikkan akar primitif g modulo prima ganjil p menjadi akar primitif modulo seluruh pangkat p^k (k ≥ 2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat uji tunggal pada p^2: g^{p-1} ≢ 1 (mod p^2)</li>
    <li>Jika g gagal, pengganti g + p pasti berhasil memenuhi syarat mod p^2</li>
    <li>Pembuktian bahwa akar primitif mod p^2 otomatis menjadi akar primitif mod p^k untuk semua k ≥ 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g akar primitif mod p (prima ganjil) dan g^{p-1} ≢ 1 (mod p^2), maka g adalah akar primitif modulo p^k untuk semua k ≥ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari akar primitif g mod p.</li>
    <li>Hitung g^{p-1} mod p^2.</li>
    <li>Jika ≡ 1 (mod p^2), ganti g dengan g + p; hasilnya pasti akar primitif untuk semua p^k.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 5, g = 2: 2^4 = 16 ≢ 1 (mod 25), sehingga 2 adalah akar primitif mod 25, 125, dan semua 5^k. Untuk p = 3, g = 2: 2^2 = 4 ≢ 1 (mod 9), jadi 2 akar primitif mod 3^k. Latihan: uji g = 3 mod 7^2 = 49.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan lifting khusus p ganjil; kasus 2^k sudah dikecualikan di Subbab 5A.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur inti konstruksi di Bab 6. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap akar primitif mod p otomatis menjadi akar primitif mod p^2 tanpa menguji g^{p-1} mod p^2.</p>

  </details>

  <details>
  <summary><h3>E. Menurunkan akar primitif untuk modulus 2p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk akar primitif modulo 2p^k secara langsung dari akar primitif modulo p^k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan φ(2p^k) = φ(p^k) untuk prima ganjil p</li>
    <li>Pemilihan elemen ganjil di antara g dan g + p^k</li>
    <li>Verifikasi pada m = 6, 10, 14, 18</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g akar primitif modulo p^k (p prima ganjil), maka mana pun di antara g dan g + p^k yang bernilai ganjil adalah akar primitif modulo 2p^k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil akar primitif g mod p^k.</li>
    <li>Jika g ganjil, gunakan g langsung.</li>
    <li>Jika g genap, gunakan g + p^k (pasti ganjil dan kongruen g mod p^k).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari mod 9 (g = 2 genap), tambahkan 9 → 11 (ganjil); maka 11 adalah akar primitif mod 18. Sementara g = 5 (ganjil) langsung menjadi akar primitif mod 18! Latihan: cari satu akar primitif mod 50 dari g = 2 mod 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Melengkapi seluruh daftar klasifikasi Gauss {2, 4, p^k, 2p^k}.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembuktian Teorema Akar Primitif Gauss. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan akar primitif genap g (seperti g = 2) langsung untuk mod 2p^k sehingga gcd(2, 2p^k) = 2 ≠ 1.</p>

  </details>

</details>
<details>
<summary><h2>Bab 6: Mencari akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum alur operasional praktis untuk menemukan satu akar primitif dan menurunkannya menjadi seluruh daftar akar primitif modulo m.</p>

  <details>
  <summary><h3>A. Saringan awal klasifikasi modulus m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan sejak awal apakah m termasuk {2, 4, p^k, 2p^k} sebelum membuang waktu melakukan pengujian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji bentuk 2, 4, p^k, atau 2p^k dari faktorisasi prima m</li>
    <li>Keputusan cepat berhenti untuk modulus lain</li>
    <li>Ringkasan jumlah akar primitif φ(φ(m)) bila ada</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulus m ≥ 2 memiliki akar primitif jika dan hanya jika m = 2, 4, p^k, atau 2p^k dengan p prima ganjil dan k ≥ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan m ke bentuk prima.</li>
    <li>Periksa apakah cocok dengan salah satu dari empat bentuk Gauss.</li>
    <li>Jika ya, hitung φ(φ(m)); jika tidak, laporkan tidak ada akar primitif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji m = 54 = 2·3^3 (bentuk 2p^k → ada, sebanyak φ(φ(54)) = φ(18) = 6); uji m = 36 = 2^2·3^2 (tidak ada). Latihan: klasifikasikan m = 22, 24, 25, 26, 27, 28.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akar primitif universal atau fungsi Carmichael; hanya klasifikasi Gauss.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum syarat dari Bab 5. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menguji kandidat g pada modulus seperti 20 atau 24 sebelum memeriksa faktorisasi primanya.</p>

  </details>

  <details>
  <summary><h3>B. Mencari satu akar primitif modulo prima p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan uji faktor prima p−1 untuk memperoleh satu akar primitif terkecil mod p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi prima p−1</li>
    <li>Urutan uji kandidat g = 2, 3, 5, ... (melewati kuadrat sempurna seperti 4 dan 9)</li>
    <li>Berhenti pada kandidat pertama yang lolos semua uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima ganjil p, g adalah akar primitif mod p jika dan hanya jika g^{(p-1)/q} ≢ 1 (mod p) untuk setiap prima q | (p−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p−1 = q_1^{e_1} ··· q_r^{e_r}.</li>
    <li>Untuk kandidat g (lewati kuadrat sempurna kecuali tidak perlu), hitung g^{(p-1)/q_i} mod p.</li>
    <li>Terima g pertama yang tidak menghasilkan 1 pada semua uji.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 19, p−1 = 18 = 2·3^2 (uji eksponen 9 dan 6). Uji g = 2: 2^9 = 512 ≡ 18 ≡ −1 ≠ 1 dan 2^6 = 64 ≡ 7 ≠ 1 (mod 19). Jadi g = 2 akar primitif mod 19! Latihan: cari akar primitif terkecil mod 23 (hasil: 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencari satu akar primitif; cara memperluas ke semua akar primitif dibahas di Subbab 6D.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pembuatan tabel indeks Bab 7. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji g = 4 atau g = 9 untuk prima ganjil padahal kuadrat sempurna tidak pernah menjadi akar primitif mod p.</p>

  </details>

  <details>
  <summary><h3>C. Konstruksi untuk p^k dan 2p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur lifting dan penyesuaian paritas secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil g dari mod p</li>
    <li>Cek g^{p-1} mod p^2; jika 1, ganti g + p</li>
    <li>Sesuaikan paritas ganjil untuk 2p^k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur dua langkah menghasilkan akar primitif untuk semua pangkat prima ganjil p^k dan dua kali pangkat prima ganjil 2p^k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Temukan akar primitif g mod p.</li>
    <li>Pastikan g^{p-1} ≢ 1 (mod p^2), atau ganti dengan g + p.</li>
    <li>Untuk 2p^k, tambahkan p^k bila g masih genap.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 50 = 2·5^2: dari p = 5 didapat g = 2. Cek 2^4 = 16 ≢ 1 (mod 25), jadi 2 akar primitif mod 25. Karena 2 genap, ambil 2 + 25 = 27 sebagai akar primitif mod 50. Latihan: cari satu akar primitif mod 98 = 2·7^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur langsung; pembuktian rinci sudah tuntas pada Bab 5D–5E.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan praktis menuju Bab 14. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan p (bukan p^k) saat mengubah akar primitif genap mod p^k ke mod 2p^k.</p>

  </details>

  <details>
  <summary><h3>D. Menurunkan semua akar primitif dari satu contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan rumus ord_m(g^k) = φ(m)/gcd(φ(m), k) untuk mencetak seluruh φ(φ(m)) akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan seluruh eksponen k ∈ {1, ..., φ(m)} dengan gcd(k, φ(m)) = 1</li>
    <li>Perhitungan g^k mod m untuk tiap k</li>
    <li>Pengurutan hasil akhir agar mudah dibaca</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g satu akar primitif mod m, maka himpunan lengkap semua akar primitif mod m adalah {g^k mod m : 1 ≤ k ≤ φ(m), gcd(k, φ(m)) = 1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan h = φ(m) dan daftar semua k dengan gcd(k, h) = 1.</li>
    <li>Hitung g^k mod m untuk setiap k terpilih.</li>
    <li>Urutkan himpunan yang diperoleh.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (h = 12, g = 2): k ∈ {1, 5, 7, 11} menghasilkan 2^1=2, 2^5=6, 2^7=11, 2^11=7. Jadi semua akar primitif mod 13 adalah {2, 6, 7, 11}. Latihan: turunkan semua akar primitif mod 11 dari g = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Menurunkan daftar penuh untuk m kecil–sedang; jumlah totalnya dibahas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung sifat ord_m(g^k) dari Bab 3B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil semua k ganjil alih-alih k yang relatif prima dengan φ(m), sehingga keliru memasukkan pangkat faktor 3 pada mod 13.</p>

  </details>

  <details>
  <summary><h3>E. Latihan gabungan pencarian dan penurunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan saringan Gauss, pencarian g terkecil, dan penurunan seluruh himpunan akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh utuh untuk m = 18 = 2·3^2</li>
    <li>Contoh utuh untuk m = 17 prima</li>
    <li>Verifikasi banyak anggota terhadap φ(φ(m))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah verifikasi akhir selalu memastikan kardinalitas himpunan sama dengan φ(φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan m valid.</li>
    <li>Temukan satu akar primitif g.</li>
    <li>Turunkan g^k mod m untuk gcd(k, φ(m)) = 1 dan hitung jumlahnya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 18: φ(18) = 6, g = 5 (dari g = 2 mod 9 → 2+9=11 atau 5). Nilai k ∈ {1, 5} memberi 5^1 = 5 dan 5^5 ≡ 11 (mod 18). Jumlah = 2 = φ(6). Latihan: cari seluruh akar primitif mod 17 (8 elemen).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis bab pencarian; persiapan menyusun tabel indeks pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung ke Bab 7 dan Bab 14. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah ada duplikat atau apakah cacah hasil tepat φ(φ(m)).</p>

  </details>

</details>
<details>
<summary><h2>Bab 7: Teori indeks</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan indeks (logaritma diskret) berbasis akar primitif g modulo m, lengkap dengan hukum aljabar logaritma modular.</p>

  <details>
  <summary><h3>A. Definisi indeks ind_g(a) modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan indeks sebagai padanan logaritma biasa di dalam aritmetika modular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat g akar primitif mod m dan gcd(a, m) = 1</li>
    <li>Keunikan ind_g(a) di {0, 1, ..., φ(m)−1} atau modulo φ(m)</li>
    <li>Nilai dasar ind_g(1) = 0 dan ind_g(g) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila g akar primitif mod m dan gcd(a, m) = 1, indeks a terhadap basis g, ditulis ind_g(a), adalah bilangan bulat unik k ∈ {0, 1, ..., φ(m)−1} sedemikian sehingga g^k ≡ a (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan g akar primitif mod m dan gcd(a, m) = 1.</li>
    <li>Cari eksponen k sehingga g^k ≡ a (mod m).</li>
    <li>Tulis ind_g(a) = k.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 11 dengan g = 2: karena 2^3 = 8, maka ind_2(8) = 3; karena 2^8 = 256 ≡ 3 (mod 11), maka ind_2(3) = 8. Latihan: hitung ind_2(5) dan ind_2(7) mod 11 (hasil: 4 dan 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi dan sifat aljabar; serangan algoritmik logaritma diskret (Baby-Step Giant-Step) hanya dibahas di cabang kriptografi.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung struktur pembangkit Bab 4B. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan indeks sebagai bilangan kongruen mod m alih-alih mod φ(m).</p>

  </details>

  <details>
  <summary><h3>B. Sifat perkalian indeks menjadi penjumlahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan hukum ind_g(ab) ≡ ind_g(a) + ind_g(b) (mod φ(m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari g^{k_1} · g^{k_2} = g^{k_1 + k_2}</li>
    <li>Sifat identitas ind_g(1) ≡ 0 (mod φ(m))</li>
    <li>Sifat invers ind_g(a^{-1}) ≡ −ind_g(a) (mod φ(m))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b yang relatif prima dengan m, berlaku ind_g(ab) ≡ ind_g(a) + ind_g(b) (mod φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Misalkan k_1 = ind_g(a) dan k_2 = ind_g(b).</li>
    <li>Kalikan g^{k_1}·g^{k_2} ≡ ab (mod m), sehingga g^{k_1+k_2} ≡ ab.</li>
    <li>Simpulkan ind_g(ab) ≡ k_1 + k_2 (mod φ(m)).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11, g = 2: ind_2(3) = 8 dan ind_2(7) = 7. Maka ind_2(21) = ind_2(10) ≡ 8 + 7 = 15 ≡ 5 (mod 10). Cek: 2^5 = 32 ≡ 10 (mod 11)! Latihan: hitung ind_2(4·9) mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup perkalian dan invers; perpangkatan dijelaskan pada Subbab 7C.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi transformasi persamaan di Bab 8. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan indeks mod 11 (bukan mod φ(11) = 10) sehingga hasil meleset 1.</p>

  </details>

  <details>
  <summary><h3>C. Sifat perpangkatan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan ind_g(a^n) ≡ n · ind_g(a) (mod φ(m)) untuk menyelesaikan kongruensi pangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti induksi dari sifat perkalian</li>
    <li>Nilai khusus ind_g(−1) ≡ φ(m)/2 (mod φ(m)) untuk m ≥ 3</li>
    <li>Penyederhanaan pangkat besar dalam bentuk indeks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat n ≥ 0 dan gcd(a, m) = 1, berlaku ind_g(a^n) ≡ n · ind_g(a) (mod φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil k = ind_g(a).</li>
    <li>Hitung n · k mod φ(m).</li>
    <li>Nilai hasilnya sama dengan ind_g(a^n) mod φ(m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13, g = 2 (φ = 12): ind_2(3) = 4, maka ind_2(3^5) ≡ 5·4 = 20 ≡ 8 (mod 12). Cek: 2^8 ≡ 9 dan 3^5 = 243 ≡ 9 (mod 13). Latihan: hitung ind_2(5^3) mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada eksponen bulat non-negatif; eksponen negatif merujuk ke invers mod m.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci utama penyelesaian x^n ≡ b (mod m) di Bab 8. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi koefisien n modulo φ(m) saat memecahkan persamaan indeks.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan basis indeks antara dua akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi tabel indeks dari akar primitif g ke akar primitif h lain pada modulus yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ganti basis ind_h(a) ≡ ind_g(a) · (ind_g(h))^{-1} (mod φ(m))</li>
    <li>Syarat gcd(ind_g(h), φ(m)) = 1 yang otomatis terpenuhi karena h akar primitif</li>
    <li>Verifikasi dua arah pada mod 11</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g dan h keduanya akar primitif mod m, maka ind_h(a) ≡ ind_g(a) · (ind_g(h))^{-1} (mod φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan c = ind_g(h).</li>
    <li>Hitung invers c^{-1} modulo φ(m).</li>
    <li>Kalikan ind_g(a) dengan c^{-1} modulo φ(m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11 (φ = 10), dari g = 2 ke h = 6: ind_2(6) = 9 ≡ −1 (mod 10), sehingga inversnya −1. Maka ind_6(a) ≡ −ind_2(a) (mod 10), mis. ind_6(8) ≡ −3 ≡ 7 (mod 10). Cek: 6^7 ≡ 8 (mod 11). Latihan: ubah ind_2(5) ke basis h = 7 mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Perubahan basis hanya berlaku antar sesama akar primitif modulo m.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari pembuatan ulang tabel penuh di Bab 17. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengganti basis ke bilangan non-akar primitif sehingga ind_g(h) tidak punya invers mod φ(m).</p>

  </details>

  <details>
  <summary><h3>E. Menyusun tabel indeks dua arah mod 11 dan 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun tabel pangkat (k → g^k) dan tabel invers indeks (a → ind_g(a)) secara rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel mod 11 basis g = 2</li>
    <li>Tabel mod 13 basis g = 2</li>
    <li>Pengecekan silang bahwa setiap angka muncul tepat sekali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel indeks dua arah terdiri atas daftar eksponen-ke-residu dan residu-ke-eksponen untuk akses instan bolak-balik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung g^k mod m untuk k = 0, 1, ..., φ(m)−1.</li>
    <li>Urutkan pasangan (a, k) berdasarkan nilai a untuk membuat tabel indeks.</li>
    <li>Verifikasi tidak ada nilai a yang hilang atau ganda.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2): a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] → ind_2(a) = [0, 1, 4, 2, 9, 5, 11, 3, 8, 10, 7, 6]. Latihan: susun tabel serupa untuk mod 17 basis g = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan manual untuk prima kecil; tabel cetak lanjutan ada di Bab 11 dan Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung sebagai tabel acuan di Bab 8 dan Bab 18. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyalin satu baris tabel pangkat sehingga semua perhitungan persamaan di Bab 8 ikut meleset.</p>

  </details>

  <details>
  <summary><h3>F. Latihan operasi aljabar indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih evaluasi ekspresi perkalian, pembagian, dan perpangkatan modular dengan tabel indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi a·b·c mod 13 via penjumlahan indeks</li>
    <li>Evaluasi a^r / b^s mod 13 via pengurangan indeks</li>
    <li>Verifikasi balik lewat hitungan langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap operasi perkalian dan invers dalam (ℤ/mℤ)* diterjemahkan langsung ke penjumlahan dan pengurangan dalam ℤ/φ(m)ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah semua bilangan ke nilai indeksnya mod φ(m).</li>
    <li>Lakukan tambah/kurang/kali eksponen modulo φ(m).</li>
    <li>Baca kembali residu yang bersesuaian dari tabel.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2): hitung (5^2 · 7) / 3 mod 13 → ind ≡ 2(9) + 11 − 4 = 25 ≡ 1 (mod 12) → residu = 2^1 = 2. Cek: 25·7/3 ≡ 12·7/3 = 84/3 ≡ 6/3 = 2! Latihan: evaluasi (6^3 · 9) / 11 mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manipulasi aljabar; penyelesaian peubah tak diketahui ada di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Meneguhkan analogi logaritma diskret. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +φ(m) ketika hasil pengurangan indeks bernilai negatif.</p>

  </details>

</details>
<details>
<summary><h2>Bab 8: Menyelesaikan dengan indeks</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan teori indeks untuk menyelesaikan persamaan kongruensi linier, perpangkatan x^n ≡ b (mod m), dan persamaan eksponensial a^x ≡ b (mod m).</p>

  <details>
  <summary><h3>A. Menyelesaikan kongruensi linier ax ≡ b (mod m) via indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah perkalian ax ≡ b menjadi penjumlahan ind_g(x) ≡ ind_g(b) − ind_g(a) (mod φ(m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah ambil indeks kedua ruas</li>
    <li>Syarat gcd(a, m) = 1 dan gcd(b, m) = 1</li>
    <li>Pembandingan efisiensi terhadap algoritma Euclid</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g akar primitif mod m dan gcd(ab, m) = 1, maka ax ≡ b (mod m) setara dengan ind_g(x) ≡ ind_g(b) − ind_g(a) (mod φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis k = ind_g(b) − ind_g(a) mod φ(m).</li>
    <li>Cari nilai x pada tabel indeks sehingga ind_g(x) = k.</li>
    <li>Verifikasi a·x ≡ b (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11 (g = 2): selesaikan 3x ≡ 5 (mod 11). ind_2(3) = 8, ind_2(5) = 4 → ind_2(x) ≡ 4 − 8 = −4 ≡ 6 (mod 10) → x ≡ 9 (mod 11). Cek: 27 ≡ 5 (mod 11). Latihan: selesaikan 7x ≡ 4 (mod 11).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika gcd(a, m) > 1, gunakan algoritma Euclid dari Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan metode Buku 07 dan metode indeks. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai metode indeks saat b ≡ 0 (mod m), padahal ind_g(0) tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan kongruensi pangkat x^n ≡ b (mod m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persamaan polinomial derajat tinggi menjadi kongruensi linier n·y ≡ ind_g(b) (mod φ(m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan jumlah solusi d = gcd(n, φ(m))</li>
    <li>Syarat keberadaan solusi d | ind_g(b)</li>
    <li>Daftar lengkap d solusi tak kongruen modulo m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(b, m) = 1 dan g akar primitif mod m, x^n ≡ b (mod m) memiliki solusi jika dan hanya jika d = gcd(n, φ(m)) membagi ind_g(b); bila ada, jumlahnya tepat d solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusikan y = ind_g(x) untuk memperoleh n·y ≡ ind_g(b) (mod φ(m)).</li>
    <li>Hitung d = gcd(n, φ(m)) dan cek apakah d | ind_g(b).</li>
    <li>Jika ya, cari semua d solusi y mod φ(m), lalu petakan balik x ≡ g^y (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2, φ = 12): x^4 ≡ 9 (mod 13). ind_2(9) = 8 → 4y ≡ 8 (mod 12) → y ≡ 2 (mod 3) → y ∈ {2, 5, 8, 11} → x ∈ {4, 6, 9, 7}. Cek: semua memenuhi x^4 ≡ 9 (mod 13)! Latihan: selesaikan x^3 ≡ 6 (mod 11) (hasil: x = 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pada g akar primitif mod m; uji solvabilitas tanpa tabel indeks lewat kriteria residu ke-n dijelaskan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kongruensi linier Buku 07 dengan akar kuadrat Rumpun 04. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencantumkan satu solusi y dari persamaan tereduksi dan lupa mengembalikan semua d solusi mod φ(m).</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan persamaan eksponensial a^x ≡ b (mod m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan eksponensial menjadi kongruensi linier x · ind_g(a) ≡ ind_g(b) (mod φ(m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi eksponen x selalu dinyatakan modulo φ(m), bukan modulo m</li>
    <li>Uji keberadaan solusi gcd(ind_g(a), φ(m)) | ind_g(b)</li>
    <li>Kaitan dengan masalah logaritma diskret</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan a^x ≡ b (mod m) (dengan gcd(ab, m) = 1) setara dengan kongruensi linier ind_g(a) · x ≡ ind_g(b) (mod φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil indeks kedua ruas basis g.</li>
    <li>Selesaikan kongruensi linier modulo φ(m) untuk peubah x.</li>
    <li>Nyatakan semua solusi x dalam rentang {0, ..., φ(m)−1}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 19 (g = 2, φ = 18): 5^x ≡ 4 (mod 19). Karena ind_2(5) = 16 dan ind_2(4) = 2, diperoleh 16x ≡ 2 (mod 18) → 8x ≡ 1 (mod 9) → x ≡ 8 (mod 9), yaitu x ∈ {8, 17} (mod 18). Cek: 5^8 ≡ 4 (mod 19)! Latihan: buktikan 5^x ≡ 8 (mod 19) tidak punya solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencari eksponen pada modulus kecil; protokol kriptografi Diffie–Hellman/ElGamal hanya disinggung sebagai wawasan.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi penting teori indeks dalam kriptografi dasar. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis himpunan solusi eksponen modulo m alih-alih modulo φ(m).</p>

  </details>

  <details>
  <summary><h3>D. Kriteria residu pangkat ke-n menggunakan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan syarat b menjadi residu pangkat ke-n modulo m dalam bentuk b^{φ(m)/d} ≡ 1 (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti b^{φ(m)/d} ≡ 1 (mod m) setara dengan d | ind_g(b)</li>
    <li>Kasus n = 2 sebagai cikal bakal Kriteria Euler</li>
    <li>Contoh uji residu kubik mod 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan d = gcd(n, φ(m)) dan gcd(b, m) = 1, bilangan b merupakan residu pangkat ke-n mod m jika dan hanya jika b^{φ(m)/d} ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung d = gcd(n, φ(m)).</li>
    <li>Evaluasi b^{φ(m)/d} mod m.</li>
    <li>Jika ≡ 1, maka x^n ≡ b (mod m) punya tepat d solusi; jika tidak, 0 solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (φ = 12), uji residu kubik (n = 3, d = 3, φ/d = 4): b = 5 memberi 5^4 = 625 ≡ 1 (mod 13) → ada 3 solusi; b = 2 memberi 2^4 = 16 ≡ 3 ≠ 1 → tidak ada solusi. Latihan: uji residu kuadratik mod 11 untuk b = 3 dan b = 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus modulus yang memiliki akar primitif; generalisasi penuh residu kuadratik di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke Bab 10 dan Rumpun 04. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti n dengan d = gcd(n, φ(m)) saat mengevaluasi b^{φ(m)/d}.</p>

  </details>

  <details>
  <summary><h3>E. Latihan campuran tiga tipe persamaan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketepatan memilih strategi untuk persamaan linier, pangkat, dan eksponensial pada satu tabel indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga soal terpadu pada mod 13 basis g = 2</li>
    <li>Pengecekan jumlah solusi sebelum memetakan balik</li>
    <li>Verifikasi substitusi langsung ke persamaan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua jawaban akhir wajib disubstitusikan kembali ke kongruensi asli modulo m untuk menjamin bebas salah indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kenali apakah peubah x ada di posisi koefisien, basis pangkat, atau eksponen.</li>
    <li>Susun kongruensi indeks modulo φ(m).</li>
    <li>Selesaikan dan uji balik setiap solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2, φ = 12): (1) 5x ≡ 8 → ind x ≡ 3 − 9 ≡ 6 → x = 12. (2) x^3 ≡ 8 → 3y ≡ 3 (mod 12) → y ∈ {1, 5, 9} → x ∈ {2, 6, 5}. (3) 3^x ≡ 12 → 4x ≡ 6 (mod 12) → tidak ada solusi. Latihan: selesaikan 7x ≡ 10, x^2 ≡ 9, dan 5^x ≡ 12 (mod 13).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan mandiri berbasis tabel mod 13; variasi mod 17 disediakan di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh keterampilan Bab 7–8. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara rumus x^n ≡ b (peubah di basis) dan a^x ≡ b (peubah di eksponen).</p>

  </details>

</details>
<details>
<summary><h2>Bab 9: Jumlah akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan rumus cacah akar primitif φ(φ(m)) serta menyajikan cara menghitungnya untuk semua bentuk modulus Gauss.</p>

  <details>
  <summary><h3>A. Pembuktian rumus cacah φ(φ(m))</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa jika m memiliki akar primitif, jumlah seluruh akar primitif modulo m tepat φ(φ(m)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi satu-satu antara akar primitif dan k dengan gcd(k, φ(m)) = 1</li>
    <li>Bukti setiap nilai g^k berbeda mod m untuk 1 ≤ k ≤ φ(m)</li>
    <li>Contoh numerik untuk m = 11, 13, 17, 19, 23</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika m memiliki sekurang-kurangnya satu akar primitif, maka banyak akar primitif tak kongruen modulo m tepat sama dengan φ(φ(m)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah m ∈ {2, 4, p^k, 2p^k}.</li>
    <li>Hitung nilai h = φ(m).</li>
    <li>Hitung φ(h) = φ(φ(m)).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 17: φ(17) = 16, sehingga banyak akar primitif = φ(16) = 8. Mod 23: φ(23) = 22 = 2·11, sehingga banyak = φ(22) = 10. Latihan: hitung banyak akar primitif mod 29 dan mod 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus hanya berlaku bila m sudah terbukti memiliki akar primitif (bukan nol!).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung fungsi Euler pada Buku 10. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung φ(φ(15)) = φ(8) = 4 lalu mengklaim mod 15 punya 4 akar primitif (padahal 0!).</p>

  </details>

  <details>
  <summary><h3>B. Cacah elemen untuk setiap ordo d | φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas rumus cacah akar primitif menjadi cacah elemen berordo d pada modulus siklik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas ψ(d) = φ(d) bila m punya akar primitif</li>
    <li>Verifikasi partisi ∑_{d|φ(m)} φ(d) = φ(m)</li>
    <li>Tabel distribusi ordo mod 13 dan mod 19</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada modulus m yang memiliki akar primitif, setiap pembagi positif d | φ(m) memiliki tepat φ(d) residu tereduksi berordo d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan φ(m) dan daftar seluruh pembaginya.</li>
    <li>Hitung φ(d) untuk tiap pembagi d.</li>
    <li>Pastikan jumlah seluruh φ(d) sama dengan φ(m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (φ = 12): d = 1→1, d = 2→1, d = 3→2, d = 4→2, d = 6→2, d = 12→4 (jumlah = 12). Latihan: susun distribusi cacah elemen berordo d untuk mod 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk m seperti 8, 12, atau 15 yang tidak memiliki akar primitif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 5C dan Bab 16. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus φ(d) pada mod 8 untuk menaksir banyak elemen berordo 4 (hasilnya 0, bukan 2).</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan proporsi akar primitif φ(φ(m)) / φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa beberapa prima memiliki proporsi akar primitif tinggi (prima aman) dan lainnya rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prima aman p = 2q + 1 memiliki proporsi (q−1)/(2q) ≈ 50%</li>
    <li>Prima dengan p−1 memuat banyak faktor prima kecil (2, 3, 5) memiliki proporsi kecil</li>
    <li>Contoh kontras p = 23 vs. p = 31</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio akar primitif terhadap total residu tereduksi adalah φ(φ(m)) / φ(m) = ∏_{q | φ(m)} (1 − 1/q).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan φ(m) ke prima-prima berbeda q_i.</li>
    <li>Hitung produk ∏ (1 − 1/q_i).</li>
    <li>Bandingkan dengan nilai eksak φ(φ(m))/φ(m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 23 (φ = 22 = 2·11): rasio = (1/2)(10/11) = 5/11 ≈ 45,5%. Untuk p = 31 (φ = 30 = 2·3·5): rasio = (1/2)(2/3)(4/5) = 4/15 ≈ 26,7%. Latihan: hitung rasio untuk p = 17 dan p = 37.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis elementer; rata-rata asimtotik dibahas dalam teori bilangan analitik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 16 (menaksir banyak akar primitif). Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar prima p maka jumlah dan proporsi akar primitifnya selalu ikut membesar secara monoton.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan untuk p^k dan 2p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dampak faktor p^{k-1} terhadap banyak akar primitif pada pangkat prima dan dua kali pangkat prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus φ(φ(p^k)) = φ(p^{k-1}(p−1))</li>
    <li>Kesamaan jumlah akar primitif pada p^k dan 2p^k</li>
    <li>Contoh p = 3 dan p = 5 untuk k = 1, 2, 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena φ(2p^k) = φ(p^k) = p^{k-1}(p−1) untuk prima ganjil p, maka banyak akar primitif modulo 2p^k selalu sama persis dengan modulo p^k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung h = p^{k-1}(p−1).</li>
    <li>Faktorkan h ke prima (perhatikan apakah p | (p−1); tentu tidak).</li>
    <li>Maka φ(h) = φ(p^{k-1}) · φ(p−1).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 5, k = 2 (m = 25 atau 50): φ(25) = 20, jadi banyak akar primitif = φ(20) = φ(4)·φ(5) = 2·4 = 8 buah. Latihan: hitung banyak akar primitif mod 27 dan mod 54.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus modulus valid Gauss; tidak mencakup kasus p = 2, k ≥ 3.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6C. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan kesalahan φ(25) = 5·4 = 20 lalu menghitung φ(20) = 19 (mengira 20 prima).</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat cacah akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengasah kecepatan menjawab berapa banyak akar primitif pada berbagai modulus campuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Modulus yang punya akar primitif vs. yang tidak</li>
    <li>Prima aman dan prima dengan p−1 halus</li>
    <li>Pengecekan cepat dengan rumus ∏ (1 − 1/q)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pertama setiap soal cacah akar primitif adalah memastikan modulus lolos uji Gauss; tanpa itu jawabannya selalu 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji validitas m.</li>
    <li>Jika gagal, tulis 0.</li>
    <li>Jika lolos, hitung φ(φ(m)).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji batch: m = 14 → φ(14)=6 → φ(6)=2; m = 15 → bukan bentuk Gauss → 0; m = 18 → 2; m = 25 → 8; m = 24 → 0. Latihan: hitung untuk m = 22, 26, 28, 29, 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan hitungan cepat; soal cerita estimasi ada di Bab 15 dan 16.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 14 dan 16. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab nilai positif φ(φ(m)) untuk m = 24 atau m = 30 tanpa memeriksa syarat Gauss.</p>

  </details>

</details>
<details>
<summary><h2>Bab 10: Ordo dan sisa kuadratik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan akar primitif dengan sisa kuadratik modulo prima ganjil p: pangkat genap menjadi residu kuadratik, pangkat ganjil menjadi non-residu.</p>

  <details>
  <summary><h3>A. Paritas indeks menentukan residu kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada prima ganjil p dengan akar primitif g, a residu kuadratik ⇔ ind_g(a) genap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan himpunan {1, ..., p−1} menjadi (p−1)/2 residu dan (p−1)/2 non-residu</li>
    <li>Bukti x^2 ≡ g^{2k} (mod p) hanya punya indeks genap</li>
    <li>Daftar konkret residu dan non-residu mod 11 dan mod 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima ganjil p, akar primitif g, dan gcd(a, p) = 1: kongruensi x^2 ≡ a (mod p) memiliki solusi jika dan hanya jika ind_g(a) genap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun tabel indeks mod p basis g.</li>
    <li>Pisahkan elemen dengan ind_g(a) genap (residu kuadratik).</li>
    <li>Sisanya dengan ind_g(a) ganjil adalah non-residu kuadratik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2): indeks genap {0, 2, 4, 6, 8, 10} memberi residu kuadratik {1, 4, 3, 12, 9, 10} = {1, 3, 4, 9, 10, 12}. Latihan: tentukan semua residu kuadratik mod 11 lewat ind_2(a).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar penghubung ke Rumpun 04; simbol Legendre dan Hukum Resiprokusi berada di Buku 15–19.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan utama menuju Buku 15. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap akar primitif merupakan residu kuadratik (padahal indeksnya 1/ganjil sehingga pasti non-residu!).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa akar primitif selalu non-residu kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan tidak ada akar primitif mod p yang pernah menjadi kuadrat sempurna modulo p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti langsung dari ind_g(h) relatif prima dengan p−1 genap</li>
    <li>Setiap h dengan gcd(ind_g(h), p−1) = 1 wajib berindeks ganjil</li>
    <li>Kasus kebalikan: non-residu yang bukan akar primitif (contoh mod 13)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima ganjil p, setiap akar primitif modulo p merupakan non-residu kuadratik modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil sebarang akar primitif h mod p.</li>
    <li>Karena ord_p(h) = p−1 genap, tulis h ≡ g^k (mod p) dengan gcd(k, p−1) = 1.</li>
    <li>Karena 2 | (p−1), maka k wajib ganjil, sehingga h non-residu.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13: non-residu adalah {2, 5, 6, 7, 8, 11}; akar primitifnya {2, 6, 7, 11} (semuanya di dalam non-residu), sedangkan 5 dan 8 non-residu berordo 4. Latihan: cek kasus serupa pada mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prima ganjil p ≥ 3; untuk p = 2, 1 adalah akar primitif sekaligus residu kuadratik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keterbatasan uji sederhana non-residu. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap non-residu kuadratik pasti merupakan akar primitif mod p.</p>

  </details>

  <details>
  <summary><h3>C. Uji prima p ≡ 3 (mod 4) dan peran elemen berordo 4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan syarat −1 sebagai residu kuadratik dengan keberadaan elemen berordo 4 modulo p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen berordo 4 ada ⇔ 4 | (p−1) ⇔ p ≡ 1 (mod 4)</li>
    <li>Pada p ≡ 3 (mod 4), ord_p(−1) = 2 dan −1 non-residu</li>
    <li>Aplikasi cepat: 2 menjadi akar primitif untuk prima Sophie Germain tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan x^2 ≡ −1 (mod p) (untuk prima ganjil p) memiliki solusi jika dan hanya jika p ≡ 1 (mod 4), yakni tepat saat 4 membagi p−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa sisa p dibagi 4.</li>
    <li>Jika p ≡ 1 (mod 4), solusi diberikan oleh x ≡ ±g^{(p-1)/4} (mod p).</li>
    <li>Jika p ≡ 3 (mod 4), tidak ada solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (13 ≡ 1 mod 4, g = 2): x ≡ ±2^3 = ±8 ≡ 8 dan 5 (mod 13). Cek: 5^2 = 25 ≡ −1 dan 8^2 = 64 ≡ −1 (mod 13)! Latihan: cari dua solusi x^2 ≡ −1 (mod 17) memakai g = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterkaitan dengan ordo 4; aplikasi ke jumlah dua kuadrat ada di Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar Kriteria Euler untuk −1 pada Buku 15. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari solusi x^2 ≡ −1 (mod 19) dengan membagi 18 dengan 4.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan pangkat (p−1)/2 dengan ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk a dengan ord_p(a) = d, nilai a^{(p-1)/2} ditentukan oleh paritas dari (p−1)/d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika (p−1)/d genap, maka a^{(p-1)/2} ≡ 1 (mod p)</li>
    <li>Jika (p−1)/d ganjil, maka a^{(p-1)/2} ≡ −1 (mod p)</li>
    <li>Penerapan cepat untuk menentukan residu tanpa tabel indeks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima ganjil p dan elemen a berordo d | (p−1), berlaku a^{(p-1)/2} ≡ (−1)^{(p-1)/d} (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung d = ord_p(a).</li>
    <li>Hitung hasil bagi q = (p−1)/d.</li>
    <li>Jika q genap, a residu kuadratik; jika q ganjil, a non-residu kuadratik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (p−1 = 12): ord_13(3) = 3 → 12/3 = 4 (genap) → 3 residu (cek: 4^2 = 16 ≡ 3). Ord_13(5) = 4 → 12/4 = 3 (ganjil) → 5 non-residu. Latihan: uji status residu kuadratik a = 2 dan a = 3 mod 17 dari ordonya.</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung langsung dengan Kriteria Euler yang akan diresmikan di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori ordo dengan klasifikasi residu. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan status residu hanya dari paritas ordo d tanpa membagi (p−1) oleh d.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memetakan ordo dan paritas indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengelompokan residu mod 17 menurut ordo sekaligus status residu kuadratiknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan 16 elemen mod 17 berdasarkan ordo {1, 2, 4, 8, 16}</li>
    <li>Identifikasi 8 residu dan 8 non-residu</li>
    <li>Pengamatan bahwa semua elemen ordo {1, 2, 4, 8} di mod 17 adalah residu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima Fermat p = 2^m + 1, setiap elemen selain akar primitif otomatis merupakan residu kuadratik karena (p−1)/d selalu genap untuk d < p−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p−1 = 16 = 2^4.</li>
    <li>Ambil g = 3 (akar primitif mod 17).</li>
    <li>Semua 3^{genap} adalah residu, dan semua 3^{ganjil} adalah akar primitif sekaligus non-residu!</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 17, 8 residu kuadratiknya adalah {1, 2, 4, 8, 9, 13, 15, 16} dan 8 non-residu kuadratiknya tepat sama dengan 8 akar primitifnya {3, 5, 6, 7, 10, 11, 12, 14}! Latihan: periksa apakah sifat ini berlaku pada mod 19 (tidak, karena 18 punya faktor 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi cepat prima Fermat kecil; konstruksi poligon beraturan di luar cakupan Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung ke Buku 15. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fenomena 'semua non-residu = akar primitif' berlaku pada semua prima ganjil, padahal hanya berlaku pada prima Fermat p = 2^m + 1.</p>

  </details>

</details>
<details>
<summary><h2>Bab 11: Tabel ordo dan akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan pembacaan serta penyusunan tabel referensi ordo, akar primitif terkecil, dan cacah akar primitif untuk modulus hingga 30.</p>

  <details>
  <summary><h3>A. Tabel akar primitif untuk prima 2 hingga 29</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan acuan terverifikasi g(p), φ(p), dan φ(φ(p)) bagi sepuluh bilangan prima pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom p, φ(p), faktor prima φ(p), φ(φ(p)), g(p), daftar lengkap atau ringkas</li>
    <li>Pemeriksaan silang nilai g(p) dengan saringan faktor</li>
    <li>Manfaat tabel sebagai lembar kerja cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel referensi prima merangkum parameter siklik dari (ℤ/pℤ)* untuk percepatan pemecahan soal ujian dan latihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun baris untuk setiap prima p ≤ 29.</li>
    <li>Isi g(p) hasil uji Bab 6B.</li>
    <li>Verifikasi jumlah akar primitif cocok dengan φ(p−1).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cuplikan terverifikasi: p=3 (g=2, 1 buah), p=5 (g=2, 2 buah), p=7 (g=3, 2 buah), p=11 (g=2, 4 buah), p=13 (g=2, 4 buah), p=17 (g=3, 8 buah), p=19 (g=2, 6 buah), p=23 (g=5, 10 buah), p=29 (g=2, 12 buah). Latihan: lengkapi baris p = 31 (g=3, 8 buah).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel cetak terhingga; komputasi prima besar dikerjakan secara programatik.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan utama Bab 14 dan Bab 18. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mencatat g(23) = 2 (padahal 2^{11} ≡ 1 mod 23, g(23) = 5).</p>

  </details>

  <details>
  <summary><h3>B. Tabel ordo lengkap modulo 7 dan 9</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan distribusi ordo antara modulus prima 7 dan modulus pangkat prima 9 yang sama-sama memiliki φ = 6.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan satu-satu untuk φ = 6</li>
    <li>Persamaan struktur siklik (ℤ/7ℤ)* ≅ (ℤ/9ℤ)* ≅ C_6</li>
    <li>Perbedaan elemen yang menduduki posisi identitas/invers</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua modulus berbeda dengan φ(m) sama dan sama-sama memiliki akar primitif selalu memiliki distribusi ordo yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftarkan residu tereduksi mod 7 dan mod 9.</li>
    <li>Pasangkan melalui pemetaan g_1^k ↔ g_2^k (3^k mod 7 ↔ 2^k mod 9).</li>
    <li>Verifikasi ordo elemen yang berkorespondensi sama.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 7: {1:1, 6:2, 2:3, 4:3, 3:6, 5:6}. Mod 9: {1:1, 8:2, 4:3, 7:3, 2:6, 5:6}. Keduanya punya distribusi ordo (1, 1, 2, 2). Latihan: bandingkan distribusi mod 11 dan mod 22.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kesamaan struktur grup abstrak (isomorfisme) tetap dibatasi pada tingkat intuitif.</p>

  <h4>Keterkaitan</h4>
  <p>Meneguhkan pemahaman tentang struktur siklik. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira elemen dengan angka yang sama (seperti a = 2) harus punya ordo sama di mod 7 dan mod 9.</p>

  </details>

  <details>
  <summary><h3>C. Tabel modulus non-siklik hingga 24</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendata modulus kecil yang tidak memiliki akar primitif beserta ordo maksimumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar {8, 12, 15, 16, 20, 21, 24}</li>
    <li>Perbandingan ordo maksimum λ(m) terhadap φ(m)</li>
    <li>Pengelompokan sebab kegagalan: 2^k (k≥3) vs. dua faktor coprime ≥ 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modulus m yang gagal syarat Gauss, ordo maksimum λ(m) selalu membagi φ(m) secara sejati (λ(m) ≤ φ(m)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan φ(m).</li>
    <li>Gunakan rumus lcm pada faktorisasi prima m untuk menghitung λ(m).</li>
    <li>Catat alasan ketiadaan akar primitif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: m=8 (φ=4, maks=2), m=12 (φ=4, maks=2), m=15 (φ=8, maks=4), m=16 (φ=8, maks=4), m=20 (φ=8, maks=4), m=21 (φ=12, maks=6), m=24 (φ=8, maks=2). Latihan: hitung ordo maksimum mod 28 dan mod 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi cepat non-siklik; teori fungsi Carmichael rinci di Buku 10–12.</p>

  <h4>Keterkaitan</h4>
  <p>Saringan preventif sebelum Bab 13 dan 14. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari akar primitif mod 16 karena mengira setiap pangkat prima (termasuk p = 2) pasti siklik.</p>

  </details>

  <details>
  <summary><h3>D. Membaca tabel indeks bolak-balik tanpa salah kolom</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan disiplin pembacaan tabel logaritma diskret agar tidak tertukar antara kolom residu dan kolom eksponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi kolom a vs. kolom k</li>
    <li>Pola pengecekan cepat: g^1 = g ↔ ind_g(g) = 1</li>
    <li>Contoh pencarian nilai dan invers</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan pembacaan tabel indeks paling sering terjadi ketika pengguna memasukkan eksponen k ke tabel invers a → ind_g(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Beri label tegas 'N = g^k mod m' untuk tabel pangkat dan 'ind_g(a)' untuk tabel indeks.</li>
    <li>Gunakan jangkar tetap (ind(1)=0, ind(g)=1, ind(m−1)=φ(m)/2).</li>
    <li>Selalu lakukan uji balik g^k ≡ a (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 17 (g = 3): mencari ind_3(5) = 5 (kebetulan sama!); mencari ind_3(2) = 14 (cek 3^{14} mod 17: 3^8 ≡ −1, 3^6 ≡ 15 ≡ −2 → 3^{14} ≡ 2!). Latihan: pastikan dari tabel mod 17 bahwa ind_3(13) = 4 dan ind_3(4) = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Keterampilan teknis pembacaan tabel; pembuatan tabel studi kasus penuh dilakukan di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi galat teknis pada Bab 8 dan Bab 18. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar membaca 3^2 = 9 sebagai ind_3(2) = 9 (padahal ind_3(9) = 2 dan ind_3(2) = 14).</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit keakuratan tabel ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan menemukan dan memperbaiki satu angka keliru pada tabel ordo buatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang jumlah elemen berordo d = φ(d)</li>
    <li>Uji silang pasangan invers a·b ≡ 1 (mod m)</li>
    <li>Uji silang syarat d | φ(m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu baris tabel ordo yang salah selalu melanggar minimal salah satu dari tiga invarian: d | φ(m), ord(a) = ord(a^{-1}), atau cacah ψ(d) = φ(d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah setiap entri d membagi φ(m).</li>
    <li>Cocokkan pasangan invers mod m.</li>
    <li>Hitung frekuensi tiap nilai d dan bandingkan terhadap φ(d).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada klaim mod 11: ord(2)=10, ord(3)=5, ord(4)=5, ord(5)=10, ord(6)=10, ord(7)=10, ord(8)=10, ord(9)=5, ord(10)=2. Cacat terdeteksi: ord(5) tertulis 10 padahal inversnya 9 tertulis 5 (cek: 5^5 = 3125 ≡ 1 mod 11, jadi ord(5) = 5!). Latihan: temukan dua kesalahan yang sengaja disisipkan di tabel mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan deteksi galat internal; tidak menggantikan uji pangkat langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun kebiasaan audit matematis sejak awal. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima tabel cetakan mentah-mentah tanpa menjalankan pemeriksaan jumlah baris dan simetri invers.</p>

  </details>

</details>
<details>
<summary><h2>Bab 12: Kesalahan umum ordo</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengompilasi kesalahan konseptual dan aritmetik paling sering muncul terkait ordo, akar primitif, serta indeks, lengkap dengan contoh tandingan.</p>

  <details>
  <summary><h3>A. Mengira ord_m(a) selalu sama dengan φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan miskonsepsi bahwa Teorema Euler menjamin ordo tepat φ(m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan langsung pada mod 7 (a = 2, ord = 3 < 6)</li>
    <li>Perbedaan makna 'a^k ≡ 1' dan 'k terkecil sehingga a^k ≡ 1'</li>
    <li>Daftar elemen dengan ordo sejati pada prima kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Euler hanya menjamin ord_m(a) membagi φ(m), bukan sama dengan φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk tiap kandidat a, uji seluruh pembagi sejati d < φ(m).</li>
    <li>Baru tetapkan ord_m(a) = φ(m) setelah tidak ada pembagi sejati yang menghasilkan 1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 13 (φ = 12), hanya 4 dari 12 elemen yang memiliki ordo 12; sisanya (8 elemen) berordo 1, 2, 3, 4, atau 6. Latihan: cari berapa elemen mod 17 yang berordo < 16 (hasil: 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog kesalahan konseptual; prosedur cepat ada di Bab 2B.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan kembali Bab 2A dan 3A. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim ord_13(3) = 12 hanya karena 3^{12} ≡ 1 (mod 13), padahal 3^3 = 27 ≡ 1 (mod 13).</p>

  </details>

  <details>
  <summary><h3>B. Mencoba menghitung ordo saat gcd(a, m) > 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pangkat a^k tidak pernah mencapai 1 jika a dan m memiliki faktor persekutuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan konkret a = 2, m = 6</li>
    <li>Mengapa siklus pangkat tetap berulang tetapi tidak pernah menyentuh 1</li>
    <li>Pencegahan lewat pemeriksaan gcd di baris pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = gcd(a, m) > 1, tidak ada bilangan bulat positif k sehingga a^k ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selalu jalankan gcd(a, m) sebelum mulai memangkatkan.</li>
    <li>Jika gcd(a, m) > 1, nyatakan ordo tidak terdefinisi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 6, a = 2: 2^1 = 2, 2^2 = 4, 2^3 = 2, 2^4 = 4, ... tidak pernah menghasilkan 1 karena selalu genap. Latihan: tunjukkan pola serupa untuk a = 3 mod 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi syarat domain; teori indeks juga mewajibkan syarat yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan dengan Bab 1B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari 'periode' (2, 4, 2, 4 → panjang 2) lalu salah menyebutnya ord_6(2) = 2.</p>

  </details>

  <details>
  <summary><h3>C. Mereduksi indeks modulo m alih-alih modulo φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua modulus berbeda yang bekerja bersamaan pada persamaan indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Modulus basis a dan b adalah m</li>
    <li>Modulus eksponen ind_g(a) adalah φ(m)</li>
    <li>Contoh kegagalan fatal bila kedua modulus tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan mencampur modulus m dan φ(m) selalu menghasilkan akar palsu saat mengembalikan x ≡ g^y (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis label '(mod m)' dan '(mod φ(m))' secara eksplisit di setiap baris.</li>
    <li>Periksa bahwa semua hasil operasi indeks selalu direduksi mod φ(m) terlebih dulu.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11 (φ = 10), 2^x ≡ 1 (mod 11): salah mereduksi x mod 11 memberi x = 11 (yang tidak membagi siklus 10: 2^{11} ≡ 2 ≠ 1!). Yang benar: x ≡ 0 (mod 10). Latihan: temukan galat jika ind_2(3) + ind_2(7) = 15 direduksi mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan teknis paling krusial pada Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Pengingat langsung Bab 7B dan 8C. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 10 + 5 = 15 ≡ 4 (mod 11) padahal seharusnya 15 ≡ 5 (mod 10).</p>

  </details>

  <details>
  <summary><h3>D. Mengira setiap akar primitif mod p tetap akar primitif mod p^2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi contoh tandingan historis paling terkenal untuk syarat lifting mod p^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus klasik p = 487 (g = 10 gagal mod 487^2) dan p = 3 (g = 2 berhasil)</li>
    <li>Contoh kecil pada basis berbeda: mod 5 dengan g = 7 (7 ≡ 2 mod 5, tetapi 7^4 = 2.401 ≡ 1 mod 25)</li>
    <li>Kewajiban eksplisit menguji g^{p-1} mod p^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar primitif g mod p gagal naik ke mod p^2 tepat apabila p^2 membagi g^{p-1} − 1; solusi langsungnya selalu g + p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung g^{p-1} mod p^2 sebelum menyimpulkan.</li>
    <li>Jika hasilnya 1, gunakan g + p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 5, g = 2 berhasil (2^4 = 16 ≠ 1 mod 25), tetapi untuk p = 5 dengan g = 7 (kongruen 2 mod 5): 7^4 = 2.401 ≡ 1 (mod 25) sehingga 7 gagal menjadi akar primitif mod 25! Penggantinya g = 7 + 5 = 12 lolos (12^4 ≡ 11 ≠ 1 mod 25). Latihan: verifikasi bahwa g = 19 (kongruen 5 mod 7, akar primitif mod 7) gagal pada p = 7 (19^6 ≡ 1 mod 49) dan periksa g = 19 + 7 = 26 (26^6 ≡ 29 mod 49).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh kecil yang tepat; p = 487 dan 3.511 (prima Wieferich) hanya disebutkan sebagai catatan sejarah.</p>

  <h4>Keterkaitan</h4>
  <p>Verifikasi langsung teorema lifting Bab 5D. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim semua akar primitif mod 5 (seperti g = 7) tetap menjadi akar primitif mod 25 tanpa pengujian.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa audit sebelum mengunci jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum lima titik periksa cepat untuk menghindarkan seluruh kesalahan pada Bab 12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek gcd(a, m) = 1</li>
    <li>Cek validitas bentuk Gauss m</li>
    <li>Cek d | φ(m), reduksi eksponen mod φ(m), dan uji balik substitusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima langkah periksa mekanis cukup untuk mendeteksi lebih dari sembilan puluh persen kekeliruan penyelesaian soal ordo dan indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan syarat domain gcd = 1.</li>
    <li>Pastikan m punya akar primitif bila memakai indeks.</li>
    <li>Uji semua pembagi sejati φ(m), jaga modulus φ(m) di baris indeks, lalu uji balik hasil akhir.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit cepat soal 'x^3 ≡ 4 (mod 15)': berhenti di langkah 2! Mod 15 tidak punya akar primitif sehingga metode indeks tidak berlaku langsung (harus dipecah mod 3 dan mod 5 via CRT). Latihan: susun audit cepat untuk soal '5^x ≡ 10 (mod 15)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok kesalahan umum; latihan terstruktur dimulai pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan kasus non-siklik kembali ke CRT Buku 08. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu metode tunggal untuk semua modulus tanpa pemeriksaan prasyarat.</p>

  </details>

</details>
<details>
<summary><h2>Bab 13: Latihan menghitung ordo</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat untuk menghitung ord_m(a) pada modulus prima, pangkat prima, dan komposit.</p>

  <details>
  <summary><h3>A. Paket A: ordo pada prima kecil (p = 7, 11, 13)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan dasar pada tiga prima ber-φ(p) kaya faktor kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima soal terpilih lintas ordo</li>
    <li>Kunci jawaban terverifikasi</li>
    <li>Catatan strategi tercepat tiap soal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemanfaatan pembagi φ(p) dan sifat invers memangkas waktu hitung di bawah satu menit per soal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p−1.</li>
    <li>Uji pembagi sejati kecil dulu.</li>
    <li>Gunakan sifat ord(a^{-1}) = ord(a).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung: ord_7(5) = 6, ord_11(4) = 5, ord_11(9) = 5, ord_13(5) = 4, ord_13(10) = 6. Latihan lanjutan: hitung ord_13(8) dan ord_13(11) lalu cek dengan inversnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus ≤ 13; prima lebih besar berada di Subbab 13B.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan terapan dari Bab 2. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 3 saat memeriksa ord_13(10) (10^2=100≡9, 10^3≡90≡12≡−1, jadi ord = 6).</p>

  </details>

  <details>
  <summary><h3>B. Paket B: ordo pada prima sedang (p = 17, 19, 23)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan algoritma penurunan pembagi prima φ(p) untuk pangkat yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat berulang untuk eksponen 8, 9, dan 11</li>
    <li>Uji ord_17(a) untuk prima Fermat</li>
    <li>Uji ord_23(2) dan ord_23(5)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima sedang, urutan uji a^{(p-1)/q} lebih hemat daripada menghitung a^1, a^2, a^3 berurutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan kuadrat berulang mod p.</li>
    <li>Bagi φ(p) oleh faktor prima yang memenuhi a^{k/q} ≡ 1.</li>
    <li>Laporkan sisa faktor akhir.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: ord_17(2) = 8, ord_17(9) = 8, ord_19(7) = 3, ord_19(4) = 9, ord_23(2) = 11. Latihan: hitung ord_23(3) dan ord_23(5).</p>

  <h4>Batas Cakupan</h4>
  <p>Prima sedang hingga 23; fokus pada teknik manual bebas kalkulator.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2B–2C. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mereduksi 2^{11} mod 23: ingat 2^{11} = 2.048 = 23×89 + 1 ≡ 1 (mod 23).</p>

  </details>

  <details>
  <summary><h3>C. Paket C: ordo pada modulus pangkat prima dan 2p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan ordo di luar modulus prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan φ(9)=6, φ(18)=6, φ(25)=20, φ(27)=18</li>
    <li>Perbandingan ordo a mod p dan mod p^2</li>
    <li>Pengecekan syarat gcd(a, m) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan a dengan gcd(a, p) = 1, selalu berlaku ord_p(a) | ord_{p^k}(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung terlebih dahulu ord_p(a).</li>
    <li>Bandingkan kandidat kelipatan ord_p(a) yang membagi φ(p^k).</li>
    <li>Uji dengan kuadrat berulang mod p^k.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: ord_25(7) = 4, ord_25(3) = 20, ord_27(2) = 18, ord_18(7) = 3. Latihan: hitung ord_25(24) dan ord_25(6).</p>

  <h4>Batas Cakupan</h4>
  <p>Pangkat prima ganjil; kasus 2^k ditangani di Subbab 13D.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 5D–5E. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ord_25(7) = 20 karena 7 tidak ≡ 1 mod 25, padahal 7^4 = 2401 ≡ 1 (mod 25)!</p>

  </details>

  <details>
  <summary><h3>D. Paket D: ordo pada modulus komposit dan 2^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus lcm(ord_m(a), ord_n(a)) pada modulus coprime serta perhitungan langsung mod 16.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan ord_15(a) menjadi mod 3 dan mod 5</li>
    <li>Pemecahan ord_21(a) menjadi mod 3 dan mod 7</li>
    <li>Pola ordo ganjil mod 16</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan modulus komposit membuat perhitungan ordo besar tetap cepat dan akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan modulus ke faktor-faktor prima berpangkat.</li>
    <li>Hitung ordo pada masing-masing faktor.</li>
    <li>Ambil kpk (lcm) seluruh nilai ordo tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: ord_15(7) = lcm(1, 4) = 4, ord_21(2) = lcm(2, 3) = 6, ord_16(5) = 4, ord_16(7) = 2. Latihan: hitung ord_35(2) dan ord_32(5).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghitungan ordo; CRT umum ada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 3D. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan ord_3(2)·ord_7(2) = 6 (kebetulan benar), lalu juga mengalikan ord_3(2)·ord_5(2) = 8 (salah, seharusnya lcm(2, 4) = 4!).</p>

  </details>

  <details>
  <summary><h3>E. Paket E: soal pembuktian ringkas berbasis ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengembangkan ketangkasan argumen deduktif dengan memanfaatkan kriteria keterbagian eksponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian ord_m(a^k) untuk kasus spesifik</li>
    <li>Sifat pembagi prima bilangan Fermat</li>
    <li>Keberadaan faktor prima dari 2^p − 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti singkat berbasis ordo biasanya hanya memerlukan 3–5 baris aljabar eksponen yang presisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Nyatakan definisi ordo k = ord_m(a).</li>
    <li>Gunakan kriteria k | n pada hipotesis soal.</li>
    <li>Simpulkan sifat keterbagian atau kongruensi yang diminta.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan setiap pembagi prima p dari bilangan Fermat F_3 = 2^8 + 1 = 257 memenuhi p ≡ 1 (mod 16). Jawab: 2^8 ≡ −1 ⇒ 2^{16} ≡ 1 (mod p), sehingga ord_p(2) = 16; menurut Fermat, 16 | (p−1) ⇒ p ≡ 1 (mod 16). Latihan: buktikan hal serupa untuk F_4 = 65.537.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian tingkat dasar; uji keprimaan penuh Fermat berada di Rumpun 01.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kematangan bukti dari Bab 3A. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim 2^8 ≡ −1 (mod p) otomatis berarti ord_p(2) = 8 (seharusnya 16).</p>

  </details>

  <details>
  <summary><h3>F. Kunci verifikasi dan evaluasi mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil seluruh Paket A–E menggunakan tiga pemeriksaan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan batas atas ord_m(a) ≤ λ(m)</li>
    <li>Verifikasi a^d ≡ 1 (mod m)</li>
    <li>Verifikasi tidak ada pembagi prima q | d dengan a^{d/q} ≡ 1 (mod m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai d hanya sah disebut ord_m(a) apabila lulus uji positif (a^d ≡ 1) sekaligus uji minimalitas (a^{d/q} ≢ 1 untuk tiap prima q | d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung ulang a^d mod m.</li>
    <li>Uji semua faktor prima q dari d.</li>
    <li>Catat soal yang keliru untuk diulang kembali.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit: klaim ord_21(2) = 6 → cek 2^6 = 64 ≡ 1 (mod 21), cek 2^3 = 8 ≢ 1 dan 2^2 = 4 ≢ 1 → sah! Latihan: audit jawaban Anda untuk ord_35(2) = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri penutup Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar akurasi sebelum Bab 14. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Merasa cukup dengan a^d ≡ 1 tanpa menguji minimalitas d.</p>

  </details>

</details>
<details>
<summary><h2>Bab 14: Latihan akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan terpadu klasifikasi Gauss, pencarian akar primitif terkecil, lifting ke p^k, dan penurunan seluruh akar primitif.</p>

  <details>
  <summary><h3>A. Paket A: saringan ada atau tidaknya akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih modulus yang memiliki akar primitif dari daftar campuran bilangan 10 hingga 50.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi 10 modulus beruntun</li>
    <li>Penulisan bentuk Gauss sebagai alasan</li>
    <li>Penyebutan nilai φ(φ(m)) bagi yang valid</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya bilangan berbentuk 2, 4, p^k, atau 2p^k (p prima ganjil) yang lolos saringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan setiap m.</li>
    <li>Cocokkan dengan daftar Gauss.</li>
    <li>Hitung φ(φ(m)) jika valid, atau tulis 'Tidak ada'.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi: m=22 (2·11 → ada, 4), m=24 (2^3·3 → tidak), m=25 (5^2 → ada, 8), m=26 (2·13 → ada, 4), m=27 (3^3 → ada, 6), m=28 (2^2·7 → tidak). Latihan: uji m = 34, 36, 38, 40, 42, 46, 49, 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi cepat tanpa mencari nilai g.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 6A. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira m = 28 = 4·7 memiliki akar primitif karena hanya memuat satu prima ganjil.</p>

  </details>

  <details>
  <summary><h3>B. Paket B: mencari akar primitif terkecil mod p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih algoritma pengujian pangkat prima p−1 pada prima 17, 19, 23, 29, 31.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari uji kuadrat sempurna</li>
    <li>Uji kandidat g = 2, 3, 5</li>
    <li>Verifikasi dua faktor prima p−1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saringan prima dari p−1 selalu menghasilkan kepastian dalam maksimal 2–3 uji per kandidat g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p−1.</li>
    <li>Uji g = 2, lalu 3, lalu 5 jika perlu.</li>
    <li>Hentikan pada g pertama yang seluruh g^{(p-1)/q} ≢ 1 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 31 (p−1 = 30 = 2·3·5; uji eksponen 15, 10, 6): g = 2 gagal (2^5 = 32 ≡ 1 → 2^{10} ≡ 1). Uji g = 3: 3^6 = 729 ≡ 16 ≠ 1, 3^{10} ≡ 25 ≠ 1, 3^{15} ≡ 30 ≠ 1 → g = 3 akar primitif! Latihan: cari g(37) (hasil: 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencari g terkecil; penurunan penuh berada di Subbab 14D.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 6B. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan satu dari tiga faktor prima (mis. 5) pada p−1 = 30.</p>

  </details>

  <details>
  <summary><h3>C. Paket C: lifting ke p^k dan konversi ke 2p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaplikasikan teorema lifting dan aturan paritas pada lima kasus berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji g^{p-1} mod p^2</li>
    <li>Penggantian g → g + p bila gagal</li>
    <li>Penyesuaian ganjil untuk 2p^k</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menguji satu pangkat mod p^2, diperoleh akar primitif berlaku serentak untuk seluruh p^k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai dari g akar primitif mod p.</li>
    <li>Hitung g^{p-1} mod p^2; jika 1, ganti g + p.</li>
    <li>Untuk 2p^k, tambahkan p^k bila g genap.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 98 = 2·7^2: g(7) = 3. Uji 3^6 = 729 ≡ 43 ≢ 1 (mod 49) → 3 akar primitif mod 49. Karena 3 ganjil, 3 langsung akar primitif mod 98! Latihan: cari akar primitif mod 162 = 2·3^4 dan mod 125 = 5^3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kandidat berbasis g terkecil; metode acak tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5D–5E dan 6C. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah g = 3 mod 49 menjadi 3 + 49 = 52 untuk mod 98 sehingga menjadi genap dan gagal.</p>

  </details>

  <details>
  <summary><h3>D. Paket D: menurunkan seluruh daftar akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencetak seluruh himpunan akar primitif untuk mod 9, 14, 17, 18, dan 19.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendaftaran semua k dengan gcd(k, φ(m)) = 1</li>
    <li>Perhitungan berurutan g^k mod m</li>
    <li>Pengurutan akhir dan pengecekan cacah φ(φ(m))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan dari satu akar primitif jauh lebih cepat dibandingkan menguji satu per satu semua elemen {1, ..., m−1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis h = φ(m) dan daftar eksponen relatif prima dengan h.</li>
    <li>Evaluasi g^k mod m.</li>
    <li>Cocokkan jumlah dengan φ(h).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 19 (g = 2, h = 18): k ∈ {1, 5, 7, 11, 13, 17} → {2, 13, 14, 15, 3, 10}, terurut {2, 3, 10, 13, 14, 15} (6 buah = φ(18)). Latihan: turunkan seluruh akar primitif mod 14 dan mod 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencetak lengkap untuk modulus kecil; modulus besar cukup dilaporkan cacahnya.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 6D. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan k = 3 atau 9 pada mod 19 padahal tidak relatif prima dengan 18.</p>

  </details>

  <details>
  <summary><h3>E. Paket E: soal pembuktian hasil kali semua akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan teorema klasik bahwa hasil kali semua akar primitif mod p (p > 3) kongruen 1 (mod p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan invers g^k · g^{φ-k} ≡ 1 (mod p)</li>
    <li>Ketiadaan elemen berinvers diri di antara akar primitif untuk p > 3</li>
    <li>Contoh numerik pada mod 7, 11, 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima p > 3, himpunan akar primitif terbagi habis dalam pasangan invers (h, h^{-1}) yang saling berbeda, sehingga hasil kalinya ≡ 1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan jika h akar primitif, maka h^{-1} juga akar primitif.</li>
    <li>Buktikan h ≠ h^{-1} karena ord_p(h) = p−1 ≥ 4 > 2.</li>
    <li>Pasangkan seluruh elemen sehingga hasil kali tiap pasang ≡ 1 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11: akar primitif {2, 6, 7, 8} → (2·6)·(7·8) = 12·56 ≡ 1·1 = 1 (mod 11). Mod 13: (2·7)·(6·11) = 14·66 ≡ 1·1 = 1 (mod 13). Latihan: verifikasi hasil kali akar primitif mod 17 dan kasus p = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prima p > 3; untuk p = 3 hasilnya 2 ≡ −1 (mod 3).</p>

  <h4>Keterkaitan</h4>
  <p>Latihan pengayaan struktur simetri invers. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi hasil ≡ 1 (mod p) ke p = 3 tanpa mengecualikan kasus tunggal tersebut.</p>

  </details>

</details>
<details>
<summary><h2>Bab 15: Soal cerita mencari pembangkit sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep ordo dan akar primitif ke konteks nyata: rotasi jadwal, pembangkit bilangan acak semu linier, pengocokan kartu, dan penyambungan kabel.</p>

  <details>
  <summary><h3>A. Pembangkit bilangan acak semu (LCG) periode penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pengali a pada x_{n+1} ≡ a·x_n (mod p) agar deret acak semu mengunjungi seluruh {1, ..., p−1}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode LCG perkalian murni tepat sama dengan ord_p(a)</li>
    <li>Syarat periode penuh p−1 adalah a akar primitif mod p</li>
    <li>Pembandingan deret pendek (a bukan akar primitif) dan penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembangkit kongruensi multiplikatif x_{n+1} ≡ a·x_n (mod p) dengan bibit x_0 ∈ {1, ..., p−1} memiliki periode tepat ord_p(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan modulus prima p.</li>
    <li>Pilih pengali a yang merupakan akar primitif mod p.</li>
    <li>Uji urutan mulai dari x_0 = 1 untuk memastikan semua nilai {1, ..., p−1} muncul sebelum kembali ke 1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 11, memilih a = 2 menghasilkan urutan penuh panjang 10: 1, 2, 4, 8, 5, 10, 9, 7, 3, 6, lalu kembali ke 1. Sebaliknya a = 4 hanya memberi siklus panjang 5: {1, 4, 5, 9, 3}. Latihan: pilih pengali periode penuh untuk p = 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas LCG multiplikatif murni; uji statistik keacakan modern berada di cabang Statistika/Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi komputasi klasik akar primitif. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih pengali a = 2 pada semua modulus prima tanpa mengecek ord_p(2) (gagal di p = 7, 17, 23).</p>

  </details>

  <details>
  <summary><h3>B. Simulasi pengocokan kartu riffle shuffle sempurna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berapa kali kocokan sempurna dibutuhkan untuk mengembalikan tumpukan 2n kartu ke susunan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan posisi indeks i → 2i mod (2n−1) pada out-shuffle</li>
    <li>Pemetaan i → 2i mod (2n+1) pada in-shuffle</li>
    <li>Pengembalian susunan awal tepat pada ord_m(2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dek berisi 2n kartu (posisi 0 sampai 2n−1), out-shuffle sempurna memetakan setiap posisi dalam ke 2i mod (2n−1), sehingga kembali ke awal setelah ord_{2n-1}(2) kocokan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan jumlah kartu N = 2n.</li>
    <li>Hitung modulus m = N−1 (out-shuffle) atau m = N+1 (in-shuffle).</li>
    <li>Hitung ord_m(2) sebagai banyak kocokan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dek 52 kartu (out-shuffle): m = 51. Karena 2^8 = 256 = 5×51 + 1 ≡ 1 (mod 51), dibutuhkan tepat 8 kali out-shuffle sempurna! Latihan: hitung banyak in-shuffle sempurna untuk dek 12 kartu (m = 13, hasil: ord_13(2) = 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis out-shuffle dan in-shuffle standar; teknik pengacakan probabilistik di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi kombinatorial ordo bilangan yang populer. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 8 out-shuffle dan 8 in-shuffle sama pada dek 52 kartu (padahal ord_53(2) = 52 in-shuffle!).</p>

  </details>

  <details>
  <summary><h3>C. Penyusunan rotasi penempatan tugas tanpa pengulangan cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pola lompatan tetap dengan perkalian modular untuk giliran tim berukuran p−1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi p−1 tim melalui residu tereduksi mod p</li>
    <li>Penggunaan akar primitif g agar setiap putaran menutupi semua posisi</li>
    <li>Analisis mengapa komposit non-siklik memerlukan pola tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lompatan perkalian ×g (mod p) menghasilkan permutasi siklus tunggal berpanjang p−1 jika dan hanya jika g adalah akar primitif modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Berikan label {1, ..., p−1} pada tiap tim.</li>
    <li>Pilih akar primitif g mod p sebagai faktor pengali.</li>
    <li>Tentukan jadwal putaran k menggunakan g^k mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah turnamen dengan 6 tim memakai mod 7 dan pengali g = 3: putaran 1–6 mengikuti urutan posisi {3, 2, 6, 4, 5, 1}. Latihan: rancang siklus 10 putaran memakai mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Model siklik sederhana; algoritma penjadwalan turnamen penuh berada di cabang Matematika Diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Konteks praktis pembangkit sisa. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pengali 2 pada 6 tim (mod 7) sehingga hanya 3 tim yang bergilir terus-menerus.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari interferensi pada pengkabelan berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konsep deret pangkat akar primitif untuk mengacak urutan pasangan kabel secara terstruktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah dua kawat bertetangga berulang kali berdampingan</li>
    <li>Penempatan berbasis selisih konstan pada barisan akar primitif</li>
    <li>Contoh rancangan ringkas untuk p = 7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengkabelan yang dipetakan melalui pangkat akar primitif mod p, urutan lilitan berbeda pada tiap segmen sehingga mengurangi derau silang kumulatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi jumlah saluran n = p−1.</li>
    <li>Gunakan g akar primitif mod p untuk menghasilkan urutan segmen.</li>
    <li>Pastikan seluruh saluran muncul tepat sekali tiap putaran.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 6 pasang kabel (p = 7, g = 3), urutan segmen pertama adalah (1, 3, 2, 6, 4, 5). Latihan: bandingkan jumlah pasangan berdekatan yang sama jika diganti pengali g = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konseptual desain sistem; perhitungan fisika induktansi berada di bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi klasik yang dibahas langsung pada Rosen Bab 8. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat jumlah kabel harus p−1 (atau menyesuaikan dengan kabel dummy bila perlu).</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemodelan soal cerita menjadi masalah ordo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan membaca masalah berulang periodik dan mengekstrak basis, modulus, serta target ordo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi parameter (a, m) dari teks soal</li>
    <li>Pemeriksaan syarat gcd(a, m) = 1</li>
    <li>Interpretasi kembali hasil k ke satuan asli (putaran, detik, kocokan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap masalah penggandaan posisi periodik modulo m diselesaikan dengan mencari ord_m(a) lalu memaknainya dalam satuan konteks soal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis aturan transisi p_t ≡ a·p_{t-1} (mod m).</li>
    <li>Pastikan gcd(a, m) = 1.</li>
    <li>Hitung ord_m(a) dan nyatakan kesimpulan dalam kalimat utuh.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah roda kode 18 gigi (label 1–18, hanya 6 gigi aktif relatif prima dengan 18) memutar posisi aktif dengan rumus p_{t+1} ≡ 5·p_t (mod 18). Karena ord_18(5) = 6, roda kembali ke posisi awal setiap 6 langkah penuh. Latihan: tentukan periode jika rumus diubah menjadi p_{t+1} ≡ 7·p_t (mod 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pemodelan kontekstual; pengantar langsung ke simulasi desimal di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis terapan Bab 15. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jawaban angka murni (mis. '6') tanpa menyatakan satuan langkah/kocokan yang diminta.</p>

  </details>

</details>
<details>
<summary><h2>Bab 16: Menaksir banyak akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan kemampuan menaksir besarnya φ(φ(m)) secara cepat berdasarkan faktorisasi prima φ(m) tanpa menghitung satu per satu.</p>

  <details>
  <summary><h3>A. Menaksir dengan produk ∏ (1 − 1/q) dari faktor prima φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan cacah akar primitif melalui kontribusi pengurangan dari setiap faktor prima berbeda q | φ(m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor pengurang utama berasal dari q = 2 (memotong setengah)</li>
    <li>Faktor q = 3 memotong sepertiga sisanya, q = 5 memotong seperlima</li>
    <li>Dampak kecil dari faktor prima q ≥ 11</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena φ(φ(m)) = φ(m) · ∏_{q | φ(m)} (1 − 1/q), taksiran kasar cukup menyertakan 2–3 faktor prima terkecil dari φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan φ(m) dan pisahkan prima-prima berbeda q_1 < q_2 < ....</li>
    <li>Kalikan φ(m) dengan faktor (1 − 1/q) berurutan dari kecil ke besar.</li>
    <li>Hitung hasil eksaknya sebagai verifikasi akhir.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 101, φ(101) = 100 = 2^2·5^2. Cukup dua faktor: 100 × (1/2) × (4/5) = 40 akar primitif eksak! Latihan: taksir dan hitung eksak banyak akar primitif mod 103 (φ = 102 = 2·3·17).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penghitungan tepat dan heuristik cepat; batas bawah analitik di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Perluasan langsung Bab 9C. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan eksponen faktor prima φ(m) dalam rumus rasio (seharusnya hanya prima berbeda q).</p>

  </details>

  <details>
  <summary><h3>B. Kasus ekstrem tinggi: prima aman p = 2q + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa hampir separuh dari semua elemen pada prima aman adalah akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi φ(p) = 2q hanya punya dua faktor prima</li>
    <li>Nilai eksak φ(2q) = q−1</li>
    <li>Implikasi kemudahan mencari akar primitif secara acak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima aman p = 2q + 1 (q prima ganjil), terdapat tepat q−1 akar primitif, yaitu (p−3)/2 atau mendekati 50%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah (p−1)/2 adalah bilangan prima q.</li>
    <li>Hitung langsung q−1 sebagai banyak akar primitif.</li>
    <li>Peluang memilih akar primitif acak adalah (q−1)/(2q).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 47 (q = 23 prima) memiliki tepat 22 akar primitif dari 46 (47,8%). p = 59 (q = 29 prima) memiliki 28 akar primitif dari 58 (48,3%). Latihan: hitung untuk p = 83 dan p = 107.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat cacah; pemilihan prima aman untuk kriptografi Diffie–Hellman berada di cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan keistimewaan prima aman. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap prima berbentuk 2k + 1 adalah prima aman tanpa memeriksa apakah k juga prima.</p>

  </details>

  <details>
  <summary><h3>C. Kasus ekstrem rendah: p−1 memiliki banyak prima kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa prima seperti p = 211 atau p = 2.311 memiliki proporsi akar primitif yang sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh p = 31 (30 = 2·3·5 → 26,7%)</li>
    <li>Contoh p = 211 (210 = 2·3·5·7 → 22,9%)</li>
    <li>Pengamatan bahwa faktor prima besar jarang memangkas proporsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin banyak bilangan prima kecil berbeda membagi p−1, semakin kecil rasio φ(p−1)/(p−1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar prima kecil berurutan q = 2, 3, 5, 7, ....</li>
    <li>Kalikan faktor (1 − 1/q) untuk melihat penyusutan kumulatif.</li>
    <li>Bandingkan dengan nilai p yang memiliki sedikit faktor prima.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 211, φ = 210 = 2·3·5·7 → φ(210) = 1·2·4·6 = 48 akar primitif dari 210 (22,9%). Latihan: hitung eksak cacah akar primitif mod 61 (φ = 60 = 2^2·3·5).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan kasus ekstrem pada prima kecil–menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 16B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p = 211 tidak memiliki akar primitif sama sekali karena proporsinya rendah.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir peluang memilih akar primitif secara acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan rasio φ(φ(p))/(p−1) dengan rata-rata jumlah percobaan sampai menemukan satu akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model percobaan geometrik sederhana E[X] = 1/ρ</li>
    <li>Pembandingan rata-rata 2 percobaan (prima aman) vs. ~4,4 percobaan (p = 211)</li>
    <li>Pesan praktis mengapa pencarian akar primitif selalu cepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika proporsi akar primitif adalah ρ = φ(φ(p))/(p−1), maka rata-rata banyaknya pilihan acak hingga menemukan satu akar primitif ialah 1/ρ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung ρ = φ(p−1)/(p−1).</li>
    <li>Hitung kebalikannya 1/ρ.</li>
    <li>Tafsirkan sebagai perkiraan banyak kandidat sebelum berhasil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 101, ρ = 40/100 = 0,40 sehingga rata-rata 1/0,40 = 2,5 percobaan. Pada p = 211, ρ = 48/210 ≈ 0,229 sehingga rata-rata 4,4 percobaan. Latihan: hitung rata-rata percobaan untuk p = 61.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi probabilistik elementer; tidak mengembangkan distribusi teoretis lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori bilangan dan intuisi peluang. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung 1/ρ menggunakan φ(p−1)/p (tidak akurat untuk p kecil) alih-alih φ(p−1)/(p−1).</p>

  </details>

  <details>
  <summary><h3>E. Latihan estimasi dan perbandingan dua modulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan mana dari dua modulus yang lebih kaya akar primitif tanpa harus mendaftar seluruh elemennya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan p = 43 vs. p = 47</li>
    <li>Perbandingan m = 49 vs. m = 50</li>
    <li>Verifikasi akhir lewat perhitungan eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan faktorisasi φ(m) memungkinkan penilaian cepat dua modulus dalam hitungan detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan kedua modulus lolos syarat Gauss.</li>
    <li>Faktorkan φ(m_1) dan φ(m_2).</li>
    <li>Bandingkan nilai φ(φ(m)) serta rasionya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan p = 43 (φ = 42 = 2·3·7 → 12 akar primitif, 28,6%) vs. p = 47 (φ = 46 = 2·23 → 22 akar primitif, 47,8%): p = 47 unggul jauh baik mutlak maupun proporsi! Latihan: bandingkan p = 53 vs. p = 61.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis estimasi; penutup bagian kuantitatif sebelum pembahasan tabel indeks.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 9 dan 16. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bilangan prima yang lebih besar selalu memiliki jumlah akar primitif mutlak yang lebih banyak.</p>

  </details>

</details>
<details>
<summary><h2>Bab 17: Indeks dan tabel logaritma</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah analogi mendalam antara indeks modular dan logaritma real, termasuk bagaimana hukum perkalian, pembagian, pangkat, serta ganti basis bekerja sejajar.</p>

  <details>
  <summary><h3>A. Tabel kesejajaran indeks modular dan logaritma real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan seluruh hukum logaritma real berdampingan dengan padanannya dalam aritmetika modular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis g > 0, g ≠ 1 vs. akar primitif g mod m</li>
    <li>Domain x > 0 vs. gcd(a, m) = 1</li>
    <li>Identitas, perkalian, pembagian, pangkat, dan ganti basis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks ind_g(a) adalah isomorfisme antara grup perkalian (ℤ/mℤ)* dan grup penjumlahan ℤ/φ(m)ℤ, persis seperti log_b(x) memetakan (ℝ_{>0}, ×) ke (ℝ, +).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pasangkan setiap sifat log_b dengan ind_g.</li>
    <li>Catat perbedaan utama: kesamaan log_b bersifat eksak di ℝ, sedangkan ind_g bersifat kongruen mod φ(m).</li>
    <li>Perhatikan ketiadaan sifat monotonik pada ind_g.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kontras: pada ℝ, 2 < 3 ⇒ log_2(2) < log_2(3). Di mod 11 (g = 2): 2 < 3 tetapi ind_2(2) = 1 dan ind_2(3) = 8; sementara 3 < 4 tetapi ind_2(3) = 8 > ind_2(4) = 2! Latihan: lengkapi tabel perbandingan untuk sifat akar ke-n.</p>

  <h4>Batas Cakupan</h4>
  <p>Analogi struktural; pembahasan isomorfisme abstrak formal berada di cabang Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batasan analogi di Bab 7. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengurutkan ind_g(a) < ind_g(b) berdasarkan urutan angka biasa a < b.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan sifat eksponensial dan sifat acak logaritma diskret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa menghitung g^k mod m mudah sedangkan mencari ind_g(a) sulit untuk prima besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: kuadrat berulang O(log m) langkah</li>
    <li>Arah balik: tidak ada fungsi invers halus atau pencarian biner</li>
    <li>Dasar keamanan satu arah pada kriptografi modern</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi k ↦ g^k mod p bertindak seperti pengacak deterministik: perubahan kecil pada k menghasilkan lompatan tak berpola pada residu modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bandingkan barisan 2^1, 2^2, 2^3, 2^4 mod 13 (2, 4, 8, 3, 6, 12, ...).</li>
    <li>Perhatikan naik-turunnya nilai secara tak monoton.</li>
    <li>Tafsirkan mengapa tabel terbalik perlu dicari satu per satu untuk modulus kecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 13 (g = 2): menaikkan eksponen dari 3 ke 4 menurunkan nilai dari 8 menjadi 3; dari 5 ke 6 menaikkan dari 6 menjadi 12; dari 6 ke 7 kembali turun ke 11. Latihan: gambar urutan naik-turun 3^k mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi satu arah; analisis kompleksitas asimtotik berada di cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Konteks mengapa logaritma diskret penting. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai metode bagi-dua (binary search) untuk mencari ind_g(a) pada tabel residu terurut.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah basis tabel indeks secara efisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus ganti basis pada seluruh baris tabel sekaligus menggunakan satu pengali tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali tetap u = (ind_g(h))^{-1} mod φ(m)</li>
    <li>Contoh transformasi penuh dari basis g = 2 ke basis h = 6 pada mod 13</li>
    <li>Verifikasi dua entri silang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengubah seluruh tabel indeks mod m dari basis g ke basis h, cukup kalikan setiap entri dengan konstanta tunggal u = (ind_g(h))^{-1} mod φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari c = ind_g(h) dari tabel lama.</li>
    <li>Hitung u = c^{-1} mod φ(m).</li>
    <li>Untuk tiap a, tulis ind_h(a) = (u · ind_g(a)) mod φ(m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2, φ = 12), pindah ke h = 6: c = ind_2(6) = 5. Karena 5·5 = 25 ≡ 1 (mod 12), maka u = 5! Contoh: ind_6(3) ≡ 5·ind_2(3) = 5·4 = 20 ≡ 8 (mod 12). Cek: 6^8 mod 13 = 3! Latihan: hitung ind_6(9) dan ind_6(10) memakai u = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus dua basis yang sama-sama akar primitif.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan praktis Bab 7D. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan dengan ind_g(h) langsung alih-alih inversnya modulo φ(m).</p>

  </details>

  <details>
  <summary><h3>D. Menghindari galat tanda pada pembagian dan pengurangan indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap hasil ind_g(a · b^{-1}) selalu dikembalikan ke rentang baku {0, 1, ..., φ(m)−1}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi nilai negatif dengan menambah kelipatan φ(m)</li>
    <li>Contoh pada penyelesaian (7 / 9) mod 13</li>
    <li>Uji balik melalui perkalian silang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena −k ≡ φ(m) − k (mod φ(m)), setiap selisih negatif dapat langsung diubah ke eksponen positif yang sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung selisih s = ind_g(a) − ind_g(b).</li>
    <li>Jika s < 0, tambahkan φ(m) hingga 0 ≤ s < φ(m).</li>
    <li>Ambil residu g^s mod m dan uji b·g^s ≡ a (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2): hitung 3/7 mod 13 → s = ind_2(3) − ind_2(7) = 4 − 11 = −7 ≡ 5 (mod 12) → 2^5 ≡ 6 (mod 13). Cek: 7·6 = 42 ≡ 3 (mod 13)! Latihan: hitung 5/8 mod 13 lewat indeks.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pengurangan standar; tidak berlaku bila penyebut b ≡ 0 (mod m).</p>

  <h4>Keterkaitan</h4>
  <p>Pencegahan kesalahan tanda di Bab 8 dan 18. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai negatif −7 sebagai eksponen positif 7 tanpa menambahkan 12 terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat konversi tabel dan operasi pecahan modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan perubahan basis dan operasi pembagian modular pada satu rangkaian kerja ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pindah basis mod 11 dari g = 2 ke h = 7</li>
    <li>Evaluasi ekspresi pecahan modular pada basis baru</li>
    <li>Verifikasi bahwa hasil residu sama di kedua basis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir suatu evaluasi modular x ≡ a·b^{-1} (mod m) tidak bergantung pada pilihan akar primitif g yang digunakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selesaikan ekspresi menggunakan basis g.</li>
    <li>Konversi indeks ke basis h dan selesaikan ulang.</li>
    <li>Pastikan residu x yang diperoleh identik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11 (g = 2, h = 7): ind_2(7) = 7, invers 7 mod 10 adalah 3 (karena 21 ≡ 1). Hitung 5/3 mod 11: di basis 2 → ind_2(5)−ind_2(3) = 4−8 = −4 ≡ 6 → x = 9; di basis 7 → ind_7(5) = 3·4 ≡ 2, ind_7(3) = 3·8 ≡ 4 → 2−4 ≡ 8 (mod 10) → 7^8 ≡ 9! Latihan: uji ulang untuk 4/9 mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengayaan menjelang studi kasus penuh di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup rangkaian teori indeks. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan bahwa nilai indeks berubah saat basis diganti, tetapi nilai residu x mod m harus tetap sama.</p>

  </details>

</details>
<details>
<summary><h2>Bab 18: Kajian kasus tabel indeks modulo prima kecil</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh isi Buku 13 lewat penyusunan, verifikasi, dan pemakaian penuh tabel indeks modulo 17 (basis g = 3) sebagai proyek akhir terpadu.</p>

  <details>
  <summary><h3>A. Tahap 1: memastikan akar primitif g = 3 modulo 17</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi secara lengkap bahwa 3 merupakan akar primitif terkecil modulo 17.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji g = 2 gagal karena 2^8 ≡ 1 (mod 17)</li>
    <li>Uji g = 3 lolos karena 3^8 ≡ −1 (mod 17)</li>
    <li>Cacah akar primitif mod 17 adalah φ(16) = 8 buah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena φ(17) = 16 = 2^4 hanya memiliki satu faktor prima q = 2, syarat akar primitif mod 17 cukup satu uji: g^8 ≢ 1 (mod 17).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi 2^8 mod 17 dengan kuadrat berulang.</li>
    <li>Evaluasi 3^8 mod 17 dengan kuadrat berulang.</li>
    <li>Simpulkan g = 3 sebagai akar primitif terkecil mod 17.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>2^4 = 16 ≡ −1 ⇒ 2^8 ≡ 1 (mod 17) (gagal). 3^2 = 9, 3^4 = 81 ≡ 13 ≡ −4, 3^8 ≡ 16 ≡ −1 (mod 17) (lolos!). Latihan: buktikan g = 5 juga merupakan akar primitif mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah pembuka proyek akhir mod 17; dapat diadaptasi untuk prima lain.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2B dan 6B. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira g = 2 otomatis menjadi akar primitif mod 17 karena 17 prima Fermat.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2: membangun tabel lengkap pangkat dan indeks mod 17</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel 16 baris berpasangan (k ↔ 3^k mod 17) secara bebas salah hitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar k = 0 sampai 15 → 3^k mod 17</li>
    <li>Daftar invers terurut a = 1 sampai 16 → ind_3(a)</li>
    <li>Audit jumlah dan simetri 3^{k+8} ≡ −3^k (mod 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat 3^{k+8} ≡ −3^k (mod 17) memangkas setengah beban hitung karena paruh kedua tabel cukup diambil komplemen 17 dari paruh pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung 3^0 sampai 3^7 mod 17.</li>
    <li>Isi 3^8 sampai 3^{15} sebagai 17 − 3^{k-8}.</li>
    <li>Balik pasangan (k, a) menjadi tabel urut a = 1..16.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Paruh awal (k=0..7): [1, 3, 9, 10, 13, 5, 15, 11]. Paruh akhir (k=8..15): [16, 14, 8, 7, 4, 12, 2, 6]. Cek: 1+16=17, 3+14=17, ..., 11+6=17! Tabel indeks a=1..16: [0, 14, 1, 12, 5, 15, 11, 10, 2, 3, 7, 13, 4, 9, 6, 8]. Latihan: gunakan tabel untuk memverifikasi semua 8 akar primitif mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel utama studi kasus; dipakai untuk seluruh Subbab 18C–18E.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7E dan 11D. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis satu angka pada paruh awal sehingga paruh kedua ikut meleset.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3: menyelesaikan persamaan pangkat dan eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tabel indeks mod 17 untuk memecahkan tiga tipe kongruensi utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kongruensi linier 7x ≡ 11 (mod 17)</li>
    <li>Kongruensi pangkat x^4 ≡ 13 (mod 17)</li>
    <li>Kongruensi eksponensial 5^x ≡ 14 (mod 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan tabel indeks yang sudah teraudit menjadikan penyelesaian soal kompleks mod 17 sekadar aritmetika linier modulo 16.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah tiap kongruensi ke bentuk indeks mod 16.</li>
    <li>Hitung d = gcd dan periksa syarat solusi.</li>
    <li>Kembalikan seluruh solusi x ke residu mod 17.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>(1) 7x ≡ 11 → ind x ≡ 7 − 11 = −4 ≡ 12 (mod 16) → x = 4 (cek: 28 ≡ 11). (2) x^4 ≡ 13 → 4y ≡ 4 (mod 16) → y ≡ 1 (mod 4) → y ∈ {1, 5, 9, 13} → x ∈ {3, 5, 14, 12} (cek: 3^4 = 81 ≡ 13). (3) 5^x ≡ 14 → 5x ≡ 9 (mod 16) → karena 5·13 = 65 ≡ 1, x ≡ 13·9 = 117 ≡ 5 (mod 16) (cek: 5^5 ≡ 14 mod 17!). Latihan: selesaikan x^2 ≡ 15 (mod 17).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus satu prima; adaptasi ke pangkat prima dilakukan dengan prosedur sama.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan penuh Bab 8. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan keempat solusi untuk x^4 ≡ 13 (mod 17) dan hanya menulis x = 3.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4: klasifikasi residu kuadratik dan semua akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menarik daftar lengkap residu kuadratik dan akar primitif mod 17 langsung dari kolom indeks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks genap → residu kuadratik</li>
    <li>Indeks ganjil → non-residu sekaligus akar primitif</li>
    <li>Verifikasi simetri x dan 17−x pada residu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena φ(17) = 16 adalah pangkat dua murni, setiap indeks ganjil secara otomatis relatif prima dengan 16.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil semua a dengan ind_3(a) genap sebagai residu kuadratik.</li>
    <li>Ambil semua a dengan ind_3(a) ganjil sebagai akar primitif.</li>
    <li>Verifikasi bahwa a residu ⇔ (17−a) residu.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Residu kuadratik mod 17: {1, 2, 4, 8, 9, 13, 15, 16} (8 elemen, berpasangan 1+16, 2+15, 4+13, 8+9). Akar primitif mod 17: {3, 5, 6, 7, 10, 11, 12, 14} (8 elemen). Latihan: uji bahwa 5 adalah akar primitif lalu tentukan u = (ind_3(5))^{-1} mod 16 untuk ganti basis.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian khusus mod 17; pengantar langsung ke Buku 15 (Residu Kuadratik).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 dan Rumpun 04. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira simetri a dan 17−a tidak berlaku di mod 17 (berlaku karena 17 ≡ 1 mod 4!).</p>

  </details>

  <details>
  <summary><h3>E. Tahap 5: arsip hasil dan jembatan ke Buku 14</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 13 dengan rangkuman capaian kompetensi serta penunjuk arah menuju Buku 14 (Pecahan Desimal Periodik).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi daftar 16 baris tabel mod 17</li>
    <li>Daftar periksa lima kompetensi inti Buku 13</li>
    <li>Kaitan ordo 10 modulo p dengan panjang periode 1/p di Buku 14</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh alat ordo dan akar primitif pada Buku 13 langsung dipakai pada Buku 14 untuk menentukan panjang periode desimal berulang 1/m sebagai ord_m(10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Arsipkan tabel mod 17 terverifikasi.</li>
    <li>Pastikan seluruh latihan kunci Bab 13–14 tuntas.</li>
    <li>Bawa konsep ordo sebagai bekal utama memasuki Buku 14.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pratinjau ke Buku 14: karena ord_17(10) = 16, maka desimal 1/17 memiliki periode penuh tepat 16 digit (0,0588235294117647...). Status: Buku 13 siap melangkah ke Buku 14 (<em>Pecahan Desimal Periodik dan Periode Primitif</em>). Latihan: periksa apakah 10 adalah akar primitif mod 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 13; pembahasan mendalam desimal berulang sepenuhnya menjadi porsi Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke Buku 14 dalam Rumpun 03. Sumber: Rosen (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan arsip verifikasi tabel sehingga harus menghitung ulang saat memasuki topik periode desimal dan residu kuadratik.</p>

  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill. (Bab 8: <em>Primitive Roots and Indices</em>).</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: Wiley. (Bab 2, Subbab 2.8: <em>Primitive Roots and Power Residues</em>).</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Edisi ke-6). Boston: Addison-Wesley. (Bab 8: <em>Primitive Roots</em>).</li>
</ol>
