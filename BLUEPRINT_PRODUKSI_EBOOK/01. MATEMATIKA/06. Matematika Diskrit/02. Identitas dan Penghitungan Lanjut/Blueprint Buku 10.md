<h1>Derangemen dan Aplikasi Inklusi-Eksklusi</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> derangemen (permutasi tanpa titik tetap), bilangan rencontres, polinomial benteng, masalah ménages, permanen matriks larangan, algoritma pembangkitan derangemen acak seragam, serta aplikasi prinsip inklusi-eksklusi pada surjeksi, teori bilangan, dan larangan berdampingan. Bukti dasar prinsip inklusi-eksklusi menjadi milik Buku 09, teorema binomial dan multinomial menjadi milik Buku 07–08, prinsip dan pemilihan dasar menjadi milik Buku 01–06, pembuktian bijektif umum menjadi milik Buku 11, teori fungsi pembangkit formal lengkap menjadi milik Buku 16, identitas operasi himpunan abstrak menjadi milik cabang Logika Matematika Buku 23, dan distribusi Poisson kontinu menjadi milik cabang Probabilitas Buku 03.</p>

<p><strong>Standar Disiplin (01. Matematika):</strong> seluruh definisi formal, domain, notasi (<code>D_n</code>, <code>D_{n,k}</code>, <code>M_n</code>, <code>R_B(x)</code>, <code>S(m,n)</code>, <code>φ(n)</code>, <code>μ(d)</code>, <code>perm(A)</code>), contoh tandingan, dan verifikasi numerik diselaraskan dengan konvensi literatur kombinatorika akademik dan barisan OEIS A000166.</p>

