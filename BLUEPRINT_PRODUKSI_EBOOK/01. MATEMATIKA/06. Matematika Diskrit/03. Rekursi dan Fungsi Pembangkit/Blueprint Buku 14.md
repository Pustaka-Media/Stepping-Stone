<h1>Solusi Rekursi Homogen: Akar Karakteristik</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> rekursi linear homogen berkoefisien tetap — penurunan persamaan karakteristik, akar real berbeda, akar rangkap (multiplisitas tinggi), akar kompleks konjugat, rekursi orde tiga, rumus Binet Fibonacci, sifat ruang solusi, diagnosis kesalahan umum, verifikasi dua arah, akar dominan asimtotik, serta kajian kasus populasi dua tahap. Teknik pemodelan dasar menjadi milik Buku 13, solusi rekursi non-homogen dan suku partikular menjadi milik Buku 15, fungsi pembangkit menjadi milik Buku 16, serta persamaan karakteristik persamaan diferensial menjadi milik cabang Calculus Buku 36.</p>

<p><strong>Pustaka Rujukan Utama:</strong> <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (8th ed.)</a>; <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (4th ed., Sec. 4.4)</a>; <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (2nd ed.)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021), <em>Linear Recurrence Relations with Constant Coefficients</em></a>.</p>

<details>
<summary><h2>Bab 1: Bentuk Rekursi Homogen Berkoefisien Tetap</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan anatomi relasi rekursi linear homogen berkoefisien tetap berderajat k sebagai landasan sebelum teknik akar karakteristik diperkenalkan pada Bab 2. Pemahaman batas orde, syarat koefisien c_k tak nol, serta pembedaan dari suku paksa non-homogen memastikan seluruh pembahasan Buku 14 tetap berada dalam koridor metode homogen. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024)</a>.</p>

  <details>
  <summary><h3>A. Definisi relasi rekursi linear homogen berderajat k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan definisi formal relasi rekursi linear homogen berkoefisien tetap berderajat k dan mengenali tiap komponen strukturnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kanonik a_n = c_1 a_{n-1} + c_2 a_{n-2} + ... + c_k a_{n-k} untuk n ≥ k.</li>
    <li>Syarat linearitas: setiap suku barisan muncul berpangkat satu tanpa hasil kali antarsuku.</li>
    <li>Syarat homogenitas: tidak terdapat fungsi bebas n di ruas kanan selain kombinasi suku barisan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi a_n menyatakan suku ke-n barisan bilangan real atau kompleks; c_1, ..., c_k adalah konstanta dengan c_k ≠ 0. Derajat k menunjukkan jarak indeks terjauh yang dirujuk suku a_n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah relasi memuat penjumlahan linier suku sebelumnya tanpa konstanta lepas atau fungsi eksplisit n.</p>
  <ul>
    <li>Periksa pangkat setiap suku a_{n-i}; pastikan semuanya berpangkat tepat satu.</li>
    <li>Pastikan koefisien c_i tidak bergantung pada indeks n.</li>
    <li>Verifikasi koefisien terakhir c_k bernilai tak nol agar derajat tidak menyusut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 3a_{n-1} - 2a_{n-2} adalah linear homogen orde dua (c_1 = 3, c_2 = -2). Sebaliknya, a_n = a_{n-1}^2 gagal uji linearitas.</p>
  <ul>
    <li>Latihan: tentukan apakah a_n = 4a_{n-2} + a_{n-3} homogen berorde tiga (ya, c_1 = 0, c_2 = 4, c_3 = 1).</li>
    <li>Uji tandingan: klasifikasikan a_n = 2a_{n-1} + 5 sebagai linear non-homogen orde satu.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan struktur aljabar rekursi homogen berkoefisien tetap; pemecahan suku paksa non-homogen masuk ranah Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan utama bagi seluruh subbab identifikasi koefisien serta penurunan polinomial karakteristik pada Bab 2.</p>

  </details>

  <details>
  <summary><h3>B. Identifikasi koefisien tetap dan suku tertunda pada orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak pasangan koefisien tetap (c_1, c_2) secara akurat dari rekursi orde dua, termasuk ketika suku a_{n-1} absen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan langsung suku a_{n-1} ke c_1 dan a_{n-2} ke c_2.</li>
    <li>Penanganan suku terlewat: a_n = 9a_{n-2} memiliki c_1 = 0 dan c_2 = 9.</li>
    <li>Konsistensi tanda negatif saat koefisien berada di ruas kanan atau ruas kiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bentuk standar a_n = c_1 a_{n-1} + c_2 a_{n-2}, indeks selisih t = 1 berpasangan dengan c_1 dan t = 2 berpasangan dengan c_2 (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang relasi sehingga hanya a_n berkoefisien +1 di ruas kiri, lalu baca pengali a_{n-1} dan a_{n-2} berurutan.</p>
  <ul>
    <li>Isolasi suku indeks terbesar (a_n) dengan koefisien +1 di sisi kiri.</li>
    <li>Sisipkan suku 0·a_{n-1} bila relasi melompat langsung ke a_{n-2}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 2a_n - 6a_{n-1} + 4a_{n-2} = 0 diperoleh a_n = 3a_{n-1} - 2a_{n-2}, sehingga c_1 = 3 dan c_2 = -2. Pada n = 2 dengan a_0 = 1, a_1 = 4: a_2 = 3(4) - 2(1) = 10.</p>
  <ul>
    <li>Latihan: baca (c_1, c_2) dari a_n = -7a_{n-2} (hasil: c_1 = 0, c_2 = -7).</li>
    <li>Latihan: normalisasi 3a_n + 9a_{n-1} = 15a_{n-2} menjadi bentuk standar (c_1 = -3, c_2 = 5).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembacaan koefisien orde dua; tidak membahas cara menyelesaikan polinomial kuadratiknya.</p>

  <h4>Keterkaitan</h4>
  <p>Koefisien (c_1, c_2) hasil ekstraksi langsung dipakai untuk membentuk r^2 - c_1 r - c_2 = 0 pada Bab 2.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan kasus homogen dari suku paksa non-homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan bagian homogen dari suku paksa f(n) sehingga pembaca tahu kapan metode akar karakteristik berlaku langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi a_n = c_1 a_{n-1} + ... + c_k a_{n-k} + f(n).</li>
    <li>Pengenalan bentuk f(n) umum: konstanta, polinomial n, dan eksponensial b^n.</li>
    <li>Peran relasi homogen terkait sebagai kerangka dasar sebelum solusi partikular dicari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suku f(n) disebut bagian non-homogen apabila tidak identik nol; ketika f(n) ≡ 0, relasi disebut homogen murni (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan seluruh suku yang memuat variabel barisan ke satu sisi dan periksa apakah sisa ekspresi di sisi lain identik nol.</p>
  <ul>
    <li>Kelompokkan semua suku a_{n-j} di ruas kiri.</li>
    <li>Tandai ekspresi bebas a_{n-j} di ruas kanan sebagai f(n); jika f(n) ≠ 0, hentikan penerapan metode homogen murni.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Menara Hanoi H_n = 2H_{n-1} + 1, suku +1 adalah f(n) ≠ 0 sehingga bukan homogen. Sebaliknya, F_n = F_{n-1} + F_{n-2} memiliki f(n) = 0.</p>
  <ul>
    <li>Latihan: tandai bagian homogen dari a_n = 4a_{n-1} - 4a_{n-2} + 3^n (homogen: a_n = 4a_{n-1} - 4a_{n-2}; f(n) = 3^n).</li>
    <li>Latihan: tentukan nilai f(n) pada a_n = 5a_{n-1} + n^2 - 2n.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan metode koefisien tak tentu atau pencarian solusi partikular f(n), karena itu cakupan Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan batas domain Buku 14 dan mempersiapkan jembatan menuju teknik non-homogen pada Buku 15.</p>

  </details>

  <details>
  <summary><h3>D. Indeks awal, banyaknya syarat awal, dan ketunggalan barisan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan derajat rekursi k dengan jumlah tepat k kondisi awal yang menjamin satu barisan tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekursi berderajat k memerlukan tepat k nilai awal berurutan.</li>
    <li>Efek kekurangan syarat awal: muncul keluarga solusi berparameter bebas.</li>
    <li>Pergeseran indeks mulai dari n = 0 dibanding n = 1 dalam soal diskrit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat awal berbentuk a_{n_0}, a_{n_0+1}, ..., a_{n_0+k-1} menentukan seluruh suku a_n untuk n ≥ n_0 + k secara rekursif tunggal (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung derajat k dari relasi, lalu cocokkan dengan banyaknya suku awal yang diketahui sebelum menghitung suku lanjutan.</p>
  <ul>
    <li>Tentukan indeks maksimum dan minimum dalam relasi untuk memperoleh k.</li>
    <li>Verifikasi bahwa nilai awal yang diberikan berurutan sebanyak k buah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 2a_{n-1} + 3a_{n-2} (k = 2) dengan a_0 = 1, a_1 = 5 menghasilkan a_2 = 2(5) + 3(1) = 13 dan a_3 = 2(13) + 3(5) = 41 secara tunggal.</p>
  <ul>
    <li>Latihan: jika a_n = 3a_{n-1} - 2a_{n-2} hanya diberi a_0 = 2, tunjukkan dua barisan berbeda yang memenuhi.</li>
    <li>Latihan: berapa banyak syarat awal wajib untuk a_n = a_{n-1} - a_{n-3}? (tiga syarat awal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas kecukupan syarat awal secara struktural; pemecahan sistem linear penentuan konstanta dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa solusi umum orde k selalu memuat k konstanta bebas pada Bab 3 hingga Bab 7.</p>

  </details>

  <details>
  <summary><h3>E. Transformasi notasi pergeseran suku menjadi bentuk kanonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan penulisan relasi berindeks maju (a_{n+2}, a_{n+1}, a_n) menjadi bentuk mundur (a_n, a_{n-1}, a_{n-2}).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi indeks m = n + k atau pengurangan indeks seragam.</li>
    <li>Penyesuaian rentang keberlakuan n ≥ 0 menjadi n ≥ k.</li>
    <li>Menjaga konsistensi koefisien selama pergeseran indeks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi a_{n+k} = c_1 a_{n+k-1} + ... + c_k a_n (n ≥ 0) ekuivalen penuh dengan a_m = c_1 a_{m-1} + ... + c_k a_{m-k} untuk m ≥ k (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap indeks dengan mengurangkan nilai k agar indeks terbesar tepat menjadi n.</p>
  <ul>
    <li>Catat indeks terbesar dalam relasi awal (misalnya n + 2).</li>
    <li>Kurangkan 2 dari setiap indeks sambil memindahkan batas n ≥ 0 menjadi n ≥ 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_{n+2} - 4a_{n+1} + 3a_n = 0 (n ≥ 0) digeser menjadi a_n = 4a_{n-1} - 3a_{n-2} (n ≥ 2). Pada n = 2 dengan a_0 = 2, a_1 = 4: a_2 = 4(4) - 3(2) = 10.</p>
  <ul>
    <li>Latihan: ubah a_{n+3} = 2a_{n+2} + a_{n+1} - 2a_n ke bentuk mundur berindeks terbesar n.</li>
    <li>Latihan: periksa apakah a_3 dari kedua bentuk bernilai sama jika a_0 = 1, a_1 = 0, a_2 = 2 (hasil: 4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pergeseran indeks konstan; tidak membahas perubahan variabel tak linear seperti substitusi logaritma.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kebingungan indeks saat menyamakan relasi dari beragam buku ajar pada Bab 2 dan Bab 12.</p>

  </details>

  <details>
  <summary><h3>F. Uji homogenitas dan linearitas terhadap sekumpulan relasi kandidat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa empat langkah untuk menyaring mana relasi yang sah diselesaikan dengan metode Buku 14.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji derajat satu tiap suku barisan.</li>
    <li>Uji ketiadaan koefisien bergantung n.</li>
    <li>Uji ketiadaan suku bebas f(n) dan tak nolnya c_k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi lolos uji bila berbentuk a_n - Σ_{i=1}^k c_i a_{n-i} = 0 dengan c_i ∈ ℝ konstan dan c_k ≠ 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi empat pertanyaan biner secara berurutan; satu jawaban tidak langsung menggugurkan status homogen berkoefisien tetap.</p>
  <ul>
    <li>Cek linearitas setiap suku a_{n-i}.</li>
    <li>Cek apakah semua c_i konstan.</li>
    <li>Cek f(n) = 0 dan c_k ≠ 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = n·a_{n-1} gagal uji koefisien tetap; a_n = 2a_{n-1} + 3a_{n-2} lolos seluruh uji dengan (c_1, c_2) = (2, 3); a_n = 3a_{n-1} + 2^n gagal uji homogenitas.</p>
  <ul>
    <li>Latihan: saring daftar {a_n = 6a_{n-2}, a_n = a_{n-1}a_{n-2}, a_n = 5a_{n-1} - 6a_{n-3}}.</li>
    <li>Latihan: perbaiki klasifikasi relasi a_n - 4a_{n-1} = 0 sebagai homogen orde satu.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai gerbang kualifikasi relasi sebelum masuk perhitungan akar karakteristik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menyerahkan relasi yang lolos uji ke proses pembentukan persamaan karakteristik di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan paling kerap terjadi ketika pembaca menganggap a_n = 2a_{n-1} + 3 homogen karena tidak melihat variabel n pada suku +3; padahal konstanta 3 tetap merupakan fungsi f(n) = 3 ≠ 0.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Penurunan Persamaan Karakteristik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan relasi rekursi linear homogen menjadi persamaan aljabar polinomial melalui substitusi tebakan pangkat r^n. Diskriminan orde dua serta syarat akar tak nol menjadi saringan utama sebelum konstruksi solusi umum pada Bab 3, Bab 5, dan Bab 6. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021)</a>.</p>

  <details>
  <summary><h3>A. Ansatz pangkat r^n dan pembagian oleh faktor r^(n-k)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan syarat agar barisan geometri a_n = r^n (r ≠ 0) memenuhi rekursi linear homogen orde k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Motivasi geometrik: pertumbuhan proporsional a_n/a_{n-1} = r.</li>
    <li>Substitusi langsung a_{n-j} = r^{n-j} ke relasi asal.</li>
    <li>Penyederhanaan dengan membagi seluruh suku oleh r^{n-k} (sah karena r ≠ 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ansatz a_n = r^n mengubah relasi rekursi orde k menjadi r^n = c_1 r^{n-1} + ... + c_k r^{n-k}, lalu membagi oleh r^{n-k} menghasilkan r^k = c_1 r^{k-1} + ... + c_k (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan r^n ke tiap suku, pindahkan seluruh suku ke ruas kiri, dan faktorkan keluar r^{n-k}.</p>
  <ul>
    <li>Tuliskan r^{n-j} untuk setiap suku a_{n-j} dalam relasi.</li>
    <li>Bagi kedua ruas dengan r^{n-k} dengan catatan eksplisit r ≠ 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = 7a_{n-1} - 10a_{n-2}, substitusi r^n memberi r^n = 7r^{n-1} - 10r^{n-2}. Pembagian oleh r^{n-2} menghasilkan r^2 - 7r + 10 = 0, yang berakar r_1 = 2 dan r_2 = 5.</p>
  <ul>
    <li>Latihan: turunkan persamaan karakteristik dari a_n = 3a_{n-1} + 4a_{n-2} (r^2 - 3r - 4 = 0).</li>
    <li>Latihan: verifikasi bahwa 5^n memenuhi a_n = 7a_{n-1} - 10a_{n-2} dengan substitusi di n = 3 (125 = 7·25 - 10·5 = 175 - 50).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan persamaan karakteristik rekursi diskrit; tidak membahas persamaan karakteristik PDB pada Calculus Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan persamaan polinomial yang akan difaktorkan dan diklasifikasikan pada subbab berikutnya.</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan polinomial karakteristik p(r) = r^k - c_1 r^(k-1) - ... - c_k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis polinomial karakteristik p(r) dalam bentuk monik baku tanpa kesalahan tanda maupun pangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan balik tanda: koefisien +c_j di ruas kanan menjadi -c_j di p(r).</li>
    <li>Derajat polinomial karakteristik selalu sama dengan orde rekursi k.</li>
    <li>Koefisien suku r^{k-j} bernilai nol bila suku a_{n-j} tidak hadir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial karakteristik monik berbentuk p(r) = r^k - c_1 r^{k-1} - c_2 r^{k-2} - ... - c_k, dengan akar-akar disebut akar karakteristik (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap a_{n-j} dalam bentuk a_n - c_1 a_{n-1} - ... - c_k a_{n-k} = 0 dengan r^{k-j}.</p>
  <ul>
    <li>Susun relasi dalam bentuk sama dengan nol di ruas kanan.</li>
    <li>Peta langsung a_n → r^k, a_{n-1} → r^{k-1}, ..., a_{n-k} → 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: relasi a_n = 2a_{n-1} + 5a_{n-2} - 6a_{n-3} dipindah menjadi a_n - 2a_{n-1} - 5a_{n-2} + 6a_{n-3} = 0, memberi p(r) = r^3 - 2r^2 - 5r + 6.</p>
  <ul>
    <li>Latihan: susun p(r) untuk a_n = 4a_{n-1} - 4a_{n-2} (p(r) = r^2 - 4r + 4).</li>
    <li>Latihan: susun p(r) untuk a_n = 8a_{n-3} (p(r) = r^3 - 8).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembentukan simbolik p(r), bukan teknik numerik pencarian akar polinomial berderajat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus jembatan standar yang dipakai ulang pada Bab 7 (rekursi kubik) dan Bab 10 (tabel referensi).</p>

  </details>

  <details>
  <summary><h3>C. Makna syarat akar nol dan keterkaitan dengan koefisien c_k ≠ 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara aljabar mengapa p(0) = -c_k ≠ 0 menjamin tidak ada akar karakteristik bernilai nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi r = 0 ke p(r) selalu menghasilkan -c_k.</li>
    <li>Jika c_k = 0, orde efektif rekursi sebenarnya lebih rendah dari k.</li>
    <li>Barisan trivial a_n = 0 tidak berguna sebagai basis pembangun solusi umum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena p(0) = -c_k dan definisi rekursi orde k mensyaratkan c_k ≠ 0, maka 0 bukan akar dari p(r) = 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p(0) sebagai uji cepat bahwa suku konstan polinomial karakteristik tidak hilang.</p>
  <ul>
    <li>Evaluasi suku terakhir polinomial karakteristik.</li>
    <li>Jika suku konstan nol, faktorkan keluar r dan turunkan derajat rekursi sebenarnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tertulis a_n = 3a_{n-1} + 0·a_{n-2}, p(r) = r^2 - 3r = r(r - 3) memberi akar r = 0. Relasi efektifnya hanyalah orde satu a_n = 3a_{n-1} dengan solusi a_n = A·3^n.</p>
  <ul>
    <li>Latihan: tentukan orde efektif dari a_n = 5a_{n-2} + 0·a_{n-3} (orde dua).</li>
    <li>Latihan: jelaskan mengapa c_2 = -9 pada a_n = 6a_{n-1} - 9a_{n-2} menjamin 0 bukan akar (p(0) = 9 ≠ 0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas barisan yang berhenti menjadi nol setelah indeks tertentu akibat pemilihan kondisi awal khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin operasi pembagian oleh r^{n-k} pada Subbab 2A selalu terdefinisi secara sah.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah memperlakukan r = 0 sebagai basis 0^n; pada indeks n = 0 nilai 0^0 menjadi ambigu sehingga akar nol wajib dihindari dengan menyederhanakan orde relasi.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi jenis akar melalui diskriminan untuk orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan diskriminan Δ = c_1^2 + 4c_2 untuk langsung menentukan cabang metode solusi (Bab 3, Bab 5, atau Bab 6).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Δ &gt; 0: dua akar real berbeda (solusi A r_1^n + B r_2^n).</li>
    <li>Δ = 0: satu akar real kembar ganda r_0 = c_1/2 (solusi (A + Bn)r_0^n).</li>
    <li>Δ &lt; 0: pasangan akar kompleks konjugat (solusi ρ^n(C cos nθ + D sin nθ)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk persamaan r^2 - c_1 r - c_2 = 0, koefisien kuadratnya a = 1, b = -c_1, c = -c_2, sehingga Δ = b^2 - 4ac = c_1^2 + 4c_2 (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δ = c_1^2 + 4c_2 sebelum melakukan pemfaktoran untuk memilih jalur pengerjaan paling tepat.</p>
  <ul>
    <li>Periksa tanda koefisien c_2 dengan cermat (tanda negatif mengurangi Δ).</li>
    <li>Klasifikasikan nilai Δ terhadap 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) a_n = 5a_{n-1} - 6a_{n-2} memberi Δ = 25 + 4(-6) = 1 &gt; 0 (real berbeda). (2) a_n = 6a_{n-1} - 9a_{n-2} memberi Δ = 36 - 36 = 0 (kembar). (3) a_n = 2a_{n-1} - 2a_{n-2} memberi Δ = 4 - 8 = -4 &lt; 0 (kompleks).</p>
  <ul>
    <li>Latihan: klasifikasikan Δ untuk a_n = 4a_{n-1} - 5a_{n-2} (Δ = -4 &lt; 0, kompleks).</li>
    <li>Latihan: tentukan nilai m agar a_n = 8a_{n-1} + m·a_{n-2} memiliki akar kembar (m = -16).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Uji diskriminan sederhana berlaku khusus untuk orde dua; orde tiga ke atas memakai pemfaktoran rasional atau uji turunan p'(r).</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai peta cabang menuju Bab 3 (Δ &gt; 0), Bab 5 (Δ = 0), dan Bab 6 (Δ &lt; 0).</p>

  </details>

  <details>
  <summary><h3>E. Pemfaktoran dan pemeriksaan balik akar ke relasi asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap akar yang diperoleh benar-benar memenuhi polinomial p(r) = 0 sekaligus relasi rekursi awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi pemfaktoran cepat bulat, rumus kuadratik, dan melengkapi kuadrat.</li>
    <li>Uji jumlah dan hasil kali akar Vieta: r_1 + r_2 = c_1 dan r_1 r_2 = -c_2.</li>
    <li>Substitusi balik akar ke a_n = c_1 a_{n-1} + c_2 a_{n-2} untuk satu nilai n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi Vieta menyatakan jumlah akar kuadratik monik r^2 - c_1 r - c_2 = 0 sama dengan c_1 dan hasil kalinya sama dengan -c_2 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh calon akar, verifikasi dengan Vieta dan hitung satu contoh substitusi pada relasi awal.</p>
  <ul>
    <li>Cek r_1 + r_2 == c_1 dan r_1 · r_2 == -c_2.</li>
    <li>Pilih n = 2 dan cek apakah r_i^2 == c_1 r_i + c_2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = a_{n-1} + 6a_{n-2}, p(r) = r^2 - r - 6 = (r - 3)(r + 2) = 0 sehingga r_1 = 3, r_2 = -2. Cek Vieta: 3 + (-2) = 1 = c_1 dan 3(-2) = -6 = -c_2. Cek n = 2: (-2)^2 = 4 dan 1(-2) + 6(1) = 4.</p>
  <ul>
    <li>Latihan: faktorkan r^2 - 8r + 15 = 0 dan verifikasi lewat Vieta (r = 3, 5).</li>
    <li>Latihan: cari akar r^2 - 2r - 1 = 0 dengan rumus kuadratik (r = 1 ± √2) dan cek r_1 + r_2 = 2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode aproksimasi numerik Newton-Raphson untuk akar irasional derajat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan akurasi akar sebelum disusun menjadi kombinasi linear solusi umum di Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Solusi Umum untuk Akar Real Berbeda</h2></summary>

<p><strong>Catatan:</strong> Ketika persamaan karakteristik memiliki akar-akar real yang saling berbeda, kombinasi linear dari barisan pangkatnya membentuk seluruh himpunan solusi rekursi. Bab ini menyajikan bukti dasar, contoh bernilai positif maupun negatif, hingga perluasan berderajat k. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>.</p>

  <details>
  <summary><h3>A. Dua solusi dasar r_1^n dan r_2^n serta kebebasan linearnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa r_1^n dan r_2^n bebas linear ketika r_1 ≠ r_2 sehingga mampu merentang seluruh solusi orde dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kebebasan linear dua barisan: A r_1^n + B r_2^n = 0 untuk semua n memaksa A = B = 0.</li>
    <li>Evaluasi pada n = 0 dan n = 1 menghasilkan determinan 1·r_2 - 1·r_1 = r_2 - r_1 ≠ 0.</li>
    <li>Implikasi: tidak mungkin r_2^n merupakan kelipatan skalar konstan dari r_1^n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Determinan sistem awal untuk dua solusi dasar bernilai Δ_V = r_2 - r_1, yang tak nol tepat saat r_1 ≠ r_2 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n = 0 dan n = 1 ke A r_1^n + B r_2^n = 0 lalu buktikan hanya solusi trivial A = B = 0 yang berlaku.</p>
  <ul>
    <li>Susun sistem A + B = 0 dan A r_1 + B r_2 = 0.</li>
    <li>Tunjukkan B(r_2 - r_1) = 0 memaksa B = 0 lalu A = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk r_1 = 2 dan r_2 = 5, determinan Δ_V = 5 - 2 = 3 ≠ 0. Andai A·2^n + B·5^n = 0, maka dari A + B = 0 dan 2A + 5B = 0 diperoleh 3B = 0 sehingga A = B = 0.</p>
  <ul>
    <li>Latihan: buktikan kebebasan linear barisan 3^n dan (-1)^n.</li>
    <li>Latihan: jelaskan mengapa saat r_1 = r_2 = 4, pasangan (4^n, 4^n) gagal bebas linear (determinan = 0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua akar real berbeda; kasus determinan nol karena akar kembar ditangani khusus di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi teoretis bagi teorema solusi umum pada Subbab 3B dan determinan Vandermonde pada Subbab 3E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang kerap muncul adalah mengira setiap dua solusi tak nol otomatis bebas linear, padahal 2·3^n dan 5·3^n saling bergantung secara linear.</p>

  </details>

  <details>
  <summary><h3>B. Teorema solusi umum a_n = A r_1^n + B r_2^n pada orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan memverifikasi Teorema 1 (Rosen Bagian 8.2) bahwa setiap solusi homogen orde dua berakar berbeda berbentuk A r_1^n + B r_2^n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian arah cukup: kombinasi linear A r_1^n + B r_2^n selalu memenuhi rekursi.</li>
    <li>Pembuktian arah perlu: untuk sembarang (a_0, a_1), terdapat (A, B) tunggal.</li>
    <li>Sifat ketunggalan via induksi kuat setelah A dan B ditetapkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika r^2 - c_1 r - c_2 = 0 memiliki dua akar real berbeda r_1, r_2, maka barisan {a_n} adalah solusi jika dan hanya jika a_n = A r_1^n + B r_2^n untuk suatu konstanta tunggal A, B ∈ ℝ (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis langsung bentuk umum dengan dua parameter bebas A dan B tanpa menghitung nilainya terlebih dahulu bila kondisi awal belum tersedia.</p>
  <ul>
    <li>Tentukan akar r_1 dan r_2 yang berbeda.</li>
    <li>Rakit a_n = A r_1^n + B r_2^n dan simpan konstanta untuk tahap kondisi awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rekursi a_n = 4a_{n-1} - 3a_{n-2} memiliki akar r_1 = 1 dan r_2 = 3, sehingga solusi umumnya a_n = A(1)^n + B(3)^n = A + B·3^n.</p>
  <ul>
    <li>Latihan: tuliskan solusi umum a_n = 6a_{n-1} - 8a_{n-2} (a_n = A·2^n + B·4^n).</li>
    <li>Latihan: buktikan dengan substitusi langsung bahwa A + B·3^n memenuhi a_n = 4a_{n-1} - 3a_{n-2}.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan penetapan angka konstanta A dan B dari syarat awal; proses tersebut dibahas rinci di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus template inti untuk soal orde dua berakar real berbeda sepanjang sisa Buku 14.</p>

  </details>

  <details>
  <summary><h3>C. Contoh lengkap a_n = 5a_{n-1} - 6a_{n-2} dengan akar 2 dan 3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan satu contoh ujung ke ujung dari relasi, pemfaktoran, solusi umum, hingga verifikasi suku awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik r^2 - 5r + 6 = (r - 2)(r - 3) = 0.</li>
    <li>Pemisahan jelas antara tahap solusi umum dan tahap solusi khusus.</li>
    <li>Pengecekan hasil pada n = 0, 1, 2, 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk syarat awal a_0 = 2 dan a_1 = 5, sistem A + B = 2 dan 2A + 3B = 5 menghasilkan A = 1 dan B = 1, sehingga a_n = 2^n + 3^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan baku: bentuk p(r), cari akar, tulis solusi umum, pasang syarat awal, lalu uji suku a_2 dan a_3.</p>
  <ul>
    <li>Faktorkan r^2 - 5r + 6 = 0 menjadi (r - 2)(r - 3) = 0.</li>
    <li>Selesaikan sistem linear A + B = 2 dan 2A + 3B = 5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi: dari a_n = 2^n + 3^n diperoleh a_0 = 1 + 1 = 2, a_1 = 2 + 3 = 5, a_2 = 4 + 9 = 13 (rekursi: 5·5 - 6·2 = 13), dan a_3 = 8 + 27 = 35 (rekursi: 5·13 - 6·5 = 35).</p>
  <ul>
    <li>Latihan: selesaikan relasi yang sama dengan syarat awal baru a_0 = 1, a_1 = 0 (hasil: a_n = 3·2^n - 2·3^n).</li>
    <li>Latihan: hitung a_4 dari kedua versi dan cek dengan rekursi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada akar bulat positif sederhana sebagai prototipe kerja sebelum masuk akar negatif dan pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi contoh pembanding konkret untuk teknik sistem persamaan linear Bab 4.</p>

  </details>

  <details>
  <summary><h3>D. Contoh dengan akar negatif dan pola selang-seling tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani akar real negatif secara cermat, terutama penulisan tanda kurung pada (-r)^n agar tidak salah hitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan kritis antara (-2)^n dan -2^n pada indeks genap.</li>
    <li>Efek akar negatif dominan: barisan berosilasi tanda sambil membesar.</li>
    <li>Penulisan baku selalu membungkus bilangan negatif dalam tanda kurung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika r_2 &lt; 0, maka r_2^n = (-1)^n |r_2|^n menghasilkan tanda positif untuk n genap dan negatif untuk n ganjil. Rujukan: Graham, Knuth, &amp; Patashnik (1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan tanda kurung pada basis negatif di seluruh baris substitusi hingga evaluasi numerik akhir.</p>
  <ul>
    <li>Tulis (-|r|)^n alih-alih -|r|^n.</li>
    <li>Uji nilai pada n genap dan n ganjil secara terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = a_{n-1} + 6a_{n-2} dengan a_0 = 2, a_1 = -1 memiliki akar r_1 = 3 dan r_2 = -2. Dari A + B = 2 dan 3A - 2B = -1, tambahkan 2(A + B) = 4 ke persamaan kedua sehingga diperoleh 5A = 3, yaitu A = 3/5 dan B = 7/5. Uji n = 2: a_2 = (3/5)(9) + (7/5)(4) = 55/5 = 11; rekursi: -1 + 6(2) = 11.</p>
  <ul>
    <li>Latihan: selesaikan a_n = -a_{n-1} + 2a_{n-2} dengan a_0 = 1, a_1 = 1 (akar 1 dan -2; hasil a_n = (1)^n = 1 karena B = 0).</li>
    <li>Latihan: evaluasi (-2)^3 dibanding -2^3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akar kompleks (bilangan imajiner), karena dibahas terpisah pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi akar negatif yang kerap muncul pada rekursi derajat tiga di Bab 7. Sumber: Graham, Knuth, &amp; Patashnik (1994).</p>

  </details>

  <details>
  <summary><h3>E. Generalisasi ke k akar real berbeda dengan determinan Vandermonde</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas teorema orde dua ke relasi homogen berderajat k yang mempunyai k akar real berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum a_n = C_1 r_1^n + C_2 r_2^n + ... + C_k r_k^n.</li>
    <li>Matriks koefisien syarat awal berbentuk matriks Vandermonde k × k.</li>
    <li>Sifat det(V) = ∏_{1 ≤ i &lt; j ≤ k} (r_j - r_i) ≠ 0 menjamin ketunggalan konstanta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k akar real berbeda r_1, ..., r_k, solusi umum rekursi orde k memiliki tepat k konstanta bebas dan matriks syarat awal Vandermonde selalu invertibel (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi seluruh k akar berbeda, lalu susun kombinasi linear dari masing-masing pangkat r_j^n.</p>
  <ul>
    <li>Pastikan tidak ada akar yang berulang dalam daftar r_1, ..., r_k.</li>
    <li>Tulis bentuk umum dengan k konstanta C_1, ..., C_k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk akar r_1 = 1, r_2 = 2, r_3 = 4, determinan Vandermonde-nya (2-1)(4-1)(4-2) = 1·3·2 = 6 ≠ 0, sehingga a_n = C_1 + C_2·2^n + C_3·4^n berlaku tunggal untuk setiap (a_0, a_1, a_2).</p>
  <ul>
    <li>Latihan: hitung determinan Vandermonde untuk akar {-1, 2, 3} (hasil: (3)(4)(1) = 12).</li>
    <li>Latihan: tuliskan solusi umum orde empat dengan akar {-2, -1, 1, 3}.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan keberadaan solusi untuk akar berbeda; solusi praktis sistem 3×3 dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori orde dua ke struktur aljabar linear umum yang dibahas dalam Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Penentuan Konstanta dari Kondisi Awal</h2></summary>

<p><strong>Catatan:</strong> Solusi umum baru menjadi rumus tertutup yang spesifik setelah seluruh konstanta bebas ditetapkan dari kondisi awal. Bab ini melatih penyusunan sistem persamaan linear dari indeks awal standar maupun tergeser, penanganan pecahan, dan protokol verifikasi dua arah. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024)</a>.</p>

  <details>
  <summary><h3>A. Penyusunan sistem persamaan linear dari a_0, a_1 hingga a_{k-1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan syarat awal menjadi sistem persamaan linear k × k bagi konstanta tak diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi n = 0 selalu menghasilkan persamaan termudah karena r_j^0 = 1.</li>
    <li>Substitusi n = 1 memunculkan koefisien r_j secara langsung.</li>
    <li>Pola matriks untuk orde k ≥ 3 sebagai perluasan alamiah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan syarat awal a_0, a_1, sistem dua konstanta dari a_n = A r_1^n + B r_2^n selalu berbentuk A + B = a_0 dan A r_1 + B r_2 = a_1 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan tiap nilai indeks awal ke ruas kanan solusi umum, lalu samakan dengan nilai suku yang diberikan.</p>
  <ul>
    <li>Tuliskan satu persamaan untuk setiap kondisi awal.</li>
    <li>Rapikan urutan variabel (A dulu, lalu B) sebelum memulai eliminasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari a_n = A·3^n + B·(-1)^n dengan a_0 = 4, a_1 = 0 diperoleh A + B = 4 dan 3A - B = 0. Penjumlahan kedua persamaan memberi 4A = 4 sehingga A = 1, B = 3.</p>
  <ul>
    <li>Latihan: susun sistem linear untuk a_n = A·2^n + B·7^n dengan a_0 = 3, a_1 = 11.</li>
    <li>Latihan: verifikasi a_n = 3^n + 3(-1)^n di n = 2 (hasil: 9 + 3 = 12).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyusunan sistem linear dari akar real berbeda; kasus akar kembar menggunakan sistem serupa dengan faktor n pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tahap input wajib bagi eliminasi dan substitusi pada Subbab 4B.</p>

  </details>

  <details>
  <summary><h3>B. Metode eliminasi dan substitusi pada sistem dua konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem 2 × 2 secara efisien dengan meminimalkan risiko galat tanda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi variabel lewat pengurangan r_1·(persamaan 1) dari (persamaan 2).</li>
    <li>Rumus tertutup cepat: B = (a_1 - r_1 a_0) / (r_2 - r_1) dan A = a_0 - B.</li>
    <li>Pemeriksaan silang nilai (A, B) ke kedua persamaan awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengeliminasi A dari A + B = a_0 dan A r_1 + B r_2 = a_1 menghasilkan B(r_2 - r_1) = a_1 - r_1 a_0 (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih variabel dengan koefisien terkecil untuk dieliminasi terlebih dahulu, lalu substitusi balik ke persamaan n = 0.</p>
  <ul>
    <li>Kalikan persamaan pertama dengan r_1.</li>
    <li>Kurangkan dari persamaan kedua untuk memperoleh B, kemudian hitung A = a_0 - B.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan A + B = 5 dan 2A + 5B = 16. Kalikan persamaan pertama dengan 2: 2A + 2B = 10. Selisih memberi 3B = 6 → B = 2, sehingga A = 5 - 2 = 3. Cek: 2(3) + 5(2) = 16.</p>
  <ul>
    <li>Latihan: selesaikan A + B = -1 dan -3A + 2B = 8 (hasil: A = -2, B = 1).</li>
    <li>Latihan: gunakan rumus cepat untuk mengecek kembali kedua jawaban.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada sistem dua persamaan dua variabel; sistem tiga variabel ditangani di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketepatan perhitungan konstanta pada seluruh latihan Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Galat paling sering terjadi ketika mengurangi persamaan negatif tanpa tanda kurung, misalnya menulis 2B - (-3B) = -B alih-alih 5B.</p>

  </details>

  <details>
  <summary><h3>C. Kasus kondisi awal bukan di n = 0 (indeks mulai n = 1 atau n = 2)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan penyusunan sistem konstanta saat soal dimulai dari a_1 dan a_2 alih-alih a_0 dan a_1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa koefisien pada n = 1 menjadi r_1, r_2 bukan 1, 1.</li>
    <li>Opsi alternatif: geser indeks b_m = a_{m+1} atau langsung substitusi n = 1, 2.</li>
    <li>Peringatan agar tidak memaksakan nilai a_0 yang tidak diberikan soal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kondisi awal diberikan di n = 1 dan n = 2, sistem berbentuk A r_1 + B r_2 = a_1 dan A r_1^2 + B r_2^2 = a_2 dengan determinan r_1 r_2 (r_2 - r_1) ≠ 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan langsung indeks yang diketahui ke solusi umum, lalu faktorkan r_i bila memudahkan pembagian.</p>
  <ul>
    <li>Catat indeks awal aktual dari soal.</li>
    <li>Periksa apakah sistem dapat disederhanakan dengan membagi faktor persekutuan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = A·2^n + B·3^n dengan a_1 = 5 dan a_2 = 13 memberi 2A + 3B = 5 dan 4A + 9B = 13. Kalikan persamaan pertama dengan 2: 4A + 6B = 10; selisih memberi 3B = 3 → B = 1, A = 1.</p>
  <ul>
    <li>Latihan: tentukan A, B untuk a_n = A·2^n + B·4^n jika a_2 = 20, a_3 = 56 (hasil: A = 3, B = 1).</li>
    <li>Latihan: cari nilai mundur a_0 dari rumus yang diperoleh (a_0 = 4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat batas non-berurutan seperti a_0 dan a_2 pada tahap dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk soal kombinatorik yang secara alami baru terdefinisi mulai n = 1 atau n = 2.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan solusi pecahan dan penyederhanaan koefisien rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertahankan presisi eksak pecahan biasa ketika konstanta A dan B tidak bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari pembulatan desimal sebelum tahap akhir.</li>
    <li>Menyamakan penyebut bersama untuk menyederhanakan ekspresi a_n.</li>
    <li>Memeriksa apakah pecahan tetap menghasilkan bilangan bulat untuk setiap n ≥ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta rasional A = p/q dan B = s/q sering muncul ketika r_2 - r_1 tidak membagi habis a_1 - r_1 a_0 (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan A dan B dalam bentuk pecahan paling sederhana, lalu tulis kembali faktor persekutuan 1/q di luar tanda kurung bila rapi.</p>
  <ul>
    <li>Sederhanakan FPB pembilang dan penyebut masing-masing konstanta.</li>
    <li>Substitusikan ke n = 0, 1, 2 untuk memastikan pembilang habis dibagi penyebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 4a_{n-1} - 3a_{n-2} (akar 1, 3) dengan a_0 = 1, a_1 = 2 memberi A + B = 1 dan A + 3B = 2, sehingga 2B = 1 → B = 1/2, A = 1/2. Rumus: a_n = (1 + 3^n)/2. Cek n = 3: (1 + 27)/2 = 14 (bulat).</p>
  <ul>
    <li>Latihan: selesaikan a_n = 3a_{n-1} - 2a_{n-2} dengan a_0 = 0, a_1 = 1 (a_n = 2^n - 1; bulat).</li>
    <li>Latihan: selesaikan a_n = 5a_{n-1} - 4a_{n-2} dengan a_0 = 1, a_1 = 2 (a_n = (2 + 4^n)/3; cek n = 2: 6).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada koefisien rasional; koefisien irasional √5 dibahas khusus pada Bab 8 (Fibonacci).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketelitian aritmatika pecahan yang kelak dominan pada rumus Binet dan kasus kubik.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi dua arah: syarat awal dan substitusi rekursi suku ketiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun protokol uji balik wajib untuk memastikan rumus tertutup bebas dari galat hitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji arah maju: evaluasi rumus di n = 0 dan n = 1.</li>
    <li>Uji suku lanjutan: cocokkan a_2 dan a_3 antara rumus tertutup dan iterasi rekursi.</li>
    <li>Alasan mengapa cek a_0 dan a_1 saja belum cukup menangkap salah akar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus tertutup yang benar harus lolos identik pada seluruh syarat awal sekaligus minimal dua suku lanjutan a_k, a_{k+1} (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung a_2 lewat dua jalur berbeda (iterasi relasi dan evaluasi bentuk tertutup) lalu bandingkan nilainya.</p>
  <ul>
    <li>Bandingkan a_0, a_1 rumus dengan soal.</li>
    <li>Hitung a_2 secara rekursif dan secara tertutup; pastikan selisihnya nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: andai seseorang keliru mendapat a_n = 1 + 2^n untuk rekursi a_n = 5a_{n-1} - 6a_{n-2} (a_0 = 2, a_1 = 3). Pada n = 0,1 nilai cocok (2 dan 3), tetapi di n = 2 rumus memberi 5 sedangkan rekursi memberi 5(3) - 6(2) = 3; kesalahan langsung tertangkap!</p>
  <ul>
    <li>Latihan: temukan galat pada kandidat a_n = 2·3^n - 1 untuk a_n = 5a_{n-1} - 6a_{n-2} dengan a_0 = 1, a_1 = 5 (salah di n = 2).</li>
    <li>Latihan: perbaiki solusi sebenarnya (a_n = 3^n + 0·2^n? cek: a_0=1, a_1=5 → A= -2, B=3 → 3·3^n - 2·2^n).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi komputasi terbatas pada beberapa suku awal; bukti penuh untuk semua n menggunakan induksi pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan kendali mutu wajib di akhir setiap latihan Bab 12 sampai Bab 18.</p>

  </details>

  <details>
  <summary><h3>F. Diagnosa sistem inkonsisten atau konstanta nol akibat syarat awal khusus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kasus wajar ketika salah satu konstanta bernilai nol (misalnya A = 0) dibanding sistem yang benar-benar gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta A = 0 berarti barisan sudah berupa geometri murni B r_2^n.</li>
    <li>Semua konstanta nol (A = B = 0) terjadi tepat saat seluruh syarat awal bernilai nol.</li>
    <li>Sistem inkonsisten mustahil terjadi pada akar berbeda bila syarat awal berurutan valid.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila a_1 = r_2 a_0, maka sistem A + B = a_0 dan A r_1 + B r_2 = r_2 a_0 selalu menghasilkan A = 0 dan B = a_0 (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio a_1/a_0; jika sudah sama dengan salah satu akar karakteristik, prediksi bahwa konstanta akar lain bernilai nol.</p>
  <ul>
    <li>Hitung a_1 / a_0 saat a_0 ≠ 0.</li>
    <li>Jika rasio cocok dengan r_1, maka solusi langsung a_n = a_0 r_1^n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 5a_{n-1} - 6a_{n-2} (akar 2, 3) dengan a_0 = 4, a_1 = 12 memiliki a_1/a_0 = 3 = r_2, sehingga A = 0, B = 4 dan a_n = 4·3^n. Cek n = 2: 4·9 = 36 = 5(12) - 6(4).</p>
  <ul>
    <li>Latihan: tanpa eliminasi panjang, tentukan a_n untuk a_n = 7a_{n-1} - 12a_{n-2} dengan a_0 = 2, a_1 = 8 (a_n = 2·4^n).</li>
    <li>Latihan: sebutkan solusi bila a_0 = 0 dan a_1 = 0 (a_n = 0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada diagnosa kasus khusus sistem linear homogen orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis perilaku jangka panjang saat konstanta akar dominan bernilai nol (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan panik atau menganggap hitungan salah bila A = 0; cek ulang a_1 dan a_0 untuk memastikan barisan memang murni mengikuti satu akar saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Akar Karakteristik Kembar (Multiplisitas Tinggi)</h2></summary>

<p><strong>Catatan:</strong> Saat diskriminan bernilai nol, pangkat r_0^n hanya menyediakan satu solusi dasar sehingga kita kekurangan satu komponen bebas linear. Bab ini membuktikan peran faktor pengali n (dan n^j untuk multiplisitas t) serta menyusun solusi umum orde dua dan lebih tinggi. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021)</a>.</p>

  <details>
  <summary><h3>A. Bukti mengapa n·r_0^n memenuhi rekursi berakar kembar ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar langsung bahwa a_n = n r_0^n merupakan solusi sah ketika r_0 adalah akar kembar persamaan karakteristik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan Vieta akar kembar: c_1 = 2r_0 dan c_2 = -r_0^2.</li>
    <li>Substitusi n r_0^n ke ruas kanan menghasilkan (2n - 2 - (n - 2))r_0^n = n r_0^n.</li>
    <li>Kebebasan linear r_0^n dan n r_0^n dari determinan sistem awal = r_0 ≠ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p(r) = (r - r_0)^2 = r^2 - 2r_0 r + r_0^2, maka c_1 = 2r_0 dan c_2 = -r_0^2; substitusi b_n = n r_0^n memberi c_1 b_{n-1} + c_2 b_{n-2} = 2r_0(n-1)r_0^{n-1} - r_0^2(n-2)r_0^{n-2} = [2(n-1) - (n-2)]r_0^n = n r_0^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan b_n = n r_0^n ke kedua ruas relasi menggunakan fakta c_1 = 2r_0 dan c_2 = -r_0^2, lalu sederhanakan koefisien pangkat n.</p>
  <ul>
    <li>Ganti c_1 dengan 2r_0 dan c_2 dengan -r_0^2.</li>
    <li>Sederhanakan 2(n-1) - (n-2) menjadi tepat n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 6a_{n-1} - 9a_{n-2} (r_0 = 3), uji b_n = n·3^n di n = 2: ruas kiri 2·9 = 18; ruas kanan 6(1·3) - 9(0·1) = 18. Di n = 3: kiri 3·27 = 81; kanan 6(18) - 9(3) = 108 - 27 = 81.</p>
  <ul>
    <li>Latihan: buktikan kebebasan linear r_0^n dan n r_0^n memakai n = 0 dan n = 1 (determinan = r_0 ≠ 0).</li>
    <li>Latihan: verifikasi n·(-2)^n memenuhi a_n = -4a_{n-1} - 4a_{n-2} pada n = 2 dan n = 3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian dikhususkan untuk akar kembar ganda orde dua; multiplisitas umum t diuraikan di Subbab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi justifikasi ketat atas rumus solusi umum pada Subbab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan klasik adalah mencoba menulis a_n = A r_0^n + B r_0^n yang sebenarnya runtuh menjadi satu konstanta (A+B)r_0^n sehingga tidak mampu memenuhi dua kondisi awal sembarang.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk solusi umum a_n = (A + Bn)r_0^n untuk orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk solusi umum akar kembar ganda dan menyusun sistem linear konstanta (A, B) secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku faktorisasi: a_n = (A + Bn)r_0^n.</li>
    <li>Evaluasi di n = 0 langsung mengisolasi A = a_0.</li>
    <li>Evaluasi di n = 1 memberi B = a_1/r_0 - a_0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan Teorema 2 (Rosen Bagian 8.2), bila r^2 - c_1 r - c_2 = 0 memiliki akar kembar r_0 = c_1/2, solusi umumnya ialah a_n = (A + Bn)r_0^n untuk konstanta tunggal A, B (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan a_0 ke n = 0 untuk langsung mendapat A, lalu substitusi a_1 ke n = 1 untuk memecahkan B.</p>
  <ul>
    <li>Tulis A = a_0.</li>
    <li>Hitung B = (a_1 / r_0) - A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika r_0 = 2 dengan a_0 = 3 dan a_1 = 10, maka A = 3 dan (3 + B)·2 = 10 → 3 + B = 5 → B = 2. Solusi: a_n = (3 + 2n)2^n. Cek n = 2: (3 + 4)·4 = 28.</p>
  <ul>
    <li>Latihan: cari (A, B) untuk r_0 = 5 jika a_0 = 1, a_1 = 0 (A = 1, B = -1; a_n = (1 - n)5^n).</li>
    <li>Latihan: cari (A, B) untuk r_0 = -3 jika a_0 = 2, a_1 = 3 (A = 2, B = -3).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bentuk solusi dan sistem konstanta akar kembar orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk menyelesaikan contoh lengkap Subbab 5C.</p>

  </details>

  <details>
  <summary><h3>C. Contoh lengkap a_n = 6a_{n-1} - 9a_{n-2} dengan syarat awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal akar kembar secara tuntas mulai dari diskriminan hingga uji balik suku ke-3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji diskriminan Δ = 6^2 + 4(-9) = 0.</li>
    <li>Pemfaktoran kuadrat sempurna (r - 3)^2 = 0.</li>
    <li>Penentuan konstanta dan tabel verifikasi n = 0..3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan a_0 = 1 dan a_1 = 6, bentuk a_n = (A + Bn)3^n memberi A = 1 dan 3(1 + B) = 6 → B = 1, menghasilkan a_n = (1 + n)3^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai langkah: hitung Δ, tulis akar kembar r_0, bentuk (A + Bn)r_0^n, selesaikan konstanta, lalu uji suku lanjutan.</p>
  <ul>
    <li>Verifikasi Δ = 0 sebelum memfaktorkan.</li>
    <li>Cek hasil di n = 2 dan n = 3 menggunakan relasi rekursi asal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi a_n = (1 + n)3^n: n = 0 → 1; n = 1 → 6; n = 2 → 3·9 = 27 (rekursi: 6·6 - 9·1 = 27); n = 3 → 4·27 = 108 (rekursi: 6·27 - 9·6 = 162 - 54 = 108).</p>
  <ul>
    <li>Latihan: selesaikan relasi yang sama untuk a_0 = 2, a_1 = 3 (a_n = (2 - n)3^n).</li>
    <li>Latihan: hitung a_4 dari rumus dan cocokkan dengan rekursi (hasil: -162).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh dibatasi pada satu akar bulat positif; variasi akar negatif dan kubik dilatih pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi seluruh latihan terstruktur akar kembar di Bab 13.</p>

  </details>

  <details>
  <summary><h3>D. Akar kembar berderajat t: basis r_0^n, n r_0^n, ..., n^(t-1) r_0^n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas aturan pengali pangkat n ke sembarang multiplisitas t untuk rekursi berderajat tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kenaikan multiplisitas menambah satu basis berpangkat n lebih tinggi.</li>
    <li>Bentuk faktor polinomial berderajat t - 1: (A_0 + A_1 n + ... + A_{t-1} n^{t-1})r_0^n.</li>
    <li>Penggabungan dengan akar berbeda lain menggunakan prinsip superposisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema 4 (Rosen Bagian 8.2): bila r_0 ber-multiplisitas t dalam polinomial karakteristik p(r), maka konstribusinya pada solusi umum ialah (α_{t-1} n^{t-1} + ... + α_1 n + α_0)r_0^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung multiplisitas t tiap akar berbeda, lalu susun polinomial derajat t - 1 sebagai pengali r_0^n.</p>
  <ul>
    <li>Faktorkan p(r) secara lengkap menjadi bentuk ∏ (r - r_i)^{t_i}.</li>
    <li>Pastikan total konstanta bebas tepat sama dengan ∑ t_i = k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p(r) = (r - 2)^3 = r^3 - 6r^2 + 12r - 8, akar r_0 = 2 bermultiplisitas 3 sehingga a_n = (A + Bn + Cn^2)2^n. Dengan a_0 = 1, a_1 = 2, a_2 = 8 diperoleh A = 1, A+B+C = 1, A+2B+4C = 2 → B = -1/2, C = 1/2.</p>
  <ul>
    <li>Latihan: tuliskan bentuk solusi umum dari p(r) = (r - 3)^2 (r + 1) (a_n = (A + Bn)3^n + C(-1)^n).</li>
    <li>Latihan: hitung jumlah konstanta bebas untuk p(r) = (r - 1)^3 (r - 4)^2 (5 konstanta).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penulisan basis solusi umum; sistem linear 3×3 dibahas teknis pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel klasifikasi akar komprehensif pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan suku n^t r_0^n; pangkat tertinggi pengali n selalu tepat t - 1 (untuk rangkap tiga berhenti di n^2, bukan n^3).</p>

  </details>

  <details>
  <summary><h3>E. Pola pertumbuhan hibrida polinomial-eksponensial pada akar rangkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju pertumbuhan n r_0^n terhadap r_0^n dan r_1^n untuk nilai n besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor linier n membuat solusi tumbuh lebih cepat daripada r_0^n murni.</li>
    <li>Namun untuk r_1 &gt; r_0, suku eksponensial r_1^n tetap mengalahkan n r_0^n saat n cukup besar.</li>
    <li>Bila |r_0| &lt; 1, faktor peluruhan r_0^n tetap menang atas polinomial n sehingga limit → 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap r_1 &gt; r_0 &gt; 0 dan derajat p ≥ 0, berlaku lim_{n→∞} (n^p r_0^n) / r_1^n = 0 (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai numerik pada n = 1, 5, 10 untuk melihat pergeseran dominasi antara faktor polinomial dan eksponensial.</p>
  <ul>
    <li>Hitung rasio n·r_0^n terhadap r_0^n (tumbuh linier n).</li>
    <li>Bandingkan n·r_0^n terhadap (r_0 + ε)^n untuk ε kecil positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk r_0 = 2, pada n = 10 nilai 2^10 = 1.024 sedangkan 10·2^10 = 10.240 (10 kali lebih besar). Dibanding 3^10 = 59.049, akar lebih besar 3^n sudah melampaui keduanya.</p>
  <ul>
    <li>Latihan: tentukan nilai n pertama saat 3^n &gt; n·2^n (n = 1: 3 &gt; 2; n = 2: 9 &gt; 8; n = 3: 27 &gt; 24; berlaku untuk semua n ≥ 1).</li>
    <li>Latihan: evaluasi lim_{n→∞} n·(1/2)^n (hasil: 0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan perbandingan intuitif pertumbuhan; notasi asimtotik Big-Theta formal dirangkum di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual menuju analisis akar dominan pada Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Akar Karakteristik Kompleks Konjugat</h2></summary>

<p><strong>Catatan:</strong> Diskriminan negatif menghasilkan pasangan akar kompleks konjugat α ± iβ yang tampak tidak real, padahal barisan asalnya sepenuhnya bilangan real. Bab ini mengonversi bentuk kompleks ke bentuk trigonometri real ρ^n(C cos nθ + D sin nθ) serta menafsirkan periode osilasi dan amplitudonya. Rujukan utama bab: <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021)</a>.</p>

  <details>
  <summary><h3>A. Akar pasangan kompleks r = α ± iβ dan bentuk polar ρ e^(±iθ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah akar kompleks kartesius hasil rumus kuadratik ke bentuk polar (modulus ρ dan argumen θ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan konjugat muncul serentak karena koefisien rekursi bernilai real.</li>
    <li>Modulus ρ = √(α^2 + β^2) dan sudut θ = atan2(β, α) dalam radian.</li>
    <li>Bentuk polar r = ρ e^{±iθ} memudahkan pemangkatan r^n = ρ^n e^{±inθ}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r = α + iβ dengan β &gt; 0, modulus adalah ρ = √(α^2 + β^2) &gt; 0 dan sudut θ ∈ (0, π) memenuhi cos θ = α/ρ serta sin θ = β/ρ (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ρ dan tentukan kuadran (α, β) terlebih dahulu sebelum membaca sudut istimewa θ.</p>
  <ul>
    <li>Pastikan tanda α menentukan apakah θ berada di kuadran I atau kuadran II.</li>
    <li>Gunakan nilai sudut dalam satuan radian (π/2, π/3, π/4, dst.).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 1 ± i memiliki α = 1, β = 1 → ρ = √(1 + 1) = √2, cos θ = 1/√2, sin θ = 1/√2 → θ = π/4 radian. Jadi r = √2 · e^{±iπ/4}.</p>
  <ul>
    <li>Latihan: ubah r = ±i ke bentuk polar (ρ = 1, θ = π/2).</li>
    <li>Latihan: ubah r = -1 ± i√3 ke bentuk polar (ρ = 2, θ = 2π/3).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas konversi bilangan kompleks dasar seperlunya untuk kebutuhan akar karakteristik.</p>

  <h4>Keterkaitan</h4>
  <p>Parameter (ρ, θ) langsung masuk ke rumus trigonometri real pada Subbab 6B.</p>

  </details>

  <details>
  <summary><h3>B. Reduksi ke bentuk real melalui identitas Euler: ρ^n(C cos nθ + D sin nθ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan identitas Euler e^{±inθ} = cos nθ ± i sin nθ untuk memperoleh solusi real murni bebas bilangan imajiner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi linear A e^{inθ} + B e^{-inθ} disusun ulang menjadi C cos nθ + D sin nθ.</li>
    <li>Hubungan konstanta C = A + B dan D = i(A - B) tetap bernilai real untuk syarat awal real.</li>
    <li>Solusi real umum: a_n = ρ^n (C cos nθ + D sin nθ).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan identitas Euler dan prinsip superposisi, pasangan akar r = ρ e^{±iθ} menghasilkan solusi real a_n = ρ^n (C cos(nθ) + D sin(nθ)) untuk C, D ∈ ℝ (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti pasangan kompleks dengan kombinasi C cos(nθ) + D sin(nθ) yang dikalikan ρ^n.</p>
  <ul>
    <li>Masukkan nilai ρ dan θ yang telah diverifikasi.</li>
    <li>Biarkan C dan D sebagai konstanta real tak diketahui untuk dicari dari kondisi awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk r = 1 ± i (ρ = √2, θ = π/4), solusi real umumnya ialah a_n = (√2)^n (C cos(nπ/4) + D sin(nπ/4)).</p>
  <ul>
    <li>Latihan: tuliskan solusi real umum untuk akar r = ±2i (a_n = 2^n (C cos(nπ/2) + D sin(nπ/2))).</li>
    <li>Latihan: buktikan cos(nθ) = (e^{inθ} + e^{-inθ})/2 bernilai real.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus akar kompleks rangkap (multiplisitas ≥ 2) secara panjang di orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam contoh numerik lengkap pada Subbab 6C.</p>

  </details>

  <details>
  <summary><h3>C. Contoh lengkap a_n = -a_{n-2} dan a_n = 2a_{n-1} - 2a_{n-2}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan dua rekursi klasik berakar kompleks hingga verifikasi empat suku awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus periodik murni a_n = -a_{n-2} (ρ = 1, θ = π/2).</li>
    <li>Kasus beramplitudo tumbuh a_n = 2a_{n-1} - 2a_{n-2} (ρ = √2, θ = π/4).</li>
    <li>Tabel pencocokan iterasi rekursi terhadap evaluasi kosinus dan sinus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a_n = -a_{n-2} dengan a_0 = 2, a_1 = 3, diperoleh a_n = 2 cos(nπ/2) + 3 sin(nπ/2) yang berulang tiap 4 langkah: 2, 3, -2, -3, 2, ... (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari akar, ubah ke polar, susun rumus real, tetapkan (C, D) di n = 0 dan n = 1, lalu uji di n = 2 dan n = 3.</p>
  <ul>
    <li>Evaluasi cos 0 = 1 dan sin 0 = 0 untuk langsung mendapat C = a_0.</li>
    <li>Substitusi n = 1 untuk memecahkan D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kedua: a_n = 2a_{n-1} - 2a_{n-2} (a_0 = 1, a_1 = 2). C = 1. Pada n = 1: √2(1·1/√2 + D·1/√2) = 1 + D = 2 → D = 1. Rumus: a_n = (√2)^n (cos(nπ/4) + sin(nπ/4)). Uji n = 2: 2(0 + 1) = 2 (rekursi: 2·2 - 2·1 = 2); uji n = 3: 2√2(-1/√2 + 1/√2) = 0 (rekursi: 2·2 - 2·2 = 0).</p>
  <ul>
    <li>Latihan: selesaikan a_n = -4a_{n-2} dengan a_0 = 1, a_1 = 0 (a_n = 2^n cos(nπ/2)).</li>
    <li>Latihan: cek nilai a_4 pada contoh kedua (hasil: -4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sudut istimewa yang nilai trigonometrinya eksak tanpa kalkulator.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi contoh konkrit untuk penafsiran periode osilasi pada Subbab 6D.</p>

  </details>

  <details>
  <summary><h3>D. Penentuan konstanta real C, D dan interpretasi periode osilasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami makna praktis C, D serta menghitung periode pengulangan pola sudut nθ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai C selalu sama dengan a_0 karena cos 0 = 1 dan sin 0 = 0.</li>
    <li>Periode sudut murni T = 2π / θ (periodik diskrit jika T rasional).</li>
    <li>Pengaruh perbandingan C dan D terhadap pergeseran fase gelombang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n = 0, a_0 = ρ^0 (C·1 + D·0) = C. Pada n = 1, a_1 = ρ (C cos θ + D sin θ), sehingga D = (a_1 / ρ - C cos θ) / sin θ (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai eksak sin θ dan cos θ; kemudian hitung T = 2π/θ untuk mengetahui berapa langkah barisan kembali ke arah semula.</p>
  <ul>
    <li>Hitung C = a_0.</li>
    <li>Substitusikan ke persamaan n = 1 untuk mendapat D, lalu hitung T = 2π/θ.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk θ = 2π/3 (dari r^2 + r + 1 = 0), periode T = 2π / (2π/3) = 3 langkah. Dengan a_0 = 1, a_1 = 0: C = 1 dan 1(-1/2) + D(√3/2) = 0 → D = 1/√3. Barisan berulang tiap 3 suku: 1, 0, -1, 1, 0, -1, ...</p>
  <ul>
    <li>Latihan: tentukan periode sudut untuk θ = π/3 (T = 6 langkah).</li>
    <li>Latihan: periksa apakah a_n = -a_{n-1} - a_{n-2} (a_0 = 1, a_1 = -1) bernilai 0 pada n = 2 (hasil: 0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi fase tunggal R cos(nθ - φ) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri sudut kompleks dengan fenomena siklik diskrit pada Subbab 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan sudut dalam derajat (90°) alih-alih radian, atau lupa membagi a_1 dengan modulus ρ saat memecahkan D.</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi amplitudo: meluruh (ρ &lt; 1), stabil (ρ = 1), membesar (ρ &gt; 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kestabilan jangka panjang barisan berakar kompleks cukup dengan memeriksa nilai modulus ρ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ρ &lt; 1: osilasi teredam yang menuju 0 saat n → ∞.</li>
    <li>ρ = 1: osilasi beramplitudo tetap sepanjang waktu.</li>
    <li>ρ &gt; 1: osilasi divergen yang amplitudonya membesar tanpa batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena |C cos nθ + D sin nθ| ≤ √(C^2 + D^2) terbatas, maka perilaku magnitudo a_n dikendalikan sepenuhnya oleh faktor ρ^n = (√(α^2 + β^2))^n (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ρ^2 = -c_2 pada rekursi orde dua berdiskriminan negatif; bandingkan langsung -c_2 terhadap 1.</p>
  <ul>
    <li>Jika Δ &lt; 0, maka |r|^2 = -c_2.</li>
    <li>Jika -c_2 &lt; 1 → meluruh; -c_2 = 1 → stabil; -c_2 &gt; 1 → membesar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = a_{n-1} - (1/2)a_{n-2}, Δ = 1 - 2 = -1 &lt; 0 dan ρ^2 = 1/2 &lt; 1 (ρ = 1/√2 ≈ 0,707), sehingga osilasi meluruh menuju nol. Pada a_n = a_{n-1} - a_{n-2}, ρ^2 = 1 (stabil). Pada a_n = 2a_{n-1} - 2a_{n-2}, ρ^2 = 2 &gt; 1 (membesar).</p>
  <ul>
    <li>Latihan: klasifikasikan kestabilan a_n = 0,5a_{n-1} - 0,25a_{n-2} (Δ = -0,75 &lt; 0, ρ = 0,5 &lt; 1, meluruh).</li>
    <li>Latihan: tentukan syarat c_2 agar a_n = c_2 a_{n-2} (c_2 &lt; 0) berosilasi stabil (c_2 = -1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengamatan magnitudo orde dua berdiskriminan negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan menuju syarat umum kestabilan |r_i| &lt; 1 pada Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Rekursi Homogen Berderajat Tiga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas teknik akar karakteristik dari orde dua ke orde tiga (kubik). Pembahasan mencakup pencarian akar rasional, seluruh kombinasi jenis akar kubik (tiga berbeda, kembar-tunggal, dan real-kompleks), serta pemecahan sistem linear tiga konstanta. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021)</a>.</p>

  <details>
  <summary><h3>A. Tiga akar real berbeda dan bentuk a_n = A r_1^n + B r_2^n + C r_3^n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun solusi umum rekursi kubik ketika ketiga akar polinomial karakteristiknya real dan saling berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk relasi: a_n = c_1 a_{n-1} + c_2 a_{n-2} + c_3 a_{n-3} dengan c_3 ≠ 0.</li>
    <li>Syarat wajib: tiga kondisi awal (a_0, a_1, a_2) untuk menetapkan (A, B, C).</li>
    <li>Struktur solusi umum merupakan kombinasi linear tiga barisan pangkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema 3 (Rosen Bagian 8.2): bila p(r) = r^3 - c_1 r^2 - c_2 r - c_3 = 0 memiliki tiga akar real berbeda r_1, r_2, r_3, maka a_n = A r_1^n + B r_2^n + C r_3^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan polinomial kubik menjadi tiga faktor linear berbeda, lalu rakit kombinasi linear dengan konstanta A, B, dan C.</p>
  <ul>
    <li>Identifikasi ketiga akar r_1, r_2, r_3 dan pastikan tidak ada yang sama.</li>
    <li>Tulis tiga persamaan dari a_0, a_1, a_2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 6a_{n-1} - 11a_{n-2} + 6a_{n-3} memberi p(r) = r^3 - 6r^2 + 11r - 6 = (r - 1)(r - 2)(r - 3). Solusi umumnya a_n = A + B·2^n + C·3^n. Dengan syarat awal a_0 = 3, a_1 = 6, dan a_2 = 14 diperoleh A = B = C = 1 sehingga a_n = 1 + 2^n + 3^n. Uji n = 3: 1 + 8 + 27 = 36 (rekursi: 6·14 - 11·6 + 6·3 = 84 - 66 + 18 = 36).</p>
  <ul>
    <li>Latihan: tuliskan solusi umum a_n = 2a_{n-1} + 5a_{n-2} - 6a_{n-3} (akar 1, -2, 3).</li>
    <li>Latihan: cek hasil kali akar Vieta pada contoh (1·2·3 = 6 = c_3 karena suku konstan p(r) adalah -c_3 = -6).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus tiga akar real berbeda; kasus kubik dengan akar rangkap atau kompleks dijelaskan di Subbab 7C dan 7D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk umum bagi teknik pemfaktoran rasional pada Subbab 7B.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda pada polinomial kubik sering terjadi di suku c_3: p(r) = r^3 - c_1 r^2 - c_2 r - c_3, sehingga suku konstannya adalah -c_3 bukan +c_3.</p>

  </details>

  <details>
  <summary><h3>B. Mencari akar rasional polinomial kubik dengan teorema akar rasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan satu akar awal polinomial kubik monik p(r) menggunakan daftar pembagi suku konstannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada polinomial monik bulat, kandidat akar rasional hanyalah pembagi ±d dari suku konstan.</li>
    <li>Gunakan skema Horner (pembagian sintetis) untuk menguji kandidat dan menurunkan derajat ke kuadratik.</li>
    <li>Selesaikan faktor kuadratik sisa dengan pemfaktoran atau diskriminan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema akar rasional menyatakan bahwa setiap akar rasional dari r^3 - c_1 r^2 - c_2 r - c_3 = 0 dengan c_i ∈ ℤ harus berbentuk bilangan bulat yang membagi habis c_3 (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar pembagi positif dan negatif dari |c_3|, uji dari yang terkecil (1, -1, 2, -2), lalu bagi polinomial dengan (r - r_1).</p>
  <ul>
    <li>Uji p(1) terlebih dahulu (cukup jumlahkan seluruh koefisien).</li>
    <li>Setelah satu akar ketemu, pakai pembagian sintetis untuk memperoleh faktor kuadratik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p(r) = r^3 - 2r^2 - 5r + 6. Uji r = 1: 1 - 2 - 5 + 6 = 0 (akar!). Pembagian oleh (r - 1) menghasilkan r^2 - r - 6 = (r - 3)(r + 2). Jadi akar-akarnya {-2, 1, 3}.</p>
  <ul>
    <li>Latihan: faktorkan p(r) = r^3 - 7r + 6 (akar 1, 2, -3).</li>
    <li>Latihan: faktorkan p(r) = r^3 + r^2 - 5r + 3 (uji r = 1 memberi 0; faktor sisa r^2 + 2r - 3 = (r+3)(r-1), akar {1, 1, -3}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan untuk polinomial berkoefisien bulat yang mempunyai minimal satu akar rasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan pra-hitung utama sebelum menyusun basis solusi pada Subbab 7C dan 7D.</p>

  </details>

  <details>
  <summary><h3>C. Kombinasi satu akar real dan satu akar kembar ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun solusi umum rekursi kubik bila pemfaktoran menghasilkan (r - r_1)(r - r_2)^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar tunggal r_1 menyumbang A r_1^n.</li>
    <li>Akar kembar r_2 menyumbang (B + Cn)r_2^n.</li>
    <li>Total parameter bebas tetap tiga (A, B, C).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p(r) = (r - r_1)(r - r_2)^2 dengan r_1 ≠ r_2, maka solusi umumnya ialah a_n = A r_1^n + (B + Cn)r_2^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan satu konstanta pada akar tunggal dan satu faktor linier (B + Cn) pada akar kembar.</p>
  <ul>
    <li>Tandai akar mana yang bermultiplisitas dua.</li>
    <li>Pastikan suku pengali n menempel pada akar kembar, bukan pada akar tunggal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 5a_{n-1} - 8a_{n-2} + 4a_{n-3} memiliki p(r) = r^3 - 5r^2 + 8r - 4 = (r - 1)(r - 2)^2. Solusi umum: a_n = A + (B + Cn)2^n. Untuk a_0 = 1, a_1 = 2, a_2 = 5, sistem A + B = 1, A + 2B + 2C = 2, dan A + 4B + 8C = 5 memberi B + 2C = 1 dan 2B + 6C = 3, sehingga C = 1/2, B = 0, dan A = 1. Cek n=2: 1+(1)4=5; rekursi n=3: 5(5)-8(2)+4(1)=13; rumus n=3: 1+(3/2)8=13.</p>
  <ul>
    <li>Latihan: tulis solusi umum p(r) = (r + 2)(r - 3)^2.</li>
    <li>Latihan: sebutkan mengapa p(r) = (r - 1)^3 berbeda dari kasus ini (punya suku Cn^2).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus satu tunggal dan satu ganda; akar rangkap tiga telah dibahas di Bab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Dilatih ulang dengan sistem penuh pada Bab 13B.</p>

  </details>

  <details>
  <summary><h3>D. Kombinasi satu akar real dan sepasang akar kompleks konjugat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan suku eksponensial real A r_1^n dengan suku trigonometri teredam/tumbuh ρ^n(B cos nθ + C sin nθ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial kubik berkoefisien real selalu memiliki minimal satu akar real.</li>
    <li>Sisa faktor kuadratik berdiskriminan negatif memberi sepasang akar konjugat.</li>
    <li>Gabungan solusi real tetap berparameter tiga: A, B, dan C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p(r) = (r - r_1)(r^2 - 2αr + α^2 + β^2) dengan β &gt; 0, maka solusi realnya a_n = A r_1^n + ρ^n (B cos nθ + C sin nθ) (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan akar real pertama, konversi pasangan kompleks ke bentuk polar (ρ, θ), lalu jumlahkan kedua komponen.</p>
  <ul>
    <li>Cari akar real r_1 dengan uji akar rasional.</li>
    <li>Hitung Δ faktor kuadratik sisa; jika negatif, ubah ke polar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = a_{n-1} - a_{n-2} + a_{n-3} memberi p(r) = r^3 - r^2 + r - 1 = (r - 1)(r^2 + 1). Akar: r_1 = 1 dan r = ±i (ρ = 1, θ = π/2). Solusi umum: a_n = A + B cos(nπ/2) + C sin(nπ/2).</p>
  <ul>
    <li>Latihan: selesaikan syarat awal a_0 = 2, a_1 = 1, a_2 = 0 pada contoh di atas (A = 1, B = 1, C = 0; cek n=3: 1+0=1, rekursi: 0-1+2=1).</li>
    <li>Latihan: tentukan periode osilasi komponen kompleksnya (4 langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus Cardano untuk mencari akar kompleks tanpa bantuan akar rasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterpaduan metode Bab 3 dan Bab 6 pada relasi berderajat lebih tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Sistem linear tiga persamaan tiga konstanta dan eliminasi Gauss ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem 3 × 3 untuk konstanta (A, B, C) secara sistematis menggunakan eliminasi Gauss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan baris persamaan dari n = 0, n = 1, dan n = 2.</li>
    <li>Eliminasi A dari persamaan (2) dan (3) untuk mereduksi menjadi sistem 2 × 2.</li>
    <li>Substitusi balik berurutan untuk memperoleh C, lalu B, lalu A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eliminasi bertahap mengubah sistem 3×3 menjadi bentuk segitiga atas sehingga penyelesaian (A, B, C) terhindar dari kesalahan substitusi melingkar (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu nolkan koefisien A di baris kedua dan ketiga menggunakan baris pertama (n = 0) sebagai poros utama.</p>
  <ul>
    <li>Kurangkan baris 1 dari baris 2 dan baris 3 setelah dikali pengali yang sesuai.</li>
    <li>Selesaikan sistem 2×2 tersisa untuk B dan C, lalu hitung A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem A + B + C = 3, A + 2B + 3C = 6, A + 4B + 9C = 14. Kurangkan baris 1 dari 2 &amp; 3: B + 2C = 3 dan 3B + 8C = 11. Kurangkan 3×(B+2C=3) dari 3B+8C=11: 2C = 2 → C = 1, lalu B = 1, dan A = 1.</p>
  <ul>
    <li>Latihan: selesaikan A + B + C = 1, -A + 2B + 3C = 4, A + 4B + 9C = 10 (eliminasi bertahap).</li>
    <li>Latihan: periksa kembali seluruh nilai (A, B, C) ke persamaan ketiga.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada eliminasi tangan ringkas orde tiga; orde ≥ 4 lazim dikerjakan dengan bantuan komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung wajib bagi seluruh soal orde tiga pada Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompat dua langkah eliminasi sekaligus; satu operasi baris yang ditulis ulang bersih jauh lebih aman daripada menghitung di kepala.</p>

  </details>

  <details>
  <summary><h3>F. Uji balik nilai suku a_0 sampai a_4 untuk solusi kubik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kebenaran solusi kubik hingga suku a_4 agar ketepatan akar dan konstanta terjamin ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan n = 0, 1, 2 mengonfirmasi penyelesaian sistem linear.</li>
    <li>Pemeriksaan n = 3 dan n = 4 mengonfirmasi kebenaran akar karakteristik.</li>
    <li>Pencocokan langsung dengan tabel nilai berkolom indeks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena orde k = 3, uji balik minimum memerlukan kecocokan di 3 syarat awal plus minimal 2 suku lanjutan (n = 3 dan n = 4) (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ringkas lima baris (n = 0..4) membandingkan kolom Iterasi Rekursi dan kolom Rumus Tertutup.</p>
  <ul>
    <li>Hitung a_3 dan a_4 dari rekursi asal.</li>
    <li>Evaluasi rumus tertutup di n = 3 dan n = 4; selisih kedua kolom harus nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = 1 + 2^n + 3^n untuk a_n = 6a_{n-1} - 11a_{n-2} + 6a_{n-3} (a_0=3, a_1=6, a_2=14): n=3 → rumus 1+8+27 = 36 (rekursi: 84-66+18 = 36); n=4 → rumus 1+16+81 = 98 (rekursi: 216-154+36 = 98).</p>
  <ul>
    <li>Latihan: buat tabel uji n = 0..4 untuk a_n = 1 + (n/2)2^n pada Subbab 7C.</li>
    <li>Latihan: identifikasi baris mana yang pertama meleset bila salah satu tanda akar terbalik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan suku hingga n = 4 bersifat empiris; jaminan semua n dirangkum pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan memantapkan kesiapan menerapkan metode ke barisan terkenal Fibonacci di Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Rekursi Fibonacci dan Rumus Binet</h2></summary>

<p><strong>Catatan:</strong> Barisan Fibonacci F_n = F_{n-1} + F_{n-2} adalah penerapan paling masyhur dari metode akar karakteristik dengan akar irasional. Bab ini menurunkan rasio emas φ, rumus tertutup Binet, keluarga bilangan Lucas, serta konvergensi rasio suku berurutan menuju φ. Rujukan utama bab: <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Persamaan karakteristik r^2 - r - 1 = 0 dan rasio emas φ, ψ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan sepasang akar irasional konjugat dari rekursi Fibonacci dan mengenal sifat aljabar dasar rasio emas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi baku: F_n = F_{n-1} + F_{n-2} dengan F_0 = 0, F_1 = 1.</li>
    <li>Diskriminan Δ = 1^2 + 4(1) = 5 &gt; 0 menghasilkan dua akar real irasional.</li>
    <li>Definisi φ = (1 + √5)/2 ≈ 1,618034 dan ψ = (1 - √5)/2 ≈ -0,618034.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar persamaan r^2 - r - 1 = 0 memenuhi identitas Vieta φ + ψ = 1, φψ = -1, serta φ - ψ = √5 (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus kuadratik pada r^2 - r - 1 = 0 untuk mendapatkan φ dan ψ, lalu catat relasi φ^2 = φ + 1.</p>
  <ul>
    <li>Substitusi a = 1, b = -1, c = -1 ke rumus kuadratik.</li>
    <li>Verifikasi bahwa φ + ψ = 1 dan φψ = -1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi identitas: φ^2 = ((1 + √5)/2)^2 = (1 + 2√5 + 5)/4 = (6 + 2√5)/4 = (3 + √5)/2. Bandingkan dengan φ + 1 = (1 + √5)/2 + 1 = (3 + √5)/2 (identik!).</p>
  <ul>
    <li>Latihan: buktikan ψ^2 = ψ + 1 dengan cara serupa.</li>
    <li>Latihan: tunjukkan bahwa -1/φ = ψ.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas sifat aljabar akar karakteristik Fibonacci; tidak membahas aspek estetika atau seni rasio emas.</p>

  <h4>Keterkaitan</h4>
  <p>Identitas φ - ψ = √5 langsung digunakan untuk menentukan konstanta Binet di Subbab 8B.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan bentuk tertutup Binet F_n = (φ^n - ψ^n) / √5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan konstanta A dan B dari syarat awal F_0 = 0 dan F_1 = 1 hingga diperoleh rumus tertutup Binet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi F_0 = 0 memberi A + B = 0 → B = -A.</li>
    <li>Substitusi F_1 = 1 memberi A(φ - ψ) = 1 → A = 1/√5.</li>
    <li>Hasil akhir: F_n = (1/√5)[((1+√5)/2)^n - ((1-√5)/2)^n].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tertutup Binet: F_n = (φ^n - ψ^n)/√5 berlaku eksak untuk seluruh bilangan bulat n ≥ 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan A + B = 0 dan Aφ + Bψ = 1, substitusikan B = -A, lalu gunakan fakta φ - ψ = √5.</p>
  <ul>
    <li>Selesaikan sistem untuk A dan B secara eksak (biarkan dalam bentuk akar).</li>
    <li>Tulis F_n = (φ^n - ψ^n)/√5 dan uji untuk n = 0, 1, 2, 3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh uji n = 3: φ^3 = (3 + √5)(1 + √5)/4 = (8 + 4√5)/4 = 2 + √5. Dengan simetri, ψ^3 = 2 - √5. Selisih φ^3 - ψ^3 = 2√5. Dibagi √5 menghasilkan F_3 = 2 (cocok dengan barisan 0, 1, 1, 2!).</p>
  <ul>
    <li>Latihan: hitung F_4 menggunakan rumus Binet (φ^4 = (7+3√5)/2, ψ^4 = (7-3√5)/2 → F_4 = 3).</li>
    <li>Latihan: jelaskan mengapa F_n dapat dibulatkan dari φ^n/√5 saat n ≥ 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penurunan eksak dengan akar karakteristik; tidak menurunkan lewat fungsi pembangkit (ranah Buku 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh ikon pembuktian bahwa akar irasional tetap bisa membentuk barisan bilangan bulat.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa hasil bilangan irasional selalu bulat untuk setiap n ≥ 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara aljabar melalui ekspansi binomial mengapa semua suku √5 saling meniadakan dalam rumus Binet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi binomial (1 + √5)^n dan (1 - √5)^n memiliki suku pangkat genap √5 identik.</li>
    <li>Saat dikurangkan, seluruh suku tanpa √5 hilang dan suku berfaktor √5 menjadi dua kali lipat.</li>
    <li>Pembagian oleh √5 menghilangkan akar tersisa dan menyisakan bilangan rasional bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam (φ^n - ψ^n)/√5, hanya indeks ganjil j = 2m+1 dari ekspansi binomial yang bertahan, menghasilkan penjumlahan bilangan bulat (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara eksplisit pada n = 2 atau n = 3 bagaimana suku bulat saling hapus dan faktor √5 terbagi habis.</p>
  <ul>
    <li>Jabarkan (1 + √5)^n - (1 - √5)^n.</li>
    <li>Tarik faktor 2√5 keluar dan tunjukkan seluruh koefisien bernilai bulat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh n = 2: ((1+2√5+5) - (1-2√5+5)) / (4√5) = (4√5) / (4√5) = 1. Semua bilangan irasional lenyap secara sempurna.</p>
  <ul>
    <li>Latihan: terapkan ekspansi binomial serupa untuk mengecek F_5 = 5.</li>
    <li>Latihan: sebutkan syarat awal yang membuat suatu solusi tetap bulat meski akarnya irasional.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian disajikan intuitif lewat teorema binomial; generalisasi ke bilangan bulat aljabar tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab keraguan pembaca mengenai keabsahan ekspresi pecahan akar pada barisan diskrit.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari mengganti √5 dengan 2,236 di tengah pengerjaan karena pembulatan dini akan menghasilkan angka desimal seperti 1,999 atau 2,002 dan mengaburkan bukti keutuhan.</p>

  </details>

  <details>
  <summary><h3>D. Bilangan Lucas L_n: persamaan sama dengan kondisi awal berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa relasi rekursi identik dengan kondisi awal berbeda (L_0 = 2, L_1 = 1) menghasilkan rumus tertutup amat sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi sama: L_n = L_{n-1} + L_{n-2} (akar tetap φ dan ψ).</li>
    <li>Syarat awal L_0 = 2, L_1 = 1 memaksa A = 1 dan B = 1.</li>
    <li>Rumus tertutup Lucas: L_n = φ^n + ψ^n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena L_0 = 2 = 1 + 1 dan L_1 = 1 = φ + ψ, barisan Lucas memenuhi L_n = φ^n + ψ^n untuk semua n ≥ 0 (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kembali akar φ dan ψ tanpa memfaktorkan ulang, cukup pecahkan sistem linear baru dari (L_0, L_1).</p>
  <ul>
    <li>Pasang A + B = 2 dan Aφ + Bψ = 1.</li>
    <li>Verifikasi bahwa A = B = 1 memenuhi kedua persamaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan Lucas 2, 1, 3, 4, 7, 11, ... Cek n = 3: φ^3 + ψ^3 = (2 + √5) + (2 - √5) = 4 = L_3. Cek n = 4: (7 + 3√5)/2 + (7 - 3√5)/2 = 7 = L_4.</p>
  <ul>
    <li>Latihan: hitung L_5 dari rumus φ^5 + ψ^5 (hasil: 11).</li>
    <li>Latihan: verifikasi hubungan L_n = F_{n-1} + F_{n+1} untuk n = 3 (1 + 3 = 4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pasangan Fibonacci–Lucas; varian k-bonacci lain tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan secara nyata peran kondisi awal dalam menentukan konstanta pada Bab 4 dan Bab 9.</p>

  </details>

  <details>
  <summary><h3>E. Konvergensi rasio F_{n+1}/F_n menuju rasio emas φ ≈ 1,618034</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung limit rasio suku berurutan Fibonacci memakai bentuk tertutup Binet dan sifat |ψ/φ| &lt; 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio F_{n+1}/F_n = (φ^{n+1} - ψ^{n+1}) / (φ^n - ψ^n).</li>
    <li>Pembagian pembilang dan penyebut oleh φ^n memunculkan suku (ψ/φ)^n → 0.</li>
    <li>Kecepatan konvergensi: tanda galat berselang-seling karena ψ &lt; 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena |ψ/φ| = |(1-√5)/(1+√5)| ≈ 0,381966 &lt; 1, maka lim_{n→∞} F_{n+1}/F_n = φ = (1 + √5)/2. Rujukan: Rosen (2019, Bagian 8.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi pembilang dan penyebut rasio dengan φ^n, lalu ambil limit n → ∞.</p>
  <ul>
    <li>Identifikasi akar dominan φ (|φ| ≈ 1,618 &gt; |ψ| ≈ 0,618).</li>
    <li>Amati rasio numerik untuk n = 2, 5, 8.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: F_3/F_2 = 2/1 = 2,000; F_5/F_4 = 5/3 ≈ 1,667; F_6/F_5 = 8/5 = 1,600; F_8/F_7 = 21/13 ≈ 1,6154; F_{10}/F_9 = 55/34 ≈ 1,6176 (makin rapat ke 1,6180).</p>
  <ul>
    <li>Latihan: buktikan bahwa lim_{n→∞} L_{n+1}/L_n juga sama dengan φ.</li>
    <li>Latihan: tentukan nilai F_6/F_5 vs φ (selisih ≈ -0,018).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian rasio suku Fibonacci; teori umum akar dominan dirangkum pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar alami bagi analisis asimtotik jangka panjang di Bab 16. Sumber: Rosen (2019, Bagian 8.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat Aljabar Ruang Solusi Homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengangkat teknik akar karakteristik ke sudut pandang struktural aljabar linear: mengapa kombinasi linear solusi tetap menjadi solusi, mengapa ruang solusi berdimensi tepat k, bagaimana operator pergeseran E bekerja, dan peran determinan Casoratian. Rujukan utama bab: <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Prinsip superposisi: kombinasi linear dua solusi tetap menjadi solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat penutupan linear himpunan solusi rekursi homogen di bawah penjumlahan dan perkalian skalar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika {u_n} dan {v_n} memenuhi rekursi homogen, maka {α u_n + β v_n} juga memenuhi.</li>
    <li>Sifat ini menjadi dasar pembentukan solusi umum dari solusi-solusi dasar.</li>
    <li>Mengapa superposisi gagal bila relasi memuat suku non-homogen f(n) ≠ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk operator linear homogen L(a_n) = a_n - Σ c_i a_{n-i} = 0, berlaku L(α u + β v) = α L(u) + β L(v) = 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan w_n = α u_n + β v_n ke relasi homogen, pisahkan suku u dan v, lalu pakai fakta keduanya nol.</p>
  <ul>
    <li>Kelompokkan semua suku yang memuat α u_{n-j}.</li>
    <li>Kelompokkan semua suku yang memuat β v_{n-j} dan tunjukkan jumlah masing-masing = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = 5a_{n-1} - 6a_{n-2}, u_n = 2^n dan v_n = 3^n keduanya solusi. Untuk w_n = 4·2^n - 3^n di n = 2: w_2 = 16 - 9 = 7, w_1 = 8 - 3 = 5, w_0 = 4 - 1 = 3. Rekursi: 5(5) - 6(3) = 7 = w_2.</p>
  <ul>
    <li>Latihan: buktikan bahwa jumlah dua solusi rekursi non-homogen a_n = 2a_{n-1} + 1 bukan solusi relasi yang sama.</li>
    <li>Latihan: verifikasi kelipatan -5u_n juga solusi homogen.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur penutupan linear homogen; tidak membahas superposisi solusi khusus non-homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan teoretis di balik keabsahan kombinasi linear di Bab 3, Bab 5, Bab 6, dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan pernah menerapkan prinsip superposisi langsung pada relasi non-homogen seperti Menara Hanoi H_n = 2H_{n-1} + 1 karena suku +1 akan berlipat ganda menjadi +2.</p>

  </details>

  <details>
  <summary><h3>B. Ruang solusi sebagai ruang vektor berdimensi k atas bilangan real/kompleks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami himpunan seluruh solusi homogen orde k sebagai subruang vektor berdimensi tepat k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan solusi memuat barisan nol dan tertutup terhadap kombinasi linear.</li>
    <li>Isomorfisme alami ke ℝ^k melalui pemetaan (a_n) ↦ (a_0, a_1, ..., a_{k-1}).</li>
    <li>Implikasi praktis: k solusi bebas linear otomatis cukup sebagai basis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap vektor syarat awal di ℝ^k menentukan tepat satu barisan solusi homogen orde k, dimensi ruang solusinya tepat k (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan derajat k untuk langsung mengetahui jumlah tepat fungsi basis yang wajib dicari.</p>
  <ul>
    <li>Pastikan c_k ≠ 0 sehingga dimensi benar-benar k.</li>
    <li>Bandingkan jumlah basis yang Anda tulis dengan k; jika kurang, ada akar kembar yang belum diberi faktor n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang solusi F_n = F_{n-1} + F_{n-2} berdimensi 2. Pasangan {φ^n, ψ^n} adalah satu basis, tetapi pasangan {F_n, L_n} juga merupakan basis sah karena keduanya bebas linear.</p>
  <ul>
    <li>Latihan: tentukan dimensi ruang solusi dari a_n = 4a_{n-3} (dimensi 3).</li>
    <li>Latihan: verifikasi apakah {2^n, 3^n, 2^n + 3^n} merupakan basis ruang solusi orde tiga (tidak, bergantung linear).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Disajikan pada tingkat konseptual ruang vektor hingga tanpa analisis fungsional tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan materi Matematika Diskrit dengan konsep basis dan dimensi pada Aljabar Linear.</p>

  </details>

  <details>
  <summary><h3>C. Operator pergeseran E dan faktorisasi operator polinomial p(E)a_n = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal notasi ringkas operator geser E yang memfaktorisasi relasi rekursi seperti polinomial biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operator maju: E(a_n) = a_{n+1} dan E^j(a_n) = a_{n+j}.</li>
    <li>Penulisan kompak: (E^2 - 5E + 6)a_n = 0 ↔ (E - 2)(E - 3)a_n = 0.</li>
    <li>Sifat komutatif untuk koefisien konstan: (E - r_1)(E - r_2) = (E - r_2)(E - r_1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator pergeseran E memetakan barisan {a_n} ke {a_{n+1}}; relasi homogen berkoefisien tetap ekivalen dengan p(E)a_n = 0 (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis relasi dalam bentuk indeks maju, ganti a_{n+j} dengan E^j a_n, lalu faktorkan p(E).</p>
  <ul>
    <li>Ubah a_n = c_1 a_{n-1} + c_2 a_{n-2} ke a_{n+2} - c_1 a_{n+1} - c_2 a_n = 0.</li>
    <li>Faktorkan (E - r_1)(E - r_2)a_n = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk akar kembar r_0 = 3, (E - 3)^2 a_n = 0. Terapkan (E - 3) sekali pada n·3^n: (n+1)3^{n+1} - 3n·3^n = 3^{n+1}. Terapkan lagi: 3^{n+2} - 3·3^{n+1} = 0! Bukti super ringkas.</p>
  <ul>
    <li>Latihan: terapkan (E - 2) pada barisan 5·2^n (hasil: 0).</li>
    <li>Latihan: faktorkan operator E^2 - 4E + 4 menjadi (E - 2)^2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Operator E dipakai sebatas alat bantu aljabar intuitif; metode anihilator untuk rekursi non-homogen milik Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi pandangan elegan mengapa faktor n muncul berulang pada akar multiplisitas t.</p>

  </details>

  <details>
  <summary><h3>D. Peran solusi trivial a_n = 0 dan perbedaannya dari rekursi non-homogen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan pemahaman bahwa barisan nol selalu menjadi solusi homogen, tetapi gagal pada rekursi non-homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi a_n ≡ 0 membuat kedua ruas relasi homogen bernilai nol.</li>
    <li>Solusi trivial muncul tunggal saat semua syarat awal bernilai nol.</li>
    <li>Pembeda tajam: a_n = 0 tidak mungkin memenuhi a_n = 2a_{n-1} + 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan nol 0 = (0, 0, 0, ...) wajib menjadi anggota ruang solusi homogen sebagai vektor identitas penjumlahan (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat homogenitas: substitusi a_n = 0 ke seluruh suku; jika pernyataan menjadi 0 = 0, relasi bersifat homogen.</p>
  <ul>
    <li>Ganti tiap kemunculan a_{n-j} dengan angka 0.</li>
    <li>Periksa apakah persamaan menjadi benar secara identik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = 3a_{n-1} - 2a_{n-2}, substitusi 0 menghasilkan 0 = 0 - 0 (benar). Jika a_0 = 0 dan a_1 = 0, solusi tunggalnya a_n = 0. Pada a_n = 3a_{n-1} + 4, substitusi 0 memberi 0 = 4 (salah).</p>
  <ul>
    <li>Latihan: tentukan apakah a_n = a_{n-1} + a_{n-2} - 1 memuat solusi trivial (tidak, 0 ≠ -1).</li>
    <li>Latihan: jika a_0 = a_1 = a_2 = 0 pada rekursi kubik homogen, berapa nilai a_{100}? (0).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan sifat dasar homogenitas tanpa memperluas ke topik ruang afín.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke kriteria penyaringan Bab 1F.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap solusi trivial sebagai kesalahan hitung bila memang semua syarat awal pada soal bernilai nol.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan kebebasan linear basis dengan determinan Casoratian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai determinan Casoratian (versi diskrit dari Wronskian) untuk menguji kebebasan linear k buah barisan solusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi matriks Casoratian orde dua: det [[u_n, v_n], [u_{n+1}, v_{n+1}]].</li>
    <li>Barisan solusi bebas linear jika dan hanya jika Casoratian tak nol di n = 0.</li>
    <li>Keterkaitan langsung Casoratian untuk basis pangkat dengan determinan Vandermonde.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Casoratian dua barisan u_n dan v_n didefinisikan sebagai C(n) = u_n v_{n+1} - u_{n+1} v_n (analog diskrit Wronskian) (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung determinan matriks 2 × 2 pada n = 0 untuk memvalidasi kebebasan linear pasangan basis apa pun.</p>
  <ul>
    <li>Susun baris pertama (u_0, v_0) dan baris kedua (u_1, v_1).</li>
    <li>Hitung u_0 v_1 - u_1 v_0; pastikan hasilnya ≠ 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk basis akar kembar u_n = 3^n dan v_n = n·3^n, pada n = 0 didapat matriks [[1, 0], [3, 3]]. Determinannya 1·3 - 0·3 = 3 ≠ 0, membuktikan keduanya bebas linear.</p>
  <ul>
    <li>Latihan: hitung Casoratian C(0) untuk u_n = cos(nπ/2), v_n = sin(nπ/2) (det [[1, 0], [0, 1]] = 1 ≠ 0).</li>
    <li>Latihan: hitung Casoratian C(0) untuk 2^n dan 5·2^n (hasil: 0, bergantung linear).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada evaluasi praktis C(0) untuk membuktikan kebebasan linear; tidak menurunkan rumus Abel diskrit penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan uji aljabar linear baku sebelum menyusun tabel referensi Bab 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel Klasifikasi Akar dan Bentuk Solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun rujukan cepat terpadu yang memetakan setiap jenis akar karakteristik ke bentuk solusi umumnya. Pembaca memperoleh lembar kerja pra-hitung yang mengurangi kekeliruan saat menghadapi polinomial orde dua hingga empat. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021)</a>.</p>

  <details>
  <summary><h3>A. Pemetaan akar real tunggal, rangkap dua, dan rangkap t ke basis solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun baris referensi cepat untuk seluruh kategori akar real dari multiplisitas 1 hingga t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Multiplisitas 1 (r): basis {r^n}, 1 konstanta (A r^n).</li>
    <li>Multiplisitas 2 (r): basis {r^n, n r^n}, 2 konstanta ((A + Bn)r^n).</li>
    <li>Multiplisitas t (r): basis {r^n, n r^n, ..., n^{t-1} r^n}, t konstanta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akar real r bermultiplisitas t menyumbangkan tepat t fungsi basis bebas linear yang berpangkat n dari 0 hingga t - 1 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemetaan baris tunggal setiap kali menjumpai faktor (r - r_0)^t pada polinomial karakteristik.</p>
  <ul>
    <li>Catat nilai akar r_0 dan pangkat faktor t.</li>
    <li>Tulis polinomial konstanta berderajat t - 1 sebagai pengali r_0^n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika p(r) = (r - 4)(r + 1)^2, akar 4 (t = 1) memberi A·4^n dan akar -1 (t = 2) memberi (B + Cn)(-1)^n. Total: 1 + 2 = 3 konstanta.</p>
  <ul>
    <li>Latihan: petakan (r - 2)^4 ke bentuk basis solusi ((A + Bn + Cn^2 + Dn^3)2^n).</li>
    <li>Latihan: sebutkan pangkat n tertinggi untuk multiplisitas 3 (n^2).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada akar real; pemetaan akar kompleks diuraikan di Subbab 10B.</p>

  <h4>Keterkaitan</h4>
  <p>Digabungkan dengan baris kompleks pada contoh pengisian Subbab 10C.</p>

  </details>

  <details>
  <summary><h3>B. Pemetaan akar kompleks tunggal dan kompleks rangkap ke bentuk trigonometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan baris referensi pasangan akar kompleks konjugat berpolar ρ e^{±iθ}, baik tunggal maupun rangkap dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompleks tunggal (ρ e^{±iθ}): ρ^n(C cos nθ + D sin nθ), 2 konstanta.</li>
    <li>Kompleks rangkap dua (multiplisitas 2): ρ^n((C_0 + C_1 n)cos nθ + (D_0 + D_1 n)sin nθ), 4 konstanta.</li>
    <li>Jumlah konstanta dari pasangan kompleks selalu bernilai genap (2t).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan akar kompleks konjugat ρ e^{±iθ} bermultiplisitas t menyumbangkan 2t konstanta real dengan pengali n^0, ..., n^{t-1} (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung modulus ρ dan sudut θ sekali, lalu kalikan komponen trigonometri dengan polinomial n berderajat t - 1.</p>
  <ul>
    <li>Verifikasi bahwa koefisien rekursi real sehingga pasangan konjugat utuh.</li>
    <li>Pastikan total konstanta real = 2 × multiplisitas pasangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika p(r) = (r^2 + 1)^2 = (r - i)^2 (r + i)^2 (ρ = 1, θ = π/2, t = 2), solusi realnya a_n = (A + Bn)cos(nπ/2) + (C + Dn)sin(nπ/2) dengan 4 konstanta bebas.</p>
  <ul>
    <li>Latihan: tentukan jumlah konstanta real dari (r^2 - 2r + 2)^2 (4 konstanta).</li>
    <li>Latihan: tulis solusi umum p(r) = (r^2 + 4) (2^n(C cos(nπ/2) + D sin(nπ/2))).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan bentuk solusi tanpa merinci pembuktian aljabar kompleks rangkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi seluruh baris tabel rujukan pada Subbab 10C.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian tabel lengkap untuk lima polinomial karakteristik orde 2–4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan pengisian tabel akar dan bentuk solusi pada lima kasus representatif dari orde dua hingga orde empat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: r^2 - 7r + 12 (dua real berbeda).</li>
    <li>Kasus 2: r^2 - 10r + 25 (real kembar dua).</li>
    <li>Kasus 3–5: r^2 + 9 (kompleks), (r-1)(r-2)^2 (kubik campuran), dan r^4 - 1 (kuartik).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengelompokan akar ke dalam baris tabel memastikan tidak ada faktor ganda atau pasangan kompleks yang terlewat (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi empat kolom baku untuk setiap relasi: Polinomial Karakteristik, Daftar Akar &amp; Multiplisitas, Bentuk Solusi Umum, dan Jumlah Konstanta.</p>
  <ul>
    <li>Cocokkan jumlah konstanta dengan derajat tertinggi polinomial.</li>
    <li>Tulis ulang bentuk polar untuk setiap baris berdiskriminan negatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kuartik r^4 - 1 = (r - 1)(r + 1)(r^2 + 1): akar {1, -1, +i, -i} memberi a_n = A + B(-1)^n + C cos(nπ/2) + D sin(nπ/2) dengan total 4 konstanta bebas.</p>
  <ul>
    <li>Latihan: isi baris untuk p(r) = r^4 - 16 = (r-2)(r+2)(r^2+4) (4 konstanta).</li>
    <li>Latihan: cek nilai suku a_0 dari rumus kuartik r^4 - 1 (a_0 = A + B + C).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berhenti pada penulisan bentuk solusi umum tanpa menetapkan nilai numerik konstanta.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan siap pakai bagi pembaca saat mengerjakan Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan faktor kuadratik r^2 + 9 dibaca sebagai pasangan ±3i (ρ = 3, θ = π/2), bukan ditulis keliru sebagai akar kembar +3 dan -3.</p>

  </details>

  <details>
  <summary><h3>D. Pemilihan strategi cepat berdasarkan diskriminan dan uji faktor bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan pohon keputusan ringkas agar pembaca tidak membuang waktu pada metode pemfaktoran yang tidak sesuai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde 2: selalu hitung diskriminan Δ = c_1^2 + 4c_2 terlebih dahulu.</li>
    <li>Orde 3–4: uji r = 1, -1, lalu faktor pembagi c_k memakai Horner.</li>
    <li>Pola khusus tanpa suku tengah: a_n = c_k a_{n-k} langsung diambil akar ke-k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan jalur berbasis struktur polinomial memangkas waktu pencarian akar hingga separuh pada soal ujian (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan pengecekan cepat: cek apakah orde satu/khusus, lalu cek Δ (untuk orde dua) atau uji r = ±1 (untuk orde ≥ 3).</p>
  <ul>
    <li>Uji p(1) = 1 - Σ c_i terlebih dahulu.</li>
    <li>Uji p(-1) sebelum mencoba pembagi yang lebih besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada p(r) = r^3 - 4r^2 + r + 6, uji p(-1) = -1 - 4 - 1 + 6 = 0 langsung memberi akar -1. Faktor sisa r^2 - 5r + 6 = (r - 2)(r - 3) selesai dalam dua baris.</p>
  <ul>
    <li>Latihan: tentukan jalur tercepat untuk r^2 - 2r + 5 = 0 (Δ = -16 &lt; 0, langsung polar).</li>
    <li>Latihan: uji p(1) dan p(-1) untuk r^3 + 2r^2 - r - 2 (keduanya nol!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus kuartik Ferrari atau algoritma numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan tabel klasifikasi ke efisiensi pemecahan masalah nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari langsung mengasumsikan semua polinomial kubik memiliki akar bulat r = 1; selalu uji nilai substitusi dan tulis sisanya secara eksplisit.</p>

  </details>

  <details>
  <summary><h3>E. Rekapitulasi jumlah parameter bebas sama dengan derajat rekursi k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai aturan penghitung parameter sebagai audit cepat setelah menulis solusi umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan fundamental: jumlah konstanta bebas ≡ derajat rekursi k.</li>
    <li>Setiap akar real rangkap t menyumbang t; tiap pasangan kompleks rangkap t menyumbang 2t.</li>
    <li>Jika total parameter ≠ k, pasti ada akar hilang atau salah hitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Fundamental Aljabar menjamin jumlah multiplisitas seluruh akar (real dan kompleks) tepat sama dengan derajat polinomial karakteristik k (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah huruf konstanta (A, B, C, ...) dalam solusi umum Anda dan bandingkan langsung terhadap orde k relasi awal.</p>
  <ul>
    <li>Tandai tiap konstanta unik.</li>
    <li>Pastikan totalnya tepat sama dengan k dan sama dengan banyak syarat awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk rekursi orde 4 dengan p(r) = (r - 2)^2(r^2 + 1), jumlah konstanta dari (A + Bn)2^n + C cos(nπ/2) + D sin(nπ/2) adalah 2 + 2 = 4, cocok persis dengan k = 4.</p>
  <ul>
    <li>Latihan: temukan kekurangan pada kandidat a_n = A·2^n + C cos(nπ/2) untuk p(r) = (r - 2)^2(r^2 + 1) (kurang Bn·2^n dan D sin(nπ/2)).</li>
    <li>Latihan: verifikasi kecocokan parameter pada a_n = 3a_{n-1} - 3a_{n-2} + a_{n-3} (3 konstanta).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada rekursi homogen berkoefisien tetap dengan c_k ≠ 0.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai pengaman sebelum masuk daftar diagnosis kesalahan Bab 11.</p>

  </details>

  <details>
  <summary><h3>F. Lembar periksa pra-hitung sebelum menentukan konstanta awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum daftar periksa 4 butir yang harus dicentang sebelum memulai eliminasi sistem linear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: relasi sudah homogen bentuk kanonik (c_k ≠ 0).</li>
    <li>Cek 2: p(r) bebas salah tanda.</li>
    <li>Cek 3: akar telah diverifikasi dengan Vieta atau substitusi balik.</li>
    <li>Cek 4: total konstanta bebas sama dengan derajat k.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memastikan keempat butir pra-hitung mencegah efek domino di mana satu salah tanda di awal merusak seluruh sistem linear (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai centang mental atau tulisan singkat di tepi lembar kerja sebelum memasukkan angka a_0, a_1, ... .</p>
  <ul>
    <li>Periksa tanda p(r) terhadap relasi asal.</li>
    <li>Pastikan semua akar rangkap sudah memuat pengali n yang benar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 4a_{n-1} - 4a_{n-2}, pra-hitung memverifikasi: (1) homogen c_2 = -4 ≠ 0; (2) p(r) = r^2 - 4r + 4; (3) Δ = 0, r_0 = 2, Vieta 2+2=4, 2·2=4; (4) (A + Bn)2^n memiliki 2 konstanta.</p>
  <ul>
    <li>Latihan: jalankan 4 butir pra-hitung pada a_n = 2a_{n-1} + 3a_{n-2}.</li>
    <li>Latihan: identifikasi butir yang dilanggar bila p(r) ditulis r^2 + 2r + 3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji balik akhir pasca-hitung (Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebagai daftar kendali kualitas menuju Bab 11 (diagnosis kesalahan umum).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Diagnosis Kesalahan Umum Akar Karakteristik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kekeliruan teknis yang paling sering menggagalkan pengerjaan rekursi homogen—mulai dari salah tanda saat membentuk p(r), lupa faktor n pada akar kembar, salah indeks awal, hingga mengabaikan suku hilang. Setiap kesalahan disertai kasus tandingan dan cara koreksi cepat. Rujukan utama bab: <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Kesalahan tanda saat memindahkan suku ke ruas kiri polinomial karakteristik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi dan memperbaiki kesalahan tanda paling lazim ketika mengubah a_n = c_1 a_{n-1} + c_2 a_{n-2} menjadi p(r) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis r^2 + c_1 r + c_2 = 0 alih-alih r^2 - c_1 r - c_2 = 0.</li>
    <li>Dampak fatal: seluruh akar berubah tanda (r menjadi -r).</li>
    <li>Pencegahan: selalu pindahkan dulu suku ke ruas kiri sebelum mengganti a dengan r.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda ekuivalen dengan mengganti r → -r pada persamaan kuadratik, sehingga menukar pertumbuhan stabil menjadi selang-seling tanda (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai jumlah akar r_1 + r_2 terhadap koefisien a_{n-1} di ruas kanan relasi asli.</p>
  <ul>
    <li>Tulis ulang menjadi a_n - c_1 a_{n-1} - c_2 a_{n-2} = 0.</li>
    <li>Cocokkan r_1 + r_2 == c_1 dan r_1 r_2 == -c_2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari a_n = 5a_{n-1} - 6a_{n-2}, penulisan keliru r^2 + 5r - 6 = 0 memberi akar -6 dan 1 (jumlah -5 ≠ 5). Bentuk benar r^2 - 5r + 6 = 0 memberi akar 2 dan 3 (jumlah 5 = c_1).</p>
  <ul>
    <li>Latihan: temukan galat pada persamaan r^2 + 3r + 2 = 0 untuk relasi a_n = 3a_{n-1} + 2a_{n-2} (benar: r^2 - 3r - 2 = 0).</li>
    <li>Latihan: koreksi tanda akar dari r^2 - 6r + 9 = 0 (akar +3 bukan -3).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesalahan transposisi tanda antara relasi asal dan p(r).</p>

  <h4>Keterkaitan</h4>
  <p>Membantu mempercepat pelacakan galat di seluruh latihan Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari membaca langsung koefisien tanpa menuliskan baris sama dengan nol; satu baris ekstra jauh lebih murah daripada mengulang seluruh sistem linear.</p>

  </details>

  <details>
  <summary><h3>B. Mengabaikan faktor n pada kasus akar kembar multiplisitas ≥ 2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kecenderungan menulis basis kembar tanpa faktor pengali n yang membuat sistem linear buntu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan keliru: a_n = A r_0^n + B r_0^n.</li>
    <li>Gejala di sistem linear: baris kedua menjadi kelipatan baris pertama (inkonsisten).</li>
    <li>Koreksi: sisipkan n, n^2, ..., n^{t-1} untuk setiap kemunculan berulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem A + B = a_0 dan A r_0 + B r_0 = a_1 mustahil memiliki solusi bila a_1 ≠ r_0 a_0 karena ruas kiri sama-sama proporsional terhadap A + B (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika dua baris sistem linear tampak identik atau bertentangan (mis. 0 = 2), segera cek ulang diskriminan atau multiplisitas akar.</p>
  <ul>
    <li>Hitung Δ untuk memastikan apakah akar memang kembar.</li>
    <li>Ganti B r_0^n menjadi B n r_0^n dan susun ulang sistem.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 4a_{n-1} - 4a_{n-2} (a_0 = 1, a_1 = 5), bentuk salah A·2^n + B·2^n memberi A + B = 1 dan 2(A + B) = 5 → 2 = 5 (kontradiksi!). Bentuk benar (A + Bn)2^n memberi A = 1 dan 2(1 + B) = 5 → B = 3/2.</p>
  <ul>
    <li>Latihan: diagnosa mengapa sistem untuk a_n = 6a_{n-1} - 9a_{n-2} (a_0=2, a_1=9) menghasilkan 6 = 9.</li>
    <li>Latihan: perbaiki solusi benar (a_n = (2 + n)3^n).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada akar rangkap real; kasus kompleks rangkap tetap memakai aturan serupa.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan di balik Teorema 2 dan Teorema 4 pada Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Mencampur indeks kondisi awal saat menyusun sistem linear konstanta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan memasukkan nilai a_1 sebagai persamaan n = 0 atau sebaliknya saat indeks awal bergeser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal memberi a_1 = 3, a_2 = 7 tetapi penulis keliru menulis A + B = 3.</li>
    <li>Gejala: rumus tampak rapi tetapi meleset pada nilai a_1 dan a_2 saat dicek ulang.</li>
    <li>Koreksi: selalu tulis indeks n di kiri setiap persamaan sistem.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n = 1, basis r_j^n bernilai r_j bukan 1; mencampur indeks menggeser seluruh barisan satu langkah ke kiri atau kanan (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label eksplisit '[n = 1]' dan '[n = 2]' di samping setiap persamaan sebelum memasukkan angka.</p>
  <ul>
    <li>Salin ulang nilai indeks tepat seperti tertulis di soal.</li>
    <li>Substitusikan nilai n tersebut ke pangkat r_j^n tanpa menyingkat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = A·2^n + B·3^n dengan a_1 = 5, a_2 = 13. Salah indeks (menganggap A+B=5, 2A+3B=13) memberi A = 2, B = 3 → cek n = 1: 2(2)+3(3) = 13 ≠ 5. Cara benar: 2A+3B=5, 4A+9B=13 → A = 1, B = 1.</p>
  <ul>
    <li>Latihan: selesaikan a_n = A·(-1)^n + B·2^n bila diketahui a_1 = 3, a_2 = 5 (hasil: A = -1, B = 1).</li>
    <li>Latihan: cek hasil Anda di n = 1 dan n = 2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kesalahan penempatan indeks awal dalam sistem linear.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali disiplin Bab 4C untuk soal berindeks mulai n = 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Biasakan menulis baris 'Untuk n = ...:' sebelum angka apa pun; kebiasaan sederhana ini menghilangkan hampir seluruh salah indeks.</p>

  </details>

  <details>
  <summary><h3>D. Keliru membaca koefisien nol pada suku yang hilang (mis. a_n = 4a_{n-2})</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi jebakan saat suku a_{n-1} tidak tertulis sehingga penulis keliru menulis persamaan derajat satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan klasik: mengubah a_n = 4a_{n-2} menjadi r - 4 = 0 alih-alih r^2 - 4 = 0.</li>
    <li>Dampak: kehilangan akar negatif r_2 = -2 dan kehilangan sifat osilasi.</li>
    <li>Koreksi: selalu isi suku kosong dengan koefisien nol eksplisit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada a_n = 4a_{n-2}, c_1 = 0 dan c_2 = 4, sehingga p(r) = r^2 - 0·r - 4 = (r - 2)(r + 2) memiliki dua akar berlawanan tanda (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih indeks maksimum dan minimum untuk memastikan derajat polinomial karakteristik tidak menciut.</p>
  <ul>
    <li>Tulis ulang a_n = 0·a_{n-1} + 4a_{n-2}.</li>
    <li>Konfirmasi derajat p(r) = 2 dan banyak akar (termasuk kompleks/negatif) = 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 4a_{n-2} dengan a_0 = 1, a_1 = 0 memberi solusi benar a_n = (1/2)2^n + (1/2)(-2)^n (barisan: 1, 0, 4, 0, 16, ...). Mengira akarnya hanya r = 2 menghasilkan 2^n (salah di n = 1).</p>
  <ul>
    <li>Latihan: tulis persamaan karakteristik benar untuk a_n = 27a_{n-3} (r^3 - 27 = 0, satu real + dua kompleks).</li>
    <li>Latihan: cari solusi real a_n = 9a_{n-2} dengan a_0 = 0, a_1 = 6 (a_n = 3^n - (-3)^n).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada suku dalam hilang (c_1 = 0 atau c_2 = 0 pada orde tiga).</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi kasus osilasi Bab 6 dan kubik murni Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Ingat aturan emas: jarak indeks terbesar ke terkecil menentukan derajat p(r), bukan jumlah suku yang tertulis di layar.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa koreksi cepat berbasis substitusi dua suku berikutnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan prosedur diagnostik 3 menit untuk menemukan akar masalah ketika solusi akhir tidak cocok dengan soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika a_0, a_1 cocok tapi a_2 meleset: kesalahan ada pada akar karakteristik atau faktor n.</li>
    <li>Jika a_0 atau a_1 sudah meleset: kesalahan ada pada sistem linear konstanta atau indeks.</li>
    <li>Jika a_2 cocok tapi a_3 meleset: kemungkinan kesalahan aritmatika kebetulan atau salah akar orde tiga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan lokasi indeks pertama yang tidak cocok langsung mengisolasi apakah galat berada di tahap aljabar akar atau tahap eliminasi konstanta (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan uji balik secara berurutan dari indeks terkecil ke terbesar dan berhenti tepat pada ketidakcocokan pertama.</p>
  <ul>
    <li>Uji syarat awal dulu (isolasi galat konstanta).</li>
    <li>Uji suku a_k dan a_{k+1} berikutnya (isolasi galat akar/tanda).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh diagnosa: kandidat a_n = 3^n + 1 untuk a_n = 5a_{n-1} - 6a_{n-2} (a_0 = 2, a_1 = 4). Cek n = 0 → 2 (cocok); n = 1 → 4 (cocok); n = 2 → rumus 10, rekursi 5(4)-6(2) = 8 (meleset!). Kesimpulan cepat: r_2 = 1 salah (seharusnya r_2 = 2; dari a_0 = 2 dan a_1 = 4 diperoleh A = 2 dan B = 0, yaitu a_n = 2^{n+1}).</p>
  <ul>
    <li>Latihan: diagnosa kesalahan pertama pada a_n = 2^n + n·2^n untuk a_n = 4a_{n-1} - 4a_{n-2} (a_0=1, a_1=3) (meleset di n=1: rumus 4 vs soal 3 → salah konstanta B).</li>
    <li>Latihan: perbaiki B menjadi 1/2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai panduan perbaikan cepat untuk pengerjaan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan membekali pembaca sebelum memasuki paket latihan intensif Bab 12.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur: Akar Real Berbeda</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi paket latihan bertingkat khusus rekursi homogen berakar real berbeda—mulai dari orde dua bulat, orde tiga kubik, hingga akar irasional kuadratik. Setiap soal dilengkapi arahan langkah dan pembahasan kunci eksak beserta uji balik. Rujukan utama bab: <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Paket soal orde dua dengan akar bulat positif dan negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kelancaran pemfaktoran dan penentuan konstanta untuk tiga variasi soal orde dua berakar bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal A1: dua akar positif (a_n = 7a_{n-1} - 12a_{n-2}).</li>
    <li>Soal A2: satu positif, satu negatif (a_n = 2a_{n-1} + 8a_{n-2}).</li>
    <li>Soal A3: dua akar negatif (a_n = -5a_{n-1} - 6a_{n-2}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh soal memiliki diskriminan Δ &gt; 0 yang merupakan kuadrat sempurna sehingga akar-akarnya berupa bilangan bulat bersih (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan tiap soal dengan empat tahap standar: bentuk p(r), cari akar, susun sistem (A, B), dan cek nilai a_2.</p>
  <ul>
    <li>A1: a_0 = 2, a_1 = 7.</li>
    <li>A2: a_0 = 3, a_1 = 6.</li>
    <li>A3: a_0 = 1, a_1 = -1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci A1: akar 3, 4; A + B = 2, 3A + 4B = 7 → A = 1, B = 1, a_n = 3^n + 4^n (cek a_2 = 25; rekursi 7·7 - 12·2 = 25). Kunci A2: akar 4, -2; a_n = 2·4^n + (-2)^n (cek a_2 = 36; rekursi 2·6 + 8·3 = 36).</p>
  <ul>
    <li>Selesaikan Soal A3 secara mandiri (akar -2, -3; petunjuk: A = 2, B = -1, cek a_2 = -1).</li>
    <li>Uji apakah nilai a_3 pada A3 sesuai rekursi (a_3 = -5(-1) - 6(-1) = 11).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi seluruh soal pada akar bulat berbeda untuk membangun refleks aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran sebelum meningkat ke soal orde tiga di Subbab 12B.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal orde tiga dengan pemfaktoran kubik bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema akar rasional dan eliminasi Gauss ringkas pada rekursi homogen berderajat tiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal B1: a_n = 2a_{n-1} + a_{n-2} - 2a_{n-3} (a_0 = 1, a_1 = 0, a_2 = 4).</li>
    <li>Soal B2: a_n = 4a_{n-1} - a_{n-2} - 6a_{n-3} (a_0 = 3, a_1 = 4, a_2 = 14).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji p(1) dan p(-1) langsung memisahkan satu faktor linear sehingga sisa polinomial berderajat dua (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan p(r) secara bertahap, tulis sistem 3×3, lalu eliminasi A dari baris dua dan tiga.</p>
  <ul>
    <li>Pastikan total konstanta sama dengan 3.</li>
    <li>Cek hasil akhir di n = 3 dan n = 4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci B1: p(r) = (r - 1)(r + 1)(r - 2). Sistem A+B+C=1, A-B+2C=0, A+B+4C=4 memberi 3C = 3 setelah mengurangi (1) dari (3), sehingga C = 1, B = 1, dan A = -1. Cek n=2: -1+1+4=4; rekursi n=3: 2(4)+0-2(1)=6; rumus n=3: -1-1+8=6.</p>
  <ul>
    <li>Selesaikan Soal B2 (akar -1, 2, 3; kunci: A = 1, B = 1, C = 1, cek a_2 = 1 + 4 + 9 = 14).</li>
    <li>Hitung a_3 pada B2 dengan dua cara (hasil: 34).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kubik dengan tiga akar bulat berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan penerapan langsung teknik Bab 7A–E.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal berakar irasional kuadratik (selain Fibonacci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pembaca menyelesaikan akar bentuk p ± √q tanpa pembulatan desimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal C1: a_n = 2a_{n-1} + 2a_{n-2} (akar 1 ± √3).</li>
    <li>Soal C2: a_n = 4a_{n-1} - a_{n-2} (akar 2 ± √3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila diskriminan positif tetapi bukan kuadrat sempurna, rumus kuadratik menghasilkan akar real irasional yang tetap sah membentuk solusi umum (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan bentuk akar eksak sepanjang penyelesaian sistem linear dan evaluasi suku kecil.</p>
  <ul>
    <li>C1: a_0 = 2, a_1 = 2.</li>
    <li>C2: a_0 = 2, a_1 = 4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci C1: r = 1 ± √3. Sistem A+B=2 dan A(1+√3)+B(1-√3)=2 memberi A = 1, B = 1 → a_n = (1+√3)^n + (1-√3)^n. Cek n = 2: (4+2√3)+(4-2√3) = 8; rekursi 2(2)+2(2) = 8.</p>
  <ul>
    <li>Selesaikan Soal C2 (a_n = (2+√3)^n + (2-√3)^n; cek a_2 = 14).</li>
    <li>Evaluasi a_3 pada C1 (rekursi: 2·8 + 2·2 = 20).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sengaja memakai syarat awal simetris agar latihan terfokus pada aljabar konjugat; varian tak simetris telah dicontohkan oleh Binet di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat generalisasi dari pola khusus Fibonacci ke keluarga Lucas dan rekursi kuadratik umum.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan ringkas bertahap dengan kunci konstanta eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan ringkasan langkah antara untuk memvalidasi pekerjaan mandiri pembaca pada seluruh soal Subbab 12A–C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi ulang A3: sistem A+B=1, -2A-3B=-1 → kalikan (1) dgn 2: 2A+2B=2; jumlahkan: -B=1 → B=-1, A=2.</li>
    <li>Verifikasi ulang B2: a_n = (-1)^n + 2^n + 3^n; cek n=3: -1+8+27 = 34 (rekursi: 4(14)-4-6(3)=56-4-18=34).</li>
    <li>Ringkasan sifat simetri pada C1 dan C2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencantumkan langkah perantara eliminasi mencegah pembaca sekadar mencocokkan angka akhir tanpa mengaudit aljabarnya (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap baris hitungan mandiri Anda terhadap kunci perantara ini.</p>
  <ul>
    <li>Cocokkan p(r) dan akar terlebih dahulu.</li>
    <li>Cocokkan nilai konstanta sebelum memeriksa tabel suku awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit A3: a_n = 2(-2)^n - (-3)^n. n = 0 → 2 - 1 = 1; n = 1 → -4 + 3 = -1; n = 2 → 8 - 9 = -1; n = 3 → -16 + 27 = 11 (rekursi: -5(-1)-6(-1) = 11).</p>
  <ul>
    <li>Periksa ulang tanda pangkat negatif pada n = 4 untuk A3 (rumus: 32 - 81 = -49; rekursi: -5(11)-6(-1) = -49).</li>
    <li>Perbaiki bila ada langkah substitusi Anda yang berbeda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum pembahasan soal yang disajikan pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas pembelajaran mandiri sebelum lanjut ke catatan verifikasi cepat Subbab 12E.</p>

  </details>

  <details>
  <summary><h3>E. Catatan pola verifikasi cepat menggunakan a_2, a_3, dan a_4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pola aritmatika mudah untuk memverifikasi solusi berakar real berbeda tanpa kalkulator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manfaatkan nilai n kecil secara berurutan.</li>
    <li>Gunakan sifat paritas genap/ganjil pada akar negatif.</li>
    <li>Untuk akar irasional simetris, perhatikan suku akar selalu saling hapus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi berbasis tiga suku berturut-turut (a_2, a_3, a_4) hampir pasti menangkap kesalahan tanda, konstanta, maupun faktor akar (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah pertumbuhan rasio a_4/a_3 sudah mulai mendekati akar terbesar |r_max|.</p>
  <ul>
    <li>Bandingkan magnitudo a_4 terhadap r_max · a_3.</li>
    <li>Catat tanda selang-seling bila akar dominan bernilai negatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pada A3 (akar dominan -3): a_2 = -1, a_3 = 11, a_4 = -49. Tanda bergantian (+, -, +, -) dan rasio |-49/11| ≈ 4,45 mulai bergerak turun mendekati |-3| = 3.</p>
  <ul>
    <li>Hitung rasio a_4/a_3 pada B2 (a_3 = 34, a_4 = 1 + 16 + 81 = 98; rasio ≈ 2,88 → mendekati akar terbesar 3).</li>
    <li>Catat satu simpulan pola tanda untuk tiap soal A1–C2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengamatan rasio ini bersifat pengantar kualitatif; analisis limit dibahas tuntas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantar pembaca ke latihan akar kembar pada Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur: Akar Kembar dan Campuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih ketelitian pada kasus akar rangkap dua, akar rangkap tiga, dan polinomial campuran tanpa petunjuk awal. Seluruh latihan menuntut pemeriksaan diskriminan, penempatan pengali pangkat n yang tepat, serta verifikasi lima suku pertama. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://www.surendranathcollege.ac.in/uploads/1752570686_RUMA_MISTRYLinearRecurrenceRelationswithconstantCoefficientsandtheirSolutions2021-03-03RecurrenceRelation-Rosen.pdf">Surendranath College (2021)</a>.</p>

  <details>
  <summary><h3>A. Paket soal orde dua dengan diskriminan nol (akar kembar ganda)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memantapkan penyelesaian relasi orde dua berakar kembar positif maupun negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal A1: a_n = 8a_{n-1} - 16a_{n-2} (a_0 = 2, a_1 = 4).</li>
    <li>Soal A2: a_n = -6a_{n-1} - 9a_{n-2} (a_0 = 1, a_1 = 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua soal memenuhi Δ = c_1^2 + 4c_2 = 0 sehingga memakai bentuk (A + Bn)r_0^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δ, temukan r_0 = c_1/2, tetapkan A = a_0, lalu cari B dari a_1.</p>
  <ul>
    <li>A1: cek Δ = 64 - 64 = 0, r_0 = 4.</li>
    <li>A2: cek Δ = 36 - 36 = 0, r_0 = -3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci A1: A = 2, 4(2 + B) = 4 → B = -1, solusi a_n = (2 - n)4^n. Cek n = 2: 0 (rekursi: 8·4 - 16·2 = 0). Kunci A2: A = 1, -3(1 + B) = 0 → B = -1, solusi a_n = (1 - n)(-3)^n. Cek n = 2: -9 (rekursi: -6·0 - 9·1 = -9).</p>
  <ul>
    <li>Hitung a_3 untuk A1 (rumus: -64; rekursi: 8·0 - 16·4 = -64).</li>
    <li>Hitung a_3 untuk A2 (rumus: 54; rekursi: -6(-9) - 9·0 = 54).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada akar kembar orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi paket kubik rangkap di Subbab 13B dan 13C.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan lupa bahwa tanda minus pada r_0 = -3 membalik tanda di setiap n ganjil; kurung (-3)^n wajib dipertahankan.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal orde tiga dengan akar rangkap dua dan satu akar tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan relasi kubik yang memiliki satu faktor kuadrat sempurna dan satu faktor linear berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal B1: p(r) = (r - 1)^2 (r - 3) atau a_n = 5a_{n-1} - 7a_{n-2} + 3a_{n-3}.</li>
    <li>Penentuan konstanta untuk syarat awal a_0 = 2, a_1 = 3, a_2 = 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi umum berbentuk a_n = (A + Bn)r_1^n + C r_2^n dengan tepat tiga konstanta bebas (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pengali n hanya menempel pada akar rangkap (r_1 = 1), bukan pada akar tunggal (r_2 = 3).</p>
  <ul>
    <li>Susun sistem linear dari n = 0, 1, 2.</li>
    <li>Eliminasi A terlebih dahulu memakai persamaan pertama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci B1: a_n = A + Bn + C·3^n. Dari a_0=2: A+C=2; a_1=3: A+B+3C=3; a_2=8: A+2B+9C=8. Kurangkan (1) dari (2): B+2C=1; (1) dari (3): 2B+8C=6 → B+4C=3. Selisih memberi 2C=2 → C=1, B=-1, A=1. Solusi: a_n = 1 - n + 3^n. Cek n=3: 1-3+27 = 25; rekursi: 5(8)-7(3)+3(2)=40-21+6=25.</p>
  <ul>
    <li>Selesaikan versi baru dengan a_0 = 1, a_1 = 4, a_2 = 11 (kunci: A = 0, B = 1, C = 1).</li>
    <li>Uji suku a_3 untuk versi baru (hasil: 30).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kombinasi satu tunggal dan satu kembar ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan materi Bab 7C dalam bentuk latihan mandiri.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering ialah menempatkan pengali n pada suku C·3^n karena terburu-buru; cek kembali faktor pangkat (r - 1)^2.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal orde tiga dengan akar rangkap tiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan relasi kubik yang polinomial karakteristiknya merupakan pangkat tiga sempurna (r - r_0)^3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi contoh: a_n = 6a_{n-1} - 12a_{n-2} + 8a_{n-3} dengan p(r) = (r - 2)^3.</li>
    <li>Bentuk solusi umum: a_n = (A + Bn + Cn^2)2^n.</li>
    <li>Pemecahan sistem untuk syarat awal a_0 = 1, a_1 = 4, a_2 = 20.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar r_0 = 2 bermultiplisitas 3 memerlukan pangkat n sampai derajat 3 - 1 = 2 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n = 0, 1, 2 untuk mendapatkan sistem linear bagi (A, B, C).</p>
  <ul>
    <li>n = 0 langsung memberi A = a_0.</li>
    <li>Bagi persamaan n = 1 dengan r_0 dan persamaan n = 2 dengan r_0^2 untuk menyederhanakan koefisien.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: A = 1. n = 1: 2(1+B+C) = 4 → B+C = 1. n = 2: 4(1+2B+4C) = 20 → 1+2B+4C = 5 → 2B+4C = 4 → B+2C = 2. Selisih memberi C = 1, B = 0. Solusi: a_n = (1 + n^2)2^n. Cek n = 3: (1+9)·8 = 80; rekursi: 6(20)-12(4)+8(1) = 120-48+8 = 80.</p>
  <ul>
    <li>Selesaikan relasi sama dengan a_0 = 0, a_1 = 2, a_2 = 8 (a_n = n·2^n).</li>
    <li>Cek a_4 pada contoh utama (rumus: 17·16 = 272).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akar rangkap empat atau lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Teorema 4 dari Bab 5D.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan bertahap sistem konstanta dan penyederhanaan pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan pemeriksaan langkah eliminasi saat konstanta pada soal akar kembar menghasilkan pecahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus pecahan dari a_n = 4a_{n-1} - 4a_{n-2} dengan a_0 = 2, a_1 = 5.</li>
    <li>Faktorisasi keluaran 1/2 untuk kerapian rumus akhir.</li>
    <li>Uji pembulatan otomatis: n ≥ 0 selalu bulat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien pecahan tidak mengubah sifat kebulatan barisan selama syarat awal dan koefisien rekursi bulat (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik penyebut persekutuan keluar ke depan atau gabungkan ke pangkat dua (2^{n-1}) bila rapi.</p>
  <ul>
    <li>A = 2; 2(2 + B) = 5 → B = 1/2.</li>
    <li>Tulis a_n = (2 + n/2)2^n = (4 + n)2^{n-1}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek a_n = (4 + n)2^{n-1}: n = 0 → 4·(1/2) = 2; n = 1 → 5·1 = 5; n = 2 → 6·2 = 12 (rekursi: 4·5 - 4·2 = 12); n = 3 → 7·4 = 28 (rekursi: 4·12 - 4·5 = 28).</p>
  <ul>
    <li>Sederhanakan a_n = (1 + (3/2)n)2^n menjadi bentuk bebas pecahan ((2 + 3n)2^{n-1}).</li>
    <li>Uji nilai pada n = 0 dan n = 2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyederhanaan eksponen bilangan pokok dua dan tiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterbacaan rumus akhir pada studi kasus Bab 14 dan Bab 18.</p>

  </details>

  <details>
  <summary><h3>E. Latihan campuran: identifikasi jenis akar tanpa petunjuk awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketajaman klasifikasi cepat terhadap empat relasi acak tanpa diberi tahu apakah akarnya berbeda, kembar, atau kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi 1: a_n = 6a_{n-1} - 9a_{n-2} (kembar).</li>
    <li>Relasi 2: a_n = 2a_{n-1} - 5a_{n-2} (kompleks).</li>
    <li>Relasi 3: a_n = 3a_{n-1} + 10a_{n-2} (real berbeda).</li>
    <li>Relasi 4: a_n = -a_{n-2} (kompleks stabil).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi awal yang akurat via Δ = c_1^2 + 4c_2 menghemat waktu dan mencegah penerapan bentuk solusi yang keliru (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan tiap relasi terlebih dahulu, lalu pasangkan dengan templat solusi umum dari Bab 10.</p>
  <ul>
    <li>R1: Δ = 36 - 36 = 0.</li>
    <li>R2: Δ = 4 - 20 = -16 &lt; 0.</li>
    <li>R3: Δ = 9 + 40 = 49 &gt; 0.</li>
    <li>R4: Δ = 0 - 4 = -4 &lt; 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil pemetaan: R1 → (A + Bn)3^n; R2 → (√5)^n(C cos nθ + D sin nθ) dengan cos θ = 1/√5; R3 → A·5^n + B(-2)^n; R4 → C cos(nπ/2) + D sin(nπ/2).</p>
  <ul>
    <li>Tambahkan klasifikasi untuk a_n = 4a_{n-1} - 4a_{n-2} (Δ = 0, kembar).</li>
    <li>Tambahkan klasifikasi untuk a_n = 2a_{n-1} + 3a_{n-2} (Δ = 16 &gt; 0, real berbeda).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan klasifikasi jenis akar dan penulisan bentuk umum.</p>

  <h4>Keterkaitan</h4>
  <p>Mengevaluasi penguasaan materi lintas Bab 3, Bab 5, Bab 6, dan Bab 10.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi tabel nilai lima suku pertama terhadap bentuk tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi keakuratan rumus-rumus akar kembar dengan menyusun tabel perbandingan n = 0 hingga n = 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib: n, Iterasi Rekursi, Rumus Tertutup, Status (Cocok/Beda).</li>
    <li>Pemastian selisih nol pada seluruh lima baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengecek hingga n = 4 penting pada akar kembar dan kubik karena kesalahan suku n^2 baru terlihat jelas saat indeks ≥ 3 (Surendranath College, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung seluruh lima baris kolom rekursi terlebih dahulu secara terpisah sebelum mengevaluasi kolom rumus.</p>
  <ul>
    <li>Jangan menyalin nilai dari kolom kiri ke kolom kanan.</li>
    <li>Hitung selisih (Rekursi - Rumus) pada setiap baris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi C1 a_n = (1 + n^2)2^n: n=0: 1 vs 1; n=1: 4 vs 4; n=2: 20 vs 20; n=3: 80 vs 80; n=4: rekursi 6(80)-12(20)+8(4) = 480-240+32 = 272 vs rumus (1+16)·16 = 272. Semua cocok.</p>
  <ul>
    <li>Buat tabel lima baris serupa untuk Soal A2 a_n = (1 - n)(-3)^n (nilai: 1, 0, -9, 54, -243).</li>
    <li>Periksa konsistensi tanda pada n = 4.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tabel terbatas lima suku awal sebagai uji cepat harian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka aplikasi soal cerita di Bab 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pemodelan Soal Cerita Pertumbuhan Dua Tahap</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario pertumbuhan populasi atau tahapan diskrit berorde dua dari kalimat verbal ke relasi rekursi homogen, menyelesaikannya dengan akar karakteristik, dan menafsirkan makna fisis konstanta serta sensitivitas parameternya. Rujukan utama bab: <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Menerjemahkan aturan kelahiran dan pematangan menjadi rekursi orde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah deskripsi verbal pertumbuhan dua tahap menjadi persamaan matematis a_n = c_1 a_{n-1} + c_2 a_{n-2}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap individu dewasa (umur ≥ 2 periode) menghasilkan r individu baru tiap periode.</li>
    <li>Setiap individu bertahan hidup dengan proporsi s atau seluruhnya hidup tanpa kematian (model ideal).</li>
    <li>Total populasi n = populasi periode lalu + kelahiran baru dari populasi dua periode lalu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tiap pasangan dewasa (umur ≥ 2 bulan) melahirkan b pasangan baru tiap bulan tanpa kematian, maka P_n = P_{n-1} + b P_{n-2} (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kalimat aturan dalam bentuk tabel generasi sebelum merakit persamaan rekursi.</p>
  <ul>
    <li>Pisahkan penyumbang dari periode n - 1 (tetap hidup).</li>
    <li>Tambahkan penyumbang dari periode n - 2 (sudah cukup umur untuk bereproduksi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koloni kelinci di mana tiap pasangan dewasa (umur ≥ 2 bulan) melahirkan 2 pasangan baru setiap bulan memberi P_n = P_{n-1} + 2P_{n-2} (c_1 = 1, c_2 = 2).</p>
  <ul>
    <li>Latihan: susun rekursi jika tiap pasangan dewasa melahirkan 3 pasangan baru per bulan (P_n = P_{n-1} + 3P_{n-2}).</li>
    <li>Latihan: sebutkan nilai b yang memulihkan barisan Fibonacci klasik (b = 1).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan skenario reproduksi homogen tanpa migrasi konstan dari luar (migrasi konstan masuk Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan persamaan kerja bagi Subbab 14B dan 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering adalah mengalikan laju kelahiran b dengan P_{n-1} alih-alih P_{n-2}, padahal individu yang baru lahir satu bulan lalu belum dewasa.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan variabel keadaan, satuan waktu, dan kondisi awal a_0, a_1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan arti P_0 dan P_1 secara konsisten sehingga satuan waktu tidak meleset satu periode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P_0 menyatakan populasi pada saat awal pengamatan (t = 0).</li>
    <li>P_1 menyatakan populasi tepat satu satuan waktu setelah t = 0.</li>
    <li>Pastikan satuannya konsisten (jumlah pasangan vs jumlah individu).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi variabel keadaan yang presisi mencegah perbedaan satu langkah antara indeks n dan waktu kalender (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kalimat definisi: 'Misalkan P_n adalah total ... pada akhir bulan ke-n untuk n ≥ 0.'</p>
  <ul>
    <li>Catat kondisi awal pada bulan ke-0 dan ke-1 secara eksplisit.</li>
    <li>Pastikan apakah bayi baru lahir pada t = 0 belum melahirkan pada t = 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dimulai 1 pasangan baru lahir di t = 0 (P_0 = 1), maka pada t = 1 ia belum dewasa sehingga P_1 = 1. Baru pada t = 2 pasangan itu melahirkan b = 2 pasangan baru sehingga P_2 = 1 + 2(1) = 3.</p>
  <ul>
    <li>Latihan: hitung P_3 pada contoh di atas (P_3 = 3 + 2(1) = 5).</li>
    <li>Latihan: ubah jika t = 0 berisi 1 pasangan dewasa: P_0 = 1, P_1 = 3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menekankan ketepatan satuan dan indeks waktu awal.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai masukan kondisi awal di Subbab 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur data dalam satuan 'pasangan' untuk P_0 dengan satuan 'ekor' untuk laju kelahiran.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan model populasi dua tahap dengan akar karakteristik real</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode Bab 3 dan Bab 4 untuk memperoleh rumus tertutup populasi P_n pada model P_n = P_{n-1} + 2P_{n-2}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik: r^2 - r - 2 = (r - 2)(r + 1) = 0.</li>
    <li>Akar real bersih: r_1 = 2 dan r_2 = -1.</li>
    <li>Penetapan konstanta dari P_0 = 1, P_1 = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari P_n = A·2^n + B(-1)^n dengan P_0 = 1, P_1 = 1 diperoleh A + B = 1 dan 2A - B = 1 → 3A = 2 → A = 2/3, B = 1/3 (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung akar, susun sistem dua konstanta, lalu uji rumus terhadap P_2 = 3 dan P_3 = 5.</p>
  <ul>
    <li>Jumlahkan kedua persamaan untuk langsung mengeliminasi B.</li>
    <li>Hitung B = 1 - A = 1/3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumus tertutup: P_n = (2/3)2^n + (1/3)(-1)^n. Uji n = 2: (2/3)(4) + (1/3)(1) = 9/3 = 3. Uji n = 3: (2/3)(8) + (1/3)(-1) = 15/3 = 5. Uji n = 4: (2/3)(16) + (1/3)(1) = 33/3 = 11 (rekursi: 5 + 2·3 = 11).</p>
  <ul>
    <li>Latihan: selesaikan model sama bila dimulai dari 1 pasangan dewasa (P_0 = 1, P_1 = 3 → A = 4/3, B = -1/3).</li>
    <li>Latihan: hitung P_5 pada contoh utama (hasil: 21).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model laju kelahiran bulat b = 2 yang menghasilkan akar rasional rapi.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar interpretasi makna biologis pada Subbab 14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Meski memuat pecahan 2/3 dan 1/3, hasil P_n dijamin selalu bilangan bulat untuk setiap n ≥ 0 karena sifat akar karakteristik.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan konstanta eksak dan rasio pertumbuhan tiap langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami apa arti praktis akar r_1 = 2 dan r_2 = -1 dalam model pertumbuhan jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar positif dominan r_1 = 2 berarti populasi berlipat ganda tiap periode pada jangka panjang.</li>
    <li>Suku (1/3)(-1)^n hanyalah riak osilasi sementara yang efeknya lenyap dibanding 2^n.</li>
    <li>Pada n = 10, suku dominan menyumbang lebih dari 99,9% total populasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pertumbuhan P_{n+1}/P_n berkonvergensi menuju akar dominan r_1 = 2 dengan kecepatan sebanding (|-1|/2)^n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai absolut kedua suku pada n = 4 dan n = 10 untuk melihat dominasi akar terbesar.</p>
  <ul>
    <li>Evaluasi suku pertama (2/3)2^n.</li>
    <li>Evaluasi suku kedua (1/3)(-1)^n dan hitung rasio keduanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh n = 10: suku dominan = (2/3)(1024) = 682,67 sedangkan suku osilasi = +0,33. Total P_{10} = 683 pasangan. Tepat pada n = 10, riak awal hanya 0,05% dari populasi!</p>
  <ul>
    <li>Latihan: hitung P_{10}/P_9 (P_9 = 341 → 683/341 ≈ 2,0029).</li>
    <li>Latihan: tafsirkan mengapa konstanta A tidak bergantung pada n.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daya dukung lingkungan atau batas kapasitas logistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar nyata analisis akar dominan pada Bab 16.</p>

  </details>

  <details>
  <summary><h3>E. Uji sensitivitas perubahan rasio reproduksi terhadap jenis akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati bagaimana perubahan parameter kelahiran b atau kematian mengubah diskriminan Δ = 1 + 4b dan laju pertumbuhan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk setiap b &gt; 0, diskriminan 1 + 4b &gt; 1 sehingga selalu muncul dua akar real berbeda.</li>
    <li>Untuk b kecil (b = 1), akar dominan φ ≈ 1,618; untuk b = 2 menjadi 2,000; untuk b = 6 menjadi 3,000.</li>
    <li>Jika model menyertakan kematian alami sehingga koefisien negatif, diskriminan dapat menyentuh 0 atau negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar positif dominan dari P_n = P_{n-1} + b P_{n-2} adalah r_1(b) = (1 + √(1 + 4b))/2, yang naik secara monoton terhadap b (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai r_1(b) pada beberapa skenario parameter b untuk menilai sensitivitas populasi.</p>
  <ul>
    <li>Hitung √(1 + 4b) untuk b = 1, 2, 6.</li>
    <li>Amati apakah peningkatan b tiga kali lipat (2 → 6) melipatgandakan akar dominan tiga kali lipat (tidak, hanya dari 2 ke 3).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sensitivitas: menaikkan b dari 1 menjadi 2 menambah akar dominan +0,382 (+23,6%). Menaikkan b dari 2 menjadi 6 hanya menaikkan r_1 dari 2 menjadi 3 (+50%).</p>
  <ul>
    <li>Latihan: hitung akar dominan bila b = 12 (r_1 = (1 + 7)/2 = 4).</li>
    <li>Latihan: sebutkan nilai b negatif (secara matematis) yang menghasilkan akar kembar (b = -1/4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas aljabar sederhana tanpa diferensiasi parsial.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan melengkapi kesiapan menuju protokol verifikasi Bab 15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Verifikasi Solusi dengan Suku Awal dan Rekursi</h2></summary>

<p><strong>Catatan:</strong> Setiap solusi tertutup wajib dibuktikan kembali secara menyeluruh sebelum dinyatakan selesai. Bab ini meresmikan empat lapis verifikasi—syarat awal, komputasi suku lanjutan, substitusi simbolik balik untuk sembarang n, dan pelacakan titik salah. Rujukan utama bab: <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>; <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>.</p>

  <details>
  <summary><h3>A. Uji substitusi langsung ke seluruh syarat awal a_0, ..., a_{k-1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi bahwa rumus tertutup mereproduksi persis k nilai awal yang ditetapkan soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada setiap indeks awal tanpa melompat satu pun.</li>
    <li>Wajib dilakukan dengan nilai eksak pecahan/akar sebelum desimal.</li>
    <li>Kegagalan di tahap ini berarti kesalahan terjadi saat menyelesaikan sistem konstanta.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pertama uji balik menjamin rumus tertutup memenuhi titik pangkal induksi P(0), ..., P(k - 1) (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n = 0, 1, ..., k - 1 satu per satu ke rumus akhir lalu bandingkan dengan data soal.</p>
  <ul>
    <li>Tulis hasil evaluasi di baris terpisah untuk setiap indeks.</li>
    <li>Pastikan seluruh selisih bernilai tepat nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 2·3^n - 2^n dengan syarat awal a_0 = 1, a_1 = 4: uji n = 0 → 2(1) - 1 = 1 (cocok); uji n = 1 → 2(3) - 2 = 4 (cocok).</p>
  <ul>
    <li>Latihan: uji apakah a_n = (1 + n)2^n memenuhi a_0 = 1, a_1 = 4 (ya).</li>
    <li>Latihan: cek apakah a_n = 3^n + 1 memenuhi a_0 = 2, a_1 = 5 (salah di n = 1: 4 ≠ 5).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tahap syarat awal perlu tetapi belum cukup untuk membuktikan kebenaran relasi rekursi.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan langsung oleh uji suku lanjutan di Subbab 15B.</p>

  </details>

  <details>
  <summary><h3>B. Uji komputasi minimal dua suku lanjutan a_k dan a_{k+1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan nilai numerik rumus tertutup terhadap iterasi rekursi pada minimal dua indeks pasca-awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung a_k dan a_{k+1} secara independen lewat dua jalur.</li>
    <li>Menangkap kesalahan akar karakteristik yang mungkin kebetulan cocok di syarat awal.</li>
    <li>Memperkuat keyakinan sebelum melakukan pembuktian aljabar penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kecocokan pada a_k dan a_{k+1} secara bersama-sama mengonfirmasi bahwa dinamika pergeseran rumus sudah selaras dengan rekursi (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sembunyikan rumus tertutup saat menghitung a_k dan a_{k+1} lewat relasi rekursi agar tidak terjadi bias konfirmasi.</p>
  <ul>
    <li>Hitung a_k dari rekursi dan dari rumus.</li>
    <li>Lakukan hal serupa untuk a_{k+1} dan cocokkan keduanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk a_n = 5a_{n-1} - 6a_{n-2} (a_0 = 1, a_1 = 4), kandidat a_n = 2·3^n - 2^n memberi a_2 = 18 - 4 = 14 (rekursi: 5·4 - 6·1 = 14) dan a_3 = 54 - 8 = 46 (rekursi: 5·14 - 6·4 = 70 - 24 = 46). Cocok ganda!</p>
  <ul>
    <li>Latihan: uji a_2 dan a_3 untuk a_n = (1 + n)2^n terhadap a_n = 4a_{n-1} - 4a_{n-2} (a_2 = 12, a_3 = 32; cocok).</li>
    <li>Latihan: cari alasan mengapa a_2 saja kadang masih bisa kebetulan cocok pada satu kasus khusus.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Uji numerik finit melengkapi bukti simbolik, tidak menggantikannya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan menuju substitusi simbolik umum pada Subbab 15C.</p>

  </details>

  <details>
  <summary><h3>C. Uji substitusi aljabar balik ke persamaan rekursi untuk sembarang n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara deduktif (induksi kuat) bahwa rumus tertutup memenuhi relasi rekursi untuk setiap n ≥ k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi ekspresi rumus untuk a_{n-1}, ..., a_{n-k} ke ruas kanan.</li>
    <li>Pengelompokan ulang koefisien tiap basis (mis. 3^{n-2} dan 2^{n-2}).</li>
    <li>Penyederhanaan eksak hingga identik dengan ekspresi a_n di ruas kiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi simbolik bersama syarat awal membentuk bukti induksi kuat penuh yang berlaku untuk semua bilangan asli n ≥ 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan keluar pangkat terkecil (seperti r^{n-2}) dari tiap suku agar koefisien kuadratik mudah disederhanakan.</p>
  <ul>
    <li>Tulis ruas kanan 5a_{n-1} - 6a_{n-2} memakai rumus kandidat.</li>
    <li>Gabungkan suku sejenis dan buktikan tepat sama dengan a_n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada a_n = 2·3^n - 2^n, ruas kanan 5(2·3^{n-1} - 2^{n-1}) - 6(2·3^{n-2} - 2^{n-2}) = 2(15 - 6)3^{n-2} - (10 - 6)2^{n-2} = 2(9)3^{n-2} - (4)2^{n-2} = 2·3^n - 2^n = a_n.</p>
  <ul>
    <li>Latihan: buktikan secara simbolik a_n = (1 + n)2^n memenuhi a_n = 4a_{n-1} - 4a_{n-2}.</li>
    <li>Latihan: buktikan a_n = cos(nπ/2) memenuhi a_n = -a_{n-2}.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuktian aljabar balik langsung bagi solusi homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pembuktian tertinggi yang membedakan solusi pasti dari sekadar tebakan pola.</p>

  </details>

  <details>
  <summary><h3>D. Penyusunan tabel pembanding antara iterasi rekursif dan rumus tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil verifikasi dalam format tabel ringkas empat kolom yang mudah diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom n, Nilai Rekursif, Nilai Rumus, dan Selisih (Δ = 0).</li>
    <li>Cocok dipakai pada laporan kajian kasus seperti Bab 18.</li>
    <li>Langsung menampilkan tren pertumbuhan angka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan membuat ketepatan solusi transparan dan memudahkan pemeriksaan silang oleh pembaca kedua (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris n = 0 hingga n = 5 dengan satu angka bersih di tiap sel.</p>
  <ul>
    <li>Isi kolom Rekursif dari atas ke bawah.</li>
    <li>Isi kolom Rumus secara mandiri lalu hitung selisih tiap baris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tabel a_n = 2·3^n - 2^n: (0: 1, 1, 0), (1: 4, 4, 0), (2: 14, 14, 0), (3: 46, 46, 0), (4: 146, 146, 0), (5: 454, 454, 0). Seluruh selisih tepat nol.</p>
  <ul>
    <li>Latihan: susun tabel serupa untuk barisan Lucas L_n (0..5: 2, 1, 3, 4, 7, 11).</li>
    <li>Latihan: hitung selisih jika Anda keliru memakai rumus pembulatan φ^n pada n = 0..3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format tabel sederhana untuk keperluan verifikasi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Akan dipakai kembali sebagai format standar laporan pada Bab 18.</p>

  </details>

  <details>
  <summary><h3>E. Protokol pelacakan titik salah saat uji balik tidak cocok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah mundur sistematis ketika ditemukan baris Δ ≠ 0 dalam tabel verifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1 (meleset di n = 0/1): audit eliminasi konstanta &amp; indeks awal.</li>
    <li>Kasus 2 (n = 0/1 benar, meleset di n = 2): audit tanda p(r), pemfaktoran, dan faktor n.</li>
    <li>Kasus 3 (meleset di n = 3+): audit perhitungan aritmatika iterasi sendiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menentukan titik meleset pertama mengurangi waktu koreksi drastis karena hanya satu tahap yang perlu diulang (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti urutan pengecekan mundur: syarat awal → hitungan iterasi rekursi → akar karakteristik → sistem konstanta.</p>
  <ul>
    <li>Cek ulang apakah Anda salah menghitung nilai rekursi pembanding.</li>
    <li>Hanya revisi rumus bila nilai rekursi pembanding dipastikan benar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rekursi a_n = 2a_{n-1} + 3a_{n-2} (a_0=1, a_1=3), rumus a_n = 3^n memberi n = 2: 9 (rekursi: 2·3+3·1 = 9) dan n = 3: 27. Andai penguji salah hitung rekursi n = 3 sebagai 2·9+3·2 = 24, selisih 3 berasal dari salah hitung iterasi, bukan salah rumus!</p>
  <ul>
    <li>Latihan: rancang langkah audit bila a_0 cocok, a_1 meleset, dan a_2 meleset.</li>
    <li>Latihan: identifikasi penyebab jika p(r) memiliki akar kembar tapi Δ &gt; 0 dihitung keliru.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prosedur audit mandiri pada tahap penutup soal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan melangkah ke perilaku asimtotik pada Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Perilaku Jangka Panjang dan Akar Dominan</h2></summary>

<p><strong>Catatan:</strong> Dalam banyak masalah ilmu komputer dan pemodelan populasi, kita tidak selalu memerlukan nilai eksak suku ke-1000, melainkan laju pertumbuhan asimtotiknya. Bab ini membedah peran akar dominan, perbandingan numerik suku minor, kasus koefisien nol, dan batas kestabilan sistem diskrit. Rujukan utama bab: <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Definisi akar dominan |r_1| &gt; |r_j| dan implikasi asimtotiknya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan akar dominan berdasarkan nilai mutlak terbesar dan menjelaskan dominasinya saat n → ∞.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar r_1 disebut dominan ketat jika |r_1| &gt; |r_j| untuk semua j ≥ 2.</li>
    <li>Perbandingan rasio |r_j / r_1|^n meluruh secara eksponensial ke nol.</li>
    <li>Implikasi: a_n ~ A r_1^n asalkan A ≠ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika |r_1| &gt; |r_j| dan koefisien A ≠ 0, maka lim_{n→∞} a_n / (A r_1^n) = 1 sehingga perilaku jangka panjang sepenuhnya ditentukan oleh A r_1^n (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh akar karakteristik menurut modulus |r_j| dari terbesar ke terkecil, termasuk akar negatif dan kompleks.</p>
  <ul>
    <li>Hitung nilai mutlak tiap akar (untuk kompleks pakai ρ = √(α^2+β^2)).</li>
    <li>Pastikan akar terbesar bersifat tunggal (tidak ada seri modulus).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akar {3, -4, 1} memiliki akar dominan -4 karena |-4| = 4 &gt; |3| &gt; |1|. Solusi tumbuh secara eksponensial bernilai mutlak ~ |B|·4^n sambil berosilasi tanda.</p>
  <ul>
    <li>Latihan: tentukan akar dominan dari {2, 1 ± 2i} (|1 ± 2i| = √5 ≈ 2,236 &gt; 2; pasangan kompleks dominan!).</li>
    <li>Latihan: bandingkan modulus {-2, 2} (tidak ada dominan tunggal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membahas akar dominan tunggal; kasus seri modulus dibahas pada Subbab 16D.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perbandingan numerik pada Subbab 16B.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan suku dominan terhadap suku minor pada n = 5, 10, 20</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi seberapa cepat suku berakar kecil menjadi tak signifikan terhadap akar dominan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio suku minor terhadap dominan: (B/A)(r_2/r_1)^n.</li>
    <li>Evaluasi konkret pada n = 5, 10, dan 20.</li>
    <li>Kapan aproksimasi satu suku sudah memadai untuk estimasi teknik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r_1 = 3 dan r_2 = 2, suku minor menyusut proporsional terhadap (2/3)^n, sehingga pada n = 20 tinggal 0,03% dari suku dominan (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio (r_2/r_1)^n pada tiga titik indeks untuk mengamati kecepatan peluruhan.</p>
  <ul>
    <li>Tuliskan nilai eksak dan pendekatan desimal (2/3)^5, (2/3)^{10}, (2/3)^{20}.</li>
    <li>Bandingkan terhadap galat relatif a_n terhadap suku dominannya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh a_n = 3^n + 2^n: n = 5 → 243 + 32 (suku minor 11,6%); n = 10 → 59.049 + 1.024 (suku minor 1,7%); n = 20 → 3.486.784.401 + 1.048.576 (suku minor hanya 0,03%).</p>
  <ul>
    <li>Latihan: hitung persentase suku minor pada a_n = 4^n + 2^n di n = 5 (2^5/4^5 = 1/32 ≈ 3,1%).</li>
    <li>Latihan: bandingkan dengan kecepatan dominasi pada a_n = 3^n + (-1)^n.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan memakai beberapa titik sampel untuk membangun intuisi kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kasus khusus ketika koefisien akar dominan bernilai nol di Subbab 16C.</p>

  </details>

  <details>
  <summary><h3>C. Dampak kasus koefisien akar dominan bernilai nol (C_1 = 0)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kondisi awal istimewa yang menghapus suku akar terbesar sehingga laju pertumbuhan anjlok mengikuti akar kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar r_1 dominan hanya bila koefisien C_1 ≠ 0.</li>
    <li>Jika syarat awal memaksa C_1 = 0, maka akar terbesar kedua otomatis mengambil alih.</li>
    <li>Implikasi numerik: kehati-hatian terhadap pembulatan komputer yang dapat memicu C_1 = ε ≠ 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun persamaan karakteristik memiliki akar dominan r_1, solusi khusus dengan C_1 = 0 memiliki orde pertumbuhan yang sepenuhnya turun ke akar berikutnya r_2 (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah C_1 benar-benar tak nol setelah menyelesaikan sistem kondisi awal sebelum menyimpulkan laju asimtotik.</p>
  <ul>
    <li>Tentukan C_1 dari kondisi awal.</li>
    <li>Jika C_1 = 0, coret suku pertama dan baca akar modulus terbesar yang tersisa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 5a_{n-1} - 6a_{n-2} (akar 3 dan 2). Bila a_0 = 1 dan a_1 = 2, diperoleh C_1 = 0 dan C_2 = 1 sehingga a_n = 2^n. Laju pertumbuhannya hanya Θ(2^n), bukan Θ(3^n).</p>
  <ul>
    <li>Latihan: temukan syarat awal (a_0 = 1, a_1 = ?) agar a_n = 7a_{n-1} - 10a_{n-2} tumbuh sebagai Θ(2^n) saja (a_1 = 2).</li>
    <li>Latihan: jelaskan efek bila a_1 bergeser sedikit menjadi 2,01 (muncul C_1 &gt; 0 sehingga akhirnya 5^n kembali mendominasi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Catatan sensitivitas numerik disajikan kualitatif tanpa analisis galat titik-ambang penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali sifat konstanta nol dari Bab 4F ke perilaku asimtotik.</p>

  </details>

  <details>
  <summary><h3>D. Perilaku saat dua akar memiliki modulus sama (|r_1| = |r_2|)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga pola perilaku saat tidak ada satu akar dominan tunggal karena kesamaan modulus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus berlawanan tanda (+r dan -r): suku dapat saling hapus pada indeks ganjil atau genap.</li>
    <li>Kasus akar kembar (multiplisitas t): faktor n^{t-1} menambah laju pertumbuhan.</li>
    <li>Kasus pasangan kompleks konjugat: osilasi dengan selubung amplop ρ^n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika |r_1| = |r_2| = ρ tanpa satu dominasi tunggal, perilaku asimtotik bergantung pada superposisi fase dan multiplisitas akar (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah akar bermodulus sama merupakan akar real berlawanan tanda, akar kembar, atau pasangan kompleks konjugat.</p>
  <ul>
    <li>Tulis kedua suku dengan faktor persekutuan ρ^n di luar kurung.</li>
    <li>Amati apakah faktor dalam kurung periodik atau tumbuh polinomial.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk r_1 = 2, r_2 = -2 dengan A = 1, B = 1, didapat a_n = 2^n(1 + (-1)^n) yang bernilai 2^{n+1} di n genap dan 0 di n ganjil. Tidak ada satu rasio tunggal a_{n+1}/a_n yang konvergen.</p>
  <ul>
    <li>Latihan: bandingkan laju a_n = n·2^n terhadap a_n = 2^n(1 + (-1)^n) saat n → ∞ (n·2^n menang besar).</li>
    <li>Latihan: cek apakah r = 1 ± i dan r = √2 memiliki modulus sama (ya, sama-sama √2).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas tiga pola kesamaan modulus terpenting.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan mengklaim limit rasio selalu ada pada setiap rekursi.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menulis a_{n+1}/a_n → |r_1| jika terdapat pasangan akar kompleks dominan atau pasangan +r, -r karena rasio tersebut akan terus berosilasi tanpa batas konvergensi.</p>

  </details>

  <details>
  <summary><h3>E. Estimasi orde pertumbuhan notasi Big-Theta Θ(n^(t-1) |r_1|^n)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan orde pertumbuhan asimtotik rekursi homogen secara ringkas memakai notasi Big-Theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar dominan tunggal sederhana: Θ(|r_1|^n).</li>
    <li>Akar dominan tunggal multiplisitas t: Θ(n^{t-1} |r_1|^n).</li>
    <li>Kegunaan utama dalam analisis kompleksitas waktu algoritma rekursif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika r_1 adalah akar dominan ber-multiplisitas t dengan koefisien suku tertinggi tak nol, maka |a_n| = Θ(n^{t-1} |r_1|^n) (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca modulus akar terbesar dan multiplisitasnya t, lalu masukkan ke rumus Θ(n^{t-1} |r_1|^n).</p>
  <ul>
    <li>Abaikan seluruh akar dengan |r_j| &lt; |r_1|.</li>
    <li>Abaikan konstanta pengali tetap (seperti 1/√5 pada Fibonacci).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fibonacci F_n = (φ^n - ψ^n)/√5 tumbuh dalam orde Θ(φ^n) ≈ Θ(1,618^n). Rekursi berakar kembar r_0 = 3 ganda tumbuh dalam orde Θ(n·3^n).</p>
  <ul>
    <li>Latihan: tentukan notasi Θ untuk a_n = 6a_{n-1} - 12a_{n-2} + 8a_{n-3} (a_0=1, a_1=4, a_2=20 → Θ(n^2·2^n)).</li>
    <li>Latihan: sebutkan orde Θ untuk a_n = 4a_{n-1} - 3a_{n-2} dengan a_0=2, a_1=4 (akar 1, 3; C_3 ≠ 0 → Θ(3^n)).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Master untuk rekursi bagi-dan-taklukkan T(n) = aT(n/b) + f(n).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Matematika Diskrit dengan analisis algoritma.</p>

  </details>

  <details>
  <summary><h3>F. Batas kestabilan sistem diskrit: syarat semua akar |r_i| &lt; 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kriteria kestabilan asimtotik agar barisan menuju nol untuk seluruh pilihan kondisi awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabil asimtotik (meluruh ke 0): seluruh akar memenuhi |r_i| &lt; 1.</li>
    <li>Batas netral (tetap terbatas): semua |r_i| ≤ 1 dan akar ber-|r_i| = 1 sederhana.</li>
    <li>Tak stabil (divergen): terdapat setidaknya satu akar dengan |r_i| &gt; 1 atau akar rangkap di |r_i| = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan homogen a_n memenuhi lim_{n→∞} a_n = 0 untuk setiap syarat awal jika dan hanya jika seluruh akar karakteristik berada di dalam lingkaran satuan |r_i| &lt; 1. Rujukan: Rosen (2019, Bagian 8.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung modulus setiap akar (real maupun kompleks) dan bandingkan terhadap ambang 1.</p>
  <ul>
    <li>Uji apakah ada akar tunggal ≥ 1 atau ≤ -1.</li>
    <li>Untuk akar kompleks, uji apakah ρ^2 &lt; 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_n = 0,5a_{n-1} + 0,25a_{n-2} memiliki r = (0,5 ± √(0,25+1))/2 = (0,5 ± 1,118)/2 → r_1 ≈ 0,809, r_2 ≈ -0,309. Keduanya |r_i| &lt; 1 sehingga sistem stabil menuju nol!</p>
  <ul>
    <li>Latihan: uji kestabilan a_n = a_{n-1} - 0,5a_{n-2} (kompleks ρ = 1/√2 ≈ 0,707 &lt; 1; stabil).</li>
    <li>Latihan: jelaskan mengapa akar kembar r_0 = 1 (seperti a_n = 2a_{n-1} - a_{n-2}) tidak stabil (solusi A + Bn tumbuh linier tak terbatas).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan kriteria kestabilan diskrit tanpa membahas uji Jury-Marden.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai bekal analitis untuk kajian populasi Bab 18. Sumber: Rosen (2019, Bagian 8.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sintesis Solusi Homogen dan Kondisi Awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh keterampilan Buku 14 menjadi alur kerja enam langkah yang diterapkan pada dua persoalan kombinatorik klasik: barisan biner tanpa pola tertentu dan pengubinan papan 2 × n. Bab diakhiri dengan pemetaan batas menuju rekursi non-homogen (Buku 15). Rujukan utama bab: <a href="https://math.oscarlevin.com/discrete-book/sec_recurrence.html">Levin (2024)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Alur kerja terpadu 6 langkah dari soal teks hingga rumus akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum peta jalan lengkap penyelesaian masalah rekursi homogen dari awal hingga bukti akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Modelkan &amp; pastikan homogen kanonik (Bab 1).</li>
    <li>2. Bentuk p(r) dan uji diskriminan / akar (Bab 2).</li>
    <li>3. Susun solusi umum (Bab 3, 5, 6, 7, 10).</li>
    <li>4. Tetapkan konstanta dari kondisi awal (Bab 4).</li>
    <li>5. Verifikasi dua arah dan tabel (Bab 15).</li>
    <li>6. Tafsirkan perilaku jangka panjang (Bab 16).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan enam tahap disiplin mencegah lompatan aljabar yang menjadi sumber utama kekeliruan penyelesaian masalah diskrit (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar 6 langkah sebagai kerangka jawaban tertulis untuk setiap soal kompleks.</p>
  <ul>
    <li>Tandai setiap tahap dengan label singkat (1)–(6).</li>
    <li>Jangan lanjut ke tahap 4 sebelum akar tahap 2 diverifikasi dengan Vieta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada soal a_n = 5a_{n-1} - 6a_{n-2} (a_0=2, a_1=5), enam langkah ringkasnya: (1) homogen k=2; (2) r^2-5r+6=0 → 2, 3; (3) A·2^n + B·3^n; (4) A=1, B=1; (5) cek a_2=13, a_3=35; (6) dominan Θ(3^n).</p>
  <ul>
    <li>Latihan: urutkan kembali 6 langkah tersebut pada soal pilihan Anda dari Bab 12.</li>
    <li>Latihan: catat di langkah mana waktu terlama biasanya dihabiskan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada ranah homogen Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diaplikasikan pada dua studi kasus kombinatorik di Subbab 17B dan 17C.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus gabungan: barisan biner tanpa pola tertentu berorde dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menyelesaikan rekursi banyak string biner panjang n yang tidak memuat dua angka 0 berurutan ('00').</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>String berakhir '1': dapat diawali sembarang string sah panjang n - 1 (a_{n-1}).</li>
    <li>String berakhir '10': harus diawali sembarang string sah panjang n - 2 (a_{n-2}).</li>
    <li>Syarat awal: a_1 = 2 ({0, 1}), a_2 = 3 ({01, 10, 11}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak string biner panjang n tanpa pola '00' memenuhi relasi Fibonacci tergeser a_n = a_{n-1} + a_{n-2} dengan a_1 = 2, a_2 = 3 (sehingga a_n = F_{n+2}) (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah himpunan string sah berdasarkan digit terakhirnya untuk memperoleh rekursi homogen orde dua.</p>
  <ul>
    <li>Verifikasi bahwa kedua kasus ('1' dan '10') saling lepas dan mencakup semua string sah.</li>
    <li>Selesaikan menggunakan hasil Fibonacci Bab 8 (pergeseran indeks).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji numerik: n = 1 → 2; n = 2 → 3; n = 3 → 5 ({010, 011, 101, 110, 111}); n = 4 → 8. Rumus tertutup: a_n = (φ^{n+2} - ψ^{n+2}) / √5. Cek n = 1: F_3 = 2; n = 4: F_6 = 8.</p>
  <ul>
    <li>Latihan: hitung banyak string biner panjang 6 tanpa '00' (F_8 = 21).</li>
    <li>Latihan: susun rekursi untuk string terner {0,1,2} tanpa '00' (a_n = 2a_{n-1} + 2a_{n-2}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelarangan pola panjang ≥ 3 ('000') yang menghasilkan rekursi orde tiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterkaitan erat antara kombinatorika dasar dan rumus Binet di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan klasik adalah menetapkan a_1 = 1 dan a_2 = 2 karena lupa mendaftarkan string valid; selalu tulis daftar eksplisit untuk n = 1 dan n = 2.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus gabungan: rekursi pengubinan papan 2×n dan variasi warna</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan banyaknya cara menutup papan 2 × n memakai ubin 1 × 2 (vertikal/horizontal) dan ubin bujur sangkar 2 × 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung kanan ditutup 1 ubin 1×2 vertikal: sisa 2×(n-1) → a_{n-1}.</li>
    <li>Ujung kanan ditutup 2 ubin 1×2 horizontal: sisa 2×(n-2) → a_{n-2}.</li>
    <li>Ujung kanan ditutup 1 ubin 2×2: sisa 2×(n-2) → a_{n-2}. Total: a_n = a_{n-1} + 2a_{n-2}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan ubin 1×2 dan 2×2, banyak pengubinan papan 2×n memenuhi a_n = a_{n-1} + 2a_{n-2} (a_0 = 1, a_1 = 1, a_2 = 3), menghasilkan rumus Jacobsthal a_n = (2^{n+1} + (-1)^n)/3 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan pengubinan berdasarkan bentuk kolom paling kanan agar tidak terjadi hitung ganda.</p>
  <ul>
    <li>Tentukan akar r^2 - r - 2 = (r - 2)(r + 1) = 0.</li>
    <li>Gunakan a_0 = 1, a_1 = 1 (seperti Bab 14C) untuk menetapkan A = 2/3, B = 1/3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji n = 3: (16 - 1)/3 = 5 cara. Daftar verifikasi: 3 vertikal; (1V + 2H); (2H + 1V); (1V + 2×2); (2×2 + 1V) → tepat 5 cara! Uji n = 4: (32 + 1)/3 = 11 cara.</p>
  <ul>
    <li>Latihan: hitung banyak pengubinan papan 2×5 (hasil: 21 cara).</li>
    <li>Latihan: ubah bila ubin 2×2 tersedia dalam dua warna berbeda (a_n = a_{n-1} + 3a_{n-2}).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada papan lebar tetap 2; pengubinan papan 3×n tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan persamaan rekursi yang identik secara aljabar dengan model populasi dua tahap Bab 14C.</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai hitung ganda saat menyusun kasus dua ubin 1×2 vertikal berdampingan; keduanya sudah terhitung dalam kasus ubin vertikal tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Audit silang hasil antar metode iterasi, akar karakteristik, dan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi tiga sudut pandang berbeda (iterasi manual, rumus tertutup, dan rasio asimtotik) pada kedua studi kasus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit nilai eksak n = 1..5 via iterasi dibanding rumus tertutup.</li>
    <li>Audit rasio a_n / a_{n-1} mendekati akar dominan masing-masing (φ vs 2).</li>
    <li>Interpretasi laju pertumbuhan ruang kemungkinan kombinatorik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika tiga jalur independen memberikan nilai dan tren yang selaras, keyakinan terhadap model dan solusi tertutup menjadi maksimal (Levin, 2024).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun ringkasan pembanding kecil untuk kedua studi kasus (string tanpa '00' vs pengubinan 2×n).</p>
  <ul>
    <li>Cocokkan nilai a_5: string tanpa '00' = 13, tiling 2×5 = 21.</li>
    <li>Bandingkan akar dominan: φ ≈ 1,618 vs 2,000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio pertumbuhan tiling lebih besar (2 vs 1,618) sehingga meski pada n = 1 lebih kecil (1 &lt; 2), di n = 3 keduanya seri (5 = 5) dan mulai n = 4 tiling melesat jauh (8 &lt; 11, 13 &lt; 21, ...).</p>
  <ul>
    <li>Latihan: hitung n = 6 untuk kedua kasus (21 vs 43).</li>
    <li>Latihan: jelaskan secara kombinatorik mengapa opsi ubin 2×2 membuat pertumbuhan melebihi Fibonacci.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit gabungan sebagai penegas pemahaman lintas bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan peralihan keluar dari domain homogen pada Subbab 17E.</p>

  <h4>Kesalahan umum</h4>
  <p>Perbedaan syarat awal pada n = 1 dapat menyembunyikan dominasi pertumbuhan di suku awal; jangan membandingkan dua model hanya dari dua suku pertama.</p>

  </details>

  <details>
  <summary><h3>E. Pemetaan batas kapan beralih ke rekursi non-homogen (Buku 15)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tanda-tanda eksplisit pada suatu soal yang mewajibkan pembaca berpindah ke metode Buku 15 (non-homogen) atau Buku 16 (fungsi pembangkit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Muncul suku paksa konstan/polinomial/eksponensial f(n) ≠ 0 → pindah ke Buku 15.</li>
    <li>Muncul perkalian antarsuku seperti konvolusi Catalan C_n = Σ C_i C_{n-1-i} → pindah ke Buku 16.</li>
    <li>Muncul koefisien bergantung n (mis. faktorial) → di luar metode akar karakteristik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan Buku 14 berakhir tepat ketika f(n) ≠ 0 atau koefisien rekursi tidak lagi konstan (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel pemetaan keputusan tiga arah sebelum memaksakan persamaan karakteristik pada soal baru.</p>
  <ul>
    <li>Cek linearitas &amp; koefisien tetap.</li>
    <li>Cek homogenitas f(n) = 0; bila gagal tapi koefisien tetap, serahkan ke Buku 15.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemetaan: Menara Hanoi H_n = 2H_{n-1} + 1 (f(n) = 1 → Buku 15); pengubinan papan 2×n (homogen → Buku 14); bilangan Catalan (non-linear → Buku 16).</p>
  <ul>
    <li>Latihan: arahkan a_n = 3a_{n-1} + 2^n ke buku yang tepat (Buku 15).</li>
    <li>Latihan: arahkan a_n = 3a_{n-1} - 2a_{n-2} ke buku yang tepat (Buku 14).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kebersihan batas materi antar buku dalam rumpun Rekursi dan Fungsi Pembangkit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 14 dengan kajian kasus penutup di Bab 18 serta seri lanjutan Buku 15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Populasi Dua Tahap Menyeluruh</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menjalankan satu kajian kasus menyeluruh dari spesifikasi biologis populasi dua kelas usia (juvenil dan dewasa), penurunan relasi homogen orde dua, perhitungan akar karakteristik dan rumus tertutup eksak, proyeksi asimtotik, hingga evaluasi batas asumsi model homogen. Rujukan utama bab: <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">Graham dkk. (1994)</a>; <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi model dua kelas usia: juvenil dan dewasa tiap periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan seluruh aturan transisi biologis secara terukur dalam satuan bulan dan pasangan individu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>J_n: banyak pasangan juvenil (belum dewasa) di bulan ke-n.</li>
    <li>D_n: banyak pasangan dewasa (produktif) di bulan ke-n.</li>
    <li>Aturan: setiap juvenil matang menjadi dewasa pada bulan berikutnya (D_n = J_{n-1} + D_{n-1}), sedangkan tiap pasangan dewasa menghasilkan tepat 2 pasangan juvenil baru per bulan (J_n = 2D_{n-1}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan D_n = J_{n-1} + D_{n-1} dan J_n = 2D_{n-1}, total populasi P_n = J_n + D_n tereduksi bersih ke relasi homogen orde dua atas D_n maupun P_n (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan kedua persamaan keadaan kelas usia terlebih dahulu dan tentukan populasi awal (J_0, D_0).</p>
  <ul>
    <li>Tetapkan J_0 = 2, D_0 = 1 (total P_0 = 3).</li>
    <li>Catat laju fertilitas β = 2 dan kelangsungan hidup dewasa s = 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Iterasi tabel awal: n = 0 → (J=2, D=1, P=3); n = 1 → (J=2·1=2, D=2+1=3, P=5); n = 2 → (J=6, D=5, P=11); n = 3 → (J=10, D=11, P=21).</p>
  <ul>
    <li>Latihan: hitung pasangan (J_4, D_4, P_4) secara langsung dari aturan transisi (J_4=22, D_4=21, P_4=43).</li>
    <li>Latihan: amati rasio D_n terhadap P_{n-1} (persis sama!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan populasi deterministik tanpa gangguan lingkungan acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan relasi tunggal orde dua pada Subbab 18B.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan relasi orde dua dari aturan bertahan hidup dan reproduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeliminasi variabel juvenil J_n untuk memperoleh satu relasi rekursi linear homogen orde dua murni atas D_n dan P_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi J_{n-1} = 2D_{n-2} ke D_n = J_{n-1} + D_{n-1}.</li>
    <li>Hasil langsung: D_n = D_{n-1} + 2D_{n-2} untuk n ≥ 2.</li>
    <li>Karena P_n = J_n + D_n = 2D_{n-1} + D_n = D_{n+1}, total populasi memenuhi relasi identik P_n = P_{n-1} + 2P_{n-2}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eliminasi antar-variabel kelas usia mengubah sistem orde satu dua dimensi menjadi satu relasi homogen orde dua berkoefisien tetap (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser indeks satu langkah mundur pada persamaan kelahiran untuk mengisolasi J_{n-1}, lalu substitusi ke persamaan dewasa.</p>
  <ul>
    <li>Buktikan D_n = D_{n-1} + 2D_{n-2}.</li>
    <li>Tunjukkan P_n = D_{n+1} sehingga solusi P_n dapat dibaca langsung dari D_n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek konsistensi n = 2: D_2 = D_1 + 2D_0 = 3 + 2(1) = 5 (cocok dengan tabel Subbab 18A!). Cek P_2 = P_1 + 2P_0 = 5 + 2(3) = 11 (cocok!).</p>
  <ul>
    <li>Latihan: turunkan persamaan orde dua serupa bila laju fertilitas β = 3 (D_n = D_{n-1} + 3D_{n-2}).</li>
    <li>Latihan: periksa syarat awal (P_0, P_1) = (3, 5).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai diagonalisasi matriks Leslie secara formal; fokus tetap pada eliminasi aljabar orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menghasilkan persamaan kerja bagi solusi akar karakteristik Subbab 18C.</p>

  <h4>Kesalahan umum</h4>
  <p>Perhatikan kesetaraan indeks P_n = D_{n+1}; jangan tertukar menulis P_n = D_n karena akan menggeser total populasi satu bulan penuh.</p>

  </details>

  <details>
  <summary><h3>C. Perhitungan akar karakteristik, konstanta awal, dan rumus tertutup eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuntaskan enam langkah Buku 14 untuk menghasilkan rumus tertutup eksak P_n beserta verifikasi tabel n = 0..4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik: r^2 - r - 2 = (r - 2)(r + 1) = 0.</li>
    <li>Akar berbeda: r_1 = 2, r_2 = -1.</li>
    <li>Sistem dari P_0 = 3, P_1 = 5 memberi A + B = 3 dan 2A - B = 5 → 3A = 8 → A = 8/3, B = 1/3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus tertutup eksak populasi total: P_n = (8/3)2^n + (1/3)(-1)^n untuk seluruh bulan n ≥ 0 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan sistem dua konstanta, lalu uji balik pada n = 0..4 menggunakan format tabel Bab 15D.</p>
  <ul>
    <li>Jumlahkan kedua persamaan untuk mendapatkan 3A = 8.</li>
    <li>Hitung B = 3 - 8/3 = 1/3 dan cek di 2A - B = 16/3 - 1/3 = 15/3 = 5.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel verifikasi P_n: n=0 → (8+1)/3 = 3; n=1 → (16-1)/3 = 5; n=2 → (32+1)/3 = 11; n=3 → (64-1)/3 = 21; n=4 → (128+1)/3 = 43. Seluruh lima baris cocok persis dengan iterasi Subbab 18A!</p>
  <ul>
    <li>Latihan: cari rumus tertutup untuk D_n (D_0 = 1, D_1 = 3 → D_n = (4/3)2^n - (1/3)(-1)^n).</li>
    <li>Latihan: verifikasi bahwa D_{n+1} persis sama dengan P_n.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Seluruh perhitungan memakai pecahan eksak tanpa pembulatan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan fondasi angka eksak untuk proyeksi jangka panjang Subbab 18D.</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kebulatan saat membagi dengan 3: untuk n genap 8·2^n + 1 ≡ 2·1 + 1 ≡ 0 (mod 3), untuk n ganjil 8·2^n - 1 ≡ 2·2 - 1 ≡ 0 (mod 3). Terbukti selalu bulat.</p>

  </details>

  <details>
  <summary><h3>D. Proyeksi populasi jangka panjang, rasio stabil, dan waktu pelipatgandaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi ukuran populasi bulan ke-12, proporsi kelas usia stabil, serta waktu pelipatgandaan populasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi bulan ke-12: P_{12} = (8·4096 + 1)/3 = 32.769/3 = 10.923 pasangan.</li>
    <li>Proporsi stabil dewasa: D_n / P_n = D_n / D_{n+1} → 1/2 = 50% dewasa, 50% juvenil.</li>
    <li>Waktu pelipatgandaan asimtotik tepat 1 bulan karena akar dominan r_1 = 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akar dominan r_1 = 2 menentukan pertumbuhan asimtotik Θ(2^n) sekaligus struktur umur stabil 50% dewasa dan 50% juvenil (Graham dkk., 1994).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan n = 12 ke rumus tertutup dan bandingkan terhadap aproksimasi satu suku dominan (8/3)2^{12}.</p>
  <ul>
    <li>Hitung P_{12} eksak dan aproksimasi dominan (10.922,67).</li>
    <li>Catat bahwa galat relatif di n = 12 kurang dari 0,004%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 12: P_{12} = 10.923 dan D_{12} = (4·4096 - 1)/3 = 16.383/3 = 5.461. Proporsi dewasa = 5.461/10.923 ≈ 49,995% (sangat dekat ke nilai teoretis 50%!).</p>
  <ul>
    <li>Latihan: hitung prediksi P_{15} dengan aproksimasi dominan (8/3)·32.768 ≈ 87.381 pasangan.</li>
    <li>Latihan: tentukan nilai tepat P_{15} (87.381 pasangan; selisih -1/3 dibulatkan persis!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi berlaku selama parameter biologis tetap konstan tanpa batas sumber daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mendemonstrasikan manfaat praktis analisis akar dominan Bab 16 pada kasus nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan menafsirkan proyeksi eksponensial tanpa batas sebagai ramalan biologis mutlak; angka 87.381 berlaku ketat di dalam asumsi homogen tanpa daya dukung.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi batas asumsi model homogen dan rangkuman kesiapan ke Buku 15</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi keterbatasan struktural model homogen dan memetakan peningkatan model ke seri buku berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan 1: tidak ada kapasitas maksimum lingkungan (pertumbuhan tak terbatas).</li>
    <li>Keterbatasan 2: tidak memperhitungkan migrasi/panen tetap per bulan (-M).</li>
    <li>Kesiapan ke Buku 15: penambahan suku -M mengubah model menjadi rekursi non-homogen P_n = P_{n-1} + 2P_{n-2} - M.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model homogen berkoefisien tetap unggul sebagai analisis inti yang eksak, tetapi setiap campur tangan eksternal tetap seperti pemanenan bulanan membutuhkan teknik solusi partikular Buku 15 (Rosen, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi asumsi mana yang paling cepat dilanggar dalam ekosistem nyata lalu sebutkan modifikasi matematisnya.</p>
  <ul>
    <li>Catat efek pengurangan konstan -M (masuk ranah non-homogen).</li>
    <li>Catat efek kepadatan populasi (menjadi non-linear).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh modifikasi: bila 10 pasangan dipanen setiap bulan, model menjadi P_n = P_{n-1} + 2P_{n-2} - 10. Solusi homogen (A·2^n + B(-1)^n) dari Buku 14 tetap terpakai sebagai setengah bagian dari solusi total Buku 15!</p>
  <ul>
    <li>Latihan: periksa apakah P_n = 5 (konstan) merupakan solusi partikular dari P_n = P_{n-1} + 2P_{n-2} - 10 (5 = 5 + 10 - 10; ya!).</li>
    <li>Latihan: tulis refleksi singkat perbedaan peran Buku 13, 14, 15, dan 16.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 14 secara utuh tanpa mencuri materi solusi partikular Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup resmi dari Buku 14 menuju Buku 15 (Rekursi Non-Homogen dan Penetapan Konstanta).</p>

  <h4>Kesalahan umum</h4>
  <p>Solusi homogen tidak menjadi sia-sia ketika suku paksa -M ditambahkan; sebaliknya, solusi Buku 14 tetap menjadi kerangka utama yang tinggal dijumlahkan dengan solusi partikular Buku 15.</p>

  </details>

</details>
