<h1>Persamaan Kongruensi Linier dan Penyelesaiannya</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 02. Kongruensi dan Teorema Sisa | Berkas: Blueprint Buku 07.md | Level: SMA Olimpiade / Sarjana Awal | Struktur: 18 Bab, 91 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan kemampuan lengkap menganalisis dan menyelesaikan persamaan kongruensi linier ax ≡ b (mod m), meliputi uji syarat eksistensi d | b, pembuktian banyak solusi tepat d = gcd(a, m), metode invers perkalian, Algoritma Euclid Diperluas (substitusi mundur dan tabel maju), penyederhanaan modulus, pengantar sistem dua kongruensi, kesetaraan penuh dengan persamaan Diophantine linier ax + my = b, serta penafsiran dan penghitungan banyak solusi pada rentang nyata.</p>

<p><strong>Batas Cakupan:</strong> Persamaan kongruensi linier satu variabel, sistem dua kongruensi sederhana, serta kaitannya dengan Diophantine dua variabel dan masalah jadwal berkala. Sifat dasar kongruensi dan ciri habis-bagi dibahas pada Buku 06, sedangkan Teorema Sisa Cina penuh dan sistem tiga atau lebih kongruensi simultan dibahas pada Buku 08.</p>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Gagasan persamaan kongruensi linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan ax ≡ b (mod m) sebagai pencarian bilangan bulat x yang memenuhi syarat sisa perkalian.</p>
  <details>
  <summary><h3>A. Bentuk umum ax ≡ b (mod m) dan makna solusi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan persamaan aljabar biasa ax = b di ℝ dari kongruensi linier ax ≡ b (mod m) di ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu bilangan bulat x₀ merupakan solusi sah dari ax ≡ b (mod m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien a, konstanta b, dan modulus positif m</li>
    <li>Arti 'x memenuhi ax ≡ b (mod m)'</li>
    <li>Solusi sebagai kelas residu [x₀]_m, bukan satu angka tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi linier adalah persamaan berbentuk ax ≡ b (mod m) dengan a, b ∈ ℤ dan m ∈ ℤ⁺; jika x₀ solusi, maka seluruh kelas [x₀]_m adalah solusi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan x₀ ke ruas kiri ax₀. 2. Hitung (ax₀ − b) mod m. 3. Bila 0, maka x₀ solusi sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3x ≡ 4 (mod 7), x = 6 memberi 18 − 4 = 14 (habis dibagi 7), sehingga seluruh kelas [6]_7 = {..., −1, 6, 13, 20, ...} adalah solusi. Latihan: uji apakah x = 4 dan x = 9 solusi dari 6x ≡ 9 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kongruensi kuadratik atau berderajat tinggi (lihat Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung konsep kongruensi dasar dari Buku 06 (Rosen, 2011; Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis jawaban akhir sebagai pecahan b/a seperti 4/3.</p>
  </details>
  <details>
  <summary><h3>B. Solusi tidak kongruen modulo m (solusi berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghitung banyaknya solusi berbeda di dalam satu sistem residu lengkap {0, 1, ..., m−1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tak hingga banyaknya solusi bulat dari banyaknya kelas solusi unik modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa x = 6 dan x = 13 dihitung 1 solusi mod 7</li>
    <li>Pemetaan solusi ke himpunan {0, 1, ..., m−1}</li>
    <li>Konsep solusi dasar terkecil tak negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua solusi x_1 dan x_2 dianggap sama (ekuivalen) jika x_1 ≡ x_2 (mod m), dan berbeda jika x_1 ≢ x_2 (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari seluruh solusi di rentang 0 ≤ x &lt; m. 2. Hitung banyaknya elemen unik tersebut. 3. Sajikan jawaban dalam bentuk x ≡ x_i (mod m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 6x ≡ 9 (mod 15), terdapat tepat 3 solusi tidak kongruen modulo 15, yaitu x ≡ 4, 9, 14 (mod 15). Latihan: uji mengapa x = 19 bukan solusi keempat yang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu persamaan linier tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teorema banyak solusi pada Bab 3 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 'banyak solusinya tak hingga' saat soal menanyakan banyaknya solusi modulo m.</p>
  </details>
  <details>
  <summary><h3>C. Mereduksi koefisien a dan b modulo m sebelum menyelesaikan</h3></summary>
  <p><strong>Catatan:</strong> Memangkas ukuran koefisien agar penyelesaian persamaan lebih singkat dan minim galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan persamaan berkoefisien besar atau negatif menjadi 0 ≤ a', b' &lt; m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti a dengan a mod m dan b dengan b mod m</li>
    <li>Penanganan koefisien negatif a &lt; 0</li>
    <li>Kasus khusus a ≡ 0 (mod m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a ≡ a' (mod m) dan b ≡ b' (mod m), maka himpunan solusi ax ≡ b (mod m) identik dengan a'x ≡ b' (mod m) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi a ke 0..m−1. 2. Reduksi b ke 0..m−1. 3. Bila a' = 0, cek apakah b' = 0 (semua x solusi) atau b' ≠ 0 (tanpa solusi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 23x ≡ −11 (mod 7) langsung disederhanakan menjadi 2x ≡ 3 (mod 7), yang segera memberi x ≡ 5 (mod 7). Latihan: reduksi −19x ≡ 45 (mod 11).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan pernah mereduksi modulus m dengan dirinya sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sifat kompatibilitas Bab 2 Buku 06 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien negatif membutuhkan prosedur terpisah sebelum direduksi.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi geometris dan barisan pada lingkaran modulo m</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran visual melompat sejauh langkah a sebanyak x kali di sekeliling lingkaran {0..m−1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan banyaknya titik yang terjangkau lompatan a dengan d = gcd(a, m).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lompatan a pada jam berukuran m</li>
    <li>Sub-lingkaran berisi m/d titik bila d = gcd(a, m)</li>
    <li>Alasan b harus kelipatan d agar terjangkau</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik yang dapat dicapai dari 0 melalui kelipatan a modulo m tepat merupakan seluruh kelipatan d = gcd(a, m) di {0, ..., m−1} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambarkan lingkaran berisi m titik. 2. Mulai dari 0 dan lompat sejauh +a tiap langkah. 3. Perhatikan apakah target b tersentuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lingkaran mod 9 dengan lompatan a = 6, kita hanya mengunjungi titik {0, 6, 3}, sehingga target b = 5 tidak pernah tercapai (tanpa solusi). Latihan: tentukan semua titik yang dikunjungi lompatan 4 mod 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar visual menuju bukti eksistensi Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan barisan aritmetika Buku 06 dengan eksistensi solusi (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus berputar mencari solusi pada target yang secara struktur tidak terjangkau.</p>
  </details>
  <details>
  <summary><h3>E. Contoh awal kasus satu solusi, banyak solusi, dan tanpa solusi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan ketiga kemungkinan hasil penyelesaian ax ≡ b (mod m) secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola tiga kasus dasar sebelum mempelajari teorema formalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: tepat 1 solusi (misalnya 3x ≡ 4 mod 7)</li>
    <li>Kasus 2: d solusi (misalnya 6x ≡ 9 mod 15)</li>
    <li>Kasus 3: 0 solusi (misalnya 6x ≡ 5 mod 9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap persamaan kongruensi linier ax ≡ b (mod m) selalu berakhir pada tepat salah satu dari: tidak ada solusi, satu solusi unik mod m, atau d &gt; 1 solusi mod m (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa nilai d = gcd(a, m). 2. Cek apakah d | b. 3. Jika ya, ada tepat d solusi; jika tidak, 0 solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan: 3x ≡ 4 (mod 7) punya 1 solusi (x≡6); 6x ≡ 9 (mod 15) punya 3 solusi (4,9,14); 6x ≡ 5 (mod 9) tidak punya solusi. Latihan: klasifikasikan 4x ≡ 6 (mod 10) dan 4x ≡ 7 (mod 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal masing-masing kasus dibahas pada Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta pembuka bagi Bab 2 hingga Bab 6 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tanpa bukti bahwa semua kongruensi linier memiliki tepat satu solusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Syarat solusi ada</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan kriteria tunggal eksistensi solusi: ax ≡ b (mod m) memiliki solusi jika dan hanya jika gcd(a, m) membagi b.</p>
  <details>
  <summary><h3>A. Teorema eksistensi solusi melalui identitas Bezout</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan langsung kongruensi linier dengan persamaan Diophantine linier ax − my = b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan syarat perlu dan cukup d | b untuk keberadaan solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi ax ≡ b (mod m) ⇔ ∃y ∈ ℤ, ax − my = b</li>
    <li>Arah (⇒): d | a dan d | m ⇒ d | b</li>
    <li>Arah (⇐): identitas Bezout au + mv = d</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kongruensi ax ≡ b (mod m) memiliki solusi jika dan hanya jika d = gcd(a, m) membagi b (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m) dengan Euclid. 2. Uji apakah b mod d = 0. 3. Jika tidak, berhenti dan nyatakan himpunan solusi kosong ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 18x ≡ 30 (mod 42), d = gcd(18, 42) = 6; karena 6 | 30 maka solusi ada. Sebaliknya pada 18x ≡ 25 (mod 42), 6 ∤ 25 sehingga tak ada solusi. Latihan: uji keberadaan solusi dari 15x ≡ 21 (mod 35) dan 15x ≡ 20 (mod 35).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencarian solusi eksplisit (Bab 4–6).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan persamaan Diophantine Rumpun 01 dengan kongruensi linier (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan langkah invers saat gcd(a, m) &gt; 1.</p>
  </details>
  <details>
  <summary><h3>B. Kasus khusus gcd(a, m) = 1: jaminan selalu ada solusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa saat a dan m saling prima, setiap nilai b selalu menghasilkan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat saling prima untuk langsung memastikan keberadaan solusi unik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1 selalu membagi b untuk setiap b ∈ ℤ</li>
    <li>Contoh penting: m prima dengan a ≢ 0 (mod m)</li>
    <li>Implikasi keberadaan invers perkalian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1, maka untuk setiap b ∈ ℤ kongruensi ax ≡ b (mod m) memiliki tepat satu solusi modulo m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi gcd(a, m) = 1. 2. Khusus m prima, cukup pastikan m ∤ a. 3. Simpulkan tepat 1 solusi unik mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 11 (prima) dan a = 5, persamaan 5x ≡ 3 (mod 11) pasti punya tepat satu solusi mod 11 (yaitu x ≡ 5). Latihan: sebutkan syarat pada a agar ax ≡ b (mod 13) selalu bersolusi unik untuk semua b.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembentukan solusi dibahas di Bab 4 dan Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan SRT Buku 06 Bab 5 dengan persamaan linier (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua persamaan dengan m prima punya solusi meskipun a ≡ 0 (mod m).</p>
  </details>
  <details>
  <summary><h3>C. Uji cepat ketidakmungkinan (paritas, mod 3, mod 5)</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat penyaringan soal tanpa perlu menjalankan Euclid penuh untuk faktor kecil jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menolak persamaan mustahil seketika lewat faktor bersama sederhana seperti 2, 3, atau 5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a dan m genap tetapi b ganjil</li>
    <li>a dan m kelipatan 3 tetapi b bukan</li>
    <li>a dan m kelipatan 5 tetapi b tidak berakhiran 0/5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila terdapat satu pembagi bersama c | a dan c | m sehingga c ∤ b, maka ax ≡ b (mod m) pasti tanpa solusi (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai faktor prima kecil 2, 3, 5 pada a dan m. 2. Bila sama-sama membagi a dan m, periksa apakah juga membagi b. 3. Jika gagal, hentikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 14x ≡ 25 (mod 28) langsung ditolak karena 14 dan 28 genap sedangkan 25 ganjil. Latihan: identifikasi faktor penolak cepat bagi 21x ≡ 19 (mod 35) dan 15x ≡ 22 (mod 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji ketidakmungkinan; lolos 2, 3, 5 belum menjamin solusi ada bila ada faktor besar bersama.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan ciri habis-bagi Buku 06 pada tahap saring awal (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lolos uji faktor 2 cukup untuk menyimpulkan solusi pasti ada.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan dengan persamaan Diophantine ax + my = b</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan dua bahasa berbeda — kongruensi dan persamaan bulat dua variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah soal Diophantine ax + by = c ke dalam kongruensi ax ≡ c (mod b) atau by ≡ c (mod a).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih modulus lebih kecil agar hitungan lebih ringan</li>
    <li>Memulihkan variabel kedua y = (b − ax)/m</li>
    <li>Verifikasi pasangan (x, y) ∈ ℤ²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan ax + my = b bersolusi di ℤ² jika dan hanya jika ax ≡ b (mod m) bersolusi di ℤ (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil modulo terhadap koefisien terkecil. 2. Selesaikan kongruensi satu variabel yang muncul. 3. Substitusikan kembali untuk mencari variabel pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menyelesaikan 5x + 11y = 3, ambil mod 5 → 11y ≡ 3 (mod 5) → y ≡ 3 (mod 5). Ambil y = 3 ⇒ 5x = 3 − 33 = −30 ⇒ x = −6. Latihan: ubah 7x + 12y = 5 menjadi kongruensi mod 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian penuh Diophantine dua variabel dibahas di Rumpun 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan Bab 9 secara khusus (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda ketika mengembalikan nilai variabel y dari hasil x.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat memeriksa kelayakan parameter b</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis parametrik: nilai b mana saja di {0..m−1} yang membuat ax ≡ b (mod m) bersolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan mendaftar seluruh nilai b ∈ {0..m−1} yang memenuhi d | b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Banyaknya nilai b layak tepat m/d</li>
    <li>Bentuk himpunan b = 0, d, 2d, ..., m−d</li>
    <li>Kaitan dengan ukuran gambar fungsi x ↦ ax mod m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a dan m tetap dengan d = gcd(a, m), tepat ada m/d kelas residu b mod m yang membuat ax ≡ b (mod m) bersolusi (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m). 2. Hitung rasio m/d. 3. Daftarkan kelipatan d mulai dari 0 hingga m − d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 9x ≡ b (mod 15), d = 3 sehingga hanya ada 15/3 = 5 nilai b yang menghasilkan solusi, yakni b ∈ {0, 3, 6, 9, 12}. Latihan: tentukan berapa banyak b ∈ {0..23} agar 16x ≡ b (mod 24) bersolusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameterisasi a sebagai variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum menentukan banyaknya solusi per b layak pada Bab 3 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab banyaknya nilai b layak sebagai d alih-alih m/d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Banyak solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa saat d = gcd(a, m) membagi b, terdapat tepat d solusi tidak kongruen modulo m yang berjarak seragam m/d.</p>
  <details>
  <summary><h3>A. Teorema jumlah tepat d = gcd(a, m) solusi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan struktur seluruh himpunan solusi dari satu solusi khusus x₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dan membuktikan mengapa rumus x ≡ x₀ + k·(m/d) (mod m) untuk k = 0..d−1 memuat semua solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat x_1 ≡ x_0 (mod m/d) melalui aturan pencoretan</li>
    <li>Verifikasi bahwa semua d nilai berbeda mod m</li>
    <li>Verifikasi tidak ada solusi lain di luar daftar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d = gcd(a, m) membagi b dan x₀ adalah satu solusi khusus, maka tepat ada d solusi tidak kongruen mod m: x_k = x₀ + k(m/d) untuk k = 0, 1, ..., d−1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari satu solusi dasar x₀ ∈ [0, m/d − 1]. 2. Hitung langkah jarak L = m/d. 3. Tambahkan L berulang kali hingga tepat d nilai di [0, m−1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 12x ≡ 18 (mod 30): d = 6, L = 30/6 = 5, solusi dasar x₀ = 4. Keenam solusi mod 30 adalah 4, 9, 14, 19, 24, 29. Latihan: daftarkan semua solusi dari 9x ≡ 12 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila d | b (bila tidak, jumlah solusi = 0).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teorema eksistensi Bab 2 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan kelipatan d bukan m/d saat membangun solusi lainnya.</p>
  </details>
  <details>
  <summary><h3>B. Jarak antar-solusi dan struktur barisan aritmetika</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa seluruh d solusi tersebar merata pada lingkaran {0..m−1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi jarak antar-solusi dan solusi terbesar di bawah m dari solusi terkecil x₀.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih dua solusi berurutan selalu m/d</li>
    <li>Solusi terbesar selalu x₀ + (d−1)(m/d)</li>
    <li>Hubungan dengan sub-lingkaran mod m/d</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x₀ adalah solusi terkecil tak negatif dari ax ≡ b (mod m), maka 0 ≤ x₀ &lt; m/d dan solusi terbesar di bawah m adalah x₀ + m − m/d (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan x₀ direduksi ke 0 ≤ x₀ &lt; m/d. 2. Gunakan beda L = m/d untuk melihat sebaran seluruh d solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 18x ≡ 30 (mod 42), d = 6 dan L = 7; dari x₀ = 4 diperoleh solusi tersebar merata: 4, 11, 18, 25, 32, 39 (terbesar 39 = 4 + 42 − 7). Latihan: hitung solusi terbesar dari 14x ≡ 30 (mod 100) jika x₀ = 45.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup distribusi solusi pada interval tak beraturan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi visual Bab 1 subbab D (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari solusi terkecil x₀ namun lupa mereduksinya ke rentang di bawah m/d.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa solusi tunggal modulo m/d mekar menjadi d solusi modulo m</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mekanisme 'pemekaran' satu kelas residu mod m/d menjadi tepat d kelas mod m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara jelas hubungan antara 1 solusi mod m/d dan d solusi mod m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kelas [x₀]_{m/d} terpecah menjadi d kelas modulo m</li>
    <li>Contoh konkret pembagi nol yang menyebabkan duplikasi</li>
    <li>Pengecekan balik substitusi untuk setiap solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kelas residu modulo m/d selalu merupakan gabungan saling lepas dari tepat d kelas residu modulo m (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecahkan persamaan tereduksi (a/d)x ≡ (b/d) (mod m/d) hingga mendapat satu solusi x₀. 2. Mekarkan kembali ke mod m dengan menambahkan 0, L, 2L, ..., (d−1)L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Solusi tunggal x ≡ 2 (mod 3) mekar menjadi tiga solusi modulo 9 yaitu 2, 5, dan 8. Latihan: uraikan pemekaran x ≡ 3 (mod 5) ke dalam modulo 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar bagi metode penyederhanaan modulus Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teknis Bab 6 dan Bab 14 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada x ≡ x₀ (mod m/d) tanpa mendaftarkan d kelas mod m yang diminta soal.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung banyak solusi tanpa menyelesaikan persamaan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan cepat jumlah solusi (0, 1, atau d) hanya dengan Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjawab pertanyaan 'berapa banyak solusi' untuk berbagai modulus besar dalam hitungan detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup hitung d = gcd(a, m) dan cek b mod d</li>
    <li>Tidak perlu mencari invers atau solusi dasar x₀</li>
    <li>Kasus banyak solusi pada rentang [1, k·m]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang kelipatan penuh k·m, banyaknya solusi ax ≡ b (mod m) di {0, ..., km−1} adalah k·d bila d | b dan 0 bila d ∤ b (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m). 2. Cek apakah d | b. 3. Bila diminta pada rentang panjang k·m, kalikan d dengan k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 14x ≡ 30 (mod 100) memiliki d = 2 dan 2 | 30, sehingga ada tepat 2 solusi mod 100 (45 dan 95) dan tepat 20 solusi di {0..999}. Latihan: tentukan banyak solusi 24x ≡ 36 (mod 60) di {0..299}.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang yang bukan kelipatan penuh m memerlukan pemeriksaan tepi (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan Bab 16 tentang taksiran banyak solusi (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan d | b sehingga menjawab d padahal solusinya 0.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah dan hasil kali seluruh solusi modulo m</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sifat simetri sederhana dari himpunan d solusi tidak kongruen modulo m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah Σ x_k dari seluruh solusi berbeda di {0..m−1} secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan rumus deret aritmetika pada x₀ + k(m/d)</li>
    <li>Sederhanakan menjadi d·x₀ + m(d−1)/2</li>
    <li>Penggunaan untuk verifikasi jawaban akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah seluruh d solusi di {0, ..., m−1} adalah d·x₀ + m(d−1)/2 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi x₀ (solusi terkecil), d, dan m. 2. Masukkan ke rumus jumlah deret. 3. Bandingkan dengan penjumlahan manual untuk mengecek ketelitian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 12x ≡ 18 (mod 30): d = 6, m = 30, x₀ = 4 → jumlah = 6(4) + 30(5)/2 = 24 + 75 = 99. Cek manual: 4+9+14+19+24+29 = 99! Latihan: verifikasi jumlah solusi untuk 9x ≡ 12 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila x₀ berada di rentang terkecil 0 ≤ x₀ &lt; m/d.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup landasan teori Bab 1–3 sebelum memasuki metode penyelesaian Bab 4–6 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai x₀ yang belum direduksi ke bawah m/d pada rumus jumlah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menyelesaikan dengan invers</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan metode paling langsung untuk gcd(a, m) = 1: mengalikan kedua ruas dengan invers perkalian a⁻¹ mod m.</p>
  <details>
  <summary><h3>A. Mencari invers perkalian modulo m untuk menyelesaikan ax ≡ b</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan perkalian menjadi bentuk eksplisit x ≡ a⁻¹·b (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan kongruensi linier unik memakai invers perkalian yang diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi a·a⁻¹ ≡ 1 (mod m)</li>
    <li>Perkalian kedua ruas oleh a⁻¹</li>
    <li>Verifikasi bahwa a⁻¹ selalu ada saat gcd(a, m) = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila gcd(a, m) = 1, solusi tunggal dari ax ≡ b (mod m) adalah x ≡ a⁻¹·b (mod m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan gcd(a, m) = 1. 2. Temukan a⁻¹ mod m. 3. Hitung a⁻¹·b lalu reduksi ke 0..m−1. 4. Substitusikan balik untuk verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 15x ≡ 19 (mod 26): karena 15⁻¹ ≡ 7 (mod 26), diperoleh x ≡ 7×19 = 133 ≡ 3 (mod 26). Cek: 15×3 = 45 ≡ 19 (mod 26). Latihan: selesaikan 7x ≡ 5 (mod 26) memakai 7⁻¹ ≡ 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat langsung diterapkan bila gcd(a, m) &gt; 1 (lihat Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan invers Buku 06 Bab 5 dengan algoritma Euclid Bab 5 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan invers hanya pada ruas kiri tanpa mengalikan konstanta b.</p>
  </details>
  <details>
  <summary><h3>B. Mencari invers cepat dengan menambah kelipatan modulus</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan trik mental mencari x sehingga (b + km) habis dibagi a untuk modulus kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan a⁻¹ dan solusi ax ≡ b (mod m) dalam satu langkah mental saat a kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ax = b + km</li>
    <li>Uji k = 0, 1, 2, ... hingga a | (b + km)</li>
    <li>Contoh praktis untuk a = 3, 5, 7</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyelesaikan ax ≡ b (mod m) setara dengan mencari k ∈ {0, ..., a−1} terkecil sehingga a | (b + km) saat gcd(a, m) = 1 (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji b + 0·m, b + 1·m, b + 2·m, ... apakah habis dibagi a. 2. Begitu ketemu, bagi oleh a untuk memperoleh x₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3x ≡ 4 (mod 7): coba k = 0 (4), k = 1 (11), k = 2 (18 → habis dibagi 3!), sehingga x = 18/3 = 6 (mod 7). Latihan: selesaikan 5x ≡ 2 (mod 13) dengan trik ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi lambat bila a dan m sama-sama besar (gunakan Euclid Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alternatif cepat sebelum algoritma formal Bab 5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi jumlah (b + km) oleh a sesudah menemukan k.</p>
  </details>
  <details>
  <summary><h3>C. Invers pada modulus prima menggunakan daftar atau tabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap elemen tak nol {1, ..., p−1} selalu memiliki pasangan invers unik saat p prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar pasangan invers modulo prima kecil (p = 7, 11, 13).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat self-inverse: hanya 1 dan p−1 yang inversnya diri sendiri</li>
    <li>Sisa elemen terbagi menjadi (p−3)/2 pasangan invers</li>
    <li>Pengecekan cepat lewat perkalian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada modulus prima p, setiap elemen a ∈ {1, ..., p−1} memiliki invers unik a⁻¹ ∈ {1, ..., p−1} (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan 1↔1 dan (p−1)↔(p−1). 2. Cari pasangan bilangan kecil yang hasil kalinya ≡ 1 (mod p). 3. Gunakan pasangan itu untuk menyelesaikan px-level kongruensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modulo 11: pasangan invers adalah (1,1), (10,10), (2,6), (3,4), (5,9), (7,8). Untuk 3x ≡ 5 (mod 11), langsung kalikan 4: x ≡ 20 ≡ 9 (mod 11). Latihan: susun daftar pasangan invers modulo 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Fermat (a⁻¹ ≡ a^{p−2} mod p) dipelajari di Rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 13 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua bilangan ganjil di mod 12 memiliki invers tanpa mengecek faktor 3.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan banyak persamaan ber-a sama sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi menghitung a⁻¹ sekali saja untuk menyelesaikan banyak nilai b berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan keluarga ax ≡ b_i (mod m) secara serentak menggunakan satu invers.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung a⁻¹ hanya sekali</li>
    <li>Mengalikan a⁻¹ ke masing-masing b_i</li>
    <li>Aplikasi pada dekripsi banyak pesan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers a⁻¹ bergantung hanya pada (a, m), bukan pada ruas kanan b (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung a⁻¹ mod m satu kali. 2. Untuk tiap b_i, hitung x_i = (a⁻¹·b_i) mod m. 3. Verifikasi sampel acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 17⁻¹ ≡ 38 (mod 43), kita langsung menyelesaikan 17x ≡ 2 → x ≡ 33, 17x ≡ 5 → x ≡ 18, dan 17x ≡ 10 → x ≡ 36 (mod 43). Latihan: selesaikan 17x ≡ 3, 7, 11 (mod 43).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila modulus m ikut berubah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar efisiensi dekripsi sandi affine (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang Euclid dari nol untuk setiap nilai b berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Sifat invers hasil kali dan pencegahan invers ilegal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan aturan (ab)⁻¹ ≡ b⁻¹a⁻¹ (mod m) beserta syarat masing-masing harus saling prima terhadap m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung invers bilangan besar dengan memfaktorkannya terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan (ab)⁻¹ ≡ a⁻¹·b⁻¹ (mod m)</li>
    <li>Invers dari (−a)⁻¹ ≡ −(a⁻¹)</li>
    <li>Mengapa a harus ber-FPB 1 dengan m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1 dan gcd(b, m) = 1, maka gcd(ab, m) = 1 dan (ab)⁻¹ ≡ a⁻¹·b⁻¹ (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah bilangan komposit menjadi faktor kecil. 2. Cari invers masing-masing faktor. 3. Kalikan inversnya mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari 6⁻¹ mod 11: karena 2⁻¹ ≡ 6 dan 3⁻¹ ≡ 4 (mod 11), maka 6⁻¹ ≡ 6×4 = 24 ≡ 2 (mod 11). Latihan: hitung 10⁻¹ mod 13 memakai 2⁻¹ dan 5⁻¹.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila seluruh faktor relatif prima terhadap m.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup metode invers sebelum metode sistematis Euclid pada Bab 5 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan (a + b)⁻¹ ≡ a⁻¹ + b⁻¹ (kesalahan aljabar fatal).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Menyelesaikan dengan Euclid</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan Algoritma Euclid Diperluas (Extended Euclidean Algorithm) untuk mencari invers dan solusi pada modulus besar.</p>
  <details>
  <summary><h3>A. Mengingat kembali Algoritma Euclid untuk FPB</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan langkah pembagian berulang sebelum melakukan substitusi mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pembagian berulang Euclidean dan mencatat seluruh hasil bagi q_i serta sisa r_i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan sisa menurun ketat r_0 &gt; r_1 &gt; ... &gt; r_k &gt; 0</li>
    <li>Sisa tak nol terakhir adalah gcd(a, m)</li>
    <li>Pencatatan rapi dalam bentuk a = qb + r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Euclid menghitung gcd(a, m) melalui pembagian berulang hingga sisa nol (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi m dengan a dan tulis persamaan pembagiannya. 2. Ganti (m, a) dengan (a, sisa). 3. Ulangi sampai sisa = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mencari gcd(17, 43): 43 = 2(17)+9; 17 = 1(9)+8; 9 = 1(8)+1; 8 = 8(1)+0. Jadi gcd(17, 43) = 1. Latihan: jalankan Euclid untuk gcd(29, 80).</p>
  <h4>Batas Cakupan</h4>
  <p>Kompleksitas logaritmik dijelaskan secara intuitif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi substitusi mundur subbab B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyalin sisa menjadi hasil bagi saat beralih ke baris berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Substitusi mundur (back-substitution) untuk identitas Bezout</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan d = gcd(a, m) sebagai kombinasi linier au + mv = d dari bawah ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan koefisien u sehingga au ≡ d (mod m) secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari baris sisa terakhir d</li>
    <li>Ganti sisa antara satu per satu dari bawah ke atas</li>
    <li>Kumpulkan koefisien di depan a dan m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Bezout menjamin adanya u, v ∈ ℤ sehingga a·u + m·v = gcd(a, m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isolasi sisa pada setiap baris Euclid. 2. Mulai dari d, substitusikan sisa sebelumnya berurutan naik. 3. Ambil koefisien di depan a sebagai u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari gcd(17, 43) = 1: 1 = 9 − 1(8) = 9 − 1(17−9) = 2(9) − 17 = 2(43−2·17) − 17 = 2(43) − 5(17). Jadi 17·(−5) ≡ 1 (mod 43) ⇒ 17⁻¹ ≡ 38 (mod 43). Latihan: cari 29⁻¹ mod 80.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati mempertahankan tanda positif/negatif saat ekspansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan invers yang langsung dipakai di Bab 4 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan suku di dalam kurung tanpa ikut mengubah tanda minusnya.</p>
  </details>
  <details>
  <summary><h3>C. Metode tabel (Euclid Diperluas maju) yang bebas salah tanda</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan susunan tabel berbaris untuk menghitung u tanpa harus melakukan substitusi mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rekurensi s_{i+1} = s_{i−1} − q_i·s_i guna memperoleh invers lebih cepat dan rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisialisasi dua baris awal (r=m, s=0) dan (r=a, s=1)</li>
    <li>Hitung q = ⌊r_{i−1}/r_i⌋</li>
    <li>Perbarui r dan s secara sejajar hingga r = gcd</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap langkah tabel Euclid diperluas, invarian s_i·a ≡ r_i (mod m) selalu terjaga (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kolom (r, q, s). 2. Baris 0: (m, −, 0), Baris 1: (a, −, 1). 3. Tiap baris baru hitung r = r_lama − q·r_baru dan s = s_lama − q·s_baru. 4. Saat r = gcd, nilai s adalah pengali u.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (m=43, a=17): (43,−,0), (17,−,1), (9,2,−2), (8,1,3), (1,1,−5). Di baris r = 1 terbaca s = −5 ≡ 38 (mod 43). Latihan: ulangi untuk (m=26, a=15).</p>
  <h4>Batas Cakupan</h4>
  <p>Kolom kedua t (koefisien m) tidak wajib dicatat bila hanya butuh invers mod m.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pilihan utama untuk soal kompetisi dan implementasi kode (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik antara r_lama − q·r_baru dan q·r_baru − r_lama.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan Euclid ketika gcd(a, m) = d &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa identitas Bezout au + mv = d langsung memberi solusi khusus setelah dikalikan (b/d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan ax ≡ b (mod m) saat d &gt; 1 dan d | b langsung dari u hasil Euclid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalikan kedua ruas au ≡ d (mod m) dengan b/d</li>
    <li>Dapatkan satu solusi x₀ = u·(b/d) mod (m/d)</li>
    <li>Mekarkan ke seluruh d solusi mod m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika au + mv = d dan d | b, maka x₀ = u·(b/d) adalah salah satu solusi sah ax ≡ b (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan Euclid hingga r = d. 2. Cek d | b. 3. Hitung x₀ = u·(b/d) mod (m/d). 4. Tambahkan k·(m/d) untuk k = 0..d−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 14x ≡ 30 (mod 100): Euclid memberi 14(−7) + 100(1) = 2 (d=2). Kalikan b/d = 15 → x₀ = −105 ≡ 45 (mod 50). Kedua solusi mod 100 adalah 45 dan 95. Latihan: selesaikan 18x ≡ 30 (mod 42) dengan cara ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Membandingkan efisiensi terhadap penyederhanaan modulus Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke Bab 6 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan u dengan b/d sehingga berhenti di solusi untuk rhs = d.</p>
  </details>
  <details>
  <summary><h3>E. Audit cepat hasil Euclid dengan substitusi balik</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan kebiasaan memeriksa au ≡ d (mod m) sebelum melangkah ke proses akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan tidak ada satu pun salah tanda atau salah hitung di dalam tabel Euclid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian balik a·u mod m harus sama persis dengan d</li>
    <li>Pengecekan paritas cepat</li>
    <li>Langkah koreksi bila salah tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan hitung tunggal pada Euclid hampir selalu langsung terdeteksi oleh uji a·u ≡ d (mod m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Begitu mendapat u, hitung sisa dari a·u dibagi m. 2. Bila hasilnya d, lanjut. 3. Bila hasilnya m − d, kemungkinan tanda u terbalik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji 17×38 = 646 = 15×43 + 1 ≡ 1 (mod 43), hasil 1 langsung mengesahkan invers. Latihan: periksa apakah u = 11 adalah invers sah dari 15 mod 26.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pengecekan seluruh d solusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan kendali mutu wajib pada Bab 13–14 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan hasil akhir tanpa pernah mengalikan balik a·x₀ mod m.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan efisiensi Euclid mundur vs tabel maju pada angka besar</h3></summary>
  <p><strong>Catatan:</strong> Membantu siswa menilai kesalahan tanda dan kecepatan antara kedua cara menulis Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih format penulisan Euclid yang paling bersih dan minim galat saat ujian maupun komputasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi mundur: baik untuk 2–3 langkah</li>
    <li>Tabel maju: lebih aman untuk 4–8 langkah</li>
    <li>Uji perkalian balik wajib di kedua metode</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua bentuk Algoritma Euclid Diperluas menghasilkan koefisien Bezout u identik dan memiliki kompleksitas waktu O(log min(a, m)) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika pembagian Euclid berhenti dalam ≤3 baris, substitusi mundur cepat. 2. Jika ≥4 baris, pakai tabel (r, q, s). 3. Selalu lakukan cek a·u ≡ d (mod m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada gcd(17, 43) = 1 (3 baris pembagian), kedua metode sama-sama menghasilkan u = −5 ≡ 38 (mod 43). Latihan: uji kedua metode pada gcd(31, 97) = 1 dan catat mana yang lebih sedikit salah tanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup varian binary GCD Stein.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan panduan efisiensi praktis (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis persamaan substitusi mundur bertumpuk-tumpuk tanpa memberi tanda kurung rapi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menyelesaikan dengan penyerdehanaan modulus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teknik membagi seluruh persamaan (a, b, dan m) dengan d = gcd(a, m) untuk mereduksi masalah menjadi kasus FPB = 1.</p>
  <details>
  <summary><h3>A. Prosedur baku membagi a, b, dan m dengan d</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teorema reduksi yang membuat setiap persamaan bersolusi tereduksi ke bentuk unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah ax ≡ b (mod m) menjadi a'x ≡ b' (mod m') dengan gcd(a', m') = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung d = gcd(a, m) dan cek d | b</li>
    <li>Set a' = a/d, b' = b/d, m' = m/d</li>
    <li>Selesaikan a'x ≡ b' (mod m') secara unik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d = gcd(a, m) yang membagi b, berlaku ax ≡ b (mod m) ⇔ (a/d)x ≡ (b/d) (mod m/d) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m). 2. Tolak bila d ∤ b. 3. Bagi ketiga angka (a, b, m) oleh d. 4. Selesaikan persamaan baru yang sudah relatif prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 14x ≡ 30 (mod 100) dibagi d = 2 menjadi 7x ≡ 15 (mod 50), di mana gcd(7, 50) = 1. Latihan: sederhanakan 18x ≡ 30 (mod 42) dan 24x ≡ 16 (mod 40).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dapat dilakukan bila d membagi ketiga angka (a, b, dan m).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan pencoretan Buku 06 Bab 2 dengan pemecahan penuh (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi a dan b oleh d tetapi lupa membagi modulus m oleh d.</p>
  </details>
  <details>
  <summary><h3>B. Mencoret faktor bersama tambahan antara a dan b</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa faktor yang hanya membagi a dan b (namun relatif prima terhadap m) juga boleh dicoret tanpa mengubah m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan faktor bersama (a, m) dari faktor bersama (a, b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika c | a, c | b, dan gcd(c, m) = 1 ⇒ coret c, modulus tetap m</li>
    <li>Menggabungkan dua jenis penyederhanaan</li>
    <li>Contoh penghematan langkah drastis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika c | a dan c | b dengan gcd(c, m) = 1, maka (a/c)x ≡ (b/c) (mod m) memiliki solusi identik dengan ax ≡ b (mod m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi (a, b, m) dengan d = gcd(a, m). 2. Bila (a', b') masih punya faktor bersama c (otomatis gcd(c, m') = 1), bagi a' dan b' saja oleh c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 12x ≡ 18 (mod 35): gcd(12, 35) = 1, namun 6 membagi 12 dan 18 dengan gcd(6, 35) = 1. Coret 6 langsung menjadi 2x ≡ 3 (mod 35) ⇒ x ≡ 19 (mod 35)! Latihan: sederhanakan 21x ≡ 14 (mod 25).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan lupa memastikan gcd(c, m) = 1 sebelum mencoret.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan drastis pada latihan Bab 13–14 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi modulus m juga dengan faktor c yang sebenarnya tidak membagi m.</p>
  </details>
  <details>
  <summary><h3>C. Mengembalikan solusi mod m/d menjadi d solusi lengkap mod m</h3></summary>
  <p><strong>Catatan:</strong> Menjamin langkah akhir pengembalian tidak pernah terlewat sesudah penyederhanaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan seluruh d solusi modulo m dari solusi tunggal x₀ modulo m'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar x₀ + k·m' untuk k = 0..d−1</li>
    <li>Cek rentang 0 ≤ x &lt; m</li>
    <li>Verifikasi bahwa semua d solusi memenuhi ax ≡ b (mod m) asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memperoleh x ≡ x₀ (mod m/d), wajib dikembangkan menjadi tepat d solusi berbeda modulo m (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan 0 ≤ x₀ &lt; m'. 2. Susun barisan x₀, x₀ + m', x₀ + 2m', ..., x₀ + (d−1)m'. 3. Uji satu solusi ujung untuk kepastian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 7x ≡ 15 (mod 50) diperoleh x ≡ 45 (mod 50). Kembalikan ke mod 100 dengan d = 2: x ≡ 45, 95 (mod 100). Latihan: kembalikan x ≡ 4 (mod 7) ke modulo 42 (d = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mengembalikan solusi ke mod m bila soal memang hanya meminta mod m'.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus penuh penyederhanaan Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hanya x ≡ 45 (mod 100) padahal ada solusi kedua 95.</p>
  </details>
  <details>
  <summary><h3>D. Strategi gabungan: tambah kelipatan m ke b agar bisa dicoret</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan trik menambah m ke b sehingga terbentuk faktor bersama baru dengan a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan kongruensi linier secara lincah dengan menambah kelipatan modulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ganti b menjadi b + km agar gcd(a, b+km) besar</li>
    <li>Coret faktor tersebut (pastikan saling prima dengan m)</li>
    <li>Bandingkan dengan Euclid saat m kecil–menengah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena b + km ≡ b (mod m), memilih k agar a dan (b + km) berbagi faktor besar tidak mengubah himpunan solusi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih k kecil sehingga a dan b + km sama-sama kelipatan c. 2. Bagi ruas kiri dan kanan oleh c (dan m dengan gcd(c, m)). 3. Ulangi hingga koefisien x menjadi 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 13x ≡ 2 (mod 17): tambah 17 menjadi 13x ≡ 19, tambah 17 menjadi 36, tambah 17 menjadi 53, atau kurangi 17: 13x ≡ −15? Untuk 13x ≡ 2 (mod 17), tambah 3×17 = 51 → 13x ≡ 53? Atau 7×17=119 → 121; untuk 5×17=85 → 87. Cek cepat: 13x ≡ 2+34? Coba 13x ≡ 2+6×17=104 (104/13=8!). Jadi x ≡ 8 (mod 17)! Latihan: selesaikan 7x ≡ 3 (mod 19).</p>
  <h4>Batas Cakupan</h4>
  <p>Berguna khusus untuk perhitungan manual cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan subbab B dengan trik Bab 4 subbab B (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membagi b setelah ditambah km.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan tiga metode: invers, Euclid, dan penyederhanaan</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memilih metode paling efisien untuk setiap ukuran koefisien dan FPB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan kapan sebaiknya memakai trik mental, penyederhanaan, atau tabel Euclid penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a kecil: tambah kelipatan m</li>
    <li>d &gt; 1: selalu sederhanakan a, b, m oleh d dulu</li>
    <li>a dan m besar: tabel Euclid diperluas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi penyederhanaan awal diikuti tabel Euclid menjamin penyelesaian paling cepat dan minim risiko galat (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi a, b mod m. 2. Bagi (a, b, m) dengan d = gcd(a, m). 3. Bila a' kecil gunakan mental; bila besar gunakan tabel Euclid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 120x ≡ 180 (mod 300), membagi dulu oleh d = 60 menghasilkan 2x ≡ 3 (mod 5) ⇒ x ≡ 4 (mod 5) dalam satu detik! Latihan: pilih metode terbaik untuk tiga persamaan contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman modular.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan sebelum sistem dua kongruensi Bab 7 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menjalankan tabel Euclid 10 baris pada angka yang bisa disederhanakan dalam satu langkah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sistem dua kongruensi sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan penyelesaian dua kongruensi simultan dengan substitusi langsung sebelum Teorema Sisa Cina penuh pada Buku 08.</p>
  <details>
  <summary><h3>A. Metode substitusi langsung x = m₁k + r₁</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sistem dua kongruensi menjadi satu kongruensi linier tunggal dalam variabel k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan pasangan x ≡ r₁ (mod m₁) dan x ≡ r₂ (mod m₂) secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis x = m₁k + r₁ dari persamaan pertama</li>
    <li>Substitusikan ke persamaan kedua: m₁k ≡ r₂ − r₁ (mod m₂)</li>
    <li>Kembalikan nilai k ke x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem x ≡ r₁ (mod m₁), x ≡ r₂ (mod m₂) setara dengan kongruensi linier m₁k ≡ r₂ − r₁ (mod m₂) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih modulus terbesar sebagai m₁ agar langkah substitusi lebih kecil. 2. Tulis x = m₁k + r₁. 3. Selesaikan k dari kongruensi kedua. 4. Hitung x dan modulus gabungannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan x ≡ 2 (mod 5) dan x ≡ 3 (mod 7): tulis x = 7k + 3 → 7k + 3 ≡ 2 (mod 5) → 2k ≡ 4 (mod 5) ⇒ k ≡ 2 (mod 5) ⇒ k = 5t + 2. Substitusi: x = 7(5t + 2) + 3 = 35t + 17, jadi x ≡ 17 (mod 35). Latihan: selesaikan x ≡ 1 (mod 4) dan x ≡ 4 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem tiga atau lebih modulus dibahas penuh di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penyelesaian satu kongruensi Bab 4–6 ke dua syarat sekaligus (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya k ke 5 tetapi lupa mengembalikan ke x = 7k + 3.</p>
  </details>
  <details>
  <summary><h3>B. Syarat konsistensi saat gcd(m₁, m₂) &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan dua kongruensi dengan modulus tidak saling prima tetap memiliki solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji syarat gcd(m₁, m₂) | (r₂ − r₁) dan menentukan modulus gabungan lcm(m₁, m₂).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: d = gcd(m₁, m₂) membagi r₂ − r₁</li>
    <li>Modulus hasil adalah lcm(m₁, m₂), bukan m₁·m₂</li>
    <li>Kasus bertentangan tanpa solusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kongruensi x ≡ r₁ (mod m₁) dan x ≡ r₂ (mod m₂) bersolusi jika dan hanya jika gcd(m₁, m₂) | (r₂ − r₁), dan solusinya unik modulo lcm(m₁, m₂) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(m₁, m₂). 2. Cek apakah r₁ ≡ r₂ (mod d). 3. Bila ya, selesaikan dengan substitusi dan nyatakan jawaban mod lcm(m₁, m₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 4) dan x ≡ 5 (mod 6): gcd(4, 6) = 2 dan 1 ≡ 5 (mod 2) sehingga konsisten! x = 6k + 5 ≡ 1 (mod 4) → 2k ≡ 0 (mod 4) ⇒ k ≡ 0 (mod 2) ⇒ x ≡ 5 (mod 12). Latihan: cek konsistensi x ≡ 2 (mod 6) dan x ≡ 5 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan umum n kongruensi tak saling prima berada di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar menyeluruh bagi Teorema Sisa Cina (Buku 08) (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis modulus gabungan sebagai 4 × 6 = 24 alih-alih lcm(4, 6) = 12.</p>
  </details>
  <details>
  <summary><h3>C. Kasus khusus sisa sama (x ≡ r mod m₁ dan mod m₂)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jalan pintas instan saat kedua persamaan memiliki konstanta sisa sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem x ≡ r (mod m₁), x ≡ r (mod m₂) langsung menjadi x ≡ r (mod lcm(m₁, m₂)).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurangkan r: m₁ | (x−r) dan m₂ | (x−r)</li>
    <li>Otomatis lcm(m₁, m₂) | (x−r)</li>
    <li>Juga berlaku untuk 'kurang k yang sama'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x ≡ r (mod m₁) dan x ≡ r (mod m₂), maka x ≡ r (mod lcm(m₁, m₂)) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sisa (atau kekurangan −k) sama persis. 2. Hitung L = lcm(m₁, m₂). 3. Tulis x ≡ r (mod L).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika x barang dibagi 6, 8, atau 10 selalu bersisa 3, maka x ≡ 3 (mod lcm(6, 8, 10)) = x ≡ 3 (mod 120), sehingga terkecil positif adalah 123 (atau 3 bila 0 kantong diperbolehkan). Latihan: cari bilangan terkecil &gt; 50 yang selalu kurang 1 bila dibagi 4, 6, dan 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk sisa kanonik atau sisa negatif yang identik.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat soal cerita pembagian bersisa tetap di Bab 15 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x = 3 tidak valid sebagai solusi dasar sebelum memeriksa konteks soal.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan sistem dua persamaan linier ax ≡ b dan cx ≡ d</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langkah mengubah masing-masing persamaan menjadi bentuk x ≡ r_i (mod m_i) dulu sebelum digabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan dua kongruensi berkoefisien bukan 1 lalu menyelesaikannya secara simultan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: isolasi x di persamaan pertama</li>
    <li>Langkah 2: isolasi x di persamaan kedua</li>
    <li>Langkah 3: gabungkan kedua bentuk x ≡ r_i (mod m_i)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sistem ax ≡ b (mod m₁), cx ≡ d (mod m₂) terlebih dahulu direduksi ke bentuk standar x ≡ r_i (mod m_i') (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan ax ≡ b (mod m₁) menjadi x ≡ r₁ (mod m₁'). 2. Selesaikan cx ≡ d (mod m₂) menjadi x ≡ r₂ (mod m₂'). 3. Gabungkan keduanya dengan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 2x ≡ 3 (mod 5) dan 3x ≡ 2 (mod 7): menjadi x ≡ 4 (mod 5) dan x ≡ 3 (mod 7) → x = 7k + 3 ≡ 4 (mod 5) → 2k ≡ 1 ⇒ k ≡ 3 (mod 5) ⇒ x ≡ 24 (mod 35). Latihan: selesaikan 3x ≡ 1 (mod 4) dan 2x ≡ 3 (mod 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika salah satu persamaan menghasilkan d &gt; 1 solusi, gabungkan mod m_i/d terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 07 langsung menuju Buku 08 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyubstitusi ke persamaan kedua sebelum koefisien a dan c dihilangkan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat dan verifikasi ganda kedua syarat</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pengecekan langsung nilai x akhir ke kedua persamaan asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin nol kesalahan aritmetika dalam sistem dua kongruensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ke persamaan 1</li>
    <li>Substitusi ke persamaan 2</li>
    <li>Pastikan 0 ≤ x &lt; lcm(m₁, m₂)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi silang pada kedua modulus menjamin kebenaran nilai x beserta batas modulus gabungannya (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil hasil akhir x mod L. 2. Hitung sisa x mod m₁ dan mod m₂. 3. Pastikan cocok persis dengan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = 24 (mod 35): 2(24)=48≡3 (mod 5) dan 3(24)=72≡2 (mod 7) — keduanya benar. Latihan: selesaikan dan uji 3 pasangan dua kongruensi pilihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sistem dua persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pengantar sistem dua kongruensi sebelum tafsiran rentang Bab 8 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek salah satu persamaan saat terburu-buru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Tafsiran solusi pada rentang sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca membaca, memilih, dan menghitung solusi dari kelas kongruensi x ≡ x₀ (mod L) di dalam rentang nyata tertentu.</p>
  <details>
  <summary><h3>A. Solusi terkecil tak negatif dan terkecil positif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kasus x = 0 yang kadang sah secara matematis namun kadang ditolak konteks soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan solusi terkecil tak negatif (≥ 0) maupun terkecil positif (&gt; 0) dari x ≡ x₀ (mod L).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Residu kanonik r ∈ [0, L−1]</li>
    <li>Jika r = 0 dan soal meminta positif ⇒ jawab L</li>
    <li>Menulis bentuk umum x = Lt + r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi terkecil tak negatif adalah r = x₀ mod L; solusi terkecil positif adalah r jika r &gt; 0, atau L jika r = 0 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi x₀ ke [0, L−1]. 2. Baca syarat soal (tak negatif vs positif vs &gt; A). 3. Bila r = 0 dan harus &gt; 0, tambahkan L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 0 (mod 12), solusi terkecil tak negatif adalah 0, sedangkan solusi terkecil positif adalah 12. Latihan: tentukan solusi terkecil &gt; 100 bagi x ≡ 7 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bawah yang lebih tinggi dibahas pada subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 15 subbab C ke solusi kongruensi linier (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 0 saat soal menanyakan bilangan bulat positif terkecil.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung banyaknya solusi pada rentang [A, B]</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembulatan atas dan bawah agar tidak salah hitung ujung interval.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah eksak solusi x ∈ [A, B] yang memenuhi x ≡ r (mod L).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah t_min = ⌈(A − r)/L⌉</li>
    <li>Batas atas t_max = ⌊(B − r)/L⌋</li>
    <li>Jumlah = max(0, t_max − t_min + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya anggota kelas [r]_L di dalam interval tertutup [A, B] adalah max(0, ⌊(B − r)/L⌋ − ⌈(A − r)/L⌉ + 1) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x = Lt + r. 2. Terapkan A ≤ Lt + r ≤ B untuk mencari t_min dan t_max. 3. Hitung t_max − t_min + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x ≡ 4 (mod 15) di [50, 200]: t_min = ⌈46/15⌉ = 4 (x=64), t_max = ⌊196/15⌋ = 13 (x=199), sehingga banyak solusi = 13 − 4 + 1 = 10. Latihan: hitung untuk [100, 300] pada x ≡ 9 (mod 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk interval terbuka (A, B), ubah ke [A+1, B−1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan utama soal cerita Bab 15 dan 16 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +1 pada rumus t_max − t_min + 1.</p>
  </details>
  <details>
  <summary><h3>C. Mengonversi himpunan d solusi ke daftar angka terurut</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh solusi dari ax ≡ b (mod m) di dalam satu atau beberapa siklus tertulis urut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftar seluruh solusi mod m dalam rentang lebih besar dari m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah ax ≡ b (mod m) ke bentuk x ≡ x₀ (mod m/d)</li>
    <li>Mengiterasi x₀ + k(m/d) selama masih ≤ B</li>
    <li>Uji tidak ada yang terlewat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh solusi ax ≡ b (mod m) tepat membentuk satu barisan aritmetika tunggal berjarak L = m/d (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jangan urus tiap d cabang terpisah; cukup gunakan satu beda L = m/d. 2. Cari nilai pertama ≥ A. 3. Tambahkan L terus sampai ≤ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 6x ≡ 9 (mod 15) (yakni x ≡ 4 mod 5) di rentang [20, 45], cukup daftar kelipatan: 24, 29, 34, 39, 44. Latihan: daftar seluruh solusi 12x ≡ 18 (mod 30) di [50, 80].</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku langsung tanpa membedakan apakah m lebih besar dari interval.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan Bab 3 subbab B ke rentang sebarang (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai beda m alih-alih m/d.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan solusi negatif sebagai 'kekurangan' atau 'waktu lalu'</h3></summary>
  <p><strong>Catatan:</strong> Memberikan makna nyata bagi nilai x &lt; 0 dalam jadwal masa lalu atau stok barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah solusi negatif x = −k menjadi residu positif m − k atau menafsirkannya sebagai kejadian mundur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x = −3 berarti 3 satuan waktu sebelum titik nol</li>
    <li>Konversi ke posisi positif mod m</li>
    <li>Pemilihan tanda sesuai konteks soal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi negatif x₀ memiliki padanan positif x₀ + m·⌈|x₀|/m⌉ dalam kelas residu yang sama (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika soal meminta waktu lalu, baca tanda negatif secara langsung. 2. Jika meminta posisi atau jumlah barang, geser ke positif dengan menambah kelipatan L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika solusi 7x ≡ 1 (mod 26) ditulis sebagai x ≡ −11 (mod 26), nilai positifnya adalah 26 − 11 = 15. Latihan: ubah x ≡ −47 (mod 12) ke rentang 0..11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup interpretasi bilangan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi tanda dari Bab 5 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nilai negatif dari substitusi mundur Euclid saat menuliskan hasil.</p>
  </details>
  <details>
  <summary><h3>E. Latihan singkat memfilter solusi dengan syarat tambahan</h3></summary>
  <p><strong>Catatan:</strong> Menyaring kelas solusi memakai kendala sekunder seperti genap, prima, atau kelipatan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi terkecil dari ax ≡ b (mod m) yang sekaligus memenuhi syarat tambahan (misalnya prima).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar anggota x₀ + kL berurutan</li>
    <li>Uji syarat tambahan satu per satu</li>
    <li>Berhenti pada kandidat pertama yang lolos</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat kendala tambahan tidak berbentuk kongruensi linier (seperti 'x prima'), penyaringan berurutan pada barisan solusi adalah metode paling langsung (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun barisan solusi terurut. 2. Uji setiap kandidat terhadap syarat tambahan (misalnya uji prima). 3. Catat nilai pertama yang memenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3x ≡ 4 (mod 7) (x = 6, 13, 20, 27, ...), solusi terkecil adalah 6, tetapi solusi bilangan prima terkecil adalah 13. Latihan: cari solusi bilangan prima terkecil dari 5x ≡ 3 (mod 11).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Dirichlet tentang tak hingga prima dalam barisan aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju kaitan Diophantine di Bab 9 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira solusi terkecil selalu sudah memenuhi syarat tambahan soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kongruensi linier dan Diophantine</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesetaraan penuh antara ax ≡ b (mod m) dan persamaan Diophantine ax + my = b beserta penulisan solusi parametrik (x(t), y(t)).</p>
  <details>
  <summary><h3>A. Konversi dua arah antara ax ≡ b (mod m) dan ax + my = b</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu teorema mencakup dua bab penting teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah persamaan Diophantine ke kongruensi dan sebaliknya secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ax + my = b ⇒ ax ≡ b (mod m)</li>
    <li>ax ≡ b (mod m) ⇒ ∃y ∈ ℤ, ax − my = b</li>
    <li>Pemilihan modulus terkecil untuk efisiensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (x, y) memenuhi ax + my = b di ℤ² jika dan hanya jika x memenuhi ax ≡ b (mod |m|) dan y = (b − ax)/m (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil modulo terhadap salah satu koefisien (pilih yang terkecil). 2. Selesaikan kongruensi satu variabel. 3. Hitung pasangan variabel lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 7x + 15y = 4, ambil mod 7: 15y ≡ 4 (mod 7) → y ≡ 4 (mod 7). Dengan y = 4, x = (4 − 60)/7 = −8. Latihan: ubah 9x − 14y = 5 menjadi kongruensi mod 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus hanya pada dua variabel linier (tiga variabel di Rumpun 05).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 2 subbab D menjadi prosedur penuh (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil modulus terhadap konstanta b alih-alih salah satu koefisien variabel.</p>
  </details>
  <details>
  <summary><h3>B. Menulis solusi umum parametrik (x, y)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus x = x₀ + (m/d)t dan y = y₀ − (a/d)t untuk seluruh t ∈ ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan seluruh pasangan bulat solusi dari ax + my = b dalam satu parameter t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda berlawanan (+ pada x, − pada y)</li>
    <li>Penggunaan pembagi d = gcd(a, m)</li>
    <li>Verifikasi dengan substitusi langsung ke ax + my</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (x₀, y₀) satu solusi khusus dari ax + my = b dengan d = gcd(a, m), maka seluruh solusi adalah x = x₀ + (m/d)t dan y = y₀ − (a/d)t untuk t ∈ ℤ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dapatkan satu pasangan khusus (x₀, y₀). 2. Hitung Δx = m/d dan Δy = −a/d. 3. Tulis x(t) dan y(t) lalu uji bahwa a·Δx + m·Δy = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 7(−8) + 15(4) = 4 (d = 1), solusi umumnya x = −8 + 15t dan y = 4 − 7t. Uji t = 1: x = 7, y = −3 → 7(7) + 15(−3) = 49 − 45 = 4. Latihan: tulis solusi umum dari 6x + 10y = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Hati-hati bila tanda asli persamaan adalah ax − my = b (kedua tanda parameter menjadi sama).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan solusi positif pada subbab C (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat kedua parameter sama-sama positif pada ax + my = b sehingga jumlah tidak konstan.</p>
  </details>
  <details>
  <summary><h3>C. Mencari solusi bulat positif atau tak negatif (x &gt; 0, y &gt; 0)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan syarat nyata ('jumlah koin tidak boleh negatif') menjadi pertidaksamaan pada parameter t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh pasangan (x, y) tak negatif untuk masalah kombinasi mata uang dan kemasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun x(t) ≥ 0 dan y(t) ≥ 0</li>
    <li>Menggabungkan batas bawah dan atas t</li>
    <li>Menghitung banyaknya kombinasi sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah solusi tak negatif dari ax + my = b (a, m &gt; 0) ditentukan oleh banyaknya bilangan bulat t yang sekaligus memenuhi x(t) ≥ 0 dan y(t) ≥ 0 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis solusi umum parametrik. 2. Selesaikan pertidaksamaan t dari x(t) ≥ 0 dan y(t) ≥ 0. 3. Daftar seluruh pasangan untuk t bulat dalam irisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3x + 5y = 40: x = 5t, y = 8 − 3t. Syarat x ≥ 0, y ≥ 0 memberi 0 ≤ t ≤ 2,67 ⇒ t ∈ {0, 1, 2}, yaitu (0,8), (5,5), (10,2). Latihan: cari semua solusi positif (x, y &gt; 0) dari 4x + 7y = 50.</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah Frobenius umum (bilangan terbesar tak terwakili) hanya diringkas pada subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rentang Bab 8 pada dua variabel (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan t batas pecahan tanpa membulatkan ke dalam irisan.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar masalah koin Frobenius dua denominasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus klasik ab − a − b sebagai nilai terbesar yang tak dapat dibentuk dari ax + by (x, y ≥ 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah suatu nominal besar pasti dapat dibentuk oleh dua jenis perangko/koin saling prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus Chicken McNugget: ab − a − b</li>
    <li>Syarat mutlak gcd(a, b) = 1</li>
    <li>Banyaknya nominal yang gagal: (a−1)(b−1)/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, b) = 1 (a, b ≥ 1), bilangan bulat terbesar yang tidak dapat ditulis sebagai ax + by (x, y ≥ 0) adalah ab − a − b (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi gcd(a, b) = 1. 2. Hitung ab − a − b. 3. Simpulkan seluruh nilai &gt; ab − a − b pasti dapat dibentuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan koin 5 dan 7 (gcd = 1), nominal terbesar yang tak dapat dibayar pas adalah 5(7) − 5 − 7 = 23. Seluruh nominal ≥ 24 pasti dapat dibentuk! Latihan: hitung untuk koin 6 dan 9 — mengapa rumus gagal?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus tiga denominasi atau lebih tidak memiliki rumus tertutup sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi menarik Diophantine linier (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan ab − a − b ketika gcd(a, b) &gt; 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan cepat mengonversi soal dua barang ke kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan model Diophantine dari narasi pembelian kotak besar dan kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah kombinasi tepat dua jenis kemasan dengan kongruensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi harga/isi a dan m serta target b</li>
    <li>Uji dulu d | b sebelum menghitung</li>
    <li>Sajikan seluruh kombinasi tak negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kemasan ax + my = b mudah diaudit kelayakannya lewat FPB sebelum enumerasi kasus (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis persamaan ax + my = b. 2. Cek gcd(a, m) | b. 3. Selesaikan lewat kongruensi mod min(a, m). 4. Daftar solusi tak negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu toko hanya menjual pulpen dalam pak isi 6 atau 10. Karena gcd(6, 10) = 2, tidak mungkin membeli tepat 25 pulpen. Untuk 26 pulpen: 6x + 10y = 26 → (1,2). Latihan: tentukan semua cara membeli tepat 52 pulpen.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada dua jenis kemasan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum beralih ke aplikasi berulang Bab 10 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan gcd sehingga menghabiskan waktu menguji satu per satu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penerapan pada sisa pembagian berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan kongruensi linier pada enkripsi affine, penggeseran kalender berulang, dan invers dalam aritmetika jam.</p>
  <details>
  <summary><h3>A. Sandi affine C ≡ aP + b (mod 26) dan dekripsinya</h3></summary>
  <p><strong>Catatan:</strong> Memperluas sandi Caesar menjadi transformasi linier lengkap dengan syarat kunci gcd(a, 26) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan enkripsi dan dekripsi sandi affine dengan menyelesaikan kongruensi linier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa gcd(a, 26) = 1 wajib agar dekripsi unik</li>
    <li>Hanya ada φ(26) = 12 pilihan kunci a</li>
    <li>Rumus dekripsi P ≡ a⁻¹(C − b) (mod 26)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sandi affine bersifat bijektif pada alfabet 26 huruf jika dan hanya jika gcd(a, 26) = 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek gcd(a, 26) = 1 dan cari a⁻¹ mod 26. 2. Untuk enkripsi hitung (aP + b) mod 26. 3. Untuk dekripsi hitung a⁻¹(C − b) mod 26.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan kunci (a=5, b=8), karena 5⁻¹ ≡ 21 (mod 26), dekripsi adalah P ≡ 21(C − 8) (mod 26). Untuk huruf 'P' (15): C = (5×15+8) mod 26 = 5 ('F'). Latihan: dekripsi kembali 'F' untuk memverifikasi diperoleh 'P'.</p>
  <h4>Batas Cakupan</h4>
  <p>Sandi kunci publik RSA memerlukan teorema Euler (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan sandi Caesar Buku 06 Bab 17 dengan penyelesaian invers Buku 07 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan b tetapi lupa mengalikan a⁻¹ saat mendekripsi sandi affine.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung langkah maju pada jadwal berulang (ax ≡ b mod m)</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan seperti 'berapa kali putaran lagi hingga alarm berbunyi tepat pukul 12'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kongruensi linier dari selisih langkah waktu dan menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan posisi awal r₀ dan panjang lompatan a</li>
    <li>Mencari jumlah lompatan x agar mendarat di b</li>
    <li>Pengecekan apakah target pernah tersentuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah 'berapa langkah lagi' dari posisi r₀ dengan loncatan a mod m menuju posisi r_target dimodelkan sebagai ax ≡ r_target − r₀ (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis posisi setelah x langkah: r₀ + ax ≡ r_target (mod m). 2. Pindahkan r₀ ke kanan. 3. Selesaikan x mod (m/d) dan pilih x positif terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lampu menyala tiap 7 jam; saat ini menyala pukul 09.00. Kapan pertama kali menyala tepat pukul 00.00? 9 + 7x ≡ 0 (mod 24) ⇒ 7x ≡ 15 (mod 24). Karena 7⁻¹ ≡ 7 (mod 24), x ≡ 105 ≡ 9 kali lagi (63 jam ke depan). Latihan: hitung untuk lompatan 6 jam dari pukul 09.00.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan siklus tetap tanpa jeda istirahat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kajian kasus akhir Bab 18 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai r_target langsung tanpa mengurangkan posisi awal r₀.</p>
  </details>
  <details>
  <summary><h3>C. Pembangkit bilangan acak semu linier (LCG) sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus X_{n+1} ≡ (aX_n + c) (mod m) dan cara membalik satu langkah ke belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung X_{n+1} ke depan dan memulihkan X_n dari X_{n+1} memakai invers a⁻¹ mod m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kongruensi linier pembangkit angka acak</li>
    <li>Membalik langkah: X_n ≡ a⁻¹(X_{n+1} − c) (mod m)</li>
    <li>Mengapa gcd(a, m) = 1 diperlukan agar dapat dibalik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Generator kongruensi linier dapat dibalik secara unik ke keadaan sebelumnya jika dan hanya jika gcd(a, m) = 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk maju, substitusi X_n ke (aX_n + c) mod m. 2. Untuk mundur, selesaikan aX_n ≡ X_{n+1} − c (mod m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X_{n+1} ≡ 5X_n + 3 (mod 16) dengan X_1 = 9: mundur satu langkah memberi 5X_0 ≡ 6 (mod 16). Karena 5×13 = 65 ≡ 1, X_0 ≡ 78 ≡ 14 (mod 16). Latihan: hitung X_2 dari X_1 = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>LCG sederhana tidak aman untuk kriptografi modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sisi komputasi kongruensi linier (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua parameter a dapat dibalik (misalnya a genap mod 16).</p>
  </details>
  <details>
  <summary><h3>D. Menentukan jumlah putaran roda gigi dan mesin berkala</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pertemuan kembali posisi bertanda pada dua roda gigi yang saling bersentuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung berapa putaran roda A agar tanda pada roda A dan roda B kembali sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang keliling roda dalam jumlah gigi</li>
    <li>Kongruensi g_A·x ≡ target (mod g_B)</li>
    <li>Penyederhanaan dengan gcd(g_A, g_B)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Roda gigi ber-gigi g_A dan g_B sejajar kembali pada posisi awal tepat setiap lcm(g_A, g_B)/g_A putaran roda A (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah jumlah gigi menjadi modulus dan koefisien. 2. Sederhanakan dengan d = gcd(g_A, g_B). 3. Selesaikan x positif terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roda A memiliki 12 gigi dan roda B 18 gigi. Keduanya kembali sejajar di titik nol saat 12x ≡ 0 (mod 18) ⇒ 2x ≡ 0 (mod 3) ⇒ x = 3 putaran roda A (2 putaran roda B). Latihan: cari berapa putaran agar gigi 0 pada A bertemu gigi 6 pada B.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan selip mekanis nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh penerapan siklik Bab 10 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan 12 dan 18 tanpa membagi FPB = 6.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan pola soal sisa pembagian berulang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri khas kalimat yang mengarah ke persamaan ax ≡ b (mod m) dibanding kongruensi biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dengan cepat variabel mana yang menjadi koefisien a, sisa b, dan modulus m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel tak diketahui x berada di depan 'setiap x kali'</li>
    <li>Lompatan tetap menjadi koefisien a</li>
    <li>Ukuran siklus penuh menjadi modulus m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyusunan model tepat menuntut pemetaan tegas antara besaran berubah (x), langkah (a), target sisa (b), dan periode (m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apa yang ditanyakan (x). 2. Identifikasi apa yang diulang sebanyak x kali (a). 3. Identifikasi panjang satu putaran penuh (m) dan selisih target (b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 'setiap 7 jam hingga pukul 00.00 dari pukul 09.00', variabel adalah banyak loncatan (x), langkah a = 7, periode m = 24, target b = −9 ≡ 15. Latihan: petakan tiga soal cerita pendek ke bentuk ax ≡ b (mod m).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup banyak periode simultan (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian aplikasi sebelum tabel langkah Bab 11 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi modulus m dengan koefisien langkah a.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel langkah penyelesaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh alur kerja sistematis, tabel keputusan metode, dan lembar cek cepat penyelesaian ax ≡ b (mod m).</p>
  <details>
  <summary><h3>A. Diagram alur langkah demi langkah ax ≡ b (mod m)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan satu prosedur standar dari awal pembacaan soal hingga verifikasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengikuti 6 langkah baku tanpa melompati pemeriksaan FPB maupun pengembangan solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: reduksi a, b mod m</li>
    <li>Langkah 2: hitung d = gcd(a, m) &amp; cek d | b</li>
    <li>Langkah 3–6: bagi d, selesaikan, kembangkan d solusi, verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan baku ini menjamin tidak ada solusi hilang dan tidak ada usaha sia-sia pada persamaan tanpa solusi (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi a, b. 2. Cek d | b. 3. Bagi (a, b, m) oleh d. 4. Cari x₀ mod m/d. 5. Tambah k(m/d) untuk k = 0..d−1. 6. Substitusikan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap pada 18x ≡ 30 (mod 42): d=6, bagi 6 → 3x ≡ 5 (mod 7) → x₀ ≡ 4 (mod 7) → kembangkan ke 4, 11, 18, 25, 32, 39 (mod 42). Latihan: jalankan seluruh 6 langkah pada 14x ≡ 21 (mod 35).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu kongruensi linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh Bab 2–6 dalam satu tabel referensi (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah 2 (cek d | b) dan langsung menjalankan substitusi.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan metode: mental vs invers vs Euclid</h3></summary>
  <p><strong>Catatan:</strong> Membantu siswa memilih alat paling praktis sesuai ukuran angka pada soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencocokkan ciri soal (a kecil, m prima, d &gt; 1, angka besar) ke teknik tercepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trik tambah km saat a ≤ 9</li>
    <li>Tabel pasangan invers untuk prima kecil</li>
    <li>Euclid diperluas untuk a, m ≥ 15</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan dan akurasi penyelesaian meningkat ketika metode dipilih sesuai ukuran koefisien dan nilai d (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lihat besar a dan m. 2. Periksa apakah a dan b punya faktor bersama. 3. Pilih metode yang membutuhkan langkah paling sedikit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 3x ≡ 2 (mod 11), trik mental (2+11 tidak, 2+22=24→8) selesai dalam 2 detik; untuk 37x ≡ 19 (mod 101), tabel Euclid jauh lebih aman. Latihan: pilih metode terbaik untuk 5 soal.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk implementasi kode, selalu gunakan Euclid Diperluas.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 4, 5, dan 6 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tebak-tebakan acak pada modulus besar seperti m = 97.</p>
  </details>
  <details>
  <summary><h3>C. Tabel daftar invers cepat modulo 7, 11, 13, 17, dan 26</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan referensi cepat untuk menyelesaikan latihan dan sandi affine tanpa mengulang hitungan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca pasangan invers dengan benar dan memverifikasinya dengan perkalian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar lengkap invers untuk mod 7, 11, 13</li>
    <li>Pasangan 12 unit modulo 26 untuk sandi affine</li>
    <li>Verifikasi cepat a·a⁻¹ ≡ 1 (mod m)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam tabel modulo 26 hanya 12 bilangan ganjil bukan 13 yang memiliki invers (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari modulus m. 2. Baca pasangan (a, a⁻¹). 3. Kalikan kedua angka dalam pikiran untuk mengonfirmasi sisa 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 26, (3,9), (5,21), (7,15), (11,19), (17,23), dan (1,1), (25,25) membentuk seluruh 12 unit. Latihan: cek (11×19) mod 26.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk modulus di luar daftar, gunakan tabel Euclid.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung latihan Bab 10 dan Bab 13 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari invers bagi 13 atau bilangan genap di modulo 26.</p>
  </details>
  <details>
  <summary><h3>D. Tabel konversi kongruensi linier ↔ Diophantine ↔ sistem dua persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan padanan notasi dan arti parameter pada tiga bentuk soal yang saling terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan satu masalah ke bentuk padanannya tanpa kehilangan syarat atau solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ax ≡ b (mod m) ↔ ax − my = b</li>
    <li>x ≡ r₁, r₂ ↔ m₁k ≡ r₂ − r₁ (mod m₂)</li>
    <li>Perbedaan bentuk hasil akhir masing-masing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga representasi ekuivalen secara logis sehingga pembaca bebas memilih bentuk paling sederhana untuk diselesaikan (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca tipe pertanyaan asli. 2. Terjemahkan ke bentuk satu kongruensi linier. 3. Kembalikan jawaban ke format asli yang diminta soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal Diophantine 11x + 17y = 1 mudah diselesaikan lewat 11x ≡ 1 (mod 17), menghasilkan x ≡ 14 (mod 17) dan pasangan (x, y) = (−3, 2). Latihan: konversi balik satu hasil sistem dua kongruensi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan umum ≥3 persamaan ditunda ke Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 7 dan Bab 9 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan variabel k menjadi x setelah menyelesaikan kongruensi substitusi.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir sebelum menyerahkan jawaban</h3></summary>
  <p><strong>Catatan:</strong> Memberikan empat butir cek cepat yang mencegah hampir semua kehilangan nilai di ujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi keutuhan, jumlah, rentang, dan kebenaran seluruh solusi akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: apakah jumlah solusi tepat d?</li>
    <li>Cek 2: apakah semua solusi di [0, m−1]?</li>
    <li>Cek 3–4: uji substitusi dan beda antar-solusi m/d</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pemeriksaan akhir hanya memakan 15 detik namun memangkas kesalahan sepele secara drastis (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah solusi tertulis dan bandingkan dengan d. 2. Periksa jarak antar-solusi harus m/d. 3. Uji satu solusi ujung ke persamaan asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika soal meminta solusi 12x ≡ 18 (mod 30) dan tertulis {4, 9, 14}, daftar periksa langsung menangkap bahwa 3 solusi lagi (19, 24, 29) tertinggal! Latihan: periksa jawaban salah yang diberikan untuk 6x ≡ 12 (mod 18).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab referensi sebelum katalog kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 dengan Bab 12 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti langsung begitu menemukan satu solusi x₀.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kongruensi linier</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kesalahan paling sering dilakukan saat menyelesaikan persamaan kongruensi linier beserta perbaikannya.</p>
  <details>
  <summary><h3>A. Hanya menuliskan satu solusi saat d = gcd(a, m) &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kebiasaan menganggap kongruensi linier selalu memiliki satu jawaban seperti ax = b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan melengkapi solusi yang hilang dengan rumus x₀ + k(m/d).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh keliru: menulis x ≡ 4 (mod 15) untuk 6x ≡ 9 (mod 15)</li>
    <li>Perbaikan: x ≡ 4, 9, 14 (mod 15)</li>
    <li>Cek selalu d sebelum menjawab</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat d = gcd(a, m) &gt; 1 dan d | b, menulis hanya satu solusi mod m tidak lengkap (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan nilai d selalu dicatat di awal. 2. Bila d &gt; 1, daftarkan tepat d residu unik mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10x ≡ 15 (mod 25), d = 5 sehingga jawaban benar adalah {4, 9, 14, 19, 24} mod 25, bukan hanya 4. Latihan: lengkapi jawaban yang kurang untuk 8x ≡ 12 (mod 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sama bila modulus diperbesar kembali.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingat kembali Bab 3 subbab A (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Puas karena satu jawaban x₀ yang diuji substitusi memang benar.</p>
  </details>
  <details>
  <summary><h3>B. Mencoba mencari invers saat gcd(a, m) &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa algoritma Euclid justru menghasilkan d &gt; 1 dan bukan 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali kapan harus berhenti mencari invers dan beralih ke penyederhanaan modulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinyal kegagalan: gcd(a, m) ≠ 1</li>
    <li>Tidak ada bilangan u sehingga au ≡ 1 (mod m)</li>
    <li>Solusi benar: bagi (a, b, m) oleh d</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invers a⁻¹ mod m tidak pernah ada bila gcd(a, m) &gt; 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa gcd(a, m) terlebih dahulu. 2. Jika d &gt; 1, cek d | b. 3. Bagi seluruh persamaan oleh d sebelum mencari invers.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 6x ≡ 12 (mod 9), tidak ada invers dari 6 mod 9; setelah dibagi 3 menjadi 2x ≡ 4 (mod 3), barulah invers 2 mod 3 (= 2) dapat dipakai! Latihan: jelaskan mengapa 10x ≡ 7 (mod 15) mustahil diselesaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada 'invers semu' di kongruensi elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 dan Bab 6 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua bilangan ganjil di modulus genap memiliki invers.</p>
  </details>
  <details>
  <summary><h3>C. Salah tanda pada substitusi mundur Euclid</h3></summary>
  <p><strong>Catatan:</strong> Membongkar sumber kesalahan paling umum saat menguraikan baris Euclid dari bawah ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan tanda dengan audit balik a·u mod m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda minus lupa didistribusikan ke dalam kurung</li>
    <li>Solusi x₀ menghasilkan −b alih-alih +b</li>
    <li>Kelebihan metode tabel Bab 5 subbab C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila hasil akhir memenuhi a·x₀ ≡ −b (mod m), maka mengganti x₀ dengan (−x₀ mod m) langsung memperbaiki kesalahan tanda global (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu uji a·u mod m = d. 2. Bila keluar m − d, cukup ubah tanda u. 3. Gunakan metode tabel maju untuk menghindari salah kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 17x ≡ 1 (mod 43), kesalahan tanda sering menghasilkan u = 5 (padahal 17×5 = 85 ≡ −1 mod 43), yang langsung diperbaiki menjadi −5 ≡ 38. Latihan: uji tanda u = 11 pada 15x ≡ 1 (mod 26).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kesalahan di tengah langkah tetap perlu cek ulang tabel.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kebiasaan audit Bab 5 subbab E (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai hasil Euclid panjang tanpa melakukan satu pun uji perkalian.</p>
  </details>
  <details>
  <summary><h3>D. Menulis modulus akhir sebagai m₁·m₂ saat tidak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa dua kongruensi ber-gcd &gt; 1 selalu memakai KPK (lcm) sebagai modulus gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan modulus gabungan berlebih pada sistem dua persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh salah: menulis mod 24 untuk gabungan mod 4 dan mod 6</li>
    <li>Perbaikan: mod lcm(4, 6) = mod 12</li>
    <li>Memeriksa apakah ada solusi berbeda yang terlewat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus gabungan sistem x ≡ r₁ (mod m₁) dan x ≡ r₂ (mod m₂) selalu tepat sama dengan lcm(m₁, m₂) = m₁m₂ / gcd(m₁, m₂) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selalu d = gcd(m₁, m₂). 2. Gunakan L = m₁·m₂/d. 3. Pastikan solusi akhir berada di [0, L−1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x ≡ 1 (mod 4) dan x ≡ 5 (mod 6), jawaban tepat adalah x ≡ 5 (mod 12) — yaitu 5 dan 17 mod 24 — bukan hanya 5 mod 24. Latihan: hitung modulus gabungan yang tepat untuk mod 10 dan mod 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibahas lebih luas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7 subbab B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan FPB saat menggabungkan dua modulus.</p>
  </details>
  <details>
  <summary><h3>E. Mereduksi salah satu koefisien lalu lupa menyamakan satuan mod</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kesalahan fatal mengubah nilai a menjadi sisa modulo d atau mengubah modulus tanpa alasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga konsistensi modulus di seluruh baris pekerjaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak boleh mereduksi a mod m menjadi a mod b</li>
    <li>Tidak boleh mencoret faktor pada a dan b sambil membagi m bila gcd(c, m) = 1</li>
    <li>Penulisan eksplisit '(mod ...)' pada tiap baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus hanya berubah saat seluruh persamaan (a, b, dan m) dibagi dengan faktor persekutuan d = gcd(a, m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang '(mod m)' di ujung setiap baris. 2. Tandai dengan jelas baris tempat modulus berubah dari m menjadi m/d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 12x ≡ 18 (mod 35), mencoret 6 memberi 2x ≡ 3 (mod 35), bukan (mod 35/6). Latihan: temukan kesalahan pada langkah '14x ≡ 6 (mod 15) ⇒ 7x ≡ 3 (mod 5)'.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kesalahan aljabar tulis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab kesalahan sebelum latihan terfokus Bab 13–14 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda '(mod m)' selama hitungan sehingga modulus tertukar di tengah jalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan FPB satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terhitung sistematis untuk seluruh kasus gcd(a, m) = 1 mulai dari modulus kecil hingga besar.</p>
  <details>
  <summary><h3>A. Latihan mental cepat untuk a kecil dan m prima</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran menyelesaikan persamaan seperti 3x ≡ 5 (mod 11) dalam beberapa detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan lima kongruensi ber-FPB 1 dengan trik menambah kelipatan modulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji b + km hingga habis dibagi a</li>
    <li>Konfirmasi x₀ ∈ [0, m−1]</li>
    <li>Verifikasi perkalian balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila gcd(a, m) = 1, selalu terdapat tepat satu solusi unik x₀ ∈ {0, ..., m−1} (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan kelipatan m ke b sampai habis dibagi a. 2. Bagi dengan a. 3. Periksa a·x₀ ≡ b (mod m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 5x ≡ 3 (mod 11): 3+11=14 (tidak), 3+22=25 (habis dibagi 5!) ⇒ x ≡ 5 (mod 11). Cek: 25 ≡ 3 (mod 11). Latihan: selesaikan 3x ≡ 7 (mod 13), 4x ≡ 9 (mod 15), dan 6x ≡ 5 (mod 17).</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan hanya saat a kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4 subbab B (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi hasil b + km dengan a.</p>
  </details>
  <details>
  <summary><h3>B. Latihan tabel invers dan sandi affine mod 26</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemakaian pasangan invers mod 26 pada persamaan linier dan dekripsi pesan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan 26-mod serta mendekripsi satu kata pendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek gcd(a, 26) = 1</li>
    <li>Gunakan tabel invers Bab 11</li>
    <li>Ubah angka kembali ke huruf A=0..Z=25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh persamaan ax ≡ b (mod 26) dengan a ganjil bukan 13 memiliki tepat satu solusi unik (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan a⁻¹ mod 26. 2. Kalikan ke b dan reduksi mod 26. 3. Verifikasi dengan a·x₀ mod 26.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 7x ≡ 1 (mod 26): karena 7×15 = 105 = 4×26 + 1, maka x ≡ 15 (mod 26). Untuk 7x ≡ 4 (mod 26), x ≡ 60 ≡ 8 (mod 26). Latihan: selesaikan 11x ≡ 5 (mod 26) dan 19x ≡ 12 (mod 26).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengkodean spasi/tanda baca diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10 subbab A (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengingat invers mod 26 karena tidak mengalikan balik.</p>
  </details>
  <details>
  <summary><h3>C. Latihan tabel Euclid Diperluas untuk modulus besar</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian menjalankan tabel Euclid 3–5 baris pada bilangan dua hingga tiga digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan invers dan solusi unik dari ax ≡ b (mod m) saat m &gt; 40.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun kolom (r, q, s)</li>
    <li>Hitung s saat r = 1</li>
    <li>Konversi s negatif ke positif mod m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode tabel Euclid memastikan invariansi s_i·a ≡ r_i (mod m) di setiap baris (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi baris 0 dan 1. 2. Lengkapi tiap baris hingga r = 1. 3. Kalikan u·b mod m. 4. Verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 17x ≡ 1 (mod 43): inversnya adalah 38. Untuk 17x ≡ 10 (mod 43): x ≡ 380 ≡ 36 (mod 43). Cek: 17×36 = 612 = 14×43 + 10. Latihan: selesaikan 29x ≡ 13 (mod 80) dan 23x ≡ 7 (mod 100).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan pemfaktoran prima m.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 5 subbab C (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik memasukkan urutan m dan a di baris awal.</p>
  </details>
  <details>
  <summary><h3>D. Latihan mencoret faktor bersama (a, b) yang saling prima dengan m</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengenalan peluang penyederhanaan instan sebelum menjalankan Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan persamaan berkoefisien besar namun mudah disederhanakan tanpa Euclid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari c = gcd(a, b)</li>
    <li>Pastikan gcd(c, m) = 1</li>
    <li>Selesaikan persamaan ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membagi a dan b oleh c = gcd(a, b) menjaga modulus m tetap utuh bila gcd(c, m) = 1 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gcd(a, b). 2. Cek apakah saling prima terhadap m. 3. Coret faktor tersebut lalu selesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 36x ≡ 48 (mod 55): gcd(36, 48) = 12 dan gcd(12, 55) = 1. Bagi 12 langsung menjadi 3x ≡ 4 (mod 55) ⇒ x ≡ 38 (mod 55). Cek: 3×38 = 114 ≡ 4. Latihan: selesaikan 28x ≡ 42 (mod 51).</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan mencoret bila c berbagi faktor dengan m.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab B (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan koefisien besar hingga terpaksa mengerjakan Euclid panjang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengubah Diophantine FPB satu menjadi kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih integrasi lengkap dari ax + my = b ke solusi umum parametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pasangan solusi (x(t), y(t)) serta solusi positif terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil modulo terhadap koefisien terkecil</li>
    <li>Hitung pasangan variabel lain</li>
    <li>Tulis bentuk parametrik lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena gcd(a, m) = 1, beda parameter x dan y tepat sebesar m dan −a (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah ke kongruensi. 2. Selesaikan solusi dasar x₀. 3. Cari y₀ = (b − ax₀)/m. 4. Tulis solusi umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan 8x + 15y = 1: mod 8 memberi 7y ≡ 1 (mod 8) ⇒ y ≡ 7 (mod 8). Pilih y₀ = 7 ⇒ x₀ = (1−105)/8 = −13. Umumnya x = −13 + 15t, y = 7 − 8t. Latihan: selesaikan 9x + 16y = 200 dengan x, y &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dua variabel saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9 menuju latihan FPB &gt; 1 Bab 14 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda parameter pada y.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan FPB lebih dari satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih kasus d = gcd(a, m) &gt; 1 baik yang memiliki tepat d solusi maupun yang tanpa solusi.</p>
  <details>
  <summary><h3>A. Latihan penyaringan cepat: bersolusi vs tanpa solusi</h3></summary>
  <p><strong>Catatan:</strong> Melatih refleks memeriksa d | b sebelum membuang waktu pada perhitungan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan enam persamaan dengan d &gt; 1 menjadi 0 solusi atau tepat d solusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung d = gcd(a, m)</li>
    <li>Evaluasi b mod d</li>
    <li>Tulis jumlah solusi tepat (0 atau d)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan bersolusi hanya ketika d | b; jika d ∤ b maka himpunan solusi adalah ∅ (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m). 2. Uji sisa b dibagi d. 3. Jika 0, catat d; jika tidak, catat 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 6x ≡ 5 (mod 9) (d=3, 3∤5 ⇒ 0 solusi) dan 6x ≡ 9 (mod 15) (d=3, 3|9 ⇒ 3 solusi). Latihan: klasifikasikan 12x ≡ 16 (mod 20), 12x ≡ 18 (mod 20), 15x ≡ 25 (mod 35), dan 21x ≡ 14 (mod 28).</p>
  <h4>Batas Cakupan</h4>
  <p>Tahap awal sebelum menghitung solusi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2 dan Bab 3 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap d | a cukup tanpa mengecek d | b.</p>
  </details>
  <details>
  <summary><h3>B. Latihan penuh menyederhanakan dan mengembangkan d solusi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengerjaan utuh dari penyederhanaan modulus hingga daftar lengkap d solusi modulo m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan lima persamaan linier ber-d &gt; 1 secara eksak beserta verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi a, b, m dengan d</li>
    <li>Selesaikan x₀ mod m/d</li>
    <li>Daftarkan seluruh x₀ + k(m/d) untuk k = 0..d−1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh d solusi yang dihasilkan wajib berada di [0, m−1] dan saling berbeda (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d dan bagi ketiganya. 2. Cari x₀. 3. Tambahkan m/d sebanyak d − 1 kali. 4. Cek solusi pertama dan terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 18x ≡ 30 (mod 42): d = 6 → 3x ≡ 5 (mod 7) → x₀ = 4 (mod 7) → seluruh solusi mod 42 adalah {4, 11, 18, 25, 32, 39}. Latihan: selesaikan penuh 12x ≡ 18 (mod 30) dan 15x ≡ 21 (mod 24).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan m tidak terlalu besar untuk daftar manual.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan penuh Bab 6 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada x₀ = 4 mod 7 tanpa memperluas ke 6 solusi mod 42.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menggunakan Euclid saat d &gt; 1 dan m besar</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan tabel Euclid sesudah tahap pembagian d pada persamaan berangka tiga digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan 30x ≡ 45 (mod 105) dan sejenisnya tanpa salah hitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan awal memangkas ukuran angka drastis</li>
    <li>Jalankan Euclid pada angka hasil reduksi</li>
    <li>Kembangkan hasil ke mod m asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi oleh d terlebih dahulu memangkas ukuran tabel Euclid sekaligus menjamin gcd(a', m') = 1 (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi (a, b, m) oleh d. 2. Selesaikan a'x ≡ b' (mod m') dengan tabel Euclid. 3. Kembalikan d solusi mod m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 14x ≡ 30 (mod 100): d = 2 → 7x ≡ 15 (mod 50). Karena 7×(−7) = −49 ≡ 1 (mod 50), x₀ ≡ 43×15 = 645 ≡ 45 (mod 50) ⇒ solusi mod 100 adalah 45 dan 95. Latihan: selesaikan 34x ≡ 50 (mod 106).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak perlu mendaftar bila d sangat besar; cukup tulis bentuk x₀ + k(m/d).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5 dan Bab 6 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan balik modulus dengan d di akhir.</p>
  </details>
  <details>
  <summary><h3>D. Latihan sistem dua kongruensi dengan modulus tidak saling prima</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengujian konsistensi dan penggabungan modulus menjadi lcm(m₁, m₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan atau membuktikan ketiadaan solusi bagi sistem dua kongruensi ber-gcd &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji r₁ ≡ r₂ (mod gcd(m₁, m₂))</li>
    <li>Substitusi x = m₁k + r₁</li>
    <li>Nyatakan hasil akhir mod lcm(m₁, m₂)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila r₁ ≢ r₂ (mod d), sistem segera dinyatakan tidak memiliki solusi (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(m₁, m₂). 2. Uji konsistensi. 3. Bila konsisten, substitusi dan selesaikan kongruensi linier k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan x ≡ 3 (mod 6) dan x ≡ 7 (mod 10): d = 2, dan 3 ≡ 7 (mod 2) (konsisten). x = 10k + 7 ≡ 3 (mod 6) → 4k ≡ 2 (mod 6) → 2k ≡ 1 (mod 3) ⇒ k ≡ 2 (mod 3) ⇒ x ≡ 27 (mod 30). Latihan: uji dan selesaikan x ≡ 4 (mod 8) dan x ≡ 10 (mod 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Persiapan langsung untuk sistem tiga atau lebih persamaan di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 7 subbab B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab x ≡ 27 (mod 60) alih-alih mod lcm(6, 10) = 30.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mendeteksi kesalahan pada pengerjaan teman</h3></summary>
  <p><strong>Catatan:</strong> Melatih mata kritis mengaudit langkah penyelesaian ax ≡ b (mod m) yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan dan memperbaiki kesalahan pada tiga contoh pengerjaan fiktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menangkap solusi hilang</li>
    <li>Menangkap pencoretan modulus salah</li>
    <li>Menangkap salah tanda Euclid</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan mengaudit langkah pembuktian memperdalam penguasaan syarat perlu dan cukup (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek gcd pada baris pertama. 2. Cek apakah setiap perubahan modulus sah. 3. Uji seluruh jawaban akhir ke soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: '6x ≡ 18 (mod 24) ⇒ x ≡ 3 (mod 24)'. Kesalahan: d = 6 hilang sehingga seharusnya x ≡ 3 (mod 4), yakni {3, 7, 11, 15, 19, 23} mod 24. Latihan: perbaiki '10x ≡ 12 (mod 15) ⇒ 5x ≡ 6 (mod 15) ⇒ x ≡ 9 (mod 15)'.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan prosedural umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 menuju soal cerita Bab 15 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek apakah solusi pertama memenuhi persamaan tanpa memeriksa kelengkapan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita pembagian bersisa tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemodelan masalah nyata pembagian rata, pengemasan, dan sisa konstan menjadi kongruensi linier.</p>
  <details>
  <summary><h3>A. Pembagian barang dengan sisa konstan pada banyak kelompok</h3></summary>
  <p><strong>Catatan:</strong> Mengubah soal 'setiap kelompok m menyisakan r' ke dalam satu kongruensi atau sistem sisa sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan jumlah barang terkecil positif atau dalam rentang yang memenuhi syarat sisa tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ax ≡ b (mod m)</li>
    <li>Pemakaian lcm bila sisa sama untuk banyak pembagi</li>
    <li>Penerjemahan 'kurang k' menjadi −k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat sebuah jumlah x dibagi beberapa ukuran m_i selalu bersisa r sama, berlaku x ≡ r (mod lcm(m_1, ..., m_k)) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh ukuran pembagi m_i dan sisa r. 2. Hitung L = lcm(m_i). 3. Selesaikan x ≡ r (mod L) sesuai rentang soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kelereng dalam stoples bila dikelompokkan per 4, 6, atau 9 selalu tersisa 3. Maka x ≡ 3 (mod lcm(4,6,9)) = x ≡ 3 (mod 36), sehingga jumlah terkecil &gt; 3 adalah 39. Latihan: cari jumlah terkecil antara 100 dan 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus sisa berbeda-beda dibahas penuh pada Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7 subbab C dalam soal cerita (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan 4 × 6 × 9 = 216 alih-alih mengambil lcm = 36.</p>
  </details>
  <details>
  <summary><h3>B. Soal pembelian paket dengan harga satuan dan kembalian tetap</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan masalah 'membeli x paket seharga a menghasilkan sisa b saat ditukar pecahan m' ke ax ≡ b (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah paket x yang mungkin dalam batas anggaran atau stok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga total ax dan sisa pembagian b</li>
    <li>Penggunaan syarat d | b untuk kelayakan</li>
    <li>Penyusunan daftar nilai x sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah kelipatan harga bersisa tetap dimodelkan langsung sebagai ax ≡ b (mod m) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi harga per paket (a), pecahan (m), dan sisa (b). 2. Selesaikan ax ≡ b (mod m). 3. Saring sesuai batas atas stok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setiap pak berisi 14 buku; jika x pak dibagikan ke rak isi 100 buku tersisa 30 buku. Persamaan 14x ≡ 30 (mod 100) memberi x ≡ 45 atau 95 (mod 100). Latihan: hitung total buku untuk solusi terkecil x = 45.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup diskon bertingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil terhitung Bab 14 dengan narasi nyata (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan angka 14 dan 100 saat membentuk kongruensi.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian beban kerja di antara tim dengan sisa tetap</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kongruensi linier untuk mengatur banyak hari kerja agar target produksi pas dengan batas shift.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan banyak siklus x agar total output memenuhi syarat pembagian tim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju produksi per siklus sebagai koefisien a</li>
    <li>Ukuran batch akhir sebagai modulus m</li>
    <li>Pemilihan x minimum positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah penyelarasan batch produksi dengan jadwal pengiriman direduksi ke ax ≡ b (mod m) (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis total produksi setelah x siklus. 2. Terapkan syarat sisa terhadap ukuran batch m. 3. Pilih x terkecil yang memenuhi tenggat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin mencetak 18 komponen per jam; agar sisa stok pas 30 komponen terhadap peti isi 42 saat akhir shift, 18x ≡ 30 (mod 42) memberi solusi jam terkecil x = 4 jam (4×18 = 72 = 1×42 + 30). Latihan: sebutkan jam berikutnya yang juga memenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kerusakan mesin acak.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi jadwal Bab 10 (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan solusi x = 4 dan hanya menulis x = 11.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan masalah dua jenis koin atau voucher</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penerapan Bab 9 dalam menghitung semua cara membayar nominal pas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan banyak kombinasi pembayaran sah dengan dua denominasi berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan ax + my = b</li>
    <li>Konversi ke ax ≡ b (mod m)</li>
    <li>Pencatatan seluruh pasangan tak negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah kombinasi pembayaran dua denominasi ekuivalen dengan mencari solusi tak negatif ax ≡ b (mod m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ax + my = b. 2. Cek gcd(a, m) | b. 3. Gunakan kongruensi untuk solusi umum lalu batasi x ≥ 0, y ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang pembeli membayar tepat Rp50.000 dengan voucher Rp4.000 dan Rp7.000: 4x + 7y = 50 → 4x ≡ 50 ≡ 1 (mod 7) ⇒ x ≡ 2 (mod 7). Solusi tak negatif: (2, 6) dan (9, 2). Latihan: hitung untuk nominal Rp100.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk 3 denominasi atau lebih perlu enumerasi kasus.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 9 subbab C (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membatasi nilai y ≥ 0 sehingga muncul pembayaran negatif.</p>
  </details>
  <details>
  <summary><h3>E. Latihan verifikasi cerita mustahil dan koreksi syarat</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan mendeteksi inkonsistensi angka pada soal cerita dan memperbaikinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sebuah syarat sisa tidak mungkin terpenuhi lalu menyarankan revisi nilai b minimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji d = gcd(a, m) terhadap b</li>
    <li>Menyarankan nilai b terdekat yang kelipatan d</li>
    <li>Penjelasan sederhana dalam bahasa sehari-hari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d ∤ b, tidak ada modifikasi ukuran x yang mampu memenuhi syarat tanpa mengubah b atau m (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kongruensi dari cerita. 2. Uji d | b. 3. Jika gagal, laporkan mustahil dan beri contoh b yang sah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cerita menuntut 6x pak buku isi 6 dibagi ke dus isi 9 menyisakan 5 buku (6x ≡ 5 mod 9). Karena 3 ∤ 5, hal itu mustahil; nilai sisa terdekat yang sah adalah 3 atau 6. Latihan: cek cerita 12x ≡ 10 (mod 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup soal cerita sebelum taksiran jumlah solusi Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 subbab C dengan komunikasi praktis (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus menebak angka x sampai puluhan kali tanpa menguji FPB.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan teknik menghitung dan memperkirakan banyaknya solusi kongruensi linier pada rentang [A, B] yang sangat besar.</p>
  <details>
  <summary><h3>A. Taksiran cepat melalui panjang rentang dibagi modulus efektif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jumlah solusi pada interval panjang K berada sangat dekat dengan K / (m/d) = K·d / m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkirakan batas bawah dan atas banyaknya solusi tanpa mendaftar satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modulus efektif L = m/d</li>
    <li>Rumus batas bawah ⌊K/L⌋ dan batas atas ⌈K/L⌉</li>
    <li>Kondisi K kelipatan L memberi hasil eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rentang berisi K bilangan bulat berurutan, banyaknya solusi ax ≡ b (mod m) (saat d | b) selalu tepat ⌊K/L⌋ atau ⌊K/L⌋ + 1 dengan L = m/d (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m) dan cek d | b. 2. Hitung L = m/d dan K = B − A + 1. 3. Taksir sekitar K/L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 14x ≡ 30 (mod 100) (L = 50) pada [1, 1000] (K = 1000): karena 1000 habis dibagi 50, ada tepat 20 solusi. Pada [1, 1020], ada 20 atau 21 solusi. Latihan: taksir untuk [1, 5000] pada 12x ≡ 18 (mod 30).</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran berlaku hanya bila d | b (bila tidak, hasilnya pasti tepat 0).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3 subbab D ke rentang umum (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan m alih-alih L = m/d saat menghitung taksiran K/L.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung eksak banyak solusi di [A, B] tanpa enumerasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu solusi dasar x₀ untuk menghitung t_max − t_min + 1 secara tepat bahkan bagi interval jutaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah eksak solusi di dalam interval besar seperti [1000, 9999].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari satu solusi dasar x₀ ∈ [0, L−1]</li>
    <li>Hitung t_min = ⌈(A − x₀)/L⌉ dan t_max = ⌊(B − x₀)/L⌋</li>
    <li>Hasil eksak = max(0, t_max − t_min + 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan x₀ ∈ [0, L−1], jumlah eksak anggota [x₀]_L pada [A, B] bebas dari besarnya B − A (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan x₀ mod L. 2. Hitung t_min dan t_max memakai pembagian bilangan bulat. 3. Evaluasi t_max − t_min + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 14x ≡ 30 (mod 100) (x₀ = 45, L = 50) pada [1000, 9999]: t_min = ⌈955/50⌉ = 20, t_max = ⌊9954/50⌋ = 199, jumlah = 199 − 20 + 1 = 180. Latihan: hitung untuk [500, 1200] pada 9x ≡ 12 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memerlukan satu solusi x₀ untuk seluruh interval.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 subbab B pada skala besar (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan kedua ujung ke bawah sehingga kehilangan satu titik di tepi A.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur kepadatan (fraksi) solusi di dalam ℤ</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proporsi bilangan bulat yang memenuhi ax ≡ b (mod m) secara asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang acak bahwa suatu bilangan bulat memenuhi kongruensi linier tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kepadatan saat d | b adalah d/m = 1/L</li>
    <li>Kepadatan saat d ∤ b adalah 0</li>
    <li>Perbandingan kepadatan antar-persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Asymptotic density himpunan solusi ax ≡ b (mod m) di ℤ⁺ adalah d/m bila d | b dan 0 bila d ∤ b (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m). 2. Uji d | b. 3. Jika lolos, kepadatannya tepat d/m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan 12x ≡ 18 (mod 30) memiliki d = 6 dan 6 | 18, sehingga kepadatannya 6/30 = 1/5 (20% dari semua bilangan bulat). Latihan: bandingkan kepadatan 4x ≡ 8 (mod 12) dan 3x ≡ 4 (mod 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kepadatan himpunan non-periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori bilangan dengan intuisi peluang diskret (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan ber-modulus besar selalu punya lebih sedikit solusi tanpa mengecek d.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir banyak pasangan (x, y) tak negatif pada Diophantine</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan jumlah solusi (x, y ≥ 0) dari ax + my = b dengan panjang interval b / (a·m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung estimasi cepat jumlah kombinasi pembayaran untuk nominal besar b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran kasar b/(a·m) saat gcd(a, m) = 1</li>
    <li>Taksiran umum d·b/(a·m) saat d | b</li>
    <li>Perbedaan maksimal ±1 dari nilai eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika d | b, banyaknya solusi tak negatif dari ax + my = b (a, m &gt; 0) berada dalam jarak 1 dari (d·b)/(a·m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek d | b. 2. Hitung rasio (d·b)/(a·m). 3. Bila butuh eksak, cari batas parameter t seperti Bab 9 subbab C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4x + 7y = 500 (d = 1), taksiran jumlah kombinasi adalah 500/28 ≈ 17,86 (sekitar 17 atau 18 pasangan). Latihan: hitung eksaknya dan bandingkan dengan 17,86.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila d ∤ b, banyaknya solusi selalu tepat 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 subbab C dengan analisis kepadatan (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan taksiran ini saat a atau m bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Latihan terpadu membandingkan dua kongruensi berbeda modulus</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis perbandingan banyak solusi antara dua persamaan pada satu rentang yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan persamaan mana yang memiliki solusi lebih banyak pada [1, 1000].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung L₁ dan L₂ masing-masing</li>
    <li>Uji apakah keduanya bersolusi (d | b)</li>
    <li>Gunakan rumus eksak bila K/L₁ dan K/L₂ berdekatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dengan modulus efektif L = m/d lebih kecil umumnya memuat lebih banyak solusi di interval sama (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan keduanya memenuhi d | b. 2. Bandingkan L₁ = m₁/d₁ dan L₂ = m₂/d₂. 3. Hitung eksak bila selisih sangat kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di [1, 1000], bandingkan 6x ≡ 9 (mod 15) (L = 5 → 200 solusi) dengan 3x ≡ 4 (mod 7) (L = 7 → 142 atau 143 solusi). Latihan: pastikan nilai eksak kedua pada [1, 1000].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup kajian kuantifikasi solusi sebelum Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan pengulangan sisa Bab 17 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membandingkan m = 15 vs m = 7 tanpa membagi dengan d = 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kongruensi dan pengulangan sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari sifat periodik hasil evaluasi ax mod m dan cara memanfaatkan pengulangan sisa dalam tabel jadwal dan pola.</p>
  <details>
  <summary><h3>A. Periode barisan f(x) = (ax + b) mod m</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa nilai ax + b mod m pasti mengulang secara periodik dengan periode tepat L = m/gcd(a, m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan panjang siklus berulang dari fungsi linier modulo m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat f(x + L) ≡ f(x) (mod m)</li>
    <li>Panjang periode tepat L = m/d</li>
    <li>Semua m/d nilai dalam satu periode saling berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f(x) = (ax + b) mod m berperiode murni dengan panjang periode terkecil L = m / gcd(a, m) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung d = gcd(a, m). 2. Hitung L = m/d. 3. Daftarkan f(0), f(1), ..., f(L−1) untuk mendapatkan seluruh pola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = (6x + 2) mod 10: d = 2 sehingga periode L = 5, menghasilkan pola [2, 8, 4, 0, 6] yang terus berulang selamanya. Latihan: tentukan periode dan daftar satu siklus penuh dari (4x + 1) mod 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan barisan pangkat a^x yang bisa memiliki praperiode.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 subbab D dengan struktur solusi Bab 3 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira periode fungsi (ax + b) mod m selalu sama dengan m.</p>
  </details>
  <details>
  <summary><h3>B. Menemukan kapan dua barisan linier bertemu</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah f(x) ≡ g(x) (mod m) dengan menyatukannya menjadi satu kongruensi linier (a − c)x ≡ (d − b) (mod m).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan seluruh waktu x ketika dua jadwal linier menghasilkan sisa sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan dua ruas: a₁x + b₁ ≡ a₂x + b₂ (mod m)</li>
    <li>Sederhanakan ke bentuk standar Ax ≡ B (mod m)</li>
    <li>Uji apakah keduanya pernah bertemu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua proses linier bertemu modulo m jika dan hanya jika gcd(a₁ − a₂, m) membagi (b₂ − b₁) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindahkan seluruh suku x ke kiri dan konstanta ke kanan. 2. Reduksi koefisien mod m. 3. Selesaikan seperti Bab 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua proses (5x + 1) mod 12 dan (2x + 7) mod 12 bertemu saat 3x ≡ 6 (mod 12) ⇒ x ≡ 2 (mod 4), yakni x = 2, 6, 10 (mod 12). Latihan: uji apakah (4x + 1) mod 10 dan (2x + 4) mod 10 pernah bertemu.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila modulus berbeda, masuk ke wilayah sistem simultan (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penyelesaian linier pada dua pola dinamis (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua barisan berbeda selalu pasti pernah bertemu di suatu x.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali simetri dan invers pada pengulangan sisa</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan posisi simetris di dalam satu siklus penuh untuk membalik pencarian x dari nilai sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan peta balik (lookup) pada satu periode untuk mencari solusi cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap nilai muncul tepat d kali dalam [0, m−1]</li>
    <li>Pemetaan satu-ke-satu saat d = 1</li>
    <li>Deteksi instan nilai tak terjangkau</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan nilai yang dicapai f(x) = ax mod m tepat memuat kelipatan d = gcd(a, m) di {0..m−1} (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun daftar satu siklus [f(0), ..., f(L−1)]. 2. Cari posisi target b di dalam daftar. 3. Tambahkan k·L untuk semua solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada f(x) = 4x mod 12 (siklus [0, 4, 8]), target 4 langsung terbaca pada indeks x = 1 sehingga solusi mod 12 adalah 1, 4, 7, 10. Latihan: gunakan metode siklus untuk 6x ≡ 3 (mod 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya praktis untuk modulus kecil–menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam visualisasi Bab 1 subbab D (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari b di luar siklus lalu bingung karena tidak ketemu.</p>
  </details>
  <details>
  <summary><h3>D. Menjumlahkan satu atau banyak siklus sisa pembagian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah seluruh suku Σ f(x) mod m untuk ribuan suku secara efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan suku menjadi blok-blok penuh sepanjang periode L ditambah sisa ekor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung jumlah satu siklus S</li>
    <li>Bagi banyak suku N = q·L + r</li>
    <li>Total = q·S + jumlah r suku awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat periodik f(x) memangkas perhitungan jumlah N suku dari O(N) menjadi O(L) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan L dan satu daftar siklus [f(0)..f(L−1)]. 2. Hitung S = jumlah satu siklus. 3. Kalikan q·S lalu tambah sisa r suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = (3x + 1) mod 5 (L = 5, siklus [1, 4, 2, 0, 3], S = 10): jumlah 52 suku pertama (x=0..51) adalah 10(10) + (1 + 4) = 105. Latihan: hitung jumlah 100 suku pertama dari (6x + 2) mod 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penjumlahan dengan bobot tak periodik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 16 subbab B dengan kongruensi linier (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah suku antara x = 1..50 vs x = 0..50.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan pola siklus menuju kajian kasus jadwal Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan semua perangkat siklus linier yang langsung dipakai pada studi kasus jadwal berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan transisi lancar dari teori pengulangan sisa ke aplikasi jadwal dunia nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek periode L = m/d</li>
    <li>Pertemuan dua jadwal = selisih koefisien</li>
    <li>Kesiapan menghadapi jadwal lintas siklus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis siklus linier membentuk tulang punggung perancangan jadwal rutin berulang tanpa benturan (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi periode masing-masing aktivitas. 2. Ubah syarat bertemu menjadi kongruensi linier. 3. Selesaikan dan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemahaman siklus (5x + 1) mod 12 langsung dipakai di Bab 18 untuk menentukan kapan jadwal piket berperiode 5 hari jatuh tepat pada hari Senin. Latihan: rumuskan kongruensi pertemuan dua piket.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem tiga jadwal sekaligus dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai pengantar langsung Bab 18 (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengurai ratusan hari di kalender satu per satu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus sisa pembagian jadwal berkala</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu penyelesaian utuh studi kasus jadwal piket, servis berkala, dan sinkronisasi siklus menggunakan kongruensi linier.</p>
  <details>
  <summary><h3>A. Skenario jadwal perawatan mesin tiap 5 hari terhadap siklus 7 hari</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pertanyaan 'kapan servis rutin ke-x jatuh tepat pada hari Senin'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun persamaan 5x ≡ r (mod 7) dari hari mulai awal dan menyelesaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penomoran Minggu=0, Senin=1, ..., Sabtu=6</li>
    <li>Menentukan posisi awal h₀</li>
    <li>Menyelesaikan x positif terkecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal berkala periode a yang dimulai di hari h₀ jatuh pada hari h_target saat h₀ + ax ≡ h_target (mod 7) (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan indeks hari 0..6. 2. Tulis h₀ + ax ≡ h_target (mod 7). 3. Selesaikan x mod (7/gcd(a,7)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika servis dimulai hari Rabu (3) tiap 5 hari, servis jatuh di Senin (1) saat 3 + 5x ≡ 1 (mod 7) ⇒ 5x ≡ 5 (mod 7) ⇒ x ≡ 1 (mod 7). Jadi servis ke-1 (5 hari kemudian) sudah hari Senin, lalu ke-8, ke-15, dst.! Latihan: hitung untuk hari Kamis (4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan jadwal libur nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 4, dan Bab 17 dalam kasus nyata (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengindeks Senin sebagai 1 lalu tidak konsisten di ruas kanan.</p>
  </details>
  <details>
  <summary><h3>B. Penyelarasan dua jadwal dengan modulus ber-FPB &gt; 1 (12 dan 18 hari)</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan bagaimana syarat bertemunya dua jadwal berperiode 12 dan 18 hari diatur oleh gcd(12, 18) = 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan jadwal A (tiap 12 hari, mulai hari 2) dan jadwal B (tiap 18 hari, mulai hari 8) jatuh di hari sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi ke sistem x ≡ 2 (mod 12) dan x ≡ 8 (mod 18)</li>
    <li>Uji konsistensi 2 ≡ 8 (mod 6)</li>
    <li>Cari solusi mod lcm(12, 18) = 36</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua jadwal bertemu hanya bila selisih hari mulai habis dibagi gcd(periode A, periode B) (Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek d = gcd(12, 18) = 6 dan apakah 6 | (8 − 2). 2. Tulis x = 18k + 8 ≡ 2 (mod 12). 3. Selesaikan k lalu kembalikan ke x mod 36.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>18k + 8 ≡ 2 (mod 12) → 6k ≡ −6 ≡ 6 (mod 12) → k ≡ 1 (mod 2) ⇒ x = 18(1) + 8 = 26 (mod 36). Jadi keduanya bertemu di hari ke-26, 62, 98, dst. Latihan: uji bila jadwal B mulai di hari ke-9.</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem 3 jadwal simultan dibahas penuh pada Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 7 subbab B (Burton, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan pertemuan berulang setiap 12 × 18 = 216 hari.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung banyak pertemuan dalam satu tahun (365 hari)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan teknik taksiran dan hitungan eksak Bab 16 untuk menjumlahkan kejadian dalam satu tahun kalender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tepat berapa kali jadwal bertemu dalam rentang [1, 365].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerapkan t_min dan t_max pada x ≡ 26 (mod 36)</li>
    <li>Daftar seluruh tanggal pertemuan bila perlu</li>
    <li>Memeriksa apakah ujung hari 365 masuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rentang [1, 365], banyaknya pertemuan mengikuti rumus t_max − t_min + 1 dari Bab 16 (Rosen, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis x = 36t + 26. 2. Selesaikan 1 ≤ 36t + 26 ≤ 365. 3. Hitung banyaknya t bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 1 ≤ 36t + 26 ≤ 365 diperoleh −0,69 ≤ t ≤ 9,42 ⇒ t ∈ {0..9}, sehingga terjadi tepat 10 pertemuan dalam setahun (hari ke-26 sampai ke-350). Latihan: hitung untuk tahun kabisat 366 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi jadwal dimulai di hari ke-1 tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 dan Bab 16 pada kasus nyata (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 365/36 = 10,1 lalu selalu menebak 10 tanpa memeriksa posisi awal 26.</p>
  </details>
  <details>
  <summary><h3>D. Menangani pergeseran jadwal dan pengecekan ulang solusi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis apa yang terjadi pada semua tanggal pertemuan jika satu jadwal mundur 2 hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ulang sistem secara cepat dan memeriksa apakah pertemuan masih mungkin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggeser r_B sebesar +2</li>
    <li>Uji ulang syarat konsistensi mod gcd</li>
    <li>Menyarankan geseran aman agar tetap bisa bertemu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran yang bukan kelipatan gcd(m₁, m₂) langsung memutus kemungkinan pertemuan kedua jadwal secara permanen (Niven et al., 1991).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui konstanta awal menjadi r_B + δ. 2. Cek apakah d | δ bila sebelumnya bertemu. 3. Bila tidak, hitung pertemuan terdekat mustahil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika jadwal B mundur 2 hari (mulai hari 10), maka 10 − 2 = 8 tidak habis dibagi 6 sehingga jadwal A dan B tidak akan pernah jatuh di hari yang sama lagi! Latihan: berapa hari pergeseran minimal agar tetap bertemu?</p>
  <h4>Batas Cakupan</h4>
  <p>Batas analisis untuk dua jadwal linier.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 2 dengan dinamika manajemen operasi (Niven et al., 1991).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua tanggal pertemuan hanya ikut mundur 2 hari saja.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan akhir Buku 07 dan jembatan menuju Teorema Sisa Cina (Buku 08)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh penguasaan persamaan kongruensi linier tunggal dan mempersiapkan langkah ke sistem simultan banyak modulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan keberhasilan menyelesaikan dua kongruensi ke kebutuhan Teorema Sisa Cina (Buku 08).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap tiga hasil: 0, 1, atau d solusi</li>
    <li>Penguasaan Euclid diperluas &amp; penyederhanaan modulus</li>
    <li>Alasan Buku 08 diperlukan saat modulus ≥ 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan menyelesaikan ax ≡ b (mod m) dan menemukan invers perkalian menjadi alat inti yang langsung dipakai untuk membangun solusi konstruktif Teorema Sisa Cina pada Buku 08 (Rosen, 2011; Burton, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan langkah penyederhanaan, Euclid, dan pemeriksaan d solusi sudah dikuasai penuh. 2. Lanjutkan ke sistem tiga atau lebih modulus simultan pada Buku 08.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah masalah melibatkan tiga siklus sekaligus (misalnya 3, 5, dan 7 hari), substitusi bertahap mulai panjang dan Buku 08 menghadirkan rumus konstruktif Teorema Sisa Cina yang elegan. Latihan: coba selesaikan x ≡ 1 (mod 3), x ≡ 2 (mod 5), x ≡ 3 (mod 7) sebagai pemanasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh CRT ditunda ke Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 07 dan membuka jalan mulus ke Buku 08 (Rosen, 2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghindari penguasaan invers sebelum mencoba menghafal rumus CRT.</p>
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
