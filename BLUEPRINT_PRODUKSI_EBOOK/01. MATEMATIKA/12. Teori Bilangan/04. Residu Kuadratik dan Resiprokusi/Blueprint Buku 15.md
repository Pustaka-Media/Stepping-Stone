<h1>Residu Kuadratik dan Kriteria Euler</h1>

<p>Cetak biru ini merancang buku <strong>Residu Kuadratik dan Kriteria Euler</strong> (Buku 15, Cabang 12. Teori Bilangan, Rumpun 04. Residu Kuadratik dan Resiprokusi). Buku ini menguraikan secara sistematis konsep residu kuadratik (QR) dan non-residu kuadratik (QNR) modulo prima ganjil p, daftar dan invarian QR pada prima kecil, pembuktian |QR_p| = |QNR_p| = (p−1)/2 serta hukum tanda perkalian, metode mencari pasangan akar ±r (mod p) termasuk rumus tertutup untuk p ≡ 3 (mod 4) dan catatan p ≡ 5 (mod 8), pembuktian ganda Kriteria Euler (via Wilson dan Lagrange), Suplemen Pertama (−1) dan Suplemen Kedua (2) beserta aplikasinya pada infinitas prima 4k + 1 dan pembagi bilangan Mersenne, eksponen kuadratik, hubungan QR dengan akar primitif, katalog kesalahan umum, latihan bertingkat, aplikasi kontekstual, penaksiran rasio QR pada komposit, pengangkatan akar (intuisi Hensel) dan CRT, serta kajian kasus berdampingan p = 17 dan p = 23.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Ordo bilangan, akar primitif, dan pecahan desimal periodik berada pada Rumpun 03 (Buku 13–14). Simbol Legendre, Hukum Resiprokusi Kuadratik Gauss, simbol Jacobi, dan aplikasi komposit lengkap berada pada Buku 16–19.</p>

