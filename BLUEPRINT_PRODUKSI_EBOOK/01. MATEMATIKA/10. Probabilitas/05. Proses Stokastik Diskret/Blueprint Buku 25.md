<h1>Random Walk Diskret dan Masalah Penghancuran</h1>

<h2>Daftar Bab Buku 25</h2>
<p><strong>Batas Cakupan:</strong> random walk diskret, masalah penghancuran, dan waktu serapan. Rantai Markov umum menjadi milik Buku 23-24, fungsi pembangkit sebagai alatnya menjadi milik Buku 16, proses percabangan menjadi milik Buku 27.</p>
<ol>
<li>Bab 1: Gagasan jalan acak</li>
<li>Bab 2: Jalan acak simetris</li>
<li>Bab 3: Posisi setelah n langkah</li>
<li>Bab 4: Harapan dan varian posisi</li>
<li>Bab 5: Peluang kembali ke titik awal</li>
<li>Bab 6: Masalah penghancuran penjudi</li>
<li>Bab 7: Peluang mencapai batas atas</li>
<li>Bab 8: Waktu serapan rata-rata</li>
<li>Bab 9: Jalan acak dengan batas menyerap</li>
<li>Bab 10: Jalan acak dengan batas memantul</li>
<li>Bab 11: Fungsi pembangkit pada jalan acak</li>
<li>Bab 12: Kesalahan umum jalan acak</li>
<li>Bab 13: Latihan posisi setelah n langkah</li>
<li>Bab 14: Latihan penghancuran</li>
<li>Bab 15: Soal cerita modal pedagang kecil</li>
<li>Bab 16: Menaksir peluang bangkrut</li>
<li>Bab 17: Jalan acak dan model terapan</li>
<li>Bab 18: Kajian kasus permainan lempar koin berhadiah</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan jalan acak</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan jalan acak diskret satu dimensi S_n = S_0 + X_1 + ... + X_n sebagai penjumlahan langkah acak saling bebas bernilai +1 atau -1.</p>
<details>
<summary><h3>A. Langkah naik atau turun</h3></summary>
<p><strong>Catatan:</strong> Memahami definisi langkah Bernoulli tergeser X_i in {+1, -1} dengan P(X_i = +1) = p dan P(X_i = -1) = q = 1 - p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan posisi S_n dari urutan langkah X_1 sampai X_n dan memeriksa syarat p + q = 1.</p>
<h4>Poin bahasan</h4><p>S_n = S_0 + sum_{i=1}^n X_i; X_i i.i.d. dengan P(+1) = p, P(-1) = q = 1 - p.</p>
<h4>Definisi &amp; notasi</h4><p>Jalan acak bersifat tak bermemori: langkah berikutnya X_{n+1} tidak bergantung pada lintasan masa lalu S_0, ..., S_n.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat titik awal S_0; (2) tentukan p dan q = 1 - p; (3) jumlahkan k langkah naik (+1) dan (n - k) langkah turun (-1).</p>
<h4>Contoh &amp; latihan</h4><p>Mulai dari S_0 = 0 dengan urutan langkah (+1, +1, -1, +1, -1): posisi berturut-turut adalah S_1 = 1, S_2 = 2, S_3 = 1, S_4 = 2, S_5 = 1. Terdapat k = 3 naik dan 2 turun, sehingga S_5 = 3 - 2 = 1. Latihan: Jika S_0 = 5 dan dalam 6 langkah terjadi 2 langkah naik dan 4 turun, berapa S_6? Kunci: 5 + (2 - 4) = 3.</p>
<h4>Batas Cakupan</h4><p>Konstruksi dasar jalan acak 1D.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju contoh kasus lintasan 3 langkah di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan nilai awal S_0 saat menghitung posisi akhir S_n.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Mendaftar seluruh 2^3 = 8 lintasan jalan acak 3 langkah dari S_0 = 0 beserta peluang masing-masing saat p = 0,6 dan q = 0,4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung peluang setiap posisi akhir S_3 in {-3, -1, +1, +3}.</p>
<h4>Poin bahasan</h4><p>P(S_3 = 2k - 3) = C(3, k) p^k q^{3-k} untuk k = 0, 1, 2, 3.</p>
<h4>Definisi &amp; notasi</h4><p>Posisi setelah 3 langkah ganjil selalu bernilai ganjil (-3, -1, +1, +3), tidak mungkin bernilai genap.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan 8 lintasan menurut banyaknya langkah naik k = 0, 1, 2, 3 lalu jumlahkan peluangnya.</p>
<h4>Contoh &amp; latihan</h4><p>k=3 (S_3=+3): 1*(0,6)^3 = 0,216. k=2 (S_3=+1): 3*(0,6)^2(0,4) = 0,432. k=1 (S_3=-1): 3*(0,6)(0,4)^2 = 0,288. k=0 (S_3=-3): 1*(0,4)^3 = 0,064. Cek jumlah: 0,216 + 0,432 + 0,288 + 0,064 = 1,000. Latihan: Berapa peluang S_3 &gt; 0? Kunci: 0,432 + 0,216 = 0,648.</p>
<h4>Batas Cakupan</h4><p>Distribusi lengkap posisi pada n = 3.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: Norris (1997), Ch. 1.1.</p>
<h4>Kesalahan umum</h4><p>Menulis S_3 = 0 sebagai salah satu hasil yang mungkin.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat paritas wajib jalan acak sederhana: S_n - S_0 selalu memiliki paritas (genap/ganjil) yang sama dengan n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi salah hitung jika muncul posisi akhir berparitas keliru.</p>
<h4>Poin bahasan</h4><p>S_n - S_0 = 2k - n == n (mod 2).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap satu langkah menambah atau mengurangi 1 sehingga selalu membalik paritas posisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah (S_n - S_0 + n) bernilai genap dan berada di [0, 2n].</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_0 = 2 dan n = 5 (ganjil), maka S_5 wajib ganjil (misal 1, 3, 5, 7, -1, -3). Nilai S_5 = 4 (genap) mustahil terjadi. Latihan: Dari S_0 = 3, mungkinkah S_8 = 4? Kunci: Tidak, karena 4 - 3 = 1 (ganjil) sementara n = 8 (genap).</p>
<h4>Batas Cakupan</h4><p>Uji paritas dan rentang fisik S_n.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menghitung peluang P(S_5 = 0) &gt; 0 dari S_0 = 0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan dua ciri inti jalan acak sederhana: (1) Markovian (hanya bergantung S_n kini); (2) paritas berganti di tiap langkah (periodik berperiode 2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami alasan jalan acak tanpa batas tidak pernah berperiode 1.</p>
<h4>Poin bahasan</h4><p>P(S_{n+1} = j | S_0, ..., S_n) = P(S_{n+1} = j | S_n).</p>
<h4>Definisi &amp; notasi</h4><p>Sifat paritas mengakibatkan setiap titik hanya dapat dikunjungi kembali pada jumlah langkah genap.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkum sifat domain, paritas, dan independensi langkah dalam tiga poin singkat.</p>
<h4>Contoh &amp; latihan</h4><p>Posisi S_n bergerak melompat di atas bilangan bulat Z: setiap langkah naik (+1) atau turun (-1) tanpa pilihan diam. Latihan: Jika ditambahkan pilihan 'diam di tempat' dengan peluang r &gt; 0, apakah sifat paritas tetap berlaku? Kunci: Tidak, karena langkah diam tidak mengubah paritas sehingga periode menjadi 1.</p>
<h4>Batas Cakupan</h4><p>Karakteristik struktural jalan acak sederhana.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Norris (1997), Ch. 1.6.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan sifat periode 2 saat menganalisis jalan acak sederhana.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan peluang lintasan spesifik dan peluang posisi akhir untuk n = 4 dengan p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan peluang satu lintasan urut tertentu dari peluang posisi akhir gabungan.</p>
<h4>Poin bahasan</h4><p>Satu lintasan: p^k q^{n-k}. Gabungan posisi: C(n, k) p^k q^{n-k}.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor kombinatorial C(n, k) menghitung banyaknya cara menyusun urutan naik-turun yang berakhir di tempat sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(+1, -1, +1, -1) dan bandingkan dengan P(S_4 = 0) dari S_0 = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Satu lintasan (+,-,+,-) berpeluang (0,5)^4 = 1/16 = 0,0625. Sementara untuk berakhir di S_4 = 0 butuh k = 2 naik dari 4 langkah: C(4, 2) = 6 lintasan, sehingga P(S_4 = 0) = 6/16 = 3/8 = 0,375. Latihan: Berapa P(S_4 = 2) pada p = 0,5? Kunci: k = 3 -&gt; C(4, 3)/16 = 4/16 = 0,25.</p>
<h4>Batas Cakupan</h4><p>Pembedaan lintasan tunggal vs kejadian gabungan.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab F. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan koefisien binomial C(n, k) saat menghitung P(S_n = x).</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan konsep awal batas penghalang (0 dan N) di mana proses berhenti begitu mencapai salah satu ujung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami perbedaan jalan acak bebas (domain Z) dari jalan acak terbatas (domain {0, 1, ..., N}).</p>
<h4>Poin bahasan</h4><p>Batas bawah i = 0 (bangkrut/kalah) dan batas atas i = N (menang).</p>
<h4>Definisi &amp; notasi</h4><p>Di dalam selang 1 &lt;= i &lt;= N - 1, jalan acak bergerak bebas; begitu menyentuh 0 atau N, lintasan berakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai titik henti pertama T = min{n &gt;= 0 : S_n = 0 atau S_n = N}.</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_0 = 1, N = 3, dan terjadi dua langkah (+1, +1): S_1 = 2, S_2 = 3 (berhenti di batas atas pada T = 2.). Latihan: Apa syarat agar T = 1 dari S_0 = 1 dengan N = 3? Kunci: Langkah pertama turun (-1) langsung menuju batas bawah 0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 menuju jalan acak simetris di Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju sifat khas jalan acak simetris di Bab 2. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Meneruskan perhitungan langkah setelah proses menyentuh batas menyerap.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Jalan acak simetris</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas kasus khusus paling penting: jalan acak simetris (p = q = 1/2) yang memiliki distribusi seimbang di sekitar titik awal S_0.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung seluruh peluang posisi P(S_6 = x) untuk jalan acak simetris 6 langkah dari S_0 = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan baris ke-6 segitiga Pascal untuk menyusun distribusi lengkap S_6.</p>
<h4>Poin bahasan</h4><p>P(S_6 = 2k - 6) = C(6, k) / 2^6 = C(6, k) / 64.</p>
<h4>Definisi &amp; notasi</h4><p>Total seluruh koefisien binomial baris ke-6 selalu sama dengan 2^6 = 64.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis koefisien C(6, k) untuk k = 0, 1, ..., 6 = [1, 6, 15, 20, 15, 6, 1], lalu bagi 64.</p>
<h4>Contoh &amp; latihan</h4><p>S_6 = -6 (1/64), -4 (6/64), -2 (15/64), 0 (20/64 = 0,3125), +2 (15/64), +4 (6/64), +6 (1/64). Posisi paling mungkin adalah kembali ke 0 (31,25%), namun peluang berada jauh di |S_6| &gt;= 4 tetap 14/64 = 21,9%. Latihan: Berapa peluang |S_6| &lt;= 2? Kunci: (15 + 20 + 15) / 64 = 50/64 = 0,78125.</p>
<h4>Batas Cakupan</h4><p>Distribusi penuh jalan acak simetris n = 6.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah menjumlahkan baris Pascal (memakai pembagi 63 alih-alih 64).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat simetri penuh P(S_n = x) = P(S_n = -x) dan nilai harapan E[S_n] = S_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara langsung bahwa rata-rata posisi tidak bergeser pada p = 1/2.</p>
<h4>Poin bahasan</h4><p>P(S_n = x) = P(S_n = -x) untuk S_0 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena setiap lintasan ke +x memiliki cermin unik ke -x berpeluang sama, distribusi selalu seimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>Pasangkan suku +2 dan -2, +4 dan -4, +6 dan -6 lalu periksa jumlah peluang negatif = peluang positif.</p>
<h4>Contoh &amp; latihan</h4><p>Pada n = 6: P(S_6 &gt; 0) = (15+6+1)/64 = 22/64; P(S_6 &lt; 0) = 22/64; P(S_6 = 0) = 20/64. Total = 64/64 = 1 (tepat). Latihan: Berapa P(S_n &gt; 0) secara umum untuk n = 5 (ganjil) dari S_0 = 0? Kunci: Karena P(S_5 = 0) = 0, tepat setengah yaitu 0,50.</p>
<h4>Batas Cakupan</h4><p>Uji simetri distribusi jalan acak adil.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.1.</p>
<h4>Kesalahan umum</h4><p>Mengira P(S_n &gt; 0) = 0,50 juga berlaku untuk n genap (lupa mengurangi P(S_n = 0).).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan paradoks menarik jalan acak simetris: peluang tepat kembali ke 0 (S_{2m} = 0) makin kecil sebanding 1 / sqrt(pi m).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir P(S_{2m} = 0) dengan hampiran Stirling tanpa menghitung faktorial raksasa.</p>
<h4>Poin bahasan</h4><p>P(S_{2m} = 0) = C(2m, m) / 4^m ≈ 1 / sqrt(pi m).</p>
<h4>Definisi &amp; notasi</h4><p>Mesin hampiran Stirling menunjukkan meski posisi 0 selalu paling mungkin di antara semua angka, peluang mendarat tepat di 0 terus menyusut.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji hampiran 1 / sqrt(pi m) pada m = 3 (n = 6) dan m = 10 (n = 20).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk m = 3: eksak 20/64 = 0,3125; Stirling 1/sqrt(3 pi) = 1/3,070 = 0,3257. Untuk m = 50 (n = 100): Stirling 1/sqrt(50 pi) ≈ 0,0798 (hanya 8%.). Latihan: Berapa taksiran P(S_{200} = 0) dengan m = 100? Kunci: 1 / sqrt(100 pi) ≈ 1 / 17,725 = 0,0564 (5,6%).</p>
<h4>Batas Cakupan</h4><p>Hampiran Stirling untuk peluang di titik asal.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Memakai n (bukan m = n/2) di dalam rumus 1 / sqrt(pi m).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan peluang kembali tepat ke asal P(S_{2m} = 0) untuk m = 1, 2, 3, 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel kecil untuk memverifikasi akurasi hampiran Stirling sejak m kecil.</p>
<h4>Poin bahasan</h4><p>m=1: 1/2 (0,500); m=2: 3/8 (0,375); m=3: 5/16 (0,313); m=4: 35/128 (0,273).</p>
<h4>Definisi &amp; notasi</h4><p>Pola pecahan ini menurun namun sangat lambat (sebanding m^{-1/2}).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung C(2m, m) / 4^m untuk keempat nilai m.</p>
<h4>Contoh &amp; latihan</h4><p>m=1: 2/4 = 0,500. m=2: 6/16 = 0,375. m=3: 20/64 = 0,3125. m=4: 70/256 = 0,2734. Latihan: Mengapa jumlah tak hingga dari P(S_{2m} = 0) divergen (menuju tak terhingga)? Kunci: Karena deret sum m^{-1/2} divergen, sehingga rata-rata kunjungan ke 0 tak terhingga (sifat rekuren.).</p>
<h4>Batas Cakupan</h4><p>Tabel awal dan kaitan dengan rekurensi 1D.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab E. Sumber: Norris (1997), Ch. 1.5.</p>
<h4>Kesalahan umum</h4><p>Mengira P(S_{2m} = 0) -&gt; 0 berarti jalan acak simetris 1D tidak akan pernah kembali ke 0.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa untuk jalan acak simetris dengan dua batas {0, N}, peluang mencapai batas atas N dari posisi i adalah tepat i / N.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenal sifat martingale paling elegan dalam masalah penghancuran adil.</p>
<h4>Poin bahasan</h4><p>P(mencapai N sebelum 0 | S_0 = i) = i / N; P(mencapai 0) = (N - i) / N.</p>
<h4>Definisi &amp; notasi</h4><p>Karena E[S_T] = S_0 = i dan S_T hanya bernilai 0 atau N, maka N * P(N) + 0 * P(0) = i -&gt; P(N) = i / N.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi posisi awal i dengan jarak total N untuk memperoleh peluang menang.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang pemain bermodal Rp200.000 ingin mencapai Rp1.000.000 dengan taruhan adil Rp100.000 (i = 2, N = 10): peluang menangnya tepat 2/10 = 20% dan peluang bangkrutnya 8/10 = 80%. Latihan: Bila ia mulai dari i = 5 dan N = 10, berapa peluang menang dan bangkrutnya? Kunci: Sama-sama 5/10 = 50%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju rumus posisi setelah n langkah di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju distribusi posisi tak simetris setelah n langkah di Bab 3. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira peluang menang pemain adil bermodal kecil sama dengan 50%.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Posisi setelah n langkah</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menurunkan rumus umum distribusi posisi S_n = S_0 + 2K - n untuk sebarang peluang langkah p in [0, 1] menggunakan sebaran Binomial.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang P(S_5 = 1) dan P(S_5 &gt;= 3) dari S_0 = 0 untuk jalan acak tak simetris p = 0,7, q = 0,3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi target posisi akhir x ke jumlah langkah naik k = (x - S_0 + n) / 2.</p>
<h4>Poin bahasan</h4><p>k = (x - S_0 + n) / 2; P(S_n = x) = C(n, k) p^k q^{n-k}.</p>
<h4>Definisi &amp; notasi</h4><p>Kejadian S_n = x tepat ekuivalen dengan K = k sukses dari n percobaan Bernoulli independen.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung k dari x, pastikan k bilangan bulat di [0, n], lalu evaluasi rumus Binomial.</p>
<h4>Contoh &amp; latihan</h4><p>n = 5, S_0 = 0, p = 0,7: untuk x = 1 -&gt; k = (1 + 5)/2 = 3. P(S_5 = 1) = C(5, 3)(0,7)^3(0,3)^2 = 10(0,343)(0,09) = 0,3087. Untuk x &gt;= 3 -&gt; k in {4, 5}: 5(0,7)^4(0,3) + (0,7)^5 = 0,36015 + 0,16807 = 0,52822. Latihan: Berapa k untuk S_5 = -3? Kunci: k = (-3 + 5)/2 = 1.</p>
<h4>Batas Cakupan</h4><p>Konversi langsung posisi akhir ke variabel Binomial K.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah memasukkan nilai x = 1 langsung sebagai k dalam rumus C(n, k).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali contoh Subbab A dengan mengecek seluruh peluang S_5 (k = 0 sampai 5) berjumlah tepat 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan tidak ada kombinasi terlewat atau salah pangkat p dan q.</p>
<h4>Poin bahasan</h4><p>sum_{k=0}^5 C(5, k) (0,7)^k (0,3)^{5-k} = (0,7 + 0,3)^5 = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai harapan K = n p = 3,5 sehingga k = 3 dan k = 4 (S_5 = +1 dan +3) mendominasi peluang.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung sisa k = 0, 1, 2 lalu jumlahkan dengan hasil Subbab A.</p>
<h4>Contoh &amp; latihan</h4><p>k=0: 0,00243; k=1: 0,02835; k=2: 0,13230. Jumlah k = 0, 1, 2 adalah 0,16308. Ditambah k = 3 (0,30870) dan k = 4, 5 (0,52822) = 1,00000 (eksak). Latihan: Posisi x mana yang memiliki peluang terbesar pada n = 5, p = 0,7? Kunci: x = +3 (k = 4, peluang 0,36015).</p>
<h4>Batas Cakupan</h4><p>Uji total peluang Binomial pada n = 5.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menukar pangkat p dan q sehingga peluang tertinggi jatuh di nilai negatif.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pendekatan sebaran Normal (Teorema Limit Pusat) untuk menaksir peluang posisi S_n saat n besar (n &gt;= 30).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung z = (x - E[S_n]) / SD(S_n) untuk menaksir P(S_n &gt; x).</p>
<h4>Poin bahasan</h4><p>E[S_n] = S_0 + n(p - q); Var(S_n) = 4 n p q; SD(S_n) = 2 sqrt(n p q).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk n besar, S_n menyebar mendekati Normal(S_0 + n(p - q), 4 n p q).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata dan simpangan baku S_n lalu gunakan tabel baku Normal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk n = 100, S_0 = 0, p = 0,5: E[S_100] = 0, Var = 4(100)(0,25) = 100 -&gt; SD = 10. Maka P(|S_100| &lt;= 20) ≈ P(|Z| &lt;= 2) ≈ 95,4%. Latihan: Berapa SD(S_400) pada jalan acak simetris? Kunci: sqrt(400) = 20 (bertambah 2x meski n naik 4x.).</p>
<h4>Batas Cakupan</h4><p>Pendekatan Normal (CLT) untuk jalan acak n besar.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa faktor 4 pada rumus Var(S_n) = 4 n p q.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan rumus posisi: konversi k, peluang eksak Binomial, serta parameter hampiran Normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki satu kartu rujukan cepat untuk semua soal posisi S_n.</p>
<h4>Poin bahasan</h4><p>k = (x - S_0 + n)/2 | E = S_0 + n(p - q) | SD = 2 sqrt(npq).</p>
<h4>Definisi &amp; notasi</h4><p>Bila p = q = 0,5, rumus SD menyederhana menjadi sqrt(n).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek konsistensi rumus terhadap kasus khusus p = 1 (pasti di S_0 + n) dan p = 0 (pasti di S_0 - n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada p = 1: E = S_0 + n, Var = 4n(1)(0) = 0 (pasti di S_0 + n.). Pada p = 0: E = S_0 - n, Var = 0 (pasti di S_0 - n.). Latihan: Apakah k selalu bilangan bulat bila S_0 = 0, n = 10, dan x = 3? Kunci: Tidak, (3 + 10)/2 = 6,5 (peluang eksaknya tepat 0.).</p>
<h4>Batas Cakupan</h4><p>Kartu referensi cepat distribusi S_n.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan SD = sqrt(npq) milik K alih-alih 2 sqrt(npq) milik S_n.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih penghitungan P(S_6 = 2) dari S_0 = 0 untuk p = 0,6 dan q = 0,4 serta menaksir posisi paling mungkin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengerjakan konversi k dan evaluasi Binomial secara mandiri.</p>
<h4>Poin bahasan</h4><p>k = (2 + 6)/2 = 4.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai E[S_6] = 6(0,6 - 0,4) = +1,2 sehingga posisi genap terdekat yang paling mungkin adalah +2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung C(6, 4) (0,6)^4 (0,4)^2.</p>
<h4>Contoh &amp; latihan</h4><p>C(6, 4) = 15; (0,6)^4 = 0,1296; (0,4)^2 = 0,16. Hasil = 15 * 0,1296 * 0,16 = 0,31104. Latihan: Berapa P(S_6 = 0) pada p = 0,6? Kunci: C(6, 3)(0,6)^3(0,4)^3 = 20(0,216)(0,064) = 0,27648.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju harapan dan varian posisi di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju penurunan harapan dan varian posisi di Bab 4. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung C(6, 4) sebagai 30 alih-alih 15.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Harapan dan varian posisi</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menurunkan secara langsung E[S_n] dan Var(S_n) menggunakan sifat kelinieran harapan dan kebebasan langkah X_i.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung E[S_n] dan Var(S_n) untuk satu langkah tunggal X_i, lalu menjumlahkannya untuk n = 50 langkah dengan p = 0,6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan Var(X_i) = 4 p q tanpa mengingat secara buta.</p>
<h4>Poin bahasan</h4><p>E[X_i] = p - q; E[X_i^2] = 1; Var(X_i) = 1 - (p - q)^2 = 4 p q.</p>
<h4>Definisi &amp; notasi</h4><p>Karena X_i bernilai +1 atau -1, nilai kuadratnya X_i^2 selalu tepat 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan kelinieran E[S_n] = S_0 + n E[X_i] dan independensi Var(S_n) = n Var(X_i).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p = 0,6, q = 0,4, S_0 = 10, n = 50: E[X_i] = 0,2 -&gt; E[S_50] = 10 + 50(0,2) = 20. Var(X_i) = 4(0,6)(0,4) = 0,96 -&gt; Var(S_50) = 50(0,96) = 48 -&gt; SD(S_50) = sqrt(48) ≈ 6,93. Latihan: Berapa E[S_50] dan SD(S_50) jika p = 0,5? Kunci: E[S_50] = 10 dan SD(S_50) = sqrt(50) ≈ 7,07.</p>
<h4>Batas Cakupan</h4><p>Penurunan eksak E[S_n] dan Var(S_n) dari sifat satu langkah.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira Var(X_i) = pq (milik Bernoulli {0,1}) bukan 4pq (milik {-1,+1}).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa Var(S_n) mencapai nilai maksimum tepat pada jalan acak simetris p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa ketidakpastian arah (p = 0,5) memaksimumkan sebaran posisi.</p>
<h4>Poin bahasan</h4><p>f(p) = 4 p (1 - p) maksimum di p = 0,5 dengan nilai 1.</p>
<h4>Definisi &amp; notasi</h4><p>Makin condong peluang p ke 0 atau 1, makin pasti arah langkah dan makin kecil variannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan Var(X_i) untuk p = 0,5; 0,8; dan 0,99.</p>
<h4>Contoh &amp; latihan</h4><p>p=0,5: Var = 1,00. p=0,8: Var = 4(0,16) = 0,64. p=0,99: Var = 4(0,0099) = 0,0396. Saat p = 1, Var = 0 (deterministik). Latihan: Jika p = 0,2, sama dengan nilai p berapa variannya? Kunci: p = 0,8 (simetri 4pq.).</p>
<h4>Batas Cakupan</h4><p>Uji maksimum fungsi varians 4pq.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira varians terbesar terjadi saat p = 1.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan pertarungan skala waktu antara pergeseran (drift ~ n) dan penyebaran acak (difusi ~ sqrt(n)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami mengapa pada n besar, drift sekecil apa pun akhirnya mengalahkan difusi acak.</p>
<h4>Poin bahasan</h4><p>Rasio sinyal-ke-derau: |E[S_n - S_0]| / SD(S_n) = (|p - q| / (2 sqrt(pq))) * sqrt(n).</p>
<h4>Definisi &amp; notasi</h4><p>Karena tumbuh sebanding sqrt(n), bias kecil seperti p = 0,52 akhirnya terlihat jelas jika n cukup besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung n agar drift |E[S_n]| mencapai 2 kali simpangan baku SD(S_n) pada p = 0,52.</p>
<h4>Contoh &amp; latihan</h4><p>Pada p = 0,52, q = 0,48: p - q = 0,04; 2 sqrt(pq) ≈ 0,9992 ≈ 1. Maka 0,04 * sqrt(n) = 2 -&gt; sqrt(n) = 50 -&gt; n = 2.500 langkah. Latihan: Mengapa di kasino keuntungan tipis bandar 52% vs 48% baru 'pasti menang' pada ribuan putaran? Kunci: Karena pada n = 100 rasio sinyal-derau baru 0,4 (masih dikuasai acak), tetapi di n = 2.500 sudah mencapai 2 SD.</p>
<h4>Batas Cakupan</h4><p>Hukum drift (n) vs difusi (sqrt(n)).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan peluang menang tipis 52% langsung terlihat jelas dalam 10 putaran.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel perbandingan drift dan simpangan baku pada n = 10, 100, dan 1.000 untuk p = 0,55.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat melihat langsung percepatan dominasi drift atas acak.</p>
<h4>Poin bahasan</h4><p>E = 0,10 n; SD = 2 sqrt(0,55 * 0,45 * n) ≈ 0,995 sqrt(n).</p>
<h4>Definisi &amp; notasi</h4><p>Rasio E / SD naik 3,16 kali lipat setiap kali n dikalikan 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat kolom (n, E, SD, E/SD) untuk n = 10, 100, 1.000.</p>
<h4>Contoh &amp; latihan</h4><p>n=10: E=1, SD=3,15, rasio=0,32. n=100: E=10, SD=9,95, rasio=1,01. n=1.000: E=100, SD=31,46, rasio=3,18. Latihan: Pada n = 1.000, kira-kira berapa peluang S_1000 &lt; 0 (pemain p = 0,55 masih rugi)? Kunci: Z = -100 / 31,46 = -3,18 -&gt; peluang hanya ~0,07%.</p>
<h4>Batas Cakupan</h4><p>Tabel dominasi drift atas difusi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira SD juga tumbuh linier sebanding n.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan covariansi posisi antar dua waktu berbeda: Cov(S_m, S_n) = Var(S_min(m, n)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa dua posisi jalan acak tidak saling bebas karena berbagi langkah awal yang sama.</p>
<h4>Poin bahasan</h4><p>Untuk m &lt;= n: S_n = S_m + (S_n - S_m); Cov(S_m, S_n) = Var(S_m) = 4 m p q.</p>
<h4>Definisi &amp; notasi</h4><p>Penambahan langkah masa depan (S_n - S_m) saling bebas terhadap masa lalu S_m.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung korelasi Corr(S_25, S_100) = sqrt(25 / 100) pada jalan acak simetris.</p>
<h4>Contoh &amp; latihan</h4><p>Cov(S_25, S_100) = 25; SD(S_25) = 5; SD(S_100) = 10. Maka Corr(S_25, S_100) = 25 / (5*10) = 0,50. Latihan: Berapa korelasi antara S_9 dan S_36? Kunci: sqrt(9/36) = 3/6 = 0,50.</p>
<h4>Batas Cakupan</h4><p>Korelasi antar-waktu pada jalan acak.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab F. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira S_25 dan S_100 saling bebas (korelasi 0).</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa varians posisi S_n yang membesar sebanding n menjamin jalan acak terbatas pasti akhirnya menyentuh salah satu batas {0, N}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengerti alasan probabilistik mengapa waktu serapan T selalu berhingga.</p>
<h4>Poin bahasan</h4><p>Kepastian penyerapan dalam waktu berhingga (T berhingga berpeluang 1) pada dua batas {0, N}.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak mungkin sebuah jalan acak terperangkap selamanya di antara 0 dan N karena dalam N langkah berurutan selalu ada peluang p^N &gt; 0 langsung keluar.</p>
<h4>Rumus &amp; prosedur</h4><p>Taksir batas bawah peluang keluar dalam N langkah pertama dari posisi mana pun.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 5 dan p = 0,5: dari titik mana pun di {1,2,3,4}, peluang 5 langkah naik berturut-turut adalah (0,5)^5 = 1/32 &gt; 0. Maka peluang bertahan &gt; 5k langkah &lt;= (31/32)^k -&gt; 0 saat k -&gt; inf. Latihan: Apa artinya bagi masa depan setiap pemain bermodal terbatas? Kunci: Permainan pasti berakhir (menang N atau bangkrut 0) dengan peluang 1.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju peluang kembali ke titik awal di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju analisis rekurensi dan peluang kembali ke titik awal di Bab 5. Sumber: Norris (1997), Ch. 1.5.</p>
<h4>Kesalahan umum</h4><p>Mengira pemain berpeluang berayun abadi di antara 0 dan N tanpa pernah terserap.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Peluang kembali ke titik awal</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membedakan peluang kembali ke titik awal pada waktu tepat n (P(S_n = 0)) dari peluang akhirnya pernah kembali ke titik awal (f_0 = P(T_0 &lt; inf)).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang akhirnya pernah kembali ke 0 (f_0) untuk jalan acak tak simetris: f_0 = 1 - |p - q| = 2 min(p, q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa hanya jalan acak simetris (p = 0,5) yang pasti kembali (f_0 = 1).</p>
<h4>Poin bahasan</h4><p>f_0 = 1 - |p - q| = 2 min(p, q).</p>
<h4>Definisi &amp; notasi</h4><p>Jika p = 0,6 dan q = 0,4, ada peluang 20% jalan acak pergi ke +tak terhingga tanpa pernah menyentuh 0 lagi.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan p = 0,5; 0,6; dan 0,8 ke rumus 2 min(p, q).</p>
<h4>Contoh &amp; latihan</h4><p>p = 0,5: f_0 = 2(0,5) = 1,00 (rekuren: pasti kembali.). p = 0,6: f_0 = 2(0,4) = 0,80 (transien: 20% tidak pernah kembali.). p = 0,8: f_0 = 2(0,2) = 0,40 (60% pergi selamanya.). Latihan: Berapa f_0 bila p = 0,3 dan q = 0,7? Kunci: 2 min(0,3; 0,7) = 0,60.</p>
<h4>Batas Cakupan</h4><p>Rumus eksak peluang kembali f_0 pada jalan acak 1D.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju pemeriksaan hasil di Subbab B. Sumber: Norris (1997), Ch. 1.5.</p>
<h4>Kesalahan umum</h4><p>Mengira f_0 = 0,80 hanya berlaku saat p &gt; q (lupa nilai mutlak |p - q|).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat transien vs rekuren menggunakan jumlah deret peluang P(S_{2m} = 0) = C(2m, m) (pq)^m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa karena 4pq &lt; 1 untuk p != 0,5, deret jumlah kunjungan ke 0 berhingga (transien).</p>
<h4>Poin bahasan</h4><p>E[banyak kunjungan ke 0] = sum_{m=0}^inf P(S_{2m} = 0) = 1 / |p - q|.</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan umum rantai Markov: E[kunjungan termasuk t=0] = 1 / (1 - f_0).</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan 1 / (1 - f_0) dengan 1 / |p - q| untuk p = 0,6.</p>
<h4>Contoh &amp; latihan</h4><p>Pada p = 0,6: f_0 = 0,80 -&gt; E[kunjungan] = 1 / (1 - 0,80) = 5 kunjungan (termasuk posisi awal S_0 = 0.). Pada p = 0,5: 1 / 0 = tak terhingga (kembali berulang tanpa henti.). Latihan: Bila p = 0,75, berapa rata-rata total kunjungan ke 0? Kunci: |p - q| = 0,5 -&gt; 1 / 0,5 = 2 kali (termasuk t = 0).</p>
<h4>Batas Cakupan</h4><p>Hubungan antara f_0 dan jumlah rata-rata kunjungan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.5.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa angka 1 / (1 - f_0) sudah menghitung kunjungan awal di t = 0.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan paradoks rekurensi nol (null recurrence) pada jalan acak simetris 1D: pasti kembali (f_0 = 1), tetapi rata-rata waktu kembali E[T_0] = tak terhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan kepastian kembali dari rata-rata waktu tunggu yang berhingga.</p>
<h4>Poin bahasan</h4><p>Untuk p = 0,5: P(T_0 &lt; inf) = 1, TETAPI E[T_0] = sum 2m P(T_0 = 2m) = inf.</p>
<h4>Definisi &amp; notasi</h4><p>Ekor sebaran T_0 sangat tebal (P(T_0 = 2m) ~ m^{-3/2}), sehingga kadang jalan acak berkelana jutaan langkah sebelum kembali.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat rekuren positif (rantai Markov berhingga) vs rekuren nol (jalan acak 1D adil).</p>
<h4>Contoh &amp; latihan</h4><p>Pada jalan acak simetris 1D, walau kita yakin 100% ia akan kembali ke 0, kita tidak bisa menganggarkan waktu tunggu rata-rata karena nilainya tak terhingga. Latihan: Mengapa jalan acak simetris di ruang 3D justru transien (f_0 ≈ 0,3405 &lt; 1)? Kunci: Karena terlalu banyak arah ruang gerak untuk tersesat (Teorema Polya: 1D dan 2D rekuren, &gt;= 3D transien.).</p>
<h4>Batas Cakupan</h4><p>Perbedaan null recurrence vs positive recurrence dan Teorema Polya.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan 'pasti kembali' otomatis berarti 'waktu kembali rata-rata berhingga'.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel ringkasan peluang kembali pertama kali f_0(2m) = P(T_0 = 2m) untuk jalan acak simetris m = 1, 2, 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung peluang kembali PERTAMA kali tepat di langkah 2, 4, dan 6.</p>
<h4>Poin bahasan</h4><p>T_0 = 2: 1/2 (0,500). T_0 = 4: 1/8 (0,125). T_0 = 6: 1/16 (0,0625).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa P(T_0 = 4) = 1/8 jauh lebih kecil dari P(S_4 = 0) = 3/8 karena 2/8 sisanya sudah pernah mampir ke 0 di langkah 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rumus eksak P(T_0 = 2m) = P(S_{2m} = 0) / (2m - 1).</p>
<h4>Contoh &amp; latihan</h4><p>m=1: (1/2)/1 = 1/2. m=2: (3/8)/3 = 1/8. m=3: (5/16)/5 = 1/16. Cek kumulatif 6 langkah: 1/2 + 1/8 + 1/16 = 11/16 = 0,6875 (sudah 68,75% pernah kembali ke 0 dalam &lt;= 6 langkah.). Latihan: Hitung P(T_0 = 8) dari P(S_8 = 0) = 35/128. Kunci: (35/128) / 7 = 5/128 ≈ 0,0391.</p>
<h4>Batas Cakupan</h4><p>Distribusi waktu kembali pertama T_0.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab E. Sumber: Norris (1997), Ch. 1.5.</p>
<h4>Kesalahan umum</h4><p>Menyamakan P(T_0 = 4) (pertama kali) dengan P(S_4 = 0) (sembarang kunjungan).</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kaitan antara peluang kembali f_0 dan peluang terserap di 0 saat memulai dari S_0 = 1 (untuk p &gt; q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat bahwa untuk p &gt; 0,5, peluang dari posisi i = 1 pernah turun menyentuh 0 adalah tepat q / p.</p>
<h4>Poin bahasan</h4><p>P(menyerap di 0 | S_0 = 1) = q / p (untuk p &gt; q) dan = 1 (untuk p &lt;= q).</p>
<h4>Definisi &amp; notasi</h4><p>Hubungan dengan f_0: f_0 = p*(q/p) + q*1 = 2q = 2 min(p, q).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi p = 0,6, q = 0,4 ke rumus q / p.</p>
<h4>Contoh &amp; latihan</h4><p>Dari S_0 = 1 dengan p = 0,6, q = 0,4: peluang pernah jatuh bangkrut ke 0 (tanpa batas atas.) adalah 0,4/0,6 = 2/3 ≈ 66,7% (dan 33,3% selamat melaju ke +inf.). Latihan: Cek apakah p*(2/3) + q*1 = 0,80 = f_0. Kunci: 0,6(2/3) + 0,4(1) = 0,4 + 0,4 = 0,80 (eksak cocok.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju masalah penghancuran penjudi di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju masalah klasik penghancuran penjudi di Bab 6. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa untuk p &gt; q, pemain tetap memiliki peluang besar q/p untuk bangkrut bila modal awalnya hanya 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Masalah penghancuran penjudi</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menyajikan penurunan dan penerapan lengkap Masalah Penghancuran Penjudi (Gambler's Ruin) pada batas {0, N} untuk p = 0,5 maupun p != 0,5.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyusun persamaan beda (recurrence) untuk peluang bangkrut u_i = P(mencapai 0 sebelum N | S_0 = i).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan pengondisian langkah pertama (first-step analysis) dengan syarat batas u_0 = 1, u_N = 0.</p>
<h4>Poin bahasan</h4><p>u_i = p u_{i+1} + q u_{i-1} untuk 1 &lt;= i &lt;= N - 1; syarat batas u_0 = 1, u_N = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus tertutup: jika p != q, u_i = ((q/p)^N - (q/p)^i) / ((q/p)^N - 1); jika p = q = 0,5, u_i = (N - i) / N.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio r = q / p terlebih dulu, lalu evaluasi (r^N - r^i) / (r^N - 1).</p>
<h4>Contoh &amp; latihan</h4><p>Kasino: p = 0,45, q = 0,55 (r = 11/9 ≈ 1,2222), modal i = 5, target N = 10. Hitung r^5 = 2,7274 dan r^10 = 7,4388. Peluang bangkrut u_5 = (7,4388 - 2,7274)/(7,4388 - 1) = 4,7114 / 6,4388 = 0,7317 (73,2% bangkrut meski hanya kurang 5% dari adil). Latihan: Berapa peluang bangkrut jika permainan dibuat adil p = 0,5? Kunci: (10 - 5)/10 = 0,50 (50%).</p>
<h4>Batas Cakupan</h4><p>First-step analysis dan rumus eksak bangkrut.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menukar syarat batas u_0 = 0 dan u_N = 1 saat ingin mencari peluang bangkrut.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi angka u_i dengan mengecek langsung persamaan beda u_i = p u_{i+1} + q u_{i-1} pada kasus kecil N = 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan rumus tertutup benar 100% melalui substitusi balik.</p>
<h4>Poin bahasan</h4><p>Uji N = 3, p = 0,6, q = 0,4 -&gt; r = q/p = 2/3.</p>
<h4>Definisi &amp; notasi</h4><p>Pada N = 3, hanya ada dua persamaan linier (u_1 dan u_2) sehingga sangat cepat dicek langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung u_1 dan u_2 dengan rumus, lalu uji u_1 == 0,6 u_2 + 0,4(1).</p>
<h4>Contoh &amp; latihan</h4><p>r^3 = 8/27; penyebut = 8/27 - 1 = -19/27. u_1 = (8/27 - 2/3)/(-19/27) = (-10/27)/(-19/27) = 10/19. u_2 = (8/27 - 4/9)/(-19/27) = 4/19. Verifikasi: 0,6(4/19) + 0,4(1) = 2,4/19 + 7,6/19 = 10/19 = u_1 (eksak). Latihan: Cek juga persamaan untuk u_2. Kunci: 0,6(0) + 0,4(10/19) = 4/19 = u_2 (cocok).</p>
<h4>Batas Cakupan</h4><p>Uji substitusi balik persamaan beda.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Memakai r = p / q alih-alih q / p pada rumus bangkrut u_i.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan efek ukuran taruhan (taruhan besar/bold play vs taruhan kecil/timid play) saat p &lt; 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami mengapa pada permainan yang merugikan (p &lt; 0,5), strategi bertaruh kecil berulang kali justru memperparah peluang bangkrut.</p>
<h4>Poin bahasan</h4><p>Pada contoh Subbab A (p = 0,45, modal 500k, target 1 juta): taruhan 100k (i=5, N=10) -&gt; menang 26,8%.</p>
<h4>Definisi &amp; notasi</h4><p>Bandingkan jika bertaruh sekaligus 500k (i=1, N=2) -&gt; peluang menang langsung naik ke 45,0%.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung peluang menang P_N = 1 - u_i pada i=1, N=2 vs i=5, N=10 vs i=50, N=100.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan p = 0,45: sekali taruh 500k -&gt; menang 45,0%. Taruh 100k (N=10) -&gt; menang 26,8%. Taruh 10k (N=100) -&gt; menang kurang dari 0,005%. Latihan: Apa saran matematika terbaik bagi pemain yang tetap ingin menggandakan uang pada permainan tak adil p &lt; 0,5? Kunci: Bertaruh sekaligus sebesar mungkin (bold play) agar peluang menang maksimal dan drift negatif tidak sempat bekerja.</p>
<h4>Batas Cakupan</h4><p>Implikasi strategis timid play vs bold play.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira taruhan kecil lebih aman pada permainan dengan p &lt; 0,5.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel peluang bangkrut u_i dan menang P_N = 1 - u_i untuk tiga nilai p (0,45; 0,50; 0,55) pada i = 5, N = 10.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat melihat langsung simetri antara p = 0,45 dan p = 0,55.</p>
<h4>Poin bahasan</h4><p>Tiga baris perbandingan p = 0,45; 0,50; 0,55.</p>
<h4>Definisi &amp; notasi</h4><p>Karena i = 5 adalah titik tengah N = 10, peluang menang di p = 0,55 tepat sama dengan peluang bangkrut di p = 0,45.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi keempat kolom (p, r=q/p, u_5 bangkrut, P_10 menang).</p>
<h4>Contoh &amp; latihan</h4><p>p=0,45: r=1,222 | u_5=73,2% | menang=26,8%. p=0,50: r=1,000 | u_5=50,0% | menang=50,0%. p=0,55: r=0,818 | u_5=26,8% | menang=73,2%. Latihan: Cek jumlah u_5(0,45) + u_5(0,55). Kunci: 73,2% + 26,8% = 100,0%.</p>
<h4>Batas Cakupan</h4><p>Tabel simetri peluang bangkrut dan menang.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menghitung rumus p != q dengan memasukkan p = 0,5 (menghasilkan pembagian 0/0.).</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan peluang bangkrut untuk N = 4, i = 1, p = 0,5 dan p = 0,6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai pemakaian kedua rumus tertutup (adil vs tak adil).</p>
<h4>Poin bahasan</h4><p>Adil: u_1 = 3/4 = 0,75. Tak adil (p=0,6, q=0,4 -&gt; r=2/3).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa saat N = 4, peluang bangkrut dari modal 1 sangat tinggi di kedua kasus.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r^4 = 16/81 dan terapkan (r^4 - r^1) / (r^4 - 1).</p>
<h4>Contoh &amp; latihan</h4><p>r = 2/3, r^4 = 16/81. Pembilang: 16/81 - 54/81 = -38/81. Penyebut: 16/81 - 81/81 = -65/81. Maka u_1 = 38/65 ≈ 0,5846 (58,5% bangkrut.). Latihan: Berapa peluang menang mencapai 4? Kunci: 1 - 38/65 = 27/65 ≈ 0,4154 (41,5%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju fokus peluang mencapai batas atas di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju rumus langsung peluang mencapai batas atas di Bab 7. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menyamakan penyebut 81 saat mengurangi 16/81 - 2/3.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Peluang mencapai batas atas</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membalik sudut pandang dari kebangkrutan ke keberhasilan: menghitung langsung P_i = P(mencapai N sebelum 0 | S_0 = i) dan kasus batas N -&gt; tak terhingga.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menerapkan rumus langsung peluang mencapai batas atas: P_i = (1 - (q/p)^i) / (1 - (q/p)^N) untuk p != q, dan i / N untuk p = q.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih rumus langsung P_i tanpa harus menghitung 1 - u_i dua kali.</p>
<h4>Poin bahasan</h4><p>P_i = (1 - r^i) / (1 - r^N), r = q / p (p != q); P_i = i / N (p = q).</p>
<h4>Definisi &amp; notasi</h4><p>Syarat batasnya adalah P_0 = 0 dan P_N = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_2 untuk i = 2, N = 5, p = 0,6 (r = 2/3).</p>
<h4>Contoh &amp; latihan</h4><p>r^2 = 4/9; r^5 = 32/243. P_2 = (1 - 4/9) / (1 - 32/243) = (5/9) / (211/243) = (135/243) / (211/243) = 135/211 ≈ 0,6398 (64,0% menang.). Latihan: Berapa peluang bangkrut dari i = 2 itu? Kunci: 1 - 135/211 = 76/211 ≈ 0,3602.</p>
<h4>Batas Cakupan</h4><p>Rumus langsung peluang menang P_i.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah menukar syarat batas sehingga mendapat P_0 = 1.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi identitas P_i + u_i = 1 secara aljabar untuk memastikan tidak ada celah peluang terperangkap abadi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan (1 - r^i)/(1 - r^N) + (r^N - r^i)/(r^N - 1) == 1.</p>
<h4>Poin bahasan</h4><p>P_i + u_i = (1 - r^i + r^i - r^N) / (1 - r^N) = (1 - r^N) / (1 - r^N) = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pembuktian aljabar ini sekaligus mengonfirmasi bahwa P(T &lt; inf) = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa u_i juga bisa ditulis (r^i - r^N) / (1 - r^N).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 6E (i=1, N=4, r=2/3): P_1 = (1 - 2/3)/(1 - 16/81) = (27/81)/(65/81) = 27/65. Cek P_1 + u_1 = 27/65 + 38/65 = 65/65 = 1. Latihan: Jika seseorang mendapat P_i + u_i != 1, apa penyebabnya? Kunci: Salah tanda pada salah satu suku pembilang/penyebut atau salah pakai r.</p>
<h4>Batas Cakupan</h4><p>Bukti aljabar pelengkap P_i + u_i = 1.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Mengira pada jalan acak tertentu P_i + u_i &lt; 1 (lupa kedua batas menyerap).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan efek melawan bandar bermodal tak terhingga (N -&gt; tak terhingga) bagi setiap pemain bermodal terbatas i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung limit P_i saat N -&gt; inf untuk p &gt; 0,5 maupun p &lt;= 0,5.</p>
<h4>Poin bahasan</h4><p>Jika p &lt;= 0,5: lim_{N-&gt;inf} P_i = 0 (pasti bangkrut.). Jika p &gt; 0,5: lim_{N-&gt;inf} P_i = 1 - (q/p)^i.</p>
<h4>Definisi &amp; notasi</h4><p>Melawan kasino raksasa pada permainan adil (p = 0,5) tetap berakhir bangkrut 100% meski pemain tidak kalah peluang tiap putaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi batas limit r^N saat N -&gt; inf untuk r &lt; 1 (menuju 0) vs r &gt; 1 (menuju inf).</p>
<h4>Contoh &amp; latihan</h4><p>Jika p = 0,55, q = 0,45 (r = 9/11 ≈ 0,8182) dan modal awal i = 10 melawan batas atas tak terhingga: peluang tidak pernah bangkrut = 1 - (0,8182)^10 = 1 - 0,1344 = 86,6%. (Masih 13,4% risiko bangkrut di awal.). Latihan: Bila i = 20, berapa sisa risiko bangkrutnya? Kunci: (0,8182)^20 ≈ 0,0181 (hanya 1,8%.).</p>
<h4>Batas Cakupan</h4><p>Limit melawan modal tak terhingga (N -&gt; inf).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira pada p = 0,55 &gt; 0,5 pemain pasti selamat 100% dari bangkrut.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel limit peluang bertahan hidup 1 - (q/p)^i untuk p = 0,55 pada modal awal i = 1, 5, 10, 20.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat pentingnya cadangan modal awal meski permainan menguntungkan.</p>
<h4>Poin bahasan</h4><p>r = 9/11 ≈ 0,8182; P_bangkrut = r^i.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap penambahan 10 unit modal awal memotong risiko bangkrut menjadi faktor 0,134 kali lipat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r^i untuk i = 1, 5, 10, 20.</p>
<h4>Contoh &amp; latihan</h4><p>i=1: bangkrut 81,8% (selamat 18,2%). i=5: bangkrut 36,7% (selamat 63,3%). i=10: bangkrut 13,4% (selamat 86,6%). i=20: bangkrut 1,8% (selamat 98,2%). Latihan: Mengapa usaha bermodal awal tipis tetap sering bangkrut meski model bisnisnya menguntungkan? Kunci: Karena fluktuasi rugi awal dapat menyentuh 0 sebelum keuntungan jangka panjang terkumpul.</p>
<h4>Batas Cakupan</h4><p>Tabel pentingnya modal awal (capital buffer).</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap keunggulan p &gt; 0,5 otomatis menjamin nol risiko bangkrut pada modal kecil.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P_i untuk modal awal i = 3, target N = 6, dan p = 0,4 (permainan tidak menguntungkan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menangani kasus r = q/p = 1,5 &gt; 1.</p>
<h4>Poin bahasan</h4><p>r = 0,6 / 0,4 = 1,5; r^3 = 3,375; r^6 = 11,390625.</p>
<h4>Definisi &amp; notasi</h4><p>Meski r &gt; 1, pembilang dan penyebut keduanya negatif sehingga hasil bagi tetap positif di (0, 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (1 - r^3) / (1 - r^6) = 1 / (1 + r^3) (trik aljabar untuk i = N/2.).</p>
<h4>Contoh &amp; latihan</h4><p>Karena i = 3 = N/2: P_3 = 1 / (1 + r^3) = 1 / (1 + 3,375) = 1 / 4,375 = 8/35 ≈ 0,2286 (22,9%.). Latihan: Buktikan bahwa untuk setiap N genap dan i = N/2, berlaku (1 - r^{N/2})/(1 - r^N) = 1 / (1 + r^{N/2}). Kunci: Faktorkan penyebut (1 - r^{N/2})(1 + r^{N/2}) lalu coret faktor (1 - r^{N/2}).</p>
<h4>Batas Cakupan</h4><p>Trik aljabar cepat pada posisi tengah i = N/2.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab F. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah tanda sehingga memperoleh P_3 negatif saat r &gt; 1.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kasus batas atas ketika modal pemain i jauh lebih besar dari jarak ke target (N - i &lt;&lt; i).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah P_i mendekati 1 secara wajar saat i dekat ke N.</p>
<h4>Poin bahasan</h4><p>Uji P_{N-1} pada N = 5, p = 0,5 -&gt; 4/5 = 0,80.</p>
<h4>Definisi &amp; notasi</h4><p>Pada i = N - 1, satu langkah naik langsung memenangkan permainan sehingga P_{N-1} &gt;= p.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan setiap hasil numerik P_i selalu memenuhi batas bawah P_{N-1} &gt;= p.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 7A (N = 5, p = 0,6): P_4 = (1 - (2/3)^4)/(1 - (2/3)^5) = (65/81)/(211/243) = 195/211 ≈ 0,924 (&gt;= 0,6, wajar.). Latihan: Berapa batas bawah P_1 pada p = 0,6? Kunci: P_1 &gt;= 0 (tepatnya 81/211 ≈ 0,384).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju waktu serapan rata-rata di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju perhitungan waktu serapan rata-rata di Bab 8. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Tidak mengecek batas kewajaran P_{N-1} &gt;= p.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Waktu serapan rata-rata</h2></summary>
<p><strong>Catatan:</strong> Bab 8 menurunkan dan menerapkan rumus harapan lama permainan (waktu serapan rata-rata) E[T | S_0 = i] = m_i hingga mencapai 0 atau N.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyusun persamaan beda m_i = 1 + p m_{i+1} + q m_{i-1} (m_0 = m_N = 0) dan menerapkannya pada jalan acak adil m_i = i(N - i).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa lama rata-rata permainan berlangsung sebelum salah satu pihak bangkrut.</p>
<h4>Poin bahasan</h4><p>Adil (p = 0,5): m_i = i (N - i). Tak adil (p != q): m_i = [i / (q - p)] - [N / (q - p)] * [(1 - r^i) / (1 - r^N)], r = q/p.</p>
<h4>Definisi &amp; notasi</h4><p>Suku '+1' pada persamaan beda mewakili 1 langkah yang baru saja ditempuh sebelum masuk ke status berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada p = 0,5, kalikan modal awal i dengan jarak ke target (N - i).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk permainan adil dengan modal i = 5 dan target N = 10: rata-rata permainan berlangsung m_5 = 5 x (10 - 5) = 25 putaran. Bila modal i = 10, target N = 20: m_10 = 10 x 10 = 100 putaran (4 kali lebih lama.). Latihan: Berapa rata-rata lama permainan adil bila modal i = 2 dan target N = 10? Kunci: 2 x 8 = 16 putaran.</p>
<h4>Batas Cakupan</h4><p>Rumus eksak waktu serapan rata-rata adil m_i = i(N - i).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan hasil di Subbab B. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan konstanta '+1' pada persamaan beda m_i = 1 + p m_{i+1} + q m_{i-1}.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rumus m_i = i(N - i) pada kasus N = 4 melalui uji balik persamaan beda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memastikan m_1, m_2, m_3 memenuhi syarat m_i = 1 + 0,5 m_{i+1} + 0,5 m_{i-1}.</p>
<h4>Poin bahasan</h4><p>N = 4: m_0 = 0, m_1 = 3, m_2 = 4, m_3 = 3, m_4 = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai maksimum waktu serapan selalu tercapai tepat di titik tengah i = N/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan m_0 sampai m_4 ke persamaan beda untuk i = 1 dan i = 2.</p>
<h4>Contoh &amp; latihan</h4><p>i = 1: 1 + 0,5(4) + 0,5(0) = 1 + 2 = 3 = m_1 (cocok). i = 2: 1 + 0,5(3) + 0,5(3) = 1 + 3 = 4 = m_2 (cocok). Latihan: Berapa lama rata-rata maksimum pada N = 20 (p = 0,5)? Kunci: m_10 = 10 x 10 = 100 putaran.</p>
<h4>Batas Cakupan</h4><p>Uji balik persamaan beda m_i.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyangka waktu serapan tumbuh linier terhadap N pada permainan adil (padahal kuadratik N^2/4.).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan efek drift p != q terhadap waktu serapan rata-rata menggunakan identitas Wald: E[T] = (E[S_T] - S_0) / (p - q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung waktu serapan kasus tak adil dengan jauh lebih mudah lewat P_i.</p>
<h4>Poin bahasan</h4><p>m_i = (N * P_i - i) / (p - q), untuk p != q.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ini datang langsung dari identitas Wald E[S_T] = S_0 + E[T] * E[X_i].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_i terlebih dulu, kalikan N, kurangi i, lalu bagi (p - q).</p>
<h4>Contoh &amp; latihan</h4><p>Pada Bab 6A (i = 5, N = 10, p = 0,45, q = 0,55): P_5 = 0,2683 -&gt; E[S_T] = 10(0,2683) = 2,683. Maka m_5 = (2,683 - 5) / (-0,10) = 23,17 putaran (lebih cepat selesai daripada 25 putaran adil.). Latihan: Mengapa m_5 di p = 0,45 dan p = 0,55 sama persis? Kunci: Karena simetri cermin 0 &lt;-&gt; N membalik E[S_T] dan tanda (p - q) serentak.</p>
<h4>Batas Cakupan</h4><p>Penerapan identitas Wald pada waktu serapan tak adil.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Membagi (N P_i - i) dengan (q - p) sehingga menghasilkan waktu serapan negatif.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel pembanding waktu serapan rata-rata m_5 pada N = 10 untuk p = 0,45; 0,50; dan 0,55.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat puncak waktu serapan terjadi tepat di permainan adil p = 0,50.</p>
<h4>Poin bahasan</h4><p>p=0,45: m_5 = 23,17 | p=0,50: m_5 = 25,00 | p=0,55: m_5 = 23,17.</p>
<h4>Definisi &amp; notasi</h4><p>Bias p - q yang kuat justru mempercepat selesainya permainan karena menarik pemain cepat ke salah satu batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan juga nilai ekstrem p = 0,9 (m_5 ≈ 6,25) sebagai pembanding.</p>
<h4>Contoh &amp; latihan</h4><p>Pada p = 0,9, pemain hampir pasti menang di 10 dalam ~5/0,8 = 6,25 langkah. Latihan: Mengapa pada p = 0,9 waktu serapan tidak pernah kurang dari 5? Kunci: Karena jarak terpendek dari i = 5 ke batas atas 10 adalah tepat 5 langkah.</p>
<h4>Batas Cakupan</h4><p>Tabel perbandingan m_i terhadap bias p.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab E. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus i(N - i) untuk permainan tidak adil p = 0,45.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi hubungan antara P_i (peluang menyerap di atas) dan batas fisik m_i &gt;= min(i, N - i).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menangkap kekeliruan hitung jika m_i keluar lebih kecil dari jarak terpendek ke batas.</p>
<h4>Poin bahasan</h4><p>Batas bawah mutlak: m_i &gt;= min(i, N - i).</p>
<h4>Definisi &amp; notasi</h4><p>Tidak mungkin waktu serapan rata-rata lebih singkat dari jumlah langkah minimum menuju batas terdekat.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah m_5 = 23,17 &gt;= min(5, 5) = 5.</p>
<h4>Contoh &amp; latihan</h4><p>Seluruh angka di Subbab D (6,25; 23,17; 25,00) &gt;= 5 -&gt; seluruhnya sah secara fisik. Latihan: Bila seorang siswa mendapat m_3 = 2 pada N = 10, mengapa jawabannya pasti salah? Kunci: Karena dari i = 3 dibutuhkan minimal 3 langkah untuk mencapai 0 dan 7 langkah untuk mencapai 10.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju jalan acak dengan batas menyerap di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju analisis formal rantai Markov berbatas menyerap di Bab 9. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Tidak memverifikasi batas bawah fisik m_i &gt;= min(i, N - i).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Jalan acak dengan batas menyerap</h2></summary>
<p><strong>Catatan:</strong> Bab 9 memandang jalan acak pada {0, 1, ..., N} sebagai rantai Markov menyerap lengkap dengan matriks transisi P dan bentuk kanonik (Q, R).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menuliskan matriks transisi P untuk N = 3 (status {0, 1, 2, 3}) dengan 0 dan 3 menyerap (P_{00} = P_{33} = 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan status menyerap (0, 3) dari status transien (1, 2) dalam matriks Q dan R.</p>
<h4>Poin bahasan</h4><p>Q = [[0, p], [q, 0]] (transien ke transien); R = [[q, 0], [0, p]] (transien ke menyerap).</p>
<h4>Definisi &amp; notasi</h4><p>Baris status menyerap hanya berisi 1 di diagonal utama dan 0 di kolom lain.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun matriks 2x2 Q (untuk {1, 2}) dan R (dari {1, 2} ke {0, 3}).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk p = 0,6, q = 0,4: Q = [[0; 0,6], [0,4; 0]] dan R = [[0,4; 0], [0; 0,6]]. Matriks fundamental M = (I - Q)^{-1} = [[1, -0,6], [-0,4, 1]]^{-1} = (1 / 0,76) [[1; 0,6], [0,4; 1]]. Latihan: Berapa determinan I - Q? Kunci: 1 - (0,6)(0,4) = 1 - 0,24 = 0,76.</p>
<h4>Batas Cakupan</h4><p>Bentuk matriks fundamental M = (I - Q)^{-1}.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.6.</p>
<h4>Kesalahan umum</h4><p>Memasukkan status menyerap 0 dan 3 ke dalam matriks transien Q.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi peluang serapan B = M * R dan waktu serapan rata-rata m = M * 1 terhadap rumus Bab 6 dan 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan bahwa metode matriks fundamental menghasilkan angka identik 100% dengan rumus tertutup.</p>
<h4>Poin bahasan</h4><p>B = (I - Q)^{-1} R; m = (I - Q)^{-1} [1, 1]^T.</p>
<h4>Definisi &amp; notasi</h4><p>Elemen M_{ij} menyatakan rata-rata banyaknya kunjungan ke status transien j sebelum terserap bila mulai dari i.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan matriks M dari Subbab A dengan R dan dengan vektor [1, 1]^T.</p>
<h4>Contoh &amp; latihan</h4><p>B = (1/0,76) [[0,4; 0,36], [0,16; 0,60]] = [[10/19; 9/19], [4/19; 15/19]] (EXACT MATCH dengan Bab 6B: u_1 = 10/19, u_2 = 4/19.). Waktu serapan: m_1 = (1 + 0,6)/0,76 = 1,6/0,76 = 40/19 ≈ 2,11; m_2 = 1,4/0,76 = 35/19 ≈ 1,84. Latihan: Cek m_1 dengan rumus Wald Bab 8C (N P_1 - 1)/(p - q). Kunci: (3(9/19) - 1)/0,2 = (8/19)/0,2 = 40/19 (identik).</p>
<h4>Batas Cakupan</h4><p>Audit silang matriks fundamental vs rumus tertutup.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.6.</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat membalik matriks 2x2 [[1, -p], [-q, 1]].</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keunggulan metode matriks fundamental untuk batas atau aturan langkah yang lebih rumit (misal boleh lompat +2 atau diam di tempat).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca tahu kapan memakai rumus tertutup (langkah sederhana +/-1) vs matriks (I - Q)^{-1} (aturan umum).</p>
<h4>Poin bahasan</h4><p>Untuk langkah umum (+/-1, 0, +2): rumus tertutup gagal, matriks fundamental tetap bekerja tepat.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap baris matriks M menunjukkan alokasi waktu kunjungan rata-rata di tiap posisi sebelum terserap.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih metode paling sederhana yang sesuai aturan langkah masalah.</p>
<h4>Contoh &amp; latihan</h4><p>Jika seorang pemain kadang seri (diam dengan peluang 0,2), cukup isi diagonal Q dengan 0,2 lalu hitung ulang (I - Q)^{-1}. Latihan: Apa dampak menambah peluang seri 0,2 terhadap peluang bangkrut u_i? Kunci: Tidak berubah (tetap sama.), hanya waktu serapan rata-rata naik 1/(1 - 0,2) = 1,25 kali lipat.</p>
<h4>Batas Cakupan</h4><p>Kapan memakai matriks fundamental vs rumus tertutup.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.6.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus m_i = i(N - i) saat ada peluang diam di tempat.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan tabel M, B, dan m untuk contoh N = 3 (p = 0,6, q = 0,4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki satu contoh lengkap yang mudah dirujuk kembali.</p>
<h4>Poin bahasan</h4><p>M_{11} = 25/19; M_{12} = 15/19; m_1 = 40/19.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah setiap baris M tepat sama dengan waktu serapan m_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek jumlah baris matriks B (= 1) dan jumlah baris matriks M (= m_i).</p>
<h4>Contoh &amp; latihan</h4><p>Baris 1 B: 10/19 + 9/19 = 1. Baris 1 M: 25/19 + 15/19 = 40/19 = m_1. Latihan: Cek jumlah baris 2 M. Kunci: 10/19 + 25/19 = 35/19 = m_2.</p>
<h4>Batas Cakupan</h4><p>Verifikasi baris matriks M dan B.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.6.</p>
<h4>Kesalahan umum</h4><p>Lupa memeriksa syarat jumlah baris B = 1.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih pembentukan matriks Q dan R untuk jalan acak adil N = 3 (p = q = 0,5) lalu menghitung M = (I - Q)^{-1}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi angka m_1 = m_2 = 2 dari rumus i(N - i).</p>
<h4>Poin bahasan</h4><p>Q = [[0; 0,5], [0,5; 0]]; det(I - Q) = 1 - 0,25 = 0,75.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap elemen diagonal M bernilai 4/3 dan luar diagonal bernilai 2/3.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (1/0,75) [[1; 0,5], [0,5; 1]] lalu jumlahkan barisnya.</p>
<h4>Contoh &amp; latihan</h4><p>M = [[4/3; 2/3], [2/3; 4/3]]. Waktu serapan m_1 = 4/3 + 2/3 = 2,00 dan m_2 = 2,00 (cocok dengan 1*(3-1) = 2.). Latihan: Berapa peluang bangkrut u_1 dari B = M * R? Kunci: (4/3)(0,5) = 2/3 (cocok dengan (3-1)/3 = 2/3.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju jalan acak dengan batas memantul di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju jalan acak berbatas memantul di Bab 10. Sumber: Ross (2023), Ch. 4.6.</p>
<h4>Kesalahan umum</h4><p>Salah mengalikan 1/0,75 (mengira 1,25 alih-alih 4/3 ≈ 1,333).</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Jalan acak dengan batas memantul</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menganalisis jalan acak pada {0, 1, ..., N} ketika satu atau kedua batas bersifat memantul (reflecting barrier), sehingga rantai menjadi tak tereduksi dan memiliki distribusi stasioner pi.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyusun matriks transisi dan distribusi stasioner pi untuk jalan acak dengan dua batas memantul: di 0 pasti ke 1, di N pasti ke N - 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai persamaan keseimbangan rinci pi_i * p = pi_{i+1} * q.</p>
<h4>Poin bahasan</h4><p>pi_{i+1} = (p / q) pi_i untuk 0 &lt;= i &lt;= N - 1 (untuk batas pantul murni: P_{01} = 1, P_{N,N-1} = 1).</p>
<h4>Definisi &amp; notasi</h4><p>Berbeda dengan batas menyerap, pada batas memantul tidak ada status akhir sehingga proses terus bergerak selamanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis semua pi_i dalam kelipatan pi_0 lalu normalkan agar jumlah total = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = 2, p = 0,6, q = 0,4 (status {0, 1, 2}): dari 0 ke 1 (peluang 1), dari 2 ke 1 (peluang 1), dari 1 ke 2 (0,6) dan ke 0 (0,4). Keseimbangan: pi_0(1) = pi_1(0,4) -&gt; pi_0 = 0,4 pi_1; pi_2(1) = pi_1(0,6) -&gt; pi_2 = 0,6 pi_1. Jumlah: (0,4 + 1 + 0,6) pi_1 = 2 pi_1 = 1 -&gt; pi = [0,20; 0,50; 0,30]. Latihan: Cek apakah pi * P = pi. Kunci: Kolom 0: 0,50(0,4)=0,20; Kolom 1: 0,20(1)+0,30(1)=0,50; Kolom 2: 0,50(0,6)=0,30 (eksak).</p>
<h4>Batas Cakupan</h4><p>Keseimbangan rinci pada dua batas memantul.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.8.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan P_{01} = 1 dan P_{N,N-1} = 1 (mengira tetap p dan q).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat batas pantul sebagian (di 0 tetap di 0 dengan peluang q, naik ke 1 dengan peluang p).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membedakan pantul murni (P_{01} = 1) dari pantul tertahan (P_{00} = q, P_{01} = p).</p>
<h4>Poin bahasan</h4><p>Pada pantul tertahan: pi_{i+1} = (p/q) pi_i berlaku seragam untuk SEMUA i = 0, ..., N - 1.</p>
<h4>Definisi &amp; notasi</h4><p>Pada pantul tertahan, distribusi stasioner menjadi deret geometri bersih pi_i = pi_0 (p/q)^i.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji N = 2, p = 0,6, q = 0,4 (p/q = 1,5) dengan pantul tertahan.</p>
<h4>Contoh &amp; latihan</h4><p>Kelipatan: [1; 1,5; 2,25]. Jumlah = 4,75 = 19/4. Maka pi = [4/19; 6/19; 9/19] ≈ [0,211; 0,316; 0,474]. Latihan: Bandingkan pi_1 pantul murni (0,500) vs pantul tertahan (0,316). Kunci: Lebih kecil pada pantul tertahan karena proses bisa diam di 0 dan 2.</p>
<h4>Batas Cakupan</h4><p>Perbedaan distribusi stasioner pantul murni vs tertahan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.8.</p>
<h4>Kesalahan umum</h4><p>Menyamakan distribusi stasioner pantul murni dan pantul tertahan.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan perilaku satu batas menyerap (0) dan satu batas memantul (N) sebagai model masa pakai alat atau stok kas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa jika 0 menyerap dan N memantul, peluang bangkrut akhirnya tetap 100%, namun ada waktu serapan rata-rata berhingga.</p>
<h4>Poin bahasan</h4><p>u_0 = 1, u_N = u_{N-1} (jika pantul murni di N).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk jalan acak adil (p = 0,5) dengan 0 menyerap dan N memantul murni: m_i = i(2N - i).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan m_i saat N memantul terhadap m_i = i(N - i) saat N menyerap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada N = 5, i = 5, p = 0,5: jika 5 menyerap, m_5 = 0. Jika 5 memantul murni, m_5 = 5(10 - 5) = 25 putaran sebelum akhirnya jatuh ke 0. Latihan: Hitung m_1 pada N = 5 (0 menyerap, 5 memantul, p = 0,5). Kunci: 1(10 - 1) = 9 putaran.</p>
<h4>Batas Cakupan</h4><p>Model campuran satu batas menyerap dan satu memantul.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus i(N - i) padahal batas N memantul.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat perbandingan ketiga jenis kondisi batas pada {0, 1, ..., N}: dua menyerap, dua memantul, dan campuran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat langsung membedakan apakah pertanyaan yang tepat adalah u_i/m_i atau pi.</p>
<h4>Poin bahasan</h4><p>Dua menyerap -&gt; u_i &amp; m_i. Dua memantul -&gt; distribusi stasioner pi. Campuran -&gt; pasti serap di 0, hitung m_i.</p>
<h4>Definisi &amp; notasi</h4><p>Konfirmasi bahwa distribusi stasioner pada pantul murni simetris (p = 0,5) adalah [1/(2N), 1/N, ..., 1/N, 1/(2N)].</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi jumlah pi pada N = 3, p = 0,5 (pantul murni).</p>
<h4>Contoh &amp; latihan</h4><p>pi = [1/6, 1/3, 1/3, 1/6]; jumlah = 1/6 + 2/6 + 2/6 + 1/6 = 1 (tepat). Latihan: Mengapa status ujung 0 dan N hanya mendapat bobot setengah status dalam? Kunci: Karena dari ujung hanya ada satu jalan masuk (dari tetangga), bukan dua.</p>
<h4>Batas Cakupan</h4><p>Tabel perbandingan tiga jenis batas jalan acak.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.8.</p>
<h4>Kesalahan umum</h4><p>Menjawab pi seragam [1/4, 1/4, 1/4, 1/4] untuk pantul murni p = 0,5.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan nilai stasioner pi = [0,20; 0,50; 0,30] dari Subbab 10A dengan rata-rata waktu kembali ke status 1: E[T_1] = 1 / pi_1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca membuktikan hubungan indah E[T_i] = 1 / pi_i pada rantai Markov rekuren positif.</p>
<h4>Poin bahasan</h4><p>E[T_i] = 1 / pi_i.</p>
<h4>Definisi &amp; notasi</h4><p>Makin besar peluang jangka panjang pi_i, makin singkat rata-rata waktu kembali ke status tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung 1 / pi_0, 1 / pi_1, dan 1 / pi_2 untuk Subbab 10A.</p>
<h4>Contoh &amp; latihan</h4><p>E[T_0] = 1 / 0,20 = 5 langkah. E[T_1] = 1 / 0,50 = 2 langkah (logis: dari 1 ke 0 atau 2 lalu pasti balik ke 1.). E[T_2] = 1 / 0,30 = 3,33 langkah. Latihan: Cek E[T_1] langsung dari langkah pertama. Kunci: Baik ke 0 (0,4) maupun ke 2 (0,6), langkah berikutnya pasti kembali ke 1 -&gt; selalu tepat 2 langkah.</p>
<h4>Batas Cakupan</h4><p>Verifikasi E[T_1] = 2 langsung dari geometri graf.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab F. Sumber: Norris (1997), Ch. 1.7.</p>
<h4>Kesalahan umum</h4><p>Mengira rantai dua batas memantul tidak periodik (padahal pantul murni tetap periodik berperiode 2.).</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan sifat jangka panjang: pada dua batas memantul murni (periode 2), pi tetap distribusi stasioner (rata-rata proporsi waktu) walau P^n tidak konvergen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan 'distribusi stasioner' dari 'distribusi limit P^n'.</p>
<h4>Poin bahasan</h4><p>Pantul murni bersifat periodik-2; pantul tertahan bersifat aperiodik.</p>
<h4>Definisi &amp; notasi</h4><p>Pada pantul tertahan (P_{00} = q &gt; 0), tidak ada siklus paritas sehingga P^n benar-benar konvergen ke pi.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah terdapat panah loop diri (P_{ii} &gt; 0) untuk memastikan aperiodisitas.</p>
<h4>Contoh &amp; latihan</h4><p>Di contoh Subbab 10B (pantul tertahan): P_{00} = 0,4 &gt; 0 dan P_{22} = 0,6 &gt; 0 -&gt; aperiodik. Sehingga P^n -&gt; pi = [4/19; 6/19; 9/19]. Latihan: Pada pantul murni N = 2 dari X_0 = 1, di mana saja posisi mungkin pada n genap vs n ganjil? Kunci: n genap pasti di {1}; n ganjil pasti di {0, 2}.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju fungsi pembangkit jalan acak di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju penggunaan fungsi pembangkit pada jalan acak di Bab 11. Sumber: Norris (1997), Ch. 1.8.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan P^n selalu konvergen ke pi pada setiap rantai Markov dua batas memantul.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Fungsi pembangkit pada jalan acak</h2></summary>
<p><strong>Catatan:</strong> Bab 11 memanfaatkan fungsi pembangkit peluang (PGF) G_X(s) = E[s^X] sebagai alat aljabar ringkas untuk menurunkan distribusi S_n serta waktu kembali pertama T_0.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menurunkan PGF satu langkah G_X(s) = p s + q s^{-1} dan PGF n langkah G_{S_n}(s) = (p s + q s^{-1})^n.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca langsung peluang P(S_n = x) sebagai koefisien s^x dalam ekspansi binomial.</p>
<h4>Poin bahasan</h4><p>G_X(s) = p s + q s^{-1}; G_{S_n}(s) = (p s + q s^{-1})^n.</p>
<h4>Definisi &amp; notasi</h4><p>Kebebasan langkah mengubah penjumlahan variabel acak menjadi perkalian PGF.</p>
<h4>Rumus &amp; prosedur</h4><p>Jabarkan (p s + q s^{-1})^3 dan baca koefisien s^3, s^1, s^{-1}, s^{-3}.</p>
<h4>Contoh &amp; latihan</h4><p>(ps + qs^{-1})^3 = p^3 s^3 + 3 p^2 q s^1 + 3 p q^2 s^{-1} + q^3 s^{-3}. Jadi P(S_3 = +1) = 3 p^2 q (untuk p = 0,6: 3*0,36*0,4 = 0,432, cocok dengan Bab 1B.). Latihan: Berapa koefisien s^0 pada ekspansi (ps + qs^{-1})^4? Kunci: C(4, 2) p^2 q^2 = 6 p^2 q^2.</p>
<h4>Batas Cakupan</h4><p>PGF penjumlahan langkah jalan acak.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menulis G_X(s) = ps + qs (lupa pangkat -1 untuk langkah turun.).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi momen pertama dan kedua langsung dari turunan G_{S_n}(s) di s = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi E[S_n] = G'_{S_n}(1) = n(p - q) dan G_{S_n}(1) = 1.</p>
<h4>Poin bahasan</h4><p>G_{S_n}(1) = (p + q)^n = 1; G'_{S_n}(1) = n(p - q).</p>
<h4>Definisi &amp; notasi</h4><p>Uji s = 1 selalu memverifikasi tidak ada kesalahan aljabar koefisien maupun pangkat.</p>
<h4>Rumus &amp; prosedur</h4><p>Turunkan (p s + q s^{-1})^n terhadap s lalu substitusi s = 1.</p>
<h4>Contoh &amp; latihan</h4><p>G'_{S_n}(s) = n (ps + qs^{-1})^{n-1} (p - qs^{-2}). Di s = 1: n (1)^{n-1} (p - q) = n(p - q) (cocok dengan Bab 4A.). Latihan: Hitung G''_{S_n}(1) untuk p = q = 0,5, n = 4. Kunci: G'(s) = 4(0,5s+0,5s^{-1})^3(0,5-0,5s^{-2}); turunan kedua di s=1 memberi 4(1)(1) = 4 -&gt; Var = G''(1) + G'(1) - G'(1)^2 = 4.</p>
<h4>Batas Cakupan</h4><p>Uji turunan PGF di s = 1.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan G'(1) saat menghitung Var dari G''(1).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rumus tertutup PGF waktu kembali pertama ke asal F(s) = 1 - sqrt(1 - 4 p q s^2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memperoleh kembali peluang f_0 = F(1) = 1 - |p - q| hanya dalam satu baris.</p>
<h4>Poin bahasan</h4><p>F(s) = E[s^{T_0}] = 1 - sqrt(1 - 4 p q s^2) (memakai 1 - 4pq = (p - q)^2).</p>
<h4>Definisi &amp; notasi</h4><p>Relasi pembaharuan G_0(s) = 1 / (1 - F(s)) = 1 / sqrt(1 - 4pqs^2) langsung menghubungkan semua kunjungan dengan kunjungan pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi s = 1 ke F(s) dan cek turunan F'(1) = 4pq / sqrt(1 - 4pq).</p>
<h4>Contoh &amp; latihan</h4><p>Di s = 1: F(1) = 1 - sqrt((p - q)^2) = 1 - |p - q|. Jika p = 0,5: F(1) = 1 - 0 = 1 (pasti kembali.), sedangkan F'(1) = 1/0 = inf (E[T_0] tak terhingga.). Latihan: Hitung F'(1) = E[T_0] secara bersyarat bila p = 0,6, q = 0,4? Kunci: 4(0,24) / 0,2 = 4,8 (momen pertama tak penuh; bagi f_0 = 0,8 -&gt; E[T_0 | T_0 &lt; inf] = 4,8/0,8 = 6 langkah.).</p>
<h4>Batas Cakupan</h4><p>PGF waktu kembali pertama F(s) = 1 - sqrt(1 - 4pqs^2).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira sqrt((p - q)^2) = p - q (lupa tanda nilai mutlak |p - q| saat p &lt; q.).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan ekspansi tiga suku pertama F(s) = 1 - sqrt(1 - 4pqs^2) untuk p = q = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memverifikasi koefisien s^2, s^4, s^6 tepat sama dengan Bab 5D.</p>
<h4>Poin bahasan</h4><p>1 - sqrt(1 - u) = (1/2) u + (1/8) u^2 + (1/16) u^3 + ... dengan u = 4 p q s^2.</p>
<h4>Definisi &amp; notasi</h4><p>Pada p = q = 0,5, u = s^2 sehingga koefisien langsung terbaca sebagai 1/2, 1/8, 1/16.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan tiga koefisien pertama dengan hasil Bab 5D.</p>
<h4>Contoh &amp; latihan</h4><p>P(T_0=2) = 1/2; P(T_0=4) = 1/8; P(T_0=6) = 1/16 (IDENTIK 100% dengan Bab 5D.). Latihan: Berapa P(T_0 = 2) bila p = 0,6, q = 0,4? Kunci: (1/2)(4*0,6*0,4) = 2pq = 0,48 (cocok: (+1,-1) atau (-1,+1).).</p>
<h4>Batas Cakupan</h4><p>Uji silang koefisien PGF waktu kembali pertama.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab E. Sumber: Norris (1997), Ch. 1.5.</p>
<h4>Kesalahan umum</h4><p>Mengira P(T_0 = 2) = 0,5 selalu tetap meski p != 0,5.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa cara PGF waktu serapan pertama G_{T_1}(s) = (1 - sqrt(1 - 4pqs^2)) / (2ps) memberi P(T_1 &lt; inf | S_0 = 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memverifikasi kembali hasil Bab 5E: G_{T_1}(1) = q/p (p &gt; q) atau 1 (p &lt;= q).</p>
<h4>Poin bahasan</h4><p>G_{T_1}(1) = (1 - |p - q|) / (2p).</p>
<h4>Definisi &amp; notasi</h4><p>Saat p &gt; q: (1 - (p - q)) / (2p) = (2q) / (2p) = q / p. Saat p &lt;= q: (1 - (q - p)) / (2p) = 2p / 2p = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan p = 0,6 dan p = 0,4 ke rumus (1 - |p - q|) / (2p).</p>
<h4>Contoh &amp; latihan</h4><p>p = 0,6: (1 - 0,2) / 1,2 = 0,8 / 1,2 = 2/3 = q/p. p = 0,4: (1 - 0,2) / 0,8 = 1,00. Latihan: Berapa peluang pernah turun 1 langkah dari S_0 = 1 saat p = 0,8? Kunci: q / p = 0,2 / 0,8 = 0,25 (25%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju kesalahan umum jalan acak di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju daftar kesalahan umum jalan acak di Bab 12. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa membagi 2p saat menghitung peluang serapan dari S_0 = 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum jalan acak</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah tiga kesalahan paling sering muncul pada jalan acak dan masalah penghancuran: salah syarat batas, salah pakai rumus simetris, dan salah hitung waktu serapan.</p>
<details>
<summary><h3>A. Salah memasang syarat batas</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kekeliruan menukar u_0 dan u_N atau menganggap batas memantul tetap bernilai 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih syarat batas tepat untuk tiga jenis masalah (bangkrut, menang, memantul).</p>
<h4>Poin bahasan</h4><p>Bangkrut u_i: u_0 = 1, u_N = 0. Menang P_i: P_0 = 0, P_N = 1. Waktu m_i: m_0 = m_N = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Menukar syarat batas u_0 dan u_N membalik jawaban dari peluang bangkrut menjadi peluang menang.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis syarat batas di baris paling atas sebelum mulai menghitung angka apa pun.</p>
<h4>Contoh &amp; latihan</h4><p>Jika soal menanyakan 'peluang mencapai target Rp1 juta' dari modal Rp200 ribu (p = 0,5, N = 10, i = 2), jawaban benar adalah P_2 = 2/10 = 20%, BUKAN 8/10 = 80%. Latihan: Berapa nilai m_0 dan m_N jika proses berhenti di kedua ujung? Kunci: Keduanya tepat 0 (tidak perlu langkah lagi.).</p>
<h4>Batas Cakupan</h4><p>Audit syarat batas sebelum berhitung.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju lupa peluang tak simetris di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Langsung menyubstitusi ke rumus (N - i)/N tanpa membaca apakah soal menanyakan kalah atau menang.</p>
</details>
<details>
<summary><h3>B. Lupa peluang tidak simetris</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan besarnya kesalahan ketika seseorang memakai rumus adil i / N untuk permainan dengan bias tipis seperti p = 0,48.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menyadari bias 2% dapat memangkas peluang menang secara drastis pada N besar.</p>
<h4>Poin bahasan</h4><p>Pada i = 25, N = 50, p = 0,48 (q = 0,52, r = 13/12 ≈ 1,0833).</p>
<h4>Definisi &amp; notasi</h4><p>Pada N = 50, pangkat r^{25} ≈ (1,0833)^{25} ≈ 7,39 jauh berbeda dari 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_25 = 1 / (1 + r^{25}) lalu bandingkan dengan 50% (rumus adil).</p>
<h4>Contoh &amp; latihan</h4><p>P_25 = 1 / (1 + 7,39) ≈ 11,9%. Rumus adil memberi 50% (MELESET lebih dari 4 kali lipat.). Latihan: Mengapa bias tipis p = 0,48 tidak terasa pada N = 2 tetapi fatal pada N = 50? Kunci: Karena r^1 = 1,083 dekat 1, sedangkan r^{25} = 7,39 sangat besar.</p>
<h4>Batas Cakupan</h4><p>Bukti kuantitatif bahaya memakai rumus adil saat p != 0,5.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju salah hitung waktu serapan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Membulatkan p = 0,48 menjadi 0,50 pada masalah modal besar N = 50.</p>
</details>
<details>
<summary><h3>C. Salah menghitung waktu serapan</h3></summary>
<p><strong>Catatan:</strong> Membedah kesalahan klasik menggunakan rumus adil m_i = i(N - i) pada p != 0,5 atau lupa suku '+1' pada persamaan beda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil waktu serapan memakai uji batas bawah min(i, N - i) dan identitas Wald.</p>
<h4>Poin bahasan</h4><p>Uji wajib: (1) m_i &gt;= min(i, N - i); (2) bila p != q, m_i = (N P_i - i) / (p - q).</p>
<h4>Definisi &amp; notasi</h4><p>Pada N = 50, i = 25, p = 0,48: rumus adil memberi 625 langkah, sedangkan rumus Wald memberi (50*0,119 - 25)/(-0,04) = 476 langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_i terlebih dulu lalu gunakan identitas Wald agar bebas kesalahan aljabar.</p>
<h4>Contoh &amp; latihan</h4><p>Jika seorang siswa menulis m_25 = 625 untuk p = 0,48, angka itu terlalu tinggi sekitar 31%. Latihan: Berapa selisih waktu serapan m_25 pada p = 0,48 vs adil p = 0,50? Kunci: 625 - 476 = 149 putaran lebih cepat selesai.</p>
<h4>Batas Cakupan</h4><p>Koreksi salah hitung waktu serapan tak simetris.</p>
<h4>Keterkaitan</h4><p>Menuju SOP perbaikan di Subbab D. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Melupakan tanda minus pada pembagi (p - q) saat p &lt; q.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menyusun ceklis 4 langkah wajib sebelum melaporkan hasil setiap soal jalan acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menangkap seluruh kesalahan utama secara cepat dan konsisten.</p>
<h4>Poin bahasan</h4><p>Ceklis: (1) cek paritas; (2) cek p = 0,5 vs p != 0,5; (3) cek syarat batas u/P; (4) uji balik persamaan beda / P + u = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat langkah menjamin jawaban sah secara fisis maupun aljabar.</p>
<h4>Rumus &amp; prosedur</h4><p>Terapkan ceklis secara berurutan pada setiap penyelesaian masalah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal N = 3, i = 1, p = 0,6: pastikan P_1 + u_1 = 1 dan m_1 &gt;= 1 sebelum menyerahkan jawaban. Latihan: Apa langkah pertama bila seorang analis ragu apakah batas 0 berupa pantul atau serap? Kunci: Baca ulang apakah proses 'berhenti' (serap) atau 'memantul balik' (pantul) saat menyentuh 0.</p>
<h4>Batas Cakupan</h4><p>SOP validasi empat langkah jalan acak.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji P_i + u_i = 1.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat ringkasan empat kesalahan utama beserta angka pembuktiannya ke satu blok catatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki daftar pengingat tajam sebelum masuk ke paket latihan Bab 13 dan 14.</p>
<h4>Poin bahasan</h4><p>Empat pasang (Kesalahan -&gt; Koreksi Baku).</p>
<h4>Definisi &amp; notasi</h4><p>Catatan ini menutup bagian teori utama Buku 25.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun ringkasan padat untuk keempat poin Subbab A sampai D.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan: (1) Tulis syarat batas di baris pertama; (2) Jangan bulatkan p = 0,48 ke 0,50; (3) Pakai Wald untuk m_i tak simetris; (4) Wajib uji P + u = 1 dan paritas. Latihan: Pada S_0 = 0, n = 7, mungkinkah posisi akhir S_7 = 2? Kunci: Tidak mungkin (paritas berbeda).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan posisi Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju paket latihan posisi setelah n langkah di Bab 13. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyebut paritas tidak penting pada jumlah langkah kecil.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan posisi setelah n langkah</h2></summary>
<p><strong>Catatan:</strong> Bab 13 menyediakan latihan terstruktur menghitung peluang posisi S_n untuk jalan acak simetris, tak simetris, soal campuran, dan pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal simetris</h3></summary>
<p><strong>Catatan:</strong> Dua soal menghitung P(S_6 = 0), P(S_6 &gt;= 4), dan E[S_n]/SD(S_n) pada jalan acak simetris p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih menggunakan koefisien binomial dan paritas tanpa salah.</p>
<h4>Poin bahasan</h4><p>Soal 1: S_0 = 0, n = 6 -&gt; cari P(S_6 = 0) dan P(S_6 &gt;= 4). Soal 2: S_0 = 2, n = 8 -&gt; cari P(S_8 = 2).</p>
<h4>Definisi &amp; notasi</h4><p>Pada Soal 2, kembali ke posisi awal S_0 = 2 berarti k = 4 dari 8 langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi target ke k = (x - S_0 + n)/2 lalu bagi C(n, k) dengan 2^n.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: P(S_6=0) = 20/64 = 0,3125; P(S_6&gt;=4) = (6+1)/64 = 7/64 ≈ 0,1094. Latihan: Selesaikan Soal 2 (S_0 = 2, n = 8). Kunci: C(8, 4) / 256 = 70 / 256 = 35/128 ≈ 0,2734.</p>
<h4>Batas Cakupan</h4><p>Latihan dasar jalan acak simetris.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju soal tak simetris di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung C(8, 4) sebagai 56 alih-alih 70.</p>
</details>
<details>
<summary><h3>B. Soal tak simetris</h3></summary>
<p><strong>Catatan:</strong> Menghitung P(S_4 = 2) dan E[S_4], SD(S_4) dari S_0 = 0 untuk p = 0,75, q = 0,25.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil menangani pecahan sederhana 3/4 dan 1/4.</p>
<h4>Poin bahasan</h4><p>k = (2 + 4)/2 = 3; p = 3/4, q = 1/4.</p>
<h4>Definisi &amp; notasi</h4><p>Ekspektasi E[S_4] = 4(0,5) = +2 tepat jatuh di target x = 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung C(4, 3) (3/4)^3 (1/4)^1, E[S_4], dan SD(S_4).</p>
<h4>Contoh &amp; latihan</h4><p>P(S_4 = 2) = 4 * (27/64) * (1/4) = 27/64 ≈ 0,4219. E[S_4] = 2,00; Var(S_4) = 4(4)(3/4)(1/4) = 3 -&gt; SD = sqrt(3) ≈ 1,732. Latihan: Berapa P(S_4 = 4)? Kunci: (3/4)^4 = 81/256 ≈ 0,3164.</p>
<h4>Batas Cakupan</h4><p>Latihan posisi tak simetris dengan pecahan eksak.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa bahwa E[S_4] = 2 membutuhkan 4pq = 3/4 untuk variansnya.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menentukan apakah masing-masing kejadian memiliki peluang 0 atau &gt; 0, lalu menaksir peluangnya dengan CLT untuk n = 100.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menggabungkan uji paritas cepat dan pendekatan Normal.</p>
<h4>Poin bahasan</h4><p>A: P(S_7 = 2) dari S_0 = 0. B: P(S_100 &gt;= 20) dari S_0 = 0 (p = 0,5).</p>
<h4>Definisi &amp; notasi</h4><p>Uji paritas selalu dijalankan sebelum menghitung rumus apa pun.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek paritas untuk A; gunakan Z = (20 - 0)/10 untuk B.</p>
<h4>Contoh &amp; latihan</h4><p>A: paritas beda -&gt; peluang tepat 0. B: E = 0, SD = sqrt(100) = 10 -&gt; Z = 2,0 -&gt; P(Z &gt;= 2,0) ≈ 0,0228 (2,3%.). Latihan: Berapa kira-kira P(S_100 &gt;= 10) pada p = 0,5? Kunci: Z = 1,0 -&gt; sekitar 15,9%.</p>
<h4>Batas Cakupan</h4><p>Gabungan uji paritas dan hampiran Normal.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Langsung memasukkan A ke rumus Normal tanpa memeriksa paritasnya.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Membahas pembuktian total seluruh peluang S_4 pada Soal 13B (p = 3/4, q = 1/4).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketepatan pecahan dengan penyebut sama 256.</p>
<h4>Poin bahasan</h4><p>k = 0, 1, 2, 3, 4 -&gt; penyebut 256.</p>
<h4>Definisi &amp; notasi</h4><p>Jumlah pembilang harus tepat 256.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kelima suku C(4,k) 3^k / 256.</p>
<h4>Contoh &amp; latihan</h4><p>k=0: 1; k=1: 12; k=2: 54; k=3: 108; k=4: 81. Cek jumlah: 1 + 12 + 54 + 108 + 81 = 256/256 = 1. Latihan: Cek P(S_4 = 2) = 108/256. Kunci: Disederhanakan bagi 4 menjadi 27/64 (exact match.).</p>
<h4>Batas Cakupan</h4><p>Verifikasi tertutup distribusi Binomial pecahan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Tidak menyederhanakan dan tidak memeriksa jumlah pembilang terhadap 4^4 = 256.</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan P(S_100 &gt;= 20) bila p dinaikkan sedikit menjadi 0,55 (q = 0,45).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengamati lonjakan drastis peluang di ekor kanan akibat drift kecil.</p>
<h4>Poin bahasan</h4><p>E[S_100] = 100(0,10) = 10; SD(S_100) = 2 sqrt(100 * 0,2475) ≈ 9,95.</p>
<h4>Definisi &amp; notasi</h4><p>Pergeseran rata-rata dari 0 ke +10 menggeser skor Z dari 2,0 menjadi 1,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Z = (20 - 10) / 9,95 dan bandingkan dengan 2,3% pada p = 0,5.</p>
<h4>Contoh &amp; latihan</h4><p>Z = 10 / 9,95 ≈ 1,005 -&gt; P(S_100 &gt;= 20) ≈ 15,7% (melonjak hampir 7 KALI LIPAT dari 2,3%.). Latihan: Berapa peluang S_100 &gt;= 0 pada p = 0,55? Kunci: Z = -1,005 -&gt; sekitar 84,3%.</p>
<h4>Batas Cakupan</h4><p>Sensitivitas peluang ekor terhadap bias p kecil.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab F. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyangka kenaikan p dari 0,50 ke 0,55 hanya menaikkan P(S_100 &gt;= 20) sebesar 5%.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan antara P(S_n &gt;= N) (posisi di langkah n) dan P(max_{k&lt;=n} S_k &gt;= N) (pernah menyentuh N sebelum atau di langkah n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenal prinsip refleksi: untuk jalan acak simetris, peluang pernah menyentuh N adalah hampir 2x peluang berada &gt;= N di langkah n.</p>
<h4>Poin bahasan</h4><p>Prinsip refleksi (p = 0,5, S_0 = 0): P(M_n &gt;= a) = 2 P(S_n &gt;= a) - P(S_n = a) untuk a &gt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Posisi akhir S_n bisa kembali turun setelah sempat menyentuh batas atas a.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P(M_4 &gt;= 2) pada p = 0,5 dari P(S_4 = 2) = 4/16 dan P(S_4 = 4) = 1/16.</p>
<h4>Contoh &amp; latihan</h4><p>P(S_4 &gt;= 2) = 5/16. Maka P(M_4 &gt;= 2) = 2(5/16) - 4/16 = 6/16 = 0,375 (lebih besar dari 5/16 = 0,3125.). Latihan: Hitung P(M_4 &gt;= 4). Kunci: 2(1/16) - 1/16 = 1/16 (masuk akal: hanya lintasan +1,+1,+1,+1.).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju latihan penghancuran di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju paket latihan masalah penghancuran di Bab 14. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap P(pernah menyentuh a) sama dengan P(S_n &gt;= a).</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Latihan penghancuran</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menyediakan latihan terstruktur menyelesaikan masalah penghancuran penjudi pada dua batas, tiga titik uji, soal campuran, dan pembahasan.</p>
<details>
<summary><h3>A. Soal dua batas</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang menang P_i, bangkrut u_i, dan waktu serapan rata-rata m_i untuk N = 6, i = 2, p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terlatih menggunakan rumus adil secara tepat dan cepat.</p>
<h4>Poin bahasan</h4><p>P_2 = 2/6; u_2 = 4/6; m_2 = 2(4) = 8.</p>
<h4>Definisi &amp; notasi</h4><p>Ketiga angka dihitung dalam hitungan detik bila p = 0,5 teridentifikasi benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_2, u_2, dan m_2 lalu cek P_2 + u_2 = 1.</p>
<h4>Contoh &amp; latihan</h4><p>P_2 = 1/3 ≈ 33,3%; u_2 = 2/3 ≈ 66,7%; m_2 = 8 putaran. Latihan: Bila modal awal dinaikkan menjadi i = 4 (N tetap 6), berapa P_4 dan m_4? Kunci: P_4 = 2/3 ≈ 66,7%; m_4 = 4(2) = 8 putaran (sama lamanya dengan i = 2.).</p>
<h4>Batas Cakupan</h4><p>Latihan dua batas pada permainan adil.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju perbandingan tiga batas di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira waktu serapan m_4 lebih lama daripada m_2 pada N = 6.</p>
</details>
<details>
<summary><h3>B. Soal tiga batas</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tiga target batas atas berbeda (N = 5, 8, dan 12) dari modal awal tetap i = 3 dengan p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca melihat pengaruh langsung menaikkan target kemenangan terhadap peluang bangkrut dan lama permainan.</p>
<h4>Poin bahasan</h4><p>P_3(N) = 3 / N; m_3(N) = 3 (N - 3).</p>
<h4>Definisi &amp; notasi</h4><p>Target makin ambisius membuat peluang menang turun drastis sementara waktu tunggu membengkak.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_3, u_3, dan m_3 untuk ketiga nilai N.</p>
<h4>Contoh &amp; latihan</h4><p>N=5: menang 60,0%, bangkrut 40,0%, m=6. N=8: menang 37,5%, bangkrut 62,5%, m=15. N=12: menang 25,0%, bangkrut 75,0%, m=27. Latihan: Berapa target N agar peluang menang pemain i = 3 tepat 20%? Kunci: 3 / N = 0,20 -&gt; N = 15.</p>
<h4>Batas Cakupan</h4><p>Sensitivitas peluang menang terhadap kenaikan target N.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan menaikkan target sedikit saja tidak banyak mengubah risiko bangkrut.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menghitung P_2 dan m_2 pada N = 4 untuk p = 0,4 (tidak adil) dan membandingkannya terhadap hasil p = 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menguasai pemakaian rumus r = q/p dan identitas Wald.</p>
<h4>Poin bahasan</h4><p>r = 0,6 / 0,4 = 1,5; i = N/2 = 2 -&gt; P_2 = 1 / (1 + r^2).</p>
<h4>Definisi &amp; notasi</h4><p>Karena i = N/2, trik aljabar P_{N/2} = 1 / (1 + r^{N/2}) mempercepat perhitungan secara dramatis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_2 = 1 / (1 + 2,25) lalu m_2 = (4 P_2 - 2) / (-0,2).</p>
<h4>Contoh &amp; latihan</h4><p>P_2 = 1 / 3,25 = 4/13 ≈ 0,3077 (30,8% vs 50% adil.). Waktu serapan: m_2 = (16/13 - 26/13) / (-0,2) = (-10/13) / (-1/5) = 50/13 ≈ 3,85 putaran (vs 4,00 adil.). Latihan: Berapa peluang bangkrut u_2? Kunci: 9/13 ≈ 69,2%.</p>
<h4>Batas Cakupan</h4><p>Gabungan rumus cepat N/2 dan identitas Wald.</p>
<h4>Keterkaitan</h4><p>Menuju pembahasan lengkap di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung (1,5)^2 sebagai 3,0 alih-alih 2,25.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi angka P_2 = 4/13 dan m_2 = 50/13 pada Soal 14C lewat sistem persamaan beda 3 variabel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memastikan 100% keakuratan jawaban dengan substitusi balik langsung.</p>
<h4>Poin bahasan</h4><p>p = 0,4, q = 0,6; cek m_2 = 1 + 0,4 m_3 + 0,6 m_1.</p>
<h4>Definisi &amp; notasi</h4><p>Karena m_1 = (4 P_1 - 1)/(-0,2) dan m_3 = (4 P_3 - 3)/(-0,2), seluruh nilai saling mengunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_1 = 4/13 * 0,4 = 1,6/13? Hitung langsung via persamaan: P_1 = 0,4 P_2 = 1,6/13; P_3 = 0,4(1) + 0,6 P_2 = 7,6/13.</p>
<h4>Contoh &amp; latihan</h4><p>Dari P_1 = 1,6/13: m_1 = (6,4/13 - 13/13)/(-0,2) = 33/13. Dari P_3 = 7,6/13: m_3 = (30,4/13 - 39/13)/(-0,2) = 43/13. Cek m_2: 1 + 0,4(43/13) + 0,6(33/13) = 1 + (17,2 + 19,8)/13 = 1 + 37/13 = 50/13 (eksak). Latihan: Cek P_2 = 0,4 P_3 + 0,6 P_1. Kunci: 0,4(7,6/13) + 0,6(1,6/13) = (3,04 + 0,96)/13 = 4/13 (cocok).</p>
<h4>Batas Cakupan</h4><p>Audit penuh tiga titik persamaan beda.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab E. Sumber: Norris (1997), Ch. 1.3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan uji balik persamaan beda pada pecahan bertingkat.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa P_1 &lt; P_2 &lt; P_3 dan m_2 &gt;= 2 terpenuhi pada hasil Subbab 14D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonfirmasi kemonotonan peluang menang terhadap modal awal.</p>
<h4>Poin bahasan</h4><p>0 = P_0 &lt; P_1 &lt; P_2 &lt; P_3 &lt; P_4 = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Peluang menang wajib selalu naik seiring bertambahnya modal awal i.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan P_0 sampai P_4 dan cek tanda selisih.</p>
<h4>Contoh &amp; latihan</h4><p>0 &lt; 1,6/13 &lt; 4/13 &lt; 7,6/13 &lt; 1 (naik monoton.). Dan m_2 = 3,85 &gt;= min(2, 2) = 2 (sah). Latihan: Mana yang lebih besar antara m_1 = 33/13 dan m_3 = 43/13 pada p = 0,4? Kunci: m_3 (43/13 ≈ 3,31 &gt; 2,54) karena dari modal 3, drift negatif menyeret perlahan ke 0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju soal cerita modal pedagang kecil di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju soal cerita modal pedagang kecil di Bab 15. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira m_1 dan m_3 tetap simetris sama saat p = 0,4.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita modal pedagang kecil</h2></summary>
<p><strong>Catatan:</strong> Bab 15 menerapkan masalah penghancuran penjudi pada kasus bisnis nyata: seorang pedagang kecil mengelola cadangan kas harian terhadap risiko untung/rugi Rp100.000.</p>
<details>
<summary><h3>A. Membaca aturan</h3></summary>
<p><strong>Catatan:</strong> Menerjemahkan modal kas awal Rp300.000, target kas aman Rp800.000, dan fluktuasi harian +/- Rp100.000 (peluang untung p = 0,55).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menormalkan seluruh nominal rupiah ke satuan integer i, N.</p>
<h4>Poin bahasan</h4><p>Satuan = Rp100.000 -&gt; i = 3, N = 8, p = 0,55, q = 0,45.</p>
<h4>Definisi &amp; notasi</h4><p>Normalisasi satuan mencegah angka nol berlebihan dan langsung cocok dengan rumus standar.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi modal awal dan target kas dengan besar langkah Rp100.000.</p>
<h4>Contoh &amp; latihan</h4><p>Modal awal = 300k/100k = 3; target aman = 800k/100k = 8; peluang hari untung p = 0,55; peluang hari rugi q = 0,45 (r = 9/11 ≈ 0,8182). Latihan: Apa arti bisnis batas bawah i = 0? Kunci: Kas habis total (kehabisan modal kerja / bangkrut).</p>
<h4>Batas Cakupan</h4><p>Normalisasi satuan kasus modal usaha.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju penyusunan jalan acak di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Memakai i = 300.000 dan N = 800.000 langsung ke pangkat r^i.</p>
</details>
<details>
<summary><h3>B. Menyusun jalan acak</h3></summary>
<p><strong>Catatan:</strong> Menyusun model jalan acak terbatas S_n in {0, 1, ..., 8} dengan asumsi hari-hari perdagangan saling bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebutkan asumsi penyederhanaan (langkah tetap, independensi harian) secara jujur.</p>
<h4>Poin bahasan</h4><p>S_{n+1} = S_n + X_{n+1}; berhenti jika S_n = 0 atau S_n = 8.</p>
<h4>Definisi &amp; notasi</h4><p>Mengakui asumsi independensi harian membantu pembaca waspada saat ada musiman panjang (misal hujan 5 hari berturut-turut).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat domain, titik awal, p, q, dan kedua syarat berhenti.</p>
<h4>Contoh &amp; latihan</h4><p>Domain: {0, 1, ..., 8}, S_0 = 3, p = 0,55, q = 0,45, batas serap di 0 (bangkrut) dan 8 (target dana darurat). Latihan: Apakah model ini mengasumsikan pedagang mengambil uang pribadi dari kas di tengah jalan? Kunci: Tidak; bila ada penarikan tetap, model berubah menjadi drift berbeda.</p>
<h4>Batas Cakupan</h4><p>Perumusan asumsi bisnis model jalan acak.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju perhitungan kuantitatif di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan asumsi independensi harian ketika menerapkan model ke dunia nyata.</p>
</details>
<details>
<summary><h3>C. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang mencapai target kas Rp800.000 (P_3), risiko bangkrut (u_3), dan rata-rata hari menuju salah satu batas (m_3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca terampil mengevaluasi r^3 dan r^8 dengan ketelitian 4 desimal.</p>
<h4>Poin bahasan</h4><p>r = 9/11 ≈ 0,8182; r^3 ≈ 0,5477; r^8 ≈ 0,2008.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan identitas Wald m_3 = (8 P_3 - 3) / (p - q) untuk menghitung waktu rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_3 = (1 - r^3) / (1 - r^8), u_3 = 1 - P_3, dan m_3.</p>
<h4>Contoh &amp; latihan</h4><p>P_3 = (1 - 0,5477) / (1 - 0,2008) = 0,4523 / 0,7992 = 0,5659 (56,6% mencapai target Rp800k.). Risiko bangkrut u_3 = 43,4%. Rata-rata hari: m_3 = (8*0,5659 - 3) / 0,10 = 1,5264 / 0,10 ≈ 15,3 hari. Latihan: Hitung peluang mencapai target jika modal awal dinaikkan menjadi Rp400.000 (i = 4, r^4 ≈ 0,4481). Kunci: (1 - 0,4481) / 0,7992 = 69,1% (risiko bangkrut turun ke 31,0%.).</p>
<h4>Batas Cakupan</h4><p>Perhitungan utuh risiko bisnis pedagang kecil.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan manajerial di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Membulatkan r = 0,818 menjadi 0,80 sehingga P_3 melenceng beberapa persen.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rekomendasi modal cadangan bagi pedagang: meski usaha harian untung (p = 0,55 &gt; 0,5), modal Rp300k masih mengandung risiko bangkrut 43,4%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memberikan saran praktis menaikkan cadangan kas awal untuk menekan risiko bangkrut.</p>
<h4>Poin bahasan</h4><p>i = 3 -&gt; bangkrut 43,4%. i = 4 -&gt; bangkrut 31,0%. i = 5 -&gt; bangkrut 20,7%.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahan modal Rp200.000 (dari 300k ke 500k) memangkas risiko bangkrut lebih dari setengahnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai tambah setiap tambahan Rp100.000 modal awal terhadap penurunan u_i.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan modal awal dari Rp300k ke Rp500k meningkatkan peluang tembus target Rp800k dari 56,6% menjadi 79,3% (naik +22,7 poin persen). Latihan: Apakah menaikkan p ke 0,60 juga efektif menurunkan risiko? Kunci: Ya, jauh lebih efektif lagi karena membalik rasio r menjadi 2/3 ≈ 0,667.</p>
<h4>Batas Cakupan</h4><p>Wawasan manajemen risiko modal kerja.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Merasa aman memulai usaha bermodal Rp300k semata karena rata-rata laba harian positif.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel ringkasan skenario modal i = 3, 4, 5 lengkap dengan P_i, u_i, dan m_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca siap mempresentasikan rekomendasi modal dalam format yang ringkas.</p>
<h4>Poin bahasan</h4><p>Kolom: Modal Awal | P_target (800k) | Risiko Bangkrut | Rata-rata Hari.</p>
<h4>Definisi &amp; notasi</h4><p>Semua angka disusun berdampingan sehingga trade-off modal vs risiko langsung terbaca.</p>
<h4>Rumus &amp; prosedur</h4><p>Lengkapi ketiga baris dari perhitungan Subbab C dan D.</p>
<h4>Contoh &amp; latihan</h4><p>Rp300k (i=3): 56,6% | 43,4% | 15,3 hr. Rp400k (i=4): 69,0% | 31,0% | 15,2 hr. Rp500k (i=5): 79,3% | 20,7% | 13,4 hr (r^5 ≈ 0,3667). Latihan: Mengapa rata-rata hari hampir tetap (~15 hari) di ketiga skenario? Kunci: Karena semakin dekat ke target 8, waktu ke atas makin singkat.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju penaksiran peluang bangkrut di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju teknik menaksir peluang bangkrut di Bab 16. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan rata-rata hari m_i sebagai tolok ukur kecepatan pencapaian target.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Menaksir peluang bangkrut</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mengajarkan cara menaksir batas atas dan batas bawah peluang bangkrut dengan cepat tanpa kalkulator penuh menggunakan rumus limit r^i.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan peluang bangkrut tepat u_i pada N berhingga (N = 8, 12, 20) terhadap taksiran batas atas tak terhingga r^i (p &gt; q).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan r^i sebagai taksiran cepat yang selalu konservatif (sedikit lebih tinggi dari nilai eksak.).</p>
<h4>Poin bahasan</h4><p>Untuk p &gt; q (r = q/p &lt; 1): u_i(N) = (r^i - r^N) / (1 - r^N) &lt;= r^i.</p>
<h4>Definisi &amp; notasi</h4><p>Sifat ketidaksamaan ini selalu berlaku karena r^N &gt; 0 mengurang pembilang lebih cepat dibanding penyebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan r^i terhadap u_i(N) untuk i = 5, p = 0,6 (r = 2/3).</p>
<h4>Contoh &amp; latihan</h4><p>Batas atas tak terhingga: r^5 = (2/3)^5 = 32/243 ≈ 13,17%. Nilai eksak N = 12: u_5(12) ≈ 12,50%. Nilai eksak N = 20: u_5(20) ≈ 13,14% (selisih hanya 0,03 poin persen.). Latihan: Kapan taksiran r^i sangat dekat dengan u_i(N)? Kunci: Saat N - i cukup besar sehingga r^N sangat kecil.</p>
<h4>Batas Cakupan</h4><p>Taksiran cepat konservatif peluang bangkrut r^i.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan kewajaran di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Memakai r^i untuk kasus p &lt;= 0,5 (gagal karena r &gt;= 1.).</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah taksiran u_i selalu jatuh di dalam rentang logis [0, 1] dan di bawah batas adil (N - i)/N saat p &gt; 0,5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki dua patokan cepat untuk langsung mendeteksi salah hitung.</p>
<h4>Poin bahasan</h4><p>Saat p &gt; 0,5: 0 &lt;= u_i &lt;= min(r^i, (N - i)/N).</p>
<h4>Definisi &amp; notasi</h4><p>Permainan menguntungkan tidak mungkin lebih berisiko daripada permainan adil.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan u_5(12) = 12,5% dengan batas atas r^5 = 13,2% dan batas adil 7/12 = 58,3%.</p>
<h4>Contoh &amp; latihan</h4><p>12,5% &lt;= 13,2% &lt;= 58,3% -&gt; 100% wajar. Sebaliknya bila p &lt; 0,5, wajib u_i &gt; (N - i)/N. Latihan: Bila pada p = 0,55, i = 4, N = 10 seseorang mendapat u_4 = 0,72, mengapa langsung ketahuan salah? Kunci: Karena melebihi batas adil (10 - 4)/10 = 0,60.</p>
<h4>Batas Cakupan</h4><p>Uji pembanding terhadap batas adil (N - i)/N.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Tidak membandingkan hasil tak simetris terhadap patokan adil (N - i)/N.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan aturan eksponensial: berapa modal awal i* agar risiko bangkrut u_i turun di bawah target alpha (misal 5%)?</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung i* &gt;= ln(alpha) / ln(q / p) pada p &gt; q.</p>
<h4>Poin bahasan</h4><p>r^i &lt;= alpha -&gt; i &gt;= ln(alpha) / ln(r) = ln(1/alpha) / ln(p/q).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ini merupakan rumus modal minimum (solvency capital) paling sederhana dalam teori risiko.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan alpha = 0,05 dan p = 0,6 (q = 0,4 -&gt; p/q = 1,5).</p>
<h4>Contoh &amp; latihan</h4><p>ln(1/0,05) = ln(20) = 2,9957; ln(1,5) = 0,4055. Maka i* &gt;= 2,9957 / 0,4055 = 7,39 -&gt; bulatkan ke atas menjadi i* = 8 unit modal. Verifikasi: (2/3)^8 = 256/6561 = 3,90% (&lt; 5%.). Latihan: Berapa i* untuk menekan risiko di bawah 1% (ln 100 = 4,605)? Kunci: 4,605 / 0,4055 = 11,36 -&gt; 12 unit modal.</p>
<h4>Batas Cakupan</h4><p>Rumus modal minimum pengaman risiko alpha.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Membulatkan i* ke bawah (7,39 -&gt; 7) sehingga risiko masih di atas 5% ((2/3)^7 = 5,85%).</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel modal minimum i* untuk target risiko 10%, 5%, dan 1% pada p = 0,55 dan p = 0,60.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel acuan cepat kebutuhan modal cadangan.</p>
<h4>Poin bahasan</h4><p>p = 0,55 (ln(p/q) = 0,2007); p = 0,60 (ln(p/q) = 0,4055).</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa saat keunggulan p - q turun setengahnya (0,20 ke 0,10), modal pengaman yang dibutuhkan melonjak dua kali lipat.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ceil(ln(1/alpha) / ln(p/q)) untuk ketiga target alpha.</p>
<h4>Contoh &amp; latihan</h4><p>Target 10% (ln=2,303): p=0,55 -&gt; 12 unit; p=0,60 -&gt; 6 unit. Target 5% (ln=2,996): p=0,55 -&gt; 15 unit; p=0,60 -&gt; 8 unit. Target 1% (ln=4,605): p=0,55 -&gt; 23 unit; p=0,60 -&gt; 12 unit. Latihan: Apa pelajaran utama perbandingan dua kolom p tersebut? Kunci: Margin keuntungan kecil membutuhkan bantalan modal cadangan hampir 2x lebih besar.</p>
<h4>Batas Cakupan</h4><p>Tabel modal minimum terhadap p dan alpha.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan melangkah acak di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa menggunakan fungsi pembulatan ke atas (ceil).</p>
</details>
<details>
<summary><h3>E. Latihan melangkah acak</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan i* untuk target risiko 5% pada p = 0,70, q = 0,30.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ln(p/q) dan mengecek balik dengan pangkat (q/p)^{i*}.</p>
<h4>Poin bahasan</h4><p>p/q = 7/3 ≈ 2,333; ln(7/3) ≈ 0,8473.</p>
<h4>Definisi &amp; notasi</h4><p>Karena keunggulan sangat kuat (p = 0,70), modal cadangan yang diperlukan jauh lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi ln(20) = 2,9957 dengan 0,8473 lalu bulatkan ke atas.</p>
<h4>Contoh &amp; latihan</h4><p>i* = ceil(2,9957 / 0,8473) = ceil(3,54) = 4 unit modal. Cek balik: (3/7)^4 = 81/2401 = 3,37% (&lt;= 5%, aman.). Latihan: Cek apakah i = 3 masih aman? Kunci: (3/7)^3 = 27/343 = 7,87% (&gt; 5%, belum aman.).</p>
<h4>Batas Cakupan</h4><p>Latihan penentuan dan uji balik modal minimum.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab F. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan uji balik (q/p)^{i*} &lt;= alpha.</p>
</details>
<details>
<summary><h3>F. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa untuk kasus N berhingga, modal i* dari rumus tak terhingga selalu menjamin u_{i*}(N) &lt; alpha.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca yakin bahwa rumus cepat r^i aman dipakai sebagai batas konservatif pada setiap N.</p>
<h4>Poin bahasan</h4><p>u_{i*}(N) &lt; r^{i*} &lt;= alpha untuk semua N &gt; i*.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk N sangat besar, u_{i*}(N) mendekati r^{i*} dari bawah tanpa pernah melampauinya.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi dengan contoh kecil N = 6, i* = 4, p = 0,7.</p>
<h4>Contoh &amp; latihan</h4><p>r = 3/7 -&gt; r^4 = 0,0337, r^6 = 0,0062. u_4(6) = (0,0337 - 0,0062)/(1 - 0,0062) = 0,0277 (2,77% &lt; 3,37% &lt; 5%.). Latihan: Apa syarat mutlak agar sifat konservatif ini berlaku? Kunci: p &gt; q (r &lt; 1).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju jalan acak dan model terapan di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju contoh terapan jalan acak lintas disiplin di Bab 17. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan batas atas r^i untuk menghitung risiko ketika p &lt; 0,5.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Jalan acak dan model terapan</h2></summary>
<p><strong>Catatan:</strong> Bab 17 memperlihatkan luasnya penerapan jalan acak diskret pada tiga domain nyata: difusi partikel (fisika), model harga saham binomial (keuangan), dan gerak pencarian/antrean (ilmu komputer).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan analogi langsung antara jalan acak simetris 1D dan difusi partikel satu dimensi (model gerak Brown diskret).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung akar rata-rata kuadrat perpindahan (RMS distance) d_RMS = sqrt(n) * Delta_x.</p>
<h4>Poin bahasan</h4><p>S_n = sum X_i * Delta_x; E[S_n] = 0; sqrt(Var(S_n)) = sqrt(n) * Delta_x.</p>
<h4>Definisi &amp; notasi</h4><p>Karena waktu t = n * Delta_t, diperoleh d_RMS = sqrt(2 D t) dengan koefisien difusi D = (Delta_x)^2 / (2 Delta_t).</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan n = 100 langkah dengan Delta_x = 1 mm untuk memperoleh d_RMS.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah 100 langkah: d_RMS = sqrt(100) * 1 mm = 10 mm. Untuk menempuh jarak difusi rata-rata 20 mm (2x lipat), dibutuhkan 400 langkah (4x lipat.). Latihan: Mengapa bau parfum menyebar lambat di ruang tanpa angin? Kunci: Karena jarak difusi hanya tumbuh sebanding akar waktu sqrt(t).</p>
<h4>Batas Cakupan</h4><p>Difusi fisik dan hukum penskalaan sqrt(t).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju pemeriksaan hasil di Subbab B. Sumber: Ross (2023), Ch. 10.1.</p>
<h4>Kesalahan umum</h4><p>Mengira jarak difusi rata-rata tumbuh linier sebanding jumlah langkah n.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi model jalan acak multiplikatif (pohon binomial harga saham) dengan mengambil logaritma harga ln(P_n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa logaritma harga ln(P_n) mengikuti jalan acak aditif biasa.</p>
<h4>Poin bahasan</h4><p>P_{n+1} = P_n * u (peluang p) atau P_n * d (peluang q); ln(P_n) = ln(P_0) + sum Y_i.</p>
<h4>Definisi &amp; notasi</h4><p>Transformasi logaritma memungkinkan seluruh alat Buku 25 diterapkan langsung pada pergerakan harga aset.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji P_0 = 100, u = 1,1, d = 0,9 untuk 2 langkah naik-turun.</p>
<h4>Contoh &amp; latihan</h4><p>Satu langkah naik lalu satu turun memberi 100 * 1,1 * 0,9 = 99 (bukan kembali ke 100.). Dalam logaritma: ln(1,1) + ln(0,9) = ln(0,99) = -0,01005 (drift negatif kecil akibat ketimpangan aritmetika-geometri.). Latihan: Berapa nilai d agar naik lalu turun kembali tepat ke 100? Kunci: d = 1 / u = 1 / 1,1 ≈ 0,9091.</p>
<h4>Batas Cakupan</h4><p>Transformasi logaritma ke jalan acak aditif.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan di Subbab C. Sumber: Ross (2023), Ch. 10.3.</p>
<h4>Kesalahan umum</h4><p>Mengira naik 10% lalu turun 10% mengembalikan harga tepat ke 100.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan penerapan masalah penghancuran pada ukuran penyangga antrean (buffer) dan cadangan asuransi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengenali kesamaan struktur antara 'bangkrut kas' dan 'buffer penuh/kosong'.</p>
<h4>Poin bahasan</h4><p>Buffer penuh di i = N (paket hilang); buffer kosong di i = 0 (server menganggur).</p>
<h4>Definisi &amp; notasi</h4><p>Satu kerangka matematika yang sama (Bab 6-8) langsung menyelesaikan tiga masalah berbeda: perjudian, bisnis, dan telekomunikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan istilah fisik (kapasitas buffer, paket masuk, paket dilayani) ke (N, p, q).</p>
<h4>Contoh &amp; latihan</h4><p>Pada router berkapasitas N = 10 paket dengan peluang tiba p = 0,45 dan terlayani q = 0,55 (r = 11/9): dari buffer setengah penuh (i = 5), peluang buffer penuh sebelum kosong adalah P_5 = 1/(1 + r^5) = 26,8%. Latihan: Apa yang harus dilakukan insinyur bila ingin peluang penuh turun drastis? Kunci: Naikkan laju layanan (perkecil p) atau perbesar kapasitas N.</p>
<h4>Batas Cakupan</h4><p>Analogi lintas domain masalah penghancuran.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menganggap teori jalan acak hanya berguna untuk permainan koin/judi.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel pemetaan 3 aplikasi: Domain | Variabel S_n | Makna p &amp; q | Makna Batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta transfer konsep ke fisika, keuangan, dan ilmu komputer.</p>
<h4>Poin bahasan</h4><p>Tiga baris pemetaan lintas disiplin.</p>
<h4>Definisi &amp; notasi</h4><p>Pemetaan eksplisit mempermudah adaptasi rumus buku ini ke proyek baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi keempat kolom untuk difusi, saham binomial, dan buffer antrean.</p>
<h4>Contoh &amp; latihan</h4><p>Difusi: posisi partikel | arah kiri/kanan | dinding pantul/serap. Saham: ln(P_n) | naik/turun | batas stop-loss/take-profit. Buffer: isi antrean | tiba/layani | 0 kosong, N penuh. Latihan: Di domain mana sifat d_RMS ~ sqrt(n) paling krusial? Kunci: Fisika difusi partikel (dan volatilitas keuangan ~ sqrt(t).).</p>
<h4>Batas Cakupan</h4><p>Tabel transfer konsep lintas disiplin.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan peluang serapan di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Lupa mengambil logaritma sebelum memodelkan volatilitas harga saham sebagai jalan acak aditif.</p>
</details>
<details>
<summary><h3>E. Memeriksa peluang serapan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan asumsi batas serap pada masalah saham (stop-loss) vs pantul pada difusi kotak tertutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih kondisi batas yang tepat di setiap domain terapan.</p>
<h4>Poin bahasan</h4><p>Stop-loss: batas menyerap. Kotak tertutup kedap gas: batas memantul.</p>
<h4>Definisi &amp; notasi</h4><p>Salah memilih jenis batas mengubah total seluruh jawaban kualitatif dari probabilitas bangkrut menjadi distribusi stasioner.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: apakah proses berakhir atau memantul balik saat menyentuh dinding?</p>
<h4>Contoh &amp; latihan</h4><p>Dalam kotak gas tertutup tanpa lubang, partikel tidak pernah hilang -&gt; wajib memakai batas memantul (Bab 10), bukan batas menyerap (Bab 9). Latihan: Jika ada order otomatis 'jual semua saat rugi 20%', batas apa yang terjadi? Kunci: Batas menyerap bawah.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus permainan lempar koin di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus terpadu permainan lempar koin berhadiah di Bab 18. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Memasang batas menyerap pada simulasi gas di dalam ruang tertutup.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus permainan lempar koin berhadiah</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menutup Buku 25 dengan satu kajian kasus utuh: mengevaluasi turnamen lempar koin berhadiah dengan dua opsi koin (adil p = 0,50 vs bias p = 0,52) dan dua opsi modal awal.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Membaca aturan turnamen: setiap putaran taruhan Rp50.000; peserta dinyatakan gugur di Rp0 dan juara di Rp500.000 (N = 10).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mengonversi seluruh opsi peserta ke notasi (i, N, p, q).</p>
<h4>Poin bahasan</h4><p>Satuan Rp50.000 -&gt; N = 10. Paket A: modal Rp200k (i = 4), koin adil p = 0,50. Paket B: modal Rp150k (i = 3), koin unggul p = 0,52.</p>
<h4>Definisi &amp; notasi</h4><p>Peserta hanya boleh memilih satu paket sebelum turnamen dimulai.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat (i, N, p, q, r = q/p) untuk Paket A dan Paket B.</p>
<h4>Contoh &amp; latihan</h4><p>Paket A: i = 4, N = 10, p = 0,50, q = 0,50, r = 1,0000. Paket B: i = 3, N = 10, p = 0,52, q = 0,48, r = 12/13 ≈ 0,9231. Latihan: Mengapa Paket B menarik meski modal awalnya Rp50.000 lebih kecil? Kunci: Karena memiliki keunggulan p = 0,52 (&gt; 0,50) di setiap putaran.</p>
<h4>Batas Cakupan</h4><p>Perumusan komparatif dua paket turnamen.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan tepat di Subbab B. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Salah menghitung N = 500k / 50k sebagai 50 alih-alih 10.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung peluang juara P_i, peluang gugur u_i, dan rata-rata jumlah putaran m_i untuk Paket A dan Paket B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan secara presisi apakah keunggulan tipis p = 0,52 cukup menutup kekurangan modal 1 langkah.</p>
<h4>Poin bahasan</h4><p>Paket A (adil): P_4 = 4/10, m_4 = 4(6). Paket B (r = 12/13): r^3 ≈ 0,7866, r^{10} ≈ 0,4491.</p>
<h4>Definisi &amp; notasi</h4><p>Evaluasi pangkat r^{10} dengan ketelitian 4 desimal agar perbandingan adil dan presisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P_4, m_4 (A) serta P_3, m_3 (B) menggunakan rumus tertutup dan identitas Wald.</p>
<h4>Contoh &amp; latihan</h4><p>Paket A: P_4 = 40,0%, u_4 = 60,0%, m_4 = 24,0 putaran. Paket B: P_3 = (1 - 0,7866)/(1 - 0,4491) = 0,2134 / 0,5509 = 38,74%, u_3 = 61,26%. Rata-rata putaran B: m_3 = (10*0,3874 - 3) / 0,04 = 0,874 / 0,04 = 21,85 putaran. Latihan: Cek nilai harapan saldo akhir E[S_T] masing-masing paket. Kunci: Paket A = Rp200k (= modal awal.); Paket B = Rp193,7k (di atas modal awal Rp150k -&gt; untung harapan +Rp43,7k.).</p>
<h4>Batas Cakupan</h4><p>Perhitungan presisi perbandingan Paket A vs Paket B.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan pilihan terbaik di Subbab C. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengira Paket B pasti memiliki peluang juara lebih tinggi semata karena p = 0,52 &gt; 0,50.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan keputusan berdasarkan dua metrik berbeda: peluang menjadi juara murni (Paket A unggul tipis 40,0% vs 38,7%) vs nilai harapan laba bersih (Paket B unggul jauh +Rp43,7k vs Rp0.).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memahami bahwa jawaban 'paket terbaik' bergantung pada tujuan pengambil keputusan.</p>
<h4>Poin bahasan</h4><p>Laba harapan = E[S_T] - Modal Awal = (N P_i - i) * Rp50.000.</p>
<h4>Definisi &amp; notasi</h4><p>Pada Paket A (adil), laba harapan selalu nol. Pada Paket B (p = 0,52), laba harapan positif +Rp43.700.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua kriteria (peluang juara vs laba harapan) secara berdampingan.</p>
<h4>Contoh &amp; latihan</h4><p>Bila peserta hanya peduli trofi juara (bukan uang pendaftaran), pilih Paket A (40,0% &gt; 38,7%). Bila biaya pendaftaran sama dengan modal awal sehingga laba bersih yang dikejar, pilih Paket B (+Rp43,7k vs Rp0). Latihan: Berapa nilai p minimum pada Paket B (i=3, N=10) agar peluang juaranya menyamai Paket A (40%)? Kunci: Sedikit di atas p = 0,52 (sekitar p ≈ 0,523.).</p>
<h4>Batas Cakupan</h4><p>Evaluasi keputusan multi-kriteria (peluang juara vs EV).</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan akhir di Subbab D. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan biaya modal awal (Rp200k vs Rp150k) saat menilai untung-rugi.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Menulis laporan rekomendasi satu paragraf lengkap memuat kedua paket, P_i, m_i, laba harapan, dan kesimpulan bersyarat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum kajian kasus probabilitas secara objektif dan mudah dipakai.</p>
<h4>Poin bahasan</h4><p>Komponen wajib: definisi (i, N, p), tabel angka A vs B, rekomendasi berdasarkan tujuan.</p>
<h4>Definisi &amp; notasi</h4><p>Menyajikan kedua perspektif (peluang menang vs nilai harapan) mencerminkan analisis profesional.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai seluruh hasil Subbab A sampai C dalam satu paragraf Bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Pada turnamen target Rp500k (taruhan Rp50k, N=10), Paket A (modal Rp200k, p=0,50) memberi peluang juara 40,0% dengan rata-rata 24,0 putaran dan laba harapan Rp0. Paket B (modal Rp150k, p=0,52) memberi peluang juara 38,7% dengan rata-rata 21,9 putaran namun laba harapan +Rp43.700. Pilih A untuk peluang juara tertinggi; pilih B untuk imbal hasil uang terbaik.' Latihan: Sebutkan 1 asumsi kunci laporan di atas. Kunci: Setiap lemparan koin saling bebas dengan peluang tetap.</p>
<h4>Batas Cakupan</h4><p>Format laporan eksekutif kajian kasus Buku 25.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir Buku 25 di Subbab E. Sumber: Ross (2023), Ch. 4.5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan satu paket 'mutlak lebih baik' tanpa menyatakan kriteria tujuannya.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum seluruh rangkaian Buku 25 (jalan acak bebas, simetris, Binomial, E/Var, rekurensi f_0, penghancuran u_i/P_i/m_i, batas pantul, dan PGF).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki peta ringkas jalan acak diskret sebelum melanjutkan ke Buku 26 (Proses Poisson).</p>
<h4>Poin bahasan</h4><p>Lima rumus inti: E = S_0 + n(p-q); Var = 4npq; P_i = (1-r^i)/(1-r^N); m_i = (NP_i-i)/(p-q); f_0 = 2 min(p,q).</p>
<h4>Definisi &amp; notasi</h4><p>Buku 25 membahas proses waktu diskret melangkah +/-1; Buku 26 beralih ke waktu kontinu pada proses Poisson dan perpanjangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Arsipkan kelima rumus beserta syarat khususnya (p = 0,5 vs p != 0,5).</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 25: Seluruh model penghancuran dua batas selesai dengan kepastian 1; di p = 0,5 berlaku P_i = i/N dan m_i = i(N-i); di p != 0,5 berlaku rumus rasio r = q/p dan identitas Wald. Latihan: Sebutkan batas waktu yang membedakan Buku 25 dari Buku 26. Kunci: Buku 25 memakai waktu diskret n = 0, 1, 2, ..., sedangkan Buku 26 memakai waktu kontinu t &gt;= 0.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 25.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 25 dan mengantar ke Buku 26 (Proses Poisson dan Proses Perpanjangan). Sumber: Ross (2023), Ch. 4.5-4.6; Norris (1997), Ch. 1.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan rumus waktu diskret dengan proses Poisson waktu kontinu di Buku 26.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks teori peluang dan proses stokastik resmi yang dipetakan sesuai topik setiap bab.</p>
<ul>
<li>Ross, S. M. (2023). <em>Introduction to Probability Models</em> (13th ed., Ch. 4 Markov Chains &amp; Ch. 10 Brownian Motion and Stationary Processes). Academic Press / Elsevier.</li>
<li>Norris, J. R. (1997). <em>Markov Chains</em> (Ch. 1 Discrete-time Markov chains). Cambridge University Press.</li>
</ul>
</details>
