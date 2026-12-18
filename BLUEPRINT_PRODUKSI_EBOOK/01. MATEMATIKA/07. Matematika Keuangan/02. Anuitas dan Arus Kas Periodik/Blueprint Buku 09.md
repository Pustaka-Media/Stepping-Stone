<h1>Arus Kas Umum dan Persamaan Nilai</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> arus kas tidak seragam dan penyeimbangan persamaan nilai pada tanggal fokus setara — termasuk pemilihan titik fokus, nilai sekarang arus campuran, waktu ekivalen tunggal, estimasi tingkat bunga tersirat, persamaan nilai dua variabel, serta penjadwalan ulang kewajiban; arus kas level dan bertumbuh menjadi milik Buku 06–08, perhitungan yield multi-alternatif mendalam milik Buku 16, dan keputusan NPV proyek milik Buku 17.</p>

<p><strong>Pustaka Rujukan Utama:</strong> <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017), <em>Mathematics of Investment and Credit</em> (7th ed.)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019), <em>Mathematical Interest Theory</em> (3rd ed.)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022), <em>Principles of Managerial Finance</em> (16th ed.)</a>.</p>

<details>
<summary><h2>Bab 1: Gagasan Arus Kas Umum</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka mengenalkan barisan arus kas tidak seragam yang tidak mengikuti pola anuitas level maupun bertumbuh, lengkap dengan notasi pasangan (t, CF_t) dan batas terhadap Buku 06–08. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Karakteristik arus kas tidak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan arus kas bebas (umum) dari anuitas berpola teratur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Besar pembayaran berubah acak setiap periode.</li>
    <li>Jarak antar tanggal arus kas bisa tidak seragam.</li>
    <li>Tidak dapat diringkas dalam satu rumus tertutup a_n atau (Ia)_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus kas umum adalah himpunan pasangan terurut {(t_k, CF_k)} dengan tanggal t_k ≥ 0 dan nilai CF_k ∈ ℝ yang dapat positif maupun negatif (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan seluruh arus kas dalam tabel dua kolom (t, CF_t) sebelum menghitung.</p>
  <ul>
    <li>Tandai arus masuk bertanda (+).</li>
    <li>Tandai arus keluar bertanda (−).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: {(0, -10.000), (1, 3.000), (2, 4.000), (3, 5.000)} adalah arus kas proyek campuran 3 tahun.</p>
  <ul>
    <li>Latihan: ubah narasi 'pinjam 5.000 hari ini, bayar 2.000 tahun depan dan 3.500 dua tahun lagi' menjadi pasangan (t, CF_t).</li>
    <li>Latihan: sebutkan mengapa barisan ini bukan anuitas level.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arus kas tak berpola; arus seragam milik Buku 06–08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan seluruh konsep persamaan nilai Bab 2–18. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Konvensi tanda arus masuk dan arus keluar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan arah aliran uang konsisten dari satu sudut pandang (peminjam atau pemberi pinjaman).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut pandang investor: keluar (−), masuk (+).</li>
    <li>Sudut pandang peminjam: terima (+), bayar (−).</li>
    <li>Mengganti sudut pandang membalik seluruh tanda tanpa mengubah jawaban i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi tanda menjamin jumlah nilai kini seluruh arus kas berimbang tepat sama dengan nol (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sudut pandang yang dipakai di baris pertama setiap lembar kerja.</p>
  <ul>
    <li>Jangan mencampur arus masuk dan keluar dengan tanda sama.</li>
    <li>Cek bahwa selalu ada minimal satu tanda + dan satu tanda − pada transaksi seimbang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari sudut pandang peminjam, pinjam 10.000 di t=0 (+) dan lunasi 11.000 di t=1 (−). Persamaan nilai di t=0: 10.000 - 11.000/(1+i) = 0 → i = 10%.</p>
  <ul>
    <li>Latihan: tulis persamaan dari sudut pandang bank (harus memberi i sama = 10%).</li>
    <li>Latihan: perbaiki tanda bila semua arus kas tertulis positif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada konvensi pemodelan dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib digunakan pada persamaan nilai Bab 2. Sumber: Vaaler dkk. (2019).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering adalah menulis semua pembayaran dan pinjaman sebagai angka positif sehingga persamaan nilai tidak dapat diseimbangkan.</p>

  </details>

  <details>
  <summary><h3>C. Garis waktu tak seragam dan satuan periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat diagram garis waktu dengan jarak proporsional dan satuan periode seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan satuan terkecil bersama (mis. bulan untuk arus kas campur kuartal &amp; bulan).</li>
    <li>Hindari mencampur indeks tahun dan bulan pada satu rumus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perpindahan waktu Δt pada bunga efektif i memakai faktor (1 + i)^{Δt} dengan satuan Δt selaras terhadap i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi semua tanggal ke satu satuan baku (tahun atau bulan) sebelum menggambar garis waktu.</p>
  <ul>
    <li>Tentukan satuan basis.</li>
    <li>Tulis t dalam satuan basis di bawah setiap panah kas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kas terjadi di bulan ke-3, ke-6, dan ke-12. Jika bunga tahunan efektif i, pakai t = 0,25; 0,5; dan 1,0 tahun.</p>
  <ul>
    <li>Latihan: konversi bulan ke-9 dan ke-18 ke satuan tahun (0,75 dan 1,5 tahun).</li>
    <li>Latihan: tuliskan t dalam bulan bila memakai i_12.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyusunan sumbu waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai di seluruh bab Buku 09. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menjumlahkan nilai kas di satu titik waktu tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami larangan menjumlahkan rupiah yang jatuh pada tanggal berbeda tanpa menyetarakan waktunya terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rp1.000 di t = 0 tidak setara dengan Rp1.000 di t = 3.</li>
    <li>Penyetaraan wajib memakai faktor pemajemukan (1+i)^{T-t}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai setara seluruh arus kas pada tanggal fokus T dirumuskan V(T) = Σ CF_k (1 + i)^{T - t_k} (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu tanggal fokus T lalu pindahkan setiap CF_k ke T sebelum menjumlahkan.</p>
  <ul>
    <li>Jika t_k &lt; T → majemukkan (pangkat positif).</li>
    <li>Jika t_k &gt; T → diskontokan (pangkat negatif).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus kas (1, 1.000), (2, 1.500), (3, 2.000) pada i = 8%. Jumlah nominal = 4.500, tetapi nilai setara di t = 0 adalah 3.799,60 dan di t = 3 adalah 4.786,40.</p>
  <ul>
    <li>Latihan: verifikasi bahwa 3.799,60 × 1,08^3 = 4.786,40.</li>
    <li>Latihan: jelaskan mengapa 4.500 bukan nilai ekonomi sebenarnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aturan dasar penyetaraan nilai waktu uang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti Bab 2 dan Bab 3. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan terhadap yield (Buku 16) dan NPV (Buku 17)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fokus matematis penyetaraan arus kas Buku 09 dari keputusan investasi lanjutan di rumpun 04–05.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 09 fokus pada konstruksi dan penyelesaian persamaan nilai.</li>
    <li>Evaluasi multi-proyek IRR/yield mendalam milik Buku 16.</li>
    <li>Pengambilan keputusan NPV modal milik Buku 17.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan nilai merupakan kerangka aljabar umum yang menjadi fondasi baik bagi pinjaman, obligasi, maupun evaluasi proyek (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan keseimbangan nilai dan verifikasi tanggal fokus sebagai keluaran utama Buku 09.</p>
  <ul>
    <li>Fokus pada teknik pemindahan waktu.</li>
    <li>Serahkan pemeringkatan bisnis ke buku lanjutan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghitung nilai X agar jadwal lama dan baru setara pada t = 2 adalah ranah inti Buku 09.</p>
  <ul>
    <li>Latihan: sebutkan judul Buku 09 (Arus Kas Umum dan Persamaan Nilai).</li>
    <li>Latihan: bedakan persamaan nilai dari anuitas level Buku 06.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 1 dan masuk definisi persamaan nilai Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kerapian batas seri Matematika Keuangan. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan Nilai (Equation of Value)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan persamaan nilai sebagai prinsip kesetaraan dua rangkaian kewajiban atau investasi pada satu tanggal fokus pilihan T dengan bunga majemuk. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Prinsip keseimbangan dua sisi di tanggal fokus T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan V_lama(T) = V_baru(T) untuk menyamakan dua jadwal pembayaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi kiri: nilai setara kewajiban awal pada tanggal T.</li>
    <li>Sisi kanan: nilai setara jadwal pembayaran pengganti pada tanggal T.</li>
    <li>Ekuivalen dengan Σ CF_bersih(t)(1+i)^{T-t} = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua jadwal arus kas dikatakan ekivalen pada tingkat bunga majemuk i bila nilai keduanya sama pada satu tanggal fokus T (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih T, pindahkan tiap komponen sisi kiri ke T, pindahkan tiap komponen sisi kanan ke T, lalu samakan.</p>
  <ul>
    <li>Tulis tanggal fokus T secara eksplisit.</li>
    <li>Pastikan semua pangkat adalah (T - t_k).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: utang 1.000 jatuh tempo di t = 1 dan 2.000 di t = 3 diganti satu pembayaran X di t = 2 pada i = 10%. Fokus T = 2: 1.000(1,10) + 2.000(1,10)^{-1} = X → X = 1.100 + 1.818,18 = 2.918,18.</p>
  <ul>
    <li>Latihan: hitung X dengan fokus T = 0 (harus sama persis: 2.918,18!).</li>
    <li>Latihan: tafsirkan mengapa X &lt; 3.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bunga majemuk konstan i.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama seluruh buku. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Invariansi tanggal fokus pada bunga majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa mengalikan kedua ruas persamaan nilai dengan (1+i)^{T_2 - T_1} mempertahankan solusi tepat sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi X maupun i tidak berubah berapa pun nilai T dipilih.</li>
    <li>Berbeda dengan bunga sederhana di mana pilihan tanggal fokus mengubah jawaban!</li>
    <li>Keunggulan fundamental bunga majemuk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bunga majemuk, V(T_2) = (1 + i)^{T_2 - T_1} · V(T_1), sehingga akar persamaan V_lama(T) = V_baru(T) sepenuhnya bebas dari pilihan T (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan dengan menyelesaikan satu soal pada dua tanggal fokus berbeda (mis. T = 0 dan T = 3).</p>
  <ul>
    <li>Selesaikan di T = 0.</li>
    <li>Selesaikan di T = 3 dan bandingkan hingga desimal kedua.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh dari Subbab 2A (i = 10%): di T = 0, 1.000/1,1 + 2.000/1,1^3 = X/1,1^2 → 909,09 + 1.502,63 = 2.411,72 → X = 2.411,72×1,21 = 2.918,18 (identik!).</p>
  <ul>
    <li>Latihan: uji kembali pada T = 3.</li>
    <li>Latihan: sebutkan syarat bahwa invariansi hanya berlaku selama bunga bersifat majemuk tetap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus bunga majemuk.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar kebebasan memilih titik fokus termudah di Bab 3. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Mengisolasi satu pembayaran tak diketahui X</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan nilai linear satu variabel X ketika tanggal jatuh temponya dan i sudah diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pindahkan seluruh suku bernilai diketahui ke satu ruas.</li>
    <li>Bagi dengan koefisien (1+i)^{T - t_X}.</li>
    <li>Tips: pilih T = t_X agar koefisien X tepat sama dengan 1!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih tanggal fokus tepat pada tanggal pembayaran X (T = t_X) langsung menghilangkan operasi pembagian akhir (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biasakan memilih T = t_X bila hanya ada satu nilai X tak diketahui.</p>
  <ul>
    <li>Set T = t_X.</li>
    <li>Jumlahkan seluruh nilai sisi lain yang sudah dipindahkan ke t_X.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kewajiban 5.000 di t = 0 dilunasi dengan 2.000 di t = 1 dan X di t = 4 pada i = 6%. Pilih T = 4: 5.000(1,06)^4 = 2.000(1,06)^3 + X → 6.312,38 = 2.382,03 + X → X = 3.930,35.</p>
  <ul>
    <li>Latihan: periksa hasil di T = 0 (2.000/1,06 + 3.930,35/1,06^4 = 5.000,00).</li>
    <li>Latihan: hitung X bila i = 8%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Persamaan linear satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada penjadwalan ulang utang. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Pembayaran pengganti ganda bernilai sama (X di dua tanggal)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan nilai pembayaran seragam X yang jatuh di dua atau lebih tanggal berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi kanan berbentuk X(1+i)^{T-t_1} + X(1+i)^{T-t_2}.</li>
    <li>Faktorkan X keluar sebagai pengali jumlah faktor diskonto.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip faktorisasi mengisolasi X dengan membagi total sisi kiri oleh jumlah koefisien waktu sisi kanan (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih T = 0 untuk menyederhanakan penulisan pangkat negatif v^t.</p>
  <ul>
    <li>Hitung jumlah faktor koefisien k = v^{t_1} + v^{t_2}.</li>
    <li>Hitung X = PV_kewajiban / k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: utang 10.000 di t = 0 dilunasi dua kali sama besar X di t = 2 dan t = 5 pada i = 8%. Fokus T = 0: 10.000 = X(1,08^{-2} + 1,08^{-5}) = X(0,857339 + 0,680583) = 1,537922X → X = 6.502,28.</p>
  <ul>
    <li>Latihan: cek saldo pinjaman di t = 5 setelah kedua pembayaran (harus tepat 0,00!).</li>
    <li>Latihan: bandingkan 2X = 13.004,56 terhadap pokok 10.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dapat diperluas ke 3 atau lebih pembayaran tak berjarak sama.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering muncul dalam restrukturisasi pinjaman. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Peringatan perbedaan bunga sederhana vs bunga majemuk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat mengapa pada bunga sederhana pilihan tanggal fokus memengaruhi nilai X.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor bunga sederhana (1 + i·t) tidak bersifat perkalian berantai.</li>
    <li>Oleh karena itu tanggal fokus wajib disepakati di kontrak bila memakai bunga sederhana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bunga sederhana, (1 + i·t_1)(1 + i·t_2) ≠ 1 + i(t_1 + t_2) sehingga invariansi tanggal fokus gagal (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pastikan asumsi bunga majemuk sebelum memindahkan tanggal fokus bebas.</p>
  <ul>
    <li>Periksa kata kunci 'majemuk' vs 'sederhana'.</li>
    <li>Jika sederhana, patuhi tanggal fokus yang ditentukan soal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan 1.000 dari t = 0 ke t = 2 lalu ke t = 4 dengan bunga sederhana 10% memberi 1.200 × 1,20 = 1.440, berbeda dari langsung 1.000 × 1,40 = 1.400!</p>
  <ul>
    <li>Latihan: tunjukkan bahwa pada bunga majemuk 10% kedua cara sama-sama memberi 1.464,10.</li>
    <li>Latihan: simpulkan keunggulan bunga majemuk dalam persamaan nilai.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Peringatan konseptual singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menuju pemilihan titik fokus Bab 3. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Memilih Titik Fokus (Focal Date)</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih seni memilih tanggal fokus paling cerdas—t = 0, t = n, atau tepat di tanggal variabel X—agar perhitungan menjadi sesingkat dan seakurat mungkin. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Keunggulan fokus t = 0 (nilai sekarang bersih)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan t = 0 ketika semua arus kas terjadi di masa depan atau saat membandingkan harga beli saat ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghindari pangkat positif besar pada investasi jangka panjang.</li>
    <li>Cocok langsung dengan kalkulator NPV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada fokus T = 0, seluruh arus kas menggunakan faktor v^{t_k} = (1 + i)^{-t_k} yang bernilai antara 0 dan 1 (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih T = 0 jika pertanyaan menyebut 'nilai tunai hari ini' atau membandingkan dua kontrak.</p>
  <ul>
    <li>Tarik seluruh arus kas mundur ke t = 0.</li>
    <li>Gunakan v^t standar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arus kas (1, 1.000), (2, 1.500), (3, 2.000) pada i = 8% memberi PV = 3.799,60.</p>
  <ul>
    <li>Latihan: sebutkan mengapa T = 0 disukai dalam penilaian proyek.</li>
    <li>Latihan: cek bahwa faktor diskonto v selalu &lt; 1 untuk i &gt; 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Strategi fokus awal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Keunggulan fokus t = n (nilai akhir akumulasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan t = n ketika seluruh transaksi melibatkan tabungan bertahap menuju satu target pencairan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua pangkat bernilai positif atau nol sehingga menghindari pembagian.</li>
    <li>Langsung terbaca sebagai saldo rekening di akhir tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada fokus T = n, faktor pemajemukan (1 + i)^{n - t_k} ≥ 1 meminimalkan risiko galat pembulatan pecahan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih T = n bila soal berakhir dengan pelunasan akhir atau target saldo.</p>
  <ul>
    <li>Majemukkan tiap setoran ke tanggal akhir n.</li>
    <li>Jumlahkan seluruh saldo akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data (1, 1.000), (2, 1.500), (3, 2.000) di T = 3 pada i = 8%: 1.000(1,08^2) + 1.500(1,08) + 2.000 = 4.786,40.</p>
  <ul>
    <li>Latihan: perhatikan arus kas terakhir (2.000) tidak perlu dikali faktor bunga.</li>
    <li>Latihan: cek perbandingan terhadap T = 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Strategi fokus akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna pada kasus dana pensiun. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Strategi fokus tepat di tanggal variabel X</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan T = t_X untuk menyelesaikan X dalam satu baris tanpa pembagian akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien X selalu tepat 1.</li>
    <li>Menghemat satu langkah aljabar dan satu kali pembulatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menetapkan T = t_X mengubah persamaan nilai menjadi ekspresi eksplisit langsung X = V_sisi_lain(t_X) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari tanggal variabel tunggal X lalu tandai sebagai titik fokus.</p>
  <ul>
    <li>Jika X ada di t = 2, set T = 2.</li>
    <li>Pindahkan semua kas lain ke t = 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: utang 4.000 di t = 0, bayar 1.500 di t = 1, sisa X di t = 2 (i = 5%). Fokus T = 2: 4.000(1,05^2) = 1.500(1,05) + X → 4.410 - 1.575 = 2.835,00.</p>
  <ul>
    <li>Latihan: bandingkan jumlah langkah terhadap T = 0.</li>
    <li>Latihan: uji balik di T = 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Strategi fokus variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan terbaik penyelesaian cepat. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Strategi fokus di tengah untuk arus kas bilateral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tanggal di tengah rentang waktu saat sebagian kas berada di masa lalu dan sebagian di masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurangi eksponen maksimum baik positif maupun negatif.</li>
    <li>Menjaga angka antara tetap moderat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus di tanggal tengah menyeimbangkan panjang rantai pemajemukan dan pendiskontoan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik tengah saat rentang transaksi sangat panjang (mis. t = 0 hingga t = 20).</p>
  <ul>
    <li>Gunakan T = 10 untuk data 0..20.</li>
    <li>Periksa tanda pangkat (+) untuk t &lt; 10 dan (−) untuk t &gt; 10.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada t = {0, 2, 4, 6}, memilih T = 3 menjaga eksponen paling besar hanya ±3.</p>
  <ul>
    <li>Latihan: tentukan tanda eksponen untuk kas di t = 1 dan t = 5 saat fokus T = 3.</li>
    <li>Latihan: jelaskan kapan fokus tengah lebih unggul dibanding T = 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tips stabilitas hitungan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan saat menggabungkan transaksi lampau dan rencana mendatang. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Uji konsistensi perpindahan fokus T_1 ke T_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa perpindahan fokus melalui perkalian (1+i)^{T_2-T_1} selalu akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>V(T_2) = V(T_1)·(1+i)^{T_2-T_1}.</li>
    <li>Jika tidak sama, pasti ada satu arus kas yang salah pangkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas perpindahan fokus bertindak sebagai uji audit instan atas seluruh persamaan nilai (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu soal dan selesaikan di dua titik fokus berbeda sebagai validasi ganda.</p>
  <ul>
    <li>Hitung V(0) dan V(3).</li>
    <li>Verifikasi V(3) / V(0) == (1+i)^3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Bab 1D, 4.786,40 / 3.799,60 = 1,259712 = 1,08^3 (tepat!).</p>
  <ul>
    <li>Latihan: hitung V(2) untuk arus kas yang sama (4.431,85).</li>
    <li>Latihan: catat kapan selisih 0,01 semata-mata akibat pembulatan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi fondasi sebelum arus kas banyak titik di Bab 4. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Arus Kas pada Beberapa Titik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengorganisasi transaksi multi-tanggal, pecahan tahun, dan penggabungan arus kas di hari yang sama sebelum masuk ke penilaian NPV. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Pemetaan banyak tanggal tak berurutan menjadi kronologis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun transaksi acak dari memo kontrak ke urutan waktu t_1 &lt; t_2 &lt; ... &lt; t_m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi tanggal menaik.</li>
    <li>Pencegahan duplikasi transaksi.</li>
    <li>Identifikasi celah periode kosong.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurutan kronologis mempermudah pelacakan pangkat diskonto serta validasi saldo berjalan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin semua pasangan (tanggal, nilai) lalu urutkan berdasarkan tanggal paling awal.</p>
  <ul>
    <li>Tandai tanggal kontrak sebagai t = 0.</li>
    <li>Hitung selisih hari/bulan/tahun tiap baris terhadap t = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Data acak: {(3, 2.000), (1, 1.500), (0, -4.000), (2, 1.000)} diurutkan menjadi (0, -4.000), (1, 1.500), (2, 1.000), (3, 2.000).</p>
  <ul>
    <li>Urutkan {(4, 900), (0, -1.200), (2, 500), (1, 400)}.</li>
    <li>Cek jumlah nominal bersih kedua urutan (600).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pada penyusunan garis waktu transaksi diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan kerapian bagi seluruh perhitungan NPV Bab 5. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Faktor diskonto untuk tanggal pecahan tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai sekarang kas yang jatuh di tengah tahun (mis. bulan ke-6, ke-9, atau ke-18).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksponen pecahan t = m/12.</li>
    <li>Pemajemukan eksak (1+i)^{m/12}.</li>
    <li>Konvensi jumlah hari aktual/365 vs 30/360.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bunga majemuk eksak pada waktu pecahan t = 0,5 tahun memakai faktor v^{0,5} = 1 / √(1 + i) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan semua waktu pecahan sebagai rasio bulan terhadap 12 sebelum menekan tombol pangkat kalkulator.</p>
  <ul>
    <li>Ubah 6 bulan → 0,5 tahun; 9 bulan → 0,75 tahun.</li>
    <li>Gunakan minimal enam angka desimal pada faktor pecahan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kas Rp2.000 diterima 18 bulan lagi (t = 1,5) pada i = 8%/thn efektif memberi PV = 2.000 / 1,08^{1,5} = 1.781,95.</p>
  <ul>
    <li>Hitung PV Rp1.500 pada bulan ke-6 dengan i = 9% (1.436,74).</li>
    <li>Bandingkan terhadap hasil jika dibulatkan kasar ke t = 1.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bunga majemuk teoritis pecahan tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung transaksi riil kuartalan dan semesteran di Bab 14. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Penyatuan beberapa kas yang jatuh di tanggal identik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meringkas dua atau lebih penerimaan/pembayaran yang muncul bersamaan pada tanggal t yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlahkan nilai bersih bertanda: CF_net(t) = Σ CF_j(t).</li>
    <li>Mengurangi banyaknya suku dalam persamaan nilai.</li>
    <li>Menghindari penghitungan faktor diskonto berulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat distributif perkalian menjamin (A + B)·v^t = A·v^t + B·v^t sehingga kas se-tanggal dapat disatukan lebih dulu (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terdapat tanggal kembar pada daftar kronologis sebelum menulis faktor v^t.</p>
  <ul>
    <li>Gabungkan pemasukan dan pengeluaran pada tanggal t yang sama.</li>
    <li>Gunakan hasil bersih CF_net(t) dalam tabel DCF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada t = 2 terjadi pemasukan +5.000 dan biaya perawatan -1.200; keduanya cukup ditulis sebagai satu entri bersih (2, +3.800).</p>
  <ul>
    <li>Gabungkan transaksi t = 3 berupa pemasukan 7.500, pajak -900, dan bonus 400 (bersih: +7.000).</li>
    <li>Pastikan tidak ada tanda yang tertukar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan aljabar sebelum evaluasi nilai waktu uang.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersingkat tabel arus masuk/keluar Bab 6. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Pelacakan saldo rekening berjalan di tiap tanggal kas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung saldo akhir setelah setiap transaksi dengan memajemukkan saldo sebelumnya sepanjang selisih waktu Δt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo baru = Saldo lama × (1+i)^{Δt} + CF_t.</li>
    <li>Cocok untuk audit rekening koran atau pinjaman fleksibel.</li>
    <li>Saldo negatif menandakan posisi utang bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi saldo antar-tanggal S_k = S_{k-1}(1 + i)^{t_k - t_{k-1}} + CF_k ekuivalen dengan nilai fokus V(t_k) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang jeda Δt di antara dua baris berturut-turut, majemukkan saldo, lalu tambahkan CF_t.</p>
  <ul>
    <li>Catat saldo awal tepat sesudah t = 0.</li>
    <li>Verifikasi saldo akhir tepat sama dengan FV seluruh transaksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Setor 3.000 (t=0), tarik 1.000 (t=2), setor 500 (t=3) pada i = 5%. Saldo t=2: 3.000×1,05^2 - 1.000 = 2.307,50; saldo t=3: 2.307,50×1,05 + 500 = 2.922,88.</p>
  <ul>
    <li>Hitung saldo pada t = 4 bila tidak ada kas baru (3.069,02).</li>
    <li>Cek kesesuaian terhadap PV_0 × 1,05^4.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada rekening berbunga majemuk tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mekanisme audit kunci pada Bab 15 dan Bab 18. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan kelengkapan seluruh transaksi naratif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring kalimat soal cerita agar tidak ada biaya tersembunyi, uang muka, atau nilai sisa yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sorot seluruh angka nominal dan penanda waktu.</li>
    <li>Periksa adanya nilai sisa (salvage value) di akhir umur aset.</li>
    <li>Bandingkan jumlah baris tabel dengan jumlah frasa kas di soal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan identifikasi arus kas menentukan ketepatan input sebelum teknik matematika apa pun dijalankan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nomor urut pada setiap nominal uang di teks soal lalu centang saat masuk tabel.</p>
  <ul>
    <li>Tandai arus kas di t = 0 secara terpisah (uang muka/instalasi).</li>
    <li>Tandai arus kas penutup di t = n (nilai residu).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memo pembelian mesin: harga 12.000 (t=0), ongkos pasang 1.000 (t=0), kas tahun 1–2 sebesar 5.000, nilai jual bekas 3.000 (t=2) → tabel bersih: (0, -13.000), (1, 5.000), (2, 8.000).</p>
  <ul>
    <li>Identifikasi entri yang hilang bila hanya mencatat 12.000 di t = 0.</li>
    <li>Susun tabel bersih untuk proyek 3 tahun serupa.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup tahap penyiapan data transaksi multi-tanggal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyerahkan tabel bersih langsung ke perhitungan NPV Bab 5. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Nilai Sekarang Arus Campuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tabel arus kas terdiskonto (DCF) guna menghitung nilai sekarang bersih (NPV) untuk proyek atau transaksi dengan arus kas berubah-ubah. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Penyusunan tabel DCF empat kolom yang rapi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformat perhitungan arus kas campuran ke dalam kolom Periode, Arus Kas, Faktor Diskonto, dan Nilai Sekarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom t, CF_t, v^t = (1+i)^{-t}, dan PV_t.</li>
    <li>Baris penjumlahan Σ PV_t di bagian paling bawah.</li>
    <li>Memudahkan pemeriksaan cepat atas kesalahan ketik satu sel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan tabel DCF mengisolasi kontribusi nilai waktu uang dari setiap periode secara transparan (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kolom v^t berurutan dengan membagi baris sebelumnya oleh (1 + i).</p>
  <ul>
    <li>Pastikan v^0 = 1,000000.</li>
    <li>Kalikan CF_t × v^t per baris lalu jumlahkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (1, 1.000), (2, 2.000), (3, 2.500) pada i = 8%: 925,93 + 1.714,68 + 1.984,58 = 4.625,19.</p>
  <ul>
    <li>Tambahkan baris t = 4 sebesar 1.000 (PV_4 = 735,03).</li>
    <li>Verifikasi ulang v^3 = 1/1,08^3 = 0,793832.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format manual untuk proyek hingga 6 periode.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk pengambilan keputusan NPV Bab 5B. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi NPV positif, nol, dan negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca makna ekonomis angka NPV bersih dari investasi bernilai awal negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>NPV &gt; 0: imbal hasil melampaui biaya modal i (layak secara finansial).</li>
    <li>NPV = 0: imbal hasil tepat sama dengan i (impas nilai waktu).</li>
    <li>NPV &lt; 0: imbal hasil di bawah i (merugikan relatif terhadap alternatif i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NPV dirumuskan NPV(i) = Σ_{t=0}^n CF_t (1 + i)^{-t} dan mengukur tambahan kekayaan bersih hari ini (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai absolut PV arus masuk terhadap besar investasi awal CF_0.</p>
  <ul>
    <li>Hitung PV seluruh arus kas t ≥ 1.</li>
    <li>Kurangkan biaya awal |CF_0|.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek [(0, -10.000), (1, 3.000), (2, 4.000), (3, 5.000)]: pada i = 10%, PV masuk = 9.789,63, sehingga NPV = -210,37 (negatif tipis, di bawah biaya modal 10%).</p>
  <ul>
    <li>Evaluasi ulang pada i = 8% (NPV = 176,29, positif!).</li>
    <li>Tentukan kesimpulan kelayakan pada kedua suku bunga.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memakai kriteria tanda NPV dasar; kajian modal lanjut berada di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kurva sensitivitas di Bab 16. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Arus kas non-konvensional dengan perubahan tanda ganda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pola arus kas yang berubah tanda lebih dari sekali akibat biaya renovasi atau penutupan di akhir umur proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: keluar (−) di t = 0, masuk (+) di t = 1..2, keluar (−) lagi di t = 3.</li>
    <li>NPV tetap tunggal dan sah untuk satu i tertentu.</li>
    <li>Risiko munculnya lebih dari satu akar IRR (di luar cakupan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut aturan tanda Descartes, arus kas dengan k perubahan tanda dapat menghasilkan hingga k akar IRR berbeda, namun NPV(i) tetap bernilai tunggal (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetap hitung NPV secara normal memakai v^t untuk setiap periode tanpa mencampur tanda.</p>
  <ul>
    <li>Hitung tanda minus penuh pada biaya penutupan t = n.</li>
    <li>Waspadai bila diminta mencari IRR tunggal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek tambang [(0, -5.000), (1, 4.500), (2, 4.500), (3, -3.500)] pada i = 10%: PV = -5.000 + 4.090,91 + 3.719,01 - 2.629,60 = +180,32.</p>
  <ul>
    <li>Sebutkan banyak perubahan tanda pada arus kas tambang tersebut (2 kali).</li>
    <li>Cek nilai NPV jika biaya reklamasi naik menjadi -4.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan fenomena non-konvensional tanpa memecahkan akar ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kehati-hatian pembaca saat berjumpa IRR di Buku 16. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Dampak kenaikan suku bunga diskonto terhadap NPV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara langsung angka NPV proyek konvensional ketika bunga naik dari 8% ke 12%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>i tinggi menekan nilai sekarang arus kas jauh lebih keras.</li>
    <li>Pada proyek [(0, -10.000), (1, 3.000), (2, 4.000), (3, 5.000)]: NPV(8%) = 176,29, NPV(10%) = -210,37, NPV(12%) = -573,75.</li>
    <li>Terjadi peralihan tanda antara 8% dan 10%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk arus kas konvensional (negatif di awal, positif sesudahnya), NPV(i) adalah fungsi turun monoton ketat terhadap i (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung minimal dua titik bunga untuk melihat seberapa cepat NPV menyusut.</p>
  <ul>
    <li>Amati selisih NPV per kenaikan 2% bunga.</li>
    <li>Catat rentang tempat NPV melintasi angka nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan i dari 8% ke 12% (+4 poin persen) memangkas NPV proyek sebesar 750,05 dari untung menjadi rugi!</p>
  <ul>
    <li>Taksir kasar di sekitar bunga berapa NPV = 0 (dekat 9%).</li>
    <li>Jelaskan arti ekonomi titik potong nol tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis dua–tiga titik sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk interpolasi bunga pada Bab 8. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Rasio manfaat-biaya terdiskonto (profitability index)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbandingan sederhana antara PV seluruh manfaat terhadap besar investasi awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PI = PV_masuk / |CF_0|.</li>
    <li>PI &gt; 1 tepat setara dengan NPV &gt; 0.</li>
    <li>Membantu membandingkan dua proyek dengan skala modal berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks profitabilitas menormalisasi NPV terhadap tiap satu rupiah modal yang ditanamkan (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi jumlah PV arus kas masuk dengan nilai mutlak biaya awal.</p>
  <ul>
    <li>Pastikan pembilang hanya memuat arus masuk terdiskonto.</li>
    <li>Pastikan penyebut positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada proyek Subbab 5B dengan i = 8%: PV_masuk = 10.176,29, modal = 10.000, sehingga PI = 1.018 (&gt; 1, layak).</p>
  <ul>
    <li>Hitung PI pada i = 10% (0.979, &lt; 1).</li>
    <li>Hubungkan kembali ke tanda NPV.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengantar rasio tunggal; pemeringkatan portofolio proyek menjadi milik Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan beralih ke pemisahan masuk/keluar Bab 6. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Arus Masuk dan Arus Keluar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memisahkan pencatatan penerimaan dan pengeluaran ke dalam dua aliran berbeda untuk memudahkan analisis titik impas waktu uang dan audit akhir. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Pemisahan sub-tabel penerimaan dan sub-tabel pengeluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan tanda dengan mengelompokkan semua arus masuk di tabel kiri dan semua keluar di tabel kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran masuk (inflow): pendapatan, nilai jual kembali, pencairan pinjaman.</li>
    <li>Aliran keluar (outflow): modal awal, biaya operasi, angsuran.</li>
    <li>Jumlah bersih = Total masuk − Total keluar per tanggal fokus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan eksplisit memudahkan pemeriksaan silang antara sudut pandang pembeli dan penjual (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan semua angka ber-tanda + ke blok A dan angka ber-tanda − ke blok B sebelum mendiskontokan.</p>
  <ul>
    <li>Labeli blok A sebagai 'Penerimaan'.</li>
    <li>Labeli blok B sebagai 'Pengeluaran'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu bisnis mencatat masuk (1, 4.000), (2, 5.000) dan keluar (0, 6.000), (2, 1.000). Pemisahan dua blok mencegah lupa mengurangkan biaya tahun ke-2.</p>
  <ul>
    <li>Hitung kas bersih per tahun dari kedua blok tersebut (t=0: -6.000, t=1: +4.000, t=2: +4.000).</li>
    <li>Cek kesesuaian total nominal (+2.000).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format pengorganisasian transaksi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada Subbab 6B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi independen PV_masuk dan PV_keluar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai sekarang kedua blok terpisah sebelum mengurangkannya menjadi nilai bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV_masuk = Σ CF_in · v^t.</li>
    <li>PV_keluar = Σ CF_out · v^t.</li>
    <li>NPV = PV_masuk − PV_keluar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan langsung kedua bilangan positif PV_masuk dan PV_keluar untuk menilai apakah penerimaan menutup seluruh beban biaya modal (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanggal fokus t = 0 bagi kedua sub-tabel.</p>
  <ul>
    <li>Jumlahkan blok masuk setelah didiskonto.</li>
    <li>Jumlahkan blok keluar setelah didiskonto lalu ambil selisih.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh 6A pada i = 8%: PV_masuk = 4.000/1,08 + 5.000/1,08^2 = 7.990,40; PV_keluar = 6.000 + 1.000/1,08^2 = 6.857,34; selisih bersih = +1.133,06.</p>
  <ul>
    <li>Hitung PV_bersih langsung dari arus kas bersih [-6.000, 4.000, 4.000] (harus tepat +1.133,06!).</li>
    <li>Uji dampak kenaikan i ke 10%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian dua blok terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar persamaan keseimbangan Bab 6C. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Kondisi impas diskonto (PV_masuk = PV_keluar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kapan arus masuk tepat cukup mengembalikan seluruh arus keluar beserta bunga i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV_masuk − PV_keluar = 0.</li>
    <li>Pada pinjaman, kondisi ini menentukan besar cicilan yang adil.</li>
    <li>Pada proyek, kondisi ini menentukan harga jual impas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan nilai yang seimbang selalu mencerminkan kondisi PV_masuk = PV_keluar pada tingkat bunga pasar i (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur satu penerimaan atau pengeluaran sebagai variabel X agar kedua blok bernilai sama persis.</p>
  <ul>
    <li>Hitung nilai blok yang lengkap.</li>
    <li>Tetapkan nilai blok lain sama dengannya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika PV_keluar suatu proyek adalah 6.857,34 pada i = 8%, maka arus masuk tunggal di t = 2 harus sebesar 6.857,34 × 1,08^2 = 7.998,40 agar impas.</p>
  <ul>
    <li>Bandingkan dengan penerimaan aktual 7.990,40 pada contoh 6B (selisih sepadan bunga).</li>
    <li>Sebutkan kapan impas tercapai lebih cepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berbatas pada satu parameter impas.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat intuitif konsep pinjaman Buku 10. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Waktu balik modal nominal dibanding terdiskonto</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan payback period biasa dari discounted payback period yang memperhitungkan nilai waktu uang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Payback nominal menjumlahkan CF mentah hingga ≥ 0.</li>
    <li>Discounted payback menjumlahkan PV_t hingga ≥ 0.</li>
    <li>Discounted payback selalu lebih lama daripada payback nominal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena faktor v^t &lt; 1 untuk i &gt; 0, pengembalian modal secara terdiskonto selalu membutuhkan waktu lebih panjang dibanding nominal (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu kolom 'Saldo PV Kumulatif' pada tabel DCF untuk menemukan tahun balik modal.</p>
  <ul>
    <li>Catat tahun terakhir saldo negatif.</li>
    <li>Tambahkan proporsi kekurangan dibagi PV tahun berikutnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Investasi -5.000 dengan masuk 3.000 (t=1) dan 3.000 (t=2) pada i = 10%. Nominal: balik modal di 1,67 thn. Terdiskonto: PV_1=2.727,27 (sisa -2.272,73), PV_2=2.479,34 → balik modal di 1 + 2.272,73/2.479,34 = 1,92 thn.</p>
  <ul>
    <li>Hitung selisih kedua waktu balik modal (0,25 tahun / 3 bulan).</li>
    <li>Jelaskan mengapa arus kas besar di t=1 mempercepat keduanya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konsep perbandingan dasar tanpa kebijakan perusahaan tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif waktu pengembalian investasi. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Efek percepatan satu penerimaan besar satu tahun lebih awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi tambahan kekayaan bersih ketika satu arus kas besar diterima lebih cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memajukan CF dari t ke t-1 menaikkan PV sebesar CF·(v^{t-1} - v^t) = CF·i·v^t.</li>
    <li>Makin tinggi bunga i, makin besar nilai percepatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan waktu satu periode memberi nilai tambah tepat sebesar bunga satu periode atas nilai sekarang kas tersebut (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih langsung antara v^{t-1} dan v^t lalu kalikan dengan nominal kas.</p>
  <ul>
    <li>Cek pada i = 10%, CF = 10.000 dimajukan dari t = 3 ke t = 2.</li>
    <li>Selisih = 10.000(1,1^{-2} - 1,1^{-3}) = +751,31.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mempercepat penagihan piutang sebesar 10.000 satu tahun lebih awal pada i = 10% menambah kekayaan bersih sebesar 751,31 hari ini.</p>
  <ul>
    <li>Hitung tambahan nilai bila bunga hanya 5% (+431,92).</li>
    <li>Tarik simpulan tentang pentingnya manajemen waktu kas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu pergeseran kas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat nyata nilai waktu uang dalam operasional usaha. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Waktu Ekivalen Tunggal (Equated Time)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik menggabungkan beberapa kewajiban jatuh tempo berbeda menjadi satu pembayaran tunggal bernilai nominal total sama pada satu tanggal rata-rata tertimbang. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Pengertian metode waktu ekivalen tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pertanyaan inti: kapan satu cek sebesar S = Σ CF_k harus dibayar agar setara dengan seluruh kewajiban terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nominal pembayaran tunggal sama dengan jumlah seluruh nominal CF_k.</li>
    <li>Hanya tanggal bayar t* yang dicari.</li>
    <li>Persamaan dasar: S · v^{t*} = Σ CF_k · v^{t_k}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu ekivalen tunggal t* memenuhi persamaan (Σ CF_k)(1 + i)^{-t*} = Σ CF_k (1 + i)^{-t_k} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh CF_k bertanda sama (seluruhnya utang atau seluruhnya piutang) sebelum memakai metode ini.</p>
  <ul>
    <li>Hitung S = Σ CF_k.</li>
    <li>Hitung PV = Σ CF_k v^{t_k}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kewajiban (1, 1.000), (2, 2.000), (3, 3.000) memiliki total nominal S = 6.000. Nilai kini pada i = 8% adalah 5.022,10.</p>
  <ul>
    <li>Sebutkan rentang logis t* (wajib di antara 1 dan 3).</li>
    <li>Jelaskan mengapa t* lebih dekat ke 3 daripada ke 1 (nominal terbesar ada di t = 3).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk arus kas bertanda seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Diselesaikan secara pendekatan di Subbab 7B dan eksak di Subbab 7C. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Pendekatan cepat rata-rata tertimbang tanpa logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung taksiran t_approx = Σ(t_k · CF_k) / Σ CF_k memakai bobot nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup perkalian dan penjumlahan sederhana.</li>
    <li>Tidak bergantung pada nilai suku bunga i.</li>
    <li>Cocok untuk taksiran lisan atau ujian tanpa kalkulator ilmiah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan linear waktu ekivalen menetapkan t_approx = (Σ t_k CF_k) / (Σ CF_k) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil kali t_k × CF_k untuk tiap utang, jumlahkan, lalu bagi dengan total nominal S.</p>
  <ul>
    <li>(1×1.000) + (2×2.000) + (3×3.000) = 14.000.</li>
    <li>Bagi 14.000 dengan 6.000 = 2,333 tahun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kewajiban contoh Bab 7A, t_approx = 14.000 / 6.000 = 2,33 tahun (2 tahun 4 bulan).</p>
  <ul>
    <li>Hitung t_approx jika ketiga utang bernilai sama 2.000 (tepat 2,00 tahun).</li>
    <li>Konversi 2,333 tahun menjadi tahun dan bulan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berupa pendekatan linear orde pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan nilai eksak di Subbab 7C. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Waktu ekivalen eksak menggunakan logaritma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan solusi tepat t* pada bunga majemuk memakai logaritma natural ln.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi (1+i)^{t*} = S / PV.</li>
    <li>Ambil ln kedua ruas: t* = ln(S / PV) / ln(1+i).</li>
    <li>Akurat penuh pada bunga i berapa pun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula eksak waktu ekivalen pada bunga majemuk i adalah t* = ln(Σ CF_k / PV) / ln(1 + i) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV terlebih dahulu dengan ketelitian tinggi sebelum membagi S / PV.</p>
  <ul>
    <li>S = 6.000, PV = 5.022,10.</li>
    <li>S / PV = 1.194719.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada i = 8%: t* = ln(1.194719) / ln(1,08) = 2.3117 tahun (≈ 2 tahun 3,7 bulan).</p>
  <ul>
    <li>Bandingkan selisih t_approx - t* (0.0216 tahun).</li>
    <li>Uji balik nilai 6.000 / 1,08^{t*} (kembali tepat 5.022,10!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan logaritma untuk ketepatan eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam evaluasi jatuh tempo rata-rata obligasi. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Bukti mengapa t_approx selalu ≥ t*</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif hubungan arah bias antara pendekatan linear dan solusi eksak majemuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi f(t) = e^{-δt} bersifat cembung (convex).</li>
    <li>Menurut ketimpangan Jensen, rata-rata nilai fungsi ≥ fungsi dari rata-rata.</li>
    <li>Akibatnya t_approx selalu melebihkan tanggal bayar sebenarnya (bias menguntungkan debitur).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua i &gt; 0 dan tanggal berbeda, ketimpangan Jensen menjamin t* &lt; t_approx secara ketat (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta t* &lt; t_approx sebagai uji cepat kebenaran hitungan logaritma Anda.</p>
  <ul>
    <li>Cek hasil eksak Anda.</li>
    <li>Jika t* &gt; t_approx, pasti ada kesalahan tekan tombol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 7B–C: t* = 2,310 tahun &lt; t_approx = 2,333 tahun (terbukti konsisten dengan Jensen!).</p>
  <ul>
    <li>Cek saat i = 15% apakah celah makin lebar (ya, fungsi eksponensial makin melengkung).</li>
    <li>Cek saat seluruh tanggal sama (keduanya identik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Argumen konseptual kecembungan fungsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keraguan perbedaan kedua rumus. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Kapan pendekatan cepat cukup memadai untuk praktik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas toleransi galat antara pendekatan linear dan eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat i rendah (&lt; 6%) dan rentang waktu sempit (&lt; 3 tahun), selisih hanya hitungan hari.</li>
    <li>Saat i tinggi atau tenor panjang (&gt; 10 tahun), wajib memakai rumus eksak ln.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat waktu ekivalen bertambah kira-kira sebanding dengan tingkat bunga i dan varians sebaran tanggal pembayaran (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung t_approx dulu sebagai tebakan awal, lalu gunakan eksak bila kontrak bernilai besar.</p>
  <ul>
    <li>Uji beda dalam satuan hari (×365).</li>
    <li>Untuk utang jutaan/miliaran, selalu pakai nilai eksak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih 0,023 tahun pada contoh 7C setara dengan sekitar 8,5 hari kalender.</p>
  <ul>
    <li>Taksir selisih rupiah bunga pada pokok 6.000 jika geser 8,5 hari.</li>
    <li>Rangkum aturan praktis memilih eksak vs pendekatan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebelum pencarian tingkat bunga Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga akurasi waktu dalam penyelesaian kontrak. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Tingkat Pengembalian dari Persamaan Nilai</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih cara mencari tingkat bunga efektif tersirat i ketika seluruh arus kas dan tanggalnya sudah diketahui, baik secara kuadratik eksak maupun interpolasi linear. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Mengubah persamaan nilai menjadi bentuk fungsi f(i) = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan seluruh arus kas ke satu sisi sehingga tingkat bunga dicari sebagai akar fungsi NPV(i) = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pindahkan semua suku ke ruas kiri.</li>
    <li>Variabel i tidak dapat selalu diisolasi secara aljabar untuk n ≥ 3.</li>
    <li>Nilai akar f(i) = 0 inilah tingkat imbal hasil tersirat (yield/IRR).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kanonik pencarian bunga adalah f(i) = Σ_{k=0}^m CF_k (1 + i)^{-t_k} = 0 untuk i &gt; -1 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan v = 1/(1+i) agar bentuk terlihat sebagai polinomial biasa dalam v.</p>
  <ul>
    <li>Susun pangkat v dari tertinggi ke terendah.</li>
    <li>Cek apakah derajat polinomial ≤ 2 (bisa rumus kuadratik) atau ≥ 3 (numerik).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus [(0, -1.000), (1, 600), (2, 600)] menghasilkan 1.000 - 600v - 600v^2 = 0 → 3v^2 + 3v - 5 = 0.</p>
  <ul>
    <li>Tuliskan bentuk polinomial v untuk [(0, -500), (1, 300), (2, 300)].</li>
    <li>Sebutkan derajat polinomialnya (derajat 2).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perumusan persamaan; optimasi multi-proyek milik Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung penyelesaian kuadratik Subbab 8B. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Solusi eksak memakai substitusi v dan rumus kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan nilai i tepat tanpa iterasi untuk transaksi berdurasi maksimal dua periode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan av^2 + bv + c = 0 untuk v &gt; 0.</li>
    <li>Hitung i = (1 / v) - 1.</li>
    <li>Tolak akar negatif yang tidak bermakna ekonomis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi v = (1 + i)^{-1} mempermudah penyelesaian eksak persamaan nilai berderajat dua (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil hanya akar positif v &gt; 0 lalu balikkan menjadi i = 1/v - 1.</p>
  <ul>
    <li>Dari 3v^2 + 3v - 5 = 0: v = (-3 + √(9 + 60)) / 6 = (-3 + 8,3066)/6 = 0,8844.</li>
    <li>Hitung i = 1/0,8844 - 1 = 13,07%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi: 600/1,1307 + 600/1,1307^2 = 530,64 + 469,36 = 1.000,00 (cocok tepat!).</p>
  <ul>
    <li>Selesaikan untuk [(0, -1.000), (1, 500), (2, 660)] (v = 1/1,1 → i = 10,00%).</li>
    <li>Jelaskan mengapa akar negatif v ditolak.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada transaksi dua periode.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi contoh tepat sebelum interpolasi numerik Subbab 8C–D. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Mengurung akar bunga dengan dua tebakan berlawanan tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan interval sempit [i_1, i_2] di mana f(i_1) &gt; 0 dan f(i_2) &lt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurut Teorema Nilai Antara, akar pasti berada di antara i_1 dan i_2.</li>
    <li>Makin sempit interval (mis. selebar 1%–2%), makin akurat hasil interpolasi.</li>
    <li>Gunakan tebakan awal dari rasio keuntungan rata-rata tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f kontinu serta f(i_1) &gt; 0 dan f(i_2) &lt; 0, maka terdapat minimal satu akar i* ∈ (i_1, i_2) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai bulat mudah seperti 8%, 10%, 12% terlebih dahulu untuk menemukan perubahan tanda.</p>
  <ul>
    <li>Catat nilai f(i_1) positif.</li>
    <li>Catat nilai f(i_2) negatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek Subbab 5B [(0, -10.000), (1, 3.000), (2, 4.000), (3, 5.000)]: pada i = 8%, NPV = 176,29 (&gt; 0); pada i = 10%, NPV = -210,37 (&lt; 0). Akar terkurung dalam [8%, 10%]!</p>
  <ul>
    <li>Tentukan arah perubahan tebakan bila NPV(10%) masih positif (naikkan i ke 12%).</li>
    <li>Persempit rentang menjadi [8%, 9%] bila perlu.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Langkah pengurungan awal metode numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dilanjutkan oleh interpolasi linear Subbab 8D. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Interpolasi linear satu langkah untuk menaksir tingkat bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perkiraan i* dari garis lurus yang menghubungkan titik (i_1, f(i_1)) dan (i_2, f(i_2)).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: i* ≈ i_1 + [f(i_1) / (f(i_1) - f(i_2))] · (i_2 - i_1).</li>
    <li>Cepat dan akurat hingga 0,05% pada rentang 2%.</li>
    <li>Hasil dapat dipakai sebagai tebakan untuk iterasi kedua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear mengganti kurva lengkung NPV secara lokal dengan segmen garis lurus di antara dua nilai pengapit (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati pada tanda minus di penyebut: karena f(i_2) negatif, f(i_1) - f(i_2) = |f(i_1)| + |f(i_2)|.</p>
  <ul>
    <li>i_1 = 8%, f_1 = 176,29</li>
    <li>i_2 = 10%, f_2 = -210,37</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Taksiran: i* ≈ 8% + [176,29 / (176,29 - (-210,37))] × 2% = 8.91%.</p>
  <ul>
    <li>Uji nilai hasil interpolasi tersebut ke rumus NPV.</li>
    <li>Bandingkan terhadap nilai aktual sekitar 8,90%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada interpolasi manual; metode Newton-Raphson dibahas di Kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa residunya pada Subbab 8E. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Uji residu hasil interpolasi terhadap nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi seberapa dekat nilai i hasil taksiran membuat persamaan nilai seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusikan kembali i_est ke f(i).</li>
    <li>Residu kecil (&lt; 0,5% dari modal) menandakan taksiran sudah layak.</li>
    <li>Jika belum cukup rapat, ulangi interpolasi satu kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan residu mengonfirmasi akurasi numerik sekaligus menangkal kesalahan tanda pada rumus interpolasi (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi f(i_est) langsung dan bandingkan besarnya terhadap CF_0.</p>
  <ul>
    <li>Hitung NPV(8,90%).</li>
    <li>Pastikan |NPV| jauh lebih kecil dari 10.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada i = 8,90%, NPV proyek berada tepat di dekat nol (hanya selisih beberapa rupiah dari 10.000).</p>
  <ul>
    <li>Tentukan apakah 8,90% terlalu tinggi atau terlalu rendah dari tanda residu.</li>
    <li>Catat kelebihan dan keterbatasan interpolasi linear.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 dan masuk persamaan dua variabel Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke perhitungan IRR lanjut Buku 16. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Persamaan Nilai dengan Dua Variabel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah penjadwalan ulang yang mengandung dua pembayaran belum diketahui tetapi terikat hubungan rasio atau selisih nominal tetap. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Substitusi hubungan rasio antar pembayaran (X dan kX)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi dua pembayaran tak diketahui menjadi satu variabel tunggal X menggunakan rasio k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Misal pembayaran kedua bernilai 2X atau 1,5X.</li>
    <li>Tulis persamaan nilai dan faktorkan X keluar.</li>
    <li>Setelah X diperoleh, kalikan k untuk mendapat pembayaran kedua.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterkaitan proporsional Y = kX mengubah sistem dua variabel menjadi persamaan linear satu variabel sederhana (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pembayaran terkecil sebagai X agar pengali k ≥ 1 dan mudah dibaca.</p>
  <ul>
    <li>Faktorkan X(v^{t_1} + k·v^{t_2}).</li>
    <li>Bagi PV kewajiban dengan koefisien dalam kurung.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 10.000 di t=0 dilunasi X di t=1 dan 2X di t=3 pada i = 8%. Koefisien = 1/1,08 + 2/1,08^3 = 0,925926 + 1,587664 = 2,513590. Maka X = 3.978,37 dan 2X = 7.956,75.</p>
  <ul>
    <li>Verifikasi nilai sekarang 3.978,37/1,08 + 7.956,75/1,08^3 (= 10.000,00).</li>
    <li>Uji kasus jika pembayaran kedua hanya 0,5X.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Satu hubungan rasio linear.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam kajian kasus Bab 18. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Hubungan selisih nominal tetap (X dan X + Δ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan jadwal di mana pembayaran kedua lebih besar sebesar nominal tetap Δ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi kanan: X·v^{t_1} + (X + Δ)·v^{t_2}.</li>
    <li>Pindahkan suku diketahui Δ·v^{t_2} ke ruas kiri.</li>
    <li>Bagi sisanya dengan (v^{t_1} + v^{t_2}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan suku konstan Δ·v^{t_2} dari suku variabel X menjaga persamaan tetap linear murni (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kurangkan nilai sekarang Δ dari total kewajiban sebelum membagi oleh faktor koefisien X.</p>
  <ul>
    <li>Hitung PV(Δ) = Δ·v^{t_2}.</li>
    <li>Hitung X = (PV_utang - PV(Δ)) / (v^{t_1} + v^{t_2}).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 8.000 di t=0 dilunasi X di t=1 dan X + 1.000 di t=2 pada i = 10%. PV(1.000) = 826,45. Sisa 7.173,55 dibagi (1/1,1 + 1/1,21 = 1,735537) memberi X = 4.133,33 dan kedua = 5.133,33.</p>
  <ul>
    <li>Cek total PV kedua pembayaran (4.133,33/1,1 + 5.133,33/1,21 = 8.000,00).</li>
    <li>Coba bila Δ = -1.000 (pembayaran kedua lebih kecil).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dua pembayaran dengan selisih konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Cocok untuk jadwal penyesuaian musiman. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan tiga pembayaran terikat satu variabel dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas faktorisasi rasio untuk tiga termin pembayaran (mis. X, X, dan 2X).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien total: v^{t_1} + v^{t_2} + 2v^{t_3}.</li>
    <li>Struktur identik tanpa menambah kerumitan aljabar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode faktorisasi skalabel terhadap berapa pun jumlah pembayaran selama semua terikat pada satu parameter dasar X (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun koefisien masing-masing tanggal secara berurutan dalam satu baris.</p>
  <ul>
    <li>Catat bobot 1, 1, dan 2.</li>
    <li>Jumlahkan seluruh bobot terdiskonto.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 12.000 dilunasi X di t=1, X di t=2, dan 2X di t=3 (i = 6%). Koefisien = 0,9434 + 0,8900 + 2(0,8396) = 3,5126 → X = 3.416,27 dan 2X = 6.832,54.</p>
  <ul>
    <li>Verifikasi dengan tabel saldo berjalan sampai t = 3.</li>
    <li>Cek total nominal 4X = 13.665,08 (&gt; 12.000).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Satu parameter skala bebas X.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke desain skema balloon di Buku 10. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Menyelesaikan dua variabel bebas lewat dua kendala nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecahkan sistem linear 2×2 bila terdapat dua persamaan keseimbangan yang independen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: satu kendala total nominal X + Y = S dan satu kendala PV = K.</li>
    <li>Eliminasi sederhana langsung menghasilkan nilai tunggal (X, Y).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan kendala nominal X + Y = S menjadikan pasangan (X, Y) unik tanpa perlu menentukan rasio terlebih dahulu (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan substitusi Y = S - X ke dalam persamaan nilai sekarang.</p>
  <ul>
    <li>Tulis X + Y = S.</li>
    <li>Selesaikan X·v^{t_1} + (S - X)·v^{t_2} = K.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang bernilai PV = 8.800 pada i = 10% dilunasi total nominal X + Y = 10.000 di t = 1 dan t = 2. 0,9091X + 0,8264(10.000 - X) = 8.800 → 0,08264X = 535,54 → X = 6.480,00 dan Y = 3.520,00.</p>
  <ul>
    <li>Uji X + Y = 10.000 dan PV = 8.800,00.</li>
    <li>Jelaskan kapan sistem tidak punya solusi positif (jika K terlalu kecil atau besar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sistem linear dua persamaan sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Matematika Keuangan dengan aljabar sistem linear. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Validasi solusi dua variabel terhadap dua syarat sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kedua hasil pembayaran memenuhi baik syarat hubungan (rasio/selisih) maupun keseimbangan nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek syarat hubungan antar variabel.</li>
    <li>Cek keseimbangan V_lama(T) == V_baru(T).</li>
    <li>Pastikan tidak ada angka pembayaran yang bernilai negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi matematis hanya sah secara finansial bila seluruh pembayaran memenuhi syarat non-negatif dan keseimbangan nilai (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup setiap pengerjaan dua variabel dengan dua baris pengecekan eksplisit.</p>
  <ul>
    <li>Cek Y/X atau Y - X.</li>
    <li>Cek saldo akhir t_max tepat 0,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 9A: rasio 7.956,75 / 3.978,37 = 2,000 dan PV = 10.000,00 (keduanya lolos!).</p>
  <ul>
    <li>Audit contoh 9B memakai dua baris cek serupa.</li>
    <li>Catat alasan penolakan bila satu variabel keluar negatif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 dan menuju perbandingan opsi pembayaran Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas pemodelan kontrak. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Perbandingan Jadwal Pembayaran Alternatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini memakai persamaan nilai untuk membandingkan beberapa tawaran pelunasan atau investasi secara adil di satu tanggal fokus dan satu suku bunga yang sama. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Membandingkan opsi bayar tunai vs cicilan tak seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih bersih PV antara membayar lunas hari ini dan mencicil menurut jadwal khusus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Samakan keduanya pada t = 0 dengan biaya modal i.</li>
    <li>Pilih PV terkecil bila Anda pihak pembayar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa penyetaraan tanggal fokus, tawaran dengan total nominal lebih kecil belum tentu lebih murah secara nilai waktu uang (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan opsi tunai langsung sebagai angka di t = 0 dan diskontokan seluruh cicilan opsi kedua.</p>
  <ul>
    <li>Hitung PV_cicil.</li>
    <li>Bandingkan PV_cicil vs Harga Tunai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dijual Rp20.000 tunai atau cicil Rp8.000 (t=1), Rp7.000 (t=2), Rp7.000 (t=3) pada i = 8%. PV_cicil = 7.407,41 + 6.001,37 + 5.556,83 = 18.965,61 → cicilan lebih hemat Rp1.034,39!</p>
  <ul>
    <li>Cek total nominal cicilan (22.000 &gt; 20.000, tetap lebih murah secara PV!).</li>
    <li>Uji keputusan bila suku bunga turun ke 3%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keputusan satu kali pembelian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke sudut pandang penjual pada Subbab 10B. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Sudut pandang pembeli dibanding penjual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana kedua pihak dapat sama-sama merasa diuntungkan bila biaya modal masing-masing berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembeli meminimalkan PV pembayaran pada i_pembeli.</li>
    <li>Penjual memaksimalkan PV penerimaan pada i_penjual.</li>
    <li>Ruang kesepakatan muncul saat i_pembeli &gt; i_penjual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan tingkat biaya modal antara pembeli dan penjual memungkinkan satu jadwal pembayaran menguntungkan kedua belah pihak sekaligus (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi jadwal yang sama dua kali: satu memakai i_pembeli dan satu memakai i_penjual.</p>
  <ul>
    <li>Bandingkan masing-masing terhadap harga tunai.</li>
    <li>Catat apakah kedua pihak berada pada posisi positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada contoh 10A penjual memiliki biaya modal 4%, PV_cicil penjual = 20.369,50 (&gt; 20.000 tunai!). Pembeli hemat dan penjual untung sekaligus!</p>
  <ul>
    <li>Verifikasi perhitungan PV_cicil di i = 4%.</li>
    <li>Jelaskan mengapa kredit konsumen dapat menguntungkan produsen dan pembeli.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis dua tingkat bunga terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun intuisi negosiasi kontrak keuangan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Mencari suku bunga impas antar dua jadwal pembayaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan tingkat bunga crossover i* di mana dua opsi pembayaran memberikan PV persis sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun PV_A(i) - PV_B(i) = 0.</li>
    <li>Gunakan interpolasi linear bila lebih dari dua periode.</li>
    <li>Pada i &lt; i* satu opsi menang; pada i &gt; i* opsi lain menang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas suku bunga menandai batas keputusan yang jelas untuk perubahan kondisi pasar uang (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil selisih arus kas (A − B) lalu cari tingkat bunga di mana NPV selisihnya nol.</p>
  <ul>
    <li>Hitung ΔCF = CF_A - CF_B.</li>
    <li>Terapkan metode Bab 8 pada ΔCF.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 10A (tunai 20.000 vs cicilan 8k, 7k, 7k), karena PV_cicil(4%) &gt; 20.000 dan PV_cicil(8%) &lt; 20.000, titik impasnya berada di sekitar i* ≈ 4,9%.</p>
  <ul>
    <li>Tentukan opsi lebih murah bila bunga pasar 6% (cicilan).</li>
    <li>Tentukan opsi lebih murah bila bunga pasar 2% (tunai).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan praktis pengambilan keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang pada analisis titik persimpangan Bab 16D. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi diskon pembayaran dipercepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah potongan harga 2%–5% untuk pelunasan cepat sebanding dengan biaya dana yang dipakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan potongan rupiah terhadap bunga selama hari percepatan.</li>
    <li>Tulis persamaan nilai di tanggal jatuh tempo asli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diskon tunai 2/10 net 30 setara bunga tahunan efektif yang sangat tinggi karena menyangkut periode hanya 20 hari (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya bunga implisit i = (diskon / (1 - diskon)) untuk periode Δt yang dipercepat.</p>
  <ul>
    <li>Catat persentase diskon d.</li>
    <li>Catat penghematan waktu Δt hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membayar 98 hari ini alih-alih 100 dalam 20 hari memiliki bunga periodik 2/98 = 2,04% per 20 hari (lebih dari 44% efektif setahun!).</p>
  <ul>
    <li>Bandingkan dengan pinjaman bank 12%/thn (ambil diskon jauh lebih menguntungkan!).</li>
    <li>Hitung bunga untuk diskon 1% per 30 hari.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi diskon jangka pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh nyata aplikasi persamaan nilai sehari-hari. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Format tabel rekomendasi komparatif tiga alternatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan tiga tawaran sekaligus dalam satu tabel agar keputusan mudah dikomunikasikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Opsi | Nominal Total | PV (i dasar) | Arus Kas Tahun 1 | Peringkat.</li>
    <li>Cantumkan alasan mengapa opsi peringkat 1 dipilih.</li>
    <li>Tambahkan catatan likuiditas bila arus kas awal terlalu berat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyajian komparatif yang ringkas membantu pengambil keputusan menimbang biaya waktu uang sekaligus kelancaran kas (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan baris berdasarkan PV terbaik setelah memastikan seluruh asumsi pajak dan bunga seragam.</p>
  <ul>
    <li>Sertakan total nominal sebagai pembanding intuitif.</li>
    <li>Beri catatan satu risiko utama per opsi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membandingkan Opsi A (tunai 20.000), Opsi B (cicilan PV 18.965), dan Opsi C (tunda penuh PV 19.300) langsung menempatkan Opsi B sebagai pilihan paling hemat.</p>
  <ul>
    <li>Tulis rekomendasi 2 kalimat yang menyebut angka penghematan.</li>
    <li>Tutup Bab 10 sebelum masuk klinik kesalahan Bab 11.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar penyajian hasil analisis.</p>

  <h4>Keterkaitan</h4>
  <p>Siap dipakai dalam laporan keuangan pribadi maupun bisnis. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Arus Kas dan Persamaan Nilai</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit lima kesalahan klasik—mulai dari salah arah pangkat, melupakan bunga pokok t = 0, mencampur satuan, hingga pembulatan terlalu dini—beserta koreksinya. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Salah arah tanda eksponen saat memindahkan kas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki galat mendiskontokan kas masa lalu atau memajemukkan kas masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan tunggal: pangkat = T − t_k.</li>
    <li>Kas di kiri fokus → majemukkan (nilai naik).</li>
    <li>Kas di kanan fokus → diskontokan (nilai turun).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku V(T) = Σ CF_k (1 + i)^{T - t_k} menghilangkan tebakan arah tanda pangkat secara mekanis (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis (T - t_k) langsung di eksponen sebelum menyederhanakan.</p>
  <ul>
    <li>Cek: jika t_k = 1 dan T = 3, pangkat = +2.</li>
    <li>Cek: jika t_k = 4 dan T = 2, pangkat = -2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan 1.000 dari t=3 ke t=0 pada i=10% harus memberi 751,31 (turun!), bukan 1.331,00.</p>
  <ul>
    <li>Koreksi nilai pindah 2.000 dari t=1 ke t=4 (pangkat +3).</li>
    <li>Jelaskan uji arah logis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan teknis tersering pada persamaan nilai.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi latihan Bab 12–14. Sumber: Broverman (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Uji 5 detik: uang di masa depan selalu tampak lebih kecil ketika ditarik ke masa kini.</p>

  </details>

  <details>
  <summary><h3>B. Melupakan faktor bunga atas arus kas t = 0 ketika T &gt; 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kebiasaan keliru membiarkan CF_0 tetap tanpa pengali (1+i)^T saat fokus dipindahkan ke masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CF_0 tidak dikali faktor hanya saat T = 0.</li>
    <li>Ketika T = 4, CF_0 harus dikali (1+i)^4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip konsistensi tanggal fokus mewajibkan tidak ada satu pun arus kas yang dikecualikan dari perpindahan waktu (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda eksponen explícit (1+i)^{T-0} pada baris pertama saat T &gt; 0.</p>
  <ul>
    <li>Tulis T - 0 = T.</li>
    <li>Verifikasi kembali dengan membandingkan di T = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 5.000 di t=0 dengan fokus T=3 (i=8%) wajib ditulis 5.000(1,08^3) = 6.298,56, bukan tetap 5.000.</p>
  <ul>
    <li>Cek selisih kesalahan bila melupakan bunga (1.298,56).</li>
    <li>Tulis rumus cek ulang V(T) = V(0)(1+i)^T.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Galat klasik pada soal fokus akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah ketidaksinkronan antar dua fokus. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Mencampur bunga tahunan nominal dengan waktu bulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga kesesuaian satuan periode antara i dan t_k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>APR 12% nominal bulanan berarti 1%/bln.</li>
    <li>Gunakan t dalam bulan jika memakai i bulanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakselarasan satuan mengubah makna eksponensial bunga secara drastis (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan label satuan kecil di samping setiap angka input.</p>
  <ul>
    <li>Konversi j^{(12)}/12 terlebih dahulu.</li>
    <li>Hitung eksponen m dalam bulan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rp1.000 disimpan 6 bulan pada 12%/thn nominal bulanan bernilai 1.000×1,01^6 = 1.061,52, bukan 1.000×1,12^6.</p>
  <ul>
    <li>Konversi bunga 9% nominal kuartalan (2,25%/kuartal).</li>
    <li>Tentukan eksponen untuk 1,5 tahun dalam kuartal (6).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sangat sering muncul di soal keuangan perbankan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 1C. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menjumlahkan arus kas berbeda tanggal secara nominal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menolak kesalahan dasar menghitung saldo atau membandingkan tawaran tanpa diskonto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rp10.000 di t=5 jauh lebih ringan daripada Rp10.000 hari ini.</li>
    <li>Penjumlahan nominal hanya sah bila i = 0%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan nilai waktu uang mendistorsi seluruh perbandingan ekonomi jangka menengah maupun panjang (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hanya laporkan jumlah nominal sebagai catatan tambahan, bukan dasar keputusan.</p>
  <ul>
    <li>Pisahkan kolom 'Nominal' dan 'PV'.</li>
    <li>Dasarkan keputusan pada kolom 'PV'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua tawaran sama-sama berjumlah nominal 10.000: (1) tunai t=0 vs (2) lunas t=3. Pada i=10%, tawaran (2) sebenarnya hanya bernilai PV = 7.513,15.</p>
  <ul>
    <li>Hitung penghematan nilai waktu uang dari tawaran (2).</li>
    <li>Jelaskan mengapa penjual meminta nominal lebih tinggi bila ditunda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prinsip paling fundamental Matematika Keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 1D. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Pembulatan faktor diskonto terlalu dini di langkah antara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari akumulasi galat pembulatan pada nominal besar jutaan/miliaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan membulatkan v^t ke dua angka desimal.</li>
    <li>Simpan minimal 6 angka di belakang koma atau simpan di memori kalkulator.</li>
    <li>Bulatkan hanya di hasil rupiah akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pokok 1.000.000, pembulatan faktor v^t sebesar 0,001 langsung menimbulkan galat sebesar 1.000 rupiah (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan seluruh langkah antara dalam presisi penuh.</p>
  <ul>
    <li>Bandingkan hasil faktor 2 desimal vs 6 desimal.</li>
    <li>Amati selisih yang timbul pada nominal 100.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>100.000 / 1,08^4 eksak = 73.502,99. Jika v^4 dibulatkan jadi 0,74, hasilnya 74.000 (meleset hampir Rp500!).</p>
  <ul>
    <li>Hitung galat jika v^5 dibulatkan ke 0,68 alih-alih 0,680583.</li>
    <li>Biasakan menyimpan memori kalkulator.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Disiplin numerik praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib pada seluruh latihan Bab 12–14. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>F. Uji kewajaran cepat nilai hasil persamaan nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa dalam 10 detik apakah nilai X masuk akal dibanding jumlah nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika X dibayar lebih lambat dari rata-rata utang lama, wajib X &gt; Σ utang.</li>
    <li>Jika X dibayar lebih cepat dari rata-rata utang lama, wajib X &lt; Σ utang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji arah kewajaran langsung menangkap sebagian besar kesalahan aljabar maupun salah fokus (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai X Anda terhadap jumlah nominal kewajiban lama.</p>
  <ul>
    <li>Catat apakah tanggal X di kiri atau kanan rata-rata.</li>
    <li>Pastikan besar X bergerak ke arah benar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 2.000 (t=1) dan 3.000 (t=3) berjumlah 5.000 dengan rata-rata waktu 2,2 tahun. Membayar tunggal di t=2 (lebih cepat) wajib memberi X &lt; 5.000 (benar: 4.937,78).</p>
  <ul>
    <li>Cek apakah X = 5.400 di t=2 masuk akal (tidak!).</li>
    <li>Tutup Bab 11 dan siap berlatih di Bab 12.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengaman cepat sebelum latihan mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di akhir setiap soal. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan Persamaan Nilai Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terstruktur untuk menemukan satu pembayaran tunggal X, pembayaran ganda sama besar, pembayaran berjenjang, serta verifikasi dua tanggal fokus. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Latihan mencari pembayaran tunggal X pengganti dua utang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Utang 2.000 di t=1 dan 3.000 di t=3 diganti X di t=2 pada i = 8%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis garis waktu.</li>
    <li>Pilih fokus T = 2.</li>
    <li>Hitung X.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus tepat di T = 2 langsung memberi X tanpa pembagian (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan 2.000 maju 1 tahun dan 3.000 mundur 1 tahun.</p>
  <ul>
    <li>2.000 × 1,08 = 2.160,00.</li>
    <li>3.000 / 1,08 = 2.777,78.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: X = 2.160,00 + 2.777,78 = 4.937,78.</p>
  <ul>
    <li>Uji balik pada fokus T = 0 (4.937,78/1,08^2 = 4.233,35).</li>
    <li>Hitung ulang jika i naik ke 10%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan satu variabel dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2C dan 3C. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Latihan dua pembayaran sama besar X di t=1 dan t=4</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Utang 10.000 di t=0 dilunasi dengan dua pembayaran sama besar X di t=1 dan t=4 pada i = 10%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus T = 0.</li>
    <li>Faktorkan X.</li>
    <li>Verifikasi saldo di t=4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien total = v^1 + v^4 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah faktor diskonto dengan 6 desimal.</p>
  <ul>
    <li>1/1,10 = 0,909091.</li>
    <li>1/1,10^4 = 0,683013.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: jumlah = 1,592104 → X = 10.000 / 1,592104 = 6.281,00.</p>
  <ul>
    <li>Cek saldo di t=4: (10.000×1,1 - 6.281)×1,1^3 - 6.281 ≈ 0,00.</li>
    <li>Hitung total nominal yang dibayar (12.562,00).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan pembayaran ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2D. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Latihan pembuktian invariansi fokus (T=0 vs T=3)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal sama di dua titik fokus berbeda untuk memastikan hasil identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Utang 6.000 di t=0, bayar 2.500 di t=1, sisanya X di t=3 (i = 6%).</li>
    <li>Kerjakan di T = 0 lalu ulang di T = 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua hasil wajib sama hingga sen terakhir pada bunga majemuk (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan dua kolom terpisah tanpa menyalin angka.</p>
  <ul>
    <li>Fokus T = 3: 6.000×1,06^3 - 2.500×1,06^2.</li>
    <li>Fokus T = 0: (6.000 - 2.500/1,06)×1,06^3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: X = 7.146,10 - 2.809,00 = 4.337,10 pada kedua fokus!</p>
  <ul>
    <li>Uji apakah bunga sederhana 6% memberi angka sama (tidak!).</li>
    <li>Simpulkan sifat utama bunga majemuk.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan invariansi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Latihan pembayaran berjenjang berpola rasio</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Utang 9.000 di t=0 dilunasi X di t=1 dan 2X di t=3 pada i = 6%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rasio.</li>
    <li>Faktorisasi koefisien X.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penerapan langsung Bab 9A (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung v^1 + 2v^3 lalu bagi 9.000.</p>
  <ul>
    <li>v^1 = 0,943396; 2v^3 = 1,679239.</li>
    <li>Total = 2,622635.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: X = 9.000 / 2,622635 = 3.431,66 dan pembayaran kedua 2X = 6.863,33.</p>
  <ul>
    <li>Cek PV kedua pembayaran (9.000,00).</li>
    <li>Uji ubah rasio menjadi 3X.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan rasio dua variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 9A. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Rekapitulasi audit dan kunci Bab 12</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keempat soal latihan memakai cek kewajaran dan saldo akhir nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek arah nominal.</li>
    <li>Cek saldo akhir ≈ 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin verifikasi akhir memantapkan akurasi penyelesaian persamaan nilai (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai centang pada tiap hasil setelah cek saldo selesai.</p>
  <ul>
    <li>12A: 4.937,78 &lt; 5.000 (wajar!).</li>
    <li>12B: 12.562 &gt; 10.000 (wajar!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh empat soal Bab 12 lolos uji saldo berjalan dan uji perpindahan fokus.</p>
  <ul>
    <li>Catat satu soal paling menantang untuk diulang.</li>
    <li>Lanjut ke latihan arus campuran Bab 13.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Kesiapan ke Bab 13. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Arus Kas Campuran dan Waktu Ekivalen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji keterampilan tabel DCF arus kas campuran, perhitungan waktu ekivalen eksak vs pendekatan, serta interpolasi linear tingkat bunga tersirat. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Latihan DCF proyek campuran 4 tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung NPV proyek [(0, -8.000), (1, 2.500), (2, 3.000), (3, 3.500), (4, 1.500)] pada i = 8%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun tabel 4 kolom.</li>
    <li>Jumlahkan PV masuk dan kurangkan 8.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi kelayakan proyek berbasis NPV (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiap baris t = 1..4 dengan presisi penuh.</p>
  <ul>
    <li>PV masuk = 2.314,81 + 2.572,02 + 2.778,41 + 1.102,54 = 8.767,79.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: NPV = 8.767,79 - 8.000,00 = +767,79 (layak, PI = 1,096).</p>
  <ul>
    <li>Uji ulang pada i = 12%.</li>
    <li>Bandingkan tanda kedua hasil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan DCF 4 tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Latihan perbandingan waktu ekivalen pendekatan vs eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari t_approx dan t* untuk kewajiban (1, 1.000), (2, 2.000), (3, 3.000) pada i = 8%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung S = 6.000 dan PV.</li>
    <li>Terapkan rumus rata-rata tertimbang dan rumus ln.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi ketimpangan Jensen t* &lt; t_approx (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan data dari Bab 7 untuk latihan hitung ulang mandiri.</p>
  <ul>
    <li>t_approx = 14.000 / 6.000 = 2,3333 thn.</li>
    <li>PV = 5.022,10.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: t* = 2.3117 thn (selisih ≈ 0,023 thn atau ~8,5 hari).</p>
  <ul>
    <li>Hitung t* bila i dinaikkan ke 12%.</li>
    <li>Konfirmasi celah melebar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan waktu ekivalen.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 7. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Latihan interpolasi linear mencari i tersirat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari tingkat bunga agar PV dari (1, 2.000) dan (2, 3.600) tepat sama dengan 5.000.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek di i = 7% dan i = 8%.</li>
    <li>Lakukan interpolasi linear.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurungan interval 1% menghasilkan taksiran sangat rapat (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f(7%) dan f(8%) terlebih dahulu.</p>
  <ul>
    <li>f(7%) = 1.869,16 + 3.144,38 - 5.000 = +13,54.</li>
    <li>f(8%) = 1.851,85 + 3.086,42 - 5.000 = -61,73.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: i ≈ 7% + 13,54 / (13,54 + 61,73) × 1% = 7,18%.</p>
  <ul>
    <li>Bandingkan terhadap solusi kuadratik eksak.</li>
    <li>Uji residu di i = 7,18%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan interpolasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Latihan arus kas pecahan bulan (4, 8, dan 12 bulan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung PV dari (4 bln, 2.000), (8 bln, 2.000), dan (12 bln, 2.000) pada bunga efektif 9%/thn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi bulan ke tahun: 1/3, 2/3, 1.</li>
    <li>Gunakan faktor v^t pecahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengalaman langsung dengan eksponen pecahan tahun (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 1,09^{1/3} = 1,029142 terlebih dahulu sebagai basis.</p>
  <ul>
    <li>PV_1 = 2.000/1,029142 = 1.943,37.</li>
    <li>PV_2 = 1.888,33; PV_3 = 1.834,86.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: Total PV = 5.666,56.</p>
  <ul>
    <li>Bandingkan terhadap 3 kali anuitas kuartalan pada i = 2,9142%.</li>
    <li>Konfirmasi hasilnya identik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan waktu pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 4B. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Pembahasan audit dan verifikasi residu Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi seluruh hasil numerik Bab 13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa tanda residu interpolasi.</li>
    <li>Periksa batas waktu ekivalen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap audit memastikan seluruh teknik komputasi sudah mantap (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan satu cek balik per subbab.</p>
  <ul>
    <li>13A: PV_masuk &gt; 8.000 → NPV &gt; 0.</li>
    <li>13C: 7,18% tepat di dalam [7%, 8%].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh hasil numerik Bab 13 terverifikasi akurat dan konsisten.</p>
  <ul>
    <li>Simpan rangkuman rumus logaritma dan interpolasi.</li>
    <li>Lanjut ke soal cerita Bab 14.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Kesiapan ke Bab 14. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal Cerita Refinancing dan Restrukturisasi Utang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan persamaan nilai pada masalah nyata penggabungan utang, penundaan jatuh tempo, penjadwalan musiman, dan pelunasan sebagian dipercepat. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Penggabungan dua utang usaha ke satu tanggal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sebuah toko menggabungkan utang Rp10.000 (t=1) dan Rp15.000 (t=2) menjadi satu pembayaran di t=3 pada i = 9%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih fokus T = 3.</li>
    <li>Majemukkan kedua utang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan utang wajib menjaga nilai setara pada tanggal jatuh tempo baru (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 10.000×1,09^2 + 15.000×1,09.</p>
  <ul>
    <li>10.000×1,1881 = 11.881,00.</li>
    <li>15.000×1,09 = 16.350,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: pembayaran gabungan tunggal di t=3 adalah Rp28.231,00.</p>
  <ul>
    <li>Hitung tambahan bunga dibanding total nominal Rp25.000 (+3.231,00).</li>
    <li>Tentukan alternatif bila dilunasi di t=2.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi refinancing dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2 dan 3. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Biaya penundaan jatuh tempo satu tahun penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan nominal saat tagihan Rp12.000 yang jatuh di t=2 ditunda menjadi t=3 dengan i = 8% plus biaya admin Rp200.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung bunga tunda.</li>
    <li>Tambahkan biaya administrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penundaan menambah beban bunga majemuk ditambah biaya kontrak bila ada (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai baru di t=3 terhadap tagihan asli.</p>
  <ul>
    <li>12.000 × 1,08 = 12.960,00.</li>
    <li>Tambah admin 200 = 13.160,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: total tagihan baru di t=3 adalah Rp13.160,00 (bunga efektif penundaan = 1.160/12.000 = 9,67%).</p>
  <ul>
    <li>Hitung suku bunga efektif akibat biaya admin.</li>
    <li>Tafsirkan dampak biaya tetap pada utang kecil.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi penundaan utang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kepekaan biaya provisi Buku 10. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Jadwal musiman sesuai kemampuan arus kas usaha</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Usaha pertanian melunasi utang Rp20.000 dengan bayar Rp4.000 (t=1), Rp6.000 (t=2), dan sisa X (t=3) pada i = 10%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fokus T = 3.</li>
    <li>Kurangkan dua pembayaran awal dari saldo utang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal fleksibel memudahkan debitur menyesuaikan arus kas panen (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan seluruh angka ke t=3.</p>
  <ul>
    <li>20.000×1,1^3 = 26.620.</li>
    <li>4.000×1,1^2 + 6.000×1,1 = 4.840 + 6.600 = 11.440.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: sisa pembayaran akhir di t=3 adalah X = 26.620 - 11.440 = Rp15.180,00.</p>
  <ul>
    <li>Verifikasi dengan tabel saldo berjalan tiap tahun.</li>
    <li>Bandingkan bila bayar awal lebih besar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi arus kas musiman.</p>

  <h4>Keterkaitan</h4>
  <p>Kesiapan ke kajian kasus Bab 18. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Pelunasan sebagian dipercepat di tengah tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Utang Rp10.000 jatuh tempo di t=3 (i=8%). Debitur menyetor ekstra Rp3.000 di t=1. Berapa sisa di t=3?</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung nilai setoran ekstra di t=3.</li>
    <li>Kurangkan dari nilai akhir utang asli.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setoran ekstra mengurangi bukan hanya pokok tetapi juga bunga majemuk masa depan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fokus T = 3.</p>
  <ul>
    <li>Utang asli: 10.000×1,08^3 = 12.597,12.</li>
    <li>Setoran ekstra: 3.000×1,08^2 = 3.499,20.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: sisa di t=3 = 9.097,92 (penghematan total bunga Rp499,20 dari setoran Rp3.000).</p>
  <ul>
    <li>Hitung penghematan jika setoran dilakukan di t=2 (hanya Rp240).</li>
    <li>Simpulkan keuntungan bayar lebih cepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi pelunasan awal.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke pembayaran tambahan Buku 10. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Validasi dua sisi kontrak (bank vs debitur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan angka pelunasan akhir dihitung identik dari sudut pandang kreditur maupun debitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut pandang bank: aset piutang.</li>
    <li>Sudut pandang debitur: liabilitas utang.</li>
    <li>Wajib bertemu di satu angka rupiah sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontrak adil selalu menghasilkan saldo nol simultan pada pembukuan kedua belah pihak (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit contoh 14C memakai tabel sisi bank (bunga diterima).</p>
  <ul>
    <li>t=1: 20.000(1,1)-4.000=18.000.</li>
    <li>t=2: 18.000(1,1)-6.000=13.800.</li>
    <li>t=3: 13.800(1,1)-15.180=0,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembukuan bank dan debitur tepat sama-sama mencapai saldo nol di t=3.</p>
  <ul>
    <li>Uji audit dua sisi pada contoh 14D.</li>
    <li>Tutup Bab 14.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menjamin objektivitas perhitungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menuju protokol audit Bab 15. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Memeriksa Keseimbangan di Dua Titik Fokus</h2></summary>

<p><strong>Catatan:</strong> Bab ini meresmikan protokol verifikasi berlapis—mengecek persamaan di dua tanggal fokus, tabel saldo berjalan, pelacakan galat, dan toleransi pembulatan. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Audit keseimbangan ganda di T = 0 dan T = n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi selisih LHS − RHS pada dua ujung garis waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada T = 0, cek PV_lama == PV_baru.</li>
    <li>Pada T = n, cek FV_lama == FV_baru.</li>
    <li>Selisih nol ganda meniadakan hampir semua salah hitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji keseimbangan dua ujung memanfaatkan sifat invariansi bunga majemuk sebagai pemeriksa otomatis (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perhitungan T = n memakai perkalian maju, bukan sekadar mengalikan hasil T = 0.</p>
  <ul>
    <li>Hitung kedua sisi independen.</li>
    <li>Pastikan |LHS - RHS| ≤ toleransi pembulatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cek 14C: di T = 0, PV baru = 4.000/1,1 + 6.000/1,21 + 15.180/1,331 = 3.636,36 + 4.958,68 + 11.404,96 = 20.000,00 (persis sama dengan utang awal!).</p>
  <ul>
    <li>Cek di T = 3 (26.620 = 26.620).</li>
    <li>Catat bila ada selisih pembulatan 0,01.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Protokol audit standar.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib pada setiap solusi kontrak. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Audit tabel saldo berjalan berakhir tepat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak saldo utang periode demi periode hingga berakhir 0,00 setelah pembayaran terakhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris t berisi Saldo Awal, Bunga, Pembayaran, Saldo Akhir.</li>
    <li>Saldo akhir t = n wajib 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel saldo berjalan bersifat rekursif dan langsung mendeteksi kesalahan jadwal pembayaran (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis angka rupiah hingga dua desimal di setiap baris.</p>
  <ul>
    <li>Bunga_t = i × Saldo_{t-1}.</li>
    <li>Saldo_t = Saldo_{t-1} + Bunga_t - Bayar_t.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ringkas 14C: 20.000 → (+2.000 -4.000) = 18.000 → (+1.800 -6.000) = 13.800 → (+1.380 -15.180) = 0,00.</p>
  <ul>
    <li>Buat tabel serupa untuk contoh 12B.</li>
    <li>Tandai angka saldo penutup.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi rekursif langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung skedul angsuran Buku 10. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Pelacakan sumber selisih saat audit tidak seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan diagnosis berurutan ketika LHS ≠ RHS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih sangat besar (~kelipatan i): curigai salah pangkat atau lupa bunga CF_0.</li>
    <li>Selisih hampir sebesar 1× pembayaran: curigai salah tanda masuk/keluar.</li>
    <li>Selisih kecil (&lt; 1 rupiah): murni pembulatan antara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola besarnya residu langsung mengarahkan kita ke lokasi galat tanpa mengulang dari nol (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio LHS / RHS terhadap pangkat (1+i)^k.</p>
  <ul>
    <li>Cek apakah LHS/RHS ≈ 1,08 atau 1,16 (meleset 1–2 periode!).</li>
    <li>Cek ulang seluruh tanda.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika PV_lama = 5.000 dan PV_baru = 5.400 pada i = 8%, rasio 5.400/5.000 = 1,08 menandakan seluruh pembayaran baru tergeser 1 periode.</p>
  <ul>
    <li>Diagnosa penyebab bila rasio = 1,0002 (pembulatan).</li>
    <li>Diagnosa bila selisih tepat 2× satu pembayaran (salah tanda +/−).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Alat perbaikan cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Hemat waktu saat pengerjaan manual. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menetapkan toleransi pembulatan rupiah yang wajar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan galat pembulatan kecil dari galat konsep.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala ribuan: toleransi ≤ Rp0,10.</li>
    <li>Skala jutaan: toleransi ≤ Rp100.</li>
    <li>Jika memakai kalkulator penuh, toleransi praktis 0,01.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembulatan akhir yang wajar mencegah kebingungan saat merekonsiliasi perhitungan manual terhadap spreadsheet (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan jumlah desimal faktor diskonto yang dipakai di tepi tabel.</p>
  <ul>
    <li>Gunakan 6 desimal faktor v^t.</li>
    <li>Jangan membulatkan hasil antara.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10.000, pembulatan 2 desimal pada X memberi saldo akhir sekitar ±0,02 — masih sangat sehat.</p>
  <ul>
    <li>Hitung dampak pembulatan X sebesar 0,01 pada 10 tahun.</li>
    <li>Simpan kebiasaan 6 desimal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar toleransi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah selisih semu. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa akhir empat butir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat syarat lulus audit sebelum jawaban persamaan nilai dianggap final.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Tanda (+/−) konsisten satu sudut pandang.</li>
    <li>2. Satuan i dan t seragam.</li>
    <li>3. Saldo akhir tepat 0,00 (dalam toleransi).</li>
    <li>4. Besaran nominal lolos uji kewajaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat butir membentuk gerbang kendali mutu mandiri yang mudah diingat (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Centang satu per satu di bawah hasil akhir.</p>
  <ul>
    <li>Tulis satu kalimat simpulan.</li>
    <li>Sertakan satuan mata uang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh jawaban Bab 12–14 dan Bab 18 telah lulus keempat butir ini.</p>
  <ul>
    <li>Gunakan daftar periksa pada satu latihan pilihan Anda.</li>
    <li>Lanjut ke sensitivitas bunga Bab 16.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Standar mutu laporan keuangan. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Nilai saat Bunga Berubah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji kepekaan persamaan nilai dan arus kas campuran terhadap pergeseran suku bunga pasar ±1% hingga ±2%. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Profil nilai NPV sepanjang rentang bunga 6%–12%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambarkan penurunan kurva NPV ketika tingkat diskonto meningkat bertahap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji empat titik: 6%, 8%, 10%, 12%.</li>
    <li>Semakin tinggi i, semakin tajam nilai arus masa depan menyusut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva profil NPV bersifat menurun dan cembung ke arah titik asal pada arus kas konvensional (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV pada keempat titik untuk satu proyek yang sama.</p>
  <ul>
    <li>Proyek [(0,-10.000),(1,3.000),(2,4.000),(3,5.000)].</li>
    <li>NPV 8%=176,29, 10%=-210,37, 12%=-573,75.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kenaikan 2 poin persen bunga menurunkan NPV sekitar Rp380–Rp420 pada proyek ini.</p>
  <ul>
    <li>Hitung NPV pada i = 6%.</li>
    <li>Tandai titik peralihan kelayakan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas proyek standar.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi profil risiko Bab 16B. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas arus kas jangka pendek vs jangka panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan jatuhnya PV arus kas t = 1 dibanding t = 10 saat suku bunga naik 1%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus kas t = 1 turun kurang dari 1%.</li>
    <li>Arus kas t = 10 turun hampir 9%.</li>
    <li>Risiko durasi meningkat seiring jarak waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan relatif PV per kenaikan kecil suku bunga berbanding lurus dengan waktu jatuh tempo t (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio PV(9%) / PV(8%) untuk kas 1.000 di t = 1 dan t = 10.</p>
  <ul>
    <li>t = 1: 917,43 vs 925,93 (-0,92%).</li>
    <li>t = 10: 422,41 vs 463,19 (-8,80%!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan bunga 1% memukul arus kas 10 tahun hampir 10× lebih keras dibanding arus kas 1 tahun.</p>
  <ul>
    <li>Hitung dampak untuk t = 20.</li>
    <li>Kaitkan dengan risiko obligasi jangka panjang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi dasar durasi.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke rumpun 04. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Penilaian ulang persamaan nilai saat suku bunga berganti di tengah kontrak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani klausul bunga mengambang i_1 untuk segmen awal lalu i_2 untuk segmen akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan faktor diskonto berantai (1+i_1)^{-k}(1+i_2)^{-(t-k)}.</li>
    <li>Tanggal fokus di t = k sangat memudahkan pemisahan segmen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan bunga di tengah kontrak mewajibkan perhitungan ulang nilai setara di tanggal pergantian bunga (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa saldo ke t = k dengan i_1, lalu lanjutkan ke t = n dengan i_2.</p>
  <ul>
    <li>t=0..2 pada 6%, t=2..4 pada 9%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Utang 10.000 di t=0: di t=2 nilainya 11.236,00; di t=4 nilainya 11.236×1,09^2 = 13.349,49 (lebih tinggi dari bunga tetap 6%: 12.624,77).</p>
  <ul>
    <li>Hitung selisih beban bunga (+724,72).</li>
    <li>Simpulkan risiko kontrak bunga mengambang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model bunga dua segmen.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan fleksibilitas persamaan nilai. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Titik persimpangan (crossover rate) dua proyek berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan suku bunga di mana pilihan proyek A dan proyek B bertukar peringkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung arus kas selisih A − B.</li>
    <li>Cari i* di mana NPV(A - B) = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyek dengan arus kas lebih panjang selalu lebih diuntungkan saat bunga pasar rendah di bawah crossover rate (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selisih arus kas untuk menemukan interval tanda berlawanan.</p>
  <ul>
    <li>A unggul pada i &lt; i*.</li>
    <li>B unggul pada i &gt; i*.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek A masuk cepat [4.000, 1.000], Proyek B masuk lambat [1.000, 4.300]. Pada i = 0%, B unggul (+300). Pada i = 10%, A = 4.462,81 vs B = 4.462,81 (titik impas tepat 10%!).</p>
  <ul>
    <li>Cek siapa unggul di i = 12% (A!).</li>
    <li>Tafsirkan peran biaya modal dalam memilih proyek.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengantar crossover rate.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ke evaluasi proyek Buku 17. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Pelaporan rentang sensitivitas untuk keputusan aman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil analisis sebagai rentang (konservatif–dasar–optimistis) ketimbang satu angka kaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sertakan skenario i - 1%, i dasar, i + 1%.</li>
    <li>Menunjukkan ketahanan kesimpulan terhadap fluktuasi pasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sensitivitas memberi informasi risiko jauh lebih utuh kepada pengambil keputusan (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu baris tabel skenario di bawah jawaban utama.</p>
  <ul>
    <li>Sebutkan apakah rekomendasi berubah di skenario ekstrem.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'NPV berkisar Rp380 (i=10%) hingga Rp1.180 (i=6%) dengan titik dasar Rp768 (i=8%)'.</p>
  <ul>
    <li>Buat kalimat rentang serupa untuk salah satu proyek di Bab 5.</li>
    <li>Tutup Bab 16.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar pelaporan risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan sintesis Bab 17. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Persamaan Nilai dan Anuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan blok anuitas level/bertumbuh dengan pembayaran lump-sum tunggal di dalam satu persamaan nilai yang bersih. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Anuitas level ditambah pembayaran lump-sum akhir (balloon)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai sekarang atau cicilan utang yang menyisakan satu pembayaran besar di akhir tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV = R·a_n + B·v^n.</li>
    <li>Sangat umum pada kredit kendaraan dan pinjaman korporasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi anuitas dan lump-sum akhir merupakan bentuk paling ringkas dari persamaan nilai hibrida (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan PV blok anuitas dan PV pembayaran balloon di t = 0.</p>
  <ul>
    <li>R = 2.000 selama 4 thn, balloon B = 10.000 di t = 4, i = 8%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>PV = 2.000×3,312127 + 10.000×0,735030 = 6.624,25 + 7.350,30 = 13.974,55.</p>
  <ul>
    <li>Hitung nilai B jika PV diketahui 15.000.</li>
    <li>Cek total nominal pembayaran (18.000).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pola gabungan paling populer.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjadi jembatan menuju skema balloon Buku 10. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Uang muka di t = 0 ditambah rangkaian anuitas bertumbuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kontrak pembelian aset yang dimulai uang muka diikuti pembayaran naik g%/thn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga tunai setara = DP + PV_bertumbuh(R_1, i, g, n).</li>
    <li>Pastikan DP di t = 0 tidak didiskontokan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip aditivitas memungkinkan penjumlahan langsung kas tunai t = 0 dengan rumus tertutup anuitas bertumbuh (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis DP terpisah lalu hitung PV_bertumbuh untuk t = 1..n.</p>
  <ul>
    <li>DP = 5.000, R_1 = 2.000 naik 5%/thn selama 4 thn, i = 8%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>PV_bertumbuh = 2.000 × [1 - (1,05/1,08)^4]/0,03 = 7.110,80. Total setara tunai = 12.110,80.</p>
  <ul>
    <li>Uji dampak menaikkan DP ke 7.000.</li>
    <li>Bandingkan terhadap tawaran tunai 11.800.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Integrasi langsung Buku 08 dan Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Sering muncul pada pembelian properti/mesin. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan cicilan berkala dengan bonus tahunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyamakan dua frekuensi pembayaran berbeda dalam satu persamaan nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah salah satu ke nilai tahunan setara atau hitung PV keduanya di t = 0.</li>
    <li>Hati-hati memakai bunga efektif tahunan yang konsisten.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua blok wajib dikonversi ke tanggal fokus dan basis bunga efektif yang selaras sebelum dijumlahkan (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV blok kuartalan pakai i_4 dan PV blok tahunan pakai i_eff.</p>
  <ul>
    <li>i_eff = (1 + i_4)^4 - 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cicilan 1.000/kuartal selama 2 thn (8 kali, i_4=2%) + bonus 2.000 di t=1 dan t=2 (i_eff=8,243%). PV = 7.325,48 + 1.847,69 + 1.706,98 = 10.880,15.</p>
  <ul>
    <li>Verifikasi bahwa kedua blok tepat memakai bunga efektif sama.</li>
    <li>Uji saldo nol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh dua frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat ketelitian satuan waktu. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Menentukan pembayaran penutup agar persamaan seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari nilai lump-sum akhir X yang membuat saldo seluruh transaksi tepat nol di akhir tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>X = (PV_kewajiban - PV_anuitas) × (1+i)^n.</li>
    <li>Cocok untuk menghitung sisa pelunasan setelah beberapa cicilan tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembayaran penutup (drop/balloon) adalah selisih akumulasi yang menyeimbangkan kembali persamaan nilai (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kekurangan PV lalu majemukkan ke t = n.</p>
  <ul>
    <li>Pinjaman 20.000, bayar 4.000/thn selama 4 thn (i = 8%).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>PV_anuitas = 4.000×3,312127 = 13.248,51. Kekurangan PV = 6.751,49. Di t=4: X = 6.751,49×1,08^4 = 9.185,32.</p>
  <ul>
    <li>Cek saldo akhir di t=4 setelah bayar 9.185,32 (0,00!).</li>
    <li>Bandingkan X terhadap cicilan reguler 4.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prinsip langsung saldo prospektif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus ke Buku 10. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Jembatan konseptual menuju Buku 10 (Pinjaman dan Amortisasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa rumus angsuran pinjaman tetap sesungguhnya adalah kasus khusus persamaan nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan pinjaman: L = R · a_n.</li>
    <li>Saldo sisa = PV sisa cicilan masa depan.</li>
    <li>Buku 10 memperdalam pemisahan pokok dan bunga tiap periode.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memahami persamaan nilai membuat seluruh rumus amortisasi pinjaman terasa alami tanpa hafalan kaku (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali bentuk L = R·a_n sebagai titik berangkat Buku 10.</p>
  <ul>
    <li>Identifikasi sisi kiri (pokok diterima).</li>
    <li>Identifikasi sisi kanan (PV seluruh angsuran).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh jembatan: pinjaman 10.000 dilunasi 4 tahun rata pada i = 8% memberi R = 10.000 / 3,312127 = 3.019,21/thn.</p>
  <ul>
    <li>Sebutkan judul Buku 10 (Pinjaman dan Skedul Angsuran).</li>
    <li>Lanjut ke kajian kasus penutup Bab 18.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke rumpun 03. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Penjadwalan Ulang Kewajiban</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menjalankan satu kajian kasus terpadu penjadwalan ulang tiga utang jatuh tempo berbeda menjadi dua cicilan berpola rasio, lengkap dengan perhitungan eksak, audit saldo berjalan, dan rangkuman kesiapan ke Buku 10. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi tiga kewajiban lama dan syarat jadwal baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan seluruh parameter kasus penjadwalan ulang perusahaan dagang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Utang lama: Rp5.000 (t=1), Rp8.000 (t=2), Rp10.000 (t=4).</li>
    <li>Bunga majemuk efektif disepakati i = 9%/thn.</li>
    <li>Jadwal pengganti: X di t=2 dan 1,5X di t=5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh transaksi diukur dalam mata uang rupiah penuh dan bunga efektif tahunan konstan 9% (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu dua baris: baris atas kewajiban lama, baris bawah jadwal baru.</p>
  <ul>
    <li>Total nominal lama = 23.000.</li>
    <li>Cek batas waktu paling akhir (t = 5).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Terdapat perpanjangan jatuh tempo rata-rata sehingga total nominal baru (2,5X) diperkirakan melampaui 23.000.</p>
  <ul>
    <li>Tulis rasio pembayaran kedua terhadap pertama (1,5).</li>
    <li>Tetapkan tanggal fokus T = 0.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi tanpa biaya provisi penjadwalan ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Masukan bagi perhitungan PV_lama Subbab 18B. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung nilai setara seluruh kewajiban lama di t = 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiskontokan ketiga utang lama ke tanggal fokus t = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PV_1 = 5.000 / 1,09.</li>
    <li>PV_2 = 8.000 / 1,09^2.</li>
    <li>PV_4 = 10.000 / 1,09^4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang total menjadi angka jangkar tunggal bagi jadwal pengganti (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 6 angka desimal untuk setiap faktor diskonto.</p>
  <ul>
    <li>5.000/1,09 = 4.587,16</li>
    <li>8.000/1,09^2 = 6.733,44</li>
    <li>10.000/1,09^4 = 7.084,25</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: PV_lama = 18.404,85 (lebih kecil dari nominal 23.000 karena seluruh utang jatuh di masa depan).</p>
  <ul>
    <li>Cek nilai setara di t = 5 (PV_lama × 1,09^5 = 28.318,14).</li>
    <li>Verifikasi ulang tidak ada suku t=3 tercantum di soal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan jangkar eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan di Subbab 18C. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Menetapkan nilai X dan 1,5X dari persamaan nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan PV_lama = X·v^2 + 1,5X·v^5 untuk memperoleh kedua cicilan baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien X = 1,09^{-2} + 1,5·1,09^{-5}.</li>
    <li>Nilai X = PV_lama / koefisien.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktorisasi rasio menghasilkan solusi tunggal eksak tanpa iterasi (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua faktor diskonto terlebih dahulu lalu jumlahkan.</p>
  <ul>
    <li>v^2 = 0.841680</li>
    <li>1,5·v^5 = 0.974897</li>
    <li>Total koefisien = 1.816577</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: X = 10.131,61 (dibayar di t=2) dan 1,5X = 15.197,41 (dibayar di t=5). Total nominal baru = 25.329,02.</p>
  <ul>
    <li>Bandingkan total nominal baru vs lama (selisih bunga akibat perpanjangan).</li>
    <li>Lakukan uji kewajaran bahwa 2,5X &gt; 23.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hasil akhir kontrak baru.</p>

  <h4>Keterkaitan</h4>
  <p>Diaudit menyeluruh di Subbab 18D. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Audit tabel saldo berjalan dan cek fokus T = 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan saldo utang akhir tepat 0,00 pada pembukuan kreditur maupun debitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji fokus T = 5: X·1,09^3 + 1,5X harus tepat sama dengan PV_lama·1,09^5.</li>
    <li>Cek selisih akhir mendekati 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi dua titik fokus membuktikan tidak ada kesalahan aljabar pada seluruh kasus (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua total di T = 5 secara terpisah.</p>
  <ul>
    <li>PV_lama×1,09^5 = 28.318,14</li>
    <li>X×1,09^3 + 1,5X = 28.318,14</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kedua nilai identik tepat pada 28.318,14 (selisih 0,00!). Kontrak penjadwalan ulang terverifikasi sah dan adil.</p>
  <ul>
    <li>Hitung juga saldo sisa tepat setelah pembayaran X di t=2.</li>
    <li>Pastikan saldo itu tumbuh tepat menjadi 1,5X di t=5.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit penuh selesai.</p>

  <h4>Keterkaitan</h4>
  <p>Siap menutup Buku 09. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Rangkuman evaluasi dan transisi ke Buku 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan hasil kajian kasus serta mengantar pembaca memasuki rumpun Pinjaman dan Amortisasi (Buku 10).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh tujuan Buku 09 terpenuhi: pemodelan arus kas bebas, fokus fleksibel, persamaan dua variabel, dan audit saldo.</li>
    <li>Batas akhir: jika terdapat puluhan cicilan periodik rata dan perlu dipisah pokok vs bunga tiap bulan, gunakan Buku 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan nilai merupakan fondasi matematis yang menyatukan seluruh rumpun anuitas, pinjaman, dan valuasi pasar modal (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas temuan dalam satu paragraf rekomendasi eksekutif.</p>
  <ul>
    <li>Sebutkan beban tambahan bunga akibat perpanjangan tenor.</li>
    <li>Tunjukkan keterkaitan ke Buku 10.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi akhir: jadwal baru (Rp10.131,61 di t=2 dan Rp15.197,41 di t=5) sah pada i = 9% dengan PV identik Rp18.404,85.</p>
  <ul>
    <li>Catat tiga konsep inti Buku 09 yang wajib dibawa ke Buku 10.</li>
    <li>Selesai.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung menuju Buku 10 (Pinjaman dan Skedul Angsuran). Sumber: Broverman (2017).</p>

  </details>

</details>