<h2>Daftar Bab Buku 15</h2>
<ol>
<li>Bab 1: Gagasan residu kuadratik (6 subbab)</li>
<li>Bab 2: Daftar residu modulo prima kecil (5 subbab)</li>
<li>Bab 3: Banyak residu kuadratik (5 subbab)</li>
<li>Bab 4: Pasangan akar kuadrat (5 subbab)</li>
<li>Bab 5: Kriteria Euler (5 subbab)</li>
<li>Bab 6: Menerapkan kriteria Euler (5 subbab)</li>
<li>Bab 7: Kriteria Euler untuk minus satu (5 subbab)</li>
<li>Bab 8: Kriteria Euler untuk dua (5 subbab)</li>
<li>Bab 9: Eksponen kuadratik (5 subbab)</li>
<li>Bab 10: Residu kuadratik dan akar primitif (5 subbab)</li>
<li>Bab 11: Tabel residu modulo prima (5 subbab)</li>
<li>Bab 12: Kesalahan umum residu kuadratik (5 subbab)</li>
<li>Bab 13: Latihan daftar residu (5 subbab)</li>
<li>Bab 14: Latihan kriteria Euler (5 subbab)</li>
<li>Bab 15: Soal cerita memeriksa sisa kuadrat (5 subbab)</li>
<li>Bab 16: Menaksir banyak residu (5 subbab)</li>
<li>Bab 17: Residu kuadratik dan akar (5 subbab)</li>
<li>Bab 18: Kajian kasus tabel residu dua prima (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan residu kuadratik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka Rumpun 04 ini memperkenalkan konsep residu kuadratik dan non-residu kuadratik modulo prima ganjil p sebagai pertanyaan apakah x^2 ≡ a (mod p) memiliki solusi.</p>

  <details>
  <summary><h3>A. Sisa yang muncul dari pengkuadratan modulo p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan makna residu kuadratik (QR) dan non-residu kuadratik (QNR) modulo prima ganjil p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib gcd(a, p) = 1 (bilangan 0 dikecualikan dari QR/QNR)</li>
    <li>Pemetaan x ↦ x^2 mod p untuk x ∈ {1, ..., p−1}</li>
    <li>Contoh langsung mod 7: hanya {1, 2, 4} yang muncul</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima ganjil p dan a ∈ ℤ dengan gcd(a, p) = 1, a disebut residu kuadratik modulo p apabila kongruensi x^2 ≡ a (mod p) memiliki solusi; jika tidak, a disebut non-residu kuadratik modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan a ≢ 0 (mod p).</li>
    <li>Hitung x^2 mod p untuk x = 1, 2, ..., (p−1)/2.</li>
    <li>Kumpulkan semua sisa berbeda sebagai himpunan QR mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 7: 1^2≡1, 2^2≡4, 3^2≡2 (mod 7). Maka QR_7 = {1, 2, 4} dan QNR_7 = {3, 5, 6}. Latihan: tentukan QR_5 dan QNR_5 dengan cara yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas definisi modulo prima ganjil; simbol Legendre dan Hukum Resiprokusi diuraikan pada Buku 16–19.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: sifat kongruensi Buku 06 dan ordo/indeks Buku 13. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka 0 ke dalam himpunan residu kuadratik mod p.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi pengecualian kelas nol modulo p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan aljabar mengapa 0 dipisahkan dari pembagian QR dan QNR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>0 hanya memiliki satu akar (x ≡ 0), bukan dua</li>
    <li>Simetri separuh-separuh hanya berlaku pada {1, ..., p−1}</li>
    <li>Kesesuaian dengan nilai simbol Legendre (0/p) = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam klasifikasi kuadratik modulo prima ganjil p, himpunan residu tereduksi {1, ..., p−1} terpartisi habis menjadi QR_p dan QNR_p, sedangkan 0 berdiri sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi a mod p terlebih dahulu.</li>
    <li>Jika a ≡ 0 (mod p), tandai sebagai kasus trivial (solusi tunggal x ≡ 0).</li>
    <li>Jika tidak, tentukan status QR atau QNR.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x^2 ≡ 14 (mod 7), karena 14 ≡ 0 (mod 7), solusi tunggalnya x ≡ 0 (mod 7); 14 tidak digolongkan QR maupun QNR. Latihan: klasifikasikan a = 22, 23, dan 24 modulo 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi baku seluruh literatur teori bilangan S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keselarasan dengan notasi simbol Legendre di Buku 16. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah QR mod 7 sebagai 4 ({0, 1, 2, 4}) alih-alih 3 ({1, 2, 4}).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa cukup mengkuadratkan x = 1 hingga (p−1)/2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat simetri (p − x)^2 ≡ x^2 (mod p) yang memangkas separuh pekerjaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas (p − x)^2 = p^2 − 2px + x^2 ≡ x^2 (mod p)</li>
    <li>Contoh pasangan simetris pada mod 11: (1,10), (2,9), (3,8), (4,7), (5,6)</li>
    <li>Penghematan langkah saat mendaftar QR prima kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena (−x)^2 ≡ x^2 (mod p), seluruh nilai kuadrat modulo p sudah tercapai saat x menjelajahi rentang 1 ≤ x ≤ (p−1)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung m = (p−1)/2.</li>
    <li>Evaluasi x^2 mod p hanya untuk x = 1, 2, ..., m.</li>
    <li>Catat nilai uniknya sebagai QR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 11, cukup hitung 5 kuadrat: 1^2=1, 2^2=4, 3^2=9, 4^2≡5, 5^2≡3. Diperoleh QR_11 = {1, 3, 4, 5, 9} dan sisanya QNR_11 = {2, 6, 7, 8, 10}. Latihan: gunakan sifat simetri untuk mendaftar QR_13.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan p ganjil; untuk prima besar dipakai Kriteria Euler (Bab 5) dan Resiprokusi (Buku 17).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 2 dan Bab 13. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengkuadratkan x sampai p−1 penuh lalu melaporkan duplikat nilai sisa.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan sifat residu pada modulus komposit (catatan awal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa aturan separuh-separuh dan dua akar hanya dijamin pada prima ganjil p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada mod 8, hanya {1} yang menjadi QR dari 4 residu tereduksi</li>
    <li>x^2 ≡ 1 (mod 8) punya 4 akar: {1, 3, 5, 7}</li>
    <li>Pada mod 15, x^2 ≡ 4 (mod 15) punya 4 akar: {2, 7, 8, 13}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada modulus komposit m, banyaknya akar x^2 ≡ a (mod m) dapat melampaui 2 dan cacah QR tidak lagi sama dengan φ(m)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah modulus adalah bilangan prima ganjil.</li>
    <li>Jika komposit, jangan gunakan rumus cacah (p−1)/2 maupun Kriteria Euler.</li>
    <li>Gunakan faktorisasi prima dan CRT untuk modulus komposit.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 8: 1^2≡1, 3^2≡1, 5^2≡1, 7^2≡1 (mod 8) → keempat residu tereduksi semuanya mengarah ke 1! Latihan: cari semua residu kuadratik tereduksi mod 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Sekadar batas domain; analisis komposit penuh berada di Buku 18 (simbol Jacobi dan CRT).</p>

  <h4>Keterkaitan</h4>
  <p>Penegasan batas dari Buku 08. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Kriteria Euler a^{(m-1)/2} mod m pada modulus komposit seperti m = 9 atau m = 15.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mengenali QR dan QNR mod 5, 7, dan 11</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan identifikasi instan status kuadratik pada tiga prima ganjil pertama setelah 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji bilangan negatif (mis. −1, −2, −3 mod p)</li>
    <li>Uji bilangan lebih besar dari p (reduksi dulu!)</li>
    <li>Verifikasi langsung dengan menuliskan akarnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status kuadratik hanya bergantung pada kelas sisa a mod p; reduksi a ke {1, ..., p−1} selalu menjadi langkah pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi a mod p.</li>
    <li>Cocokkan dengan daftar QR_p.</li>
    <li>Jika QR, tuliskan minimal satu akar x.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji mod 11: a = 25 ≡ 3 (QR, akar 5 dan 6); a = −2 ≡ 9 (QR, akar 3 dan 8); a = 18 ≡ 7 (QNR). Latihan: klasifikasikan a = 30, −3, 47, dan 100 modulo 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengantar; tabel lengkap ada di Bab 2 dan Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung Bab 2. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyebut 16 pasti QR (memang benar bila 16 ≢ 0 mod p!), tetapi lupa memeriksa −1 mod 7 yang ternyata QNR.</p>

  </details>

  <details>
  <summary><h3>F. Pratinjau Kriteria Euler sebagai uji tanpa mendaftar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk prima besar, kita dapat mengetahui status QR tanpa mencari akarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan metode daftar saat p = 101 atau p = 1.009</li>
    <li>Pengamatan pola a^{(p-1)/2} mod p bernilai +1 atau −1</li>
    <li>Kaitan erat dengan 10^{(p-1)/2} pada Buku 14 Bab 18B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p dan gcd(a, p) = 1, pangkat a^{(p-1)/2} mod p selalu tepat sama dengan +1 (bila QR) atau −1 (bila QNR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih prima kecil p = 7.</li>
    <li>Hitung a^3 mod 7 untuk a = 1..6.</li>
    <li>Bandingkan hasilnya dengan QR_7 = {1, 2, 4} dan QNR_7 = {3, 5, 6}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 7: 1^3=1, 2^3=8≡1, 4^3=64≡1 (semua QR → +1); 3^3=27≡−1, 5^3≡−1, 6^3≡−1 (semua QNR → −1). Latihan: uji a^5 mod 11 untuk a = 2 dan a = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau visual; pembuktian formal lengkap dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung temuan penutup Buku 14. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil a^{(p-1)/2} mod p = +1 memberi nilai akar x (padahal hanya memberi tahu keberadaan akar).</p>

  </details>

</details>
<details>
<summary><h2>Bab 2: Daftar residu modulo prima kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun daftar lengkap QR dan QNR modulo prima 3, 5, 7, 11, 13, 17, 19, dan 23 serta melatih pengamatan pola simetri dan jumlah.</p>

  <details>
  <summary><h3>A. Daftar lengkap QR dan QNR untuk p = 3, 5, 7, 11</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan acuan langsung empat prima terkecil dan mengamati sifat komplemen negatifnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p=3: QR={1}, QNR={2}</li>
    <li>p=5: QR={1,4}, QNR={2,3}</li>
    <li>p=7: QR={1,2,4}, QNR={3,5,6}; p=11: QR={1,3,4,5,9}, QNR={2,6,7,8,10}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bilangan kuadrat sempurna 1, 4, 9, 16, ... yang tidak habis dibagi p otomatis termasuk dalam QR_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung x^2 mod p untuk x = 1.. (p−1)/2.</li>
    <li>Urutkan himpunan QR_p.</li>
    <li>Ambil komplemennya dalam {1, ..., p−1} sebagai QNR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 11: 1, 4, 9 langsung QR; 16 ≡ 5 dan 25 ≡ 3. Total QR = 5 = (11−1)/2. Latihan: periksa apakah pasangan (a, 11−a) selalu berbeda status QR/QNR.</p>

  <h4>Batas Cakupan</h4>
  <p>Data dasar untuk Bab 7, 8, dan 13.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan visual Bab 1–4. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan 5 sebagai QNR mod 11 (padahal 4^2 = 16 ≡ 5 mod 11).</p>

  </details>

  <details>
  <summary><h3>B. Daftar lengkap QR dan QNR untuk p = 13 dan p = 17</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan pola simetri cermin a ↔ p−a yang muncul pada prima berbentuk p ≡ 1 (mod 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p=13: QR={1,3,4,9,10,12}, simetris 1+12, 3+10, 4+9</li>
    <li>p=17: QR={1,2,4,8,9,13,15,16}, simetris 1+16, 2+15, 4+13, 8+9</li>
    <li>Jumlah semua QR tepat kelipatan p (39 = 3×13 dan 68 = 4×17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap prima p ≡ 1 (mod 4), bilangan a adalah QR jika dan hanya jika p − a juga QR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung x^2 mod p untuk x = 1..(p−1)/4.</li>
    <li>Tambahkan pasangan komplemen p − x^2 mod p.</li>
    <li>Urutkan untuk memperoleh seluruh QR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 13, hitung 1^2=1, 2^2=4, 3^2=9 lalu ambil komplemen 13-nya (12, 9, 4) serta 6^2=36≡10 (komplemen 3). Daftar lengkap QR_13 = {1, 3, 4, 9, 10, 12}. Latihan: buktikan jumlah semua elemen QR_17 = 68 = 4×17.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola cermin khusus p ≡ 1 (mod 4); penjelasan formal ada di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan dengan sifat p ≡ 1 (mod 4) di Buku 13 Bab 10C. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan trik cermin a ↔ p−a pada p = 11 atau p = 19 (keduanya p ≡ 3 mod 4).</p>

  </details>

  <details>
  <summary><h3>C. Daftar lengkap QR dan QNR untuk p = 19 dan p = 23</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan data prima p ≡ 3 (mod 4) yang lebih besar dan memperlihatkan sifat anti-simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p=19: QR={1,4,5,6,7,9,11,16,17} (9 buah)</li>
    <li>p=23: QR={1,2,3,4,6,8,9,12,13,16,18} (11 buah)</li>
    <li>Setiap pasangan (a, p−a) berisi tepat satu QR dan satu QNR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap prima p ≡ 3 (mod 4), tepat salah satu dari {a, p−a} merupakan QR dan yang lainnya QNR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung x^2 mod p untuk x = 1..(p−1)/2.</li>
    <li>Urutkan hasil untuk memperoleh QR_p.</li>
    <li>Verifikasi untuk tiap r ∈ QR_p bahwa p − r ∈ QNR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 19: 1^2=1, 2^2=4, 3^2=9, 4^2=16, 5^2≡6, 6^2≡17, 7^2≡11, 8^2≡7, 9^2≡5. Jumlah semua QR_19 = 76 = 4×19! Latihan: verifikasi bahwa untuk setiap a ∈ {1..11}, tepat satu dari (a, 23−a) ada di QR_23.</p>

  <h4>Batas Cakupan</h4>
  <p>Mempersiapkan intuisi menuju bukti −1 non-residu mod p ≡ 3 (mod 4).</p>

  <h4>Keterkaitan</h4>
  <p>Acuan penting untuk Bab 13 dan 18. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan 18 ke dalam QR_19 (padahal 1 ∈ QR_19 dan 19 ≡ 3 mod 4 sehingga 18 = −1 wajib QNR).</p>

  </details>

  <details>
  <summary><h3>D. Pola jumlah semua residu kuadratik modulo p ≥ 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat menarik bahwa jumlah seluruh residu kuadratik modulo prima p ≥ 5 selalu habis dibagi p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan jumlah kuadrat ∑_{k=1}^{p-1} k^2 = (p−1)p(2p−1)/6</li>
    <li>Karena tiap QR muncul dua kali, 2·S_QR ≡ 0 (mod p)</li>
    <li>Pengecualian tunggal p = 3 (S_QR = 1 ≢ 0 mod 3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan prima p ≥ 5, jumlah seluruh residu kuadratik modulo p memenuhi ∑_{r ∈ QR_p} r ≡ 0 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis 2·∑_{r ∈ QR_p} r ≡ ∑_{x=1}^{p-1} x^2 (mod p).</li>
    <li>Pakai rumus (p−1)p(2p−1)/6.</li>
    <li>Karena gcd(6, p) = 1 untuk p ≥ 5, maka p membagi ruas kanan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: p=5 → 1+4=5≡0; p=7 → 1+2+4=7≡0; p=11 → 1+3+4+5+9=22≡0; p=13 → 1+3+4+9+10+12=39≡0. Latihan: verifikasi jumlah QR_23 habis dibagi 23.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengayaan aljabar cepat untuk audit daftar QR.</p>

  <h4>Keterkaitan</h4>
  <p>Alat periksa otomatis daftar QR di Bab 11 dan 13. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan jumlah QR_3 = 1 habis dibagi 3 (lupa syarat p ≥ 5 agar gcd(6, p) = 1).</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit daftar QR menggunakan tiga invarian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih deteksi satu kesalahan angka pada daftar QR buatan memakai cacah, jumlah, dan simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian 1: |QR_p| = (p−1)/2</li>
    <li>Invarian 2: ∑ QR_p ≡ 0 (mod p) untuk p ≥ 5</li>
    <li>Invarian 3: simetri cermin (p ≡ 1 mod 4) atau anti-simetri (p ≡ 3 mod 4)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu angka yang salah pada daftar QR_p selalu merusak minimal invarian jumlah mod p atau invarian simetri a ↔ p−a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung banyaknya anggota daftar.</li>
    <li>Jumlahkan seluruh anggota lalu cek mod p.</li>
    <li>Uji pasangan (a, p−a) sesuai p mod 4.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim daftar QR_13 = {1, 3, 4, 8, 10, 12}: cacah = 6 (lolos), tetapi jumlah = 38 ≡ 12 ≢ 0 (mod 13) dan 8 berpasangan dengan 5 (tidak ada!). Pengganti 8 adalah 9 (39 ≡ 0 mod 13). Latihan: temukan satu angka keliru pada klaim QR_11 = {1, 2, 4, 5, 9}.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ketelitian sebelum masuk pembuktian Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menegakkan standar verifikasi mandiri. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek cacah |QR_p| = (p−1)/2 tanpa mengecek jumlah mod p.</p>

  </details>

</details>
<details>
<summary><h2>Bab 3: Banyak residu kuadratik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara formal bahwa tepat (p−1)/2 elemen adalah QR dan tepat (p−1)/2 elemen adalah QNR untuk setiap prima ganjil p.</p>

  <details>
  <summary><h3>A. Pembuktian |QR_p| = |QNR_p| = (p−1)/2 via pemetaan 2-ke-1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan pemetaan f(x) = x^2 mod p memetakan setiap nilai QR dari tepat dua input x dan p−x.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika x^2 ≡ y^2 (mod p), maka p | (x−y)(x+y)</li>
    <li>Karena p prima, x ≡ y atau x ≡ −y (mod p)</li>
    <li>Karena p ganjil, x ≢ −x (mod p) untuk semua x ≢ 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p, tepat separuh dari {1, ..., p−1} adalah residu kuadratik dan separuh lainnya adalah non-residu kuadratik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Perhatikan himpunan A = {1, 2, ..., (p−1)/2}.</li>
    <li>Tunjukkan nilai a^2 mod p untuk a ∈ A semuanya saling berbeda.</li>
    <li>Tunjukkan setiap b ∈ {(p+1)/2, ..., p−1} menghasilkan kuadrat yang sama dengan p − b ∈ A.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 19, himpunan A = {1..9} menghasilkan 9 nilai berbeda, sehingga |QR_19| = 9 dan |QNR_19| = 18 − 9 = 9. Latihan: gunakan argumen x^2 ≡ y^2 untuk menunjukkan mengapa bukti gagal pada mod 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prima ganjil p; mod 2 memiliki 1 residu dan 0 non-residu.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema dasar seluruh Rumpun 04. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai implikasi p | (x−y)(x+y) ⇒ x ≡ ±y pada modulus komposit (mis. mod 15: 2^2 ≡ 7^2 mod 15 tetapi 7 ≢ ±2 mod 15!).</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian alternatif memakai akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa QR_p tepat berisi pangkat-pangkat genap dari akar primitif g mod p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>g^0, g^2, ..., g^{p-3} membentuk tepat (p−1)/2 residu</li>
    <li>g^1, g^3, ..., g^{p-2} membentuk tepat (p−1)/2 non-residu</li>
    <li>Hukum perkalian QR × QR = QR, QR × QNR = QNR, QNR × QNR = QR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila g akar primitif mod p, maka paritas eksponen k dalam a ≡ g^k (mod p) langsung membagi rata sistem residu tereduksi menjadi (p−1)/2 elemen genap (QR) dan (p−1)/2 elemen ganjil (QNR).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih akar primitif g mod p.</li>
    <li>Tuliskan setiap elemen sebagai g^k mod p dengan 0 ≤ k ≤ p−2.</li>
    <li>Hitung banyaknya bilangan genap dan ganjil pada {0, ..., p−2}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 11 (g = 2): eksponen genap {0,2,4,6,8} → {1,4,5,9,3} (QR); eksponen ganjil {1,3,5,7,9} → {2,8,10,7,6} (QNR). Latihan: buktikan QNR × QNR = QR dengan menjumlahkan dua eksponen ganjil.</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi langsung dengan Buku 13 Bab 10A.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas hukum tanda perkalian kuadratik di Bab 5–6. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan QNR × QNR = QNR (keliru, karena ganjil + ganjil = genap!).</p>

  </details>

  <details>
  <summary><h3>C. Hukum perkalian kelas QR dan QNR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan tabel perkalian 2×2 antara QR dan QNR yang persis sejajar dengan aturan tanda positif dan negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>QR × QR = QR (setara (+) × (+) = (+))</li>
    <li>QR × QNR = QNR (setara (+) × (−) = (−))</li>
    <li>QNR × QNR = QR (setara (−) × (−) = (+))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam (ℤ/pℤ)*, hasil kali dua elemen sama-jenis (sama-sama QR atau sama-sama QNR) selalu menghasilkan QR, sedangkan dua elemen beda-jenis selalu menghasilkan QNR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi status masing-masing faktor a dan b.</li>
    <li>Gunakan aturan tanda (+) untuk QR dan (−) untuk QNR.</li>
    <li>Tentukan status hasil kali ab mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 13: 2 ∈ QNR dan 5 ∈ QNR, maka 2×5 = 10 ∈ QR! (Cek: 6^2 = 36 ≡ 10 mod 13). Sementara 3 ∈ QR dan 2 ∈ QNR, maka 6 ∈ QNR! Latihan: tentukan status 6×7 mod 11 menggunakan hukum perkalian saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Fondasi sifat multiplikatif simbol Legendre pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat sifat perkalian Bab 5–6. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aturan penjumlahan QR + QR juga selalu menghasilkan QR (bantahan mod 7: 1 + 2 = 3 ∈ QNR!).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan sifat penjumlahan vs. perkalian QR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa QR_p tertutup terhadap perkalian dan invers, tetapi TIDAK tertutup terhadap penjumlahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Invers a^{-1} selalu sejenis dengan a (karena a·a^{-1} = 1 ∈ QR)</li>
    <li>Contoh tandingan penjumlahan pada p = 7 (1 + 2 = 3 ∈ QNR) dan p = 5 (1 + 1 = 2 ∈ QNR)</li>
    <li>Catatan tentang kelipatan kuadrat c^2·a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p dan gcd(c, p) = 1, a dan c^2·a selalu memiliki status kuadratik yang identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan keluar kuadrat sempurna terbesar dari a.</li>
    <li>Sisa bagian bebas-kuadrat menentukan status QR/QNR.</li>
    <li>Jangan menerapkan aturan serupa pada operasi tambah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11: untuk mengetahui status 20, faktorkan 20 = 4·5 = 2^2·5 → sejenis dengan 5! Karena 4^2 ≡ 5 (mod 11), maka 20 ∈ QR_11 (cek: 20 ≡ 9 = 3^2 mod 11). Latihan: gunakan faktorisasi kuadrat untuk menentukan status 18 dan 27 mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat hemat waktu saat mengevaluasi Kriteria Euler dan simbol Legendre.</p>

  <h4>Keterkaitan</h4>
  <p>Trik dasar yang dipakai terus pada Buku 16–18. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1 + 4 = 5 pasti QR mod 7 karena 1 dan 4 keduanya kuadrat sempurna.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat cacah dan sifat perkalian kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penghitungan |QR_p| untuk prima besar serta penentuan status hasil kali tanpa membagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung |QR_p| untuk p = 29, 37, 53, 101</li>
    <li>Tentukan status ab mod 13 dari daftar QR_13</li>
    <li>Cari invers a^{-1} dan statusnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menguasai pemisahan 50/50 dan aturan tanda perkalian, banyak soal status kuadratik selesai secara mental.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan |QR_p| = (p−1)/2.</li>
    <li>Ubah a·b ke faktor-faktor bebas kuadrat.</li>
    <li>Terapkan tabel tanda (+)/(−).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>p = 101 → 50 QR dan 50 QNR. Mod 13: 10 = 2·5 (QNR×QNR = QR); 15 ≡ 2 (QNR); 28 ≡ 2 (QNR); 45 = 9·5 (sejenis 5 → QNR). Latihan: tentukan status 7, 14, 21, dan 28 mod 17 hanya dengan aturan tanda.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan sebelum pasangan akar kuadrat di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuang faktor kuadrat 4 atau 9 sebelum memetakan ke status prima kecil.</p>

  </details>

</details>
<details>
<summary><h2>Bab 4: Pasangan akar kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menemukan dan memverifikasi kedua solusi x ≡ ±r (mod p) dari kongruensi x^2 ≡ a (mod p) saat a sudah diketahui sebagai residu kuadratik.</p>

  <details>
  <summary><h3>A. Keunikan pasangan akar ±r (mod p) untuk a ∈ QR_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap residu kuadratik memiliki tepat dua solusi tak kongruen x_1 dan x_2 dengan x_1 + x_2 = p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika r solusi, maka p − r juga solusi</li>
    <li>Bukti r ≢ p − r (mod p) untuk p ganjil dan r ≢ 0</li>
    <li>Tidak mungkin ada solusi ketiga (Teorema Lagrange derajat 2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kongruensi x^2 ≡ a (mod p) dengan p prima ganjil dan a ∈ QR_p memiliki tepat dua solusi tak kongruen modulo p, yakni r dan p − r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Temukan satu solusi r ∈ {1, ..., (p−1)/2}.</li>
    <li>Hitung pasangan cerminnya r' = p − r.</li>
    <li>Verifikasi keduanya memenuhi x^2 ≡ a (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>x^2 ≡ 3 (mod 13): r = 4 (4^2 = 16 ≡ 3) → pasangan keduanya 13 − 4 = 9 (9^2 = 81 ≡ 3). Jadi solusi lengkap: {4, 9} (mod 13). Latihan: cari kedua solusi x^2 ≡ 5 (mod 19) (hasil: {9, 10}).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prima ganjil; untuk prima pangkat p^k dipakai Lemma Hensel di buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan langsung Bab 3A. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan satu solusi x = 4 dan melupakan pasangan negatifnya x = 9 ≡ −4 (mod 13).</p>

  </details>

  <details>
  <summary><h3>B. Mencari akar kuadrat dengan menambah kelipatan p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Teknik elementer cepat untuk menemukan akar kuadrat mod p kecil dengan membentuk kuadrat sempurna a + k·p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji berurutan a, a + p, a + 2p, a + 3p, ... hingga bertemu kuadrat sempurna</li>
    <li>Contoh a = 10 mod 13: 10+13=23, 10+26=36=6^2 → akar ±6</li>
    <li>Contoh a = 2 mod 17: 2+17=19, 2+34=36=6^2 → akar ±6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a + k·p = r^2 untuk suatu bilangan bulat k ≥ 0, maka x ≡ ±r (mod p) langsung menjadi dua solusi x^2 ≡ a (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar a + k·p untuk k = 0, 1, 2, ....</li>
    <li>Berhenti segera saat bertemu kuadrat sempurna r^2.</li>
    <li>Ambil r dan p − r (reduksi mod p bila perlu).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari akar x^2 ≡ 12 (mod 13): 12+13=25=5^2! Maka x ≡ ±5 → {5, 8} (mod 13). Cari akar x^2 ≡ 10 (mod 13): 10+26=36=6^2 → {6, 7} (mod 13). Latihan: cari dua akar x^2 ≡ 2 (mod 23) dengan menambah kelipatan 23.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat efektif untuk p kecil; untuk prima p ≡ 3 (mod 4) ada rumus eksak di Subbab 4C.</p>

  <h4>Keterkaitan</h4>
  <p>Metode praktis manual yang paling cepat. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah kelipatan p untuk non-residu (seperti a = 2 mod 13) tanpa menguji Kriteria Euler terlebih dulu.</p>

  </details>

  <details>
  <summary><h3>C. Rumus eksplisit akar kuadrat untuk p ≡ 3 (mod 4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rumus satu baris x ≡ ±a^{(p+1)/4} (mod p) apabila p ≡ 3 (mod 4) dan a ∈ QR_p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti ((a^{(p+1)/4})^2 = a^{(p+1)/2} = a · a^{(p-1)/2} ≡ a · 1 = a (mod p))</li>
    <li>Syarat mutlak: pastikan terlebih dahulu a adalah QR!</li>
    <li>Contoh pada p = 11, p = 19, dan p = 23</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p prima berbentuk p ≡ 3 (mod 4) dan a adalah residu kuadratik modulo p, maka dua solusi x^2 ≡ a (mod p) diberikan tepat oleh x ≡ ±a^{(p+1)/4} (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bahwa p ≡ 3 (mod 4) sehingga (p+1)/4 bilangan bulat.</li>
    <li>Pastikan a ∈ QR_p lewat Kriteria Euler a^{(p-1)/2} ≡ 1 (mod p).</li>
    <li>Hitung r = a^{(p+1)/4} mod p dan laporkan {r, p − r}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>x^2 ≡ 5 (mod 19): 19 ≡ 3 (mod 4), (19+1)/4 = 5. Cek 5^9 ≡ 1 (QR!). Maka r = 5^5 mod 19: 5^2=25≡6, 5^4≡36≡17≡−2, 5^5≡−10≡9 (mod 19). Solusi: {9, 10}! Latihan: selesaikan x^2 ≡ 3 (mod 23).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk p ≡ 1 (mod 4); kasus p ≡ 5 (mod 8) dan Tonelli–Shanks disinggung ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu rumus terindah di Buku 15. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung a^{(p+1)/4} mod p tanpa mengecek apakah a ∈ QR_p — bila a QNR, hasilnya malah akar dari −a!</p>

  </details>

  <details>
  <summary><h3>D. Menghitung akar menggunakan indeks (bila tabel tersedia)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kembali metode Buku 13 Bab 8B untuk kasus p ≡ 1 (mod 4) seperti p = 13 atau p = 17.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ≡ g^{2k} (mod p), maka dua akarnya adalah ±g^k (mod p)</li>
    <li>Contoh pada p = 17 (g = 3) untuk a = 2 (ind_3(2) = 14 → akar 3^7 = 11 dan 6)</li>
    <li>Perbandingan terhadap rumus p ≡ 3 (mod 4)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima p yang memiliki tabel indeks basis akar primitif g, akar kuadrat a ∈ QR_p adalah g^{k/2} dan g^{k/2 + (p-1)/2} mod p (dengan k = ind_g(a) genap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari k = ind_g(a) (wajib genap).</li>
    <li>Hitung r = g^{k/2} mod p.</li>
    <li>Ambil pasangan keduanya p − r.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 17 (g = 3): x^2 ≡ 2 (mod 17). Dari tabel Buku 13, ind_3(2) = 14 → r = 3^7 ≡ 11 (mod 17). Cek: 11^2 = 121 ≡ 2! Pasangan lainnya 17 − 11 = 6. Latihan: cari dua akar x^2 ≡ 13 (mod 17) (ind_3(13) = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus bila tabel indeks sudah diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis langsung dengan Buku 13 Bab 18. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi indeks dengan 2 lalu malah menghitung g^k mod p.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mencari pasangan akar kuadrat pada prima campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode tercepat (tambah kelipatan p, rumus (p+1)/4, atau indeks) untuk lima soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal mod 11, 13, 17, 19, dan 23</li>
    <li>Kewajiban menulis kedua solusi {r, p−r}</li>
    <li>Verifikasi langsung r^2 mod p = a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh solusi x^2 ≡ a (mod p) yang ditemukan wajib diverifikasi dengan pengkuadratan balik modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi p mod 4.</li>
    <li>Pilih metode tercepat.</li>
    <li>Tulis {r, p − r} dan uji r^2 ≡ a (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: x^2 ≡ 4 (mod 11) → {2, 9}; x^2 ≡ 12 (mod 13) → {5, 8}; x^2 ≡ 16 (mod 17) → {4, 13}; x^2 ≡ 11 (mod 19) → {7, 12}; x^2 ≡ 18 (mod 23) → {8, 15}. Latihan: selesaikan x^2 ≡ 9 (mod 23) dan x^2 ≡ 7 (mod 19).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung menuju pembuktian Kriteria Euler. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil akhir ke rentang {1, ..., p−1} (mis. menulis −6 alih-alih 11 mod 17).</p>

  </details>

</details>
<details>
<summary><h2>Bab 5: Kriteria Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pembuktian lengkap Kriteria Euler: a^{(p-1)/2} ≡ +1 (mod p) bila QR dan ≡ −1 (mod p) bila QNR, untuk setiap prima ganjil p dan gcd(a, p) = 1.</p>

  <details>
  <summary><h3>A. Pernyataan formal Kriteria Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan Kriteria Euler secara presisi beserta syarat keberlakuan domainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat p prima ganjil dan p ∤ a</li>
    <li>Nilai tunggal +1 atau −1 modulo p</li>
    <li>Pembedaan antara kasus p | a (hasil 0) dan p ∤ a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan p bilangan prima ganjil dan a ∈ ℤ dengan gcd(a, p) = 1. Maka a adalah residu kuadratik mod p jika dan hanya jika a^{(p-1)/2} ≡ 1 (mod p), dan non-residu kuadratik jika dan hanya jika a^{(p-1)/2} ≡ −1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan p prima ganjil.</li>
    <li>Reduksi a mod p; jika a ≡ 0, berhenti (hasil 0).</li>
    <li>Evaluasi a^{(p-1)/2} mod p memakai kuadrat berulang.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji p = 13 ((p−1)/2 = 6): 3^6 = 729 ≡ 1 (mod 13) → 3 ∈ QR; 2^6 = 64 ≡ 12 ≡ −1 (mod 13) → 2 ∈ QNR. Latihan: gunakan Kriteria Euler untuk menguji a = 5 dan a = 7 mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema pusat Buku 15; penulisan simbol (a/p) diperkenalkan formal pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema utama subbab 9.1 Burton &amp; Rosen. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Kriteria Euler pada p = 2 atau pada bilangan komposit seperti m = 9 atau m = 15.</p>

  </details>

  <details>
  <summary><h3>B. Bukti arah maju (QR ⇒ a^{(p-1)/2} ≡ 1 mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan menggunakan Teorema Kecil Fermat bahwa setiap kuadrat pasti memenuhi a^{(p-1)/2} ≡ 1 (mod p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusikan a ≡ x^2 (mod p)</li>
    <li>Pangkatkan: a^{(p-1)/2} ≡ (x^2)^{(p-1)/2} = x^{p-1} ≡ 1 (mod p)</li>
    <li>Keberlakuan syarat gcd(x, p) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a ≡ x^2 (mod p) dengan p ∤ a, maka p ∤ x sehingga menurut Teorema Kecil Fermat a^{(p-1)/2} ≡ x^{p-1} ≡ 1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Asumsikan ada x sehingga x^2 ≡ a (mod p).</li>
    <li>Karena a ≢ 0, pasti x ≢ 0 (mod p).</li>
    <li>Terapkan Teorema Fermat x^{p-1} ≡ 1 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 4^2 ≡ 3 (mod 13), maka 3^6 ≡ (4^2)^6 = 4^{12} ≡ 1 (mod 13) tanpa perlu menghitung 729! Latihan: tulis bukti dua baris bahwa 16^8 ≡ 1 (mod 17).</p>

  <h4>Batas Cakupan</h4>
  <p>Arah maju hanya tiga baris aljabar dari Fermat.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: Teorema Kecil Fermat (Buku 10). Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan syarat p ∤ a sehingga salah mengklaim 0^{(p-1)/2} ≡ 1 (mod p).</p>

  </details>

  <details>
  <summary><h3>C. Bukti arah balik (QNR ⇒ a^{(p-1)/2} ≡ −1 mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bukti klasik dengan memasangkan elemen {1, ..., p−1} lewat x·y ≡ a (mod p) dan Teorema Wilson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk QNR a, tidak ada x yang berpasangan dengan dirinya sendiri (x^2 ≢ a)</li>
    <li>Terbentuk tepat (p−1)/2 pasang (x, y) dengan x·y ≡ a (mod p)</li>
    <li>Hasil kali seluruhnya: (p−1)! ≡ a^{(p-1)/2}, lalu pakai Wilson (p−1)! ≡ −1 (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a ∈ QNR_p, himpunan {1, ..., p−1} terpartisi habis menjadi (p−1)/2 pasang berbeda (x, a·x^{-1}) sehingga a^{(p-1)/2} ≡ (p−1)! ≡ −1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk pasangan (x, y) dengan xy ≡ a (mod p).</li>
    <li>Buktikan x ≠ y karena a bukan QR.</li>
    <li>Kalikan seluruh pasangan dan terapkan Teorema Wilson.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 7, QNR a = 3: pasangan (x, y) dengan xy ≡ 3 (mod 7) adalah (1, 3), (2, 5), dan (4, 6). Hasil kali = 6! ≡ 3^3 ≡ −1 (mod 7)! Latihan: susun 5 pasangan xy ≡ 2 (mod 11) untuk memverifikasi 2^5 ≡ −1 (mod 11).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti sangat elegan menggunakan Teorema Wilson dari Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Teorema Wilson dan residu kuadratik. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memasangkan dengan x·y ≡ a pada QR (terdapat dua elemen mandiri ±r sehingga hasil kali pasangan tetap menghasilkan −1, bukan a^{(p-1)/2}).</p>

  </details>

  <details>
  <summary><h3>D. Bukti alternatif dari akar primitif dan polinomial Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan sudut pandang kedua yang lebih singkat memakai derajat polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua (p−1)/2 elemen QR adalah akar dari y^{(p-1)/2} − 1 ≡ 0 (mod p)</li>
    <li>Menurut Lagrange, paling banyak ada (p−1)/2 akar</li>
    <li>Maka tidak ada QNR yang bisa bernilai +1, sehingga wajib −1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena x^{(p-1)/2} ≡ ±1 (mod p) selalu benar dari Fermat dan seluruh (p−1)/2 residu sudah menghabiskan jatah akar +1, maka seluruh QNR wajib bernilai −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan x^{p-1} − 1 = (x^{(p-1)/2} − 1)(x^{(p-1)/2} + 1) ≡ 0 (mod p).</li>
    <li>Hitung banyak akar faktor pertama ≥ |QR_p| = (p−1)/2.</li>
    <li>Berdasarkan batas Lagrange, tidak ada akar lain di faktor pertama.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 11, x^{10} − 1 = (x^5 − 1)(x^5 + 1). Faktor (x^5 − 1) tepat memiliki 5 akar = QR_11 = {1, 3, 4, 5, 9}; otomatis sisa 5 elemen {2, 6, 7, 8, 10} menjadi akar (x^5 + 1) ≡ 0! Latihan: terapkan argumen sama pada p = 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Dua bukti saling menguatkan (Wilson vs. Lagrange).</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan dengan Teorema Lagrange di Buku 13 Bab 5C. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan y^{(p-1)/2} − 1 ≡ 0 bisa memiliki lebih dari (p−1)/2 akar mod p.</p>

  </details>

  <details>
  <summary><h3>E. Latihan verifikasi Kriteria Euler untuk p = 11 dan 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih evaluasi eksponen (p−1)/2 dan pencocokan tanda +1/−1 terhadap daftar QR Bab 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi 2^5, 3^5, 5^5, 6^5 mod 11</li>
    <li>Evaluasi 2^6, 3^6, 4^6, 5^6 mod 13</li>
    <li>Konfirmasi nol pertentangan terhadap Bab 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Euler mengubah masalah eksistensi akar kuadrat menjadi satu perhitungan eksponensiasi modular sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi a mod p.</li>
    <li>Hitung a^{(p-1)/2} mod p memakai kuadrat berulang.</li>
    <li>Tafsirkan +1 sebagai QR dan p−1 ≡ −1 sebagai QNR.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11: 3^5 = 243 ≡ 1 (QR), 6^5 ≡ (−5)^5 ≡ −1 (QNR). Mod 13: 4^6 = 16^3 ≡ 3^3 = 27 ≡ 1 (QR), 5^6 = 25^3 ≡ (−1)^3 = −1 (QNR). Latihan: uji a = 7 dan a = 10 mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar sebelum penerapan kuadrat berulang di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 6 dan Bab 14. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis p−1 sebagai 'bukan +1 maupun −1' karena lupa p−1 ≡ −1 (mod p).</p>

  </details>

</details>
<details>
<summary><h2>Bab 6: Menerapkan kriteria Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penerapan praktis Kriteria Euler pada prima sedang (p = 17, 19, 23, 29, 31, 37) menggunakan kuadrat berulang dan pemfaktoran.</p>

  <details>
  <summary><h3>A. Evaluasi cepat memakai kuadrat berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung a^{(p-1)/2} mod p secara ringkas tanpa meluapnya nilai antara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah biner untuk eksponen 8, 9, 11, 14, 15, 18</li>
    <li>Penggunaan tanda negatif −k alih-alih p − k</li>
    <li>Reduksi mod p di setiap perkalian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadrat berulang menjadikan Kriteria Euler hanya memerlukan sekitar 2·log_2(p) perkalian modular kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah e = (p−1)/2 ke penjumlahan pangkat dua.</li>
    <li>Hitung a^{2^j} mod p berurutan.</li>
    <li>Kalikan suku yang aktif sambil mereduksi mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji a = 3 mod 29 (e = 14 = 8+4+2): 3^2=9, 3^4=81≡23≡−6, 3^8≡36≡7. Maka 3^{14} ≡ 7·(−6)·9 = −378 ≡ −1 (mod 29) → 3 ∈ QNR_29! Latihan: uji a = 5 mod 29 (e = 14).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode manual optimal; komputasi prima raksasa nanti memakai Hukum Resiprokusi di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali kuadrat berulang dari Buku 06. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pangkat 3^{14} = 4.782.969 secara penuh terlebih dulu lalu membagi 29 di akhir.</p>

  </details>

  <details>
  <summary><h3>B. Memecah bilangan komposit a menggunakan sifat multiplikatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa status Euler dari a·b sama dengan hasil kali status Euler a dan b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(ab)^{(p-1)/2} ≡ a^{(p-1)/2} · b^{(p-1)/2} (mod p)</li>
    <li>Membuang faktor kuadrat sempurna dari a sebelum menguji</li>
    <li>Contoh memecah 12 = 4·3 dan 18 = 9·2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p dan bilangan bulat a, b yang tak habis dibagi p, sifat multiplikatif memungkinkan kita hanya menguji faktor prima berbeda berpangkat ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan a ke bentuk prima.</li>
    <li>Buang seluruh faktor prima berpangkat genap.</li>
    <li>Uji Kriteria Euler pada masing-masing prima sisa lalu kalikan tandanya (+1/−1).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji a = 24 mod 31: 24 = 2^3·3 = 4·(2·3) → cukup uji 2 dan 3! Mod 31 (e = 15): 2^5 = 32 ≡ 1 → 2^{15} ≡ 1 (+1). Untuk 3: 3^3=27≡−4 → 3^6≡16 → 3^{12}≡256≡8 → 3^{15} ≡ 8·(−4) = −32 ≡ −1. Maka 24 memberi (+1)(−1) = −1 (QNR)! Latihan: uji a = 15 mod 23 dengan memecah 3 dan 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat berguna menjelang notasi simbol Legendre di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan menuju sifat multiplikatif simbol Legendre. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 24 ≡ −7 mod 31 tidak boleh dipecah lagi, padahal baik faktorisasi 24 maupun −7 sama-sama valid.</p>

  </details>

  <details>
  <summary><h3>C. Menguji bilangan negatif dengan mengganti −1 terlebih dulu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan nilai (−1)^{(p-1)/2} yang hanya bergantung pada p mod 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus (−a)^{(p-1)/2} ≡ (−1)^{(p-1)/2} · a^{(p-1)/2} (mod p)</li>
    <li>Contoh p = 19 (p ≡ 3 mod 4): status −a berlawanan dengan a</li>
    <li>Contoh p = 29 (p ≡ 1 mod 4): status −a sama dengan a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menguji bilangan dekat p seperti a = 26 mod 29, ubah ke 26 ≡ −3 (mod 29) lalu gunakan tanda (−1)^{(p-1)/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ganti a dengan −(p − a) bila a > p/2.</li>
    <li>Tentukan tanda (−1)^{(p-1)/2} dari p mod 4.</li>
    <li>Kalikan dengan status Euler (p − a).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji a = 27 mod 29: 27 ≡ −2. Karena 29 ≡ 1 (mod 4), status −2 = status 2. Uji 2^{14}: 2^5=32≡3, 2^{10}≡9, 2^4=16 → 2^{14} ≡ 9·16 = 144 ≡ −1 → 27 ∈ QNR_29! Latihan: uji a = 17 mod 19 lewat −2.</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan langsung untuk Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi angka besar ke basis sangat kecil. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor (−1)^{(p-1)/2} saat mengganti 17 mod 19 dengan 2.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan nilai simbol (−1, +1) untuk a = 3, 5, dan 6 mod 31</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kombinasi pemecahan faktor dan tanda negatif pada prima sedang p = 31.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 2 (sudah +1 karena 2^5 ≡ 1)</li>
    <li>Uji 3 (hasil −1)</li>
    <li>Uji 5 dan turunkan 6 = 2·3, 10 = 2·5, 15 = 3·5 tanpa menguji ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Begitu status beberapa prima kecil mod p diketahui, status puluhan bilangan komposit langsung diperoleh secara cuma-cuma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji Euler hanya untuk prima kecil 2, 3, 5.</li>
    <li>Kalikan hasilnya untuk memperoleh status 6, 10, 12, 15, 20, 24, 30.</li>
    <li>Verifikasi satu contoh komposit secara langsung.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 31 (p ≡ 3 mod 4): s(2) = +1, s(3) = −1, s(5) = +1 (cek: 5^3=125≡1 → 5^{15}≡1!). Langsung diperoleh: s(6) = −1, s(10) = +1, s(15) = −1, s(30) = s(−1) = −1! Latihan: turunkan status 25, 26 (= −5), 27 (= 9·3), dan 28 (= 4·7) mod 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi luar biasa dari sifat multiplikatif.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar kuat menuju komputasi simbol Legendre Buku 16. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung 30^{15} mod 31 secara manual padahal 30 ≡ −1 (mod 31).</p>

  </details>

  <details>
  <summary><h3>E. Latihan penerapan Kriteria Euler pada p = 23 dan p = 37</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih evaluasi tanda untuk 6 kasus uji pada dua prima berbeda kelas mod 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p = 23 (23 ≡ 3 mod 4, e = 11)</li>
    <li>p = 37 (37 ≡ 1 mod 4, e = 18)</li>
    <li>Verifikasi satu kasus dengan mencari akar kuadrat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Euler bekerja identik pada kedua kelas mod 4, dengan perbedaan hanya pada tanda −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung e = (p−1)/2.</li>
    <li>Evaluasi basis kecil dengan kuadrat berulang.</li>
    <li>Tafsirkan hasil akhir +1 (QR) atau −1 (QNR).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: mod 23 → 2 (+1), 3 (+1), 5 (−1), 7 (−1). Mod 37 → 2 (−1), 3 (+1), 7 (+1). Latihan: gunakan fakta 23 ≡ 3 (mod 4) untuk langsung mencari akar x^2 ≡ 3 (mod 23) memakai rumus Bab 4C.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan masuk ke dua suplemen khusus (Bab 7–8). Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung (−1)^3 mod 23 atau lupa mereduksi 2^{11} = 2.048 ≡ 1 (mod 23).</p>

  </details>

</details>
<details>
<summary><h2>Bab 7: Kriteria Euler untuk minus satu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan Suplemen Pertama Hukum Resiprokusi Kuadratik: −1 adalah residu kuadratik mod prima ganjil p jika dan hanya jika p ≡ 1 (mod 4).</p>

  <details>
  <summary><h3>A. Pembuktian lengkap (−1)^{(p-1)/2} dari Kriteria Euler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan langsung kriteria −1 dari substitusi a = −1 ke dalam Kriteria Euler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus p = 4k + 1: (p−1)/2 = 2k (genap) → (−1)^{2k} = +1</li>
    <li>Kasus p = 4k + 3: (p−1)/2 = 2k + 1 (ganjil) → (−1)^{2k+1} = −1</li>
    <li>Ketiadaan kasus lain untuk prima ganjil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan prima ganjil p, kongruensi x^2 ≡ −1 (mod p) memiliki solusi jika dan hanya jika p ≡ 1 (mod 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Substitusikan a = −1 ke Kriteria Euler: (−1)^{(p-1)/2} mod p.</li>
    <li>Bagi menjadi p = 4k + 1 dan p = 4k + 3.</li>
    <li>Simpulkan QR untuk p ≡ 1 (mod 4) dan QNR untuk p ≡ 3 (mod 4).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>p = 5, 13, 17, 29, 37, 41 (semua ≡ 1 mod 4) punya solusi x^2 ≡ −1; contoh 2^2=4≡−1 (5), 5^2=25≡−1 (13), 4^2=16≡−1 (17). Sedangkan p = 3, 7, 11, 19, 23, 31 tidak punya. Latihan: uji p = 61, 67, 73, 79.</p>

  <h4>Batas Cakupan</h4>
  <p>Suplemen Pertama klasik; untuk p = 2, 1^2 ≡ −1 (mod 2) juga punya solusi trivial.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema kunci untuk jumlah dua kuadrat di Rumpun 05. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p = 21 ≡ 1 (mod 4) menjamin x^2 ≡ −1 (mod 21) punya solusi (21 bukan prima; gagal di faktor 3 dan 7!).</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi eksplisit solusi x ≡ ((p−1)/2)! (mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk p ≡ 1 (mod 4), faktorial separuh ((p−1)/2)! secara mengejutkan merupakan akar kuadrat dari −1 mod p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangkan k dan p − k ≡ −k di dalam Teorema Wilson (p−1)! ≡ −1</li>
    <li>Diperoleh (−1)^{(p-1)/2} · (((p−1)/2)!)^2 ≡ −1 (mod p)</li>
    <li>Saat p ≡ 1 (mod 4), tanda depan +1 sehingga (((p−1)/2)!)^2 ≡ −1 (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila prima p ≡ 1 (mod 4), maka x = ((p−1)/2)! mod p selalu merupakan salah satu dari dua solusi x^2 ≡ −1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung m = (p−1)/2.</li>
    <li>Hitung r = m! mod p sambil mereduksi di tiap perkalian.</li>
    <li>Ambil {r, p − r} sebagai dua solusi lengkap.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 13 (m = 6): 6! = 720 = 13×55 + 5 ≡ 5 (mod 13). Cek: 5^2 = 25 ≡ −1 (mod 13)! Untuk p = 17 (m = 8): 8! = 40.320 ≡ 13 ≡ −4 (mod 17). Cek: 4^2 = 16 ≡ −1 (mod 17)! Latihan: hitung 2! mod 5 dan 6! mod 13 ulang untuk verifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi elegan untuk prima kecil; tidak efisien untuk prima sangat besar.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi luar biasa dari Teorema Wilson (Buku 12). Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan m! mod p pada p = 11 ≡ 3 (mod 4) lalu bingung mengapa (5!)^2 = 120^2 ≡ 1 (bukan −1!).</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi: tak berhingga banyaknya prima berbentuk 4k + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan bukti klasik Euclid-like memakai bilangan N = (2·p_1···p_r)^2 + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap pembagi prima ganjil q dari N memenuhi (2P)^2 ≡ −1 (mod q)</li>
    <li>Oleh Suplemen Pertama, q wajib memenuhi q ≡ 1 (mod 4)</li>
    <li>Karena N ≡ 1 (mod p_i), q berbeda dari semua p_1, ..., p_r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari kriteria −1, setiap pembagi prima dari bilangan berbentuk n^2 + 1 (untuk n genap) pasti berbentuk 4k + 1, membuktikan prima 4k + 1 tak berhingga banyaknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan hanya ada berhingga prima 4k + 1: p_1, ..., p_r.</li>
    <li>Bentuk N = (2·p_1···p_r)^2 + 1 (ganjil, > 1).</li>
    <li>Ambil sembarang prima q | N; tunjukkan q ≡ 1 (mod 4) dan q baru.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mulai dari p_1 = 5: N = (2·5)^2 + 1 = 101 (prima, 101 ≡ 1 mod 4!). Lanjut p_1=5, p_2=101: N = 1010^2 + 1 → selalu memunculkan faktor prima 4k + 1 baru. Latihan: faktorkan 6^2 + 1 = 37 dan 14^2 + 1 = 197 untuk memverifikasi semua faktor prima ≡ 1 (mod 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti infinitas prima 4k + 1; kasus umum a·k + b (Teorema Dirichlet) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi klasik paling terkenal dari Suplemen Pertama. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira N = (2P)^2 + 1 harus selalu bilangan prima sendiri (bisa komposit, mis. 8^2 + 1 = 65 = 5×13, tetapi semua faktor primanya ≡ 1 mod 4!).</p>

  </details>

  <details>
  <summary><h3>D. Simetri pasangan (a, p − a) pada seluruh prima ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan tuntas pola cermin dan anti-simetri yang diamati sejak Bab 2B–2C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Status(p − a) = status(−1) × status(a)</li>
    <li>p ≡ 1 (mod 4): −1 QR → pasangan (a, p−a) selalu sejenis</li>
    <li>p ≡ 3 (mod 4): −1 QNR → pasangan (a, p−a) selalu berlawanan jenis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi −1 menjelaskan secara menyeluruh perilaku cermin himpunan QR_p di sekitar p/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan p mod 4.</li>
    <li>Jika p ≡ 1 (mod 4), a dan p−a selalu keduanya QR atau keduanya QNR.</li>
    <li>Jika p ≡ 3 (mod 4), tepat salah satu dari {a, p−a} adalah QR.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 29 (≡ 1 mod 4): karena 4 ∈ QR_29, otomatis 25 ∈ QR_29 dan karena 2 ∈ QNR_29, otomatis 27 ∈ QNR_29. Pada p = 23 (≡ 3 mod 4): karena 2 ∈ QR_23, otomatis 21 ∈ QNR_23. Latihan: gunakan simetri untuk menyimpulkan status 18 mod 19 dan 15 mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan final untuk pola simetri di Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 11 dan 18. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar aturan cermin antara prima 4k + 1 dan 4k + 3.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat seputar kriteria −1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji penguasaan Suplemen Pertama pada klasifikasi prima, akar faktorial, dan pembagi n^2 + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji eksistensi solusi x^2 ≡ −1 (mod p) untuk 6 prima</li>
    <li>Tentukan semua faktor prima n^2 + 1 yang mungkin</li>
    <li>Hitung ((p−1)/2)! mod p untuk p = 17</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria −1 adalah aturan saring pertama yang paling sering dipakai di seluruh teori bilangan lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cek syarat prima ganjil.</li>
    <li>Evaluasi p mod 4.</li>
    <li>Terapkan konstruksi atau kesimpulan yang sesuai.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: x^2 + 1 ≡ 0 (mod 41) punya solusi (41 ≡ 1 mod 4; cek 9^2 = 81 ≡ −1!). x^2 + 1 ≡ 0 (mod 43) tidak punya (43 ≡ 3 mod 4). Latihan: temukan dua solusi x^2 ≡ −1 (mod 29) (hasil: {12, 17}).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan memasuki Suplemen Kedua (Bab 8). Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 3^2 + 1 = 10 membantah teorema karena 2 | 10 (padahal teorema untuk pembagi prima ganjil, dan 5 ≡ 1 mod 4!).</p>

  </details>

</details>
<details>
<summary><h2>Bab 8: Kriteria Euler untuk dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan Suplemen Kedua Hukum Resiprokusi Kuadratik melalui Lemma Gauss: 2 adalah residu kuadratik mod prima ganjil p jika dan hanya jika p ≡ ±1 (mod 8).</p>

  <details>
  <summary><h3>A. Pengantar intuitif Lemma Gauss</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan cara menghitung banyak nilai negatif dari kelipatan {a, 2a, ..., ((p−1)/2)a} modulo p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan sisa minimal {1, ..., (p−1)/2} setelah tiap kelipatan direduksi ke (−p/2, p/2)</li>
    <li>Banyaknya sisa negatif disebut n</li>
    <li>Teorema Lemma Gauss: status Euler(a) = (−1)^n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lemma Gauss menyatakan bahwa untuk prima ganjil p dan p ∤ a, jika n adalah banyaknya elemen dalam {a, 2a, ..., ((p−1)/2)a} yang residu terkecil mutlaknya negatif modulo p, maka a^{(p-1)/2} ≡ (−1)^n (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung m = (p−1)/2.</li>
    <li>Bentuk daftar a, 2a, ..., m·a dan reduksi ke (−p/2, p/2).</li>
    <li>Hitung jumlah nilai negatif n lalu evaluasi (−1)^n.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji a = 2, p = 7 (m = 3): kelipatan {2, 4, 6} → residu (−3..3) adalah {2, −3, −1}. Ada n = 2 nilai negatif → (−1)^2 = +1 (2 ∈ QR_7!). Latihan: terapkan Lemma Gauss untuk a = 2, p = 11 (m = 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan Lemma Gauss secukupnya untuk membuktikan Suplemen Kedua; aplikasi penuh Lemma Gauss berada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bukti kriteria 2. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membatasi kelipatan hanya sampai m = (p−1)/2 dan menghitung sampai p−1.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian kriteria 2: p ≡ ±1 (mod 8)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai n secara eksak pada Lemma Gauss untuk a = 2 dengan membandingkan 2k terhadap p/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelipatan 2k berada di (0, p/2) jika k ≤ ⌊p/4⌋</li>
    <li>Sisa yang masuk (p/2, p) berjumlah n = (p−1)/2 − ⌊p/4⌋</li>
    <li>Evaluasi paritas n untuk empat kasus p ≡ 1, 3, 5, 7 (mod 8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p, bilangan 2 adalah residu kuadratik modulo p jika dan hanya jika p ≡ 1 atau 7 (mod 8) (setara p ≡ ±1 mod 8), dan non-residu jika dan hanya jika p ≡ 3 atau 5 (mod 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan sisa p dibagi 8.</li>
    <li>Jika p ≡ 1 atau 7 (mod 8), 2 ∈ QR_p.</li>
    <li>Jika p ≡ 3 atau 5 (mod 8), 2 ∈ QNR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>p = 8k+1 → n=4k−2k=2k (genap, QR); p = 8k+3 → n=4k+1−2k=2k+1 (ganjil, QNR); p = 8k+5 → n=4k+2−(2k+1)=2k+1 (ganjil, QNR); p = 8k+7 → n=4k+3−(2k+1)=2k+2 (genap, QR)! Latihan: uji status 2 mod 31, 37, 41, 43, dan 47.</p>

  <h4>Batas Cakupan</h4>
  <p>Suplemen Kedua lengkap; rumus alternatif (−1)^{(p^2-1)/8} diperkenalkan pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu hasil utama Rumpun 04. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p ≡ 1 (mod 4) sudah menjamin 2 QR (gagal di p = 5, 13, 29, 37 yang semuanya ≡ 5 mod 8!).</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan kriteria −1 dan 2 untuk status −2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan aturan status −2 modulo p langsung dari perkalian status(−1) × status(2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p ≡ 1 (mod 8): (+1)(+1) = +1</li>
    <li>p ≡ 3 (mod 8): (−1)(−1) = +1</li>
    <li>p ≡ 5 (mod 8): (+1)(−1) = −1; p ≡ 7 (mod 8): (−1)(+1) = −1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p, kongruensi x^2 ≡ −2 (mod p) memiliki solusi jika dan hanya jika p ≡ 1 atau 3 (mod 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung p mod 8.</li>
    <li>Gabungkan tabel tanda untuk −1 dan 2.</li>
    <li>Simpulkan QR hanya bila p ≡ 1 atau 3 (mod 8).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 11 (≡ 3 mod 8) → 3^2 = 9 ≡ −2 (QR!); p = 17 (≡ 1 mod 8) → 7^2 = 49 ≡ −2 (QR!); p = 13 (≡ 5 mod 8) → tidak ada solusi. Latihan: uji x^2 ≡ −2 (mod p) untuk p = 19, 23, 41, dan 43.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsekuensi langsung Suplemen Pertama dan Kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan bagus menuju sifat multiplikatif simbol Legendre di Buku 16. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis −2 QR hanya saat p ≡ ±1 (mod 8) karena lupa mengalikan tanda dari −1.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi pada pembagi prima bilangan Mersenne 2^q − 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa setiap pembagi prima p dari bilangan Mersenne M_q = 2^q − 1 (q prima ganjil) memenuhi p ≡ ±1 (mod 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>2^q ≡ 1 (mod p) ⇒ 2^{q+1} ≡ 2 (mod p)</li>
    <li>Karena q ganjil, q+1 genap sehingga 2 = (2^{(q+1)/2})^2 mod p</li>
    <li>Maka 2 ∈ QR_p ⇒ p ≡ ±1 (mod 8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pembagi prima p dari bilangan Mersenne M_q = 2^q − 1 (q prima ganjil) otomatis menjadikan 2 sebagai residu kuadratik sehingga p ≡ ±1 (mod 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Dari 2^q ≡ 1 (mod p), kalikan kedua ruas dengan 2.</li>
    <li>Tulis ruas kiri sebagai kuadrat sempurna (2^{(q+1)/2})^2.</li>
    <li>Terapkan Suplemen Kedua untuk menyimpulkan p ≡ ±1 (mod 8).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>M_{11} = 2.047 = 23 × 89: cek 23 ≡ 7 ≡ −1 (mod 8) dan 89 ≡ 1 (mod 8)! Keduanya tepat ≡ ±1 (mod 8)! Latihan: periksa faktor prima M_{23} = 47 × 178.481 terhadap mod 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi klasik elegan; uji Lucas–Lehmer penuh berada di Rumpun 01.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan sifat ordo Buku 13 dan Suplemen Kedua Buku 15. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat q harus ganjil (pada M_2 = 3, q genap dan 3 ≢ ±1 mod 8).</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat kriteria 2 dan −2 modulo prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih evaluasi instan status 2, −1, dan −2 untuk sepuluh prima berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prima p ∈ {11, 13, 17, 19, 23, 29, 31, 37, 41, 43}</li>
    <li>Pengisian tabel 3 kolom (−1, 2, −2) memakai p mod 8</li>
    <li>Verifikasi dua entri memakai akar langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cukup melihat sisa p dibagi 8 untuk mengisi ketiga kolom status (−1, 2, −2) secara seketika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan r = p mod 8 ∈ {1, 3, 5, 7}.</li>
    <li>Baca baris aturan untuk −1, 2, dan hasil kalinya −2.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek p = 41 (≡ 1 mod 8): (−1: +, 2: +, −2: +); p = 43 (≡ 3 mod 8): (−1: −, 2: −, −2: +). Verifikasi 41: 9^2≡−1, 17^2=289≡2, 11^2=121≡−2. Latihan: isi baris p = 53, 59, 61, 67, dan 71.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan penutup blok Suplemen 1 &amp; 2.</p>

  <h4>Keterkaitan</h4>
  <p>Modal utama sebelum Hukum Resiprokusi di Buku 17. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi 43 mod 8 menjadi 5 (padahal 43 = 5×8 + 3).</p>

  </details>

</details>
<details>
<summary><h2>Bab 9: Eksponen kuadratik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah hubungan eksponen (p−1)/2 dengan struktur ordo perkalian serta pola nilai pangkat antara pada residu dan non-residu.</p>

  <details>
  <summary><h3>A. Pola nilai a^{(p-1)/2} sebagai peta tanda periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterhubungan eksponen kuadratik e = (p−1)/2 dengan rumus ord_p(a) | e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>a ∈ QR_p ⇔ ord_p(a) | (p−1)/2</li>
    <li>a ∈ QNR_p ⇔ (p−1)/ord_p(a) ganjil</li>
    <li>Mengapa setiap bilangan berordo ganjil pasti QR</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima ganjil p dan elemen a berordo d = ord_p(a), a adalah residu kuadratik jika dan hanya jika d membagi (p−1)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung d = ord_p(a).</li>
    <li>Periksa apakah d membagi (p−1)/2.</li>
    <li>Jika ya, a ∈ QR_p; jika tidak, a ∈ QNR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 13 (e = 6): elemen berordo 3 (3 dan 9) membagi 6 → keduanya QR! Elemen berordo 4 (5 dan 8) tidak membagi 6 → keduanya QNR! Latihan: gunakan aturan ini untuk memeriksa elemen berordo 5 dan 10 pada mod 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyambung kembali teori ordo Buku 13 Bab 10D.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi mendalam antara ordo dan Kriteria Euler. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira elemen berordo genap pasti QNR (pada mod 13, ord(12) = 2 membagi 6 dan 12 ∈ QR!).</p>

  </details>

  <details>
  <summary><h3>B. Kasus khusus prima Fermat p = 2^m + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pada prima Fermat (3, 5, 17, 257), setiap QNR secara otomatis adalah akar primitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena p−1 = 2^m, setiap pembagi sejati membagi (p−1)/2 = 2^{m-1}</li>
    <li>Hanya elemen berordo 2^m yang tidak membagi 2^{m-1}</li>
    <li>Artinya: a ∈ QNR_p ⇔ ord_p(a) = p−1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap prima Fermat p = 2^m + 1, himpunan non-residu kuadratik QNR_p tepat sama dengan himpunan seluruh akar primitif modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah p = 2^m + 1 (prima Fermat).</li>
    <li>Evaluasi a^{(p-1)/2} mod p.</li>
    <li>Jika hasilnya ≡ −1, langsung simpulkan a akar primitif mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 17, cukup hitung 3^8 ≡ −1 (mod 17) untuk memastikan 3 akar primitif mod 17; juga 5^8 ≡ −1 dan 6^8 ≡ −1. Latihan: tunjukkan bahwa 3 adalah akar primitif mod 257 (prinsip sama).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prima Fermat; gagal pada prima biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Meneguhkan kembali temuan Buku 13 Bab 10E. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap QNR mod 13 adalah akar primitif (bantahan: 5 dan 8 QNR tetapi berordo 4 < 12).</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan pangkat (p−1)/4 pada prima p ≡ 1 (mod 4)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan bahwa untuk a ∈ QR_p pada p ≡ 1 (mod 4), nilai a^{(p-1)/4} mod p membagi QR menjadi dua bagian lagi (residu pangkat-4 vs. bukan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ∈ QR_p, maka (a^{(p-1)/4})^2 ≡ 1 ⇒ a^{(p-1)/4} ≡ ±1 (mod p)</li>
    <li>Jika ≡ +1, maka a merupakan residu pangkat-4</li>
    <li>Contoh mod 13 ((p−1)/4 = 3): 1^3=1, 3^3≡1, 9^3≡1 (kuartik); 4^3≡−1, 10^3≡−1, 12^3≡−1 (non-kuartik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima p ≡ 1 (mod 4), tepat separuh dari elemen QR_p merupakan residu pangkat keempat (kuartik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan p ≡ 1 (mod 4) dan a ∈ QR_p.</li>
    <li>Evaluasi a^{(p-1)/4} mod p.</li>
    <li>Jika ≡ +1, a punya akar pangkat 4; jika ≡ −1, hanya sampai akar kuadrat.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (p−1 = 12, (p−1)/4 = 3): QR_13 = {1, 3, 4, 9, 10, 12}. Yang bernilai +1: {1, 3, 9} (cek 2^4=16≡3, 3^4=81≡3, 1^4=1, 4^4≡9!). Yang bernilai −1: {4, 10, 12}. Latihan: pisahkan QR_17 menjadi 4 residu kuartik dan 4 non-kuartik.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan pengayaan menuju residu pangkat lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kriteria residu ke-n di Buku 13 Bab 8D. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi a^{(p-1)/4} pada a ∈ QNR_p dan mengharapkan hasil ±1 (hasilnya justru akar kuadrat dari −1!).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung eksponen pangkat besar dengan reduksi kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan perhitungan a^k mod p saat k dekat dengan (p−1)/2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis k = (p−1)/2 − d atau (p−1)/2 + d</li>
    <li>Ganti a^{(p-1)/2} dengan +1 (QR) atau −1 (QNR)</li>
    <li>Contoh menghitung 3^{10} mod 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui status kuadratik a mod p memungkinkan pemotongan eksponen k sebesar (p−1)/2 dengan hanya mengalikan +1 atau −1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis k = q·((p−1)/2) + r.</li>
    <li>Evaluasi a^k ≡ (status(a))^q · a^r (mod p).</li>
    <li>Hitung sisa kecil a^r mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung 2^{20} mod 13: 20 = 3×6 + 2. Karena 2 ∈ QNR_13 (status −1), maka 2^{20} ≡ (−1)^3 · 2^2 = −4 ≡ 9 (mod 13)! Latihan: hitung 3^{17} mod 13 dengan cara yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik praktis aritmetika modular.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Kriteria Euler ke soal eksponen Buku 06. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti a^{(p-1)/2} selalu dengan +1 tanpa mengecek apakah a ∈ QNR_p.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat pemisahan ordo dan eksponen kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengamatan bahwa untuk prima p ≡ 3 (mod 4), seluruh (p−1)/2 elemen QR tepat merupakan elemen berordo ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada p = 2k+1 dengan k ganjil (p ≡ 3 mod 4), semua elemen QR tepat berordo ganjil!</li>
    <li>Pada p = 11 (k = 5), seluruh 5 QR {1,3,4,5,9} berordo 1 atau 5</li>
    <li>Pada p = 19 (k = 9), seluruh 9 QR berordo 1, 3, atau 9</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika prima p ≡ 3 (mod 4), maka (p−1)/2 ganjil, sehingga a ∈ QR_p jika dan hanya jika ord_p(a) merupakan bilangan ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah p ≡ 3 (mod 4).</li>
    <li>Hitung d = ord_p(a).</li>
    <li>Jika d ganjil, a ∈ QR_p; jika d genap, a ∈ QNR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 19 (e = 9 ganjil): semua pembagi 9 adalah {1, 3, 9} (semuanya ganjil!). Jadi setiap elemen berordo genap (2, 6, 18) pasti QNR. Cek: 18 berordo 2 (QNR), 2 berordo 18 (QNR). Latihan: verifikasi semua 3 QR mod 7 berordo ganjil.</p>

  <h4>Batas Cakupan</h4>
  <p>Fakta struktur indah khusus prima p ≡ 3 (mod 4).</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 9A. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi aturan 'ordo ganjil ⇔ QR' ke prima p ≡ 1 (mod 4) (gagal pada mod 13 di mana 12 berordo 2 tetap QR!).</p>

  </details>

</details>
<details>
<summary><h2>Bab 10: Residu kuadratik dan akar primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum kaitan dua arah antara himpunan residu kuadratik dan akar primitif sebagai jembatan dari Rumpun 03 menuju Rumpun 04.</p>

  <details>
  <summary><h3>A. Mencetak QR_p langsung dari pangkat genap akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa satu akar primitif g membagi seluruh residu tereduksi menjadi dua deret pangkat selang-seling.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>QR_p = {g^0, g^2, g^4, ..., g^{p-3}} mod p</li>
    <li>QNR_p = {g^1, g^3, g^5, ..., g^{p-2}} mod p</li>
    <li>Contoh pada p = 13 (g = 2) dan p = 17 (g = 3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g adalah akar primitif modulo prima ganjil p, maka mengkuadratkan g memberikan pembangkit g^2 bagi seluruh himpunan QR_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan satu akar primitif g mod p.</li>
    <li>Hitung h = g^2 mod p.</li>
    <li>Susun deret 1, h, h^2, ..., h^{(p-3)/2} mod p untuk memperoleh seluruh QR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13 (g = 2, h = 4): pangkat 4 menghasilkan {1, 4, 3, 12, 9, 10} = tepat seluruh QR_13! Mod 17 (g = 3, h = 9): pangkat 9 menghasilkan {1, 9, 13, 15, 16, 8, 4, 2} = tepat seluruh QR_17! Latihan: bangkitkan QR_11 dari g = 2 (h = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi langsung dengan Buku 13 Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori pembangkit Rumpun 03 dengan QR Rumpun 04. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira g^2 menghasilkan seluruh {1, ..., p−1} (hanya menghasilkan separuhnya, yaitu QR_p).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa akar primitif selalu berada di dalam QNR_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ulang bahwa tidak ada satu pun akar primitif mod p (p ganjil) yang bisa menjadi residu kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika g akar primitif, maka g^{(p-1)/2} ≡ −1 (mod p)</li>
    <li>Menurut Kriteria Euler, −1 berarti QNR</li>
    <li>Saringan cepat: setiap kuadrat sempurna (4, 9, 16) langsung gugur sebagai akar primitif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil p, himpunan seluruh akar primitif modulo p merupakan himpunan bagian dari QNR_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji apakah a ∈ QR_p.</li>
    <li>Jika ya, coret langsung a dari kandidat akar primitif.</li>
    <li>Hanya cari akar primitif di dalam himpunan QNR_p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 11, QNR_11 = {2, 6, 7, 8, 10}; keempat akar primitifnya {2, 6, 7, 8} semuanya ada di dalam QNR_11 (hanya 10 yang gagal karena berordo 2). Latihan: bandingkan banyak akar primitif dan |QNR_p| untuk p = 13, 17, dan 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Saringan awal terbaik saat mencari akar primitif mod p.</p>

  <h4>Keterkaitan</h4>
  <p>Penjelasan lebih jernih dari Buku 13 Bab 10B. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji kandidat g = 2 pada prima p ≡ ±1 (mod 8) sebagai akar primitif (2 pasti QR sehingga mustahil jadi akar primitif!).</p>

  </details>

  <details>
  <summary><h3>C. Uji prima aman p = 2q + 1: semua QNR selain −1 adalah akar primitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan karakterisasi sangat sederhana untuk menemukan akar primitif pada prima aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi p−1 = 2q hanya {1, 2, q, 2q}</li>
    <li>Pada QNR selain −1, ordo bukan 1, 2, maupun q</li>
    <li>Maka ord_p(a) wajib tepat 2q = p−1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p = 2q + 1 (q prima ganjil) adalah prima aman, maka setiap non-residu kuadratik a ≠ −1 (mod p) otomatis adalah akar primitif modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan q = (p−1)/2 prima.</li>
    <li>Hitung status Euler a (harus −1) dan pastikan a ≢ −1 (mod p).</li>
    <li>Simpulkan a langsung merupakan akar primitif mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 23 (q = 11): QNR_23 = {5, 7, 10, 11, 14, 15, 17, 19, 20, 21, 22}. Buang 22 (= −1) → tepat 10 sisanya adalah seluruh 10 akar primitif mod 23! Latihan: cari seluruh 4 akar primitif mod 11 menggunakan aturan yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila q = (p−1)/2 bilangan prima ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Suplemen Kedua dan prima aman Buku 13–14. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan ini pada p = 13 (q = 6 bukan prima → gagal pada 5 dan 8).</p>

  </details>

  <details>
  <summary><h3>D. Kapan 2 merupakan akar primitif pada prima aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kriteria 2 (mod 8) dan sifat prima aman p = 2q + 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat p = 2q + 1 dengan p ≡ 3 (mod 8)</li>
    <li>Karena 2 ∈ QNR dan 2 ≠ −1, maka 2 otomatis akar primitif</li>
    <li>Contoh p = 11, 59, 83, 107</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima aman p = 2q + 1 (q prima ganjil), jika p ≡ 3 (mod 8), maka 2 pasti menjadi akar primitif modulo p; jika p ≡ 7 (mod 8), maka 2 pasti QR sehingga ord_p(2) = q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah q = (p−1)/2 prima.</li>
    <li>Evaluasi p mod 8.</li>
    <li>Jika ≡ 3, 2 akar primitif; jika ≡ 7, ord_p(2) = q.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>p = 11 (≡ 3 mod 8) → 2 akar primitif (ord = 10). p = 23 (≡ 7 mod 8) → 2 ∈ QR (ord = 11). p = 59 (≡ 3 mod 8) → 2 akar primitif (ord = 58)! Latihan: uji p = 47 dan p = 83.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh luar biasa daya guna Kriteria Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung ke studi prima aman Buku 13–14. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p ≡ 3 (mod 8) saja cukup membuat 2 jadi akar primitif (gagal di p = 43 karena 43 bukan prima aman dan ord_43(2) = 14 < 42).</p>

  </details>

  <details>
  <summary><h3>E. Latihan mencari akar primitif dengan saringan QNR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan kriteria −1 dan 2 untuk memangkas kandidat akar primitif pada prima sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyingkirkan g = 2 bila p ≡ ±1 (mod 8)</li>
    <li>Menyingkirkan g = −1 selalu</li>
    <li>Uji p = 31 dan p = 41</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa apakah kandidat termasuk QR terlebih dulu menghindarkan perhitungan pangkat yang sia-sia.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung p mod 8 untuk memutus apakah g = 2 gugur.</li>
    <li>Lewati g = 4 dan kuadrat lain.</li>
    <li>Uji kandidat QNR terkecil dengan faktor prima p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 31 (31 ≡ 7 mod 8): 2 pasti QR → langsung lewati! Uji g = 3: 3^{15} ≡ −1 (QNR), 3^{10} ≡ 25 ≠ 1, 3^6 ≡ 16 ≠ 1 → 3 akar primitif! Latihan: gunakan saringan sama untuk mencari akar primitif terkecil mod 47 (hasil: 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis penutup Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan jembatan Rumpun 03 ↔ Rumpun 04. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menguji g = 2 pada p = 47 padahal 47 ≡ 7 (mod 8) menjamin 2 ∈ QR.</p>

  </details>

</details>
<details>
<summary><h2>Bab 11: Tabel residu modulo prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tabel referensi terverifikasi QR, QNR, status (−1, 2, −2), dan cacah QR untuk prima 3 hingga 31.</p>

  <details>
  <summary><h3>A. Tabel ringkas status (−1, 2, −2) untuk p = 3 hingga 31</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan acuan cepat sifat dua suplemen pada sepuluh prima ganjil pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom p, p mod 8, |QR_p|, status(−1), status(2), status(−2)</li>
    <li>Pemisahan jelas empat kelas mod 8</li>
    <li>Pola periodik modulo 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh sifat (−1), (2), dan (−2) ditentukan sepenuhnya oleh satu bilangan: sisa p dibagi 8.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat prima p.</li>
    <li>Hitung p mod 8.</li>
    <li>Salin nilai tanda berdasarkan aturan Bab 7 dan Bab 8.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: p=3(3: −,−,+), 5(5: +,−,−), 7(7: −,+,−), 11(3: −,−,+), 13(5: +,−,−), 17(1: +,+,+), 19(3: −,−,+), 23(7: −,+,−), 29(5: +,−,−), 31(7: −,+,−). Latihan: tambahkan baris p = 37, 41, 43, dan 47.</p>

  <h4>Batas Cakupan</h4>
  <p>Acuan dasar dipakai di Bab 13–18.</p>

  <h4>Keterkaitan</h4>
  <p>Rangkuman visual Bab 7–8. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis kelas 17 mod 8 sebagai 3 (17 = 2×8 + 1).</p>

  </details>

  <details>
  <summary><h3>B. Tabel himpunan QR_p untuk p = 19, 23, 29, 31</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi tabel himpunan QR di Bab 2 hingga prima p = 31.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>QR_19 (9 buah), QR_23 (11 buah)</li>
    <li>QR_29 (14 buah, simetris), QR_31 (15 buah, anti-simetris)</li>
    <li>Cek jumlah masing-masing habis dibagi p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap daftar QR_p pada p ≥ 5 diuji dengan tiga invarian sekaligus sebelum digunakan sebagai acuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung x^2 mod p untuk x = 1..(p−1)/2.</li>
    <li>Urutkan naik.</li>
    <li>Periksa cacah = (p−1)/2, simetri mod 4, dan jumlah ≡ 0 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>QR_29 = {1, 4, 5, 6, 7, 9, 13, 16, 20, 22, 23, 24, 25, 28} (jumlah = 203 = 7×29!). QR_31 = {1, 2, 4, 5, 7, 8, 9, 10, 14, 16, 18, 19, 20, 25, 28} (jumlah = 186 = 6×31!). Latihan: verifikasi apakah 29 − r ada di QR_29 untuk setiap r ∈ QR_29.</p>

  <h4>Batas Cakupan</h4>
  <p>Data terverifikasi penuh untuk latihan dan studi kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu elemen saat mengurutkan daftar panjang sehingga |QR_31| ≠ 15.</p>

  </details>

  <details>
  <summary><h3>C. Tabel pasangan akar x^2 ≡ a (mod p) untuk p = 11 dan 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan pemetaan balik dari setiap QR ke dua akarnya {r, p − r}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima pasangan akar pada mod 11</li>
    <li>Enam pasangan akar pada mod 13</li>
    <li>Pola jumlah setiap pasangan tepat sama dengan p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel akar kuadrat modular membalik pemetaan x ↦ x^2 mod p sehingga setiap entri QR memiliki tepat dua pasangan akar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung pasangan (r, p − r) untuk r = 1..(p−1)/2.</li>
    <li>Urutkan menurut nilai a = r^2 mod p.</li>
    <li>Verifikasi jumlah tiap pasangan akar sama dengan p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11: 1→{1,10}, 3→{5,6}, 4→{2,9}, 5→{4,7}, 9→{3,8}. Mod 13: 1→{1,12}, 3→{4,9}, 4→{2,11}, 9→{3,10}, 10→{6,7}, 12→{5,8}. Latihan: susun tabel serupa untuk mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Acuan penyelesaian cepat soal Bab 13 dan 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar akar mod 13 antara 10 ({6,7}) dan 12 ({5,8}).</p>

  </details>

  <details>
  <summary><h3>D. Membaca pola distribusi prima 2 ∈ QR vs. 2 ∈ QNR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati keseimbangan kemunculan empat kelas mod 8 pada prima pertama hingga 100.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di bawah 100 (24 prima ganjil): kelas 1 (4), kelas 3 (7), kelas 5 (6), kelas 7 (7)</li>
    <li>Perkiraan mendekati 50% QR dan 50% QNR untuk basis 2</li>
    <li>Catatan pengantar bias Chebyshev secara sangat ringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara asimtotik, bilangan prima ganjil terbagi merata di keempat kelas mod 8 sehingga status 2 hampir seimbang 50/50.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan prima p ≤ 50 ke kelas 1, 3, 5, 7 (mod 8).</li>
    <li>Hitung frekuensi tiap kelas.</li>
    <li>Bandingkan total QR (1 &amp; 7) vs. QNR (3 &amp; 5).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Prima ganjil ≤ 50 (14 buah): kelas 1={17,41} (2), kelas 3={3,11,19,43} (4), kelas 5={5,13,29,37} (4), kelas 7={7,23,31,47} (4). Latihan: lanjutkan pengelompokan untuk prima antara 51 dan 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Observasi numerik ringan; teori distribusi prima mendalam di cabang teori bilangan analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Pengayaan Bab 11 dan 16. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kelas 1 selalu lebih sedikit selamanya hanya dari sampel kecil p ≤ 50.</p>

  </details>

  <details>
  <summary><h3>E. Latihan melengkapi baris kosong tabel residu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyusunan mandiri data QR, QNR, dan akar kuadrat pada prima kecil yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris uji p = 17 dan p = 23</li>
    <li>Pengisian status (−1, 2, −2) tanpa melihat kunci</li>
    <li>Pengecekan tiga invarian daftar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyusunan baris tabel mandiri memastikan pemahaman menyeluruh atas seluruh konsep Bab 1–10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Isi p mod 8 dan tiga status suplemen.</li>
    <li>Bangun daftar QR_p.</li>
    <li>Verifikasi cacah, simetri, dan jumlah mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek p = 17 (≡ 1 mod 8): −1(+), 2(+), −2(+), |QR|=8, jumlah = 68 = 4×17. Cek p = 23 (≡ 7 mod 8): −1(−), 2(+), −2(−), |QR|=11, jumlah = 92 = 4×23! Latihan: lengkapi baris penuh untuk p = 37 (|QR| = 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan sebelum katalog kesalahan umum Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup blok tabel. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pengecekan jumlah mod p saat menyusun daftar panjang.</p>

  </details>

</details>
<details>
<summary><h2>Bab 12: Kesalahan umum residu kuadratik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengompilasi lima kesalahan klasik dalam residu kuadratik dan Kriteria Euler beserta contoh tandingan konkret.</p>

  <details>
  <summary><h3>A. Menggunakan Kriteria Euler pada modulus komposit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pangkat a^{(m-1)/2} mod m tidak bermakna uji kuadratik saat m bukan prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan m = 9, a = 4 (kuadrat sempurna 2^2, namun 4^4 = 256 ≡ 4 ≠ 1 mod 9!)</li>
    <li>Contoh tandingan m = 15, a = 4 (4^7 ≡ 4 ≠ 1 mod 15!)</li>
    <li>Kewajiban cek keprimaan m di baris pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria Euler hanya sah untuk modulus bilangan prima ganjil p; pada modulus komposit, bahkan hasil pangkat tidak selalu ±1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah modulus m prima ganjil.</li>
    <li>Jika komposit, faktorkan m dan pecah masalah ke masing-masing p^k menggunakan CRT.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = 9, a = 4 jelas punya akar x = 2 dan 7, namun Kriteria Euler gagal memberi 4^{(9-1)/2} = 4^4 = 256 ≡ 4 (mod 9)! Latihan: tunjukkan kegagalan serupa untuk a = 4 mod 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi domain paling fundamental di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Pengingat langsung Bab 1D dan 5A. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 4 bukan residu kuadratik mod 9 karena 4^4 ≢ 1 (mod 9).</p>

  </details>

  <details>
  <summary><h3>B. Menganggap residu kuadratik tertutup terhadap penjumlahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus miskonsepsi bahwa jumlah dua QR selalu QR (atau dua QNR selalu QR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan mod 7: 1 + 2 = 3 (QR + QR = QNR)</li>
    <li>Contoh tandingan mod 7: 3 + 5 = 8 ≡ 1 (QNR + QNR = QR)</li>
    <li>Kebenaran: hanya perkalian dan invers yang tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan QR_p tertutup terhadap perkalian dan invers perkalian, tetapi tidak pernah tertutup terhadap penjumlahan untuk prima p ≥ 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selalu faktorkan a menjadi perkalian saat memprediksi status kuadratik.</li>
    <li>Jangan pernah memecah a menjadi jumlah dua residu.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 11: 4 + 3 = 7 (QR + QR = QNR) dan 1 + 4 = 5 (QR + QR = QR). Hasil penjumlahan tidak dapat diprediksi dari status suku-sukunya saja. Latihan: beri contoh pada mod 13 di mana QR + QR = QNR dan QNR + QNR = QNR.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengingat langsung Bab 3C–3D.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah pakai sifat linier pada kuadratik. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung status 7 mod 11 sebagai QR+QR = QR karena 7 = 4 + 3.</p>

  </details>

  <details>
  <summary><h3>C. Melupakan faktor tanda (−1) saat mereduksi a menjadi −(p − a)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan kesalahan klasik mengganti a > p/2 dengan angka positif (p − a) tanpa memperhatikan p mod 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh mod 7: 6 ≡ −1, status(6) = −status(1) = −1</li>
    <li>Contoh mod 11: 9 ≡ −2, status(9) = −status(2) = +1</li>
    <li>Mengapa aman pada p ≡ 1 (mod 4) tetapi terbalik pada p ≡ 3 (mod 4)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan tanda negatif di depan (p − a) hanya sah jika p ≡ 1 (mod 4); pada p ≡ 3 (mod 4), tanda wajib dibalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis eksplisit a ≡ −(p − a) (mod p).</li>
    <li>Evaluasi status(−1) dari p mod 4.</li>
    <li>Kalikan dengan status(p − a).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11 (≡ 3 mod 4): menguji a = 9 dengan mengganti jadi 2 → salah mendapat QNR! Cara benar: 9 ≡ −2 → status(−1)·status(2) = (−1)·(−1) = +1 (QR, cek 3^2=9!). Latihan: perbaiki kesalahan serupa pada a = 15 mod 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan salah tanda paling umum di Bab 6C.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung Bab 7D. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis status(p − a) = status(a) secara otomatis tanpa memeriksa p mod 4.</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan rumus x ≡ ±a^{(p+1)/4} tanpa mengecek a ∈ QR_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa rumus Bab 4C selalu menghasilkan angka, bahkan ketika persamaan sebenarnya tidak punya solusi!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gagal pada x^2 ≡ 2 (mod 11): rumus memberi 2^3 = 8, tetapi 8^2 = 64 ≡ 9 ≡ −2 ≠ 2!</li>
    <li>Alasan: ((a^{(p+1)/4})^2 = a·a^{(p-1)/2} = −a bila a ∈ QNR</li>
    <li>Kewajiban uji balik r^2 ≡ a (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika a ∈ QNR_p dan p ≡ 3 (mod 4), nilai r = a^{(p+1)/4} mod p menjadi akar kuadrat dari −a, bukan dari a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selalu periksa a^{(p-1)/2} ≡ +1 (mod p) sebelum memakai rumus (p+1)/4.</li>
    <li>Selalu uji balik r^2 mod p = a setelah memperoleh r.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Coba x^2 ≡ 3 (mod 7): rumus memberi 3^2 = 9 ≡ 2, tetapi 2^2 = 4 ≡ −3 ≠ 3 (mod 7)! Jadi x^2 ≡ 3 (mod 7) tetap 0 solusi. Latihan: tunjukkan rumus memberi akar dari −2 saat diterapkan pada x^2 ≡ 2 (mod 19) yang tidak memiliki solusi (2^5 ≡ 13 dan 13^2 ≡ −2 mod 19).</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan operasional sangat penting untuk Bab 4C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4C. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan kembali hasil r dari rumus (p+1)/4 sebagai verifikasi.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa lima titik audit sebelum menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur pemeriksaan cepat bebas salah sebelum menyerahkan jawaban soal residu kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Pastikan p prima ganjil</li>
    <li>2. Reduksi a mod p dan pisahkan a ≡ 0</li>
    <li>3–5. Jaga tanda (−1), buang faktor kuadrat, dan uji balik akar r^2 ≡ a (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima titik audit ini secara langsung menutup seluruh celah kesalahan yang diulas pada Bab 12A–12D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cek keprimaan p.</li>
    <li>Reduksi a dan cek a ≠ 0.</li>
    <li>Gunakan sifat multiplikatif + tanda −1 yang tepat.</li>
    <li>Uji balik bila mencari akar {r, p−r}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit klaim 'x^2 ≡ 21 (mod 11) punya akar 1': 21 ≡ 10 ≡ −1 (mod 11). Karena 11 ≡ 3 (mod 4), −1 ∈ QNR_11 → 0 solusi! Latihan: audit klaim 'x^2 ≡ 4 (mod 9) tidak punya solusi karena 4^4 ≢ 1 (mod 9)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok kesalahan umum; masuk ke latihan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Standar kerja menuju Bab 13–18. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah uji balik setelah selesai menghitung akar.</p>

  </details>

</details>
<details>
<summary><h2>Bab 13: Latihan daftar residu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang untuk mendaftar QR_p, QNR_p, mengaudit daftar, dan menemukan pasangan akar kuadrat pada prima kecil.</p>

  <details>
  <summary><h3>A. Paket A: menyusun daftar lengkap QR_p dan QNR_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyusunan daftar bebas duplikat pada p = 13, 17, dan 23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan rentang x = 1..(p−1)/2</li>
    <li>Pengurutan naik</li>
    <li>Pengecekan tiga invarian (cacah, simetri, jumlah mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap daftar yang disusun wajib lolos ketiga uji invarian sebelum dinyatakan selesai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung x^2 mod p untuk 1 ≤ x ≤ (p−1)/2.</li>
    <li>Urutkan dan ambil komplemennya sebagai QNR_p.</li>
    <li>Cek cacah = (p−1)/2 dan jumlah ≡ 0 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi: |QR_13| = 6 (sum 39), |QR_17| = 8 (sum 68), |QR_23| = 11 (sum 92). Latihan: susun daftar lengkap QR_29 dan QNR_29 (14 masing-masing) serta verifikasi jumlah QR_29 = 203 = 7×29.</p>

  <h4>Batas Cakupan</h4>
  <p>Modulus prima kecil ≤ 29.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 2. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan angka 1 atau salah menulis satu sisa pangkat besar.</p>

  </details>

  <details>
  <summary><h3>B. Paket B: menguji keanggotaan tanpa mendaftar penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjawab status QR/QNR menggunakan faktorisasi kuadrat dan aturan tanda perkalian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan status(−1) dan status(2)</li>
    <li>Pencoretan faktor kuadrat 4, 9, 16, 25</li>
    <li>Kombinasi hasil mod 17 dan mod 19</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi reduksi, pencoretan kuadrat, dan dua suplemen menyingkirkan kebutuhan membuat tabel penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi a mod p.</li>
    <li>Buang kuadrat sempurna.</li>
    <li>Terapkan status(−1) dan status(2).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 17: a = 18 ≡ 1 (QR); a = 32 = 16·2 (QR); a = −8 = (−1)·4·2 (QR); a = −2 = (−1)·2 (QR). Mod 19: a = 18 ≡ −1 (QNR); a = 36 = 6^2 (QR); a = 50 = 25·2 (QNR). Latihan: uji a = 24, 27, 45, dan 63 modulo 23.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa memerlukan rumus pangkat Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 3C–3D, 7, dan 8. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda negatif pada mod 19.</p>

  </details>

  <details>
  <summary><h3>C. Paket C: mencari pasangan akar dengan menambah kelipatan p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penemuan kedua solusi {r, p − r} pada prima p ≡ 1 (mod 4) dan p ≡ 3 (mod 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x^2 ≡ 10 (mod 13)</li>
    <li>x^2 ≡ 8 (mod 17)</li>
    <li>x^2 ≡ 7 (mod 19)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode a + k·p sangat efektif untuk prima di bawah 30 selama a sudah dipastikan QR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tambahkan k·p ke a sampai muncul kuadrat sempurna r^2.</li>
    <li>Ambil r mod p dan p − r.</li>
    <li>Verifikasi pengkuadratan balik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 13: 10 + 26 = 36 = 6^2 → {6, 7}. Mod 17: 8 + 17 = 25 = 5^2 → {5, 12}. Mod 19: 7 + 57 = 64 = 8^2 → {8, 11}. Latihan: cari pasangan akar x^2 ≡ 15 (mod 17) dan x^2 ≡ 13 (mod 23).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan langsung Bab 4B.</p>

  <h4>Keterkaitan</h4>
  <p>Meneguhkan keterampilan mencari akar. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat satu akar r dan melupakan pasangan p − r.</p>

  </details>

  <details>
  <summary><h3>D. Paket D: deteksi galat pada daftar QR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan menemukan satu atau dua angka keliru dalam daftar QR buatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek cacah</li>
    <li>Cek jumlah mod p</li>
    <li>Cek simetri a ↔ p−a</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua kesalahan yang saling bertukar posisi tetap melanggar invarian simetri atau jumlah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji ketiga invarian secara berurutan.</li>
    <li>Tandai angka yang melanggar simetri.</li>
    <li>Ganti dengan komplemen atau hitung ulang x^2 mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim QR_19 = {1, 4, 5, 6, 8, 9, 11, 16, 17}: cacah 9 (lolos), tetapi jumlah = 77 ≡ 1 ≢ 0 (mod 19), dan 8 berpasangan dengan 11 (keduanya ada di daftar padahal 19 ≡ 3 mod 4!). Ganti 8 dengan 7 → jumlah 76 ≡ 0 (mod 19)! Latihan: audit klaim QR_23 = {1, 2, 3, 4, 6, 7, 9, 12, 13, 16, 18}.</p>

  <h4>Batas Cakupan</h4>
  <p>Penguatan audit matematis mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 2E. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah hanya memastikan |QR_p| = (p−1)/2.</p>

  </details>

  <details>
  <summary><h3>E. Paket E: soal pembuktian ringkas sifat himpunan QR_p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih argumentasi deduktif berbasis hasil kali seluruh elemen QR_p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil kali seluruh QR_p mod p: (−1)^{(p+1)/2}</li>
    <li>Pengecekan p = 5 (1·4 ≡ −1), p = 7 (1·2·4 ≡ +1), p = 11 (540 ≡ +1)</li>
    <li>Hubungan dengan Teorema Wilson</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali semua residu kuadratik modulo prima ganjil p bernilai −1 bila p ≡ 1 (mod 4) dan +1 bila p ≡ 3 (mod 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis tiap r ∈ QR_p sebagai x^2 untuk x = 1..(p−1)/2.</li>
    <li>Kalikan seluruhnya: ∏ r ≡ (((p−1)/2)!)^2 (mod p).</li>
    <li>Dari Wilson, (((p−1)/2)!)^2 ≡ (−1)^{(p+1)/2} (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: p = 5 → 1·4 = 4 ≡ −1; p = 7 → 1·2·4 = 8 ≡ +1; p = 13 → 1·3·4·9·10·12 ≡ −1 (mod 13)! Latihan: verifikasi hasil kali seluruh QR_11 mod 11 (hasil: +1).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengayaan bukti elegan penutup Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Teorema Wilson dan himpunan QR_p. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis eksponen (−1)^{(p-1)/2} alih-alih (−1)^{(p+1)/2} (tanda terbalik!).</p>

  </details>

</details>
<details>
<summary><h2>Bab 14: Latihan kriteria Euler</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang penerapan Kriteria Euler, rumus akar p ≡ 3 (mod 4), serta verifikasi kasus negatif.</p>

  <details>
  <summary><h3>A. Paket A: evaluasi langsung a^{(p-1)/2} mod p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih eksekusi cepat Kriteria Euler dengan kuadrat berulang pada lima kasus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>3^8 mod 17</li>
    <li>6^9 mod 19</li>
    <li>5^{11} mod 23</li>
    <li>7^{14} mod 29</li>
    <li>6^{15} mod 31</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil kuadrat berulang pada Kriteria Euler selalu wajib berakhir tepat pada 1 atau p−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung e = (p−1)/2.</li>
    <li>Jalankan kuadrat berulang sambil mereduksi mod p.</li>
    <li>Jika hasil bukan 1 maupun p−1, pasti ada galat hitung di langkah antara!</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: 3^8 ≡ −1 (mod 17, QNR); 6^9 ≡ +1 (mod 19, QR); 5^{11} ≡ −1 (mod 23, QNR); 7^{14} ≡ +1 (mod 29, QR); 6^{15} ≡ −1 (mod 31, QNR). Latihan: evaluasi 3^{18} mod 37 dan 5^{20} mod 41.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan mandiri bawaan: hasil selain ±1 otomatis menandai salah hitung.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 5–6. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti dengan hasil '7 mod 29' tanpa menyadari ada kesalahan aritmetika.</p>

  </details>

  <details>
  <summary><h3>B. Paket B: pemecahan faktor dan tanda negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari status bilangan komposit besar modulo prima menggunakan sifat multiplikatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 30, 45, 72 mod 31</li>
    <li>Uji −15, −18, 28 mod 29</li>
    <li>Pencoretan faktor kuadrat sempurna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan faktorisasi dan reduksi negatif memangkas jumlah perhitungan pangkat hingga lebih dari separuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi a ke (−p/2, p/2).</li>
    <li>Buang faktor kuadrat sempurna.</li>
    <li>Kalikan status faktor prima tersisa.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 31 (s(−1)=−1, s(2)=+1, s(3)=−1, s(5)=+1): 30≡−1 (−1); 45=9·5 (+1); 72=36·2 (+1). Mod 29 (s(−1)=+1, s(2)=−1, s(3)=−1, s(5)=+1): −15≡−3·5 (−1); −18≡−9·2 (−1); 28≡−1 (+1)! Latihan: uji 40, 48, 54, dan 60 mod 31.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan langsung Bab 6B–6D.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk komputasi simbol Legendre Buku 16. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor s(−1) pada mod 31 saat mengganti 30 dengan −1.</p>

  </details>

  <details>
  <summary><h3>C. Paket C: menggunakan rumus x ≡ ±a^{(p+1)/4} (mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penentuan solusi eksplisit x^2 ≡ a (mod p) pada prima p ≡ 3 (mod 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x^2 ≡ 5 (mod 11)</li>
    <li>x^2 ≡ 17 (mod 19)</li>
    <li>x^2 ≡ 12 (mod 23)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap uji Euler a^{(p-1)/2} ≡ +1 (mod p) wajib mendahului perhitungan a^{(p+1)/4} mod p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan p ≡ 3 (mod 4).</li>
    <li>Pastikan a ∈ QR_p.</li>
    <li>Hitung r = a^{(p+1)/4} mod p dan laporkan {r, p − r}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 11 (e_r=3): 5^3 = 125 ≡ 4 → {4, 7} (cek: 16≡5). Mod 19 (e_r=5): 17 ≡ −2 → (−2)^5 = −32 ≡ 6 → {6, 13} (cek: 36≡17). Mod 23 (e_r=6): 12^6 = (144)^3 ≡ 6^3 = 216 ≡ 9 → {9, 14} (cek: 81≡12!). Latihan: selesaikan x^2 ≡ 8 (mod 23) dan x^2 ≡ 4 (mod 31).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus prima p ≡ 3 (mod 4).</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 4C. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan rumus (p+1)/4 pada x^2 ≡ 2 (mod 11) yang sebenarnya tidak punya solusi.</p>

  </details>

  <details>
  <summary><h3>D. Paket D: menyelesaikan kongruensi kuadratik umum ax^2 + bx + c ≡ 0 (mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pelengkap kuadrat untuk mengubah kongruensi kuadratik umum menjadi bentuk y^2 ≡ D (mod p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalikan kedua ruas dengan 4a (gcd(2a, p) = 1)</li>
    <li>Bentuk (2ax + b)^2 ≡ b^2 − 4ac (mod p)</li>
    <li>Gunakan Kriteria Euler pada diskriminan D = b^2 − 4ac</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi kuadratik umum ax^2 + bx + c ≡ 0 (mod p) (p ganjil, p ∤ a) memiliki 2, 1, atau 0 solusi tergantung apakah diskriminan D = b^2 − 4ac merupakan QR, 0, atau QNR mod p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung D = b^2 − 4ac mod p.</li>
    <li>Jika D ≡ 0, 1 solusi x ≡ −b(2a)^{-1}. Jika D ∈ QNR, 0 solusi.</li>
    <li>Jika D ∈ QR, cari dua akar y = ±r dari y^2 ≡ D, lalu pecahkan 2ax + b ≡ y (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan x^2 + 3x + 5 ≡ 0 (mod 11): D = 9 − 20 = −11 ≡ 0 (mod 11)! Hanya 1 solusi: 2x ≡ −3 ≡ 8 → x ≡ 4 (mod 11). Cek: 16+12+5 = 33 ≡ 0! Latihan: selesaikan x^2 + x + 1 ≡ 0 (mod 13) (D = −3 ≡ 10 ∈ QR_13).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan sangat penting dari Kriteria Euler; tidak dibahas pada modulus komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung ke persamaan polinomial derajat 2. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat gcd(2a, p) = 1 atau lupa membagi solusi y − b oleh 2a modulo p.</p>

  </details>

  <details>
  <summary><h3>E. Paket E: uji pembagi bilangan x^2 + 2 dan x^2 − 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria −1, 2, dan −2 untuk menentukan prima mana yang dapat membagi bentuk kuadrat sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p | (x^2 + 1) ⇒ p = 2 atau p ≡ 1 (mod 4)</li>
    <li>p | (x^2 − 2) ⇒ p = 2 atau p ≡ ±1 (mod 8)</li>
    <li>p | (x^2 + 2) ⇒ p = 2 atau p ≡ 1, 3 (mod 8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui kapan suatu prima p membagi x^2 − a untuk suatu bilangan bulat x persis sama dengan menanyakan apakah a ∈ QR_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Terjemahkan p | (x^2 − a) menjadi x^2 ≡ a (mod p).</li>
    <li>Gunakan Suplemen Pertama/Kedua.</li>
    <li>Simpulkan kelas sisa p mod 4 atau mod 8.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Apakah mungkin x^2 + 2 habis dibagi 13? Tidak, karena 13 ≡ 5 (mod 8) sehingga −2 ∈ QNR_13. Apakah mungkin x^2 − 2 habis dibagi 17? Ya, karena 17 ≡ 1 (mod 8) (cek x = 6: 36 − 2 = 34 = 2×17!). Latihan: tentukan semua prima p ≤ 30 yang dapat membagi x^2 + 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis penutup Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 7–8. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji nilai x = 1, 2, 3, ... satu per satu tanpa memeriksa p mod 8 terlebih dulu.</p>

  </details>

</details>
<details>
<summary><h2>Bab 15: Soal cerita memeriksa sisa kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep residu kuadratik ke situasi kontekstual: uji validitas kode sisa, pemecahan teka-teki kuadrat modular, dan verifikasi sistem kuadratik.</p>

  <details>
  <summary><h3>A. Uji keabsahan kode kuadratik pada sistem paket data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi apakah suatu angka residu yang dikirim memang berasal dari pengkuadratan modulo prima p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model pengiriman s ≡ x^2 (mod p)</li>
    <li>Jika s ∈ QNR_p, paket dipastikan rusak atau berubah saat transmisi</li>
    <li>Contoh pemeriksaan cepat mod 19 dan mod 23</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada protokol transmisi yang hanya mengirim sisa kuadrat modulo prima p, Kriteria Euler langsung menangkap 50% pesan acak yang rusak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi nilai diterima s mod p.</li>
    <li>Evaluasi s^{(p-1)/2} mod p.</li>
    <li>Tolak paket jika hasilnya −1 (QNR) dan lanjutkan bila +1 (QR).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerima menggunakan mod 23 dan menerima tiga nilai: s_1 = 18, s_2 = 10, s_3 = 13. Uji: 18 ∈ QR (sah, akar {8,15}), 10 ∈ QNR (rusak!), 13 ∈ QR (sah, akar {6,17}). Latihan: uji paket s = 5, 7, 11 pada sistem mod 17.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konseptual deteksi galat; kode koreksi galat modern berada di bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Kriteria Euler. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima semua angka ganjil sebagai valid atau menerima 0 tanpa pemeriksaan batas.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan kelayakan ukuran kisi persegi modulo p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan soal apakah sebuah luasan kongruen b mod p dapat dihasilkan oleh sisi persegi utuh x^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terjemahan soal ke kongruensi x^2 ≡ b (mod p)</li>
    <li>Evaluasi solvabilitas sebelum mencari ukuran sisi</li>
    <li>Penerapan pada persamaan ax^2 ≡ b (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi ax^2 ≡ b (mod p) (dengan p ∤ a) memiliki solusi jika dan hanya jika b·a^{-1} merupakan residu kuadratik modulo p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kalikan kedua ruas dengan a^{-1} mod p.</li>
    <li>Uji apakah c = b·a^{-1} ∈ QR_p.</li>
    <li>Jika ya, hitung kedua akar {r, p − r}.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pola memiliki 3x^2 ≡ 5 (mod 13). Invers 3 mod 13 adalah 9 (3·9=27≡1), sehingga x^2 ≡ 45 ≡ 6 (mod 13). Karena 6 ∈ QNR_13, tidak ada nilai x yang memenuhi! Latihan: selesaikan 2x^2 ≡ 7 (mod 11).</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan praktis ke koefisien a ≠ 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan invers Buku 07 dan residu kuadratik Buku 15. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menguji status b = 5 mod 13 tanpa membagi keluar koefisien 3 terlebih dulu.</p>

  </details>

  <details>
  <summary><h3>C. Teka-teki jumlah dua kuadrat dan pembagi prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjawab mengapa tidak ada bilangan berbentuk n^2 + 1 yang habis dibagi 7, 11, 19, atau 23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan langsung dengan Suplemen Pertama</li>
    <li>Pengecekan cepat apakah prima pembagi p ≡ 1 (mod 4)</li>
    <li>Pengembangan ke bentuk n^2 + 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu teka-teki menanyakan pembagi prima dari n^2 + 1, semua prima berbentuk 4k + 3 dapat langsung dicoret.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis kembali syarat p | (n^2 + 1) menjadi n^2 ≡ −1 (mod p).</li>
    <li>Uji p mod 4.</li>
    <li>Coret semua p ≡ 3 (mod 4).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kode rahasia dibentuk oleh n^2 + 1 untuk bilangan bulat n. Di antara prima {19, 23, 29, 31}, hanya 29 (≡ 1 mod 4) yang mungkin membagi kode tersebut (cek n = 12: 145 = 5×29!). Latihan: tentukan prima mana di antara {11, 13, 17, 19} yang dapat membagi n^2 + 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif menuju Teorema Dua Kuadrat Fermat di Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 7C dan 8C. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji n = 0, 1, 2, ... untuk membuktikan tidak ada solusi mod 23.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir kemungkinan munculnya pasangan solusi pada persamaan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bahwa persamaan kuadratik acak x^2 ≡ a (mod p) memiliki solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari p nilai a ∈ {0, ..., p−1}: 1 memberi 1 solusi, (p−1)/2 memberi 2 solusi, (p−1)/2 memberi 0 solusi</li>
    <li>Peluang punya minimal 1 solusi: (p+1)/(2p) ≈ 50%</li>
    <li>Rata-rata jumlah solusi tepat sama dengan 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara keseluruhan, tepat (p+1)/2 dari p nilai sisa a memberikan solusi pada x^2 ≡ a (mod p), sementara rata-rata banyaknya solusi per persamaan tepat 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung 1 + (p−1)/2 = (p+1)/2.</li>
    <li>Bagi dengan p untuk memperoleh peluang punya solusi.</li>
    <li>Hitung rata-rata: [1·1 + 2·(p−1)/2 + 0·(p−1)/2] / p = 1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 101: 51 nilai memberi solusi (50,5%) dan 50 nilai memberi 0 solusi (49,5%); total seluruh solusi dari semua 101 persamaan = 101! Latihan: hitung peluang untuk p = 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi kombinatorial sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 3A. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluangnya tepat 50% (lupa menyertakan kasus a = 0 yang memberi 1 solusi).</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemodelan soal cerita kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengubahan cerita ke kongruensi kuadratik dan verifikasi akhir dalam satuan asli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi parameter p, a, b</li>
    <li>Penyederhanaan ke y^2 ≡ c (mod p)</li>
    <li>Interpretasi kedua solusi atau simpulan mustahil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap masalah kuadratik modulo prima diselesaikan dalam empat langkah: modelkan, normalisasi, uji Euler, lalu selesaikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis persamaan modular dari soal.</li>
    <li>Normalisasi koefisien kuadrat menjadi 1.</li>
    <li>Uji status QR dengan Kriteria Euler.</li>
    <li>Laporkan dua solusi atau bukti ketiadaan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua bilangan bulat berselisih 4 dan hasil kalinya kongruen 8 (mod 17). Model: x(x+4) ≡ 8 → (x+2)^2 ≡ 12 (mod 17). Karena 12 = 4·3 dan 3 ∈ QNR_17 (17 ≡ 1 mod 8 → 3^8 ≡ −1 mod 17!), maka tidak ada pasangan bilangan yang memenuhi! Latihan: ulangi jika hasil kali diubah menjadi 11 (mod 17).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok soal cerita Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 4, 7, 8, dan 14D. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan kasus 'tidak ada solusi' saat nilai D ternyata QNR.</p>

  </details>

</details>
<details>
<summary><h2>Bab 16: Menaksir banyak residu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas taksiran dan pola distribusi residu kuadratik: separuh eksak pada prima, penyusutan tajam pada modulus komposit, dan rata-rata pada selang pendek.</p>

  <details>
  <summary><h3>A. Cacah residu pada modulus komposit m = p·q</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pada hasil kali dua prima ganjil berbeda, hanya tepat 25% residu tereduksi yang menjadi QR!</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CRT: x^2 ≡ a (mod pq) ada solusi ⇔ a QR mod p DAN a QR mod q</li>
    <li>Cacah QR tereduksi: ((p−1)/2)·((q−1)/2) = φ(pq)/4</li>
    <li>Perluasan ke r prima ganjil berbeda: φ(m) / 2^r</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika m = p_1^{e_1} ··· p_r^{e_r} merupakan hasil kali r prima ganjil berbeda berpangkat, maka tepat 1/2^r bagian dari seluruh residu tereduksi modulo m merupakan residu kuadratik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan m ke prima-prima ganjil berbeda p_1, ..., p_r.</li>
    <li>Hitung φ(m).</li>
    <li>Bagi φ(m) oleh 2^r untuk memperoleh cacah QR tereduksi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = 15 = 3·5 (r = 2, φ = 8): hanya 8/4 = 2 residu tereduksi yang merupakan QR ({1, 4})! Pada m = 105 = 3·5·7 (r = 3, φ = 48): hanya 48/8 = 6 residu tereduksi (12,5%) yang menjadi QR! Latihan: hitung banyak QR tereduksi mod 21 dan mod 35.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan pengayaan penting yang menjelaskan mengapa faktorisasi komposit sangat menekan cacah QR.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung CRT Buku 08. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira separuh dari φ(15) = 8 (yakni 4 elemen) adalah QR mod 15 (padahal hanya 2: 1 dan 4!).</p>

  </details>

  <details>
  <summary><h3>B. Cacah residu tereduksi pada pangkat dua 2^k (k ≥ 3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan penyusutan paling ekstrem: pada mod 2^k (k ≥ 3), hanya 1/4 dari seluruh bilangan ganjil yang menjadi QR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat a ≡ 1 (mod 8) untuk x^2 ≡ a (mod 2^k)</li>
    <li>Bukti: setiap kuadrat ganjil selalu ≡ 1 (mod 8)</li>
    <li>Cacah QR tereduksi mod 2^k (k ≥ 3) tepat 2^{k-3} = φ(2^k)/4</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k ≥ 3, bilangan ganjil a merupakan residu kuadratik modulo 2^k jika dan hanya jika a ≡ 1 (mod 8), sehingga banyaknya tepat 2^{k-3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa sisa a dibagi 8.</li>
    <li>Jika a ≡ 1 (mod 8), pasti ada 4 solusi mod 2^k.</li>
    <li>Jika tidak, 0 solusi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 16 (φ = 8): QR ganjil hanya {1, 9} (2 buah = 25%). Mod 32 (φ = 16): QR ganjil hanya {1, 9, 17, 25} (4 buah = 25%). Latihan: sebutkan semua 8 QR ganjil modulo 64.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar kondisi mod 8 yang melengkapi Buku 13 Bab 5A.</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan dengan sifat 2^k pada Buku 13. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap bilangan ganjil mod 16 memiliki separuh peluang menjadi QR.</p>

  </details>

  <details>
  <summary><h3>C. Mengamati banyaknya pasangan QR berurutan (r, r + 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan fakta menarik bahwa pada setiap prima ganjil p, tepat sekitar 1/4 dari seluruh pasangan (a, a+1) keduanya QR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola N(QR, QR): mod 5 bernilai 0, mod 7 bernilai 1 ({1,2}), mod 11 bernilai 2 ({3,4},{4,5}), mod 13 bernilai 2 ({3,4},{9,10})</li>
    <li>Nilai eksak untuk p ≡ 1 (mod 4) adalah (p−5)/4 dan untuk p ≡ 3 (mod 4) adalah (p−3)/4</li>
    <li>Keseimbangan empat kombinasi (QR,QR), (QR,QNR), (QNR,QR), (QNR,QNR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima ganjil p ≥ 5, cacah pasangan bilangan berurutan (a, a+1) (1 ≤ a ≤ p−2) yang keduanya QR tepat (p−5)/4 bila p ≡ 1 (mod 4) dan (p−3)/4 bila p ≡ 3 (mod 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Daftar semua pasangan (a, a+1) dalam QR_p.</li>
    <li>Hitung jumlahnya.</li>
    <li>Cocokkan dengan rumus (p−5)/4 atau (p−3)/4.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: p=5 → (5−5)/4 = 0; p=7 → (7−3)/4 = 1 ({1,2}); p=11 → (11−3)/4 = 2 ({3,4}, {4,5}); p=13 → (13−5)/4 = 2 ({3,4}, {9,10}); p=17 → (17−5)/4 = 3 ({1,2}, {8,9}, {15,16}). Latihan: daftar semua 4 pasangan QR berurutan pada mod 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil klasik elegan dari buku Burton dan Rosen.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan distribusi acak semu QR di dalam {1..p−1}. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan pasangan (12, 13) atau (p−1, 1) ke dalam pasangan berurutan (a, a+1) untuk 1 ≤ a ≤ p−2.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir non-residu kuadratik terkecil mod p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa non-residu kuadratik terkecil n_1(p) selalu sangat kecil (sering 2, 3, atau 5) pada prima kecil–menengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>n_1(p) selalu bilangan prima karena perkalian QR tetap QR</li>
    <li>Daftar n_1(p) untuk p = 3..31: 2, 2, 3, 2, 2, 3, 2, 5, 2, 3</li>
    <li>Mengapa n_1(p) = 2 tepat saat p ≡ 3, 5 (mod 8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Non-residu kuadratik terkecil n_1(p) modulo prima ganjil p selalu merupakan bilangan prima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji p mod 8: jika 3 atau 5, langsung n_1(p) = 2.</li>
    <li>Jika tidak, uji prima ganjil berikutnya (3, 5, 7, ...) menggunakan Kriteria Euler.</li>
    <li>Berhenti pada prima pertama yang menghasilkan −1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek p = 17: 2 ∈ QR, uji 3 → 3^8 ≡ −1 → n_1(17) = 3. Cek p = 23: 2, 3, 4 ∈ QR → uji 5 → n_1(23) = 5! Cek p = 71: 2, 3, 5 ∈ QR → n_1(71) = 7. Latihan: tentukan n_1(p) untuk p = 29, 31, 41, dan 47.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas teoritis asimtotik (Burgess / RH) berada jauh di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Observasi penting dalam teori bilangan komputasional. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji n = 4 atau n = 6 sebagai kandidat non-residu terkecil.</p>

  </details>

  <details>
  <summary><h3>E. Latihan estimasi rasio QR pada berbagai modulus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan proporsi residu tereduksi yang berupa QR untuk prima, pangkat dua, dan komposit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>m = 29 (prima → 50%)</li>
    <li>m = 32 (2^5 → 25%)</li>
    <li>m = 35 (5·7 → 25%)</li>
    <li>m = 105 (3·5·7 → 12,5%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin banyak faktor prima ganjil berbeda yang menyusun m, semakin kecil proporsi residu kuadratiknya (1/2^r).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan m.</li>
    <li>Hitung r (banyak prima ganjil berbeda).</li>
    <li>Terapkan faktor 1/2^r (dan tambahan 1/2 bila 8 | m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: m = 29 → 14/28 (50%); m = 35 → 6/24 (25%); m = 105 → 6/48 (12,5%); m = 120 = 8·3·5 → φ=32, QR tereduksi = 32 / (2·2·2) = 4 (12,5%)! Latihan: hitung cacah dan persentase QR tereduksi untuk m = 77 dan m = 165.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis blok estimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 16A–16B. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor tambahan 1/2 saat 8 membagi m.</p>

  </details>

</details>
<details>
<summary><h2>Bab 17: Residu kuadratik dan akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara mendalam sifat pasangan akar ±r pada x^2 ≡ a (mod p) serta menyambungkannya dengan pengangkatan akar ke p^2 dan p^k.</p>

  <details>
  <summary><h3>A. Pengangkatan akar kuadrat dari mod p ke mod p^2 (intuisi Hensel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara menaikkan satu solusi r dari x^2 ≡ a (mod p) menjadi solusi mod p^2 menggunakan satu langkah linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis x = r + k·p lalu kuadratkan mod p^2</li>
    <li>Diperoleh r^2 + 2rkp ≡ a (mod p^2)</li>
    <li>Bagi oleh p untuk memperoleh kongruensi linier 2rk ≡ (a − r^2)/p (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena p ganjil dan p ∤ r, maka gcd(2r, p) = 1 sehingga setiap solusi x^2 ≡ a (mod p) selalu terangkat secara unik menjadi satu solusi mod p^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai dari solusi r dengan r^2 ≡ a (mod p).</li>
    <li>Hitung t = (a − r^2) / p (pasti bilangan bulat!).</li>
    <li>Selesaikan 2rk ≡ t (mod p) dan bentuk solusi baru r_1 = r + k·p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Angkat r = 3 dari x^2 ≡ 2 (mod 7) (3^2 = 9 ≡ 2). t = (2−9)/7 = −1. Selesaikan 2(3)k ≡ −1 (mod 7) → 6k ≡ −1 ⇒ −k ≡ −1 ⇒ k = 1! Solusi mod 49: r_1 = 3 + 7 = 10 (cek: 10^2 = 100 = 2×49 + 2 ≡ 2!). Latihan: angkat r = 4 dari x^2 ≡ 2 (mod 7) ke mod 49.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar praktis Lemma Hensel; teori p-adik formal di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan solusi mod p (Bab 4) dengan pangkat prima. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.6: kongruensi modulo pangkat prima dan Lemma Hensel).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengangkat akar x^2 ≡ 1 (mod 2) ke mod 4 atau mod 8 dengan rumus sama (gagal karena 2r ≡ 0 mod 2!).</p>

  </details>

  <details>
  <summary><h3>B. Menaikkan dua solusi ke empat solusi pada m = p·q</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara menggabungkan akar mod p dan mod q lewat CRT untuk memperoleh keempat akar mod pq.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi tanda (+r_1, +r_2), (+r_1, −r_2), (−r_1, +r_2), (−r_1, −r_2)</li>
    <li>Contoh lengkap x^2 ≡ 4 (mod 15) → {2, 7, 8, 13}</li>
    <li>Sifat dua pasang berlawanan tanda (±x_1, ±x_2)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila a merupakan QR mod p sekaligus QR mod q (dua prima ganjil berbeda), maka x^2 ≡ a (mod pq) selalu memiliki tepat 4 solusi tak kongruen modulo pq.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selesaikan x^2 ≡ a (mod p) → ±r_1.</li>
    <li>Selesaikan x^2 ≡ a (mod q) → ±r_2.</li>
    <li>Gabungkan keempat pasangan tanda menggunakan CRT (Buku 08).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>x^2 ≡ 4 (mod 15): mod 3 → {1, 2}; mod 5 → {2, 3}. Kombinasi CRT: (1,2)→7; (2,3)→8; (2,2)→2; (1,3)→13. Solusi lengkap: {2, 7, 8, 13}! Latihan: temukan keempat solusi x^2 ≡ 1 (mod 21).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar langsung metode pemecahan komposit Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Buku 08 dan Buku 15. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencari dua solusi ±r lalu melewatkan dua solusi campuran tanda lainnya.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa mengetahui 4 solusi mod pq langsung memfaktorkan n = pq</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas gagasan kunci bahwa dua akar kuadrat tak trivial mod n = pq mengungkap faktor p dan q lewat gcd.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika x^2 ≡ y^2 (mod n) dan x ≢ ±y (mod n), maka gcd(x − y, n) adalah faktor sejati n!</li>
    <li>Contoh n = 15 dengan x = 2 dan y = 7: gcd(7 − 2, 15) = 5!</li>
    <li>Kaitan dengan kriptografi Rabin secara sekilas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila ditemukan dua akar x, y dari a mod n = pq yang bukan ± satu sama lain, maka gcd(x − y, n) dan gcd(x + y, n) langsung menghasilkan faktor prima p dan q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil dua solusi tak berpasangan x dan y (x + y ≠ n).</li>
    <li>Hitung gcd(|x − y|, n).</li>
    <li>Faktor lainnya adalah n / gcd(|x − y|, n).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 21: x = 1 dan y = 8 sama-sama memenuhi x^2 ≡ 1 (mod 21) dengan 8 ≢ ±1. Maka gcd(8 − 1, 21) = 7 dan gcd(8 + 1, 21) = 3! Latihan: faktorkan n = 35 memakai dua akar 1 dan 6 dari x^2 ≡ 1 (mod 35).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konseptual dasar; algoritma faktorisasi modern (QS/NFS) berada di cabang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa akar kuadrat mod komposit penting bagi kriptografi. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pasangan trivial x = 2 dan y = 13 pada mod 15 (gcd(11, 15) = 1 tidak memfaktorkan 15).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung akar kuadrat p ≡ 5 (mod 8) (catatan pengayaan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan rumus sederhana untuk kasus separuh dari prima p ≡ 1 (mod 4), yakni p ≡ 5 (mod 8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a ∈ QR_p pada p ≡ 5 (mod 8), maka a^{(p-1)/4} ≡ ±1 (mod p)</li>
    <li>Jika +1: x ≡ ±a^{(p+3)/8} (mod p)</li>
    <li>Jika −1: x ≡ ±2a·(4a)^{(p-5)/8} (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima p ≡ 5 (mod 8), akar kuadrat setiap a ∈ QR_p tetap dapat dihitung dengan rumus eksponensial tertutup tunggal tanpa tabel indeks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung v = a^{(p-1)/4} mod p.</li>
    <li>Jika v ≡ 1, ambil r = a^{(p+3)/8} mod p.</li>
    <li>Jika v ≡ −1, ambil r = 2a·(4a)^{(p-5)/8} mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek x^2 ≡ 3 (mod 13) (13 ≡ 5 mod 8, (13−1)/4 = 3): v = 3^3 = 27 ≡ +1! Maka r = 3^{(13+3)/8} = 3^2 = 9 → solusi {9, 4}! Cek x^2 ≡ 10 (mod 13): v = 10^3 ≡ (−3)^3 ≡ −1! Maka r = 20·(40)^1 ≡ 7·1 = 7 → solusi {7, 6}! Latihan: uji rumus pada x^2 ≡ 5 (mod 29).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus khusus p ≡ 5 (mod 8); kasus umum p ≡ 1 (mod 8) membutuhkan algoritma Tonelli–Shanks.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap elegan untuk rumus p ≡ 3 (mod 4) di Bab 4C. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memakai cabang rumus (p+3)/8 ketika v = −1.</p>

  </details>

  <details>
  <summary><h3>E. Latihan integrasi: angkat mod p^2 dan gabung CRT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penguasaan kedua teknik perluasan akar kuadrat dari prima ke pangkat prima dan komposit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Angkat akar x^2 ≡ 2 (mod 7) menjadi akar mod 49</li>
    <li>Gabung akar mod 5 dan mod 7 menjadi 4 akar mod 35</li>
    <li>Verifikasi seluruh akar dengan pengkuadratan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh solusi kuadratik modulo m komposit ganjil dapat dibangun sepenuhnya dari akar-akar modulo prima penyusunnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Selesaikan modulo tiap prima.</li>
    <li>Angkat ke p^k bila ada pangkat.</li>
    <li>Gabung via CRT.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 49, x^2 ≡ 2: {10, 39} (cek 10^2=100≡2, 39^2=1521=31×49+2≡2!). Mod 35, x^2 ≡ 4: mod 5 ({2,3}), mod 7 ({2,5}) → {2, 12, 23, 33}! Latihan: verifikasi keempat akar {2, 12, 23, 33} pada x^2 ≡ 4 (mod 35).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok teoretis dan komputasi sebelum studi kasus akhir Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 4 dan Bab 17. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi seluruh 4 akar mod 35 dengan menghitung x^2 mod 35.</p>

  </details>

</details>
<details>
<summary><h2>Bab 18: Kajian kasus tabel residu dua prima</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh isi Buku 15 lewat kajian kasus berdampingan dua prima berbeda kelas mod 8: p = 17 (≡ 1 mod 8) dan p = 23 (≡ 7 mod 8), lalu membuka jalan ke Buku 16 (Simbol Legendre).</p>

  <details>
  <summary><h3>A. Tahap 1: pemetaan profil mod 4, mod 8, dan dua suplemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan sifat struktural dasar kedua prima studi kasus sebelum menghitung daftar lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>p = 17: 17 ≡ 1 (mod 4) dan 17 ≡ 1 (mod 8) → −1, 2, −2 semuanya QR</li>
    <li>p = 23: 23 ≡ 3 (mod 4) dan 23 ≡ 7 (mod 8) → −1 dan −2 QNR, sedangkan 2 QR</li>
    <li>Jumlah QR masing-masing: 8 buah (mod 17) dan 11 buah (mod 23)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan p = 17 dan p = 23 memperlihatkan secara kontras seluruh perbedaan antara prima kelas 1 (mod 8) dan prima kelas 7 (mod 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung p mod 4 dan p mod 8 untuk kedua prima.</li>
    <li>Tentukan status −1, 2, −2 memakai Suplemen 1 dan 2.</li>
    <li>Tentukan ukuran |QR_p| = (p−1)/2.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil: p=17 (|QR|=8, −1:+, 2:+, −2:+, simetris); p=23 (|QR|=11, −1:−, 2:+, −2:−, anti-simetris). Latihan: susun profil serupa untuk pasangan kontras p = 13 (≡ 5 mod 8) dan p = 19 (≡ 3 mod 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah pembuka proyek akhir Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 7, 8, dan 11A. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis status −2 pada p = 23 sebagai +1 karena hanya melihat 2 ∈ QR.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2: menyusun dan mengaudit tabel QR/QNR lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar terurut QR, QNR, dan tiga uji invarian untuk p = 17 dan p = 23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>QR_17 = {1, 2, 4, 8, 9, 13, 15, 16} (jumlah 68 = 4×17)</li>
    <li>QR_23 = {1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18} (jumlah 92 = 4×23)</li>
    <li>Cek simetri cermin pada p = 17 dan anti-simetri pada p = 23</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 8 entri mod 17 dan 11 entri mod 23 terverifikasi bebas galat melalui invarian cacah, jumlah mod p, dan paritas mod 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung kuadrat 1..8 mod 17 dan 1..11 mod 23.</li>
    <li>Urutkan keduanya.</li>
    <li>Jalankan tiga uji invarian.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit p = 17: 1+16=17, 2+15=17, 4+13=17, 8+9=17 → total 68 ≡ 0 (mod 17)! Audit p = 23: pasangan (1,22), (2,21), (3,20), ..., (11,12) selalu berisi tepat satu QR → total 92 ≡ 0 (mod 23)! Latihan: verifikasi daftar QNR_17 dan QNR_23 dengan menghitung jumlahnya masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Data acuan penuh untuk Tahap 3 dan 4.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 2 dan 11B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 3 (Subbab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan bahwa jumlah QNR pada p ≥ 5 juga selalu habis dibagi p.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3: verifikasi silang dengan Kriteria Euler dan pasangan akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan seluruh pasangan akar kuadrat pada kedua prima menggunakan metode paling cocok untuk masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mod 17 (≡ 1 mod 8): memakai tabel indeks g = 3 dari Buku 13 Bab 18</li>
    <li>Mod 23 (≡ 7 mod 8): memakai rumus tertutup r = a^6 mod 23 (Bab 4C)</li>
    <li>Uji satu kasus QNR pada masing-masing prima</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan dua strategi berbeda membuktikan konsistensi penuh antara definisi langsung, indeks, rumus tertutup, dan Kriteria Euler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ambil tiga sampel QR pada mod 17 dan mod 23.</li>
    <li>Hitung akar memakai indeks (mod 17) dan a^{(p+1)/4} (mod 23).</li>
    <li>Uji balik r^2 mod p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 17: x^2≡2 → {6,11}; x^2≡8 → {5,12}; x^2≡15 → {7,10}. Mod 23: x^2≡2 → {5,18}; x^2≡3 → {7,16}; x^2≡12 → {9,14}. Cek: 5^2=25≡2 (23), 7^2=49≡3 (23), 9^2=81≡12 (23)! Latihan: buktikan x^2 ≡ 5 (mod 17) dan x^2 ≡ 5 (mod 23) keduanya tidak punya solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi penuh Bab 4, 5, 6, dan Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak keterampilan komputasi Buku 15. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus a^{(p+1)/4} pada mod 17 (tidak terdefinisi karena 18 tidak habis dibagi 4!).</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4: pengamatan resiprositas awal antara 17 dan 23</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara langsung status 17 mod 23 dan status 23 mod 17 sebagai pratinjau memikat Hukum Resiprokusi Kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>23 ≡ 6 (mod 17) → apakah 6 ∈ QR_17? Tidak! (QNR)</li>
    <li>17 ∈ QR_23? Tidak! (lihat daftar QR_23: 17 tidak ada → QNR!)</li>
    <li>Pola sama: (17/23) = (23/17) = −1 karena 17 ≡ 1 (mod 4)!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status kuadratik 23 mod 17 dan 17 mod 23 ternyata identik (−1), memberi petunjuk pertama menuju Hukum Resiprokusi Kuadratik Gauss.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Reduksi 23 mod 17 (= 6) dan cek pada tabel QR_17.</li>
    <li>Cek 17 pada tabel QR_23.</li>
    <li>Bandingkan kedua hasilnya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pasangan lain: 13 dan 17 → 17 ≡ 4 (QR_13) dan 13 ∈ QR_17 (keduanya +1!). Uji 11 dan 19 (keduanya ≡ 3 mod 4) → 19 ≡ 8 ∈ QNR_11 dan 11 ∈ QR_19 (berlawanan tanda!). Latihan: bandingkan status 7 mod 11 dan 11 mod 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau langsung; pernyataan dan pembuktian penuh Hukum Resiprokusi ada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual paling kuat ke Buku 16 dan 17. Sumber: Burton (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan status p mod q selalu sama dengan q mod p tanpa memperhatikan syarat minimal satu ≡ 1 (mod 4).</p>

  </details>

  <details>
  <summary><h3>E. Tahap 5: arsip hasil dan jembatan ke Buku 16 (Simbol Legendre)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 15 dengan rangkuman capaian dan memperkenalkan notasi ringkas (a/p) sebagai pembuka Buku 16.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan lima kompetensi inti Buku 15</li>
    <li>Mengapa menulis 'status Euler(a)' berulang kali tidak praktis</li>
    <li>Pengenalan notasi (a/p) ∈ {−1, 0, +1}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi Simbol Legendre (a/p) meringkas seluruh konsep Kriteria Euler Buku 15 ke dalam satu lambang aljabar yang elegan dan mudah dimanipulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Arsipkan tabel terverifikasi p = 17 dan p = 23.</li>
    <li>Ganti istilah 'status Euler(a) mod p' dengan (a/p).</li>
    <li>Lanjutkan estafet ke Buku 16 (<em>Simbol Legendre dan Sifatnya</em>).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam notasi Buku 16, seluruh isi Bab 7 dan 8 cukup ditulis dalam dua baris: (−1/p) = (−1)^{(p-1)/2} dan (2/p) = (−1)^{(p^2-1)/8}. Status: Buku 15 siap melangkah ke Buku 16 (<em>Simbol Legendre dan Sifatnya</em>). Latihan: tuliskan hasil Bab 18D dalam notasi (17/23) dan (23/17).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 15; sifat formal dan latihan simbol Legendre sepenuhnya berada di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke Buku 16 dalam Rumpun 04. Sumber: Rosen (2011), Bab 9 (Subbab 9.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira simbol (a/p) adalah pecahan biasa a dibagi p (padahal selalu bernilai −1, 0, atau +1).</p>

  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill. (Bab 9, Subbab 9.1: <em>Euler's Criterion</em>).</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: Wiley. (Bab 3, Subbab 3.1: <em>Quadratic Residues</em>).</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Edisi ke-6). Boston: Addison-Wesley. (Bab 9, Subbab 9.1: <em>Quadratic Residues</em>).</li>
</ol>