<details>
<summary><h2>Bab 1: Permutasi Tanpa Titik Tetap dan Masalah Montmort</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini mendefinisikan derangemen secara formal melalui fungsi bijektif tanpa titik tetap, memetakannya ke teka-teki historis kartu Montmort, serta membedakan himpunan berlarangan dari permutasi bebas. Kasus berjumlah besar dan rumus inklusi-eksklusi analitis belum diturunkan di sini karena akan dibangun pada Bab 3.</p>

  <details>
  <summary><h3>A. Konsep Titik Tetap pada Bijeksi Himpunan Hingga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kriteria titik tetap pada permutasi himpunan berhingga dan memilah permutasi berdasarkan ada tidaknya elemen yang tetap di indeks semula (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi permutasi σ pada S_n sebagai pemetaan satu-satu dari {1, …, n} ke dirinya sendiri</li>
    <li>Identifikasi elemen x yang memenuhi persamaan σ(x) = x beserta himpunan titik tetap Fix(σ)</li>
    <li>Pencirian derangemen sebagai anggota S_n dengan kardinalitas Fix(σ) bernilai nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat taknegatif n, [n] = {1, 2, …, n}, S_n adalah grup simetri atas [n], dan Fix(σ) = {i ∈ [n] : σ(i) = i}. Suatu σ ∈ S_n disebut derangemen bila Fix(σ) = ∅ (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keanggotaan derangemen dilakukan lewat tiga langkah: (1) tulis σ dalam notasi dua baris, (2) bandingkan tiap entri kolom bawah dengan indeks kolom atas, (3) terima σ bila tidak ada satu pasang pun yang identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa apakah σ = (2, 3, 1, 4) merupakan derangemen pada [4]. Karena σ(4) = 4, elemen 4 adalah titik tetap sehingga σ bukan derangemen. Latihan: klasifikasikan tiga permutasi (3, 1, 4, 2), (4, 2, 1, 3), dan (2, 1, 4, 3) berdasarkan anggota Fix(σ).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengenalan titik tetap dan klasifikasi biner; belum membahas probabilitas kemunculan titik tetap atau distribusi jumlah titik tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Bertumpu pada permutasi dasar dari Buku 03–04 dan menjadi fondasi terminologis bagi seluruh uraian Montmort serta subfaktorial di bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang kerap muncul adalah menganggap σ(i) ≠ i hanya perlu dicek pada elemen pertama dan terakhir, padahal syarat ketiadaan titik tetap berlaku menyeluruh atas setiap i ∈ [n].</p>
  </details>

  <details>
  <summary><h3>B. Asal-Usul Teka-Teki Kartu Montmort Tahun 1708</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan permainan kartu 'le problème des rencontres' karya Pierre Rémond de Montmort dengan perumusan matematis derangemen modern (Montmort, 1708; Stanley, 2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penarikan kartu berpasangan dari dua dek berlabel 1 sampai n pada edisi Paris 1708</li>
    <li>Peran surat-menyurat Montmort dan Nicolas Bernoulli (1713) dalam memperumum persoalan</li>
    <li>Kaitan historis antara peluang menang permainan kartu dan rasio D_n/n!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam istilah Montmort (1708, 1713), suatu 'rencontre' terjadi tatkala kartu pada urutan ke-k menyandang label k. Ketiadaan rencontre persis sepadan dengan kejadian komplemen tidak adanya titik tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan historis dilakukan dengan menerjemahkan aturan permainan: (1) tetapkan urutan acuan dek pertama 1..n, (2) nyatakan dek kedua sebagai σ ∈ S_n, (3) hitung peluang sekurang-kurangnya satu kecocokan sebagai 1 − D_n/n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada versi mini permainan Montmort dengan 4 kartu bernomor 1 hingga 4, dari 4! = 24 susunan hanya 9 susunan tanpa satu pun kecocokan; artinya peluang muncul minimal satu rencontre sebesar 15/24 = 5/8. Latihan: terjemahkan versi 5 kartu berlabel A, K, Q, J, 10 ke dalam model S_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada konteks historis dan pemodelan permainan kartu tunggal; bukti Euler 1751 tentang rekurens ditunda ke Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas definisi titik tetap dari Subbab A menjadi narasi masalah klasik yang mengantar pembaca pada enumerasi eksplisit di Bab 2.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan Himpunan Derangemen dan Permutasi Bebas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ukuran serta karakter struktural himpunan derangemen D(n) terhadap himpunan permutasi penuh S_n (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencacahan selisih himpunan S_n \ D(n) sebagai kumpulan permutasi bersekurang-kurangnya satu titik tetap</li>
    <li>Pertumbuhan rasio |D(n)| / |S_n| terhadap n kecil mulai n = 1 hingga n = 6</li>
    <li>Pengamatan bahwa pembatasan σ(i) ≠ i tidak membagi ruang sampel secara merata per posisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D(n) ⊆ S_n menyatakan himpunan seluruh derangemen pada [n], sementara D_n = |D(n)| disebut bilangan derangemen atau subfaktorial !n (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan ukuran kedua himpunan: (1) hitung |S_n| = n!, (2) tentukan |D(n)| melalui daftar atau rumus, (3) evaluasi proporsi p_n = D_n/n! serta komplemen q_n = 1 − D_n/n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 diperoleh |S_3| = 6 dan |D(3)| = 2, sehingga tepat 2 permutasi bebas titik tetap dan 4 memuat titik tetap (rasio 1/3). Latihan: susun tabel perbandingan |S_n|, |D(n)|, dan |S_n \ D(n)| bagi n = 1, 2, 3, 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian limit e^{-1} secara analitis; nilai batas dibahas khusus pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan definisi Subbab A dengan kesadaran kuantitatif awal sebelum pembaca menghitung nilai-nilai kecil secara rinci pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Banyak pemula mengira menghapus satu pilihan per posisi memberi (n−1)!; padahal |D(3)| = 2 kebetulan sama dengan 2!, tetapi |D(4)| = 9 jauh melampaui 3! = 6.</p>
  </details>

  <details>
  <summary><h3>D. Notasi Satu Baris, Dua Baris, dan Dekomposisi Siklus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan permutasi ke tiga notasi baku guna mendeteksi titik tetap secara cepat tanpa kesalahan pembacaan (Bóna, 2017, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi antara notasi dua baris, notasi kata satu baris (one-line), dan notasi siklus disjoin</li>
    <li>Ketiadaan siklus berpanjang satu (1-cycle) sebagai ciri khas derangemen</li>
    <li>Pemilihan notasi paling efisien saat memeriksa permutasi berdimensi sedang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus panjang 1 ditulis (k) bila σ(k) = k. Menurut konvensi Bóna (2017), permutasi σ ∈ S_n adalah derangemen tepat ketika dekomposisi siklus disjoinnya hanya memuat siklus berpanjang ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur deteksi berbasis siklus: (1) mulai dari i = 1, telusuri orbit i → σ(i) → σ²(i) hingga kembali ke i, (2) ulangi bagi elemen yang belum dikunjungi, (3) periksa apakah panjang minimum siklus sekurang-kurangnya 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permutasi satu baris 3412 terurai menjadi siklus (1 3)(2 4) yang berpanjang 2 dan 2, sehingga ia derangemen. Latihan: uraikan 51243 dan 23154 ke dalam siklus disjoin lalu nyatakan apakah keduanya terbebas dari 1-siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas enumerasi tipe siklus berdasarkan bilangan Stirling pertama; sifat struktur siklus mendalam ditempatkan di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat baca utama bagi Subbab E dan pemeriksaan manual Bab 2 serta analisis siklus pada Bab 7.</p>
  </details>

  <details>
  <summary><h3>E. Penyusunan Syarat Larangan Posisi secara Sistematis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan himpunan sifat terlarang A_i sebagai prasyarat penerapan prinsip inklusi-eksklusi pada masalah derangemen (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendefinisian kejadian buruk A_i = {σ ∈ S_n : σ(i) = i} untuk setiap indeks i ∈ [n]</li>
    <li>Penafsiran gabungan ⋃_{i=1}^{n} A_i sebagai seluruh permutasi yang melanggar syarat derangemen</li>
    <li>Kesesuaian antara komplemen gabungan dan himpunan derangemen D(n)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika U = S_n adalah semesta permutasi dan P_i menyatakan sifat 'elemen i berada di posisi aslinya', maka A_i = {σ ∈ U : σ memenuhi P_i} sehingga D(n) = U \ ⋃_{i=1}^{n} A_i (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perumusan larangan: (1) tetapkan indeks objek 1..n yang memiliki posisi baku, (2) tuliskan tepat satu syarat pelanggaran A_i per objek, (3) nyatakan irisan A_{i_1} ∩ … ∩ A_{i_k} sebagai penguncian k posisi sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pemasangan 4 label map arsip {1,2,3,4}, A_2 berarti map ke-2 menempati slot ke-2, sedangkan A_2 ∩ A_4 berarti slot ke-2 dan ke-4 sama-sama tepat; sisa 2 slot masih dapat bertukar 2! = 2 cara. Latihan: definisikan A_i dan hitung |A_1 ∩ A_3 ∩ A_5| untuk n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Berhenti pada perumusan himpunan A_i dan ukuran irisan tunggal; penjumlahan inklusi-eksklusi menyeluruh dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori dasar inklusi-eksklusi Buku 09 dengan objek spesifik derangemen yang diolah tuntas pada Bab 3.</p>
  </details>

  <details>
  <summary><h3>F. Distingsi Derangemen terhadap Kombinasi dan Permutasi Siklik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan syarat ketiadaan titik tetap dari penghitungan siklik meja bundar serta pemilihan tak berurutan agar model tidak tertukar (Brualdi, 2010, Bab 3 & 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan antara permutasi siklik (n−1)! dan derangemen D_n</li>
    <li>Alasan urutan posisi mutlak diperlukan untuk mendefinisikan kecocokan objek-tempat</li>
    <li>Peringatan terhadap penyamaan masalah duduk melingkar tanpa acuan posisi dengan derangemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua permutasi siklik dianggap identik bila satu merupakan rotasi dari yang lain sehingga jumlahnya (n−1)!. Sebaliknya, derangemen selalu diukur terhadap pemetaan identitas id ∈ S_n (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda model: (1) tanyakan apakah ada label posisi tetap atau mitra acuan (kursi bernomor, amplop bernama), (2) bila ya gunakan kerangka S_n dan D_n, (3) bila rotasi dianggap ekuivalen gunakan kelas ekuivalensi siklik terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4, banyak susunan meja bundar bebas rotasi adalah (4−1)! = 6, sedangkan derangemen terhadap label kursi 1–4 berjumlah D_4 = 9. Latihan: identifikasi mana dari tiga kasus—pindah kursi bernomor, lingkaran tari tanpa nomor, dan tukar topi berpemilik—yang termasuk model derangemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rotasi dengan pasangan suami-istri (ménages); masalah meja bundar berlarangan pasangan dikaji penuh pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan pagar konseptual tegas sebelum pembaca memulai pencacahan tangan pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan klasik terjadi ketika siswa menyamakan jumlah derangemen n objek dengan (n−1)! karena mengira 'setiap orang bergeser satu langkah' mencakup seluruh derangemen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Nilai Awal Subfaktorial dan Enumerasi Langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan verifikasi enumeratif lengkap untuk n kecil dari n = 0 hingga n = 4 beserta pengamatan tanda bergantian pada selisih terhadap faktorial. Pendekatan daftar eksplisit membangun intuisi kuat sebelum rumus umum diperkenalkan di Bab 3.</p>

  <details>
  <summary><h3>A. Konvensi Kosong D_0 = 1 dan Alasan Teknisnya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan penetapan nilai D_0 = 1 pada himpunan kosong berdasarkan definisi logis vakuus serta konsistensi deret eksponensial (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran bijeksi tunggal dari himpunan kosong ∅ ke dirinya sendiri</li>
    <li>Ketiadaan elemen dalam ∅ yang dapat melanggar kondisi σ(x) ≠ x (vacuously true)</li>
    <li>Kebutuhan nilai D_0 = 1 agar rumus jumlah bergantian dan fungsi pembangkit tetap berlaku di n = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi OEIS A000166 mencatat barisan derangemen mulai dari n = 0: 1, 0, 1, 2, 9, 44, 265, …. Pemetaan kosong f : ∅ → ∅ adalah satu-satunya anggota S_0 dan tidak memuat titik tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa konsistensi D_0 = 1: (1) substitusi n = 0 ke jumlah bergantian n! ∑_{k=0}^n (−1)^k/k!, (2) pastikan 0!·(−1)^0/0! = 1, (3) bandingkan dengan syarat awal rekurens D_2 = 1·(D_1 + D_0) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila D_0 keliru ditetapkan bernilai 0, maka D_2 = (2−1)(D_1 + D_0) menghasilkan 0, padahal (2, 1) jelas merupakan derangemen atas {1, 2}. Latihan: tunjukkan nilai D_n yang salah pada n = 2, 3, 4 akibat mengasumsikan D_0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada justifikasi n = 0 dan dampaknya pada syarat awal; deret pangkat lengkap baru dibentuk di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jangkar awal bagi nilai D_1 sampai D_4 di sisa bab ini serta bagi rekurens orde dua di Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Kasus Tunggal n = 1 dan Sepasang Objek n = 2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung D_1 = 0 dan D_2 = 1 dengan mendaftar seluruh anggota S_1 dan S_2 tanpa rumus bantu (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencatatan S_1 = {(1)} dan ketiadaan permutasi bebas titik tetap</li>
    <li>Pencatatan S_2 = {(1, 2), (2, 1)} serta identifikasi satu-satunya siklus transposisi (1 2)</li>
    <li>Analisis peluang 0% pada n = 1 versus 50% pada n = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 1 berlaku D_1 = 0 karena identitas satu-satunya peta di S_1. Untuk n = 2 berlaku D_2 = 1 karena (2, 1) merupakan satu-satunya derangemen (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah enumerasi mini: (1) tulis semua n! urutan yang mungkin, (2) tandai posisi cocok dengan garis bawah, (3) kumpulkan hanya urutan tanpa garis bawah sebagai anggota D(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua kurir bertukar paket tanpa boleh memegang paket semula: hanya ada 1 cara sah (silang). Latihan: nyatakan selisih n!/e − D_n untuk n = 1 dan n = 2 hingga empat angka desimal (e ≈ 2,7183).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan metode diagram pohon atau inklusi-eksklusi; kasus n = 3 dan n = 4 dibedah di subbab selanjutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan basis induksi paling sederhana untuk pembuktian rekurens Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Enumerasi Enam Permutasi pada S_3</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah seluruh 6 permutasi dari {1, 2, 3} menurut jumlah titik tetap dan memverifikasi D_3 = 2 (Bóna, 2017, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar lengkap 3! = 6 permutasi dalam notasi satu baris dan siklus</li>
    <li>Pengelompokan: 1 permutasi dengan 3 titik tetap, 3 dengan 1 titik tetap, 0 dengan 2 titik tetap</li>
    <li>Konfirmasi bahwa D_3 = 2 terdiri atas dua 3-siklus: (1 2 3) dan (1 3 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi S_3 menurut k = |Fix(σ)| memenuhi ∑_{k=0}^3 D_{3,k} = 2 + 3 + 0 + 1 = 6 = 3!, dengan mustahilnya tepat n−1 titik tetap (Bóna, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mempartisi S_3 secara rapi: (1) susun keenam permutasi secara leksikografis, (2) hitung |Fix(σ)| masing-masing, (3) periksa jumlah frekuensi terhadap 3! = 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 123, 132, 213, 231, 312, 321, hanya 231 = (1 2 3) dan 312 = (1 3 2) yang tidak memiliki titik tetap; jadi D_3 = 2 dan D_3/3! = 1/3. Latihan: jelaskan secara langsung mengapa mustahil ada permutasi di S_3 dengan tepat 2 titik tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membedah n = 3; perumuman partisi tepat k titik tetap ke sembarang n dikerjakan pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan enumerasi Subbab B dan memberi bahan pembanding nyata untuk pohon keputusan n = 4 pada Subbab D.</p>
  </details>

  <details>
  <summary><h3>D. Pohon Keputusan dan Daftar Sembilan Derangemen pada S_4</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftar kesembilan derangemen pada {1, 2, 3, 4} secara sistematis dengan pohon keputusan dan mengelompokkan tipe siklusnya (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembangunan pohon bercabang berdasarkan pilihan posisi pertama σ(1) ∈ {2, 3, 4}</li>
    <li>Pencacahan tepat 3 derangemen pada tiap cabang σ(1) = 2, 3, 4 sehingga total 3 × 3 = 9</li>
    <li>Pemisahan sembilan derangemen menjadi enam 4-siklus dan tiga produk dua 2-siklus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga cabang simetris menghasilkan D_4 = 3·3 = 9. Dalam notasi tipe siklus: terdapat enam siklus tunggal panjang 4 dan tiga pasangan transposisi (1 2)(3 4), (1 3)(2 4), (1 4)(2 3) (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menelusuri cabang σ(1) = 2: (1) isi σ(2) dengan 1, 3, atau 4; (2) bila σ(2) = 1 sisa {3, 4} wajib menjadi (4, 3); (3) bila σ(2) = 3 atau 4 tentukan posisi 4 agar tidak jatuh di indeks 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cabang σ(1) = 2 memuat tepat: 2143, 2341, dan 2413. Cabang σ(1) = 3 dan σ(1) = 4 masing-masing juga berisi 3 anggota. Latihan: tuliskan keenam derangemen pada cabang σ(1) = 3 dan σ(1) = 4 lalu tandai mana yang merupakan produk dua transposisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Enumerasi langsung dihentikan pada n = 4 karena n = 5 memiliki 44 derangemen; kasus n ≥ 5 memanfaatkan rumus Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi verifikasi konkret saat rumus jumlah bergantian diuji pada Bab 3 dan saat tipe siklus dibahas ulang di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Saat menggunakan pohon keputusan, siswa kerap memasukkan 2431 padahal posisi ke-3 terisi 3 (titik tetap); verifikasi tiap entri terhadap indeks kolom selalu diwajibkan.</p>
  </details>

  <details>
  <summary><h3>E. Pengamatan Pola Selisih n D_{n-1} − D_n untuk n Kecil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan pola tanda bergantian pada selisih D_n − n·D_{n-1} dari data n = 1 sampai n = 4 sebelum pembuktian formal (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel n, D_n, n·D_{n-1}, serta selisih Δ_n = D_n − n·D_{n-1}</li>
    <li>Identifikasi barisan selisih −1, +1, −1, +1 seiring bertambahnya n</li>
    <li>Dugaan awal rumus rekurens orde satu D_n = n·D_{n-1} + (−1)^n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari Graham, Knuth, & Patashnik (1994), pengamatan empiris n ≤ 5 memperlihatkan D_n − n·D_{n-1} = (−1)^n, yang menandakan osilasi D_n di sekitar kelipatan n·D_{n-1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah eksplorasi numerik: (1) hitung nilai D_n hingga n = 4 dari enumerasi, (2) kalikan D_{n-1} dengan n, (3) kurangkan untuk melihat pola tanda +1 dan −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2: 1 − 2(0) = +1; n = 3: 2 − 3(1) = −1; n = 4: 9 − 4(2) = +1. Dengan pola tersebut, tebakan untuk n = 5 adalah 5(9) − 1 = 44. Latihan: gunakan dugaan sama untuk memperkirakan D_6 dan D_7, lalu bandingkan dengan OEIS A000166.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya bersifat dugaan induktif dari tabel awal; pembuktian deduktif baru diberikan di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani data numerik Bab 2 menuju formulasi inklusi-eksklusi di Bab 3 dan pembuktian rekurens di Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Penurunan Rumus Tertutup Derangemen melalui Inklusi-Eksklusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksplisit D_n = n! ∑_{k=0}^n (−1)^k/k! secara penuh menggunakan prinsip inklusi-eksklusi pada himpunan sifat larangan A_i. Bukti rekurens maupun bentuk integral tidak dimasukkan di sini agar fokus tetap pada penalaran inklusi-eksklusi.</p>

  <details>
  <summary><h3>A. Pernyataan Bentuk Komplemen Prinsip Inklusi-Eksklusi pada S_n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis ulang prinsip inklusi-eksklusi versi komplemen tepat untuk menghitung anggota S_n yang lolos dari seluruh himpunan larangan A_1, …, A_n (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum |U \ ⋃ A_i| = ∑_{S ⊆ [n]} (−1)^{|S|} |⋂_{i ∈ S} A_i|</li>
    <li>Pengelompokan suku menurut ukuran himpunan bagian k = |S|</li>
    <li>Alasan simetri yang menyamakan nilai |⋂_{i ∈ S} A_i| bagi seluruh S berukuran k</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan van Lint & Wilson (2001), untuk keluarga himpunan A_1, …, A_n ⊆ U berlaku |⋂_{i=1}^n A_i^c| = |U| + ∑_{k=1}^n (−1)^k S_k dengan S_k = ∑_{|I|=k} |⋂_{i ∈ I} A_i|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penerapan: (1) tetapkan U = S_n sehingga |U| = n!, (2) bentuk suku koreksi S_1 sampai S_n, (3) pastikan tanda (−1)^k bergantian mulai dari pengurangan S_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: S_0 = 6, S_1 = 3·2! = 6, S_2 = 3·1! = 3, S_3 = 1·0! = 1, maka |D(3)| = 6 − 6 + 3 − 1 = 2. Latihan: uraikan S_0 hingga S_4 untuk n = 4 dan verifikasi hasilnya sama dengan 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan teorema dasar inklusi-eksklusi telah dibuktikan pada Buku 09 sehingga tidak mengulang bukti umum induksi/koefisien binomialnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan kerangka himpunan Bab 1 Subbab E menjadi penjumlahan aljabar yang siap disederhanakan di Subbab B dan C.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Kardinalitas Irisan k Himpunan Larangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai eksak |A_{i_1} ∩ … ∩ A_{i_k}| serta jumlah seluruh irisan berukuran k pada ruang S_n (Stanley, 2011, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguncian tepat k titik tetap σ(i_r) = i_r menyisakan n − k elemen bebas</li>
    <li>Total cara memilih k indeks tetap dari [n] sebanyak C(n, k)</li>
    <li>Perkalian C(n, k) · (n − k)! yang menyederhana menjadi n! / k!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap subset I ⊆ [n] dengan |I| = k, irisan ⋂_{i ∈ I} A_i berisi seluruh permutasi yang memfiksasi I; kardinalitasnya tepat (n − k)! dan tidak bergantung pada anggota I (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan S_k: (1) kunci k posisi tertentu sebagai titik tetap, (2) susun sisa n − k objek secara bebas dalam (n − k)! cara, (3) kalikan dengan banyak pemilihan I yakni C(n, k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 6 dan k = 2, banyak cara memilih dua titik tetap adalah C(6, 2) = 15, dan setiap pilihan memiliki 4! = 24 permutasi sehingga S_2 = 15 × 24 = 360 = 6!/2!. Latihan: hitung S_3 dan S_4 untuk n = 6 serta periksa identitas S_k = 6!/k!.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kondisi larangan simetris σ(i) = i; posisi terlarang tak simetris dibahas dengan polinomial benteng di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan suku S_k yang langsung dimasukkan ke penjumlahan tertutup pada Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Penyederhanaan ke Rumus Jumlah Bergantian n! ∑ (−1)^k / k!</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan ekspresi S_k ke bentuk ringkas subfaktorial !n = n! ∑_{k=0}^n (−1)^k / k! dan memverifikasi pembatalan suku (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi S_k = n!/k! ke dalam rumus komplemen inklusi-eksklusi</li>
    <li>Faktorisasi n! ke luar tanda sigma dan pembacaan suku k = 0 serta k = 1 yang saling meniadakan</li>
    <li>Bentuk ringkas alternatif !n = n! ∑_{k=2}^n (−1)^k / k! untuk n ≥ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Derangemen menyatakan bahwa bagi setiap bilangan bulat n ≥ 0 berlaku D_n = n! ∑_{k=0}^n (−1)^k / k! (Rosen, 2019). Karena suku k = 0 bernilai +1 dan suku k = 1 bernilai −1, keduanya saling menghapus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penyederhanaan: (1) tulis D_n = ∑_{k=0}^n (−1)^k C(n,k)(n−k)!, (2) ganti C(n,k)(n−k)! = n!/k!, (3) keluarkan n! sebagai faktor bersama dan mulai penjumlahan dari k = 2 bila n ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 5: D_5 = 120·(1/2 − 1/6 + 1/24 − 1/120) = 60 − 20 + 5 − 1 = 44. Latihan: jabarkan perhitungan serupa untuk n = 6 guna memperoleh D_6 = 265 tanpa kalkulator.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada manipulasi aljabar hingga n berhingga; perilaku batas ketika n → ∞ dianalisis secara khusus pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan puncak analitis paruh awal buku yang menjadi rujukan perhitungan bagi Bab 6, 12, 13, dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menghentikan jumlah bergantian sebelum k = n atau lupa memasukkan tanda negatif pada k ganjil karena kekeliruan satu suku akhir langsung membalik hasil sebanyak ±1.</p>
  </details>

  <details>
  <summary><h3>D. Komputasi Eksak n = 5, 6, 7 Menggunakan Pembatalan Faktorial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan aritmetika eksak D_n tanpa pembagian pecahan berlebih dengan mengalikan faktor n!/k! secara berurutan (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan n!/k! sebagai hasil kali turun n(n−1)…(k+1)</li>
    <li>Pembangunan suku berantai dari belakang (k = n menuju k = 0) agar seluruh angka bulat</li>
    <li>Verifikasi nilai D_5 = 44, D_6 = 265, dan D_7 = 1854</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mendefinisikan t_k = n!/k!, tiap suku sebelumnya diperoleh lewat relasi bulat t_{k-1} = k · t_k dimulai dari t_n = 1 (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma kertas bersih: (1) mulai dari t_n = 1 dan jumlah S = (−1)^n, (2) untuk k turun dari n−1 ke 2 hitung t_k = (k+1)·t_{k+1}, (3) tambahkan (−1)^k · t_k ke S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 7: t_7 = 1, t_6 = 7, t_5 = 42, t_4 = 210, t_3 = 840, t_2 = 2520; jumlah bertanda menghasilkan 2520 − 840 + 210 − 42 + 7 − 1 = 1854. Latihan: gunakan algoritma sama guna membuktikan D_8 = 14833.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas komputasi big-integer untuk n sangat besar; topik algoritmik dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ketangkasan komputasi manual sebelum relasi rekurens yang lebih ringkas diperkenalkan di Bab 4.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi Silang dengan Metode Perhitungan Dua Sisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kebenaran rumus inklusi-eksklusi melalui identitas partisi total permutasi ∑_{k=0}^n C(n, k) D_{n-k} = n! (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan S_n menjadi himpunan saling lepas berdasarkan jumlah titik tetap k</li>
    <li>Kaitan bahwa bila k titik tetap dipilih, sisa n − k elemen wajib mengalami derangemen</li>
    <li>Substitusi hasil D_0 hingga D_5 ke sisi kiri dan pemeriksaan kesamaan dengan n!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas partisi dasar berbunyi ∑_{k=0}^n C(n, k) D_{n-k} = n!, atau setara ∑_{k=0}^n C(n, k) D_k = n! karena simetri C(n, k) = C(n, n−k) (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji silang: (1) pilih nilai n, (2) hitung suku C(n, k) D_k bagi k = 0..n, (3) jumlahkan semuanya lalu cocokkan dengan nilai faktorial n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5: 1(1) + 5(0) + 10(1) + 10(2) + 5(9) + 1(44) = 1 + 0 + 10 + 20 + 45 + 44 = 120 = 5!. Latihan: verifikasi identitas serupa pada n = 6 memakai D_6 = 265 dan cocokkan terhadap 6! = 720.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai identitas sebagai verifikasi; inversi binomial formal dari identitas ini untuk menurunkan ulang D_n dikaji pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju bilangan rencontres D_{n,k} pada Bab 6 dan inversi binomial pada Bab 8.</p>
  </details>

  <details>
  <summary><h3>F. Variasi Rumus dengan Larangan Bersifat Terbatas pada m Objek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas rumus inklusi-eksklusi ketika syarat σ(i) ≠ i hanya diberlakukan pada tepat m objek dari total n objek (Bóna, 2017, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan antara objek yang dilarang berada di posisi asli (m buah) dan objek bebas (n − m buah)</li>
    <li>Pembangunan jumlah S_k = C(m, k) (n − k)! untuk 0 ≤ k ≤ m</li>
    <li>Kasus ekstrem m = n (derangemen penuh) dan m = 0 (permutasi bebas n!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika himpunan terlarang hanya M ⊆ [n] berukuran m, maka banyaknya permutasi tanpa titik tetap pada M adalah f(n, m) = ∑_{k=0}^m (−1)^k C(m, k) (n − k)! (Bóna, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian: (1) tentukan m sebagai jumlah posisi berlarangan, (2) ubah batas atas sigma menjadi m alih-alih n, (3) hitung suku (−1)^k C(m, k)(n − k)! untuk tiap k = 0..m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal 5 berkas diurutkan, tetapi hanya 3 berkas rahasia (m = 3) yang dilarang kembali ke loker asalnya: f(5, 3) = 120 − 3(24) + 3(6) − 1(2) = 120 − 72 + 18 − 2 = 64. Latihan: hitung f(6, 2) dan periksa menggunakan komplemen langsung |S_6| − |A_1 ∪ A_2|.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menangani larangan diagonal σ(i) ≠ i pada subset indeks; larangan umum i → j berpola bebas diselesaikan dengan polinomial benteng Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kelenturan rumus Bab 3 saat menghadapi masalah penugasan parsial di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi ketika siswa tetap memakai rumus C(m,k)D_{m-k}(n−m)! seolah posisi bebas tidak boleh bertukar dengan posisi berlarangan; model itu salah karena m objek tetap bisa menempati slot n − m.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Dua Relasi Rekurens Derangemen dan Pembuktiannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan dua relasi rekurens paling penting pada subfaktorial: rekurens orde dua D_n = (n−1)(D_{n-1} + D_{n-2}) melalui analisis elemen 1, dan rekurens orde satu D_n = n D_{n-1} + (−1)^n melalui aljabar. Konvergensi rasio D_n/n! dibahas di Bab 5.</p>

  <details>
  <summary><h3>A. Bukti Kombinatorial Rekurens Orde Dua D_n = (n−1)(D_{n-1} + D_{n-2})</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan D_n = (n−1)(D_{n-1} + D_{n-2}) untuk n ≥ 2 dengan membagi derangemen menurut posisi citra elemen 1 (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan k = σ(1) yang memiliki tepat n − 1 kemungkinan</li>
    <li>Kasus saling tukar σ(k) = 1 yang menyisakan derangemen atas n − 2 elemen</li>
    <li>Kasus tak saling tukar σ(k) ≠ 1 yang berbijeksi dengan derangemen atas n − 1 elemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi Euler-Montmort orde dua berbunyi D_n = (n−1)(D_{n-1} + D_{n-2}) untuk n ≥ 2 dengan syarat awal D_0 = 1 dan D_1 = 0 (Brualdi, 2010; Euler, 1753).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pembuktian: (1) tetapkan k = σ(1) ∈ {2, …, n}, (2) pada kasus σ(k) = 1 derangemen sisa berjumlah D_{n-2}, (3) pada kasus σ(k) ≠ 1 ganti larangan 'k dilarang ke 1' menjadi 'k dilarang ke k' sehingga terhitung D_{n-1}, (4) kalikan jumlah dengan (n−1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: pilih k = 2. Jika σ(2) = 1 ada D_2 = 1 derangemen (2143); jika σ(2) ≠ 1 ada D_3 = 2 derangemen (2341 dan 2413). Total tiap cabang 1 + 2 = 3, sehingga D_4 = 3·3 = 9. Latihan: tuliskan padanan kasus σ(3) = 1 dan σ(3) ≠ 1 pada S_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemecahan umum rekurens linear koefisien tak konstan melalui fungsi pembangkit; aspek EGF dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mengesahkan dugaan dari Bab 2 dan menyediakan fondasi bagi penurunan rekurens orde satu di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Saat membuktikan kasus σ(k) ≠ 1, siswa kadang lupa mengklarifikasi mengapa elemen k tetap tidak boleh memeta ke 1; perlu ditegaskan bahwa 'posisi 1' kini berperan sebagai posisi terlarang baru bagi k.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Aljabar Rekurens Orde Satu D_n = n D_{n-1} + (−1)^n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan D_n = n D_{n-1} + (−1)^n baik dari rumus tertutup inklusi-eksklusi maupun dari pengurangan rekurens orde dua (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trik selisih Δ_n = D_n − n D_{n-1} untuk mereduksi rekurens orde dua menjadi rasio −Δ_{n-1}</li>
    <li>Induksi tanda (−1)^n sejak n = 1 di mana Δ_1 = 0 − 1(1) = −1</li>
    <li>Verifikasi langsung dari pemisahan suku ke-n rumus tertutup n! ∑ (−1)^k/k!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari D_n = (n−1)D_{n-1} + (n−1)D_{n-2} diperoleh D_n − n D_{n-1} = −(D_{n-1} − (n−1)D_{n-2}). Iterasi ke bawah menghasilkan D_n − n D_{n-1} = (−1)^n (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan langsung: (1) tulis D_n = n·[(n−1)! ∑_{k=0}^{n-1} (−1)^k/k!] + n!·(−1)^n/n!, (2) kenali ekspresi dalam kurung sebagai D_{n-1}, (3) sederhanakan suku akhir menjadi (−1)^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji n = 6: D_6 = 6·44 + (−1)^6 = 264 + 1 = 265. Uji n = 7: D_7 = 7·265 + (−1)^7 = 1855 − 1 = 1854. Latihan: gunakan rekurens orde satu dari D_7 untuk menghitung D_8, D_9, dan D_10 lalu cocokkan dengan OEIS A000166.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi bijektif langsung dari selisih ±1; bukti bijektif Remmel disediakan di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan antara rumus jumlah Bab 3 dan sifat osilasi ganjil-genap yang dianalisis di Bab 5 serta Bab 7.</p>
  </details>

  <details>
  <summary><h3>C. Ekuivalensi Dua Rekurens dan Syarat Awal Minimal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa kedua rekurens secara aljabar saling mengimplikasikan asalkan syarat awal D_0 = 1 dan D_1 = 0 dipenuhi (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: dari orde dua ke orde satu lewat substitusi telescoping</li>
    <li>Arah balik: penjumlahan D_n − n D_{n-1} = (−1)^n dengan D_{n-1} − (n−1)D_{n-2} = (−1)^{n-1}</li>
    <li>Alasan orde satu cukup memakai satu nilai awal D_0 = 1, sedangkan orde dua memerlukan D_0 dan D_1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menjumlahkan D_n − n D_{n-1} = (−1)^n dan D_{n-1} − (n−1)D_{n-2} = (−1)^{n-1} meniadakan sisi kanan menjadi 0, sehingga langsung menghasilkan D_n = (n−1)(D_{n-1} + D_{n-2}) (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi kesetaraan: (1) pastikan D_0 = 1 pada kedua rumus, (2) buktikan D_1 = 1·1 − 1 = 0 pada orde satu, (3) tunjukkan selisih dua suku berurutan orde satu memulihkan orde dua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai awal diganti menjadi sembarang konstanta c pada orde dua dengan b_0 = c, b_1 = 0, barisan yang dihasilkan tidak lagi sepadan dengan orde satu yang memaksa b_1 = c − 1. Latihan: buktikan bahwa barisan bilangan Fibonacci tak memenuhi sifat reduksi tanda serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada rekurens derangemen standar; rekurens generalized r-derangemen tidak diuraikan pada subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca agar luwes memilih rekurens paling hemat saat menghadapi soal pembuktian keterbagian di Bab 7.</p>
  </details>

  <details>
  <summary><h3>D. Strategi Komputasi Iteratif Berbasis Rekurens</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi waktu hitung antara rumus inklusi-eksklusi dan rekurens orde satu dalam menyusun tabel D_n hingga n = 12 (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompleksitas jumlah operasi aritmetika O(n) pada iterasi orde satu</li>
    <li>Kebutuhan penyimpanan hanya satu nilai sebelumnya D_{n-1} tanpa tabel faktorial</li>
    <li>Pemeriksaan digit satuan nilai D_n untuk deteksi cepat kesalahan hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan D_n = n D_{n-1} + (−1)^n, tabel OEIS A000166 dari n = 0 hingga n = 10 dapat dibangun hanya lewat 10 perkalian dan 10 penambahan/pengurangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kerja tabel: (1) siapkan kolom n, D_{n-1}, n·D_{n-1}, (−1)^n, dan D_n, (2) iterasikan baris demi baris, (3) lakukan cek silang setiap kelipatan 3 memakai rekurens orde dua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan D_8 = 14833: D_9 = 9(14833) − 1 = 133497 − 1 = 133496; D_10 = 10(133496) + 1 = 1334961. Latihan: susun baris n = 11 dan n = 12 serta periksa angka satuannya (0 dan 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika presisi ganda berbasis komputer atau implementasi bahasa pemrograman.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan data numerik teruji yang dibutuhkan saat menaksir kesalahan aproksimasi n!/e di Bab 5.</p>
  </details>

  <details>
  <summary><h3>E. Identitas Jumlah Derangemen Berantai dari Rekurens</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan rekurens orde dua dan orde satu guna menurunkan identitas turunan seperti D_n + D_{n-1} = A000255(n−1) (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan barisan pembantu a_n = D_{n+1} + D_n yang bernilai 1, 1, 3, 11, 53, …</li>
    <li>Hubungan langsung D_n = (n−1) a_{n-2} yang mengindikasikan faktor (n−1) membagi D_n</li>
    <li>Penerapan aljabar sederhana pada jumlah berujung n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap n ≥ 1 berlaku D_{n+1} = n(D_n + D_{n-1}), sehingga n selalu membagi D_{n+1} (Euler, 1753; OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mencari pola pembagian: (1) tulis D_n sebagai kelipatan (n−1) dikali jumlah dua suku sebelumnya, (2) periksa sisa pembagian D_n oleh (n−1), (3) manfaatkan untuk membuktikan sifat genap-ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 6, D_6 = 265 = 5 × (44 + 9) = 5 × 53, sehingga 5 | 265. Untuk n = 7, D_7 = 1854 = 6 × (265 + 44) = 6 × 309, sehingga 6 | 1854. Latihan: buktikan bahwa 2n selalu membagi D_{2n+1} untuk setiap n ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan teori bilangan lebih lanjut (seperti kongruensi modulo 8) disimpan terpisah pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dengan kaitan struktural langsung menuju sifat keterbagian Bab 7 dan deret pembulatan Bab 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Aproksimasi Eksponensial, Fungsi Pembulatan, dan Peluang Konvergensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan derangemen dengan bilangan Euler e melalui deret Maclaurin e^{-1}, membuktikan rumus pembulatan D_n = ⌊n!/e + 1/2⌋ untuk n ≥ 1, dan mengkuantifikasi laju konvergensi peluang P(derangemen). Deret fungsi pembangkit formal untuk variabel bebas x baru dibahas di Bab 9.</p>

  <details>
  <summary><h3>A. Deret Maclaurin e^{-1} dan Hubungannya dengan Rasio D_n/n!</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rasio D_n/n! merupakan jumlah parsial ke-n dari deret Taylor e^{-1} (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian e^{-x} = ∑_{k=0}^∞ (−1)^k x^k/k! dan substitusi x = 1</li>
    <li>Identifikasi D_n/n! sebagai jumlah parsial s_n = ∑_{k=0}^n (−1)^k/k!</li>
    <li>Nilai numerik e^{-1} ≈ 0,36787944117…</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membagi rumus tertutup dengan n! menghasilkan D_n/n! = ∑_{k=0}^n (−1)^k/k!, yang konvergen menuju e^{-1} = 1/e ≈ 0,3678794412 (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan perbandingan: (1) hitung rasio D_n/n! hingga n = 6, (2) bandingkan dengan nilai acuan e^{-1}, (3) perhatikan bahwa rasio bergantian lebih kecil (n ganjil) dan lebih besar (n genap) dari limitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: D_4/4! = 9/24 = 0,375000 (di atas e^{-1}); untuk n = 5: D_5/5! = 44/120 ≈ 0,366667 (di bawah e^{-1}). Latihan: hitung D_6/6! dan D_7/7! hingga enam angka desimal lalu ukur selisih mutlaknya terhadap 0,367879.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian konvergensi deret Maclaurin dari kalkulus; cukup mengutip hasil standar uji deret bergantian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian batas galat pada Subbab B dan rumus bilangan bulat terdekat pada Subbab C.</p>
  </details>

  <details>
  <summary><h3>B. Batas Galat Deret Bergantian |n!/e − D_n| &lt; 1/2</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara ketat bahwa selisih mutlak antara n!/e dan D_n selalu kurang dari 1/(n+1) sehingga kurang dari 1/2 untuk semua n ≥ 1 (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi sisa deret R_n = n!/e − D_n = n! ∑_{k=n+1}^∞ (−1)^k/k!</li>
    <li>Penerapan teorema Leibniz pada deret bergantian dengan suku mutlak turun monoton menuju nol</li>
    <li>Penyederhanaan batas atas |R_n| &lt; n!/(n+1)! = 1/(n+1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut estimasi deret bergantian, untuk tiap n ≥ 0 berlaku |n!/e − D_n| &lt; n!/(n+1)! = 1/(n+1). Bagi seluruh n ≥ 1, 1/(n+1) ≤ 1/2 (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian: (1) tulis n!/e − D_n = n! ∑_{k=n+1}^∞ (−1)^k/k!, (2) verifikasi |suku| turun dan menuju 0, (3) simpulkan galat lebih kecil daripada magnitudo suku pertama yang dibuang yakni 1/(n+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2, batas galat 1/3 ≈ 0,3333 sementara galat sebenarnya |2/e − 1| ≈ |0,7358 − 1| = 0,2642 &lt; 1/3. Latihan: bandingkan batas 1/(n+1) dengan galat eksak |n!/e − D_n| pada n = 3, 4, dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ketaksamaan batas atas mutlak; penguraian asimtotik halus suku kedua 1/(n+1) − 1/(n+1)(n+2) dibahas terpisah di Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung mengantarkan pada keabsahan rumus pembulatan ⌊n!/e + 1/2⌋ di Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Bukti Rumus Bilangan Bulat Terdekat D_n = ⌊n!/e + 1/2⌋</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap n ≥ 1, D_n merupakan satu-satunya bilangan bulat terdekat terhadap n!/e (Graham, Knuth, & Patashnik, 1994; Stanley, 2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ketidaksamaan −1/2 &lt; n!/e − D_n &lt; 1/2</li>
    <li>Penambahan 1/2 pada kedua ruas sehingga D_n &lt; n!/e + 1/2 &lt; D_n + 1</li>
    <li>Pengecualian eksplisit untuk n = 0 di mana ⌊1/e + 1/2⌋ = 0 ≠ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena D_n bilangan bulat dan |n!/e − D_n| &lt; 1/2 bagi n ≥ 1, nilai floor dari n!/e + 1/2 tepat sama dengan D_n: D_n = ⌊n!/e + 1/2⌋ = round(n!/e) (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi cepat: (1) pastikan n ≥ 1, (2) hitung nilai desimal n!/e, (3) bulatkan ke bilangan bulat terdekat (tambahkan 0,5 lalu ambil bagian bulat bawah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 5: 120/2,7182818 ≈ 44,1455, sehingga ⌊44,6455⌋ = 44 = D_5. Untuk n = 6: 720/2,7182818 ≈ 264,873, sehingga ⌊265,373⌋ = 265 = D_6. Latihan: gunakan rumus ini untuk memperoleh D_7 dan D_8 lalu cek silang dengan hasil Bab 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada n = 0! Wajib diingatkan sebagai batas domain agar rumus tidak diterapkan membabi buta.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan cara hitung tertutup paling ringkas yang melengkapi bentuk penjumlahan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Banyak pembaca lupa syarat n ≥ 1 lalu terkejut ketika ⌊0!/e + 1/2⌋ = ⌊0,8679⌋ = 0 gagal menghasilkan D_0 = 1.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk Eksponensial Alternatif Menggunakan Ceiling dan Floor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan varian rumus D_n = ⌊(n! + 1)/e⌋ untuk semua n ≥ 1 dan membandingkan stabilitas tanda galatnya (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda selisih n!/e − D_n pada n genap versus n ganjil</li>
    <li>Penambahan 1/e untuk menggeser interval galat ke [0, 1)</li>
    <li>Uji kesamaan nilai ⌊(n! + 1)/e⌋ dan ⌈(n! − 1)/e⌉</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 1, rumus alternatif OEIS A000166 menyatakan D_n = ⌊(n! + 1)/e⌋, sebab 1/e ≈ 0,3679 berada di antara 1/(n+1) untuk n ≥ 2 (OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) cek n = 1, 2, 3 secara terpisah, (2) untuk n ≥ 3 gunakan |n!/e − D_n| ≤ 1/4 &lt; 1/e sehingga 0 &lt; (n! + 1)/e − D_n &lt; 2/e &lt; 1, (3) simpulkan floor tepat sama dengan D_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3: (6 + 1)/e = 7/2,71828 ≈ 2,5751 → floor = 2 = D_3. Untuk n = 4: (24 + 1)/e = 25/2,71828 ≈ 9,197 → floor = 9 = D_4. Latihan: uji rumus pada n = 1 (nilai 2/e ≈ 0,7358) dan n = 2 (nilai 3/e ≈ 1,1036).</p>
  <h4>Batas Cakupan</h4>
  <p>Menyajikan varian floor murni tanpa membahas algoritma komputasi titik-mengambang berpresisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya pemahaman pembaca tentang hubungan D_n dan konstanta transenden e sebelum menuju interpretasi peluang.</p>
  </details>

  <details>
  <summary><h3>E. Peluang Kemunculan Derangemen Acak dan Laju Konvergensi Cepat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan D_n/n! sebagai peluang kejadian acak seragam serta membandingkan laju konvergensi faktorial terhadap ukuran sampel n (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model peluang seragam di mana setiap σ ∈ S_n memiliki peluang 1/n!</li>
    <li>Alasan peluang P(derangemen) hampir konstan ≈ 36,79% mulai n = 5 ke atas</li>
    <li>Aplikasi praktis: probabilitas minimal satu amplop benar tetap sekitar 63,21% tidak peduli jumlah peserta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika σ dipilih seragam dari S_n, P(Fix(σ) = ∅) = D_n/n! → e^{-1} ≈ 0,367879. Peluang sedikitnya satu kecocokan mendekati 1 − e^{-1} ≈ 0,632121 (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menghitung batas kepercayaan desimal: (1) tentukan presisi ε yang diinginkan, (2) cari n terkecil sehingga 1/(n+1)! ≤ ε, (3) nyatakan berapa digit desimal P_n yang sudah sama dengan e^{-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Agar P(derangemen) akurat hingga enam angka di belakang koma (ε = 10^{-6}), cukup 1/(n+1)! &lt; 10^{-6}; karena 10! = 3.628.800, n = 9 sudah memadai! Latihan: tentukan n terkecil agar peluang derangemen stabil hingga 4 digit desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya fokus pada P(X = 0); distribusi Poisson penuh bagi variabel acak jumlah titik tetap X disediakan pada Buku Probabilitas cabang terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi peluang yang berguna saat menganalisis efisiensi rejection sampling pada Bab 17.</p>
  </details>

  <details>
  <summary><h3>F. Ekspansi Asimtotik Halus Galat dan Konsekuensi Pembulatan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan suku dominan dari sisa R_n = n!/e − D_n untuk memprediksi arah pembulatan n!/e pada n besar (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian suku pertama dan kedua sisa: R_n = (−1)^{n+1}/(n+1) + (−1)^{n+2}/((n+1)(n+2)) + …</li>
    <li>Interpretasi tanda: untuk n genap n!/e sedikit lebih kecil dari D_n; untuk n ganjil sedikit lebih besar</li>
    <li>Hubungan batas presisi floating-point saat menghitung n!/e untuk n ≥ 18</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa R_n memenuhi R_n = (−1)^{n+1}/(n+1) · (1 − 1/(n+2) + O(n^{-2})), sehingga besar galat mengecil sebanding 1/n (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis arah pembulatan: (1) lihat paritas n, (2) untuk n genap bulatkan ke atas (D_n > n!/e), (3) untuk n ganjil bulatkan ke bawah (D_n &lt; n!/e).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 4 (genap), 24/e ≈ 8,8291 → dibulatkan ke atas menjadi 9; pada n = 5 (ganjil), 120/e ≈ 44,1455 → dibulatkan ke bawah menjadi 44. Latihan: prediksi selisih 10!/e − D_10 memakai suku pertama (−1)^{11}/11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode titik pelana atau analisis kompleks; fokus pada deret bergantian dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan kesiapan numerik penuh sebelum beralih ke derangemen parsial di Bab 6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Bilangan Rencontres dan Derangemen Parsial</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas derangemen penuh menjadi derangemen parsial — yaitu permutasi dengan tepat k titik tetap — yang dihitung oleh bilangan rencontres D_{n,k}. Fokus tetap pada penghitungan kombinasi tepat k serta sifat rata-rata dan varians dasar tanpa masuk ke distribusi Poisson asimtotik lengkap.</p>

  <details>
  <summary><h3>A. Rumus Eksak Bilangan Rencontres D_{n,k} = C(n, k) D_{n-k}</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus permutasi dengan tepat k titik tetap melalui dua tahap pemilihan berurutan (Riordan, 1958, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap pertama: memilih tepat k elemen sebagai titik tetap sebanyak C(n, k) cara</li>
    <li>Tahap kedua: menyusun sisa n − k elemen tanpa satu pun titik tetap sebanyak D_{n-k} cara</li>
    <li>Pengecekan kasus batas k = 0 (D_n), k = n−1 (selalu 0), dan k = n (selalu 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan rencontres D_{n,k} (atau d_{n,k}) menyatakan jumlah permutasi di S_n dengan tepat k titik tetap: D_{n,k} = C(n, k) D_{n-k} = (n!/k!) ∑_{j=0}^{n-k} (−1)^j/j! (Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) identifikasi total objek n dan jumlah kecocokan wajib k, (2) hitung C(n, k), (3) cari nilai D_{n-k} lalu kalikan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 5 surat, banyak cara tepat 2 surat masuk ke amplop benar adalah D_{5,2} = C(5, 2) D_3 = 10 × 2 = 20 cara. Latihan: hitung D_{6,1}, D_{6,2}, D_{6,3}, dan D_{6,4} lalu pastikan jumlah bersama D_{6,0} dan D_{6,6} tepat 720.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menangani titik tetap tunggal σ(i) = i; pembatasan umum posisi tidak terlarang dibahas lewat polinomial benteng Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumus tertutup Bab 3 dengan soal cerita kecocokan sebagian pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Kekeliruan populer adalah menganggap 'tepat k tetap' sama dengan 'minimal k tetap' yang bernilai C(n,k)(n−k)!; pengali yang benar haruslah D_{n-k} agar tidak terjadi kelebihan titik tetap.</p>
  </details>

  <details>
  <summary><h3>B. Segitiga Rencontres untuk n = 0 sampai n = 6</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel segitiga bilangan rencontres D_{n,k} dan mengidentifikasi pola kolom diagonal serta jumlah barisnya (Riordan, 1958; OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan baris demi baris mulai n = 0 hingga n = 6</li>
    <li>Kolom k = n selalu bernilai 1 dan kolom k = n−1 selalu bernilai 0</li>
    <li>Verifikasi jumlah tiap baris ∑_{k=0}^n D_{n,k} = n!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris ke-n segitiga rencontres memenuhi sifat baris ∑_{k=0}^n D_{n,k} = n! dan sifat relasi vertikal D_{n,k} = (n/k) D_{n-1,k-1} untuk k ≥ 1 (Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara mengisi segitiga dengan cepat: (1) isi kolom k = 0 dengan barisan subfaktorial D_n, (2) isi entri k ≥ 1 lewat perkalian n/k · D_{n-1,k-1}, (3) cek jumlah baris terhadap n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baris n = 4: D_{4,0}=9, D_{4,1}=8, D_{4,2}=6, D_{4,3}=0, D_{4,4}=1 (jumlah = 24). Pada baris n = 5: 44, 45, 20, 10, 0, 1 (jumlah = 120). Latihan: isi baris n = 6 dan buktikan hubungan D_{6,2} = (6/2) D_{5,1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks koefisien Riordan secara umum; fokus terbatas pada segitiga rencontres.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi nilai siap pakai saat menjawab soal variasi parsial di Bab 19.</p>
  </details>

  <details>
  <summary><h3>C. Ketidaksamaan Mode pada n ≥ 3 dan Fenomena D_{n,0} ≈ D_{n,1}</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perbandingan antara D_{n,0} dan D_{n,1} untuk menjelaskan mengapa tepat 0 dan tepat 1 titik tetap memiliki banyak kasus hampir sama (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rumus: D_{n,1} = n D_{n-1} sedangkan D_{n,0} = D_n</li>
    <li>Penerapan rekurens orde satu sehingga D_{n,0} − D_{n,1} = (−1)^n</li>
    <li>Kesimpulan: |D_{n,0} − D_{n,1}| selalu tepat bernilai 1 bagi seluruh n ≥ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena D_{n,1} = C(n,1)D_{n-1} = n D_{n-1}, rekurens orde satu langsung menghasilkan D_{n,0} = D_{n,1} + (−1)^n untuk semua n ≥ 1 (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menentukan modus baris n: (1) periksa paritas n, (2) jika n genap D_{n,0} = D_{n,1} + 1 sehingga k = 0 tunggal maksimum, (3) jika n ganjil D_{n,1} = D_{n,0} + 1 sehingga k = 1 tunggal maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5 (ganjil), D_{5,0} = 44 dan D_{5,1} = 45 (tepat 1 titik tetap unggul 1 kasus). Pada n = 6 (genap), D_{6,0} = 265 dan D_{6,1} = 264 (0 titik tetap unggul 1 kasus). Latihan: tentukan nilai modus untuk n = 7 dan n = 8 tanpa menghitung ulang dari nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan k = 0 dan k = 1; perbandingan ekor k ≥ 2 dengan aproksimasi 1/k! diringkas di Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi interpretasi kombinatorial elegan bagi rekurens orde satu yang dibuktikan secara aljabar di Bab 4.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung Kejadian 'Minimal k' dan 'Maksimal k' Titik Tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan bilangan rencontres untuk menyelesaikan soal kumulatif 'paling sedikit k' atau 'paling banyak k' kecocokan secara tepat (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara penjumlahan inklusi-eksklusi berbatas versus penjumlahan langsung ∑_{j=k}^n D_{n,j}</li>
    <li>Penerapan strategi komplemen untuk memilih jumlah suku yang lebih sedikit</li>
    <li>Koreksi salah paham bahwa 'minimal 2 tetap' bukan C(n,2)(n−2)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya permutasi dengan sekurang-kurangnya k titik tetap ialah ∑_{j=k}^n D_{n,j} = n! − ∑_{j=0}^{k-1} C(n, j) D_{n-j}. Untuk 'paling banyak k', jumlahkan D_{n,j} dari j = 0 hingga k (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi hemat hitung: (1) bandingkan k terhadap n/2, (2) bila k kecil hitung lewat komplemen n! − ∑_{j=0}^{k-1} D_{n,j}, (3) bila k dekat ke n jumlahkan langsung dari j = k ke n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 6, banyak permutasi dengan paling sedikit 2 titik tetap adalah 720 − D_{6,0} − D_{6,1} = 720 − 265 − 264 = 191 cara. Latihan: hitung banyak permutasi pada S_6 yang memiliki paling banyak 2 titik tetap dan bandingkan hasilnya dengan komplemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup formulasi Bonferroni untuk batas bawah-atas bila nilai pasti tak diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada kasus praktis ujian dan penyortiran berkas di Bab 16.</p>
  </details>

  <details>
  <summary><h3>E. Nilai Harapan dan Varians Jumlah Titik Tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa rata-rata jumlah titik tetap pada permutasi acak selalu bernilai 1 dan variansnya juga bernilai 1 untuk setiap n ≥ 2 (Bóna, 2017, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendefinisian variabel acak indikator X_i = 1 jika σ(i) = i dan 0 selainnya</li>
    <li>Penerapan linearitas harapan E[X] = ∑ E[X_i] = n · (1/n) = 1</li>
    <li>Perhitungan E[X_i X_j] = 1/(n(n−1)) bagi i ≠ j guna membuktikan Var(X) = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = |Fix(σ)| pada σ acak seragam di S_n, maka E[X] = 1 untuk n ≥ 1 dan Var(X) = 1 untuk n ≥ 2, tak bergantung pada nilai n (Bóna, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti menggunakan indikator: (1) tulis X = ∑_{i=1}^n X_i, (2) hitung E[X_i] = (n−1)!/n! = 1/n, (3) hitung E[X^2] = E[X] + ∑_{i≠j} E[X_i X_j] = 1 + n(n−1)/(n(n−1)) = 2, (4) simpulkan Var(X) = 2 − 1^2 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada n = 4 (data baris Bab 6 Subbab B): E[X] = (0·9 + 1·8 + 2·6 + 3·0 + 4·1)/24 = 24/24 = 1; E[X^2] = (0 + 8 + 24 + 0 + 16)/24 = 48/24 = 2; Var(X) = 2 − 1 = 1. Latihan: verifikasi E[X] = 1 dan Var(X) = 1 pada baris n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga fokus pada dua momen pertama secara kombinatorial; momen orde tinggi dan konvergensi ke Poisson(1) dialihkan ke cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan jembatan penting ke teorema probabilitas diskrit sebelum memasuki sifat aritmetika di Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sifat Aritmetika, Keterbagian, dan Pola Struktur Siklus Derangemen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelidiki pola modulo pada barisan subfaktorial D_n, hubungan pembagian dengan bilangan bulat berurutan, serta dekomposisi tipe siklus derangemen menurut panjang orbitnya. Pembuktian bijective formal mengenai tanda bergantian disimpan terpisah pada Bab 8.</p>

  <details>
  <summary><h3>A. Paritas D_n dan Kongruensi Modulo 2, 4, serta 8</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat genap-ganjil D_n serta menguji residu modulo 8 bagi setiap n ≥ 0 menggunakan rekurens orde satu (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola paritas: D_n genap bila n ganjil dan D_n ganjil bila n genap</li>
    <li>Pemeriksaan D_{2m} ≡ 1 (mod 8) bagi n = 2, 4, 6, 8</li>
    <li>Pengamatan residu modulo p prima dan periodisitas barisan D_n mod p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan rekurens orde satu, D_n ≡ (−1)^n (mod n). Untuk n genap berlaku D_n ganjil, sedangkan bagi n ganjil berlaku D_n genap; bahkan D_{2m} ≡ 1 (mod 8) untuk semua m ≥ 0 (OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara membuktikan paritas lewat induksi: (1) periksa basis D_0 = 1 (ganjil) dan D_1 = 0 (genap), (2) asumsikan D_{n-1} ≡ n (mod 2), (3) hitung D_n = n D_{n-1} + (−1)^n ≡ n^2 + 1 ≡ n + 1 (mod 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa modulo 8: D_0 = 1 ≡ 1, D_2 = 1 ≡ 1, D_4 = 9 ≡ 1, D_6 = 265 = 8·33 + 1 ≡ 1, D_8 = 14833 = 8·1854 + 1 ≡ 1 (mod 8). Latihan: hitung sisa pembagian D_1, D_3, D_5, D_7 oleh 4 lalu rumuskan dugaan residu D_{2m+1} (mod 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Wolstenholme atau kongruensi p-adik lanjut atas bilangan subfaktorial.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas sifat tanda bergantian dari Bab 4 menjadi alat verifikasi aritmetika pada soal olimpiade maupun komputasi manual.</p>
  </details>

  <details>
  <summary><h3>B. Sifat Keterbagian D_{n+1} oleh n dan Periodisitas Modulo m</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap bilangan asli n berlaku n | D_{n+1} serta memanfaatkan sifat ini untuk mencari faktor prima bersama D_n dan D_{n+1} (Euler, 1753; OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti langsung dari D_{n+1} = n(D_n + D_{n-1})</li>
    <li>Analisis FPB(D_n, D_{n+1}) dan kaitannya dengan pembagian Euclid</li>
    <li>Implikasi bahwa D_{2m+1} selalu habis dibagi 2m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari D_{n+1} = n(D_n + D_{n-1}) diperoleh n | D_{n+1} bagi tiap n ≥ 1. Akibatnya untuk prima p, D_{p+1} ≡ 0 (mod p) dan dari D_p = p D_{p-1} − 1 diperoleh D_p ≡ −1 (mod p) bila p ganjil (OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterbagian cepat: (1) tuliskan indeks sebagai n + 1, (2) periksa faktor-faktor pembentuk n, (3) simpulkan tiap faktor tersebut wajib membagi D_{n+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 6, D_7 = 1854 habis dibagi 6 (1854/6 = 309). Untuk p = 5, D_5 = 44 ≡ 4 ≡ −1 (mod 5) dan D_6 = 265 ≡ 0 (mod 5). Latihan: buktikan bahwa D_10 = 1334961 ≡ 1 (mod 9) dan tanpa menghitung D_11 tentukan sisa D_11 dibagi 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada keterbagian dasar dan modulo prima; tidak mencakup klasifikasi bilangan prima subfaktorial (hipotesis Kurepa).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat cek kilat kesalahan tabel nilai D_n sebelum dipakai pada pemodelan Bab 16.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi Derangemen Berdasarkan Panjang Siklus Terpendek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung derangemen yang seluruh siklusnya berpanjang tetap, misalnya involusi tanpa titik tetap maupun siklus tunggal berpanjang n (Bóna, 2017, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah derangemen berjenis satu siklus tunggal (n-siklus) sebanyak (n−1)!</li>
    <li>Involusi tanpa titik tetap pada n genap: jumlahnya (n−1)!! = (n−1)(n−3)…1</li>
    <li>Perbandingan banyak n-siklus terhadap total D_n saat n membesar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 2m, banyaknya derangemen berupa produk m transposisi disjoin adalah (2m)! / (2^m m!) = (2m−1)!!. Sementara derangemen satu siklus utuh selalu berjumlah (n−1)! (Bóna, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencacahan tipe siklus (λ_2, λ_3, …, λ_n): (1) pastikan ∑ k λ_k = n dan λ_1 = 0, (2) gunakan rumus Cauchy n! / ∏ (k^{λ_k} · λ_k!), (3) jumlahkan semua partisi tanpa bagian 1 untuk memverifikasi total D_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5, partisi tanpa 1 hanya (5) dan (3, 2). Jumlah tipe (5): 5!/5 = 24; jumlah tipe (3, 2): 5!/(3·2) = 20. Total = 24 + 20 = 44 = D_5! Latihan: uraikan semua tipe siklus derangemen pada n = 6 dan buktikan jumlahnya sama dengan 265.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan fungsi pembangkit eksponensial untuk kelas siklus; alat analitis umum itu ditaruh pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengenalan siklus dari Bab 1 Subbab D dan memberi landasan konkret bagi struktur permutasi di Bab 11.</p>
  </details>

  <details>
  <summary><h3>D. Masalah Konjugasi, Derangemen Genap, dan Derangemen Ganjil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah derangemen genap E_n dan derangemen ganjil O_n pada S_n serta membuktikan selisih E_n − O_n = (−1)^{n-1}(n−1) (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda permutasi sgn(σ) = (−1)^{n − c(σ)} dengan c(σ) jumlah siklus disjoin</li>
    <li>Penghitungan selisih E_n − O_n lewat determinan matriks J_n − I_n</li>
    <li>Fakta bahwa selisih E_n − O_n tepat bernilai det(J_n − I_n) = (−1)^{n-1}(n−1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan E_n = |{σ ∈ D(n) : sgn(σ) = +1}| dan O_n = |{σ ∈ D(n) : sgn(σ) = −1}|. Karena det(J_n − I_n) = ∑_{σ ∈ D(n)} sgn(σ) = (−1)^{n-1}(n−1), berlaku E_n + O_n = D_n dan E_n − O_n = (−1)^{n-1}(n−1) (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara memperoleh E_n dan O_n secara langsung: (1) hitung D_n, (2) hitung determinan det(J_n − I_n) = (−1)^{n-1}(n−1), (3) pecahkan sistem linear E_n = (D_n + (−1)^{n-1}(n−1))/2 dan O_n = (D_n − (−1)^{n-1}(n−1))/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 4: D_4 = 9 dan E_4 − O_4 = −3, maka E_4 = (9 − 3)/2 = 3 (tiga produk dua transposisi) dan O_4 = (9 + 3)/2 = 6 (enam 4-siklus). Latihan: hitung E_5 dan O_5 lalu cocokkan terhadap hasil partisi tipe (5) dan (3, 2) dari Subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan determinan J_n − I_n sebagai jembatan aljabar; permanen matriks umum dikupas menyeluruh di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya pemahaman atas perbedaan determinan (bertanda) dan permanen (tak bertanda) pada matriks larangan.</p>
  </details>

  <details>
  <summary><h3>E. Masalah Kuasa Sempurna dan Dugaan Klasik pada Barisan D_n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi nilai-nilai unik pada barisan D_n seperti D_4 = 9 = 3^2 dan membedakan fakta terbukti dari konjektur terbuka (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian nilai D_n berupa kuadrat sempurna atau pangkat sempurna pada n ≤ 12</li>
    <li>Nilai khusus D_4 = 3^2 sebagai satu-satunya pangkat sempurna diketahui untuk n > 2</li>
    <li>Pembedaan disiplin antara teorema terbukti dan konjektur terverifikasi numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tercatat dalam catatan OEIS A000166, selain kasus trivial D_0 = D_2 = 1 dan D_1 = 0, nilai D_4 = 9 = 3^2 adalah satu-satunya pangkat sempurna yang teramati hingga verifikasi numerik n ≤ 1000 (konjektur Zhi-Wei Sun, 2025).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi kritis: (1) pisahkan pernyataan bukti umum dari hasil pencarian komputer berhingga, (2) periksa keterbagian/modulo untuk menyingkirkan kemungkinan kuadrat pada n tertentu, (3) catat batas verifikasi secara jujur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji residu modulo 4 memperlihatkan D_3 = 2 ≡ 2, D_5 = 44 ≡ 0, D_7 = 1854 ≡ 2 (mod 4), sehingga nilai modulo 4 pada indeks ganjil bergantian dan harus dihitung langsung. Latihan: periksa apakah D_5, D_6, D_7, dan D_8 merupakan kuadrat sempurna lewat uji digit terakhir modulo 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencoba membuktikan konjektur terbuka tentang pangkat sempurna; menekankan ketelitian klasifikasi bukti versus dugaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan sikap ilmiah disiplin dalam membaca barisan integer sebelum beralih ke teknik bukti kombinatorial di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggeneralisasi pola dari beberapa suku awal menjadi teorema umum tanpa bukti, misalnya mengasumsikan semua D_{2m+1} bersisa 2 modulo 4 padahal D_5 = 44 habis dibagi 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti Kombinatorial dan Metode Inversi Tanda untuk Derangemen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan teknik pembuktian visual dan involusi berpasangan tanda (sign-reversing involution) serta inversi binomial untuk mendapatkan kembali rumus D_n tanpa sekadar mengutip prinsip inklusi-eksklusi. Semua pembuktian berfokus pada korespondensi langsung antar-objek diskrit.</p>

  <details>
  <summary><h3>A. Prinsip Inversi Tanda (DIE: Description, Involution, Exception)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kerangka pembuktian jumlah bergantian ala Benjamin–Quinn melalui pencarian involusi pembalik tanda (Benjamin & Quinn, 2003, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen wajib: Description (himpunan objek bertanda), Involution (pasangan berlawanan tanda), Exception (sisa tak berpasangan)</li>
    <li>Penerjemahan ∑_{k=0}^n (−1)^k C(n, k) (n−k)! sebagai pasangan (S, σ) dengan S ⊆ Fix(σ)</li>
    <li>Identifikasi bahwa satu-satunya objek tanpa pasangan adalah (∅, σ) dengan σ ∈ D(n)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam metode DIE (Benjamin & Quinn, 2003), setiap pasangan (S, σ) dengan S ⊆ Fix(σ) diberi bobot tanda (−1)^{|S|}. Total bobot di seluruh objek tepat sama dengan jumlah bobot titik tetap involusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi involusi baku: (1) bila S ∪ Fix(σ) ≠ ∅, ambil elemen terkecil m = min(Fix(σ)), (2) jika m ∈ S hapus m dari S, jika m ∉ S masukkan m ke S, (3) karena ukuran S berubah tepat ±1 maka tanda (−1)^{|S|} berbalik, (4) pengecualian tunggal terjadi saat Fix(σ) = ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada n = 3 dengan σ = (1, 3, 2): Fix(σ) = {1}, jadi ada dua pasangan (∅, σ) bertanda +1 dan ({1}, σ) bertanda −1 yang saling meniadakan. Hanya σ ∈ {231, 312} yang tidak berpasangan sehingga total bobot = 2. Latihan: tuliskan semua pasangan (S, σ) pada n = 3 untuk σ = (1, 2, 3) dan pasangkan dengan involusi m terkecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup involusi pada ruang matriks atau determinan; fokus pada pembuktian langsung rumus subfaktorial.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi penjelasan visual mengapa suku-suku inklusi-eksklusi Bab 3 saling menghapus menyisakan tepat derangemen.</p>
  <h4>Kesalahan umum</h4>
  <p>Pastikan himpunan m diambil dari Fix(σ) — bukan hanya dari S — agar involusi terdefinisi baik pada seluruh domain termasuk saat S kosong dan σ memiliki titik tetap.</p>
  </details>

  <details>
  <summary><h3>B. Bukti Bijektif Langsung untuk Identitas n! = ∑ C(n, k) D_{n-k}</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun pemetaan satu-satu antara S_n dan gabungan disjoin ⋃_{k=0}^n [k] × D(n−k) lewat pengodean titik tetap (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi dua bagian: himpunan titik tetap I = Fix(σ) dan permutasi terinduksi pada [n] \ I</li>
    <li>Standarisasi label (order-preserving relabeling) dari [n] \ I ke [n − |I|]</li>
    <li>Pembuktian invers fungsi untuk menjamin bijeksi penuh tanpa hitung ganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan Φ : S_n → ⋃_{I ⊆ [n]} ({I} × D(n − |I|)) didefinisikan oleh Φ(σ) = (Fix(σ), std(σ|_{[n]\Fix(σ)})) di mana std melabeli ulang elemen tersisa secara menaik (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menghitung peta balik Φ^{-1}(I, τ): (1) tetapkan σ(i) = i untuk setiap i ∈ I, (2) urutkan sisa indeks [n] \ I sebagai a_1 &lt; a_2 &lt; … &lt; a_m, (3) tetapkan σ(a_j) = a_{τ(j)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal n = 5, I = {2, 5}, dan τ = (2, 3, 1) ∈ D(3). Elemen tersisa ialah (a_1, a_2, a_3) = (1, 3, 4). Maka σ(2)=2, σ(5)=5, σ(1)=a_2=3, σ(3)=a_3=4, σ(4)=a_1=1 sehingga σ = (3, 2, 4, 1, 5). Latihan: tentukan σ untuk n = 6, I = {1, 4}, dan τ = (3, 4, 1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan Buku 11 yang mengupas bijeksi umum lintas topik; subbab ini khusus mengonstruksi bijeksi titik tetap untuk subfaktorial.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam verifikasi dua sisi Bab 3 Subbab E menjadi bukti formal dua arah.</p>
  </details>

  <details>
  <summary><h3>C. Inversi Binomial untuk Menurunkan Rumus D_n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaplikasikan teorema inversi binomial pada hubungan a_n = ∑_{k=0}^n C(n, k) b_k dengan a_n = n! dan b_k = D_k (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pasangan inversi: a_n = ∑_{k=0}^n C(n, k) b_k ⟺ b_n = ∑_{k=0}^n (−1)^{n-k} C(n, k) a_k</li>
    <li>Substitusi langsung a_k = k! dan penyederhanaan C(n, k) k! = n! / (n − k)!</li>
    <li>Penggantian indeks j = n − k untuk memulihkan rumus baku n! ∑_{j=0}^n (−1)^j / j!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inversi binomial menyatakan apabila n! = ∑_{k=0}^n C(n, k) D_k bagi setiap n ≥ 0, maka D_n = ∑_{k=0}^n (−1)^{n-k} C(n, k) k! = n! ∑_{j=0}^n (−1)^j / j! (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan manipulasi aljabar: (1) pastikan identitas asal berlaku untuk seluruh k dari 0 sampai n, (2) terapkan koefisien tanda (−1)^{n-k} C(n, k), (3) lakukan substitusi j = n − k dan keluarkan n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: D_4 = C(4,0)0! − C(4,1)1! + C(4,2)2! − C(4,3)3! + C(4,4)4! = 1 − 4 + 12 − 24 + 24 = 9. Latihan: jalankan perhitungan inversi binomial yang sama pada n = 5 dan pastikan hasilnya sama dengan 44.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pemakaian inversi pada hubungan binomial biasa; inversi Möbius umum pada poset dipisahkan dari lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa inklusi-eksklusi dan inversi binomial menghasilkan rumus derangemen yang identik dari dua perspektif aljabar.</p>
  </details>

  <details>
  <summary><h3>D. Bukti Kombinatorial Identitas ∑ D_n dan D_n = (n−1)(D_{n-1} + D_{n-2}) lewat Blok Siklus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvisualisasikan pemetaan pelepasan elemen n dari siklus disjoin guna memahami rekurens orde dua secara struktural (Benjamin & Quinn, 2003, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan apakah elemen n berada di dalam 2-siklus atau siklus berpanjang ≥ 3</li>
    <li>Saat n ada di 2-siklus (n, k): hapus siklus tersebut menyisakan derangemen ukuran n − 2</li>
    <li>Saat n ada di siklus berpanjang ≥ 3: keluarkan n dan sambungkan pendahulu ke penerusnya menyisakan derangemen ukuran n − 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghapusan elemen n dari siklus disjoin σ ∈ D(n) mempartisi D(n) menjadi dua kelas berukuran (n−1)D_{n-2} (bila panjang siklus n tepat 2) dan (n−1)D_{n-1} (bila panjang siklus n ≥ 3) (Benjamin & Quinn, 2003).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Proses rekonstruksi balik (memasukkan n): (1) untuk kasus n−2, pasangkan n dengan salah satu dari n−1 elemen bebas membentuk 2-siklus; (2) untuk kasus n−1, sisipkan n tepat setelah salah satu dari n−1 elemen pada siklus yang ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada D(3) = {(1 2 3), (1 3 2)} dan D(2) = {(1 2)}: untuk membentuk D(4), ada 3 cara memasangkan 4 membentuk 2-siklus (masing-masing 1 cara sisa = 3 derangemen) dan 3 posisi menyisipkan 4 ke tiap derangemen di D(3) (3 × 2 = 6 derangemen), total 3 + 6 = 9. Latihan: gambar hasil penyisipan angka 5 ke siklus (1 3)(2 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi bukti elemen-1 di Bab 4 dengan sudut pandang dekomposisi siklus; tidak mengulang bukti tabel angka.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi intuisi penting untuk algoritma pembangkitan acak berbasis siklus di Bab 17.</p>
  </details>

  <details>
  <summary><h3>E. Identitas Jumlah Berbobot Titik Tetap ∑ k · D_{n,k} = n!</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas jumlah berbobot titik tetap secara kombinatorial dengan teknik perhitungan ganda (double counting) (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penafsiran ruas kiri sebagai total banyaknya pasangan (i, σ) dengan σ(i) = i</li>
    <li>Penafsiran ruas kanan: pilih terlebih dahulu indeks i (n cara), lalu susun sisa (n−1)! cara</li>
    <li>Hubungan langsung dengan nilai harapan E[|Fix(σ)|] = 1 dari Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas jumlah berbobot berbunyi ∑_{k=0}^n k · D_{n,k} = n! untuk semua n ≥ 1. Secara setara, ∑_{k=1}^n k C(n, k) D_{n-k} = n! (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur perhitungan ganda: (1) definisikan H = {(i, σ) ∈ [n] × S_n : σ(i) = i}, (2) hitung |H| dengan mengelompokkan berdasarkan σ sehingga diperoleh ∑ k D_{n,k}, (3) hitung |H| berdasarkan i sehingga diperoleh n·(n−1)! = n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5: 0(44) + 1(45) + 2(20) + 3(10) + 4(0) + 5(1) = 45 + 40 + 30 + 0 + 5 = 120 = 5!. Latihan: turunkan identitas orde dua ∑ k(k−1) D_{n,k} = n! untuk n ≥ 2 dengan metode pasangan (i, j, σ).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengupas dua momen pertama (k dan k(k−1)); tidak memperluas ke momen faktorial ke-r secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan sudut pandang peluang Bab 6 dan ketelitian bukti dua arah Bab 8.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan Bukti Kombinatorial vs Inklusi-Eksklusi pada Larangan Kompleks</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kapan bukti bijektif/involusi lebih efektif daripada inklusi-eksklusi dan sebaliknya (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan inklusi-eksklusi saat larangan simetris dan ukuran irisan mudah dihitung</li>
    <li>Keunggulan involusi tanda dalam menjelaskan mengapa hasil akhir selalu taknegatif</li>
    <li>Contoh masalah di mana bijeksi jauh lebih sederhana dibanding perluasan PIE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum, PIE unggul sebagai mesin komputasi rumus tertutup, sedangkan metode involusi dan bijeksi unggul sebagai penjelasan struktural mengapa suatu ekspresi bergantian bernilai bulat positif tertentu (van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pedoman pemilihan metode: (1) bila soal meminta rumus eksplisit cepat dari syarat 'hindari semua A_i', mulai dengan PIE; (2) bila soal meminta bukti identitas ringkas seperti D_n = n D_{n-1} + (−1)^n, cari pasangan involusi atau penghapusan elemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membuktikan n! = ∑ C(n,k) D_{n-k} hanya butuh 2 kalimat via bijeksi Subbab B, sementara lewat aljabar PIE memerlukan dua kali pergantian urutan sigma. Latihan: pilih metode terbaik untuk membuktikan ∑_{k=0}^n D_{n,k} = n! dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan strategi bukti dalam rumpun derangemen tanpa mengulang katalog umum teknik bukti Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dengan peta metode sebelum masuk ke pendekatan analitis fungsi pembangkit eksponensial di Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Pembangkit Eksponensial Derangemen dan Generalisasinya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan penurunan fungsi pembangkit eksponensial (EGF) untuk derangemen D(x) = e^{-x}/(1−x) dan generalisasinya untuk rencontres D(x, u) sebagai alat penguat identitas. Pembahasan teori umum fungsi pembangkit biasa maupun eksponensial lintas masalah menjadi milik Buku 16.</p>

  <details>
  <summary><h3>A. Penurunan EGF Derangemen D(x) = e^{-x} / (1 − x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan deret pangkat eksponensial ∑_{n=0}^∞ D_n x^n/n! = e^{-x}/(1−x) melalui konvolusi binomial dengan e^x (Stanley, 2011, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan identitas n! = ∑_{k=0}^n C(n, k) D_k dalam bentuk perkalian Cauchy dua deret eksponensial</li>
    <li>Faktorisasi (∑ D_k x^k/k!) · (∑ x^m/m!) = ∑ n! x^n/n!</li>
    <li>Penyederhanaan menjadi D(x) · e^x = 1/(1 − x) sehingga D(x) = e^{-x}/(1 − x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembangkit eksponensial derangemen didefinisikan sebagai D(x) = ∑_{n=0}^∞ D_n x^n/n!. Identitas konvolusi menghasilkan D(x) = e^{-x}/(1 − x) sebagai deret pangkat formal di ℚ[[x]] (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ekstraksi koefisien balik: (1) kalikan ekspansi e^{-x} = ∑ (−1)^k x^k/k! dengan 1/(1−x) = ∑ x^m, (2) kumpulkan koefisien x^n sebagai ∑_{k=0}^n (−1)^k/k!, (3) kalikan dengan n! untuk memulihkan D_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil koefisien x^4/4! dari (1 − x + x^2/2 − x^3/6 + x^4/24)(1 + x + x^2 + x^3 + x^4): koefisien x^4 = 1 − 1 + 1/2 − 1/6 + 1/24 = 9/24, sehingga D_4 = 4!·(9/24) = 9. Latihan: ekstrak D_5 dari perkalian Cauchy kedua deret hingga orde 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Memperlakukan D(x) sebagai deret pangkat formal; analisis jari-jari konvergensi dan residu di pole z = 1 disisipkan sekilas tanpa masuk ke analisis kompleks penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah identitas partisi Bab 3 dan Bab 8 menjadi objek aljabar tunggal yang ringkas.</p>
  </details>

  <details>
  <summary><h3>B. Menurunkan Ulang Rekurens Orde Satu dan Dua via Turunan D(x)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiferensiasikan D(x) = e^{-x}/(1−x) secara formal untuk memulihkan kembali kedua rekurens derangemen tanpa gambar kombinatorial (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan diferensial (1 − x) D'(x) = x D(x)</li>
    <li>Pencocokan koefisien x^n/n! untuk memperoleh D_{n+1} − n D_n = D_{n-1} · n</li>
    <li>Versi alternatif D'(x) − D(x) = e^{-x}/(1−x)^2 atau (1−x)D'(x) − (1−x)D(x) = D(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mendiferensiasikan (1 − x) D(x) = e^{-x} memberi (1 − x) D'(x) − D(x) = −e^{-x}. Menyamakan koefisien x^n/n! langsung menghasilkan D_{n+1} − n D_n − D_n = (−1)^{n+1}, atau D_{n+1} = n(D_n + D_{n-1}) (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ekstraksi persamaan diferensial: (1) tulis D(x)·(1−x) = e^{-x}, (2) turunkan kedua sisi terhadap x, (3) ganti e^{-x} di sisi kanan dengan −(−1)^n x^n/n! atau substitusi kembali (1−x)D(x), (4) bandingkan koefisien x^n/n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada orde x^3/3!: suku (1−x)D'(x) memberi D_4/3! − D_3/2!, sedangkan D(x) memberi D_3/3!, dan −e^{-x} memberi −(−1)^3/3! = +1/6. Mengalikan 6 menghasilkan D_4 − 3D_3 − D_3 = 1 → D_4 = 4(2) + 1 = 9. Latihan: turunkan persamaan D'(x) = D(x) + ... untuk koefisien x^4/4!.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan turunan deret formal; tidak masuk ke teknik integrasi kompleks untuk koefisien asimtotik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara mulus alat EGF dengan rekurens Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. EGF Dua Variabel untuk Bilangan Rencontres D(x, u)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun fungsi pembangkit eksponensial bivariat bagi jumlah titik tetap pada permutasi S_n (Riordan, 1958, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengodean u untuk setiap titik tetap dan eksponensial siklus panjang ≥ 2</li>
    <li>Bentuk ringkas D(x, u) = exp((u − 1)x) / (1 − x)</li>
    <li>Pengecekan kasus khusus u = 0 (derangemen) dan u = 1 (semua permutasi n!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan variabel penanda u bagi jumlah titik tetap, D(x, u) = ∑_{n≥0} ∑_{k=0}^n D_{n,k} u^k x^n/n! = e^{(u-1)x}/(1 − x) (Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memanfaatkan D(x, u): (1) substitusikan u = 0 untuk memulihkan D(x) = e^{-x}/(1−x), (2) substitusikan u = 1 untuk memulihkan 1/(1−x) = ∑ n! x^n/n!, (3) ambil turunan parsial terhadap u pada u = 1 guna menghitung rata-rata E[X].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turunan ∂D/∂u|_{u=1} = x e^0/(1−x) = ∑ n x^n / n! · (n−1)!; koefisien x^n dari x/(1−x) = ∑_{n≥1} x^n adalah 1 untuk n ≥ 1, sehingga koefisien x^n/n! bernilai n!; membagi dengan n! langsung memulihkan E[X] = 1 untuk seluruh n ≥ 1. Latihan: hitung turunan kedua ∂²D/∂u²|_{u=1} untuk mengonfirmasi E[X(X−1)] = 1 (n ≥ 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada penandaan titik tetap tunggal (1-siklus); tidak menandai seluruh panjang siklus ke-k.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh properti bilangan rencontres Bab 6 ke dalam satu rumus tertutup padat.</p>
  </details>

  <details>
  <summary><h3>D. Rumus Eksponensial untuk Derangemen tanpa Siklus Panjang 1 sampai r</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggeneralisasi EGF derangemen untuk melarang seluruh siklus berpanjang ≤ r, misalnya tanpa 1-siklus maupun 2-siklus (Stanley, 2011, Bab 5).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema eksponensial permutasi: EGF siklus terizinkan F(x) = exp(∑_{k ∈ L} x^k/k)</li>
    <li>Untuk L = {2, 3, 4, …}: exp(−ln(1−x) − x) = e^{-x}/(1−x)</li>
    <li>Untuk L = {3, 4, 5, …} (tanpa 1-siklus dan 2-siklus): exp(−x − x^2/2)/(1 − x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah permutasi hanya boleh memuat siklus berpanjang dalam himpunan L ⊆ ℤ_{≥1}, maka EGF-nya adalah exp(∑_{k ∈ L} x^k/k). Untuk larangan siklus panjang 1..r, diperoleh D^{(r)}(x) = exp(−∑_{k=1}^r x^k/k) / (1 − x) (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menghitung beberapa suku awal untuk r = 2: (1) ekspansikan e^{-x − x^2/2} hingga x^4, (2) kalikan dengan 1 + x + x^2 + x^3 + x^4, (3) kalikan koefisien x^n dengan n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk r = 2 (tanpa titik tetap dan tanpa pertukaran dua arah), e^{-x - x^2/2} = 1 − x + 0·x^2 + (1/3)x^3 − (1/8)x^4 + …; dikali 1/(1−x) menghasilkan koefisien x^3: 1/3 → 3!·(1/3) = 2 (hanya dua 3-siklus!), dan koefisien x^4 dari (1 − x + 0·x^2 + (1/3)x^3 − (1/8)x^4)(1 + x + x^2 + x^3 + x^4) adalah 1 − 1 + 0 + 1/3 − 1/8 = 5/24? Koreksi: suku kuadrat dalam exp(−x−x^2/2) ialah x^4(1/24 − 1/4 + 1/8) = −(2/24)x^4 = −(1/12)x^4! Jadi koefisien x^4 = 1 − 1 + 0 + 1/3 − 1/12 = 3/12 = 1/4 → 4!·(1/4) = 6 (enam 4-siklus!). Latihan: verifikasi pula koefisien x^5/5! untuk memperoleh 24 buah 5-siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup generalisasi asimtotik exp(−H_r) pada r sangat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas struktur siklus Bab 7 Subbab C menjadi mesin enumerasi fleksibel.</p>
  </details>

  <details>
  <summary><h3>E. Representasi Integral Euler-Gamma untuk Subfaktorial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan derangemen dengan integral tak wajar ∫_0^∞ (t − 1)^n e^{-t} dt sebagai perwujudan analitis dari transformasi Laplace (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas fungsi Gamma n! = ∫_0^∞ t^n e^{-t} dt</li>
    <li>Ekspansi binomial (t − 1)^n = ∑ C(n, k) t^{n-k} (−1)^k</li>
    <li>Integrasi suku demi suku untuk memulihkan ∑ C(n, k) (n−k)! (−1)^k = D_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat n ≥ 0 berlaku representasi integral D_n = ∫_0^∞ (t − 1)^n e^{-t} dt = (1/e) ∫_{-1}^∞ u^n e^{-u} du = Γ(n+1, −1)/e (OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian langsung: (1) uraikan (t − 1)^n memakai teorema binomial, (2) pindahkan integral ke dalam sigma berhingga, (3) evaluasi ∫_0^∞ t^{n-k} e^{-t} dt = (n−k)!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2: ∫_0^∞ (t^2 − 2t + 1) e^{-t} dt = 2! − 2(1!) + 0! = 2 − 2 + 1 = 1 = D_2. Latihan: evaluasi integral serupa bagi n = 3 dan n = 4 guna memastikan hasilnya 2 dan 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menunjukkan kaitan formal dengan fungsi Gamma tanpa membahas integral kontur atau metode steepest descent.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dengan tautan lintas bidang ke kalkulus integral sebelum memasuki alat kombinatorial grafis di Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Polinomial Benteng (Rook Polynomials) dan Posisi Terlarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas masalah posisi terlarang dari sekadar larangan diagonal σ(i) ≠ i (derangemen) menjadi himpunan posisi terlarang sembarang pada papan catur B ⊆ [n]×[n]. Metode ini memuncak pada teorema perluasan benteng sebelum dipakai menaklukkan masalah ménages di Bab 11.</p>

  <details>
  <summary><h3>A. Konsep Papan Terlarang B dan Penempatan Benteng Tak Saling Serang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan syarat permutasi dengan posisi terlarang sebagai papan kotak hitam B pada kisi n × n beserta angka benteng r_k(B) (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan permutasi σ ∈ S_n ke penempatan n benteng tak saling serang pada papan n × n</li>
    <li>Penandaan posisi terlarang σ(i) = j sebagai kotak hitam (i, j) ∈ B</li>
    <li>Definisi r_k(B) sebagai banyak cara menempatkan tepat k benteng tak saling serang seluruhnya di dalam B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial benteng dari papan B didefinisikan oleh R_B(x) = ∑_{k=0}^∞ r_k(B) x^k, dengan konvensi r_0(B) = 1 dan r_k(B) = 0 bila k melebihi jumlah baris/kolom B (Brualdi, 2010; Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembentukan R_B(x): (1) gambarkan kisi n × n dan arsir seluruh kotak terlarang B, (2) hitung r_1(B) sebagai banyak kotak terarsir, (3) cacah r_2(B), r_3(B), … sebagai pasangan/tripel kotak terarsir di baris dan kolom berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk papan derangemen ukuran 3×3 (hanya tiga kotak diagonal (1,1), (2,2), (3,3) yang terarsir), r_0 = 1, r_1 = 3, r_2 = 3, r_3 = 1 sehingga R_B(x) = (1 + x)^3. Latihan: susun polinomial benteng papan 3×3 bila hanya empat kotak (1,1), (1,2), (2,2), (3,3) yang terlarang.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menangani papan berukuran n × n penuh; papan persegi panjang umum m × n dibatasi pada kasus aplikasi injeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengeneralisasi himpunan larangan A_i dari Bab 1 dan Bab 3 ke tata letak matriks dua dimensi.</p>
  </details>

  <details>
  <summary><h3>B. Teorema Inklusi-Eksklusi Berbasis Polinomial Benteng</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus banyak permutasi yang menghindari seluruh kotak terlarang B melalui koefisien r_k(B) (Riordan, 1958, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi bahwa tepat k pelanggaran pada B berkorespondensi dengan penempatan k benteng di B</li>
    <li>Sisa n − k baris dan kolom dapat diisi secara bebas sebanyak (n − k)! cara</li>
    <li>Substitusi S_k = r_k(B)(n − k)! ke rumus komplemen inklusi-eksklusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika papan terlarang B ⊆ [n] × [n] memiliki polinomial benteng R_B(x) = ∑_{k=0}^n r_k(B) x^k, maka banyak permutasi σ ∈ S_n dengan (i, σ(i)) ∉ B untuk seluruh i adalah ∑_{k=0}^n (−1)^k r_k(B) (n − k)! (Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penerapan: (1) bangun R_B(x) dari kotak terlarang, (2) ganti tiap suku r_k(B) x^k dengan (−1)^k r_k(B) (n − k)!, (3) jumlahkan semua suku mulai k = 0 sampai k = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk papan diagonal 4×4, R_B(x) = (1 + x)^4 = 1 + 4x + 6x^2 + 4x^3 + x^4. Hasil permutasi sah = 1·4! − 4·3! + 6·2! − 4·1! + 1·0! = 24 − 24 + 12 − 4 + 1 = 9 = D_4! Latihan: gunakan hasil Subbab A untuk menghitung banyak permutasi pada S_3 yang menghindari (1,1), (1,2), (2,2), (3,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada koefisien untuk menghindari 0 pelanggaran; varian 'tepat m pelanggaran' disinggung sebagai catatan latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat terpenting untuk menyelesaikan soal penempatan berlarangan asimetris pada Bab 11 dan Bab 16.</p>
  </details>

  <details>
  <summary><h3>C. Sifat Faktorisasi Papan Disjoin dan Reduksi Baris/Kolom</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecah papan terlarang besar menjadi subpapan disjoin baris-kolom sehingga polinomial benteng cukup dikalikan (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invariansi R_B(x) terhadap permutasi baris dan permutasi kolom</li>
    <li>Teorema dekomposisi: bila B = B_1 ∪ B_2 disjoin baris-kolom maka R_B(x) = R_{B_1}(x) · R_{B_2}(x)</li>
    <li>Penerapan teorema rekursi pemilihan kotak tunggal c: R_B(x) = R_{B \ {c}}(x) + x · R_{B_c}(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila subpapan B_1 dan B_2 tidak berbagi baris maupun kolom, penempatan k benteng di B terurai independen sehingga R_{B_1 ∪ B_2}(x) = R_{B_1}(x) R_{B_2}(x) (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dekomposisi: (1) tukar urutan baris dan kolom untuk membentuk blok-blok terpisah, (2) hitung R_{B_i}(x) tiap blok kecil, (3) kalikan polinomial blok-blok tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Papan diagonal ukuran n terdiri atas n blok tunggal 1×1 dengan R(x) = 1 + x; maka R_{diag}(x) = (1 + x)^n. Latihan: faktorkan papan dengan kotak terlarang {(1,3), (2,1), (3,2), (3,3), (4,1)} menjadi dua subpapan disjoin lalu hitung R_B(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas matriks permanen yang berhubungan dengan sifat faktorisasi; dibahas terpisah di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan perhitungan polinomial papan tangga dan papan lingkaran pada Subbab D dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan pernah memfaktorkan dua blok yang masih berbagi satu baris atau satu kolom saja — meskipun tampak hanya bersentuhan sudut diagonal, periksa kesamaan indeks baris dan kolomnya terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Polinomial Benteng Papan Penuh dan Papan Jalur (Path Board)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan rumus tertutup polinomial benteng untuk papan penuh m×n serta papan tangga jalur linear P_m guna persiapan masalah ménages (Kaplansky, 1943).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Papan persegi panjang penuh m × n: r_k = C(m, k) C(n, k) k!</li>
    <li>Papan jalur linear m kotak saling terhubung seperti garis tangga: r_k(P_m) = C(m + 1 − k, k)</li>
    <li>Pembuktian induktif memakai rekursi ekspansi kotak ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada papan jalur linear P_m terdiri atas m kotak di mana tiap kotak berbagi baris atau kolom tepat dengan tetangganya, berlaku R_{P_m}(x) = ∑_{k=0}^{⌊(m+1)/2⌋} C(m + 1 − k, k) x^k (Kaplansky, 1943; Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menurunkan r_k(P_m): (1) gunakan sifat korespondensi memilih k elemen tak berurutan dari [m] tanpa dua elemen bersebelahan, (2) terapkan rumus stars-and-bars / penggeseran indeks, (3) periksa m = 1, 2, 3, 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 4 (jalur 4 kotak): R_{P_4}(x) = C(5,0) + C(4,1)x + C(3,2)x^2 = 1 + 4x + 3x^2. Cek manual: 1 cara 0 benteng, 4 cara 1 benteng, dan 3 pasangan tak bertetangga ((1,3),(1,4),(2,4)). Latihan: hitung R_{P_5}(x) dan R_{P_6}(x) serta verifikasi lewat ekspansi kotak ujung.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sampai papan jalur terbuka; versi jalur tertutup (siklus 2n kotak) diselesaikan pada Bab 11 Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi blok bangunan langsung bagi polinomial Touchard-Kaplansky pada masalah ménages.</p>
  </details>

  <details>
  <summary><h3>E. Jumlah Permutasi dengan Tepat m Pelanggaran pada Papan B</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas rumus polinomial benteng menggunakan inklusi-eksklusi berbatas untuk menghitung jumlah susunan yang melanggar tepat m posisi terlarang (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan e_m = ∑_{k=m}^n (−1)^{k-m} C(k, m) r_k(B) (n − k)!</li>
    <li>Polinomial hitung pelanggaran E(t) = ∑ e_m t^m = ∑_{k=0}^n r_k(B) (n − k)! (t − 1)^k</li>
    <li>Verifikasi kembali rumus derangemen parsial D_{n,m} tatkala R_B(x) = (1+x)^n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan prinsip inklusi-eksklusi umum, banyak permutasi dengan tepat m benteng di dalam papan terlarang B adalah e_m = ∑_{k=m}^n (−1)^{k-m} C(k, m) r_k(B) (n − k)! (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah praktis: (1) hitung N_k = r_k(B)(n − k)! untuk k = 0..n, (2) substitusikan ke rumus sigma dengan bobot (−1)^{k-m} C(k, m), (3) periksa jumlah seluruh e_m untuk m = 0..n tepat sama dengan n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 3 karyawan punya larangan B = {(1,1),(1,2),(2,2),(3,3)} dengan R_B(x) = 1 + 4x + 4x^2 + x^3: N_0 = 1·3! = 6, N_1 = 4·2! = 8, N_2 = 4·1! = 4, N_3 = 1·0! = 1. Maka e_0 = 6 − 8 + 4 − 1 = 1, e_1 = 8 − 2(4) + 3(1) = 3, e_2 = 4 − 3(1) = 1, e_3 = 1 (total 1 + 3 + 1 + 1 = 6 = 3!). Latihan: verifikasi keempat e_m tersebut dengan mendaftar 6 permutasi S_3.</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan ketelitian verifikasi koefisien r_k dengan jumlah total n! sebagai pengaman mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan kesiapan penuh menuju masalah meja bundar ménages di Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Masalah Ménages (Problème des Ménages) dan Sirkulan Terlarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji perluasan paling terkenal dari derangemen: masalah ménages yang diajukan Édouard Lucas (1891) dan diselesaikan oleh Touchard (1934) serta Kaplansky (1943). Kasus umum posisi larangan tak teratur di luar dua diagonal siklik tetap menjadi cakupan Bab 10.</p>

  <details>
  <summary><h3>A. Perumusan Masalah Ménages dan Pengurangan ke Permutasi Diskordan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan masalah tempat duduk n pasangan suami-istri selang-seling di meja bundar menjadi penghitungan permutasi yang menghindari dua permutasi acuan sekaligus (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan awal n istri pada kursi genap (atau ganjil) di meja bundar sebanyak 2·n! cara</li>
    <li>Syarat tiap suami tidak boleh duduk di kursi kiri maupun kanan istrinya: σ(i) ≠ i dan σ(i) ≠ i + 1 (mod n)</li>
    <li>Pemisahan faktor konfigurasi istri 2·n! dan faktor ménage murni M_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu permutasi σ ∈ S_n disebut diskordan dengan identitas dan siklus geser (1 2 … n) bila σ(i) ∉ {i, i+1 (mod n)} untuk seluruh i ∈ [n]. Banyaknya dilambangkan M_n (atau U_n) (Kaplansky, 1943; van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah reduksi model: (1) dudukkan istri di selang satu kursi (2 pilihan paritas × n! permutasi), (2) nomori n kursi tersisa mengikuti nomor istri di kirinya, (3) suami ke-i dilarang mengambil kursi i atau i+1 (mod n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 pasangan di meja bundar (6 kursi): dudukkan 3 istri dalam 2·3! = 12 cara, lalu suami hanya punya M_3 = 1 cara (suami ke-i wajib duduk di kursi berseberangan dengan istrinya, yakni i+2 mod 3), total 12 cara. Latihan: gambar konfigurasi untuk n = 4 pasangan dan temukan secara manual nilai M_4 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Memisahkan dengan tegas antara M_n (jumlah ménage tereduksi) dan 2·n!·M_n (total cara duduk di meja bundar berlabel).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengembangan langsung dari derangemen satu larangan menuju dua larangan siklik.</p>
  </details>

  <details>
  <summary><h3>B. Polinomial Benteng Siklus C_{2n} dari Lemma Kaplansky</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan jumlah cara memilih k kotak tak bertetangga dari lingkaran 2n kotak sebagai polinomial benteng papan ménages (Kaplansky, 1943).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan papan larangan sirkulan dua diagonal: (i, i) dan (i, i+1 mod n)</li>
    <li>Penataan ulang baris-kolom menjadi siklus tunggal C_{2n} berisi 2n kotak bertetangga</li>
    <li>Bukti Lemma Kaplansky kedua: g(2n, k) = (2n / (2n − k)) · C(2n − k, k)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan Lemma Kaplansky (1943), banyaknya cara memilih k objek tak bersebelahan dari lingkaran berisi m = 2n objek adalah g(2n, k) = (2n / (2n − k)) · C(2n − k, k) untuk 0 ≤ k ≤ n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti dari lemma jalur linear: (1) bagi menjadi dua kasus — kotak ke-1 tidak dipilih (jalur panjang 2n−1) atau kotak ke-1 dipilih (sisa jalur 2n−3 memilih k−1), (2) jumlahkan C(2n−k, k) + C(2n−k−1, k−1), (3) sederhanakan menjadi (2n/(2n−k)) C(2n−k, k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4 (m = 8): r_0 = 1, r_1 = 8, r_2 = (8/6)C(6,2) = 20, r_3 = (8/5)C(5,3) = 16, r_4 = (8/4)C(4,4) = 2. Latihan: hitung seluruh koefisien r_0 hingga r_5 untuk n = 5 (siklus C_{10}).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada siklus dua-diagonal rapat; sirkulan tiga-diagonal tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani papan jalur Bab 10 Subbab D ke rumus tertutup Touchard di Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Rumus Tertutup Touchard untuk Bilangan Ménages M_n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memasukkan polinomial benteng siklus ke teorema inklusi-eksklusi guna menghasilkan rumus klasik Touchard tahun 1934 (Kaplansky & Riordan, 1946).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi r_k = (2n / (2n − k)) C(2n − k, k) ke rumus ∑ (−1)^k r_k (n − k)!</li>
    <li>Pengecekan nilai M_3 = 1, M_4 = 2, M_5 = 13, dan M_6 = 80</li>
    <li>Nilai khusus konvensi M_0 = 1, M_1 = 0, M_2 = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Touchard (1934) menyatakan untuk setiap n ≥ 2 berlaku M_n = ∑_{k=0}^n (−1)^k · (2n / (2n − k)) · C(2n − k, k) · (n − k)! (Kaplansky & Riordan, 1946; van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur komputasi M_n: (1) bangun barisan r_k dari Lemma Kaplansky untuk k = 0..n, (2) kalikan tiap r_k dengan (−1)^k (n − k)!, (3) jumlahkan seluruh suku dan pastikan bernilai taknegatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: M_4 = 1·4! − 8·3! + 20·2! − 16·1! + 2·0! = 24 − 48 + 40 − 16 + 2 = 2. Latihan: hitung M_5 memakai koefisien r_0..r_5 dari Subbab B untuk membuktikan M_5 = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan rekurens orde lima Touchard; fokus pada rumus tertutup inklusi-eksklusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan puncak kegunaan metode polinomial benteng dari Bab 10 pada soal klasik dunia nyata.</p>
  </details>

  <details>
  <summary><h3>D. Aproksimasi Asimtotik M_n / n! → e^{-2}</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis rasio peluang ménage acak M_n/n! saat jumlah pasangan membesar dan membandingkannya dengan derangemen e^{-1} (Kaplansky & Riordan, 1946).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan heuristik: 2 larangan per orang memberi faktor (1 − 1/n)^2 per posisi → (1 − 2/n)^n ≈ e^{-2}</li>
    <li>Evaluasi suku-suku awal rasio M_n/n! dari n = 3 sampai n = 7</li>
    <li>Perbandingan nilai numerik e^{-2} ≈ 0,135335 terhadap e^{-1} ≈ 0,367879</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas n → ∞, peluang permutasi acak memenuhi syarat ménages memenuhi M_n / n! → e^{-2} ≈ 0,135335, sedangkan rasio derangemen mendekati e^{-1} ≈ 0,367879 (Kaplansky & Riordan, 1946).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian numerik: (1) hitung rasio M_n/n! untuk n = 4, 5, 6, (2) catat selisih mutlaknya terhadap 0,135335, (3) amati bahwa laju konvergensi lebih lambat dibandingkan D_n/n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 5: 13/120 ≈ 0,1083; untuk n = 6: 80/720 ≈ 0,1111; untuk n = 7: 579/5040 ≈ 0,1149. Rasio mendekati 0,1353 dari bawah. Latihan: hitung peluang total duduk acak suami-istri tak bersebelahan di meja bundar 10 kursi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan bukti analitis penuh konvergensi term-by-term; disajikan sebagai perbandingan kuantitatif terhadap Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konstanta e^{-1} pada derangemen dengan e^{-2} pada dua himpunan larangan saling lepas.</p>
  </details>

  <details>
  <summary><h3>E. Variasi Meja Lurus (Pasangan Berderet di Bangku Panjang)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah tata letak ménages dari meja bundar menjadi deretan kursi lurus di mana ujung kiri dan kanan tidak bertemu (Riordan, 1958, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan papan larangan: siklus tertutup C_{2n} terbuka menjadi jalur linear P_{2n-1}</li>
    <li>Larangan suami ke-n hanya kursi n (bukan n dan 1)</li>
    <li>Peningkatan jumlah susunan sah akibat berkurangnya satu syarat terlarang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus meja lurus, papan larangan memiliki tepat 2n − 1 kotak membentuk jalur linear P_{2n-1}, sehingga koefisien benteng berubah menjadi r_k = C(2n − k, k) (Riordan, 1958).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian: (1) hapus kotak (n, 1) dari papan ménages sirkulan, (2) ganti r_k dengan C(2n−k, k), (3) evaluasi L_n = ∑_{k=0}^n (−1)^k C(2n − k, k) (n − k)!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 di bangku lurus (papan jalur P_5): r_0 = 1, r_1 = 5, r_2 = 6, r_3 = 1, sehingga L_3 = 1·6 − 5·2 + 6·1 − 1·1 = 1 cara sah (satu-satunya σ = (3, 1, 2), sebab suami 1 dilarang {1,2} memaksa σ(1)=3, suami 2 dilarang {2,3} memaksa σ(2)=1, dan suami 3 tersisa di kursi 2). Latihan: hitung L_4 untuk 4 pasangan di bangku lurus dan bandingkan terhadap M_4 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan konfigurasi bundar dan lurus satu baris.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sensitivitas nilai enumerasi terhadap perubahan satu kotak terlarang di perbatasan model.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan Derangemen, Ménages, dan Masalah Lucas Umum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum hierarki masalah permutasi diskordan terhadap k permutasi acuan dari k = 1 (derangemen) ke k = 2 (ménages) hingga k ≥ 3 (Kaplansky, 1943).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derangemen sebagai 1-diskordan: rasio limit e^{-1}</li>
    <li>Ménages sebagai 2-diskordan siklik: rasio limit e^{-2}</li>
    <li>Konsekuensi untuk k larangan independen: heuristik e^{-k} dan keterbatasan papan tak terfaktor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu permutasi σ ∈ S_n dikatakan diskordan terhadap π_1, …, π_k bila σ(i) ≠ π_r(i) untuk seluruh i ∈ [n] dan 1 ≤ r ≤ k. Derangemen adalah kasus k = 1 dan ménages adalah kasus k = 2 dengan π_1 = id, π_2 = (1 2 … n) (Kaplansky, 1943).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis perbandingan: (1) identifikasi berapa permutasi acuan yang dilarang, (2) periksa apakah larangan saling tumpang tindih atau membentuk siklus rapat, (3) gunakan D_n untuk k=1, M_n untuk k=2 siklik, atau polinomial benteng langsung untuk kasus tak seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila 2 permutasi acuan π_1 dan π_2 membentuk siklus genap lebih pendek (misal dua siklus terpisah), papan larangan terfaktor menjadi dua subpapan lebih kecil sehingga lebih mudah dihitung dari M_n. Latihan: klasifikasikan masalah menghindari tepat tiga pergeseran siklik (i, i+1, i+2) untuk n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab ménages dengan peta umum tanpa memasuki riset Latin rectangles berdimensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi transisi tepat menuju aplikasi inklusi-eksklusi pada pemetaan antar-himpunan di Bab 12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi Inklusi-Eksklusi pada Fungsi Surjektif dan Bilangan Stirling Kedua</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan prinsip inklusi-eksklusi di luar ruang permutasi S_n, yaitu untuk mencacah fungsi onto (surjektif) dari domain m elemen ke kodomain n elemen serta menghubungkannya dengan bilangan Stirling jenis kedua S(m, n). Kaitan lanjutan ke partisi bilangan bulat disimpan di cabang lain.</p>

  <details>
  <summary><h3>A. Perumusan Himpunan Larangan pada Pemetaan Surjektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan sifat terlarang 'elemen kodomain j terlewat' guna menghitung total fungsi onto dari [m] ke [n] (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran semesta seluruh fungsi f : [m] → [n] sebanyak n^m</li>
    <li>Himpunan buruk A_j = {f : j ∉ Im(f)} untuk masing-masing j ∈ [n]</li>
    <li>Kardinalitas irisan k himpunan larangan: (n − k)^m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu fungsi f : [m] → [n] bersifat surjektif jika dan hanya jika tidak ada satu pun j ∈ [n] yang terlewat dari daerah hasil. Oleh karena itu Sur(m, n) = U \ ⋃_{j=1}^n A_j dengan |⋂_{j ∈ I} A_j| = (n − |I|)^m (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penyusunan rumus: (1) pastikan domain dan kodomain keduanya berlabel (berbeda), (2) tulis S_k = C(n, k) (n − k)^m, (3) evaluasi ∑_{k=0}^n (−1)^k C(n, k) (n − k)^m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak fungsi surjektif dari 5 tugas berbeda ke 3 staf berbeda (m=5, n=3): C(3,0)3^5 − C(3,1)2^5 + C(3,2)1^5 − 0 = 243 − 96 + 3 = 150. Latihan: hitung banyak fungsi onto dari [4] ke [3] dan dari [4] ke [4] (cek apakah sama dengan 4! = 24).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus untuk distribusi objek berbeda ke wadah berbeda tanpa wadah kosong; kasus wadah identik diselesaikan di Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan paralelisme langsung struktur PIE antara derangemen (Bab 3) dan fungsi onto.</p>
  </details>

  <details>
  <summary><h3>B. Rumus Eksplisit Bilangan Stirling Jenis Kedua S(m, n)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan cacah fungsi surjektif dengan partisi himpunan m elemen menjadi n blok tak kosong melalui pembagian n! (Stanley, 2011, Bab 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan Sur(m, n) = n! · S(m, n) karena pelabelan n wadah</li>
    <li>Rumus tertutup S(m, n) = (1/n!) ∑_{k=0}^n (−1)^k C(n, k) (n − k)^m</li>
    <li>Pengecekan kasus batas S(m, 1) = 1, S(m, m) = 1, dan S(m, n) = 0 bila m &lt; n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Stirling jenis kedua S(m, n) (atau {m \atop n}) menghitung banyaknya partisi [m] menjadi tepat n subset tak kosong: S(m, n) = (1/n!) ∑_{k=0}^n (−1)^k C(n, k) (n − k)^m (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan rumus: (1) hitung terlebih dahulu jumlah fungsi surjektif Sur(m, n), (2) bagi dengan n! untuk menghapus label blok, (3) pastikan hasilnya merupakan bilangan bulat positif bila 1 ≤ n ≤ m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari hasil Subbab A, Sur(5, 3) = 150 sehingga S(5, 3) = 150/3! = 150/6 = 25 partisi. Latihan: gunakan rumus PIE untuk menghitung S(5, 2) dan S(6, 3), lalu cocokkan dengan rekurens S(m, n) = S(m−1, n−1) + n S(m−1, n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan Stirling jenis pertama (siklus permutasi); fokus pada jenis kedua terkait surjeksi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar fungsi pembangkit dan partisi yang melintasi Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan lupa membagi n! saat berpindah dari 'membagi tugas ke staf bernama' menjadi 'membagi tugas ke kelompok tanpa nama'.</p>
  </details>

  <details>
  <summary><h3>C. Identitas Pembatalan Beda Hingga untuk m Lebih Kecil dari n dan m = n</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas jumlah bergantian ∑_{k=0}^n (−1)^k C(n, k) (n − k)^m = 0 untuk 0 ≤ m kurang dari n serta n! untuk m = n. Sumber: Graham, Knuth, &amp; Patashnik (1994); Stanley (2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsiran kombinatorial: mustahil membentuk fungsi surjektif bila ukuran domain lebih kecil dari kodomain</li>
    <li>Kasus m = n: fungsi dari [n] ke [n] bersifat surjektif tepat bila bijektif sehingga jumlahnya n!</li>
    <li>Hubungan dengan beda hingga ke-n dari fungsi polinomial x^m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat taknegatif m dan n berlaku ∑_{k=0}^n (−1)^k C(n, k) (n − k)^m = 0 (bila m lebih kecil dari n) dan = n! (bila m = n) (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji identitas dengan operator selisih: (1) terapkan rumus PIE pada pasangan m &lt; n yang kecil, (2) verifikasi seluruh suku saling menghilangkan tepat ke nol, (3) manfaatkan hasil ini untuk menyederhanakan penjumlahan polinomial diskrit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji n = 4, m = 2: 1·4^2 − 4·3^2 + 6·2^2 − 4·1^2 + 0 = 16 − 36 + 24 − 4 = 0. Uji n = 3, m = 3: 27 − 24 + 3 = 6 = 3!. Latihan: tunjukkan ∑_{k=0}^4 (−1)^k C(4, k) (4 − k)^3 = 0 dan jelaskan maknanya dalam istilah fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada makna kombinatorial beda hingga; tidak masuk ke kalkulus beda hingga lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar verifikasi aljabar ketika mengolah kasus distribusi terbatas di Subbab D.</p>
  </details>

  <details>
  <summary><h3>D. Distribusi Objek Berbeda ke Wadah Berbeda dengan Kapasitas Minimal r</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodifikasi syarat larangan pada pemetaan sehingga setiap wadah menerima sedikitnya r objek atau paling banyak q objek (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan syarat 'wadah ke-j berisi minimal 1' ke fungsi onto biasa</li>
    <li>Syarat 'wadah berisi maksimal q objek' membutuhkan pembatasan koefisien multinomial atau kombinasi PIE</li>
    <li>Contoh pencacahan komposisi bilangan bulat dengan batas atas tiap bagian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mendistribusikan m objek identik ke n wadah berbeda dengan batas atas 0 ≤ x_j ≤ q, kejadian buruk A_j berarti x_j ≥ q + 1; sehingga jumlah solusi = ∑_{k=0}^n (−1)^k C(n, k) C(m − k(q+1) + n − 1, n − 1) (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian batas atas: (1) ubah tiap larangan x_j ≤ q menjadi komplemen x_j ≥ q+1, (2) kurangi m sebanyak k(q+1) sebelum menerapkan stars-and-bars, (3) hentikan sigma segera saat m − k(q+1) &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak solusi bulat x_1 + x_2 + x_3 = 12 dengan 0 ≤ x_j ≤ 5: C(14,2) − 3·C(8,2) + 3·C(2,2) = 91 − 3(28) + 3(1) = 91 − 84 + 3 = 10. Latihan: cari banyak cara membagi 15 koin identik ke 4 kotak berbeda dengan tiap kotak maksimum 6 koin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup partisi bilangan bulat tanpa label kotak; hanya solusi berlabel (komposisi).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan PIE dari permutasi menuju persamaan Diophantine linear berbatas.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Derangemen, Surjeksi, dan Solusi Berbatas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan pola dasar S_k pada tiga aplikasi utama inklusi-eksklusi agar pembaca mudah mengenali struktur masalah (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kontras bentuk semesta |U| dan bentuk irisan S_k di antara ketiganya</li>
    <li>Derangemen: |U| = n!, S_k = C(n, k)(n−k)!</li>
    <li>Surjeksi: |U| = n^m, S_k = C(n, k)(n−k)^m; Komposisi berbatas: |U| = C(m+n−1, n−1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun objeknya berbeda jauh, ketiganya mematuhi pola simetri penuh: S_k = C(n, k) · |irisan k sifat terlarang| sehingga seluruh analisis cukup bertumpu pada perhitungan satu irisan perwakilan (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma diagnosis masalah: (1) periksa apakah objek/posisi berlabel, (2) tentukan apakah aturan bersifat 'satu-ke-satu' (S_n → derangemen), 'penuh ke kodomain' (fungsi → surjeksi), atau 'distribusi identik' (stars-and-bars berbatas), (3) rumuskan S_k yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membedakan tiga soal mirip berisi angka 5 dan 3: 3 posisi dilarang pada 5 permutasi memberi 64; 5 tugas ke 3 staf semua kebagian memberi 150; 5 koin identik ke 3 kotak maks 2 memberi 3. Latihan: rancang satu soal cerita baru untuk tiap kategori memakai angka 6 dan 4 lalu hitung jawabannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sintesis kerangka; tidak menambah rumus baru di luar ketiga model.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dengan kesiapan beralih ke aplikasi teori bilangan pada Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Inklusi-Eksklusi pada Teori Bilangan: Fungsi Euler dan Bebas Kuadrat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan daya jangkau inklusi-eksklusi dalam mencacah bilangan bulat: penurunan rumus totien Euler φ(n), penghitungan bilangan bebas kuadrat (square-free), serta kaitan eratnya dengan fungsi Möbius μ(n). Pendekatan teori bilangan lanjutan seperti fungsi Riemann zeta berada di luar lingkup buku ini.</p>

  <details>
  <summary><h3>A. Penurunan Rumus Totien Euler φ(n) melalui Inklusi-Eksklusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus perkalian φ(n) = n ∏_{p|n} (1 − 1/p) dengan mengeliminasi kelipatan setiap faktor prima berbeda dari n (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi prima berbeda n = p_1^{a_1} p_2^{a_2} … p_r^{a_r}</li>
    <li>Himpunan larangan A_i = {m ∈ [n] : p_i | m} dengan |A_i| = n / p_i</li>
    <li>Bukti sifat saling bebas kelipatan: |A_{i_1} ∩ … ∩ A_{i_k}| = n / (p_{i_1} … p_{i_k})</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi totien Euler φ(n) menghitung banyaknya bilangan bulat dalam [n] yang relatif prima dengan n. Inklusi-eksklusi menghasilkan φ(n) = n ∑_{S ⊆ {p_1,…,p_r}} (−1)^{|S|} / ∏_{p ∈ S} p = n ∏_{i=1}^r (1 − 1/p_i) (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan φ(n): (1) faktorkan n menjadi bilangan prima berbeda saja (abaikan eksponen a_i ≥ 2), (2) susun suku PIE atau langsung kalikan n dengan (p_i − 1)/p_i, (3) pastikan hasil berupa bilangan bulat positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 60 = 2^2 · 3 · 5: faktor prima berbeda adalah {2, 3, 5}. Lewat PIE: 60 − (30+20+12) + (10+6+4) − 2 = 60 − 62 + 20 − 2 = 16; lewat perkalian: 60·(1/2)·(2/3)·(4/5) = 16. Latihan: hitung φ(210) dan φ(360) memakai kedua cara lalu cocokkan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menurunkan rumus dari PIE; pembuktian sifat multiplikatif lewat teorema sisa Cina berada di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh elegan struktur irisan perkalian yang serupa dengan derangemen.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Bilangan Bulat Relatif Prima dalam Rentang Terbatas [1, M]</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas saringan inklusi-eksklusi saat batas atas rentang M bukan kelipatan dari n sehingga memerlukan fungsi floor ⌊M/d⌋ (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian n/p_i menjadi ⌊M/p_i⌋ ketika M tidak habis dibagi pembagi d</li>
    <li>Mengapa rumus perkalian M ∏ (1 − 1/p_i) hanya menjadi taksiran jika M bukan kelipatan radikal n</li>
    <li>Saringan Eratosthenes sebagai wujud inklusi-eksklusi hingga √M</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghitung banyak bilangan di [M] yang tak habis dibagi oleh prima-prima berbeda p_1, …, p_r, digunakan formula tepat ∑_{S ⊆ [r]} (−1)^{|S|} ⌊M / ∏_{i ∈ S} p_i⌋ (van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur saringan eksak: (1) daftarkan seluruh pembagi bebas kuadrat d dari hasil kali p_1…p_r, (2) beri tanda + bila banyak faktor prima genap dan − bila ganjil, (3) jumlahkan (−1)^{ω(d)} ⌊M/d⌋.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Banyak bilangan dalam 1..100 yang tidak habis dibagi 2, 3, maupun 5: 100 − (50 + 33 + 20) + (16 + 10 + 6) − 3 = 100 − 103 + 32 − 3 = 26. Perhatikan taksiran polos 100·(1/2)(2/3)(4/5) ≈ 26,67. Latihan: hitung jumlah bilangan prima di rentang [1, 120] dengan menyaring kelipatan 2, 3, 5, 7 (jangan lupa tambahkan kembali 2, 3, 5, 7 dan buang 1!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menekankan perbedaan rumus eksak berbasis floor dengan aproksimasi kepadatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik saringan floor untuk perhitungan bilangan bebas kuadrat di Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Saringan Bilangan Bebas Kuadrat (Square-Free Integers)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah bilangan bulat di [1, M] yang tidak habis dibagi kuadrat prima mana pun p^2 ≤ M menggunakan inklusi-eksklusi (Stanley, 2011, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan larangan A_p = {m ∈ [M] : p^2 | m} untuk setiap prima p ≤ √M</li>
    <li>Irisan beberapa himpunan: p_1^2 p_2^2 … p_k^2 membagi m sebanyak ⌊M / (p_1 … p_k)^2⌋</li>
    <li>Kaitan kerapatan asimtotik ∏ (1 − 1/p^2) = 1/ζ(2) = 6/π^2 ≈ 0,6079</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bilangan bulat positif disebut bebas kuadrat (square-free) bila tidak ada bilangan prima p dengan p^2 | m. Cacah bilangan bebas kuadrat dalam [M] tepat sama dengan ∑_{d=1}^{⌊√M⌋} μ(d) ⌊M/d^2⌋ (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah manual untuk M sedang (M ≤ 100): (1) daftarkan prima p dengan p^2 ≤ M, (2) bentuk suku koreksi −⌊M/p^2⌋ untuk tiap prima, (3) tambahkan kembali +⌊M/(p_i p_j)^2⌋ bila (p_i p_j)^2 ≤ M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk M = 50, prima dengan p^2 ≤ 50 ialah 2, 3, 5, 7 (4, 9, 25, 49). Pasangan terkecil (2·3)^2 = 36 ≤ 50, lainnya > 50. Jadi cacah bebas kuadrat = 50 − (12 + 5 + 2 + 1) + 1 = 31. Latihan: hitung tepat jumlah bilangan bebas kuadrat dalam [1, 100] dan bandingkan terhadap taksiran 100 × 6/π^2 ≈ 60,79.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan identitas Euler ∏(1−p^{-2}) = 6/π^2 secara analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengenalkan fungsi tanda μ(d) yang dikodifikasi formal pada Subbab D.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi Möbius μ(n) sebagai Generalisasi Tanda Inklusi-Eksklusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan tanda bergantian (−1)^k pada PIE langsung dengan nilai fungsi Möbius μ(d) pada pembagi bilangan bulat (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi μ(1) = 1, μ(p_1…p_k) = (−1)^k untuk prima berbeda, dan μ(n) = 0 bila ada p^2 | n</li>
    <li>Penulisan ulang φ(n) = n ∑_{d|n} μ(d)/d</li>
    <li>Hubungan paralel antara inversi binomial (Bab 8) dan inversi Möbius pada kisi pembagi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Möbius μ : ℤ_{≥1} → {−1, 0, 1} memenuhi sifat saringan fundamental ∑_{d|n} μ(d) = 1 jika n = 1 dan 0 jika n > 1 (van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji identitas φ(n) = ∑_{d|n} μ(d)(n/d): (1) daftarkan seluruh pembagi positif d dari n, (2) evaluasi μ(d) untuk tiap pembagi (abaikan yang memuat kuadrat), (3) jumlahkan μ(d)·(n/d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 12, pembagi bebas kuadrat ialah 1, 2, 3, 6 dengan μ = +1, −1, −1, +1. Maka φ(12) = 1(12) − 1(6) − 1(4) + 1(2) = 4. Latihan: terapkan cara sama untuk n = 18 dan n = 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan μ pada bilangan bulat dan kaitannya dengan PIE; kisi poset umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pola tanda bergantian PIE pada himpunan dan aritmetika bilangan.</p>
  </details>

  <details>
  <summary><h3>E. Perhitungan Coprime pada Pasangan Bilangan dan Matriks Titik Kisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung banyaknya titik kisi (a, b) ∈ [N]×[N] yang terlihat dari titik asal (FPB(a, b) = 1) menggunakan saringan inklusi-eksklusi (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Korespondensi titik terlihat dari (0, 0) dengan pasangan (a, b) ber-FPB 1</li>
    <li>Sifat simetri: cacah titik = 2 ∑_{k=1}^N φ(k) − 1 atau ∑_{d=1}^N μ(d) ⌊N/d⌋^2</li>
    <li>Peluang asimtotik dua bilangan acak saling prima sebesar 6/π^2 ≈ 60,79%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya pasangan terurut (a, b) ∈ [N]^2 dengan gcd(a, b) = 1 diberikan oleh V(N) = ∑_{d=1}^N μ(d) ⌊N/d⌋^2 (Graham, Knuth, &amp; Patashnik, 1994; Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) tetapkan N, (2) hitung nilai μ(d) dan ⌊N/d⌋^2 untuk setiap d dari 1 hingga N, (3) jumlahkan seluruh suku dan bandingkan dengan 2∑_{k=1}^N φ(k) − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 5: μ(1)·25 + μ(2)·4 + μ(3)·1 + μ(4)·0 + μ(5)·1 = 25 − 4 − 1 + 0 − 1 = 19 pasangan coprime. Cek via totien: 2(1+1+2+2+4) − 1 = 2(10) − 1 = 19! Latihan: hitung V(6) dan V(7) memakai kedua rumus tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup titik kisi berdimensi tiga atau masalah lingkaran Gauss.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan aplikasi geometris indah dari inklusi-eksklusi sebelum beralih ke pola berdekatan di Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Inklusi-Eksklusi pada Permutasi dengan Pola Terlarang Berdampingan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan inklusi-eksklusi pada larangan pola relatif antar-elemen, khususnya larangan suksesi i diikuti i+1, pasangan bersebelahan tak terpisah, serta blok kata berlarangan. Pola permutasi terhindar (pattern avoidance) tipe 132 atau 231 berada di luar cakupan buku ini.</p>

  <details>
  <summary><h3>A. Permutasi Tanpa Suksesi Naik (i Diikuti i + 1)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jumlah permutasi di S_n yang tidak memuat substring berurutan (i, i+1) melalui penyatuan blok dan inklusi-eksklusi (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendefinisian n − 1 sifat terlarang A_i: elemen i tepat di sebelah kiri i + 1</li>
    <li>Penggabungan k blok pasangan terlarang membentuk tepat n − k entitas bebas yang dapat disusun (n − k)! cara</li>
    <li>Hubungan langsung Q_n = D_n + D_{n-1} = A000255(n−1) dengan barisan derangemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya permutasi σ ∈ S_n tanpa suksesi naik (σ(j+1) ≠ σ(j) + 1 bagi seluruh j) diberikan oleh Q_n = ∑_{k=0}^{n-1} (−1)^k C(n−1, k) (n−k)! = D_n + D_{n-1} untuk n ≥ 1 (Brualdi, 2010; OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan cepat: (1) perhatikan irisan k sifat A_{i_1} ∩ … ∩ A_{i_k} selalu menyisakan n − k objek blok (karena dua blok bertaut membentuk rantai tunggal yang tetap mengurangi jumlah objek sebesar 1 per ikatan), (2) kalikan C(n−1, k) dengan (n−k)!, (3) bandingkan dengan D_n + D_{n-1} via identitas Pascal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4: Q_4 = C(3,0)4! − C(3,1)3! + C(3,2)2! − C(3,3)1! = 24 − 18 + 6 − 1 = 11. Cek silang: D_4 + D_3 = 9 + 2 = 11! Latihan: hitung Q_5 memakai rumus sigma dan pastikan tepat sama dengan D_5 + D_4 = 53.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya melarang suksesi naik satu arah (i diikuti i+1); larangan dua arah |σ(j+1) − σ(j)| = 1 dianalisis terpisah di Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kejutan matematis bahwa Q_n tepat membangun suku rekurens D_{n+1} = n·Q_n dari Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Permutasi Tanpa Pasangan Bertetangga |σ(j+1) − σ(j)| = 1 (Masalah Hertzsprung)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan larangan suksesi satu arah dari larangan dua arah |σ(j+1) − σ(j)| = 1 yang dikenal sebagai masalah penempatan raja/Hertzsprung (Stanley, 2011, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa |A_i ∩ A_j| tidak selalu (n−2)! saat dua pasangan dapat membentuk rantai naik atau turun</li>
    <li>Nilai awal barisan: H_1 = 1, H_2 = 0, H_3 = 0, H_4 = 2, H_5 = 14</li>
    <li>Perbedaan nyata antara H_4 = 2 (hanya 2413 dan 3142) versus Q_4 = 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah Hertzsprung, dicari σ ∈ S_n dengan |σ(j+1) − σ(j)| ≠ 1 bagi semua 1 ≤ j ≤ n−1. Barisan nilainya dimulai H_4 = 2, H_5 = 14, H_6 = 90 (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memeriksa kasus kecil: (1) pastikan tidak ada pasangan naik (i, i+1) maupun turun (i+1, i), (2) pada n = 4 lakukan pencarian pohon yang berawal dari 2 atau 3 karena 1 dan 4 tak memiliki cukup tetangga non-bertetangga, (3) verifikasi hasil 2413 dan 3142.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa 1 tidak boleh di posisi awal pada n = 4? Bila σ(1) = 1, sisa {2,3,4} harus memuat 3 atau 4 di posisi ke-2: 13-- hanya bisa 1324(X) atau 1342(X); 14-- hanya bisa 1423(X) atau 1432(X). Latihan: temukan seluruh 14 susunan sah Hertzsprung untuk n = 5 dengan mengeksploitasi simetri pembalikan urutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan rumus rekurens orde tinggi Hertzsprung; menyoroti kehati-hatian ketika irisan syarat larangan memuat faktor arah 2^c.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis larangan berdekatan sebelum beralih ke pasangan pasangan-tetap di Subbab C.</p>
  </details>

  <details>
  <summary><h3>C. Masalah n Pasangan Tidak Duduk Bersebelahan (Deretan Lurus)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung banyaknya cara menyusun n pasangan orang (2n individu berbeda) dalam satu baris lurus tanpa satu pun pasangan duduk berdampingan (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan semesta |U| = (2n)!</li>
    <li>Ukuran irisan k pasangan berdampingan: C(n, k) · (2n − k)! · 2^k</li>
    <li>Faktor 2^k berasal dari kemungkinan tukar kiri-kanan di dalam masing-masing k pasangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika n pasangan berbeda berbaris lurus tanpa satu pun pasangan bersebelahan, jumlah susunan sah adalah ∑_{k=0}^n (−1)^k C(n, k) 2^k (2n − k)! (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan penyusunan rumus: (1) pilih k pasangan yang akan direkatkan dengan C(n, k) cara, (2) perlakukan tiap pasangan rekat sebagai 1 blok sehingga ada 2n − k objek disusun (2n − k)! cara, (3) kalikan 2^k untuk orientasi internal setiap blok pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 pasangan (6 orang): 6! − 3·2·5! + 3·4·4! − 1·8·3! = 720 − 720 + 288 − 48 = 240 cara. Latihan: hitung untuk n = 2 pasangan (4 orang) dan verifikasi lewat daftar eksplisit bahwa tepat ada 8 cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengatur barisan lurus; perubahan ke meja bundar dibahas khusus di Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas masalah ménages (Bab 11) menuju larangan pasangan bebas tanpa batasan selang-seling gender.</p>
  </details>

  <details>
  <summary><h3>D. Pasangan Tidak Duduk Bersebelahan di Meja Bundar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyesuaikan rumus Subbab C bagi tata letak melingkar bebas rotasi dengan membagi jumlah blok melingkar (2n − k − 1)! (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian (2n − k)! menjadi (2n − k − 1)! untuk kelas ekuivalensi rotasi</li>
    <li>Perhatian ekstra pada kasus k = n di mana (n − 1)! · 2^n tetap tepat</li>
    <li>Perbandingan rasio peluang pada meja bundar versus baris lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 2 pasangan berbeda duduk melingkar (dianggap sama bila saling rotasi), jumlah susunan tanpa satu pun pasangan berdampingan adalah ∑_{k=0}^n (−1)^k C(n, k) 2^k (2n − k − 1)! (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) pastikan n ≥ 2 agar tidak terjadi pembagian faktorial negatif pada k = n, (2) ganti faktor susunan blok baris lurus (2n−k)! dengan permutasi siklik (2n−k−1)!, (3) lakukan cek manual untuk n = 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 2 pasangan (4 orang) melingkar: 3! − 2·2·2! + 1·4·1! = 6 − 8 + 4 = 2 cara (yakni A-B-a-b dan A-b-a-B bebas rotasi). Untuk n = 3: 5! − 3·2·4! + 3·4·3! − 8·2! = 120 − 144 + 72 − 16 = 32 cara. Latihan: hitung kasus n = 4 pasangan di meja bundar.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari ménages Bab 11 karena di sini kedua anggota pasangan bebas menempati kursi berdekatan selama bukan pasangan sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep permutasi siklik Bab 1 dengan faktor blok ganda Subbab C.</p>
  </details>

  <details>
  <summary><h3>E. Menghindari Substring Terlarang pada Pengaturan Huruf Berulang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan inklusi-eksklusi pada kata/multiset huruf untuk melarang kemunculan blok substring tertentu yang dapat saling tumpang tindih (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan jumlah huruf menjadi blok multiset saat satu kata terlarang diikat</li>
    <li>Pemeriksaan apakah dua kemunculan substring bisa tumpang tindih (overlap) atau tidak</li>
    <li>Contoh kata 'MATEMATIKA' atau blok berulang 'AA', 'BB', 'CC'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penyusunan anagram multiset yang melarang setiap kelompok huruf identik berkumpul utuh, banyaknya irisan k kelompok terikat dihitung dengan permutasi multiset atas ukuran blok yang menyusut (van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: (1) pastikan semua blok larangan disjoin secara jenis huruf (misal 'AA', 'BB', 'CC'), (2) hitung permutasi multiset total |U|, (3) kurangi 1-blok, tambahkan 2-blok, kurangi 3-blok secara bergantian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berapa susunan huruf dari 'AABBCC' tanpa ada dua huruf sama berdampingan (tanpa AA, BB, maupun CC)? |U| = 6!/(2!2!2!) = 90. S_1 = 3·(5!/(2!2!)) = 90. S_2 = 3·(4!/2!) = 36. S_3 = 1·3! = 6. Maka hasil = 90 − 90 + 36 − 6 = 30 cara. Latihan: hitung susunan huruf 'AAABBB' tanpa blok AAA dan tanpa blok BBB.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada larangan blok disjoin antar-jenis huruf; blok tumpang tindih seperti 'ABA' dikelola metode Goulden–Jackson di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan adaptasi inklusi-eksklusi dari permutasi elemen berbeda ke multiset.</p>
  </details>

  <details>
  <summary><h3>F. Derangemen Berbobot Warna dan Pasangan Kembar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengeneralisasi derangemen ketika terdapat dua salinan identik atau beberapa blok tipe objek dengan larangan menempati blok asalnya (Stanley, 2011, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan derangemen atas 2n elemen berlabel versus multiset {1,1,2,2,…,n,n}</li>
    <li>Kasus 'kartu kembar': tidak ada kartu menempati slot jenis asalnya</li>
    <li>Penggunaan inklusi-eksklusi pada jumlah slot yang cocok dengan jenis kartu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat n jenis kartu masing-masing 2 salinan disusun ke n kotak berukuran 2 tanpa satu pun kartu berada di kotak jenisnya, jumlah susunan berlabel dapat dihitung lewat polinomial benteng atau fungsi pembangkit koefisien (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kasus sederhana n = 2, 3 jenis kembar: (1) hitung total cara menempatkan 2n objek ke slot, (2) rumuskan kejadian buruk A_i sebagai 'minimal 1 kartu jenis i berada di kotak i', (3) bedakan kasus tepat 1 cocok vs 2 cocok saat menghitung |A_i|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 2 jenis ({A, A, B, B}) ke 2 kotak berkapasitas 2 (kotak A dan kotak B): hanya ada 1 cara agar tidak ada kartu di kotak asalnya, yakni {B, B} di kotak A dan {A, A} di kotak B. Latihan: tentukan banyak cara untuk n = 3 jenis ({A,A,B,B,C,C}) ke 3 kotak berkapasitas 2 tanpa satu pun kartu di kotak asalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi ukuran blok kecil (m = 2) sebagai jembatan menuju masalah permanen matriks berentri tak biner di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan memperlihatkan ragam variasi posisi terlarang selain derangemen klasik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Permanen Matriks Biner dan Representasi Aljabar Larangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah posisi terlarang dan derangemen ke bahasa aljabar linear kombinatorial melalui permanen matriks (0, 1). Topik lanjut seperti konjektur Van der Waerden dan algoritme permanen pendekatan (FPRAS) berada di luar lingkup buku ini.</p>

  <details>
  <summary><h3>A. Definisi Permanen Matriks dan Kontrasnya terhadap Determinan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan permanen perm(A) untuk matriks persegi n × n dan membedakannya dari determinan yang menyertakan faktor tanda sgn(σ) (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus perm(A) = ∑_{σ ∈ S_n} ∏_{i=1}^n a_{i, σ(i)} tanpa faktor (−1)^{sgn}</li>
    <li>Makna kombinatorial bagi matriks biner (0, 1): a_{i,j} = 1 bila posisi (i, j) diizinkan</li>
    <li>Alasan perm(A) tidak berubah saat baris atau kolom ditukar namun berubah saat operasi penjumlahan baris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks persegi A = [a_{i,j}] berukuran n × n, permanennya ialah perm(A) = ∑_{σ ∈ S_n} ∏_{i=1}^n a_{i, σ(i)}. Jika A berentri 0 dan 1, perm(A) tepat sama dengan banyak permutasi yang menghindari seluruh posisi bernilai 0 (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi matriks kecil (n ≤ 4): (1) daftarkan semua permutasi σ ∈ S_n yang hanya mengambil entri bernilai 1, (2) jumlahkan hasil kali entri-entri tersebut (masing-masing bernilai 1), (3) perhatikan tidak ada tanda negatif dalam penjumlahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk matriks A berukuran 3×3 dengan diagonal utama 0 dan seluruh entri lain 1: hanya (1 2 3) dan (1 3 2) yang memilih seluruh entri 1, sehingga perm(A) = 2 (sedangkan det(A) = +2). Latihan: hitung perm(B) dan det(B) untuk matriks 3×3 berentri [[0,1,1],[1,0,1],[1,1,1]].</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari klaim bahwa eliminasi Gauss berlaku untuk permanen — aturan penjumlahan baris hanya valid pada determinan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah papan terlarang Bab 10 ke notasi matriks yang lebih kompak.</p>
  </details>

  <details>
  <summary><h3>B. Matriks Derangemen J_n − I_n dan Permanennya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa bilangan derangemen D_n persis sama dengan permanen dari matriks J_n − I_n (seluruh entri 1 kecuali diagonal utama 0) (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi matriks J_n (semua entri 1) dikurangi matriks identitas I_n</li>
    <li>Pembuktian 1-ke-1: produk ∏ (J_n − I_n)_{i, σ(i)} bernilai 1 tepat bila σ(i) ≠ i untuk semua i</li>
    <li>Perbandingan perm(J_n − I_n) = D_n versus det(J_n − I_n) = (−1)^{n-1}(n − 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut sifat permanen biner, D_n = perm(J_n − I_n) untuk seluruh n ≥ 1. Hasil ini menyediakan pengodean tunggal derangemen dalam aljabar matriks (Stanley, 2011; OEIS Foundation Inc., 2026).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara melakukan ekspansi Laplace permanen pada baris pertama J_n − I_n: (1) pilih entri ke-(1, j) bernilai 1 untuk salah satu dari n−1 kolom j ≠ 1, (2) hitung permanen submatriks (n−1)×(n−1) sisa yang memiliki satu kolom penuh 1 dan n−2 nol di diagonal, (3) simpulkan kembali rekurens D_n = (n−1)(D_{n-1} + D_{n-2}).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4, perm(J_4 − I_4) = D_4 = 9 sedangkan det(J_4 − I_4) = (−1)^3·(3) = −3. Cek baris pertama: 3 × perm(submatriks 3×3 berdiagonal [1,0,0]!) yang bernilai 3 × 3 = 9. Latihan: tuliskan submatriks 4×4 dari ekspansi baris pertama J_5 − I_5 dan buktikan permanennya bernilai 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada matriks biner simetris J_n − I_n; hubungan permanen dan konvergensi polinomial karakteristik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara utuh selisih derangemen genap-ganjil Bab 7 Subbab D dengan rumus matriks.</p>
  </details>

  <details>
  <summary><h3>C. Matriks Sirkulan Ménages dan Teorema Ryser untuk Permanen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus inklusi-eksklusi Ryser (1963) untuk menghitung permanen matriks biner umum termasuk matriks ménages (van Lint & Wilson, 2001, Bab 11).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan rumus Ryser: perm(A) = (−1)^n ∑_{S ⊆ [n]} (−1)^{|S|} ∏_{i=1}^n ∑_{j ∈ S} a_{i,j}</li>
    <li>Makna tiap faktor ∏ ∑ a_{i,j} sebagai banyak fungsi dengan citra di dalam S</li>
    <li>Keunggulan komputasi Ryser O(n·2^n) dibanding jumlah n! permutasi langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Ryser (van Lint & Wilson, 2001) menyatakan perm(A) = ∑_{k=0}^n (−1)^k ∑_{|T|=k} ∏_{i=1}^n (∑_{j ∉ T} a_{i,j}), yang menurunkan penghitungan permanen langsung dari O(n!) menjadi O(n·2^n) dengan inklusi-eksklusi atas kolom yang dibuang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menerapkan Ryser pada matriks kecil 3×3: (1) hitung jumlah baris penuh r_i(∅), kalikan untuk semua baris; (2) buang 1 kolom T={j}, kalikan jumlah baris tersisa, jumlahkan semua j lalu beri tanda −; (3) ulangi untuk membuang 2 kolom (+); (4) jumlahkan semuanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji Ryser pada A = J_3 − I_3: T = ∅ memberi jumlah baris (2, 2, 2) sehingga hasil kali 8; masing-masing dari 3 pilihan |T| = 1 memberi jumlah baris (2, 1, 1) dengan hasil kali 2 (total suku −3·2 = −6); masing-masing dari 3 pilihan |T| = 2 menyisakan satu kolom berentri nol di satu baris sehingga hasil kali 0. Total Ryser: 8 − 6 + 0 = 2 = D_3. Latihan: jalankan rumus Ryser untuk matriks ménages berukuran 4×4 dan pastikan hasilnya sama dengan M_4 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan mekanisme Ryser dasar pada n kecil; versi Gray code O(n·2^{n-1}) cukup dicatat sebagai optimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa inklusi-eksklusi tidak hanya menghitung jumlah, tetapi juga mempercepat komputasi permanen matriks.</p>
  </details>

  <details>
  <summary><h3>D. Representasi Masalah Larangan sebagai Matching Sempurna Graf Bipartit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan derangemen dan matriks biner ke pencocokan sempurna (perfect matching) pada graf bipartit K_{n,n} \ M (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul kiri mewakili objek/orang, simpul kanan mewakili tempat/slot</li>
    <li>Sisi (i, j) ada tepat bila a_{i,j} = 1 (posisi diizinkan)</li>
    <li>Derangemen setara dengan jumlah matching sempurna pada K_{n,n} setelah satu matching penuh dihapus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu matching sempurna pada graf bipartit G = (X ∪ Y, E) dengan |X| = |Y| = n adalah himpunan n sisi disjoin. Banyaknya matching sempurna tepat sama dengan perm(A_G) di mana A_G adalah matriks bi-adjasensi G (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan graf bipartit: (1) gambarkan dua kolom simpul X dan Y masing-masing n buah, (2) gambar sisi terlarang putus-putus atau langsung hapus dari K_{n,n}, (3) terjemahkan derajat sisa tiap simpul ke syarat larangan matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada masalah derangemen n = 4, hapus sisi lurus (1,1'), (2,2'), (3,3'), (4,4') dari K_{4,4} sehingga diperoleh graf bipartit 3-reguler; banyak matching sempurnanya adalah D_4 = 9. Latihan: gambarkan graf bipartit bagi masalah ménages n = 3 (siklus 6 simpul) dan hitung matching sempurnanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian Teorema Hall atau algoritma Hopcroft-Karp; fokus pada hubungan pencacahan dengan permanen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan intuisi visual graf untuk memodelkan penugasan nyata di Bab 16.</p>
  </details>

  <details>
  <summary><h3>E. Batas Atas dan Bawah Sederhana pada Permanen Matriks Larangan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenalkan ketaksamaan praktis seperti batas Minc-Brégman untuk memperkirakan urutan besar jumlah penugasan sah tanpa menghitung eksak (van Lint & Wilson, 2001, Bab 11).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Brégman: perm(A) ≤ ∏_{i=1}^n (r_i!)^{1/r_i} dengan r_i jumlah angka 1 di baris ke-i</li>
    <li>Pengujian ketat batas Brégman pada matriks derangemen J_n − I_n</li>
    <li>Konsekuensi praktis bahwa batas atas sering sangat dekat dengan nilai eksak pada matriks teratur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks (0,1) berukuran n×n dengan jumlah baris r_i, ketaksamaan Brégman menjamin perm(A) ≤ ∏_{i=1}^n (r_i!)^{1/r_i}. Pada J_n − I_n dengan semua r_i = n − 1, diperoleh D_n ≤ (n − 1)!^{n/(n−1)} (van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan taksiran atas: (1) hitung banyaknya pilihan sah r_i di setiap baris, (2) hitung (r_i!)^{1/r_i} untuk masing-masing baris, (3) kalikan seluruh nilai tersebut lalu bandingkan dengan D_n atau M_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4 (r_i = 3): batas Brégman = (3!)^{4/3} = 6^{4/3} ≈ 10,90, dibandingkan nilai eksak D_4 = 9. Untuk ménages n = 4 (r_i = 2): batas = (2!)^{4/2} = 4, dibandingkan M_4 = 2. Latihan: hitung batas Brégman untuk J_5 − I_5 (D_5 = 44) dan ménages n = 5 (M_5 = 13).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan ketaksamaan sebagai alat cek kewajaran angka; pembuktian entropi Radhakrishnan tidak dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan jembatan kuat menuju aplikasi desain sistem dan evaluasi kasus nyata di Bab 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pemodelan Kasus Nyata: Tukar Kado, Penugasan, Kursi, dan Amplop Tertukar</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan soal cerita nyata menjadi model derangemen penuh, derangemen parsial, larangan terbatas m objek, atau polinomial benteng. Fokus terletak pada ketepatan identifikasi asumsi serta pencegahan salah tafsir aturan dunia nyata.</p>

  <details>
  <summary><h3>A. Tukar Kado (Secret Santa) Tanpa Pasangan Sendiri dan Tanpa Pasangan Rumah</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan aturan tukar kado Secret Santa baik versi dasar (tidak mengambil nama sendiri) maupun versi tambahan (tidak mengambil nama pasangan sendiri) (OEIS Foundation Inc., 2026).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Versi dasar n peserta: tepat sama dengan derangemen D_n</li>
    <li>Versi larangan ganda tanpa pasangan: bila ada m pasangan terlarang, pemodelan lewat polinomial benteng</li>
    <li>Distingsi antara Secret Santa satu siklus penuh (n−1)! versus sembarang derangemen D_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tukar kado n peserta yang hanya melarang penarikan nama sendiri memiliki tepat D_n susunan sah (OEIS Foundation Inc., 2026). Jika setiap orang juga membentuk pasangan tetap (n = 2m) dan dilarang menarik pasangan sendiri, papan larangan terdiri atas m blok persegi 2×2 disjoin dengan R_B(x) = (1 + 4x + 2x^2)^m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan tukar kado: (1) periksa apakah boleh terbentuk 2-siklus 'A memberi B, B memberi A', (2) bila ya gunakan D_n, bila dilarang gunakan hitungan siklus ≥ 3 dari Bab 9 Subbab D, (3) bila ada pasangan rumah tangga terlarang faktorkan papan 2×2 disjoin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada acara tukar kado 2 pasangan suami-istri (4 orang, m = 2 blok 2×2): R_B(x) = (1 + 4x + 2x^2)^2 = 1 + 8x + 20x^2 + 16x^3 + 4x^4. Jumlah susunan sah = 1·24 − 8·6 + 20·2 − 16·1 + 4·1 = 24 − 48 + 40 − 16 + 4 = 4 cara. Latihan: bandingkan hasil tersebut terhadap D_4 = 9 dan 3-siklus? Untuk 4 peserta tanpa 2-siklus jumlahnya tepat 6 buah 4-siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup batasan anggaran atau histori pertukaran multi-tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teorema faktorisasi papan Bab 10 pada kasus yang sangat akrab di masyarakat.</p>
  </details>

  <details>
  <summary><h3>B. Penyaluran Surat dan Amplop Tertukar dengan Syarat Khusus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan variasi klasik surat-amplop termasuk kasus sebagian surat sudah pasti benar atau sebagian salah secara bersyarat (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang semua surat salah amplop (derangemen penuh D_n/n!)</li>
    <li>Peluang tepat k surat masuk amplop benar (bilangan rencontres D_{n,k}/n!)</li>
    <li>Peluang bersyarat: jika surat pertama pasti benar, sisa surat mengikuti D_{n-1}/(n−1)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila k surat tertentu telah dikunci masuk ke amplop benarnya masing-masing, peluang sisa n − k surat semuanya salah adalah D_{n-k}/(n − k)!. Sebaliknya bila hanya diketahui 'minimal k benar' tanpa identitas suratnya, ruang sampel wajib disesuaikan (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian soal bersyarat: (1) pisahkan informasi 'surat berlabel tertentu benar' versus 'jumlah tak berlabel k surat benar', (2) hitung ruang sampel kejadian syarat B dan irisan A ∩ B, (3) evaluasi P(A | B) = |A ∩ B| / |B|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima surat dimasukkan acak ke lima amplop. Jika diketahui surat 1 dan 2 sudah benar, peluang ketiga surat lain semuanya salah = D_3/3! = 2/6 = 1/3. Namun jika hanya diketahui 'sedikitnya 2 surat benar', peluang tepat 2 benar = D_{5,2} / (D_{5,2} + D_{5,3} + D_{5,4} + D_{5,5}) = 20 / (20 + 10 + 0 + 1) = 20/31. Latihan: hitung peluang tepat 0 surat benar apabila diketahui surat 1 masuk ke amplop 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi ruang sampel diskrit tanpa teorema Bayes berparameter kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kewaspadaan perbedaan frasa di soal ujian mengenai tepat k vs tertentu vs minimal k.</p>
  </details>

  <details>
  <summary><h3>C. Penukaran Kursi Sesi Ujian dan Kelas dengan Blok Meja Tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan aturan pindah kursi peserta agar tidak duduk di kursi sesi pertama maupun kursi dalam kelompok awal yang sama (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus dasar: tiap peserta berpindah dari kursi bernomor i ke kursi j ≠ i (model D_n)</li>
    <li>Kasus blok: n kursi dibagi menjadi b meja masing-masing s kursi dengan larangan pindah ke meja sama</li>
    <li>Deteksi instan saat aturan tidak mungkin dipenuhi (misal satu meja berisi > n/2 peserta)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika peserta di meja terbesar berjumlah m_max > n/2, maka menurut prinsip sarang merpati mustahil semua peserta berpindah ke meja berbeda sehingga jumlah susunan sah sama dengan 0 (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi kelayakan: (1) hitung ukuran setiap meja larangan, (2) periksa kondisi perlu m_max ≤ n/2 sebelum menyusun rumus, (3) jika seluruh meja berukuran sama, gunakan faktorisasi papan blok atau fungsi pembangkit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam peserta duduk di 2 meja berisi masing-masing 3 orang. Pada sesi kedua tak seorang pun boleh kembali ke meja semula: semua 3 orang meja A wajib ke 3 kursi meja B (3! = 6 cara) dan sebaliknya (3! = 6 cara), sehingga total 36 cara. Latihan: hitung banyak cara bila 6 peserta duduk di 3 meja masing-masing 2 orang dan tiap orang dilarang duduk di meja asalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ukuran kelas kecil hingga menengah agar masih dapat diverifikasi manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip sarang merpati Buku 06 dengan pengecekan kelayakan model larangan.</p>
  </details>

  <details>
  <summary><h3>D. Penugasan Peer-Review Naskah dan Pemeriksaan Ujian Silang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun model distribusi koreksi silang di mana tidak seorang pun mengoreksi karyanya sendiri serta tiap karya diperiksa tepat r pengoreksi berbeda (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus r = 1 pengoreksi per naskah: tepat D_n skema penugasan</li>
    <li>Kasus r = 2 pengoreksi per naskah: matriks biner dua-per-baris-dan-kolom tanpa diagonal</li>
    <li>Pencegahan bias resiprokal (A memeriksa B sekaligus B memeriksa A)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada peer-review dengan r = 1 penilai per penulis dan larangan meninjau naskah sendiri, total skema valid adalah D_n. Bila evaluasi timbal-balik (2-siklus) juga dilarang demi independensi buta ganda, jumlahnya menyusut menjadi D_n^{(2)} (tanpa 1-siklus maupun 2-siklus) (van Lint & Wilson, 2001).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perancangan sistem review: (1) pastikan jumlah peserta n ≥ r + 1, (2) untuk r = 1 bebas timbal-balik hitung D_n, (3) untuk r = 1 bebas timbal-balik sekaligus bebas 2-siklus gunakan koefisien EGF Bab 9 Subbab D (n ≥ 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4 penulis (n = 4) dengan r = 1: jika 2-siklus diizinkan ada D_4 = 9 skema; jika 2-siklus dilarang hanya tersisa 6 skema (enam 4-siklus). Latihan: hitung banyak skema untuk n = 5 penulis jika peninjauan timbal-balik A ↔ B dilarang keras (gunakan partisi siklus tanpa 1 dan 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembobotan keahlian topik atau konflik kepentingan institusional ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung materi struktur siklus Bab 7 dan EGF Bab 9 pada manajemen editorial nyata.</p>
  </details>

  <details>
  <summary><h3>E. Masalah Penempatan Posisi Berbeda pada Jadwal Shift dan Tugas Proyek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan rotasi jadwal piket selama beberapa periode dengan syarat tidak ada pegawai mengulang pos yang sama dengan periode sebelumnya (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua periode berturut-turut: periode ke-2 adalah derangemen terhadap periode ke-1 (D_n cara)</li>
    <li>Tiga periode tanpa pengulangan pos sama sekali: setara persegi Latin tereduksi 3 × n</li>
    <li>Hubungan antara jumlah rotasi 3 periode dengan bilangan ménages M_n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila jadwal periode 1 ditetapkan id = (1, 2, …, n), maka jadwal periode 2 memiliki D_n pilihan. Jika periode 3 juga dilarang menyamai baik periode 1 maupun periode 2, maka untuk periode 2 tetap tertentu banyaknya pilihan periode 3 tepat bernilai perm(A) terhadap dua permutasi tersebut — dan bernilai M_n bila periode 2 berupa n-siklus tunggal (Brualdi, 2010; Kaplansky, 1943).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah merancang jadwal 3 shift: (1) kunci jadwal shift 1 sebagai urutan baku, (2) pilih shift 2 berbentuk pergeseran siklik (misal 2, 3, …, n, 1) agar papan larangan shift 3 seragam, (3) gunakan M_n untuk menghitung pilihan shift 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4 pegawai dan 3 shift tanpa seorang pun mengulang pos: bila shift 1 = (1,2,3,4) dan shift 2 = (2,3,4,1), maka pilihan shift 3 tepat M_4 = 2 (yakni 3,4,1,2 dan 4,1,2,3). Namun bila shift 2 = (2, 1, 4, 3) (dua 2-siklus), pegawai 1 dan 2 wajib mengisi pos {3, 4} (2! = 2 cara) sedangkan pegawai 3 dan 4 wajib mengisi pos {1, 2} (2! = 2 cara), sehingga terdapat 4 pilihan shift 3. Latihan: bandingkan hasil ini dengan total persegi Latin 3×4.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada 3 periode; eksistensi dan jumlah persegi Latin n×n penuh berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa struktur siklus shift ke-2 menentukan jumlah opsi shift ke-3 (2 vs 4).</p>
  </details>

  <details>
  <summary><h3>F. Uji Acak Topi, Kunci Loker, dan Pemeriksaan Ekspektasi Kecocokan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan rumus peluang D_n/n!, rencontres D_{n,k}/n!, dan ekspektasi E[X] = 1 dalam membedah soal cerita massal (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang tepat nol pemilik mendapat topi aslinya pada n = 10 atau n = 100 tetap ≈ 36,79%</li>
    <li>Rata-rata jumlah orang mendapat topi benar selalu tepat 1, berapa pun jumlah orang di ruangan</li>
    <li>Mengapa intuisi awam keliru mengira 100 orang hampir pasti nol yang cocok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penukaran acak seragam n barang berpemilik, peluang tak seorang pun menerima miliknya P(X = 0) ≈ e^{-1} ≈ 0,3679 dan rata-rata yang tepat menerima miliknya selalu E[X] = 1 (Rosen, 2019; Bóna, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menjawab soal intuisi massal: (1) periksa syarat seragam penuh di S_n, (2) nyatakan bahwa E[X] = 1 tidak mengecil maupun membesar terhadap n, (3) bedakan antara probabilitas 'minimal satu benar' (≈ 63,21%) dan 'semua benar' (1/n!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 50 kunci loker dicampur acak. Peluang tidak satu pun cocok mendekati 0,367879; peluang tepat 1 cocok juga ≈ 0,367879; peluang tepat 2 cocok ≈ e^{-1}/2! ≈ 0,183940; dan peluang semuanya cocok = 1/50! ≈ 3,3 × 10^{-65}. Latihan: hitung peluang tepat 3 pengunjung mengambil payung miliknya sendiri pada pesta berisi 20 orang memakai taksiran e^{-1}/k!.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai aproksimasi Poisson untuk k kecil dengan verifikasi syarat n besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan pemantapan intuisi peluang sebelum masuk ke algoritma komputasi di Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Algoritma Pembangkitan dan Pengujian Derangemen Acak Seragam</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan aspek komputasional terapan: bagaimana membangkitkan satu derangemen acak yang benar-benar seragam dari D(n) secara efisien tanpa bias. Analisis pembangkitan bilangan acak perangkat keras (PRNG/CSPRNG) tidak dibahas di luar asumsi sumber acak ideal.</p>

  <details>
  <summary><h3>A. Metode Penolakan (Rejection Sampling) Berbasis Fisher–Yates</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis algoritma paling sederhana untuk memperoleh derangemen acak seragam menggunakan pengacakan Fisher–Yates dan uji ulang (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah kerja: acak permutasi σ ∈ S_n memakai Fisher–Yates, tolak bila ada σ(i) = i, ulangi</li>
    <li>Bukti keseragaman sempurna: peluang tiap anggota D(n) terpilih sama yakni 1/D_n</li>
    <li>Harapan jumlah iterasi: n!/D_n → e ≈ 2,71828 sehingga waktu rata-rata tetap linear O(n)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rejection sampling atas pengacakan seragam S_n selalu menghasilkan distribusi tepat seragam pada D(n) dengan rata-rata percobaan E[T] = n!/D_n ≈ e ≈ 2,71828 dan varians geometris terbatas (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pseudokode konseptual: (1) lakukan Fisher–Yates shuffle pada array A[1..n], (2) pindai apakah ada i dengan A[i] == i, (3) bila tidak ada kembalikan A, bila ada ulangi dari langkah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 100, rata-rata dibutuhkan sekitar 2,72 kali pengacakan hingga lolos tanpa titik tetap. Peluang butuh lebih dari 10 kali percobaan hanyalah (1 − 1/e)^{10} ≈ 0,0104 (sekitar 1%). Latihan: hitung peluang rejection sampling selesai tepat pada percobaan ke-3 untuk n besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyoroti bahwa meskipun rata-rata O(n), waktu kasus terburuk tidak berbatas secara deterministik (unbounded worst-case).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung memanfaatkan hasil konvergensi D_n/n! → e^{-1} dari Bab 5.</p>
  </details>

  <details>
  <summary><h3>B. Kekeliruan Algoritma Naif 'Tukar Elemen Bila Sama' dan Bias Distribusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara matematis mengapa trik perbaikan lokal (swap dengan elemen berikutnya bila A[i] = i) gagal menghasilkan derangemen seragam (Bóna, 2017, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa perbaikan pasca-shuffle merusak simetri probabilitas D(n)</li>
    <li>Uji nyata pada n = 3: hanya ada 2 derangemen sah, tetapi algoritma perbaikan mudah menghasilkan rasio 4:2 bukan 3:3</li>
    <li>Cara mendeteksi bias memakai tabel frekuensi seluruh permutasi keluaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu pembangkit disebut seragam (uniform) jika dan hanya jika P(output = σ) = 1/D_n untuk setiap σ ∈ D(n). Algoritma naif penukaran pasca-titik-tetap melanggar syarat ini pada hampir semua n ≥ 3 (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembuktian bias pada n = 3: (1) jalankan logika 'acak 1..6 permutasi, jika posisi i cocok tukar dengan (i mod 3)+1', (2) petakan tiap 6 permutasi awal ke keluaran akhirnya, (3) hitung apakah dua derangemen (2,3,1) dan (3,1,2) muncul masing-masing tepat 3 kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal aturan: mulai dari hasil Fisher–Yates, bila A[1]=1 tukar A[1],A[2]; lalu bila A[2]=2 tukar A[2],A[3]; lalu bila A[3]=3 tukar A[3],A[1]. Peta keenam masukan: 123→231, 132→213→(X), 213→231, 231→231, 312→312, 321→312! Lihat hasilnya: empat keluaran jadi 231 dan dua jadi 312 (rasio 2:1 alih-alih 1:1!). Latihan: buktikan pula mengapa algoritma 'acak satu demi satu dengan membuang i' dapat macet di indeks terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai peringatan keamanan/keadilan terutama pada aplikasi undian atau kriptografi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan pentingnya pembuktian keseragaman matematis di balik setiap algoritma kombinatorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan pernah memakai heuristik 'tukar saja kalau bentrok' untuk undian Secret Santa daring karena peserta tertentu menjadi lebih sering berpasangan.</p>
  </details>

  <details>
  <summary><h3>C. Perbedaan Algoritma Sattolo (Hanya n-Siklus) dan Derangemen Umum</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan keluaran algoritma Sattolo (khusus siklus tunggal panjang n) dari pembangkitan seragam seluruh D(n) (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme Sattolo: tukar i dengan indeks acak j ∈ {1, …, i−1} (tidak termasuk i sendiri)</li>
    <li>Ukuran ruang sampel keluaran Sattolo hanyalah (n−1)!, bukan D_n</li>
    <li>Alasan Sattolo selalu gagal menghasilkan derangemen dengan ≥ 2 siklus disjoin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Sattolo memilih secara seragam dari kelas n-siklus berjumlah (n−1)!. Karena (n−1)!/D_n ≈ e/(n−1) → 0, Sattolo melewatkan hampir seluruh derangemen pada n besar (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pembeda: (1) cek apakah batas atas pemilihan indeks j adalah i−1 (Sattolo) atau i (Fisher–Yates), (2) periksa apakah keluaran selalu satu siklus tunggal, (3) simpulkan apakah proyek membutuhkan siklus tunggal (Sattolo) atau derangemen umum (rejection / MPP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 4, Sattolo hanya dapat menghasilkan 3! = 6 derangemen bertipe 4-siklus dan sama sekali tidak pernah mengeluarkan tiga produk dua-siklus (2143, 3412, 4321). Latihan: hitung persentase ruang D(n) yang hilang bila Sattolo dipakai untuk n = 5 dan n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Sattolo justru ideal apabila aplikasi memang mengharuskan tepat satu rantai penuh tanpa sub-lingkaran tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung struktur tipe siklus Bab 7 dengan pilihan algoritma produksi.</p>
  </details>

  <details>
  <summary><h3>D. Algoritma In-Place Martínez–Panholzer–Prodinger (2008)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami garis besar algoritma MPP (2008) yang membangkitkan derangemen acak seragam secara in-place dengan kompleksitas ekspektasi linear O(n) (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide utama: memanfaatkan rekurens orde dua D_n = (n−1)(D_{n-1} + D_{n-2}) sebagai aturan probabilitas</li>
    <li>Peluang menutup 2-siklus pada langkah ukuran u adalah (u−1)D_{u-2} / D_u</li>
    <li>Peluang mempertahankan elemen ke dalam siklus panjang ≥ 3 adalah 1 − peluang 2-siklus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan teorema Martínez, Panholzer, & Prodinger (2008, ANALCO), dengan menandai elemen yang sudah ditugaskan dan memutuskan probabilitas penutupan 2-siklus lewat rasio (u−1)D_{u-2}/D_u, derangemen acak seragam dihasilkan in-place dalam waktu ekspektasi linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis besar prosedur: (1) inisialisasi array A = [1..n] dan penghitung elemen belum ditandai u = n, (2) iterasi dari i = n turun, bila elemen belum ditandai pilih pasangan j acak di antara yang tersisa lalu tukar, (3) lempar koin dengan peluang p = (u−1)D_{u-2}/D_u untuk langsung menandai j dan mengurangi u sebesar 2, atau membiarkan j tetap aktif dan mengurangi u sebesar 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 4 saat memulai dengan u = 4: peluang langsung menutup 2-siklus ialah (3·D_2)/D_4 = (3·1)/9 = 1/3, tepat sesuai fakta bahwa 3 dari 9 derangemen S_4 memiliki 4 di dalam 2-siklus! Latihan: hitung probabilitas penutupan 2-siklus pada langkah pertama untuk u = 5 dan u = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat bukti lengkap analisis singularitas atau kode bahasa C/Python siap produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan rekurens orde dua Bab 4 dan blok siklus Bab 8 langsung menjadi algoritma modern.</p>
  </details>

  <details>
  <summary><h3>E. Pengujian Keseragaman dan Verifikasi Sifat Derangemen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang uji otomatis sederhana untuk memvalidasi implementasi derangemen pada n kecil maupun sedang (Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian mutlak: panjang sama, merupakan permutasi [n], dan nol indeks dengan A[i] = i</li>
    <li>Uji distribusi frekuensi chi-square untuk n = 4 (D_4 = 9 kelas sama besar)</li>
    <li>Pengecekan rasio empiris keberadaan 2-siklus terhadap ekspektasi teoritis 1/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada derangemen acak seragam D(n), rata-rata jumlah 2-siklus mendekati 1/2 untuk n besar (karena peluang i dan j saling bertukar adalah D_{n-2}/D_n ≈ 1/(n(n−1)), dikali C(n,2) pasangan menjadi ≈ 1/2) (Bóna, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa pengujian: (1) uji 10.000 sampel untuk invarian titik tetap = 0, (2) pada n = 4 hitung frekuensi tiap 9 derangemen lalu bandingkan dengan ekspektasi 10.000/9 ≈ 1.111, (3) pada n besar periksa rata-rata jumlah siklus mendekati H_n − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari 9.000 kali eksekusi pada n = 4 muncul tiga permutasi berjenis (1 2)(3 4) sebanyak 1.500 kali masing-masing (total 4.500 alih-alih 3.000), algoritma terbukti bias. Latihan: susun ekspektasi jumlah kemunculan enam 4-siklus dan tiga pasang 2-siklus dalam 1.800 sampel acak seragam D(4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian statistik NIST atau uji keacakan kriptografis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan verifikasi numerik menyeluruh sebelum menelaah jebakan konseptual di Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Jebakan Konseptual dan Analisis Kesalahan Umum pada Penghitungan Terlarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara sistematis lima miskonsepsi paling sering muncul pada pembelajaran derangemen dan prinsip inklusi-eksklusi — masing-masing disertai contoh tandingan konkret serta prosedur koreksi agar kesalahan dapat dikenali sejak dini.</p>

  <details>
  <summary><h3>A. Jebakan Menyamakan Derangemen dengan Faktorial atau (n − 1)!</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dan mematahkan anggapan salah bahwa menghapus 1 opsi di tiap posisi menghasilkan (n−1)^n atau (n−1)! (Brualdi, 2010, Bab 6).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan (n−1)^n gagal: mengabaikan syarat injektif (tidak boleh dua objek memilih tempat sama)</li>
    <li>Alasan (n−1)! gagal: hanya benar kebetulan untuk n = 1, 2, 3 lalu melenceng jauh mulai n = 4</li>
    <li>Tabel perbandingan (n−1)!, D_n, dan (n−1)^n dari n = 1 sampai n = 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksamaan ketat berlaku mulai n ≥ 4: (n−1)! &lt; D_n &lt; (n−1)^n &lt; n!. Pada n = 4 nilainya adalah 6 &lt; 9 &lt; 24 &lt; 81 (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi saat melihat jawaban (n−1)!: (1) uji pada n = 4 apakah hasilnya 6 atau 9, (2) tanyakan apakah pilihan elemen ke-2 berubah tergantung apakah elemen ke-1 memilih 2 atau memilih selain 2, (3) alihkan ke model rekurens atau PIE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 5: (5−1)! = 24 padahal D_5 = 44 (selisih 20 kasus!), sedangkan (5−1)^5 = 1024 jauh melampaui bahkan 5! = 120. Latihan: identifikasi alasan mengapa n = 3 memberi ilusi (3−1)! = D_3 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan rumus tebakan klasik terhadap derangemen murni.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kewaspadaan pemula dari Bab 1 dan Bab 2 menggunakan contoh tandingan tegas.</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan Tanda Bergantian dan Penghentian Dini pada Sigma PIE</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kekeliruan tanda minus/plus pada suku inklusi-eksklusi serta bahaya menghentikan penjumlahan sebelum k = n (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan tanda (−1)^k atau tertukarnya urutan mulai k = 0 vs k = 1</li>
    <li>Kasus 'keluar batas bawah negatif' atau 'melebihi n!' sebagai indikator alarm cepat</li>
    <li>Prosedur audit tanda untuk suku terakhir k = n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk komplemen PIE selalu dimulai dengan tanda positif (+|U|), lalu negatif (−S_1), positif (+S_2), hingga (−1)^n S_n. Nilai akhir selalu wajib memenuhi 0 ≤ hasil ≤ |U| (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit tanda: (1) pastikan k = 0 bertanda +, (2) pastikan seluruh k ganjil bertanda − dan k genap bertanda +, (3) lakukan cek batas 0 ≤ hasil ≤ |U| sebelum menyerahkan jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang siswa menghitung D_4 = 24 − 24 + 12 − 4 = 8 karena berhenti di k = 3 dan lupa suku terakhir +(−1)^4·1 = +1. Alarm paritas dari Bab 7 langsung mendeteksinya: karena n = 4 genap, D_4 wajib ganjil, sehingga 8 pasti keliru! Latihan: perbaiki kesalahan tanda pada klaim salah Sur(4, 3) = 81 − 48 + 3 = 36.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada deteksi kesalahan tanda manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat paritas Bab 7 sebagai pengaman otomatis kesalahan aljabar Bab 3.</p>
  </details>

  <details>
  <summary><h3>C. Tertukar antara 'Tepat k Tetap', 'Minimal k Tetap', dan 'k Tertentu Tetap'</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilah tiga frasa soal yang sering tertukar karena sama-sama memakai bilangan k (Riordan, 1958, Bab 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>'k objek tertentu tetap': objek sudah ditunjuk sehingga hasilnya (n − k)!</li>
    <li>'Tepat k objek tetap': objek dipilih dulu lalu sisanya derangemen sehingga C(n, k) D_{n-k}</li>
    <li>'Minimal k objek tetap': jumlah ∑_{j=k}^n C(n, j) D_{n-j}, BUKAN C(n, k)(n−k)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksetaraan berlaku untuk 1 ≤ k ≤ n−2: (n−k)! &lt; C(n, k) D_{n-k} &lt; ∑_{j=k}^n C(n, j) D_{n-j} &lt; C(n, k)(n−k)! (Riordan, 1958). Ketidaksetaraan terakhir menunjukkan besarnya hitung ganda bila C(n,k)(n−k)! dipakai sebagai 'minimal k'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan soal: (1) garis bawahi kata kunci 'tertentu', 'tepat', atau 'paling sedikit', (2) cocokkan dengan rumus dari ketiga kelas berbeda di atas, (3) verifikasi bahwa nilai 'minimal k' tidak melampaui n!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 4, k = 1: (a) 'objek 1 tetap' = 3! = 6; (b) 'tepat 1 tetap' = C(4,1)D_3 = 8; (c) 'minimal 1 tetap' = 4! − D_4 = 24 − 9 = 15; (d) tebakan keliru C(4,1)·3! = 24 (hitung ganda parah!). Latihan: hitung keempat nilai yang sama bagi n = 5, k = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada tiga frasa klasik di atas untuk titik tetap tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman langsung dari Bab 6 dan Bab 16 Subbab B.</p>
  </details>

  <details>
  <summary><h3>D. Salah Mengaplikasikan Rumus Pembulatan pada n = 0 atau n Terlalu Besar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan batas domain n ≥ 1 dan bahaya presisi floating-point ketika menghitung ⌊n!/e + 1/2⌋ di komputer/kalkulator (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan rumus di n = 0 karena ⌊1/e + 1/2⌋ = 0 ≠ 1</li>
    <li>Keterbatasan presisi IEEE-754 double (53 bit) saat n ≥ 19 di mana n! melampaui 10^{16}</li>
    <li>Solusi aman untuk n besar: gunakan aritmetika integer murni via rekurens orde satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus D_n = ⌊n!/e + 1/2⌋ valid secara eksak di ℝ untuk setiap n ≥ 1, tetapi hanya valid secara komputasional pada floating-point 64-bit selama n! dapat direpresentasikan eksak hingga sekitar n ≤ 18 (Graham, Knuth, & Patashnik, 1994).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman evaluasi: (1) tangani n = 0 secara terpisah sebagai konstanta 1, (2) untuk perhitungan manual n ≤ 10 gunakan ⌊n!/e + 1/2⌋ dengan minimal 8 digit e, (3) untuk kode program n ≥ 15 wajib gunakan rekurens bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 0, kalkulator menghasilkan 0,867879 sehingga floor bernilai 0 padahal D_0 = 1. Pada n = 15, nilai eksak 15! = 1.307.674.368.000 membutuhkan minimal 13 digit signifikan agar digit satuannya tak bergeser oleh pembulatan e. Latihan: cek berapa digit desimal e yang dibutuhkan agar ⌊8!/e + 1/2⌋ tepat sama dengan 14833.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pustaka big-float eksternal seperti MPFR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga agar rumus elegan Bab 5 tidak salah dipakai pada kode komputer atau kasus batas.</p>
  </details>

  <details>
  <summary><h3>E. Kekeliruan Faktorisasi Papan Benteng yang Masih Berbagi Garis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesalahan umum saat membagi papan terlarang menjadi subpapan disjoin padahal masih ada satu baris atau kolom yang dipakai bersama (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak faktorisasi R_{B_1∪B_2}(x) = R_{B_1}(x) R_{B_2}(x) adalah baris dan kolom saling lepas total</li>
    <li>Contoh tandingan papan huruf L berisi 3 kotak {(1,1),(1,2),(2,1)}</li>
    <li>Cara memperbaiki dengan ekspansi kotak persimpangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua kotak terlarang berbagi indeks baris yang sama atau indeks kolom yang sama, maka keduanya tidak boleh dipisahkan ke blok berbeda karena penempatan benteng di satu kotak langsung membatalkan kotak lain (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji bebas tumpang tindih sebelum mengalikan polinomial: (1) tuliskan himpunan indeks baris R(B_1), R(B_2) dan kolom C(B_1), C(B_2), (2) periksa R(B_1) ∩ R(B_2) = ∅ DAN C(B_1) ∩ C(B_2) = ∅, (3) bila salah satu tidak kosong gunakan ekspansi c = kotak simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada papan L = {(1,1),(1,2),(2,1)}, jika dipisah keliru jadi {(1,1),(1,2)} dan {(2,1)} akan memberi (1+2x)(1+x) = 1+3x+2x^2, padahal r_2 sebenarnya hanyalah 1 yakni pasangan {(1,2),(2,1)} → R_L(x) = 1 + 3x + x^2! Latihan: identifikasi pemisahan salah pada papan jalur P_4 dan hitung nilai R_{P_4}(x) yang benar.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup bab kesalahan dengan audit papan benteng sebagai pelengkap Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan berantai pada soal studi kasus terpadu di Bab 19.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Terpadu dan Soal Latihan Sintesis Lintas Teknik</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan rangkaian studi kasus terpadu yang mengharuskan pembaca memilih dan memadukan derangemen, incontri/rencontres, polinomial benteng, rekurens, serta prinsip inklusi-eksklusi secara fleksibel tanpa petunjuk metode langsung.</p>

  <details>
  <summary><h3>A. Studi Kasus 1: Penjadwalan Penguji Sidang Lintas Departemen</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan model penugasan 6 penguji lintas dua departemen yang menggabungkan derangemen parsial dan larangan blok (Brualdi, 2010, Bab 7).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga penguji dari Dept A dan tiga dari Dept B masing-masing menguji satu mahasiswa</li>
    <li>Larangan ganda: tak ada penguji menilai bimbingan sendiri dan tak ada mahasiswa dinilai departemen asalnya</li>
    <li>Reduksi menjadi dua subpapan 3×3 bebas larangan diagonal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua syarat larangan berinteraksi (bukan satu blok saja), pisahkan terlebih dahulu syarat global (lintas departemen) sehingga tiap departemen memetakan penuh ke departemen lawan, lalu periksa apakah masih tersisa larangan internal (Brualdi, 2010).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyelesaian: (1) pastikan apakah 'bimbingan sendiri' otomatis sudah dicegah oleh syarat lintas departemen, (2) bila ya maka setiap himpunan bebas penuh sebesar 3! × 3! = 36 cara, (3) tambahkan bila ada konflik tambahan tertentu (misal penguji 1 tak boleh menilai mahasiswa 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ditambah syarat satu konflik (penguji 1 ≠ mahasiswa 4), maka subpapan Dept A → mahasiswa Dept B menjadi 3! − 2! = 4 cara, sehingga total 4 × 6 = 24 cara. Latihan: hitung total penjadwalan bila terdapat dua konflik tak sebaris-sekolom di antara penguji A dan mahasiswa B.</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi ukuran kasus pada 6×6 agar seluruh pengecekan tetap transparan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kepekaan pembaca membedakan syarat larangan yang saling tumpang tindih versus saling bebas.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Audit Soal Olimpiade Gabungan Derangemen dan Inklusi-Eksklusi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah kompetisi yang menggabungkan bilangan rencontres, keterbagian, serta larangan posisi bertingkat (Stanley, 2011, Bab 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tipe soal: permutasi pada S_6 dengan tepat 1 titik tetap dan elemen 1 tidak boleh di posisi 2</li>
    <li>Pemisahan kasus berdasarkan apakah titik tetapnya adalah elemen 1 atau elemen lain</li>
    <li>Penggunaan bilangan rencontres D_{5,0} dan papan benteng kecil 5×5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah derangemen dengan larangan ekstra pada satu pasangan (i, j) umumnya diselesaikan dengan mengurangkan kasus terlarang ekstra menggunakan pemetaan/rekurens, atau membagi kasus terhadap letak elemen khusus (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kerja solusi: (1) pecah kasus atas identitas satu-satunya titik tetap k: kasus k = 1 (sisa 5 elemen bebas dari 1→2 secara otomatis!) dan kasus k ∈ {2,3,4,5,6}, (2) pada kasus k = 1 hitung D_5 = 44, (3) pada kasus k = 2 sisa {1,3,4,5,6} tak lagi terhalang posisi 2 sehingga hitung D_5 = 44, (4) pada k ∈ {3,4,5,6} gunakan sifat simetri bahwa 1 tidak boleh di posisi 1 maupun posisi 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kita hitung total derangemen S_6 dengan σ(1) ≠ 2 menggunakan simetri: dari D_6 = 265 derangemen, posisi citra 1 terbagi rata pada {2,3,4,5,6}, sehingga tepat 265/5 = 53 memiliki σ(1) = 2 dan 212 memiliki σ(1) ≠ 2! Latihan: selesaikan secara lengkap jumlah permutasi di S_6 dengan tepat 1 titik tetap dan σ(1) ≠ 2 memakai pembagian kasus di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi pemecahan masalah; tidak melampirkan bank soal olimpiade eksternal panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kombinasi cerdas simetri, rencontres Bab 6, dan larangan ekstra.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Kombinasi Surjeksi dan Derangemen pada Distribusi Kunci</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan masalah penugasan dua lapis yang menyatukan surjeksi (Bab 12) dan derangemen (Bab 3) dalam satu skenario (Rosen, 2019, Bab 8).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario: 6 berkas berlabel dikirim ke 4 petugas berbeda sehingga setiap petugas menerima minimal 1 berkas</li>
    <li>Ditambah aturan: empat berkas pertama masing-masing memiliki pemilik awal dan tak boleh diterima pemilik awalnya</li>
    <li>Strategi inklusi-eksklusi gabungan dua keluarga sifat (A_i kosong, B_j salah pemilik)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila terdapat dua jenis sifat buruk A = {A_1, …, A_n} (wadah kosong) dan B = {B_1, …, B_m} (objek salah tempat), prinsip inklusi-eksklusi berlaku langsung atas seluruh keluarga gabungan A ∪ B berukuran n + m (Rosen, 2019).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah merumuskan irisan campuran: (1) pilih k wadah kosong dari n, (2) pilih r objek yang dipaksa masuk ke wadah pemiliknya (pastikan pemiliknya tidak termasuk k wadah kosong!), (3) susun sisa objek bebas ke n − k wadah yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus lebih ringkas 3 berkas ke 3 petugas (masing-masing 1 berkas, pemilik tak menerima miliknya): surjeksi 3→3 sekaligus derangemen menyusut menjadi D_3 = 2. Untuk 4 berkas ke 3 petugas (pemilik 1,2,3 dilarang mendapat berkas 1,2,3, berkas 4 bebas): gunakan irisan campuran atas A_1,A_2,A_3 dan B_1,B_2,B_3. Latihan: uraikan seluruh suku |A_i|, |B_j|, |A_i ∩ B_j| (untuk i ≠ j) pada kasus 4 berkas ke 3 petugas hingga memperoleh hasil bulat positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga ukuran contoh kecil agar irisan campuran dapat diperiksa satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan secara penuh konsep Bab 3 dan Bab 12 dalam satu masalah terpadu.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Perbandingan Eksak vs Asimtotik pada Simulasi Risiko Kolisi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung risiko sedikitnya satu kecocokan acak (event komplemen derangemen) dan membandingkannya dengan risiko dua larangan ménages dalam evaluasi desain sistem (Kaplansky & Riordan, 1946).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario: acak ulang PIN/ID sementara untuk 8, 12, dan 20 pengguna</li>
    <li>Perhitungan peluang eksak tidak ada kolisi identitas untuk n = 8 (D_8/8!)</li>
    <li>Batas perbandingan dengan dua permutasi larangan sekaligus (≈ e^{-2} ≈ 13,5%)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem yang merotasi n pengenal unik tanpa izin kembali ke ID sesi sebelumnya, peluang pengacakan acak lolos sekaligus sebesar D_n/n! ≈ 0,3679 (dan rata-rata 2,72 kali percobaan bila diulang). Bila dilarang kembali ke 2 sesi sebelumnya, peluang lolos turun menjadi mendekati e^{-2} ≈ 0,1353 (rata-rata ≈ 7,39 kali percobaan) (Kaplansky & Riordan, 1946; Martínez, Panholzer, & Prodinger, 2008).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis risiko: (1) hitung jumlah percobaan acak rata-rata = 1/p, (2) bandingkan dengan batas toleransi waktu sistem, (3) putuskan kapan rejection sampling cukup atau kapan pembangkit terstruktur MPP (Bab 17) diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 8, D_8/8! = 14833/40320 ≈ 0,367882 (sudah sama dengan e^{-1} hingga 5 digit desimal!). Untuk 3 sesi larangan berturut-turut, heuristik e^{-3} ≈ 0,0498 berarti sekitar 20 kali percobaan acak rata-rata. Latihan: hitung peluang lolos acak dalam maksimal 5 kali percobaan apabila dipakai 2 syarat larangan (ménages).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi pemodelan pada pengacakan uniform ideal tanpa bias perangkat keras.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara strategis teori asimtotik Bab 5, Bab 11, dan algoritma Bab 17.</p>
  </details>

  <details>
  <summary><h3>E. Latihan Sintesis Berjenjang: Dari Pengecekan Dasar hingga Bukti Analitis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan paket soal evaluasi mandiri lintas bab dengan tingkat kesulitan menanjak dari komputasi langsung hingga pembuktian umum (Bóna, 2017; Stanley, 2011).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tier 1 (Komputasi): menghitung D_6, D_{7,2}, dan M_5 secara tepat</li>
    <li>Tier 2 (Pemodelan): merancang polinomial benteng papan 4×4 asimetris</li>
    <li>Tier 3 (Pembuktian): membuktikan identitas baru melibatkan subfaktorial dan totien Euler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan penuh atas materi buku ini diukur melalui kemampuan memilih metode terpendek di antara: enumerasi/simetri, PIE langsung, rekurens, EGF, polinomial benteng, dan permanen matriks (Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan mengerjakan latihan sintesis: (1) tentukan terlebih dahulu apakah jawaban dapat dicek dengan uji batas 0 ≤ hasil ≤ n!, (2) pilih satu metode utama dan satu metode verifikasi independen, (3) tuliskan secara eksplisit asumsi label dan batas ruang sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Soal Sintesis 1: buktikan bahwa untuk n ≥ 2 berlaku D_n + D_{n-1} = Q_n (tanpa suksesi naik) tanpa menggunakan EGF. Soal Sintesis 2: hitung banyak permutasi pada S_5 dengan tepat 1 titik tetap dan tidak memuat 2-siklus. Soal Sintesis 3: evaluasi jumlah ∑_{d|30} μ(d) · (30/d) dan verifikasi hasilnya sama dengan φ(30) = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kunci jawaban panjang di dalam Blueprint agar struktur tetap berupa cetak biru buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat ukur akhir ketercapaian tujuan belajar dari Bab 1 sampai Bab 18.</p>
  </details>

  <details>
  <summary><h3>F. Peta Jalan Lanjutan Menuju Materi Berikutnya dalam Rumpun Matematika Diskrit</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kompetensi yang sudah tuntas di Buku 10 serta memetakan batas transisi menuju Buku 11 (Bijeksi) dan rumpun berikutnya (Rekursi dan Fungsi Pembangkit) (van Lint & Wilson, 2001).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan tiga pilar yang telah dikuasai: derangemen & rencontres, polinomial benteng & ménages, serta aplikasi PIE lintas topik</li>
    <li>Daftar pustaka utama yang terverifikasi sebagai rujukan penulisan naskah final</li>
    <li>Arah pengembangan ke Buku 11 (pembuktian bijektif umum) dan Buku 16 (fungsi pembangkit formal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 10 melengkapi poros utama inklusi-eksklusi setelah Buku 09 (prinsip dasar) dan sebelum Buku 11 (bijeksi dan bukti kombinatorial umum). Pembahasan fungsi pembangkit lanjutan serta poset/inversi Möbius abstrak dirujuk secara penuh ke buku yang relevan (van Lint & Wilson, 2001; Stanley, 2011).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penutup sebelum produksi naskah: (1) pastikan semua notasi (D_n, D_{n,k}, M_n, R_B(x), S(m,n), φ(n), μ(d), perm(A)) konsisten di seluruh bab, (2) verifikasi ulang setiap tabel angka kecil terhadap OEIS A000166, (3) selaraskan batas cakupan agar tidak mengulang pembuktian dari Buku 07–09.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daftar rujukan inti untuk penulisan naskah akhir mencakup Montmort (1708, 1713), Euler (1753), Touchard (1934), Kaplansky (1943), Riordan (1958), Graham–Knuth–Patashnik (1994), van Lint & Wilson (2001), Benjamin & Quinn (2003), Martínez–Panholzer–Prodinger (2008), Brualdi (2010), Stanley (2011), Bóna (2017), Rosen (2019), serta OEIS A000166. Latihan: petakan masing-masing dari 19 bab ke minimal dua referensi utama di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup navigasional cetak biru tanpa menambah teorema atau contoh hitungan baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 19 bab Blueprint Buku 10 sekaligus menyiapkan kesinambungan seri Matematika Diskrit.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Benjamin, A. T., &amp; Quinn, J. J. (2003). <em>Proofs That Really Count: The Art of Combinatorial Proof</em>. Mathematical Association of America.</li>
<li>Bóna, M. (2017). <em>A Walk Through Combinatorics: An Introduction to Enumeration and Graph Theory</em> (4th ed.). World Scientific. ISBN 978-9-81314-884-0.</li>
<li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed.). Pearson Education. ISBN 978-0-13-602040-0.</li>
<li>Euler, L. (1753; dipresentasikan 1751). Calcul de la probabilité dans le jeu de rencontre. <em>Mémoires de l'Académie des sciences de Berlin</em>, 7, 255–270.</li>
<li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (2nd ed.). Addison-Wesley. ISBN 978-0-201-55802-9.</li>
<li>Kaplansky, I. (1943). Solution of the "problème des ménages". <em>Bulletin of the American Mathematical Society</em>, 49, 784–785.</li>
<li>Kaplansky, I., &amp; Riordan, J. (1946). The problème des ménages. <em>Scripta Mathematica</em>, 12, 113–124.</li>
<li>Martínez, C., Panholzer, A., &amp; Prodinger, H. (2008). Generating Random Derangements. <em>Proceedings of the Fifth Workshop on Analytic Algorithmics and Combinatorics (ANALCO)</em>, hlm. 234–240. DOI: 10.1137/1.9781611972986.7.</li>
<li>Montmort, P. R. de (1708; ed. ke-2 1713). <em>Essay d'analyse sur les jeux de hazard</em>. Paris: Jacque Quillau.</li>
<li>OEIS Foundation Inc. (2026). <em>Sequence A000166: Subfactorial or rencontres numbers, or derangements</em>. URL: https://oeis.org/A000166.</li>
<li>Riordan, J. (1958). <em>An Introduction to Combinatorial Analysis</em>. John Wiley &amp; Sons.</li>
<li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-260-09199-1.</li>
<li>Stanley, R. P. (2011). <em>Enumerative Combinatorics, Volume 1</em> (2nd ed.). Cambridge University Press.</li>
<li>van Lint, J. H., &amp; Wilson, R. M. (2001). <em>A Course in Combinatorics</em> (2nd ed.). Cambridge University Press. ISBN 978-0-521-80340-3.</li>
</ol>
