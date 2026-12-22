<h1>Persamaan Kongruensi Linier dan Penyelesaiannya</h1>

<p>Cetak biru ini merancang buku <strong>Persamaan Kongruensi Linier dan Penyelesaiannya</strong> (Buku 07, Cabang 12. Teori Bilangan, Rumpun 02. Kongruensi dan Teorema Sisa). Buku ini menguraikan secara sistematis penyelesaian persamaan kongruensi linier ax ≡ b (mod m): syarat keberadaan solusi (gcd(a, m) | b), pembuktian tepat d solusi tak kongruen, metode invers perkalian, algoritma Euclid Diperluas (substitusi mundur dan tabel maju), reduksi modulus, sistem dua kongruensi sederhana, tafsiran rentang sisa, kesetaraan Diophantine linier, aplikasi sandi afin dan jadwal siklik, daftar kesalahan umum, latihan terpadu, serta kajian kasus jadwal perawatan berkala pabrik.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Sifat dasar kongruensi, SRL/SRT, dan ciri habis-bagi berada pada Buku 06. Sistem kongruensi linier umum (k ≥ 3) dan Teorema Sisa Tiongkok berada pada Buku 08. Teorema Fermat, Euler, dan fungsi aritmetik berada pada Rumpun 03.</p>

<h2>Daftar Bab Buku 07</h2>
<ol>
<li>Bab 1: Gagasan persamaan kongruensi linier (6 subbab)</li>
<li>Bab 2: Syarat solusi ada (5 subbab)</li>
<li>Bab 3: Banyak solusi (5 subbab)</li>
<li>Bab 4: Menyelesaikan dengan invers (6 subbab)</li>
<li>Bab 5: Menyelesaikan dengan Euclid (5 subbab)</li>
<li>Bab 6: Menyelesaikan dengan penyederhanaan modulus (5 subbab)</li>
<li>Bab 7: Sistem dua kongruensi sederhana (6 subbab)</li>
<li>Bab 8: Tafsiran solusi pada rentang sisa (5 subbab)</li>
<li>Bab 9: Kongruensi linier dan Diophantine (5 subbab)</li>
<li>Bab 10: Penerapan pada sisa pembagian berulang (5 subbab)</li>
<li>Bab 11: Tabel langkah penyelesaian (5 subbab)</li>
<li>Bab 12: Kesalahan umum kongruensi linier (5 subbab)</li>
<li>Bab 13: Latihan FPB satu (6 subbab)</li>
<li>Bab 14: Latihan FPB lebih dari satu (5 subbab)</li>
<li>Bab 15: Soal cerita pembagian bersisa tetap (5 subbab)</li>
<li>Bab 16: Menaksir banyak solusi (5 subbab)</li>
<li>Bab 17: Kongruensi dan pengulangan sisa (5 subbab)</li>
<li>Bab 18: Kajian kasus sisa pembagian jadwal berkala (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan persamaan kongruensi linier</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini merumuskan persamaan kongruensi linier ax ≡ b (mod m) sebagai masalah mencari seluruh kelas residu x ∈ {0, 1, ..., m−1} yang memenuhi syarat keterbagian m | (ax − b).</p>

  <details>
  <summary><h3>A. Bentuk baku ax ≡ b (mod m) dan arti solusinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan solusi bilangan bulat tunggal dari solusi kelas residu tidak kongruen modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku: a, b ∈ ℤ, m ≥ 1, peubah x</li>
    <li>Dua solusi dianggap sama bila saling kongruen mod m</li>
    <li>Reduksi awal koefisien a dan b modulo m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan kongruensi linier satu peubah berbentuk a·x ≡ b (mod m). Bilangan bulat x_0 adalah solusi bila m | (a·x_0 − b); seluruh kelas [x_0]_m dianggap satu solusi mod m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi koefisien a dan b ke residu terkecil [0, m−1] sebelum mencari solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3x ≡ 1 (mod 7): x_0 = 5 adalah solusi karena 3(5) − 1 = 14 habis dibagi 7. Angka 12, 19, dan −2 semuanya termasuk kelas [5]_7 sehingga dihitung sebagai satu solusi mod 7. Latihan: uji apakah x = 4 merupakan solusi dari 5x ≡ 6 (mod 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kongruensi linier satu peubah; sistem multi-kongruensi umum berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep kongruensi Buku 06 menuju pemecahan persamaan. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mendaftar 5, 12, 19, dan 26 sebagai empat solusi berbeda untuk 3x ≡ 1 (mod 7).</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan persamaan linier biasa vs. kongruensi linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan jumlah solusi ax = b di ℝ (selalu 1 jika a ≠ 0) dengan ax ≡ b (mod m) di ℤ_m (bisa 0, 1, atau d solusi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak boleh membagi langsung dengan pecahan b/a</li>
    <li>Ketiadaan solusi mungkin terjadi walau a ≠ 0</li>
    <li>Munculnya banyak solusi berbeda mod m saat gcd(a, m) &gt; 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam aritmetika modulo, 'pembagian' oleh a hanya terdefinisi bila gcd(a, m) = 1; akibatnya persamaan ax ≡ b (mod m) dapat tidak punya solusi atau punya banyak solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menulis x = b/a sebagai jawaban akhir; ubah menjadi perkalian dengan invers atau reduksi FPB.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℝ, 2x = 3 punya solusi x = 1,5. Di mod 6, 2x ≡ 3 (mod 6) TIDAK punya solusi karena 2x selalu genap sedangkan 3 ganjil! Latihan: bandingkan 4x ≡ 2 (mod 6) di ℝ vs. di mod 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan sifat linier dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat keberadaan solusi di Bab 2. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis solusi 3x ≡ 2 (mod 5) sebagai x = 2/3 alih-alih x ≡ 4 (mod 5).</p>

  </details>

  <details>
  <summary><h3>C. Uji coba langsung pada modulus kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kongruensi bermodulus kecil (m ≤ 10) dengan menguji seluruh wakil SRL {0, 1, ..., m−1}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi seluruh m kandidat residu</li>
    <li>Pencatatan himpunan solusi lengkap di [0, m−1]</li>
    <li>Pengetahuan bahwa uji penuh menjadi lambat saat m besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena semua solusi mod m berada dalam {0, 1, ..., m−1}, pemeriksaan menyeluruh selalu pasti menemukan semua solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel dua baris (x dan ax mod m) lalu tandai seluruh kolom yang menghasilkan b mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2x ≡ 4 (mod 6), uji x=0..5: 2x mod 6 = [0, 2, 4, 0, 2, 4]. Kolom bernilai 4 adalah x = 2 dan x = 5 → tepat 2 solusi mod 6! Latihan: selesaikan 3x ≡ 3 (mod 6) lewat tabel penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktis hanya untuk m ≤ 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi konkret sebelum teori formal Bab 2–3. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti segera setelah menemukan satu solusi x = 2 tanpa memeriksa kandidat tersisa x = 3, 4, 5.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk setara sebagai persamaan Diophantine ax − my = b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan persamaan kongruensi ax ≡ b (mod m) menjadi persamaan bulat ax − my = b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>m | (ax − b) ⇔ ada y ∈ ℤ sehingga ax − b = my</li>
    <li>Penulisan ulang ax + m(−y) = b</li>
    <li>Hubungan langsung dengan Teorema Bézout</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan ax ≡ b (mod m) ekuivalen penuh dengan mencari semua bilangan bulat x (dan y) yang memenuhi ax − my = b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan kelipatan m ke ruas kiri dengan variabel y untuk membentuk persamaan Diophantine linier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kongruensi 7x ≡ 3 (mod 10) ekuivalen dengan 7x − 10y = 3. Salah satu pasangan bulatnya adalah (x, y) = (9, 6) karena 63 − 60 = 3, sehingga x ≡ 9 (mod 10)! Latihan: ubah 11x ≡ 4 (mod 15) menjadi persamaan Diophantine.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum Diophantine nonlinear berada pada Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 langsung dengan Bab 9 dan Rumpun 05. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan tanda negatif atau mengganti variabel y menjadi x yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mereduksi koefisien a dan b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan berkoefisien besar atau negatif menjadi bentuk baku dengan 0 ≤ a, b &lt; m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi a → a mod m</li>
    <li>Reduksi b → b mod m</li>
    <li>Kasus khusus bila a ≡ 0 (mod m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena a ≡ a' dan b ≡ b' (mod m), persamaan ax ≡ b (mod m) memiliki himpunan solusi identik dengan a'x ≡ b' (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi koefisien a dan b sebelum menghitung FPB atau mencari invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 23x ≡ −14 (mod 7) langsung disederhanakan menjadi 2x ≡ 0 (mod 7) → x ≡ 0 (mod 7)! Sementara 14x ≡ 5 (mod 7) menjadi 0x ≡ 5 (mod 7) → tanpa solusi. Latihan: sederhanakan 37x ≡ −19 (mod 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan prapemrosesan persamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat dasar Buku 06 Bab 2. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa bila a ≡ 0 dan b ≡ 0 (mod m), semua m kelas residu menjadi solusi.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa hubungan kasus khusus a ≡ 0 (mod m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dua hasil ekstrem ketika koefisien x habis dibagi modulus m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>0x ≡ 0 (mod m): memiliki tepat m solusi (seluruh ℤ_m)</li>
    <li>0x ≡ b (mod m) dengan b ≢ 0: tidak punya solusi</li>
    <li>Kesesuaian dengan aturan d = gcd(0, m) = m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat a ≡ 0 (mod m), FPB(a, m) = m. Syarat m | b terpenuhi hanya bila b ≡ 0 (mod m), memberi tepat m solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sisa b mod m kapan pun a merupakan kelipatan m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 12x ≡ 24 (mod 6) menjadi 0x ≡ 0 (mod 6) → seluruh {0, 1, 2, 3, 4, 5} adalah solusi. Sebaliknya 12x ≡ 15 (mod 6) menjadi 0x ≡ 3 (mod 6) → tidak punya solusi. Latihan: evaluasi 15x ≡ 30 (mod 5) dan 15x ≡ 2 (mod 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus degenerat linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 sebelum teorema utama keberadaan solusi Bab 2. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'tidak ada solusi' pada 12x ≡ 24 (mod 6) karena mengira koefisien 0 selalu gagal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Syarat solusi ada</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan kriteria tunggal keberadaan solusi persamaan kongruensi linier: ax ≡ b (mod m) punya solusi jika dan hanya jika d = gcd(a, m) membagi habis b.</p>

  <details>
  <summary><h3>A. Bukti teorema d = gcd(a, m) | b (dua arah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan arah perlu (solusi ada ⇒ d | b) dan arah cukup (d | b ⇒ solusi ada) memakai identitas Bézout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah perlu: d | a dan d | m ⇒ d | (ax − my) = b</li>
    <li>Arah cukup: Bézout as + mt = d, kalikan b/d</li>
    <li>Kesimpulan satu baris: solusi ada ⇔ gcd(a, m) | b</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema: Kongruensi linier ax ≡ b (mod m) memiliki solusi jika dan hanya jika d = gcd(a, m) membagi habis b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pertama sebelum menyelesaikan persamaan apa pun: hitung d = gcd(a, m) lalu cek apakah b mod d = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 10 (mod 14): d = gcd(6, 14) = 2. Karena 2 | 10, solusi ADA! Pada 6x ≡ 9 (mod 14): karena 2 ∤ 9, TIDAK ADA solusi. Latihan: tentukan apakah 15x ≡ 25 (mod 35) dan 15x ≡ 21 (mod 35) punya solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus kongruensi linier satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang keputusan pertama di seluruh Bab 3–18. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang waktu mencari solusi memakai Euclid padahal sejak awal gcd(a, m) tidak membagi b.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung FPB cepat menggunakan algoritma Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma Euclid untuk menentukan d = gcd(a, m) pada angka besar sebelum menguji d | b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pembagian berulang m = q_1 a + r_1, ...</li>
    <li>Sisa tak nol terakhir adalah d = gcd(a, m)</li>
    <li>Kebutuhan verifikasi pembagian b oleh d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Euclid menghitung gcd(a, m) dalam waktu logaritmik tanpa perlu memfaktorkan prima kedua bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pembagian berulang hingga sisa 0, lalu periksa d | b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek apakah 84x ≡ 42 (mod 130) punya solusi: 130 = 1(84)+46; 84 = 1(46)+38; 46 = 1(38)+8; 38 = 4(8)+6; 8 = 1(6)+2; 6 = 3(2)+0 → d = 2. Karena 2 | 42, solusi ADA! Latihan: uji keberadaan solusi 91x ≡ 21 (mod 143).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perpanjangan mundur Euclid untuk mencari x berada di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan algoritma Euclid Buku 01–02 ke Bab 2. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menganggap sisa terakhir 0 sebagai FPB (seharusnya sisa tak nol tepat sebelumnya).</p>

  </details>

  <details>
  <summary><h3>C. Kasus terjamin: gcd(a, m) = 1 dan modulus prima p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kongruensi selalu memiliki solusi ketika gcd(a, m) = 1 (khususnya saat m = p prima dan p ∤ a).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>d = 1 membagi setiap bilangan bulat b</li>
    <li>Selalu ada tepat 1 solusi unik modulo m</li>
    <li>Pengenalan singkat invers a^{-1} mod m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila gcd(a, m) = 1, maka 1 | b selalu benar untuk semua b ∈ ℤ, sehingga ax ≡ b (mod m) selalu punya solusi unik modulo m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada modulus prima p dengan a ≢ 0 (mod p), langsung pastikan tepat satu solusi ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 17 bilangan prima dan 17 ∤ 5, persamaan 5x ≡ 12 (mod 17) dijamin memiliki tepat satu solusi unik di [0, 16]. Latihan: cek apakah 14x ≡ 9 (mod 25) dijamin punya solusi unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar menuju Bab 4 (metode invers).</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan keberadaan invers SRT Buku 06 Bab 5C. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira modulus prima menjamin solusi unik bahkan saat a merupakan kelipatan p (misal 17x ≡ 3 mod 17).</p>

  </details>

  <details>
  <summary><h3>D. Menjelaskan ketiadaan solusi lewat paritas atau faktor bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan bukti ringkas satu kalimat mengapa suatu persamaan tidak memiliki solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti paritas: ruas kiri genap, ruas kanan ganjil (mod 2)</li>
    <li>Bukti faktor p: p | a dan p | m tetapi p ∤ b</li>
    <li>Contoh 4x ≡ 7 (mod 12)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penjelasan kontradiksi mod d langsung membuktikan tidak ada bilangan bulat x yang dapat memenuhi persamaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis: 'Andaikan ada solusi x, maka m | (ax−b). Karena d | m dan d | a, haruslah d | b — kontradiksi!'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4x ≡ 7 (mod 12): d = gcd(4, 12) = 4; karena 4 ∤ 7 (bahkan 2 ∤ 7), mustahil ada solusi! Latihan: tulis bukti satu kalimat mengapa 9x ≡ 10 (mod 15) tidak memiliki solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kontradiksi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih penulisan argumen formal Buku 07. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya berkata 'sudah dicoba semua dan tidak ketemu' tanpa merujuk syarat gcd(a, m) ∤ b.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menyaring lima persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keberadaan solusi lima persamaan kongruensi tanpa mencari nilai x terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung d = gcd(a, m) masing-masing</li>
    <li>Tentukan Ya (d | b) atau Tidak (d ∤ b)</li>
    <li>Catat jumlah solusi yang diharapkan (0 atau d)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyaringan cepat menghemat waktu besar pada soal ujian maupun aplikasi praktis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan tabel 4 kolom: Persamaan, d = gcd(a,m), Cek d | b, Status Solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6x ≡ 15 (mod 21) → d=3, 3 | 15 → Ya (3 solusi); 6x ≡ 14 (mod 21) → d=3, 3 ∤ 14 → Tidak (0 solusi). Latihan: uji 10x ≡ 16 (mod 24), 12x ≡ 18 (mod 30), dan 7x ≡ 1 (mod 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penyaringan cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum pembuktian jumlah solusi tepat di Bab 3. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar cek d | b menjadi b | d.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Banyak solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan bahwa jika d = gcd(a, m) membagi b, maka ax ≡ b (mod m) memiliki tepat d solusi tidak kongruen modulo m yang tersusun membentuk barisan aritmetika berjarak m/d.</p>

  <details>
  <summary><h3>A. Rumus tepat d solusi tidak kongruen mod m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan dan ketunggalan d solusi x_k = x_0 + k·(m/d) untuk k = 0, 1, ..., d − 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari satu solusi khusus x_0, bangun keluarga x_0 + k(m/d)</li>
    <li>Bukti seluruh d nilai saling tak kongruen mod m</li>
    <li>Bukti setiap solusi lain kongruen dengan salah satunya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = gcd(a, m) | b dan x_0 adalah satu solusi khusus dari ax ≡ b (mod m), maka himpunan lengkap solusi mod m adalah x_k ≡ x_0 + k·(m/d) (mod m) untuk k = 0, 1, ..., d − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu solusi dasar x_0 pada persamaan tereduksi modulo m/d, lalu tambahkan kelipatan m/d sebanyak d − 1 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 12 (mod 9): d = 3, m/d = 3, x_0 = 2. Ketiga solusi tak kongruen mod 9 adalah: x_0 = 2, x_1 = 2+3 = 5, x_2 = 2+6 = 8. Latihan: daftarkan semua solusi dari 10x ≡ 5 (mod 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh solusi dihitung sebagai kelas residu berbeda mod m.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan teorema Bab 2A. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kelipatan d (bukan m/d!) saat membangkitkan solusi berikutnya.</p>

  </details>

  <details>
  <summary><h3>B. Menafsirkan solusi unik mod m/d vs. d solusi mod m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa satu solusi tunggal modulo m/d tepat terpecah menjadi d solusi berbeda modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat: (a/d)x ≡ (b/d) (mod m/d) selalu punya FPB = 1</li>
    <li>Setiap 1 kelas [x_0]_{m/d} terpecah tepat menjadi d kelas [x_0 + k·m/d]_m</li>
    <li>Hubungan visual pada lingkaran jam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kelas residu modulo m/d berisi tepat d kelas residu berbeda modulo m karena indeks [m/(m/d)] = d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda bintang untuk menulis solusi ringkas x ≡ x_0 (mod m/d) lalu jabarkan menjadi daftar mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solusi ringkas 4x ≡ 8 (mod 12) adalah x ≡ 2 (mod 3). Di modulo 12, kelas [2]_3 terpecah menjadi tepat 4 kelas: {2, 5, 8, 11} (mod 12). Latihan: pecahkan kelas [1]_4 menjadi kelas-kelas residu modulo 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi pengelompokan solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 1F dengan penyelesaian Bab 6. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hanya 'x ≡ 2 (mod 3)' padahal soal meminta seluruh solusi tidak kongruen modulo 12.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur semua solusi jatuh ke rentang [0, m−1]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyastikan seluruh d solusi yang dihasilkan berada di dalam interval kanonik {0, 1, ..., m−1}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil x_0 = residu terkecil di [0, m/d − 1]</li>
    <li>Tambahkan m/d berturut-turut untuk k = 0..d−1</li>
    <li>Otomatis seluruh x_k terurut menaik dan &lt; m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila x_0 dipilih di [0, m/d − 1], maka untuk k = d − 1 berlaku x_{d−1} = x_0 + (d−1)(m/d) ≤ (m/d − 1) + m − m/d = m − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi x_0 modulo m/d terlebih dulu sebelum menambahkan k·(m/d).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 6x ≡ 18 (mod 15), x_0 ≡ 3 (mod 5) sudah di [0, 4]. Tambahkan m/d = 5 berturut-turut: {3, 8, 13} (semuanya rapi di [0, 14]!). Latihan: rapikan solusi x_0 = −1 (mod 6) menjadi tiga solusi di [0, 17].</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penyajian jawaban kanonik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan rentang sisa Bab 8. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil yang melebihi m atau masih negatif.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jumlah solusi pada rentang lebih besar dari m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan banyaknya solusi x ∈ [A, B] ketika interval pencarian lebih panjang daripada satu periode m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah solusi ≈ d · (B − A + 1) / m</li>
    <li>Metode tepat: hitung k bulat dengan A ≤ x_0 + k(m/d) ≤ B</li>
    <li>Pentingnya tidak salah ±1 di ujung batas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena seluruh solusi berjarak seragam s = m/d, banyaknya solusi di [A, B] adalah jumlah bilangan bulat k pada selang [(A − x_0)/s, (B − x_0)/s].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan pertidaksamaan A ≤ x_0 + k·s ≤ B untuk k bulat lalu hitung k_max − k_min + 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 12 (mod 9) (jarak s = 3, x_0 = 2), banyak solusi di [1, 50]: 1 ≤ 2+3k ≤ 50 → −0,33 ≤ k ≤ 16 → k ∈ {0..16} → <strong>17 solusi</strong>! Latihan: hitung banyak solusi 4x ≡ 8 (mod 12) pada [10, 100].</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan barisan aritmetika dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 16 tentang menaksir banyak solusi. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selalu tepat 17 = ⌊50/3⌋ tanpa memeriksa ujung bawah dan atas.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mendaftar seluruh solusi mod m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari d dan mendaftar seluruh d solusi di [0, m−1] dari satu solusi dasar yang diberikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>15x ≡ 10 (mod 25) dengan x_0 = 4</li>
    <li>8x ≡ 12 (mod 20) dengan x_0 = 4</li>
    <li>Verifikasi seluruh solusi lewat substitusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan memastikan pembangkitan solusi tidak pernah melewatkan atau menduplikasi satu kelas residu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(a, m) dan s = m/d, lalu daftar x_0, x_0+s, ..., x_0+(d−1)s mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>15x ≡ 10 (mod 25): d=5, s=5, x_0=4 → <strong>{4, 9, 14, 19, 24}</strong>. 8x ≡ 12 (mod 20): d=4, s=5, x_0=4 → <strong>{4, 9, 14, 19}</strong>. Latihan: cek substitusi x = 19 pada persamaan kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pembangkitan solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebelum metode invers Bab 4. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung nilai s = m/d karena tertukar membagi dengan b atau d.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Menyelesaikan dengan invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konsep invers perkalian modulo m (a^{-1} mod m), syarat keberadaannya (gcd(a, m) = 1), serta cara memakainya untuk menyelesaikan ax ≡ b (mod m) secara langsung.</p>

  <details>
  <summary><h3>A. Definisi dan ketunggalan invers ā mod m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika gcd(a, m) = 1, terdapat tepat satu invers a^{-1} ∈ {1, ..., m−1} sehingga a·a^{-1} ≡ 1 (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak keberadaan: gcd(a, m) = 1</li>
    <li>Bukti ketunggalan memakai sifat transitif/pencoretan</li>
    <li>Notasi ā atau a^{-1} (bukan pecahan 1/a!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat ā disebut invers perkalian dari a modulo m jika a·ā ≡ 1 (mod m). Invers ini ada dan unik modulo m tepat ketika gcd(a, m) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menulis 1/a sebagai bilangan bulat; tulis ā atau a^{-1} (mod m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di mod 7: invers 3 adalah 5 karena 3×5 = 15 ≡ 1 (mod 7); invers 2 adalah 4; invers 6 adalah 6 sendiri! Di mod 6: angka 2, 3, dan 4 tidak punya invers karena FPB-nya dengan 6 lebih dari 1. Latihan: cari invers dari 5 mod 12 dan 7 mod 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus bilangan bulat relatif prima terhadap m.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung SRT Buku 06 Bab 5C ke penyelesaian persamaan. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap invers modulo selalu unik untuk semua bilangan tak nol (gagal pada modulus komposit!).</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan ax ≡ b (mod m) dengan mengalikan ā</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalikan kedua ruas kongruensi dengan invers ā untuk langsung mengisolasi x ≡ ā·b (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ā·(ax) ≡ ā·b ⇒ 1·x ≡ ā·b (mod m)</li>
    <li>Verifikasi akhir a·(āb) ≡ b (mod m)</li>
    <li>Kelebihan saat b berubah tetapi a dan m tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila gcd(a, m) = 1 dan ā diketahui, seluruh persamaan ax ≡ b (mod m) langsung terpecahkan oleh x ≡ ā·b (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ā satu kali → kalikan b → reduksi mod m → cek balik ke persamaan asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 3x ≡ 4 (mod 7): karena 3^{-1} ≡ 5 (mod 7), kalikan kedua ruas dengan 5 → x ≡ 5×4 = 20 ≡ <strong>6</strong> (mod 7). Cek: 3(6) = 18 ≡ 4 (mod 7)! Latihan: gunakan invers yang sama untuk menyelesaikan 3x ≡ 2 (mod 7) dan 3x ≡ 5 (mod 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk gcd(a, m) = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur paling cepat untuk sistem kecil. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan ruas kiri dengan ā dan lupa mengalikan ruas kanan b.</p>

  </details>

  <details>
  <summary><h3>C. Trik mencari invers cepat pada modulus kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan penambahan kelipatan m pada 1: mencari k kecil sehingga m | (1 + k·m) habis dibagi a.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji (1 + m), (1 + 2m), (1 + 3m), ... hingga habis dibagi a</li>
    <li>Contoh untuk 3 mod 11: 1+11=12, 12/3 = 4!</li>
    <li>Penghematan waktu dibanding Euclid penuh saat a kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Invers a mod m adalah bilangan bulat positif x sedemikian hingga a·x = 1 + k·m untuk suatu k ≥ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila a kecil (a ≤ 7), uji nilai k = 1, 2, ..., a−1 hingga (1 + km) habis dibagi a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari 3^{-1} mod 14: k=1 → 15 habis dibagi 3 → <strong>5</strong>! Cari 5^{-1} mod 13: k=1→14, k=2→27, k=3→40 habis dibagi 5 → <strong>8</strong>! Latihan: cari 4^{-1} mod 15 dan 6^{-1} mod 19 dengan trik ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktis bila a atau m kecil; untuk angka besar pakai Bab 5 (Euclid).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kecepatan hitung mental sebelum Bab 5. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji k terus hingga jauh melewati a tanpa mengecek apakah gcd(a, m) = 1.</p>

  </details>

  <details>
  <summary><h3>D. Invers elemen khusus: −1 dan faktorisasi sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali sifat bahwa (m − 1)^{-1} ≡ m − 1 (mod m) serta invers hasil kali (ab)^{-1} ≡ b^{-1} a^{-1} (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>(−1)(−1) = 1 ⇒ −1 selalu invers bagi dirinya sendiri</li>
    <li>Jika a·b ≡ 1 maka b juga invers a</li>
    <li>Kegunaan invers dari (m+1)/2 untuk angka 2 pada m ganjil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap modulus ganjil m, invers dari 2 selalu tepat <strong>(m + 1)/2</strong> karena 2·[(m+1)/2] = m + 1 ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hafalkan dua rumus cepat: (−1)^{-1} ≡ −1 dan (2)^{-1} ≡ (m+1)/2 (khusus m ganjil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Invers 2 mod 17 adalah (17+1)/2 = <strong>9</strong> (cek: 2×9 = 18 ≡ 1). Invers 2 mod 101 adalah <strong>51</strong>. Latihan: cari invers 2 mod 29 dan invers 28 mod 29.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat invers khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jalan pintas hebat pada latihan Bab 13. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai rumus (m+1)/2 untuk mencari invers 2 pada modulus genap.</p>

  </details>

  <details>
  <summary><h3>E. Daftar invers pada modulus prima kecil (p = 7, 11, 13)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pasangan saling invers pada ℤ_7*, ℤ_11*, dan ℤ_13* sebagai referensi latihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap p prima punya tepat dua elemen self-inverse: 1 dan p−1</li>
    <li>Sisa (p − 3)/2 pasang saling invers</li>
    <li>Kaitan indah dengan (p−1)! ≡ −1 (mod p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam ℤ_p*, hanya 1 dan −1 yang memenuhi x² ≡ 1 (mod p); seluruh elemen lain berpasangan unik dengan inversnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan elemen secara menyeluruh hingga semua p − 1 anggota tercakup tepat sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di ℤ_{11}*: (1), (10), (2,6), (3,4), (5,9), (7,8). Cek: 2×6=12≡1, 3×4=12≡1, 5×9=45≡1, 7×8=56≡1! Latihan: susun seluruh pasangan invers di ℤ_{13}*.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan cepat; bukti penuh Teorema Wilson berada di Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 6B Buku 06. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa elemen 1 dan p−1 merupakan invers bagi dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kebenaran invers dengan satu perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Selalu mengalikan a × ā mod m untuk memastikan hasil akhir tepat 1 sebelum memakainya di persamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji tunggal: (a·ā) mod m = 1</li>
    <li>Pencegahan salah tanda minus (misal −3 ≡ m − 3)</li>
    <li>Konversi akhir ke rentang [1, m−1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Invers yang salah akan merusak seluruh solusi persamaan; satu kali cek perkalian menjamin akurasi 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan a dengan ā lalu kurangi 1; pastikan hasilnya habis dibagi m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh 7^{-1} ≡ −3 (mod 22), cek 7(−3) = −21 ≡ 1 (benar!). Ubah ke positif: −3 + 22 = <strong>19</strong> (cek: 7×19 = 133 = 6×22 + 1 ✓). Latihan: verifikasi bahwa invers 9 mod 26 adalah 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit aritmetika cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan kendali mutu di seluruh Bab 5–18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah invers negatif (−3) menjadi wakil positif (19).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Menyelesaikan dengan Euclid</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan algoritma Euclid Diperluas (Extended Euclidean Algorithm) untuk mencari invers modulo dan solusi kongruensi linier pada modulus m besar.</p>

  <details>
  <summary><h3>A. Algoritma Euclid maju dan substitusi mundur (back-substitution)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan gcd(a, m) = a·s + m·t melalui langkah maju pembagian berulang lalu substitusi mundur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: algoritma Euclid maju hingga sisa 1</li>
    <li>Tahap 2: isolasi setiap sisa tak nol</li>
    <li>Tahap 3: substitusi mundur hingga berbentuk a·s + m·t = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1, koefisien s dalam identitas Bézout a·s + m·t = 1 tepat merupakan invers modulo m dari a (sebab a·s ≡ 1 mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat persamaan pembagian tiap baris; mulai dari baris sisa 1 dan ganti sisa baris sebelumnya satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cari invers 17 mod 43: 43 = 2(17)+9; 17 = 1(9)+8; 9 = 1(8)+1. Mundur: 1 = 9 − 8 = 9 − (17−9) = 2(9) − 17 = 2(43−2·17) − 17 = 2(43) − 5(17). Jadi 17^{-1} ≡ −5 ≡ <strong>38</strong> (mod 43)! Cek: 17×38 = 646 = 15×43 + 1. Latihan: cari 19^{-1} mod 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus perhitungan tangan modulus 2–4 digit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4C untuk angka besar. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat membuka kurung negatif pada substitusi mundur.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun solusi langsung memakai bentuk tabel Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tabel iteratif kolom (q, r, s, t) untuk meminimalkan kesalahan tanda dibanding substitusi mundur manual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisialisasi dua baris awal: (m, 0) dan (a, 1)</li>
    <li>Aturan pembaruan s_baru = s_{i−2} − q_i·s_{i−1}</li>
    <li>Berhenti tepat saat sisa r = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode tabel menghitung koefisien Bézout secara maju (forward), sehingga mudah diaudit baris demi baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tiap baris hitung q = ⌊r_{i−2}/r_{i−1}⌋, r = r_{i−2} − q·r_{i−1}, dan s = s_{i−2} − q·s_{i−1}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 17 mod 43: Baris 0 (r=43, s=0); Baris 1 (r=17, s=1); Baris 2 (q=2, r=9, s=0−2(1)=−2); Baris 3 (q=1, r=8, s=1−1(−2)=3); Baris 4 (q=1, r=1, s=−2−1(3)=−5 ≡ <strong>38</strong>)! Latihan: ulangi untuk 23 mod 61.</p>

  <h4>Batas Cakupan</h4>
  <p>Praktis di kertas maupun implementasi algoritma.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif paling bebas salah bagi Bab 5A. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah urutan mengurangkan q·s_{i−1} dari s_{i−2} (terbalik tanda).</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Euclid saat d = gcd(a, m) &gt; 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodifikasi hasil Bézout a·s + m·t = d ketika d | b untuk langsung menghasilkan solusi khusus x_0 = s·(b/d).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalikan kedua ruas a·s + m·t = d dengan faktor (b/d)</li>
    <li>Peroleh satu solusi dasar x_0 = s·(b/d)</li>
    <li>Bangkitkan seluruh d solusi via + k·(m/d)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Euclid Diperluas bekerja sama baiknya saat d &gt; 1 asalkan d | b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan lupa mengalikan koefisien s dengan (b/d), bukan hanya b atau membiarkannya s saja!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 12x ≡ 18 (mod 30): d = 6 | 18 (b/d = 3). Euclid: 30 = 2(12) + 6 → 6 = 1(30) − 2(12) → s = −2. Kalikan 3: x_0 = −6 ≡ 4 (mod 5). Enam solusi mod 30: <strong>{4, 9, 14, 19, 24, 29}</strong>! Latihan: selesaikan 14x ≡ 21 (mod 35).</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi penuh Euclid untuk semua kasus kongruensi linier.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, Bab 3, dan Bab 5. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien Bézout s dengan faktor (b/d).</p>

  </details>

  <details>
  <summary><h3>D. Cek kebenaran setiap baris tabel Euclid dengan invariants</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan invarian a·s_i ≡ r_i (mod m) untuk mendeteksi kesalahan hitung di tengah tabel secara instan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan cek: (a · s_i) mod m = r_i</li>
    <li>Hemat waktu daripada mengulang dari baris awal</li>
    <li>Konfirmasi akhir pada baris r = d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap baris tabel Euclid maju, berlaku tepat a·s_i ≡ r_i (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ragu di baris ke-3, langsung cek apakah a·s_3 ≡ r_3 (mod m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 5B (a=17, m=43): baris 2 (s=−2, r=9): 17(−2) = −34 ≡ 9 (mod 43, tepat!); baris 3 (s=3, r=8): 17(3) = 51 ≡ 8 (mod 43, tepat!). Latihan: cek baris 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik audit diri algoritmik.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi perhitungan besar Bab 13–14. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan seluruh tabel sampai akhir tanpa pernah memeriksa satu pun baris antara.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat Euclid pada modulus dua digit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dua kongruensi linier dengan metode tabel Euclid Diperluas lengkap beserta cek balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>29x ≡ 1 (mod 71)</li>
    <li>18x ≡ 12 (mod 42)</li>
    <li>Tulis seluruh solusi pada rentang [0, m−1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengukuhkan kelancaran metode tabel untuk modulus prima maupun komposit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dulu d = gcd(a, m), jalankan tabel hingga r = d, lalu kalikan b/d dan reduksi mod m/d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>18x ≡ 12 (mod 42): d=6, b/d=2. 42=2(18)+6 → 6=42−2(18) → s=−2. x_0=−4 ≡ 3 (mod 7). Enam solusi mod 42: <strong>{3, 10, 17, 24, 31, 38}</strong>. Latihan: selesaikan 29x ≡ 1 (mod 71) (hasil: 49).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan manual Euclid diperluas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum penyederhanaan modulus Bab 6. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperluas satu solusi x_0 = 3 menjadi enam solusi lengkap modulo 42.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Menyelesaikan dengan penyederhanaan modulus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas metode 'pembagian FPB' (reduksi modulus) untuk mengecilkan ax ≡ b (mod m) menjadi persamaan ekuivalen (a/d)x ≡ (b/d) (mod m/d) yang jauh lebih mudah diselesaikan.</p>

  <details>
  <summary><h3>A. Aturan pembagian serentak oleh d = gcd(a, m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi a, b, dan m sekaligus dengan d agar persamaan tereduksi memiliki koefisien relatif prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: d = gcd(a, m) membagi b</li>
    <li>Persamaan baru: (a/d)x ≡ (b/d) (mod m/d)</li>
    <li>FPB baru gcd(a/d, m/d) selalu dijamin = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila d = gcd(a, m) | b, maka ax ≡ b (mod m) ekuivalen penuh dengan (a/d)x ≡ (b/d) (mod m/d), yang kini selalu punya tepat satu solusi unik mod m/d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(a, m) → pastikan d | b → bagi ketiga angka a, b, m dengan d → selesaikan mod m/d → angkat kembali ke d solusi mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 14x ≡ 21 (mod 35): d = 7 | 21. Bagi 7: 2x ≡ 3 (mod 5). Karena 2^{-1} ≡ 3 (mod 5), langsung x ≡ 9 ≡ 4 (mod 5). Angkat kembali ke mod 35 (7 solusi): <strong>{4, 9, 14, 19, 24, 29, 34}</strong>! Latihan: selesaikan 12x ≡ 16 (mod 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus langkah pertama setiap soal dengan d &gt; 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hukum pencoretan Buku 06 Bab 2D secara sistematis. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi a dan b dengan d tetapi lupa membagi modulus m dengan d.</p>

  </details>

  <details>
  <summary><h3>B. Trik menambah kelipatan m pada b agar habis dibagi a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan ax ≡ b (mod m) ketika a kecil tanpa Euclid dengan mencari k sehingga a | (b + km).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama b ≡ b + km (mod m), persamaan tidak berubah</li>
    <li>Pilih k kecil sehingga (b + km)/a bulat</li>
    <li>Langsung bagi kedua ruas oleh a karena gcd(a, m) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1, selalu terdapat bilangan bulat k ∈ {0, 1, ..., a−1} yang membuat b + km habis dibagi a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan m ke ruas kanan b berulang kali sampai hasilnya habis dibagi a, lalu bagi langsung dengan a!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 3x ≡ 4 (mod 11): 4+11 = 15 (habis dibagi 3!) → 3x ≡ 15 (mod 11) → karena gcd(3,11)=1, bagi 3 → <strong>x ≡ 5 (mod 11)</strong>! Latihan: selesaikan 5x ≡ 3 (mod 13) dengan trik ini (3+26=29, 3+39=42, 3+52=55 → x=11).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat efektif ketika a ≤ 7.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas trik invers Bab 4C langsung ke persamaan umum. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi kedua ruas dengan a tanpa memastikan dulu bahwa gcd(a, m) = 1.</p>

  </details>

  <details>
  <summary><h3>C. Mencoret faktor bersama hanya pada a dan b (tanpa m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kapan suatu faktor c yang membagi a dan b (namun relatif prima dengan m) dapat langsung dicoret tanpa mengubah modulus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika gcd(c, m) = 1, maka (c·a')x ≡ (c·b') (mod m) ⇔ a'x ≡ b' (mod m)</li>
    <li>Modulus m tetap utuh (tidak dibagi c)</li>
    <li>Penghematan besar angka koefisien</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan kedua kasus: bagi a dan b dengan c, dan bagi m dengan gcd(c, m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mencari invers, buang semua faktor persekutuan antara a dan b yang tidak membagi m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 18x ≡ 30 (mod 11): keduanya habis dibagi 6 dan gcd(6, 11) = 1! Langsung coret 6 → 3x ≡ 5 (mod 11) → 3x ≡ 16? 3x ≡ 27 → <strong>x ≡ 9 (mod 11)</strong>! Cek: 18(9) = 162 = 12×11 + 30 ✓. Latihan: sederhanakan 24x ≡ 40 (mod 13).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung hukum pencoretan umum Buku 06 Bab 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Membuat hitungan tangan jauh lebih ringkas dan rapi. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi m dengan gcd(c, m) ketika c ternyata sebagian membagi m.</p>

  </details>

  <details>
  <summary><h3>D. Gabungan trik reduksi bertahap pada persamaan besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan ketiga langkah: reduksi mod m, bagi d = gcd(a, m), coret faktor (a,b) relatif prima terhadap m, lalu selesaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur 4 langkah cepat</li>
    <li>Pengurangan angka dari ratusan ke satuan dalam 10 detik</li>
    <li>Pengangkatan kembali ke mod m awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan reduksi yang disiplin memangkas kebutuhan memanggil algoritma Euclid panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi: (1) mod m; (2) bagi d=gcd(a,m); (3) coret faktor (a,b) koprima m; (4) tambah kelipatan m pada b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 66x ≡ 42 (mod 120): d=gcd(66,120)=6 | 42 → bagi 6: 11x ≡ 7 (mod 20). Tambah 20×3=60? 7+20=27, +20=47, +20=67, +20=87, +20=107, +20=127, +20=147, +20=167, +20=187 (17×11!) → x ≡ <strong>17</strong> (mod 20) (6 solusi mod 120!). Latihan: selesaikan 30x ≡ 18 (mod 48).</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi penyelesaian terpadu manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kerja Bab 11 dan Bab 14. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di mod 20 (x = 17) dan lupa mendaftar 6 solusi pada mod 120 awal.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat membandingkan kecepatan Euclid vs. reduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dua persamaan dengan dua metode berbeda dan memeriksa bahwa himpunan solusinya identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>21x ≡ 15 (mod 33)</li>
    <li>16x ≡ 24 (mod 40)</li>
    <li>Verifikasi kedua jalur menghasilkan solusi persis sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memiliki dua jalur independen memberi verifikasi bawaan terhadap salah hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jawaban akhir kedua metode dalam bentuk daftar terurut di [0, m−1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>21x ≡ 15 (mod 33): bagi 3 → 7x ≡ 5 (mod 11) → 5+22=27, +11=38, +11=49=7×7 → x ≡ 7 (mod 11) → <strong>{7, 18, 29}</strong>. Latihan: selesaikan 16x ≡ 24 (mod 40) (8 solusi mod 40).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan verifikasi dua metode.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum pengenalan sistem dua kongruensi Bab 7. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengangkat solusi saat m/d tidak dijumlahkan tepat sebanyak d − 1 kali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem dua kongruensi sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menyelesaikan sistem dua persamaan kongruensi x ≡ a (mod m) dan x ≡ b (mod n) menggunakan metode substitusi dan syarat kecocokan gcd(m, n) | (b − a) sebagai pengantar Teorema Sisa Tiongkok (Buku 08).</p>

  <details>
  <summary><h3>A. Metode substitusi untuk dua kongruensi koprima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah x ≡ a (mod m) menjadi x = m·k + a lalu memasukkannya ke kongruensi kedua x ≡ b (mod n).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat koprima: gcd(m, n) = 1 menjamin selalu ada solusi</li>
    <li>Solusi berupa kongruensi linier m·k ≡ b − a (mod n)</li>
    <li>Solusi akhir unik modulo m·n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(m, n) = 1, sistem x ≡ a (mod m), x ≡ b (mod n) selalu mempunyai tepat satu solusi unik modulo m·n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis x = mk + a → substitusi ke mk + a ≡ b (mod n) → selesaikan k mod n → substitusi kembali ke x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan x ≡ 2 (mod 5), x ≡ 3 (mod 7): x = 5k + 2 ≡ 3 (mod 7) ⇒ 5k ≡ 1 (mod 7) ⇒ k ≡ 3 (mod 7) → k = 7t + 3. Maka x = 5(7t+3)+2 = <strong>35t + 17</strong> (x ≡ 17 mod 35!). Cek: 17 mod 5 = 2, 17 mod 7 = 3. Latihan: selesaikan x ≡ 1 (mod 4), x ≡ 3 (mod 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem umum k ≥ 3 kongruensi memakai rumus CRT berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 07 langsung ke Teorema Sisa Tiongkok Buku 08. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan 5 dengan 7t ketika memasukkan k kembali ke x = 5k + 2.</p>

  </details>

  <details>
  <summary><h3>B. Syarat konsistensi saat gcd(m, n) &gt; 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sistem x ≡ a (mod m), x ≡ b (mod n) memiliki solusi tepat ketika gcd(m, n) | (b − a).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan m·k ≡ b − a (mod n) punya solusi ⇔ gcd(m, n) | (b − a)</li>
    <li>Solusi unik modulo KPK(m, n) = mn / gcd(m, n)</li>
    <li>Contoh sistem kontradiktif (tanpa solusi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema konsistensi Bab 2A diterapkan langsung pada m·k ≡ b − a (mod n) untuk menguji apakah dua kongruensi saling bertentangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(m, n) dan cek apakah d membagi habis selisih (b − a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x ≡ 3 (mod 6) dan x ≡ 4 (mod 9): d = gcd(6,9) = 3, selisih 4 − 3 = 1; karena 3 ∤ 1, TIDAK ada solusi! Sebaliknya x ≡ 3 (mod 6) dan x ≡ 6 (mod 9): 3 | 3 → solusi unik mod KPK(6,9)=18, yaitu x ≡ <strong>15</strong> (mod 18). Latihan: uji konsistensi x ≡ 2 (mod 8), x ≡ 6 (mod 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus dua kongruensi; perluasan umum ada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2A pada sistem dua persamaan. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis modulus gabungan sebagai m·n (54) alih-alih KPK(m, n) (18) saat gcd(m, n) &gt; 1.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah sistem koefisien bukan 1 (ax ≡ b, cx ≡ d)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masing-masing kongruensi terlebih dulu ke bentuk x ≡ r_1 (mod m_1) dan x ≡ r_2 (mod m_2) sebelum menggabungkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan persamaan pertama ke bentuk x ≡ r_1 (mod m_1)</li>
    <li>Selesaikan persamaan kedua ke bentuk x ≡ r_2 (mod m_2)</li>
    <li>Baru terapkan substitusi Bab 7A–7B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kongruensi linier dengan solusi dapat direduksi menjadi bentuk standar x ≡ r_i (mod m_i / d_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu normalisasi koefisien di depan x menjadi 1 terlebih dulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 2x ≡ 1 (mod 5) dan 3x ≡ 2 (mod 7): ubah menjadi x ≡ 3 (mod 5) dan x ≡ 3 (mod 7) → langsung tampak <strong>x ≡ 3 (mod 35)</strong>! Latihan: selesaikan 3x ≡ 1 (mod 4) dan 2x ≡ 3 (mod 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar sistem kongruensi linier umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4–6 dengan metode substitusi Bab 7A. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyubstitusikan 2x = 5k + 1 langsung tanpa membaginya menjadi bentuk x tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Trik cepat bila kedua sisa sama atau sama-sama −c</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kasus instan x ≡ r (mod m) &amp; x ≡ r (mod n) ⇒ x ≡ r (mod KPK(m, n)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa sama: x − r kelipatan m dan n ⇒ KPK(m, n) | (x − r)</li>
    <li>Kasus x ≡ m − c (mod m) dan n − c (mod n) ⇒ x ≡ −c (mod KPK)</li>
    <li>Penghematan langkah drastis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila kedua persamaan menulis sisa identik r (termasuk sisa negatif −1), solusi langsung berupa x ≡ r (mod KPK(m, n)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa kesamaan r_1 dan r_2 (atau bentuk negatifnya r_i − m_i) sebelum melakukan substitusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan x ≡ 4 (mod 5) dan x ≡ 6 (mod 7): keduanya sama-sama ≡ −1! Langsung <strong>x ≡ −1 ≡ 34 (mod 35)</strong>! Latihan: selesaikan x ≡ 5 (mod 6) dan x ≡ 7 (mod 8) dalam satu detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan pintas cerdas soal dua kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi trik favorit Bab 15 dan Bab 18. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi −1 menjadi residu positif 34 pada modulus 35.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menyelesaikan dua sistem kongruensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu sistem koprima dan satu sistem tak koprima yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x ≡ 3 (mod 4), x ≡ 4 (mod 5)</li>
    <li>x ≡ 1 (mod 6), x ≡ 7 (mod 10)</li>
    <li>Substitusi balik untuk kedua persamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek balik ke kedua kongruensi asal memverifikasi ketepatan modulus gabungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis bentuk umum x = L·t + x_0 dengan L = KPK(m, n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem 1: x ≡ <strong>19</strong> (mod 20). Sistem 2: d = gcd(6,10)=2 | (7−1)=6 → x = 6k+1 ≡ 7 (mod 10) → 6k ≡ 6 (mod 10) → k ≡ 1 (mod 5) → x = 6(5t+1)+1 = <strong>30t + 7</strong> (mod 30)! Cek: 7 mod 6=1, 7 mod 10=7. Latihan: cari dua solusi positif pertama Sistem 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sistem dua persamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengenalan sistem dua kongruensi. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung KPK(6, 10) sebagai 60 padahal benar 30.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa apakah dua kongruensi ekuivalen satu sama lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui kapan satu persamaan kongruensi sepenuhnya termuat di dalam persamaan lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x ≡ 5 (mod 12) otomatis memenuhi x ≡ 1 (mod 4)</li>
    <li>Penggabungan keduanya tetap x ≡ 5 (mod 12)</li>
    <li>Sebab KPK(12, 4) = 12</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika n | m dan a ≡ b (mod n), maka persamaan kedua bersifat redundan dan tidak mengubah himpunan solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu hubungan kelipatan di antara kedua modulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem x ≡ 7 (mod 15) dan x ≡ 2 (mod 5): karena 5 | 15 dan 7 ≡ 2 (mod 5), jawabannya cukup <strong>x ≡ 7 (mod 15)</strong>! Latihan: sederhanakan x ≡ 11 (mod 18) dan x ≡ 1 (mod 6) (tidak konsisten!).</p>

  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan sistem redundan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi pra-uji sistem CRT Buku 08. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sistem x ≡ 7 (mod 15) dan x ≡ 2 (mod 5) memiliki 5 solusi mod 75.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Tafsiran solusi pada rentang sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menafsirkan solusi kongruensi linier pada berbagai rentang yang diminta soal: residu nonnegatif [0, m−1], positif terkecil [1, m], maupun rentang khusus [A, B].</p>

  <details>
  <summary><h3>A. Rentang kanonik [0, m−1] vs. positif terkecil [1, m]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perlakuan terhadap kelas solusi [0]_m ketika soal meminta 'bilangan bulat positif terkecil'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada [0, m−1]: kelas [0]_m ditulis 0</li>
    <li>Pada bilangan positif terkecil (&gt; 0): kelas [0]_m ditulis m!</li>
    <li>Pentingnya membaca kata 'nonnegatif' vs. 'positif'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kata 'nonnegatif' mencakup 0 (x ≥ 0), sedangkan 'positif' hanya mencakup x ≥ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah 0 menjadi solusi dan apakah soal memakai kata 'positif' atau 'nonnegatif'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 5x ≡ 0 (mod 7): solusi kanonik [0, 6] adalah 0, tetapi bilangan bulat positif terkecilnya adalah <strong>7</strong>! Latihan: tentukan solusi nonnegatif terkecil dan positif terkecil untuk 6x ≡ 0 (mod 9).</p>

  <h4>Batas Cakupan</h4>
  <p>Ketelitian pembacaan syarat rentang.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir umum di soal cerita Bab 15 dan Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab 0 pada pertanyaan 'berapa hari positif berikutnya?'.</p>

  </details>

  <details>
  <summary><h3>B. Menemukan seluruh solusi dalam rentang [A, B]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah solusi umum x = x_0 + k·s (dengan s = m/d) menjadi daftar lengkap angka di dalam [A, B].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis pertidaksamaan A ≤ x_0 + k·s ≤ B</li>
    <li>Tentukan k_min = ⌈(A − x_0)/s⌉ dan k_max = ⌊(B − x_0)/s⌋</li>
    <li>Substitusikan seluruh k ∈ [k_min, k_max]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan fungsi ceiling di batas kiri dan floor di batas kanan memastikan tidak ada solusi yang melompati batas [A, B].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung k_min dan k_max terlebih dahulu; bila k_min &gt; k_max berarti tidak ada solusi di rentang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4x ≡ 8 (mod 12) (x = 2 + 3k), cari semua solusi di [10, 25]: 8/3 ≤ k ≤ 23/3 → 2,67 ≤ k ≤ 7,67 → k ∈ {3, 4, 5, 6, 7} → solusi: <strong>{11, 14, 17, 20, 23}</strong>! Latihan: cari semua solusi di [−10, 5].</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi interval diskrit dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan Bab 3D menjadi prosedur eksak. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membulatkan k_min ke bawah sehingga memasukkan angka di bawah batas A.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah solusi menjadi bentuk bilangan bulat negatif terdekat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari solusi negatif terbesar (paling dekat ke nol) dari kelas residu [x_0]_m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari x_0 ∈ [1, m/d − 1], kurangkan satu periode m/d</li>
    <li>Untuk x_0 = 0, solusi negatif terbesar adalah −m/d</li>
    <li>Kegunaan pada perhitungan mundur kalender/jadwal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi negatif terbesar selalu berupa x_0 − s ketika 0 &lt; x_0 &lt; s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan periode s = m/d dari solusi positif terkecil hingga hasil pertama kali &lt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 4 (mod 11): solusi negatif terbesar adalah 4 − 11 = <strong>−7</strong>. Pada x ≡ 14 (mod 35): negatif terbesar adalah 14 − 35 = <strong>−21</strong>. Latihan: cari dua solusi negatif terbesar untuk 3x ≡ 6 (mod 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi arah mundur sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung soal mundur waktu Bab 18. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis −4 sebagai solusi negatif dari x ≡ 4 (mod 11).</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan makna fisik solusi ganda pada satu periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa satu periode m bisa memuat beberapa titik temu (misal 2 atau 3 kali dalam satu siklus).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>d solusi dalam [0, m−1] berarti kejadian berulang d kali per periode m</li>
    <li>Jarak waktu antar-kejadian selalu konstan m/d</li>
    <li>Contoh lampu berkedip atau shift kerja berulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena periode sejatinya adalah m/d, pengamatan dalam jendela sepanjang m selalu menangkap tepat d kemunculan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan baik periode dasar m/d maupun seluruh kemunculan di dalam siklus m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jadwal memenuhi 3x ≡ 6 (mod 12), solusi adalah x = 2, 6, 10 — artinya kejadian terjadi 3 kali setiap 12 jam (setiap 4 jam sekali!). Latihan: tafsirkan solusi dari 4x ≡ 0 (mod 24).</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi terapan sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3A ke kajian kasus jadwal Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu solusi x = 2 sudah mewakili seluruh kemunculan dalam satu hari 12/24 jam.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat konversi rentang pada tiga soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi solusi umum x = 5 + 7k ke tiga rentang berbeda: [0, 30], [50, 70], dan negatif terbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>[0, 30]: k = 0..3 → {5, 12, 19, 26}</li>
    <li>[50, 70]: k = 7..9 → {54, 61, 68}</li>
    <li>Negatif terbesar: k = −1 → −2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecekatan membaca interval mencegah kehilangan poin di soal cerita maupun ujian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ujung pertama dan ujung terakhir tiap daftar agar pasti masuk di dalam selang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tambahan: untuk x = 3 + 6k, tentukan seluruh solusi pada [20, 45] (hasil: {21, 27, 33, 39, 45}) serta solusi negatif terbesar (−3).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konversi interval.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum hubungan Diophantine Bab 9. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan ujung interval tertutup (seperti angka 45 pada [20, 45]).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kongruensi linier dan Diophantine</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kesetaraan dua arah penuh antara kongruensi linier ax ≡ b (mod m) dan persamaan Diophantine linier ax + cy = b, sehingga satu solusi membuka jalan ke solusi lainnya.</p>

  <details>
  <summary><h3>A. Mengubah ax + cy = b menjadi kongruensi mod |c|</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil modulo |c| (atau |a|) pada kedua ruas persamaan Diophantine untuk melenyapkan salah satu variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ax + cy = b ⇒ ax ≡ b (mod |c|)</li>
    <li>Pilih modulus yang lebih kecil antara |a| dan |c| agar mudah</li>
    <li>Menentukan y dari rumus y = (b − ax)/c</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena c·y ≡ 0 (mod |c|), mereduksi ax + cy = b modulo |c| langsung menghilangkan y dan menyisakan satu kongruensi linier satu peubah!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil modulo koefisien terkecil → selesaikan x → substitusi kembali ke y = (b − ax)/c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 5x + 12y = 31: ambil mod 5 → 2y ≡ 1 (mod 5) → y ≡ 3 (mod 5) → y = 5t + 3. Substitusi: 5x + 12(5t+3) = 31 ⇒ 5x = −5 − 60t ⇒ <strong>x = −1 − 12t</strong>! Cek: 5(−1−12t)+12(5t+3) = 31 ✓. Latihan: selesaikan 7x + 9y = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus persamaan Diophantine linier dua peubah (umum berada di Rumpun 05).</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam pengantar Bab 1D. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menyubstitusikan y = 5t + 3 kembali untuk mencari x.</p>

  </details>

  <details>
  <summary><h3>B. Menulis solusi parametrik umum (x_0 + kt, y_0 − kt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun keluarga lengkap seluruh pasangan bilangan bulat (x, y) dari satu solusi khusus (x_0, y_0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dengan d = gcd(a, c): x = x_0 + (c/d)t dan y = y_0 − (a/d)t</li>
    <li>Tanda berlawanan (+ pada x, − pada y) agar ax + cy tetap konstan</li>
    <li>Verifikasi aljabar a(c/d)t − c(a/d)t = 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pasangan bulat (x, y) solusi dari ax + cy = b dihasilkan tepat sekali oleh rumus parametrik untuk suatu t ∈ ℤ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan salah satu suku t bertanda positif dan satunya negatif ketika a, c &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 5x + 12y = 31 (d = 1): dari (x_0, y_0) = (−1, 3), diperoleh x = −1 − 12t, y = 3 + 5t (setara dengan x = 11 − 12u, y = −2 + 5u). Latihan: cari pasangan bilangan bulat positif tunggal dari 7x + 9y = 50 (hasil: (2, 4)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan parametrik dua peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan solusi Diophantine di Rumpun 05. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi tanda + pada kedua suku t sehingga jumlah ax + cy justru terus berubah.</p>

  </details>

  <details>
  <summary><h3>C. Mencari semua solusi bulat positif (x &gt; 0, y &gt; 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas parameter t agar kedua variabel x dan y sekaligus bernilai positif (atau nonnegatif).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun dua pertidaksamaan linear atas t</li>
    <li>Cari irisan rentang t yang memenuhi keduanya</li>
    <li>Contoh masalah pembelian dua jenis paket barang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Diophantine linier dengan a, c, b &gt; 0 hanya memiliki berhingga banyaknya solusi positif (x, y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan x(t) &gt; 0 dan y(t) &gt; 0 sekaligus → daftar semua t bulat di irisannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan cara membayar tepat Rp47.000 dengan koin Rp5.000 (x) dan Rp3.000 (y): 5x + 3y = 47. Mod 3: 2x ≡ 2 → x ≡ 1 (mod 3) → x = 3t+1, y = 14−5t. Syarat x≥0, y≥0: 0 ≤ t ≤ 2 → 3 cara: <strong>(1,14), (4,9), (7,4)</strong>! Latihan: cari semua cara membayar Rp50.000 dengan pecahan 7 dan 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi optimasi diskrit sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan nyata kongruensi dalam masalah penukaran uang. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu solusi (1, 14) tanpa mengecek apakah t = 1 dan t = 2 juga memberi solusi sah.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan kapan tak ada solusi bulat (d ∤ b)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan syarat d = gcd(a, c) | b untuk langsung menolak persamaan Diophantine tanpa solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>6x + 15y = 100 tidak punya solusi karena 3 ∤ 100</li>
    <li>Analogi koin Rp6.000 dan Rp15.000 tidak pernah bisa membentuk Rp100.000</li>
    <li>Hubungan langsung dengan syarat Bab 2A</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan ax + cy = b memiliki solusi bulat tepat ketika d = gcd(a, c) membagi habis b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa gcd(a, c) terlebih dahulu sebelum memodulokan persamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>6x + 9y = 25: karena gcd(6, 9) = 3 dan 3 ∤ 25, persamaan tidak memiliki solusi bulat sama sekali. Latihan: uji apakah 14x − 21y = 35 dan 14x − 21y = 40 memiliki solusi bulat.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat perlu dan cukup dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2A dan Bab 9A. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa FPB dan menghabiskan waktu melakukan substitusi sia-sia.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mengubah 2 soal Diophantine ke kongruensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dua persamaan Diophantine linier lengkap beserta pengecekan solusi positifnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>4x + 7y = 45</li>
    <li>8x − 13y = 20</li>
    <li>Cek balik langsung ke persamaan asal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan konversi dua arah memperkuat fleksibilitas pemecahan masalah teori bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih koefisien terkecil sebagai modulus agar kongruensi paling mudah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>4x + 7y = 45: mod 4 → 3y ≡ 1 (mod 4) → y ≡ 3 (mod 4) → y = 4t+3, x = 6−7t. Untuk x,y ≥ 0 hanya t=0 → <strong>(6, 3)</strong>! Cek: 24+21=45. Latihan: selesaikan 8x − 13y = 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konversi Diophantine.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum penerapan sisa berulang Bab 10. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek syarat x ≥ 0 atau y ≥ 0 saat soal meminta jumlah barang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penerapan pada sisa pembagian berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penggunaan persamaan kongruensi linier pada pembagian siklik, penjadwalan berkala, dan kode sandi pergeseran afin (affine cipher).</p>

  <details>
  <summary><h3>A. Mencari langkah ke-x pada putaran melingkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan model posisi akhir ≡ posisi awal + x·langkah (mod m) untuk mengetahui kapan target dicapai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh jarum jam melompat +7 jam berulang</li>
    <li>Contoh mesin putar berindeks mod 12 atau mod 26</li>
    <li>Penggunaan invers untuk mencari x tercepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak masalah siklik berlangkah tetap a dan target b bermuara langsung pada kongruensi linier a·x ≡ b − s_0 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan s_0 + a·x ≡ target (mod m) → pindahkan s_0 → selesaikan x mod m/d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah roda bernomor 0–14 diputar +4 posisi per detik mulai dari posisi 2. Kapan pertama kali menyentuh posisi 11? 2 + 4x ≡ 11 (mod 15) ⇒ 4x ≡ 9 (mod 15) ⇒ x ≡ 6 (mod 15) → setelah <strong>6 detik</strong>! Cek: 2+24 = 26 ≡ 11. Latihan: kapan menyentuh posisi 5? (jawab: 12 detik, karena 4x ≡ 3 mod 15).</p>

  <h4>Batas Cakupan</h4>
  <p>Satu putaran siklik; multi-roda berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kajian kasus jadwal Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua target posisi selalu dapat dicapai walau gcd(langkah, m) &gt; 1.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan kapan suatu posisi mustahil dicapai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan syarat d = gcd(a, m) ∤ (target − s_0) untuk menjelaskan posisi yang tidak pernah tersentuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Roda 12 slot dengan langkah +4 hanya mengunjungi 3 posisi</li>
    <li>Beda antara mencapai target vs. terjebak di sub-siklus</li>
    <li>Pentingnya memilih gcd(langkah, m) = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi yang dapat dicapai dari s_0 dengan langkah a mod m tepat adalah kelas-kelas residu yang kongruen terhadap s_0 modulo gcd(a, m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(langkah, m); bila (target − s_0) tidak habis dibagi d, posisi tersebut mustahil dicapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Roda 12 posisi diputar +4 tiap detik mulai dari 0: hanya menyentuh {0, 4, 8}! Posisi 5 mustahil dicapai karena gcd(4,12)=4 ∤ 5. Latihan: tentukan semua posisi yang bisa dicapai pada roda 15 slot mulai posisi 1 dengan langkah +6.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung Bab 2A pada siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi sub-siklus sebelum sandi afin Bab 10C. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus memutar simulasi mencari posisi 5 tanpa mengecek FPB(4, 12) = 4.</p>

  </details>

  <details>
  <summary><h3>C. Pengantar sandi afin (affine cipher): C ≡ aP + b (mod 26)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kongruensi linier dan invers modulo 26 untuk mengenkripsi dan mendekripsi pesan huruf A=0..Z=25.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kunci valid: gcd(a, 26) = 1 (12 nilai a sah)</li>
    <li>Dekripsi: P ≡ a^{-1}·(C − b) (mod 26)</li>
    <li>Menjaga korespondensi 1-ke-1 antar huruf</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sandi afin memetakan huruf P ke C ≡ aP + b (mod 26). Agar dekripsi unik, wajib gcd(a, 26) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mendekripsi, kurangkan b terlebih dahulu lalu kalikan dengan a^{-1} (mod 26)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pakai C ≡ 5P + 8 (mod 26). Karena 5^{-1} ≡ 21 (mod 26) (5×21 = 105 = 4×26 + 1), dekripsi adalah P ≡ 21(C − 8) (mod 26). Huruf 'C' (2) dienkripsi menjadi 5(2)+8 = 18 ('S'); dekripsi 21(18−8) = 210 ≡ 2 ('C')! Latihan: enkripsi huruf 'B' (1) dan 'M' (12).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ilustratif; kriptografi modern berada di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan aplikasi klasik Bab 4 &amp; Buku 06 Bab 4C. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kunci a = 2 atau a = 13 (tidak punya invers mod 26 sehingga banyak huruf bertabrakan!).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung selisih urutan kejadian dalam satu hari/pekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah penjadwalan shift kerja berulang dengan periode berbeda menggunakan kongruensi linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Shift jaga 3 hari sekali (mod 3) vs. 7 hari dalam pekan</li>
    <li>Mencari tanggal keberapa shift jatuh tepat pada hari Minggu</li>
    <li>Penggunaan invers mod 7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapan shift berulang setiap a hari kembali jatuh tepat pada hari tertentu dalam pekan dirumuskan oleh a·x ≡ target − hari_awal (mod 7).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena 7 bilangan prima, selama 7 ∤ a pasti tepat satu dari setiap 7 shift jatuh pada hari target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mulai hari Senin (1), shift berulang setiap 3 hari: 1 + 3x ≡ 0 (mod 7) ⇒ 3x ≡ 6 (mod 7) ⇒ x ≡ 2 (mod 7). Shift ke-2 (6 hari lagi, hari Minggu!) jatuh tepat di hari Minggu! Latihan: untuk shift setiap 4 hari mulai Rabu (3), kapan pertama kali jatuh hari Senin (1)?</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi jadwal satu pasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pemanasan langsung kajian kasus Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara 'shift ke-x' (nilai x) dan 'hari ke-(a·x)'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat pemecahan masalah putaran &amp; sandi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal roda putar mod 20 dan satu dekripsi satu huruf sandi afin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Roda 20 slot langkah +7 mulai 3 menuju 10</li>
    <li>Dekripsi huruf 'K' (10) dengan C ≡ 3P + 1 (mod 26)</li>
    <li>Cek balik langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan menguji penguasaan lengkap invers dan interpretasi solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kongruensi lalu masukkan kembali hasilnya ke rumus awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Roda: 3+7x ≡ 10 (mod 20) ⇒ 7x ≡ 7 → <strong>x = 1</strong> (1 detik). Sandi (3^{-1} ≡ 9 mod 26): P ≡ 9(10−1) = 81 ≡ <strong>3 ('D')</strong>. Cek: 3(3)+1 = 10 ('K')! Latihan: cari P bila C = 16 ('Q').</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan aplikasi terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum tabel rangkuman Bab 11. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan invers 9 sebelum mengurangkan 1 pada dekripsi sandi afin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel langkah penyelesaian</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh prosedur penyelesaian persamaan kongruensi linier ax ≡ b (mod m) menjadi satu alur kerja 6 langkah dan matriks metode.</p>

  <details>
  <summary><h3>A. Diagram alur enam langkah standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan urutan baku dari reduksi awal hingga daftar lengkap d solusi di [0, m−1].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Reduksi a, b mod m</li>
    <li>2. Hitung d = gcd(a, m)</li>
    <li>3. Uji d | b (bila gagal → stop, 0 solusi)</li>
    <li>4. Bagi a, b, m dengan d</li>
    <li>5. Selesaikan mod m/d (invers/trik/Euclid)</li>
    <li>6. Bangkitkan d solusi x_0 + k(m/d)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengikuti keenam langkah baku mencegah baik kelupaan syarat keberadaan maupun hilangnya solusi ganda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan setiap langkah secara berurutan tanpa melompati langkah 2 dan 3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 18x ≡ 30 (mod 42): (1) sudah tereduksi; (2) d = 6; (3) 6 | 30 ✓; (4) 3x ≡ 5 (mod 7); (5) 3x ≡ 12 ⇒ x ≡ 4 (mod 7); (6) 6 solusi mod 42: <strong>{4, 11, 18, 25, 32, 39}</strong>! Latihan: jalankan 6 langkah pada 15x ≡ 20 (mod 35).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh persamaan ax ≡ b (mod m).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–6. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan langkah 5 tanpa melewati langkah 3–4.</p>

  </details>

  <details>
  <summary><h3>B. Matriks pemilihan metode langkah ke-5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode paling hemat antara uji coba, tambah kelipatan m, rumus invers khusus, atau tabel Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>m ≤ 10 → uji cepat / invers kecil</li>
    <li>a ≤ 7 → tambah kelipatan m pada b</li>
    <li>a = 2 (m ganjil) → kali (m+1)/2</li>
    <li>a, m besar → tabel Euclid maju</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih alat yang sesuai ukuran koefisien memangkas waktu penyelesaian hingga lebih dari separuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat ukuran angka (a/d) dan (m/d) setelah langkah 4 sebelum memilih metode langkah 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah dibagi 6, 3x ≡ 5 (mod 7) langsung selesai dengan trik tambah 7 (5+7=12 → x=4). Sebaliknya 17x ≡ 1 (mod 43) lebih aman memakai tabel Euclid Bab 5B. Latihan: pilih metode terbaik untuk 2x ≡ 11 (mod 53) dan 19x ≡ 7 (mod 41).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan metode praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 4, Bab 5, dan Bab 6. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji coba satu per satu untuk modulus 50+.</p>

  </details>

  <details>
  <summary><h3>C. Tabel referensi cepat FPB dan jumlah solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan tiga kemungkinan (d ∤ b, d = 1, d | b dengan d &gt; 1) beserta bentuk jawabannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>d ∤ b → 0 solusi (tulis kontradiksi)</li>
    <li>d = 1 → 1 solusi unik mod m</li>
    <li>d &gt; 1 &amp; d | b → tepat d solusi berjarak m/d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah solusi selalu tepat 0 atau d; tidak pernah bernilai di antaranya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sebutkan secara eksplisit berapa banyak solusi berbeda modulo m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6x ≡ 10 (mod 15) → d=3 ∤ 10 → <strong>0 solusi</strong>; 6x ≡ 12 (mod 15) → d=3 | 12 → <strong>3 solusi</strong> ({2, 7, 12}); 7x ≡ 12 (mod 15) → d=1 → <strong>1 solusi</strong> ({6}). Latihan: lengkapi baris 8x ≡ 12 (mod 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman Bab 2–3.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan kehilangan solusi Bab 12. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan 'solusi tak hingga' untuk ax ≡ b (mod m) tanpa membedakan kelas residu.</p>

  </details>

  <details>
  <summary><h3>D. Cek silang notasi dan penulisan himpunan solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit konsistensi antara penulisan x ≡ x_0 (mod m/d) dan daftar {x_0, ..., x_{d−1}} (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan tiap elemen daftar berada di [0, m−1]</li>
    <li>Pastikan banyaknya elemen daftar tepat = d</li>
    <li>Substitusi minimal x_0 dan x_{d−1} ke persamaan asal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format penulisan ganda (ringkas + daftar lengkap) sangat jelas dan tidak menyisakan keraguan bagi penilai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis: 'x ≡ x_0 (mod m/d), atau dalam modulo m: x ∈ {x_0, x_1, ..., x_{d−1}}.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 18x ≡ 30 (mod 42): 'x ≡ 4 (mod 7), atau mod 42: {4, 11, 18, 25, 32, 39}.' Cek x=39: 18(39) = 702 = 16(42) + 30 ✓. Latihan: cek x=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format wajib pada latihan Bab 13–14. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hanya satu angka tanpa mencantumkan modulusnya.</p>

  </details>

  <details>
  <summary><h3>E. Contoh satu kotak kerja utuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan pengisian seluruh 6 langkah pada satu soal penuh berangka sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal: 24x ≡ 16 (mod 40)</li>
    <li>Seluruh 6 langkah tampak berurutan dalam satu tampilan</li>
    <li>Verifikasi akhir 8 solusi lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kotak contoh lengkap memudahkan adopsi alur kerja baku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiru struktur kotak ini pada seluruh latihan mandiri Bab 13–14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>24x ≡ 16 (mod 40): d = 8 | 16 → bagi 8: 3x ≡ 2 (mod 5) → 3x ≡ 12 ⇒ x ≡ 4 (mod 5). Delapan solusi mod 40: <strong>{4, 9, 14, 19, 24, 29, 34, 39}</strong>. Cek: 24×4 = 96 = 2(40)+16 ✓. Latihan: selesaikan 24x ≡ 20 (mod 40) (0 solusi).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh terisi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua langkah bisa digabung di kepala tanpa menuliskan nilai d dan m/d.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kongruensi linier</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi empat kekeliruan teknis tersering saat menyelesaikan ax ≡ b (mod m) dan sistem dua kongruensi beserta cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Lupa mendaftar semua d solusi modulo m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kebiasaan berhenti setelah menemukan satu solusi x_0 padahal gcd(a, m) = d &gt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala: hanya menulis x = 2 untuk 6x ≡ 12 (mod 9)</li>
    <li>Solusi hilang: 5 dan 8</li>
    <li>Perbaikan: wajib tambahkan k·(m/d) untuk k = 0..d−1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menemukan satu solusi saja baru separuh jalan ketika d &gt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah elemen jawaban Anda terhadap angka d = gcd(a, m) sebelum mengakhiri soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10x ≡ 15 (mod 25), d = 5 sehingga wajib ada 5 solusi: {4, 9, 14, 19, 24}. Jika jawaban hanya berisi 'x = 4', 80% solusi hilang! Latihan: cari 3 solusi hilang dari 'x = 1' untuk 4x ≡ 4 (mod 16).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 3 &amp; Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kelengkapan solusi pada seluruh soal Bab 14. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti segera setelah kalkulator atau tebakan memberi satu nilai x yang cocok.</p>

  </details>

  <details>
  <summary><h3>B. Memakai d bukan m/d sebagai jarak antar-solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan banyaknya solusi (d) dari jarak antar-solusi berurutan (s = m/d).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gagal pada 6x ≡ 12 (mod 15): d = 3, m/d = 5</li>
    <li>Salah: {2, 2+3=5, 2+6=8} → cek 6×5=30≡0 ≠ 12!</li>
    <li>Benar: {2, 2+5=7, 2+10=12}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antar-solusi selalu sebesar modulus tereduksi (m/d), bukan banyaknya solusi (d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis eksplisit kedua angka berbeda ini: 'banyak = d, jarak = m/d'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 12 (mod 15), banyak solusi 3 dan jarak 5 → {2, 7, 12}. Jika d = m/d (misal mod 9, d=3), kesalahan ini kebetulan tak terlihat — tetapi langsung gagal pada mod 15! Latihan: bedakan d dan m/d pada 8x ≡ 4 (mod 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 3A.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah hitung tersering setelah menemukan x_0. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menambahkan nilai FPB (d) untuk mencari solusi berikutnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tanda pada substitusi mundur Euclid</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi dan memperbaiki kesalahan tanda negatif pada koefisien Bézout s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu cek apakah a·s + m·t = d (bukan −d atau angka lain)</li>
    <li>Gunakan tabel Euclid maju (Bab 5B) bila rawan salah tanda</li>
    <li>Bila hasilnya −d, cukup balik tanda s menjadi −s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu tanda minus yang terbalik di tengah substitusi mundur menghasilkan negatif invers (−ā), bukan invers ā.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung (a·s) mod m: bila muncul m − 1 (alias −1) bukan +1, berarti s hanya perlu dikali −1!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika substitusi mundur 17x ≡ 1 (mod 43) keliru memberi s = 5, cek: 17×5 = 85 ≡ −1 (mod 43) → cukup balik menjadi s = −5 ≡ <strong>38</strong> (mod 43)! Latihan: periksa apakah s = 4 adalah invers atau negatif invers dari 3 mod 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 5A.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian perhitungan modulus besar. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh algoritma dari awal saat sebenarnya hanya terbalik tanda di baris terakhir.</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan m·n alih-alih KPK(m, n) pada sistem tak koprima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan penentuan periode solusi gabungan saat gcd(m, n) &gt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>KPK(m, n) = mn / gcd(m, n)</li>
    <li>Jika gcd(m, n) &gt; 1, memakai mn menghasilkan jawaban berulang</li>
    <li>Cek syarat konsistensi d | (b − a)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode sejati dua kejadian berulang m dan n selalu KPK(m, n), bukan sekadar hasil kalinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(m, n) sebelum menggabungkan dua kongruensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 2 (mod 4) dan x ≡ 4 (mod 6): KPK(4, 6) = 12 (bukan 24!), sehingga solusi unik mod 12 adalah x ≡ <strong>10</strong> (mod 12). Latihan: uji konsistensi x ≡ 1 (mod 4) dan x ≡ 4 (mod 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan Bab 7B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman penting menjelang Buku 08 (CRT). Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua modulus secara otomatis tanpa memeriksa FPB-nya.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa akhir empat titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan cek cepat empat titik sebelum menyerahkan penyelesaian soal kongruensi linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Sudah cek d | b?</li>
    <li>2. Jumlah solusi tepat = d?</li>
    <li>3. Jarak antar-solusi tepat = m/d?</li>
    <li>4. Semua solusi sudah disubstitusi balik dan di dalam [0, m−1]?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat cek sederhana menangkap seluruh cacat umum pada penyelesaian manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keempat cek pada paket latihan Bab 13–14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal 6x ≡ 12 (mod 15), cek 2 (3 solusi), cek 3 (jarak 5), dan cek 4 (2, 7, 12 semuanya memberi 12 mod 15) memastikan jawaban bebas salah. Latihan: audit satu solusi buatan teman.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum latihan Bab 13–14. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek substitusi balik pada solusi terakhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan FPB satu</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpadu ini melatih penyelesaian cepat persamaan kongruensi linier dengan gcd(a, m) = 1 (solusi unik) menggunakan invers, trik tambah m, dan algoritma Euclid.</p>

  <details>
  <summary><h3>A. Paket soal modulus kecil (trik tambah m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan tiga persamaan koefisien kecil dengan menambahkan kelipatan m pada b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>3x ≡ 2 (mod 11)</li>
    <li>5x ≡ 4 (mod 13)</li>
    <li>4x ≡ 3 (mod 15)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua persamaan ini memiliki gcd(a, m) = 1 sehingga tepat memiliki 1 solusi unik mod m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan m pada b sampai habis dibagi a, lalu bagi langsung dengan a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>3x ≡ 2 (mod 11): 2+22=24 → <strong>x ≡ 8</strong> (mod 11). 5x ≡ 4 (mod 13): 4+26=30 → <strong>x ≡ 6</strong> (mod 13). 4x ≡ 3 (mod 15): 3+45=48 → <strong>x ≡ 12</strong> (mod 15). Latihan: selesaikan 3x ≡ 1 (mod 17).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus gcd(a, m) = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4C dan Bab 6B. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mencari kelipatan m sebelum hasilnya benar-benar habis dibagi a.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal memakai invers khusus (a = 2 dan −1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan dengan koefisien 2 dan m − 1 secara instan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>2x ≡ 9 (mod 17)</li>
    <li>2x ≡ 5 (mod 23)</li>
    <li>16x ≡ 7 (mod 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus 2^{-1} ≡ (m+1)/2 (m ganjil) dan (−1)^{-1} ≡ −1 menghemat langkah penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti 2^{-1} dengan (m+1)/2 lalu kalikan b dan reduksi mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>2x ≡ 9 (mod 17): 9×9 = 81 ≡ <strong>13</strong> (mod 17). 16x ≡ 7 (mod 17): −x ≡ 7 ⇒ <strong>x ≡ 10</strong> (mod 17). Latihan: selesaikan 2x ≡ 11 (mod 31).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan jalan pintas Bab 4D.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4D. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi 81 mod 17 menjadi 13.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal memakai tabel Euclid Diperluas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan invers dan solusi unik pada modulus dua digit menggunakan tabel maju.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>11x ≡ 5 (mod 29)</li>
    <li>17x ≡ 3 (mod 37)</li>
    <li>Cek invarian a·s ≡ r mod m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel maju menjaga konsistensi tanda pada modulus prima dua digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari s dari tabel Euclid lalu kalikan b dan reduksi mod m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>11x ≡ 5 (mod 29): 29=2(11)+7, 11=1(7)+4, 7=1(4)+3, 4=1(3)+1 → 11^{-1} ≡ 8 (mod 29, cek 88=3×29+1). Maka x ≡ 8×5 = 40 ≡ <strong>11</strong> (mod 29)! Latihan: selesaikan 17x ≡ 3 (mod 37) (17^{-1}≡24, x≡35).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan Euclid diperluas.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5B. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan invers 8 dengan ruas kanan b = 5.</p>

  </details>

  <details>
  <summary><h3>D. Paket soal reduksi faktor (a, b) koprima dengan m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan berkoefisien besar sebelum mencari invers.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>15x ≡ 25 (mod 19)</li>
    <li>24x ≡ 36 (mod 29)</li>
    <li>Pastikan FPB faktor dengan m = 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membuang faktor bersama (a, b) yang relatif prima terhadap m membuat perhitungan sekejap selesai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek gcd(c, m) = 1 dulu, lalu bagi a dan b dengan c tanpa mengubah m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>15x ≡ 25 (mod 19): coret 5 → 3x ≡ 5 (mod 19) → 3x ≡ 24 → <strong>x ≡ 8</strong> (mod 19)! Cek: 15×8=120=5(19)+25 ✓. Latihan: selesaikan 24x ≡ 36 (mod 29) (coret 12 → 2x≡3 → x≡16).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penyederhanaan cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6C. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor bersama padahal lupa memeriksa koprimalitasnya terhadap m.</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan terstruktur dan verifikasi substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keempat paket latihan Bab 13A–13D lewat substitusi langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi hasil akhir ke ruas kiri persamaan awal</li>
    <li>Cek seluruh jawaban di rentang [0, m−1]</li>
    <li>Ringkasan metode tercepat per soal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi tunggal memastikan akurasi 100% seluruh himpunan latihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (a·x − b) mod m; harus tepat = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek 13A-1: 3(8) − 2 = 22 = 2×11 (0 mod 11 ✓). Cek 13C-1: 11(11) − 5 = 116 = 4×29 (0 mod 29 ✓). Latihan: cek substitusi 13D-2 (x=16 pada 24x≡36 mod 29).</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin Bab 12E. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mengecek ulang setelah operasi perkalian b × ā.</p>

  </details>

  <details>
  <summary><h3>F. Latihan cepat menghitung invers dari solusi persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan hasil ax ≡ b (mod m) saat b = 1 untuk mengenali invers a mod m seketika.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>4x ≡ 1 (mod 25)</li>
    <li>9x ≡ 1 (mod 20)</li>
    <li>Tulis hasil dalam [1, m−1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus khusus b = 1 tepat mendefinisikan invers perkalian modulo m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode tercepat dan cek a·x ≡ 1 (mod m).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>4x ≡ 1 (mod 25): 1+75=76 → <strong>x = 19</strong> (4×19=76≡1). 9x ≡ 1 (mod 20): 1+80=81 → <strong>x = 9</strong> (9×9=81≡1). Latihan: cari invers 7 mod 30.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar invers.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 sebelum latihan FPB &gt; 1 Bab 14. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis angka negatif seperti −6 alih-alih 19 sebagai invers mod 25.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan FPB lebih dari satu</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penyaringan syarat d | b, penyederhanaan (a/d)x ≡ (b/d) (mod m/d), dan pembangkitan lengkap seluruh d solusi modulo m.</p>

  <details>
  <summary><h3>A. Paket soal penyaringan ada vs. tidak ada solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan persamaan yang punya solusi dari yang mustahil dalam satu set campuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>6x ≡ 8 (mod 10)</li>
    <li>6x ≡ 9 (mod 10)</li>
    <li>12x ≡ 20 (mod 28)</li>
    <li>12x ≡ 18 (mod 28)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat tunggal d | b langsung memisahkan kasus sah dan mustahil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(a, m) untuk keempat soal lalu cek sisa b mod d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>6x≡8 (mod 10): d=2|8 (2 solusi); 6x≡9 (mod 10): d=2∤9 (0 solusi); 12x≡20 (mod 28): d=4|20 (4 solusi); 12x≡18 (mod 28): d=4∤18 (0 solusi). Latihan: uji 14x ≡ 21 (mod 49) dan 14x ≡ 22 (mod 49).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan Bab 2 &amp; Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2A. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyederhanakan 6x ≡ 9 (mod 10) padahal 9 tidak habis dibagi 2.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal lengkap 2 hingga 4 solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendaftar seluruh solusi tidak kongruen mod m untuk dua persamaan ber-FPB 2 dan 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>6x ≡ 8 (mod 10) → {3, 8}</li>
    <li>12x ≡ 20 (mod 28) → {4, 11, 18, 25}</li>
    <li>Sertakan bentuk ringkas mod m/d</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap solusi ringkas mod m/d terpecah rapi menjadi d solusi di [0, m−1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi a, b, m dengan d → selesaikan mod m/d → tambah k·(m/d).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>6x≡8 (mod 10): bagi 2 → 3x≡4 (mod 5) → x≡3 (mod 5) → <strong>{3, 8}</strong>! 12x≡20 (mod 28): bagi 4 → 3x≡5 (mod 7) → x≡4 (mod 7) → <strong>{4, 11, 18, 25}</strong>! Latihan: selesaikan 9x ≡ 15 (mod 24).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan Bab 6A.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 3A &amp; Bab 6A. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan d = 4 alih-alih m/d = 7 pada solusi 12x ≡ 20 (mod 28).</p>

  </details>

  <details>
  <summary><h3>C. Paket soal FPB besar (5 dan 6 solusi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan dua persamaan dengan banyak solusi (15x ≡ 20 mod 35 dan 18x ≡ 12 mod 30).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>d = 5 dan d = 6</li>
    <li>Jarak m/d = 7 dan m/d = 5</li>
    <li>Verifikasi semua solusi dalam [0, m−1]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mendaftar lengkap seluruh 5 dan 6 solusi menguji kedisiplinan urutan aritmetika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat x_0 terkecil lalu tambahkan m/d berturut-turut tepat d − 1 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>15x≡20 (mod 35): bagi 5 → 3x≡4 (mod 7) → x≡6 (mod 7) → <strong>{6, 13, 20, 27, 34}</strong>. 18x≡12 (mod 30): bagi 6 → 3x≡2 (mod 5) → x≡4 (mod 5) → <strong>{4, 9, 14, 19, 24, 29}</strong>. Latihan: selesaikan 20x ≡ 10 (mod 50).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan jumlah solusi besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ketelitian Bab 11A. Sumber: Burton (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di angka 27 dan lupa memasukkan 34 pada daftar 5 solusi mod 35.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek balik ujung daftar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ujung pertama (x_0) dan ujung terakhir (x_{d−1}) untuk seluruh jawaban Bab 14B–14C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah elemen tepat = d</li>
    <li>Cek selisih antar elemen berturutan tepat = m/d</li>
    <li>Substitusi balik x_0 dan x_{d−1}</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena semua solusi membentuk barisan aritmetika, memverifikasi kedua ujung sudah mengonfirmasi seluruh barisan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (x_{d−1} − x_0)/(d − 1) dan pastikan sama dengan m/d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada {6, 13, 20, 27, 34}: (34 − 6)/4 = 7 = m/d (tepat!); cek 15(34) = 510 = 14(35) + 20 ✓. Latihan: cek ujung {4, 9, 14, 19, 24, 29}.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat audit Bab 12E. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa elemen paling akhir dari daftar panjang.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat mengubah hasil ke rentang khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring seluruh solusi dari 15x ≡ 20 (mod 35) yang berada di dalam selang [40, 80].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan rumus umum x = 6 + 7k</li>
    <li>Cari k_min dan k_max untuk [40, 80]</li>
    <li>Daftar seluruh solusi sah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan Bab 8B dan Bab 14C menguji pemahaman praktis rentang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 40 ≤ 6 + 7k ≤ 80 → 4,86 ≤ k ≤ 10,57 → k ∈ {5..10}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solusi pada [40, 80]: <strong>{41, 48, 55, 62, 69, 76}</strong> (6 solusi!). Latihan: cari semua solusi di [1, 100] untuk 18x ≡ 12 (mod 30).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konversi interval.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 sebelum soal cerita Bab 15. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menaikkan 34 + 7 = 41 lalu mengira hanya ada 1–2 solusi tanpa menghitung batas atas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pembagian bersisa tetap</h2></summary>

<p><strong>Catatan:</strong> Bab studi soal cerita ini menerapkan penyelesaian kongruensi linier dan sistem dua kongruensi pada pembagian bersisa tetap benda atau peserta dalam kelompok.</p>

  <details>
  <summary><h3>A. Membaca konteks pembagian bersisa tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan kalimat pembagian kotak/barisan bersisa tetap menjadi sistem kongruensi linier sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: dibagi 6 sisa 4, dibagi 10 sisa 4</li>
    <li>Contoh batas rentang 100 ≤ n ≤ 200</li>
    <li>Identifikasi apakah koefisien x = 1 atau bukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kalimat 'bila dibagi per m tersisa r' langsung menjadi x ≡ r (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis seluruh syarat dan batas rentang sebelum mulai menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sekelompok siswa berjumlah antara 100–200 orang. Jika berbaris per 6 tersisa 4, per 10 tersisa 4, dan per 7 tidak bersisa (habis dibagi 7). Berapa tepatnya jumlah siswa? Latihan: tuliskan tiga baris kongruensinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pemodelan kongruensi sederhana (CRT penuh berada di Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7A–7D ke konteks nyata. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar letak pembagi dan sisa saat memodelkan kalimat cerita.</p>

  </details>

  <details>
  <summary><h3>B. Menggabungkan dua syarat bersisa sama dengan KPK</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai trik Bab 7D untuk menyatukan x ≡ 4 (mod 6) dan x ≡ 4 (mod 10) menjadi x ≡ 4 (mod 30).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>KPK(6, 10) = 30</li>
    <li>Penulisan x = 30k + 4</li>
    <li>Hemat langkah dibanding substitusi panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena kedua pembagian memiliki sisa sama r = 4, bilangan x − 4 merupakan kelipatan bersama 6 dan 10, yakni kelipatan KPK(6, 10) = 30.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan KPK (bukan hasil kali 6×10 = 60!) untuk menggabungkan kedua syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Didapat bentuk ringkas <strong>x = 30k + 4</strong>. Nilai-nilai awal: 4, 34, 64, 94, 124, 154, 184. Latihan: cek bahwa setiap angka tersebut memang bersisa 4 saat dibagi 6 maupun 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung Bab 7D.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pemecahan masalah dua–tiga syarat. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kelipatan 60 sehingga melewatkan solusi 94, 154, dan 184.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan kongruensi linier ketiga (mod 7)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan x = 30k + 4 ke syarat x ≡ 0 (mod 7) untuk memperoleh nilai k tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>30k + 4 ≡ 0 (mod 7) ⇒ 2k ≡ 3 (mod 7)</li>
    <li>Invers 2 mod 7 adalah 4 → k ≡ 12 ≡ 5 (mod 7)</li>
    <li>Substitusi kembali ke x = 30(7t+5) + 4 = 210t + 154</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah ini tepat merupakan penyelesaian satu persamaan kongruensi linier 2k ≡ 3 (mod 7) menggunakan alat Bab 4!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi koefisien 30 mod 7 menjadi 2, pindahkan 4 ke kanan (−4 ≡ 3), lalu kalikan invers 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh k = 7t + 5 → x = 30(7t+5) + 4 = <strong>210t + 154</strong>! Pada rentang 100 ≤ x ≤ 200, satu-satunya solusi adalah <strong>x = 154 siswa</strong>! Latihan: cari jumlah siswa terkecil di atas 300 (364).</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi penuh Bab 4 dan Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana seluruh alat Buku 07 bersinergi. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 2k ≡ 4 (mod 7) karena lupa memindahkan +4 menjadi −4 ≡ 3.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi penuh jawaban ke teks soal cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi 154 dengan 6, 10, dan 7 secara langsung untuk memastikan semua syarat terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>154 = 25×6 + 4 (sisa 4 ✓)</li>
    <li>154 = 15×10 + 4 (sisa 4 ✓)</li>
    <li>154 = 22×7 + 0 (habis dibagi 7 ✓)</li>
    <li>100 ≤ 154 ≤ 200 ✓</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi balik memastikan tidak ada satu pun salah tanda atau salah KPK.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan seluruh hasil pembagian singkat di akhir jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Keempat syarat cocok sempurna pada <strong>154 siswa</strong>. Latihan: selidiki apakah soal masih punya solusi bila batasnya diubah menjadi 200 ≤ x ≤ 300 (tidak ada!).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit akhir soal cerita.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar Bab 12E. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada angka k = 5 dan lupa menghitung x = 30(5) + 4 = 154.</p>

  </details>

  <details>
  <summary><h3>E. Merumuskan solusi jika syarat ketiga diubah (sisa ≠ 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodifikasi soal menjadi x ≡ 2 (mod 7) untuk melatih fleksibilitas penyelesaian kongruensi linier.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>30k + 4 ≡ 2 (mod 7) ⇒ 2k ≡ −2 ≡ 5 (mod 7)</li>
    <li>k ≡ 4×5 = 20 ≡ 6 (mod 7)</li>
    <li>x = 210t + 184 → satu solusi di [100, 200]: 184!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah sisa hanya mengubah ruas kanan kongruensi sementara invers a^{-1} tetap sama (4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kembali invers 2^{-1} ≡ 4 (mod 7) tanpa mengulang perhitungan dari awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan sisa 2 mod 7: k ≡ 6 (mod 7) → x = 30(6) + 4 = <strong>184 siswa</strong>! Cek: 184 = 26(7) + 2 ✓. Latihan: cari solusi untuk sisa 1 mod 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan variasi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebelum Bab 16 tentang menaksir banyak solusi. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang invers dari awal walau koefisien 2 dan modulus 7 tidak berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat banyaknya solusi kongruensi linier maupun sistem pada rentang besar tanpa mendaftar setiap angkanya satu per satu.</p>

  <details>
  <summary><h3>A. Menaksir jumlah solusi di [1, N] dengan rumus cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aproksimasi N / (m/d) = d·N / m untuk memperkirakan banyaknya solusi dalam rentang panjang N.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tepat sama bila m/d membagi habis N</li>
    <li>Galat pembulatan paling banyak ±1 solusi</li>
    <li>Cek dulu apakah d | b!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila d = gcd(a, m) | b, kepadatan solusi adalah tepat d per m bilangan bulat berurutan, sehingga dalam rentang panjang N terdapat ⌊dN/m⌋ atau ⌈dN/m⌉ solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = gcd(a, m); bila d ∤ b langsung jawab <strong>0</strong>; bila d | b hitung d·N / m.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 6x ≡ 12 (mod 15) (d=3, jarak 5) di rentang [1, 100]: taksiran = 3×100/15 = <strong>20 solusi</strong> (tepat eksak!). Latihan: taksir banyak solusi 8x ≡ 16 (mod 20) di [1, 250].</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus kongruensi linier satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3D menjadi alat estimasi kilat. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung dN/m tanpa mengecek terlebih dahulu bahwa d | b (bila tidak, jumlahnya 0!).</p>

  </details>

  <details>
  <summary><h3>B. Menentukan kapan jumlah solusi adalah ⌊N/s⌋ atau +1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara tepat cara menghitung jumlah solusi di [1, N] menggunakan sisa N mod s.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis N = q·s + r dengan s = m/d dan 0 ≤ r &lt; s</li>
    <li>Jika 1 ≤ x_0 ≤ r (dengan x_0 ∈ [1, s]), ada q + 1 solusi</li>
    <li>Selain itu, ada tepat q solusi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan x_0 positif terkecil di [1, s], sisa potongan r di ujung kanan menentukan apakah satu solusi tambahan masih muat di [1, N].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai x_0 terhadap r = N mod s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 3 (mod 7) (s=7) di [1, 50]: 50 = 7(7) + 1 (q=7, r=1). Karena x_0 = 3 &gt; r = 1, jumlahnya tepat <strong>7 solusi</strong> (3,10,17,24,31,38,45). Bila x_0 = 1 (≤ 1), jumlahnya 8 solusi! Latihan: uji untuk x ≡ 4 (mod 7) di [1, 60].</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus eksak interval [1, N].</p>

  <h4>Keterkaitan</h4>
  <p>Mempertajam estimasi Bab 16A menjadi hitung eksak. Sumber: Niven, Zuckerman, &amp; Montgomery (1991, Bab 2); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selalu ⌊N/s⌋ + 1 tanpa membandingkan x_0 terhadap r.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir solusi gabungan dua kongruensi di rentang [1, N]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai KPK(m, n) sebagai jarak s untuk menaksir kepadatan solusi sistem dua kongruensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan = 1 / KPK(m, n) bila konsisten</li>
    <li>Langsung 0 bila gcd(m, n) ∤ (b − a)</li>
    <li>Contoh pada jendela satu tahun 365 hari</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah sistem dua kongruensi dipastikan konsisten, kepadatan solusinya sama dengan satu kemunculan per KPK(m, n) bilangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek konsistensi → hitung L = KPK(m, n) → taksir N / L.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu tahun (365 hari), pertemuan dua jadwal periode 6 hari dan 10 hari (KPK = 30) terjadi sekitar 365/30 ≈ <strong>12 kali</strong> (eksak 12 atau 13 tergantung hari pertama!). Latihan: taksir berapa kali jadwal 4 dan 9 hari bertemu dalam 100 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Kepadatan sistem dua persamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7B ke kajian kasus jadwal Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi N dengan m·n (60) alih-alih KPK (30) saat dua periode tidak relatif prima.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung fraksi solusi yang juga memenuhi syarat genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai bagaimana tambahan syarat x ≡ 0 (mod 2) memangkas separuh jumlah solusi (bila s ganjil).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika s ganjil: tepat separuh solusi genap dan separuh ganjil</li>
    <li>Jika s genap: seluruh solusi sama-sama genap atau sama-sama ganjil</li>
    <li>Contoh praktis filter tambahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat paritas dari barisan aritmetika x_0 + k·s ditentukan penuh oleh paritas beda s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa paritas s dan x_0 terlebih dahulu sebelum membagi dua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = 2 + 4k (s=4 genap, x_0=2 genap), <strong>100%</strong> solusi genap (0% ganjil!). Untuk x = 2 + 5k (s=5 ganjil), tepat <strong>50%</strong> genap dan 50% ganjil. Latihan: tentukan fraksi solusi genap dari 6x ≡ 12 (mod 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis paritas cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 17 tentang pengulangan sisa. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan syarat 'genap' selalu memotong jumlah solusi tepat separuhnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat menaksir empat skenario</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan taksiran dan nilai eksak banyak solusi untuk empat soal rentang besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>9x ≡ 12 (mod 15) di [1, 100]</li>
    <li>4x ≡ 6 (mod 12) di [1, 500]</li>
    <li>x ≡ 2 (mod 7) di [1, 365]</li>
    <li>2x ≡ 3 (mod 6) di [1, 1000]</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan melatih kepekaan membedakan 0 solusi dari ratusan solusi dalam hitungan detik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek FPB terlebih dahulu sebelum menghitung N/s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>9x≡12 (mod 15): d=3|12, s=5 → 20 solusi. 4x≡6 (mod 12): d=4∤6 → <strong>0 solusi</strong>! 2x≡3 (mod 6): d=2∤3 → <strong>0 solusi</strong>! Latihan: cari jumlah eksak x ≡ 2 (mod 7) di [1, 365] (hasil: 52 solusi).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan estimasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum pola pengulangan Bab 17. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung 500/3 untuk 4x ≡ 6 (mod 12) padahal soal itu sama sekali tak punya solusi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kongruensi dan pengulangan sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan fenomena periodisitas pada barisan nilai ax mod m, orbit pertemuan dua langkah siklik, serta jembatan menuju algoritma penjadwalan dan hash linier.</p>

  <details>
  <summary><h3>A. Siklus sisa ax mod m saat x berjalan 0, 1, 2, ...</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa barisan sisa (ax mod m) selalu membentuk permutasi penuh bila gcd(a, m) = 1 atau sub-siklus berulang berperiode m/d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah nilai unik yang dikunjungi tepat = m/d</li>
    <li>Seluruh residu tercapai tepat ketika gcd(a, m) = 1</li>
    <li>Contoh visual slot memori hash h(k) = (a·k + b) mod m</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan y ≡ ax + b (mod m), himpunan seluruh nilai y yang mungkin tepat adalah kelas-kelas residu y ≡ b (mod d) dengan d = gcd(a, m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung m/d untuk langsung mengetahui panjang siklus kunjungan sebelum kembali ke titik awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi hash h(k) = (6k + 1) mod 10 (d=2): hanya mengunjungi 5 slot {1, 7, 3, 9, 5} lalu mengulang! Sebaliknya h(k) = (7k + 1) mod 10 (d=1) mengunjungi seluruh 10 slot. Latihan: tentukan banyak slot unik h(k) = (4k + 3) mod 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan dasar; struktur hash lanjutan berada di Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3A dan Bab 10B ke sistem modern. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih konstanta pengali a yang tidak relatif prima terhadap ukuran tabel hash m.</p>

  </details>

  <details>
  <summary><h3>B. Jarak waktu pertemuan dua benda melingkar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan selang waktu antara dua pertemuan benda bergerak berkecepatan tetap v_1 dan v_2 pada lintasan melingkar sepanjang L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat bertemu: (v_1 − v_2)·t ≡ d_0 (mod L)</li>
    <li>Kecepatan relatif v_rel = |v_1 − v_2|</li>
    <li>Penggunaan kongruensi linier untuk waktu pertemuan pertama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua benda pada lintasan keliling L bertemu ketika selisih jarak tempuhnya merupakan kelipatan bulat L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun |v_1 − v_2|·t ≡ jarak_awal (mod L) → selesaikan t memakai prosedur Bab 11A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lintasan 12 km: pelari A (v=7 km/j) dan B (v=3 km/j) mulai dari jarak 8 km (B di depan). Bertemu saat (7−3)t ≡ 8 (mod 12) ⇒ 4t ≡ 8 (mod 12) → t ≡ 2 (mod 3) → bertemu pertama pada <strong>t = 2 jam</strong> (lalu 5, 8, 11 jam!). Latihan: cari waktu bertemu bila mulai dari jarak 6 km.</p>

  <h4>Batas Cakupan</h4>
  <p>Gerak melingkar seragam diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas model roda tunggal Bab 10A ke dua objek. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua kecepatan saat kedua pelari berlari ke arah yang sama (seharusnya dikurangi!).</p>

  </details>

  <details>
  <summary><h3>C. Pembangkit bilangan acak semu linier (LCG)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan rumus rekurensi X_{n+1} ≡ (a·X_n + c) (mod m) sebagai aplikasi klasik aritmetika modular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran modulus m dalam membatasi periode maksimum</li>
    <li>Contoh urutan kecil m = 9, a = 4, c = 1, X_0 = 2</li>
    <li>Syarat kualitatif periode penuh tanpa membahas teorema Hull–Dobell penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linear Congruential Generator (LCG) membangkitkan barisan tampak acak melalui kongruensi linier berulang modulo m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung X_1, X_2, X_3, ... secara berurutan hingga nilai kembali sama dengan X_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan m=9, a=4, c=1, X_0=2: X_1=0, X_2=1, X_3=5, X_4=3, X_5=4, X_6=8, X_7=6, X_8=7, X_9=2 (periode penuh 9!). Latihan: hitung 5 suku pertama untuk m=8, a=5, c=3, X_0=1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi kecil; pengujian statistik keacakan berada di Statistika/Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan kongruensi linier dalam komputasi. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua pilihan (a, c, m) otomatis menghasilkan periode penuh sepanjang m.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari tabrakan pada penjadwalan slot berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kondisi gcd(langkah, m) = 1 untuk menjamin setiap slot waktu terisi merata sebelum berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan langkah 3 vs. langkah 4 pada siklus 12 slot</li>
    <li>Contoh pembagian jadwal piket agar semua anggota kebagian</li>
    <li>Desain sederhana tanpa bentrok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan langkah yang relatif prima terhadap jumlah slot memastikan distribusi adil penuh dalam satu siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan gcd(a, m) = 1 setiap kali merancang rotasi siklik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jadwal piket 7 ruang dengan rotasi lompatan +2 (gcd(2,7)=1) mengunjungi seluruh 7 ruang sekali dalam 7 hari. Pada 6 ruang, lompatan +2 (gcd=2) hanya mengunjungi 3 ruang berulang kali! Latihan: sebutkan semua langkah valid (1–9) untuk rotasi 10 slot.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi desain operasional sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kajian kasus jadwal Bab 18. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih langkah rotasi genap pada jumlah slot genap sehingga separuh slot tak pernah tersentuh.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat satu masalah pertemuan dan satu LCG</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan waktu pertemuan dua sinyal berputar dan memverifikasi panjang siklus LCG kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal mod 15: v_rel = 4, jarak awal 7</li>
    <li>LCG m = 10, a = 3, c = 1, X_0 = 0</li>
    <li>Verifikasi langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengukuhkan penguasaan terapan sebelum kajian kasus penutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kongruensi memakai trik tambah m dan catat seluruh siklus LCG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal: 4t ≡ 7 (mod 15) → 7+45=52 → <strong>t = 13</strong>. LCG: 0 → 1 → 4 → 3 → 0 (hanya periode 4, bukan 10!). Latihan: cari waktu pertemuan kedua sinyal.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan terapan singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus Bab 18. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat berhenti pada LCG begitu angka pertama berulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus sisa pembagian jadwal berkala</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alur penyelesaian persamaan kongruensi linier dan sistem dua kongruensi untuk menyusun jadwal perawatan bersama mesin pabrik selama satu tahun (365 hari).</p>

  <details>
  <summary><h3>A. Membaca konteks jadwal dan memodelkan kongruensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan dua jadwal perawatan berkala: Mesin A tiap 6 hari (mulai hari ke-2) dan Mesin B tiap 10 hari (mulai hari ke-4) dalam rentang hari [1, 365].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jadwal A: x ≡ 2 (mod 6)</li>
    <li>Jadwal B: x ≡ 4 (mod 10)</li>
    <li>Identifikasi apakah kedua mesin akan pernah bersamaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model sistem dua kongruensi menangkap tepat seluruh hari x ketika kedua perawatan jatuh pada hari yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua kongruensi, hitung d = gcd(6, 10) = 2, dan uji konsistensi d | (4 − 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena d = 2 membagi habis (4 − 2) = 2, kedua mesin <strong>PASTI</strong> akan dirawat bersamaan secara berkala! Latihan: periksa apakah keduanya pernah bersamaan bila Mesin B digeser mulai hari ke-5.</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset jadwal sintetis 365 hari; sistem ≥ 3 mesin berada di Buku 08 (CRT).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2A dan Bab 7B pada kasus industri. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyusun tabel 365 hari tanpa mengecek konsistensi FPB terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan sistem dengan substitusi &amp; kongruensi linier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah x = 6k + 2 ke kongruensi mod 10, menyederhanakan FPB, dan memperoleh solusi umum x ≡ 14 (mod 30).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>6k + 2 ≡ 4 (mod 10) ⇒ 6k ≡ 2 (mod 10)</li>
    <li>Bagi 2: 3k ≡ 1 (mod 5) → k ≡ 2 (mod 5)</li>
    <li>Substitusi kembali: x = 6(5t+2) + 2 = 30t + 14</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu siklus pertemuan lengkap berulang tepat setiap KPK(6, 10) = 30 hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan mengalikan 6 dengan 5t sehingga diperoleh periode 30 (bukan 60).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Solusi umum: <strong>x ≡ 14 (mod 30)</strong>. Hari pertemuan pertama adalah hari ke-<strong>14</strong>, diikuti hari ke-44, 74, 104, ...! Latihan: cek substitusi balik x = 14 dan x = 44 pada kedua jadwal.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi Bab 6A dan Bab 7B.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan alur penuh Buku 07 dalam satu kajian utuh. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis periode pengulangan 60 hari karena lupa membagi 6×10 dengan gcd(6,10) = 2.</p>

  </details>

  <details>
  <summary><h3>C. Mencari jumlah dan daftar lengkap pertemuan dalam 365 hari</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan berapa kali kedua mesin bertemu dalam rentang [1, 365] menggunakan metode eksak Bab 16B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>365 = 12(30) + 5 (q = 12, r = 5)</li>
    <li>Karena x_0 = 14 &gt; r = 5 → tepat <strong>12 kali</strong>!</li>
    <li>Pertemuan terakhir: 14 + 11(30) = hari ke-344</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan rumus q dan r memastikan tidak ada kesalahan hitung ujung hari ke-365.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji t = 11 (344 ≤ 365, sah) dan t = 12 (374 &gt; 365, lewat tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar 12 hari perawatan bersamaan: <strong>{14, 44, 74, 104, 134, 164, 194, 224, 254, 284, 314, 344}</strong>. Latihan: tentukan berapa hari perawatan bersamaan yang jatuh pada hari Minggu (x ≡ 0 mod 7 → cek 14 ≡ 0!).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi eksak Bab 8B &amp; Bab 16B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori interval dan jadwal tahunan. Sumber: Rosen (2011, Bab 4); Niven, Zuckerman, &amp; Montgomery (1991, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 13 kali karena salah mengira ⌊365/30⌋ + 1 selalu berlaku.</p>

  </details>

  <details>
  <summary><h3>D. Menambahkan syarat hari Minggu (sistem tiga kongruensi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan hari perawatan bersamaan yang juga jatuh tepat pada hari Minggu (x ≡ 0 mod 7, bila hari 0 = Minggu).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>x = 30t + 14 ≡ 0 (mod 7)</li>
    <li>Reduksi 30 ≡ 2 dan 14 ≡ 0 → 2t ≡ 0 (mod 7) ⇒ t ≡ 0 (mod 7)</li>
    <li>Terjadi setiap 210 hari: hari ke-14 dan hari ke-224!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan modulus prima 7 yang koprima dengan 30 membuat siklus penuh berlipat menjadi 30 × 7 = 210 hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kongruensi atas t lalu kembalikan ke rentang [1, 365].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 pertemuan setahun, tepat <strong>2 kali</strong> jatuh pada hari Minggu, yaitu <strong>hari ke-14</strong> dan <strong>hari ke-224</strong>! Latihan: cari kapan keduanya bertemu pada hari Rabu (x ≡ 3 mod 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi alami menuju Teorema Sisa Tiongkok Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 07 langsung ke pembuka Buku 08. Sumber: Rosen (2011, Bab 4); Burton (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperiksa bahwa 14 + 210 = 224 masih di bawah 365.</p>

  </details>

  <details>
  <summary><h3>E. Arsip verifikasi dan jembatan menuju Buku 08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh hasil verifikasi jadwal dan peta langkah lanjut menuju Teorema Sisa Tiongkok (CRT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 14 dan 224 habis dibagi 7, ≡ 2 (mod 6), ≡ 4 (mod 10)</li>
    <li>Rekomendasi praktis menggeser jadwal Mesin B 1 hari jika ingin menghindari bentrok!</li>
    <li>Transisi ke Buku 08 (*Teorema Sisa Tiongkok dan Sistem Kongruensi*)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah jadwal awal Mesin B dari hari ke-4 menjadi hari ke-5 langsung membuat d = 2 ∤ (5 − 2) = 3 sehingga kedua mesin <strong>TIDAK PERNAH</strong> bentrok selamanya!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat solusi jadwal serta opsi desain anti-bentrok berbasis syarat FPB Bab 2A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsip: bentrok di {14, 44, ..., 344} (12×/tahun, 2× di hari Minggu: 14 &amp; 224). Rekomendasi: geser Mesin B +1 hari (menjadi x ≡ 5 mod 10) → <strong>0 bentrok sepanjang tahun</strong>! Latihan: simpan pola ini sebagai templat audit jadwal bengkel.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 07 langsung ke Buku 08. Sumber: Burton (2011, Bab 4); Rosen (2011, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan daftar hari bentrok tanpa menyadari bahwa geseran 1 hari sudah menghapus seluruh bentrok.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Edisi ke-6). Boston: Addison-Wesley.</li>
</ul>
