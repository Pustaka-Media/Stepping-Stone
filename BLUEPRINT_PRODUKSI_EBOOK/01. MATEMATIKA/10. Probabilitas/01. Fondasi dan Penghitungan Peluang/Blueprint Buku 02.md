<h1>Kombinatorika untuk Peluang: Permutasi dan Kombinasi</h1>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan pembahasan pada teknik pencacahan formal untuk peluang klasik dan diskrit terbatas: aturan perkalian dan penjumlahan, diagram pohon, permutasi (linear, melingkar, unsur kembar), kombinasi (tanpa dan dengan pengulangan / stars and bars), penempatan objek ke kotak, pemilihan dengan syarat, perhitungan besar ruang sampel, perbandingan permutasi vs kombinasi, kesalahan umum overcounting/undercounting, latihan bertingkat, soal cerita pembagian hadiah, penaksiran Stirling, tabel jenis pencacahan, kajian kasus pengambilan bola, dan audit konsistensi. Aksioma Kolmogorov dan definisi ruang sampel telah dituntaskan di Buku 01; prinsip inklusi-eksklusi umum untuk banyak peristiwa, derangement penuh, serta batas atas variabel diserahkan ke Buku 03.</p>

<h2>Daftar Bab Buku 02</h2>
<ol>
<li>Bab 1: Aturan perkalian pencacahan</li>
<li>Bab 2: Permutasi seluruh objek</li>
<li>Bab 3: Permutasi sebagian objek</li>
<li>Bab 4: Permutasi dengan objek kembar</li>
<li>Bab 5: Kombinasi tanpa pengulangan</li>
<li>Bab 6: Kombinasi dengan pengulangan</li>
<li>Bab 7: Penempatan objek ke kotak</li>
<li>Bab 8: Pemilihan dengan syarat</li>
<li>Bab 9: Menghitung besar ruang sampel</li>
<li>Bab 10: Peluang dengan pencacahan</li>
<li>Bab 11: Membandingkan permutasi dan kombinasi</li>
<li>Bab 12: Kesalahan umum pencacahan</li>
<li>Bab 13: Latihan permutasi</li>
<li>Bab 14: Latihan kombinasi</li>
<li>Bab 15: Soal cerita pembagian hadiah</li>
<li>Bab 16: Menaksir banyak susunan</li>
<li>Bab 17: Tabel jenis pencacahan</li>
<li>Bab 18: Kajian kasus peluang pada pengambilan bola</li>
<li>Bab 19: Audit konsistensi pencacahan</li>
<li>Bab 20: Daftar periksa induk dan jembatan ke Buku 03</li>
</ol>

<details>
<summary><h2>Bab 1: Aturan perkalian pencacahan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mengenalkan prinsip dasar pencacahan: aturan perkalian dan aturan penjumlahan untuk prosedur bertahap serta kasus saling lepas.</p>
  <details>
  <summary><h3>A. Prinsip perkalian untuk dua dan banyak tahap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak keluaran percobaan bertahap tanpa menggambar seluruh diagram pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan perkalian $n_1 n_2 ... n_k$ untuk menghitung ukuran ruang sampel bertahap [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi tahap berurutan; syarat jumlah pilihan tiap tahap tetap konstan (walaupun pilihan konkretnya bergantung tahap sebelumnya); perluasan ke $k$ tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan perkalian (multiplication rule) menyatakan bahwa jika prosedur terdiri atas $k$ tahap dengan tahap ke-$i$ memiliki tepat $n_i$ cara, maka total cara seluruh prosedur adalah $\prod_{i=1}^k n_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = n_1 \times n_2 \times ... \times n_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kode sandi 4 digit yang terdiri atas 2 huruf kapital berbeda diikuti 2 angka (0 sampai 9) boleh berulang memiliki $26 \times 25 \times 10 \times 10 = 65.000$ kemungkinan. Latihan: hitung banyak pelat nomor dengan format 1 huruf diikuti 4 angka tanpa angka 0 di posisi pertama.</p>
  <h4>Batas Cakupan</h4><p>Gagal bila jumlah pilihan pada tahap berikutnya berubah-ubah bergantung pada pilihan spesifik di tahap awal (harus dipecah kasus).</p>
  <h4>Keterkaitan</h4><p>Mengatasi keterbatasan diagram pohon manual yang diperkenalkan di Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $n_1 + n_2$ untuk pilihan yang harus dilakukan secara berurutan (keduanya wajib dipilih).</p>
  </details>
  <details>
  <summary><h3>B. Aturan penjumlahan untuk kasus saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak cara ketika suatu tugas dapat diselesaikan melalui beberapa jalur alternatif yang tidak tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah masalah bersyarat menjadi kasus-kasus saling lepas lalu menjumlahkannya [S2].</p>
  <h4>Poin bahasan</h4><p>Pembedaan kata 'dan' (perkalian) versus 'atau eksklusif' (penjumlahan); kewajiban mengecek tidak ada irisan antar kasus.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penjumlahan (addition rule) menyatakan bahwa jika tugas dapat dikerjakan melalui salah satu dari $m$ metode saling lepas dengan $a_1, ..., a_m$ cara, maka total cara adalah $\sum_{i=1}^m a_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = a_1 + a_2 + ... + a_m$ (dengan syarat $C_i \cap C_j = \emptyset$ untuk $i \neq j$).</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih satu buku dari rak berisi 5 buku aljabar, 4 buku kalkulus, dan 3 buku peluang memberi $5 + 4 + 3 = 12$ cara. Untuk kata sandi panjang 2 atau 3 huruf kapital (boleh berulang): $26^2 + 26^3 = 676 + 17.576 = 18.252$. Latihan: hitung banyak bilangan ganjil 2 digit dari angka $\{1,2,3,4,5\}$ yang lebih kecil dari 35.</p>
  <h4>Batas Cakupan</h4><p>Jika dua kasus memiliki irisan, gunakan pengurangan irisan (pengantar inklusi-eksklusi Buku 03).</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan aturan perkalian untuk seluruh pemecahan masalah Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua cabang kasus yang memuat satu objek yang sama sehingga terhitung ganda.</p>
  </details>
  <details>
  <summary><h3>C. Strategi pengisian slot dengan pembatas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun teknik 'mengisi posisi paling ketat terlebih dahulu' untuk mencegah perubahan jumlah pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan urutan pengisian slot prioritas pada masalah angka, sandi, dan kursi bersyarat [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi posisi paling terbatas (misal digit satuan untuk bilangan genap, atau digit pertama tidak boleh nol); pengisian posisi sisa sesudahnya; pemecahan kasus bila dua syarat saling memengaruhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi berbatas (constrained slot) adalah tahap pencacahan dengan himpunan pilihan sah yang paling kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan slot dari himpunan pilihan terkecil ke terbesar sebelum mengalikan banyaknya pilihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak bilangan bulat 3 digit berbeda dari angka $\{0, 1, 2, 3, 4, 5\}$: isi posisi ratusan dulu (5 pilihan, bukan 0), lalu puluhan (5 pilihan, termasuk 0), lalu satuan (4 pilihan), memberi $5 \times 5 \times 4 = 100$ bilangan. Jika ditambah syarat genap, pecah 2 kasus: satuan $= 0$ ($5 \times 4 \times 1 = 20$) dan satuan $\in \{2,4\}$ ($4 \times 4 \times 2 = 32$), total $= 52$. Latihan: hitung yang bernilai ganjil.</p>
  <h4>Batas Cakupan</h4><p>Tidak menangani pembatas rumit berbentuk ketidaksamaan banyak variabel tanpa metode penjumlahan terstruktur.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung untuk Bab 8 (Pemilihan dengan syarat).</p>
  <h4>Kesalahan umum</h4><p>Mengisi posisi genap dengan 3 pilihan $\{0,2,4\}$ lalu langsung mengisi posisi ratusan dengan 4 pilihan tanpa memisahkan apakah angka $0$ sudah terpakai.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip pencacahan bertingkat dengan pengembalian dan tanpa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $n^r$ (pengembalian) dan $n(n-1)...(n-r+1)$ (tanpa pengembalian) pada pencacahan berurut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kedua skema pemilihan berurut berdasarkan kata kunci soal [S1].</p>
  <h4>Poin bahasan</h4><p>Penarikan dengan pengembalian: tiap tahap punya $n$ pilihan ($n^r$); penarikan tanpa pengembalian: pilihan berkurang satu tiap tahap (faktorial turun); rasio kedua ukuran untuk $n$ besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktorial turun (falling factorial) didefinisikan sebagai $(n)_r = n(n-1)...(n-r+1)$ untuk $0 \le r \le n$, dengan konvensi $(n)_0 = 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pengembalian: $n^r$. Tanpa pengembalian: $(n)_r = \frac{n!}{(n-r)!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun PIN 4 digit dari angka 0 sampai 9: jika boleh berulang ada $10^4 = 10.000$ PIN; jika semua digit wajib berbeda ada $10 \times 9 \times 8 \times 7 = 5.040$ PIN. Peluang PIN acak memiliki semua digit berbeda adalah $5.040/10.000 = 0{,}504$. Latihan: hitung peluang 3 orang acak memiliki bulan lahir berbeda (abaikan beda jumlah hari).</p>
  <h4>Batas Cakupan</h4><p>Keduanya mengasumsikan urutan penting; kasus urutan diabaikan dibahas di Bab 5 dan Bab 6.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung permutasi Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai $n^r$ pada masalah pemilihan pengurus ketua-sekretaris yang jelas tidak boleh dijabat orang yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung lewat komplemen (total dikurangi yang terlarang)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan trik $N(\text{target}) = N(\Omega) - N(\text{larangan})$ untuk menyederhanakan syarat 'minimal satu'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kapan pencacahan komplemen jauh lebih singkat daripada penjumlahan kasus langsung [S1].</p>
  <h4>Poin bahasan</h4><p>Pola 'minimal satu digit berulang'; pola 'minimal satu huruf vokal'; verifikasi bahwa komplemen mencakup tepat seluruh kasus di luar target.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencacahan komplemen adalah penerapan $|A| = |\Omega| - |A^c|$ pada ruang sampel berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>$|A| = |\Omega| - |A^c|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kata sandi 4 huruf kapital yang memuat minimal satu huruf berulang adalah $26^4 - (26 \times 25 \times 24 \times 23) = 456.976 - 358.800 = 98.176$. Latihan: hitung banyak susunan 3 angka dari $\{0,...,9\}$ yang memuat minimal satu angka $7$.</p>
  <h4>Batas Cakupan</h4><p>Untuk syarat 'minimal satu' dengan dua atau lebih kategori yang saling beririsan, diperlukan prinsip inklusi-eksklusi Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan aturan komplemen Buku 01 dengan pencacahan Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Salah merumuskan komplemen dari 'minimal satu angka 7' menjadi 'semua angka 7' alih-alih 'tidak ada angka 7'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Permutasi seluruh objek</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyusunan seluruh $n$ objek berbeda dalam satu baris, fungsi faktorial $n!$, permutasi melingkar, serta taksiran Stirling dasar.</p>
  <details>
  <summary><h3>A. Notasi faktorial $n!$ dan sifat pertumbuhannya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $n!$ sebagai jumlah susunan linier $n$ objek berbeda beserta konvensi $0! = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menyederhanakan rasio faktorial serta menjelaskan mengapa $0! = 1$ [S2].</p>
  <h4>Poin bahasan</h4><p>Definisi rekursif $n! = n \cdot (n-1)!$; konvensi produk kosong $0! = 1$; pertumbuhan super-eksponensial $n!$ ($5!=120, 10!=3.628.800, 13!>6 \times 10^9$).</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi seluruh $n$ objek berbeda adalah susunan berurut (bijeksi) dari himpunan berukuran $n$ ke $n$ posisi berbeda; banyaknya adalah $n! = n(n-1)...(2)(1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(n, n) = n!$, dengan $0! = 1$ dan $n! = n \cdot (n-1)!$ untuk $n \ge 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun 6 buku berbeda di satu rak memiliki $6! = 720$ susunan. Menyederhanakan $\frac{10!}{8!} = 10 \times 9 = 90$. Latihan: hitung $\frac{9! - 8!}{7!}$.</p>
  <h4>Batas Cakupan</h4><p>Faktorial hanya terdefinisi untuk bilangan bulat non-negatif dalam konteks kombinatorika (perluasan Gamma tidak dibahas).</p>
  <h4>Keterkaitan</h4><p>Dasar utama Bab 3 (permutasi sebagian) dan Bab 5 (kombinasi).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $(a + b)! = a! + b!$ atau $(2n)! = 2 \cdot n!$.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun objek berkelompok (metode blok)</h3></summary>
  <p><strong>Catatan:</strong> Menangani syarat beberapa objek tertentu wajib selalu berdampingan dalam satu susunan baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode blok (mengikat objek berdampingan menjadi satu unit) dan menghitung permutasi internal blok [S2].</p>
  <h4>Poin bahasan</h4><p>Tahap 1: perlakukan blok sebagai 1 objek tunggal; tahap 2: hitung permutasi di dalam blok; perluasan untuk beberapa blok terpisah (misal buku dikelompokkan per mata kuliah).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode blok (block/glue method) menyatukan $k$ objek yang wajib bersebelahan menjadi satu elemen super sementara selama penataan luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menyusun $n$ objek berbeda dengan $k$ objek tertentu wajib berdampingan: $(n - k + 1)! \times k!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun 5 mahasiswa (termasuk Andi dan Budi) berfoto dalam satu baris jika Andi dan Budi wajib berdampingan: ikat $(A,B)$ menjadi 1 blok sehingga ada 4 unit ($4! = 24$), kali susunan internal $(A,B)$ atau $(B,A)$ ($2! = 2$), total $24 \times 2 = 48$ cara. Latihan: hitung jika 3 buku matematika dan 2 buku fisika wajib berkelompok per subjek.</p>
  <h4>Batas Cakupan</h4><p>Metode blok tidak langsung berlaku untuk syarat 'tidak boleh berdampingan' (gunakan metode celah pada subbab berikut).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 2 pada soal bersyarat Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan dengan $k!$ untuk urutan internal di dalam blok yang sudah diikat.</p>
  </details>
  <details>
  <summary><h3>C. Syarat tidak boleh berdampingan (metode celah)</h3></summary>
  <p><strong>Catatan:</strong> Menata objek bebas terlebih dahulu, lalu menyisipkan objek terlarang bersebelahan ke celah-celah di antaranya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metode blok (wajib berdampingan) dan metode celah (tidak boleh berdampingan) untuk $k \ge 3$ [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa trik komplemen $n! - (n-k+1)!k!$ gagal untuk $k \ge 3$ (karena hanya membuang kasus ketiganya bersama, bukan dua saja); langkah metode celah: susun $m$ objek lain ($m!$), lalu pilih $k$ dari $m+1$ celah ($P(m+1, k)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode celah (gap method) menempatkan objek-objek yang tidak boleh bersebelahan ke dalam ruang pemisah di antara objek lain yang sudah tersusun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m$ objek netral dan $k$ objek terlarang bersebelahan ($k \le m+1$): $m! \times (m+1)_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun 4 pria dan 3 wanita dalam satu baris agar tidak ada dua wanita duduk bersebelahan: susun 4 pria ($4! = 24$), membentuk 5 celah. Tempatkan 3 wanita ke 5 celah ($5 \times 4 \times 3 = 60$). Total $= 24 \times 60 = 1.440$ cara. Latihan: berapa peluang jika susunan dilakukan acak murni dari 7 orang?</p>
  <h4>Batas Cakupan</h4><p>Untuk syarat larangan jarak lebih dari 1 kursi, diperlukan metode penggeseran indeks yang lebih umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode blok subbab sebelumnya dan mencegah kesalahan klasik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan 'ketiganya berdampingan' dari $n!$ untuk menghitung 'tidak ada dua pun yang berdampingan'.</p>
  </details>
  <details>
  <summary><h3>D. Permutasi melingkar (siklik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyaknya susunan $n$ objek berbeda mengelilingi meja bundar di mana rotasi dianggap identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $(n-1)!$ dengan mengunci satu objek sebagai patokan dan membedakan kasus refleksi (gelang) [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa setiap susunan melingkar memiliki $n$ rotasi linier identik; rumus meja bundar $(n-1)!$; kasus gelang/kalung yang dapat dibalik $\frac{(n-1)!}{2}$ untuk $n \ge 3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi melingkar adalah kelas kesetaraan susunan $n$ objek berbeda di bawah aksi rotasi siklik [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Meja bundar (hanya rotasi sama): $(n - 1)!$. Kalung/gelang (rotasi dan cermin sama, $n \ge 3$): $\frac{(n - 1)!}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan 6 orang mengelilingi meja bundar memiliki $(6-1)! = 5! = 120$ cara. Menyusun 6 manik berbeda warna pada satu gelang yang boleh dibalik memiliki $120/2 = 60$ susunan. Latihan: jika 2 orang tertentu wajib duduk bersebelahan di meja bundar berisi 6 orang, berapa banyak susunannya?</p>
  <h4>Batas Cakupan</h4><p>Jika kursi meja bundar diberi nomor unik ($1$ sampai $n$), susunannya kembali menjadi permutasi linier $n!$.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan konsep pembagian oleh ukuran simetri (dipakai lagi pada Bab 4 dan Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $2$ untuk meja makan bundar, padahal orang yang duduk di sebelah kiri vs kanan berbeda arah hadapnya (meja tidak bisa dibalik).</p>
  </details>
  <details>
  <summary><h3>E. Mengenal skala $n!$ lewat pendekatan Stirling</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus Stirling untuk menaksir besarnya faktorial tanpa kalkulator presisi raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus Stirling untuk menaksir orde besaran $n!$ dan memahami pertumbuhan logaritmiknya [S1].</p>
  <h4>Poin bahasan</h4><p>Bentuk rumus Stirling $n! \approx \sqrt{2\pi n} (n/e)^n$; perbandingan eksak vs taksiran pada $n = 5$ dan $n = 10$; makna jumlah digit $\log_{10}(n!)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi Stirling menyatakan bahwa $\lim_{n\to\infty} \frac{n!}{\sqrt{2\pi n} (n/e)^n} = 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$n! \approx \sqrt{2\pi n} \left(\frac{n}{e}\right)^n$, atau $\log_{10}(n!) \approx \frac{1}{2}\log_{10}(2\pi n) + n \log_{10}(n/e)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 10$, nilai eksak $10! = 3.628.800$. Taksiran Stirling memberi $\sqrt{20\pi} (10/2{,}7183)^{10} \approx 7{,}9267 \times 454.000 \approx 3.598.700$ (galat kurang dari $0{,}83\%$). Latihan: taksir berapa digit desimal yang dimiliki bilangan $52!$ (banyaknya cara mengocok satu dek kartu).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian rumus Stirling memakai integral Gaussian berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung kebutuhan penaksiran besar susunan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira taksiran Stirling hanya akurat mulai $n = 1.000$; bahkan untuk $n = 5$ galatnya sudah di bawah $2\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Permutasi sebagian objek</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyusunan $r$ objek terpilih dari $n$ objek berbeda dengan memperhatikan urutan, beserta hubungan aljabar dan penerapannya.</p>
  <details>
  <summary><h3>A. Rumus $P(n, r) = \frac{n!}{(n-r)!}$ dan tafsiran slot</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan perkalian slot berurut dengan bentuk ringkas rasio faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P(n, r)$ baik lewat perkalian langsung maupun bentuk faktorial [S2].</p>
  <h4>Poin bahasan</h4><p>Slot ke-1 punya $n$ pilihan, slot ke-2 punya $n-1$, ..., slot ke-$r$ punya $n-r+1$; pembuktian aljabar kesetaraan dengan $\frac{n!}{(n-r)!}$; kasus ekstrem $P(n,0)=1$, $P(n,1)=n$, $P(n,n)=n!$.</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi-$r$ dari $n$ objek berbeda (ditulis $P(n,r)$ atau $^n P_r$) adalah banyaknya susunan berurut berukuran $r$ yang diambil tanpa pengembalian dari $n$ objek berbeda [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(n, r) = n(n-1)...(n-r+1) = \frac{n!}{(n-r)!}$ untuk $0 \le r \le n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih ketua, wakil, dan bendahara dari 10 calon berbeda memberi $P(10, 3) = 10 \times 9 \times 8 = 720$ susunan. Latihan: hitung $P(8, 4)$ dan nyatakan maknanya pada perlombaan lari 8 peserta untuk posisi juara 1 sampai 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk objek berbeda tanpa pengulangan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Bab 1 dan Bab 2 serta menjadi pembilang dasar bagi kombinasi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai $P(n, r)$ ketika jabatan atau posisi penerima tidak dibedakan (seharusnya kombinasi).</p>
  </details>
  <details>
  <summary><h3>B. Sifat rekursif dan identifikasi aljabar $P(n, r)$</h3></summary>
  <p><strong>Catatan:</strong> Memecah $P(n, r)$ berdasarkan apakah satu objek khusus terpilih atau tidak, serta menyelesaikan persamaan faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi rasio $P(n, r)$ dan mencari nilai $n$ dari persamaan permutasi [S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $P(n, r) = P(n-1, r) + r \cdot P(n-1, r-1)$; penyelesaian persamaan kuadrat seperti $P(n, 2) = 56$; verifikasi domain $n \ge r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas dekomposisi permutasi memisahkan susunan yang tidak memuat objek istimewa $x$ dari susunan yang memuat $x$ pada salah satu dari $r$ posisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(n, r) = n \cdot P(n-1, r-1)$ dan $P(n, r) = P(n-1, r) + r \cdot P(n-1, r-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencari $n$ yang memenuhi $P(n, 2) = 72$: $n(n-1) = 72 \implies n^2 - n - 72 = 0 \implies (n-9)(n+8)=0$. Karena $n$ bilangan asli $\ge 2$, maka $n = 9$. Latihan: cari $n$ jika $P(n, 3) = 12 \cdot P(n-1, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya persamaan polinomial derajat rendah (maksimal kubik sederhana).</p>
  <h4>Keterkaitan</h4><p>Melatih kelancaran aljabar untuk Bab 13 (latihan permutasi).</p>
  <h4>Kesalahan umum</h4><p>Menerima akar negatif ($n = -8$) sebagai solusi sah bagi persamaan pencacahan.</p>
  </details>
  <details>
  <summary><h3>C. Permutasi sebagian dengan satu objek wajib masuk</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak susunan panjang $r$ dari $n$ objek jika satu atau dua objek tertentu wajib terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun prosedur dua langkah (tempatkan objek wajib, lalu isi sisa posisi) secara bebas hitung ganda [S2].</p>
  <h4>Poin bahasan</h4><p>Pilih posisi bagi objek wajib ($r$ pilihan); isi $r-1$ posisi sisa dari $n-1$ objek sisa ($P(n-1, r-1)$); perluasan untuk $m$ objek wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi terkendala keanggotaan mengharuskan sekelompok elemen tertentu hadir dalam susunan panjang $r$ pada posisi mana pun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m$ objek wajib ($m \le r \le n$): tempatkan $m$ objek wajib ke $r$ slot ($P(r, m)$), lalu isi $r-m$ slot sisa dari $n-m$ objek sisa ($P(n-m, r-m)$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 8 orang dipilih 4 pengurus berurut (ketua, wakil, sekretaris, bendahara) dengan syarat Sari wajib masuk salah satu posisi: pilih posisi Sari (4 cara), isi 3 posisi lain dari 7 orang sisa ($7 \times 6 \times 5 = 210$). Total $= 4 \times 210 = 840$ cara. Latihan: hitung jika Sari dan Riko keduanya wajib masuk pengurus.</p>
  <h4>Batas Cakupan</h4><p>Bila ada tambahan syarat 'Sari tidak boleh menjadi bendahara', kurangi langsung posisi terlarang bagi Sari.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung untuk Bab 8 (pemilihan dengan syarat).</p>
  <h4>Kesalahan umum</h4><p>Memilih posisi Sari dengan $P(8, 1)$ alih-alih $4$ (posisi hanya ada 4 slot, bukan 8).</p>
  </details>
  <details>
  <summary><h3>D. Kata sandi dan kode unik tanpa pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan permutasi sebagian pada konstruksi kode identifikasi, nomor kursi, dan kata sandi alfabet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran ruang kunci kode alfanumerik tanpa pengulangan dan peluang menebak tepat pada satu percobaan [S1].</p>
  <h4>Poin bahasan</h4><p>Kode huruf saja; kode angka saja; kode campuran dengan alfabet berbeda untuk tiap segmen; membandingkan kekuatan sandi dengan vs tanpa pengulangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang kunci (keyspace) adalah kardinalitas himpunan seluruh sandi sah $|\Omega|$ pada suatu kebijakan keamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peluang tebakan acak tunggal berhasil adalah $1 / |\Omega|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Token 5 karakter berbeda dari 10 angka dan 6 huruf heksadesimal ($A$ sampai $F$, total 16 simbol) memiliki $P(16, 5) = 16 \times 15 \times 14 \times 13 \times 12 = 524.160$ kemungkinan, dibanding $16^5 = 1.048.576$ jika boleh berulang (tepat setengahnya). Latihan: hitung banyak kode 4 huruf vokal/konsonan berbeda dari kata 'MATEMATIKA' setelah disaring huruf uniknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas entropi kriptografi Shannon secara penuh.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis Bab 3 pada komputasi dasar dan Bab 10 (peluang dengan pencacahan).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan melarang pengulangan karakter membuat sandi lebih kuat (padahal ruang kuncinya justru mengecil!).</p>
  </details>
  <details>
  <summary><h3>E. Rasio permutasi sebagai peluang berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rasio $P(n, r) / n^r$ untuk menghitung peluang tidak ada tabrakan (masalah ulang tahun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan peluang semua ulang tahun berbeda di antara $r$ orang sebagai $\frac{P(365, r)}{365^r}$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Model 365 hari sama-peluang tanpa tahun kabisat; penghitungan $r = 10, 23, 30$; penjelasan mengapa $r = 23$ sudah melewati peluang $50\%$ untuk minimal satu pasang ulang tahun sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah ulang tahun (birthday problem) menghitung peluang minimal dua dari $r$ orang berbagi tanggal lahir yang sama di bawah asumsi seragam independen 365 hari [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{minimal satu kembar}) = 1 - \frac{P(365, r)}{365^r} = 1 - \prod_{k=0}^{r-1} \left(1 - \frac{k}{365}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r = 23$ orang, jumlah pasangan orang sudah $\binom{23}{2} = 253$ pasang. Hasil eksak memberi $\frac{P(365, 23)}{365^{23}} \approx 0{,}4927$, sehingga peluang minimal satu pasang sama adalah $1 - 0{,}4927 = 0{,}5073$ ($50{,}7\%$). Latihan: hitung eksak untuk $r = 4$ orang.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kelahiran merata di 365 hari (pada data nyata sedikit tidak merata sehingga peluang tabrakan bahkan sedikit lebih tinggi).</p>
  <h4>Keterkaitan</h4><p>Penerapan paling ikonik permutasi sebagian di teori peluang modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira butuh $365/2 \approx 183$ orang agar peluang tabrakan mencapai $50\%$ (mencampuradukkan 'berbagi dengan saya' vs 'dua orang mana pun saling berbagi').</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Permutasi dengan objek kembar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyusunan $n$ objek yang sebagian di antaranya identik (tidak terbedakan), menghasilkan koefisien multinomial $\frac{n!}{n_1! n_2! ... n_k!}$.</p>
  <details>
  <summary><h3>A. Penurunan rumus $\frac{n!}{n_1! n_2! ... n_k!}$</h3></summary>
  <p><strong>Catatan:</strong> Membagi $n!$ oleh faktorial setiap kelompok objek kembar karena pertukaran di dalam kelompok tidak menciptakan susunan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung banyaknya anagram berbeda dari suatu kata berhuruf kembar [S2].</p>
  <h4>Poin bahasan</h4><p>Pemberian indeks sementara pada huruf kembar; pengelompokan susunan ekuivalen berukuran $n_1! n_2! ... n_k!$; pemeriksaan syarat $\sum_{i=1}^k n_i = n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi dengan objek kembar (multinomial coefficient) menghitung banyak susunan linier berbeda dari $n$ objek yang terbagi atas $k$ jenis identik berjumlah $n_1, ..., n_k$ dengan $\sum n_i = n$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\binom{n}{n_1, n_2, ..., n_k} = \frac{n!}{n_1! n_2! ... n_k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kata 'STATISTIKA' memiliki 10 huruf: S(2), T(3), A(2), I(2), K(1). Cek jumlah: $2+3+2+2+1=10$. Banyak anagram berbeda adalah $\frac{10!}{2! 3! 2! 2! 1!} = \frac{3.628.800}{48} = 75.600$. Latihan: hitung banyak anagram berbeda dari kata 'MATEMATIKA'.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penyusunan seluruh $n$ objek; pemilihan sebagian $r < n$ dari multihimpunan memerlukan pemecahan kasus.</p>
  <h4>Keterkaitan</h4><p>Dasar penting untuk distribusi multinomial dan penempatan bola ke kotak berlabel Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek bahwa jumlah $n_i$ tepat sama dengan $n$ (misal melewatkan huruf tunggal yang $1!$).</p>
  </details>
  <details>
  <summary><h3>B. Menghitung lintasan kisi (lattice paths) dua dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan langkah kanan (K) dan atas (A) pada grid menuju sebuah titik menjadi anagram dua simbol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak jalur terpendek pada kisi Kartesius termasuk yang wajib melewati satu titik antara [S1].</p>
  <h4>Poin bahasan</h4><p>Representasi jalur dari $(0,0)$ ke $(a,b)$ sebagai kata sepanjang $a+b$ berisi $a$ huruf $K$ dan $b$ huruf $A$; rumus $\frac{(a+b)!}{a! b!}$; jalur melalui titik perantara $(p,q)$ sebagai perkalian dua segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan kisi monoton (lattice path) dari $(0,0)$ ke $(a,b)$ adalah barisan $a$ langkah $(+1, 0)$ dan $b$ langkah $(0, +1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Total jalur dari $(0,0)$ ke $(a,b)$: $\frac{(a+b)!}{a! b!}$. Melalui $(p,q)$: $\frac{(p+q)!}{p! q!} \cdot \frac{(a-p+b-q)!}{(a-p)! (b-q)!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $(0,0)$ ke $(4,3)$ terdapat $\frac{7!}{4! 3!} = 35$ jalur terpendek. Jika wajib melewati titik $(2,1)$, banyaknya menjadi $\frac{3!}{2! 1!} \times \frac{4!}{2! 2!} = 3 \times 6 = 18$ jalur. Latihan: hitung jalur yang menghindari titik $(2,1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan Catalan (jalur yang tidak boleh melampaui garis diagonal $y = x$).</p>
  <h4>Keterkaitan</h4><p>Menjembatani koefisien multinomial dengan koefisien binomial Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang langkah sebagai $a \times b$ alih-alih $a + b$.</p>
  </details>
  <details>
  <summary><h3>C. Permutasi objek kembar dengan sebagian benda berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metode blok (Bab 2) dengan pembagian faktorial objek kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung anagram yang mewajibkan seluruh huruf vokal atau huruf tertentu selalu berkelompok [S2].</p>
  <h4>Poin bahasan</h4><p>Mengikat kelompok vokal menjadi satu blok; menghitung permutasi luar dengan memperhitungkan kembar tersisa; mengalikan dengan permutasi internal blok (yang juga dibagi kembarnya sendiri).</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi blok bermultiset memisahkan pembagian faktorial untuk unit luar dan untuk isi dalam blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun luar = $\frac{N_{\text{unit}}!}{\prod m_j!}$; susun dalam = $\frac{k_{\text{blok}}!}{\prod r_l!}$; total = hasil kali keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kata 'BANANA' (B:1, A:3, N:2), jika ketiga huruf A wajib berdampingan: ikat (AAA) sebagai 1 unit. Unit luar menjadi $\{B, (AAA), N, N\}$ dengan 4 unit dan dua N kembar, memberi $\frac{4!}{2!} = 12$ susunan. Permutasi dalam (AAA) hanya $\frac{3!}{3!} = 1$. Total $= 12$ cara. Latihan: hitung jika kedua huruf N wajib berdampingan.</p>
  <h4>Batas Cakupan</h4><p>Untuk syarat tidak ada dua huruf sama yang bersebelahan (misal pada 'BANANA'), pecah kasus atau gunakan metode celah hati-hati.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung metode blok Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan $3! = 6$ untuk susunan internal blok (AAA) padahal ketiga hurufnya identik.</p>
  </details>
  <details>
  <summary><h3>D. Memilih $r < n$ huruf dari kata berhuruf kembar</h3></summary>
  <p><strong>Catatan:</strong> Menangani masalah yang tidak dapat diselesaikan dengan satu rumus tunggal melainkan wajib dipecah berdasarkan pola frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah pemilihan $r$ objek dari multihimpunan ke dalam pola frekuensi (seperti 3 sama, 2 sama 1 beda, semua beda) [S2].</p>
  <h4>Poin bahasan</h4><p>Klasifikasi pola partisi angka $r$; hitung jumlah cara memilih huruf untuk tiap pola; kalikan dengan jumlah anagram untuk pola tersebut; jumlahkan seluruh kasus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecah pola frekuensi mengelompokkan seluruh kata panjang $r$ menurut bentuk vektor jumlah kemunculan hurufnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total $= \sum_{\text{pola } \pi} (\text{banyak memilih huruf untuk } \pi) \times \frac{r!}{\prod (\pi_i)!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun kata 3 huruf dari kata 'MAMA' (M:2, A:2). Pola yang mungkin: (1) 2 sama + 1 beda: pilih huruf ganda (2 cara: M atau A), huruf tunggal sisa (1 cara), anagram $\frac{3!}{2!1!}=3$, total $2 \times 1 \times 3 = 6$ kata. (2) Tidak ada pola lain (huruf unik hanya 2, pola 3 sama tidak tersedia). Total keseluruhan $= 6$ kata. Latihan: hitung banyak kata 3 huruf dari 'AABI' (A:2, B:1, I:1).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada $r \le 4$ agar daftar pola tetap ringkas.</p>
  <h4>Keterkaitan</h4><p>Melatih disiplin pemecahan kasus saling lepas untuk soal sulit Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis $\frac{P(4, 3)}{2! 2!}$ yang sering menghasilkan angka pecahan dan jelas keliru.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan peluang untuk anagram acak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang bahwa pengacakan huruf menghasilkan kata target atau pola simetris (palindrom).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang kata acak membentuk palindrom atau diawali/diakhiri huruf kembar [S1].</p>
  <h4>Poin bahasan</h4><p>Identifikasi penyebut sebagai total anagram berbeda (bukan $n!$ jika kita hitung atas anagram unik, meskipun rasio keduanya bernilai persis sama bila objek diacak seragam); verifikasi kedua cara memberi peluang identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Palindrom adalah barisan simbol yang terbaca sama dari kiri ke kanan maupun dari kanan ke kiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pengacakan seragam $n$ huruf berlabel, setiap anagram unik memiliki bobot peluang persis sama sebesar $\frac{n_1! ... n_k!}{n!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tujuh huruf acak dari 'LEVELER' (L:2, E:3, V:1, R:1) total memiliki $\frac{7!}{2! 3!} = 420$ anagram unik sama-peluang. Huruf tengah palindrom harus huruf berfrekuensi ganjil; di sini ada 3 huruf berfrekuensi ganjil (E, V, R), sehingga tidak mungkin membentuk palindrom (maksimal 1 huruf berfrekuensi ganjil!). Peluangnya tepat $0$. Latihan: hitung peluang 5 huruf dari 'AABBC' membentuk palindrom.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pengacakan seragam tanpa bobot bahasa.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 4 ke Bab 10 (peluang dengan pencacahan).</p>
  <h4>Kesalahan umum</h4><p>Menganggap anagram unik dari huruf kembar tidak sama-peluang (padahal semuanya punya tepat $n_1!...n_k!$ salinan berlabel sehingga tetap sama-peluang!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kombinasi tanpa pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus kombinasi $\binom{n}{r} = \frac{n!}{r!(n-r)!}$ ketika urutan pemilihan tidak diperhatikan, beserta identitas segitiga Pascal dan teorema binomial.</p>
  <details>
  <summary><h3>A. Rumus kombinasi $C(n, r) = \binom{n}{r}$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan permutasi sebagian $P(n,r)$ dengan kombinasi melalui pembagian $r!$ akibat penghilangan urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\binom{n}{r}$ dan membedakannya secara tegas dari $P(n, r)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Setiap himpunan bagian berukuran $r$ menghasilkan tepat $r!$ permutasi berbeda; maka $P(n, r) = r! \cdot C(n, r)$; sifat simetri $\binom{n}{r} = \binom{n}{n-r}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi-$r$ dari $n$ objek berbeda (koefisien binomial $\binom{n}{r}$) adalah banyaknya himpunan bagian berukuran $r$ dari himpunan berukuran $n$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\binom{n}{r} = \frac{P(n, r)}{r!} = \frac{n!}{r!(n-r)!}$ untuk $0 \le r \le n$, dan $\binom{n}{r} = 0$ jika $r > n$ atau $r < 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih panitia beranggotakan 3 orang setara dari 10 orang memiliki $\binom{10}{3} = \frac{10 \times 9 \times 8}{3 \times 2 \times 1} = 120$ cara (perhatikan $720 / 3! = 120$). Memilih 7 orang yang tidak ikut sama banyak: $\binom{10}{7} = \binom{10}{3} = 120$. Latihan: hitung banyak pasangan jabat tangan di antara 15 orang peserta rapat.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pemilihan tanpa pengulangan dari objek berbeda.</p>
  <h4>Keterkaitan</h4><p>Pilar utama pencacahan ruang sampel kartu, bola, dan lotre pada Bab 9, 10, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $r$ alih-alih $r!$ saat menghilangkan faktor urutan.</p>
  </details>
  <details>
  <summary><h3>B. Segitiga Pascal dan identitas Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pola $\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$ melalui bukti kombinatorial (argumen cerita).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan identitas Pascal secara kombinatorial dan membangun baris segitiga Pascal hingga $n = 8$ [S1].</p>
  <h4>Poin bahasan</h4><p>Memilih satu elemen penanda $x$: kasus 1 ($x$ ikut terpilih) memberi $\binom{n-1}{r-1}$, kasus 2 ($x$ tidak ikut) memberi $\binom{n-1}{r}$; jumlah setiap baris $\sum_{r=0}^n \binom{n}{r} = 2^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti kombinatorial (story proof) membuktikan identitas aljabar dengan menghitung satu himpunan yang sama menggunakan dua cara sah yang berbeda [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\binom{n}{r} = \binom{n-1}{r-1} + \binom{n-1}{r}$ dan $\sum_{r=0}^n \binom{n}{r} = 2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari baris ke-5 segitiga Pascal $(1, 5, 10, 10, 5, 1)$, baris ke-6 diperoleh dengan menjumlahkan elemen bertetangga: $(1, 6, 15, 20, 15, 6, 1)$. Jumlahnya tepat $2^6 = 64$. Latihan: buktikan secara kombinatorial bahwa $\sum_{k=0}^n \binom{n}{k} = 2^n$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan koefisien binomial umum untuk pangkat pecahan atau negatif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teorema binomial subbab berikutnya dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghitung segitiga Pascal dengan melupakan angka $1$ di kedua tepi baris.</p>
  </details>
  <details>
  <summary><h3>C. Teorema binomial $(x + y)^n$</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan koefisien ekspansi aljabar $(x+y)^n$ dengan banyaknya cara memilih $k$ faktor $x$ dari $n$ tanda kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan suku tertentu ekspansi $(ax + by)^n$ serta memverifikasi jumlah koefisiennya [S2].</p>
  <h4>Poin bahasan</h4><p>Ekspansi $(x+y)^n = \sum_{k=0}^n \binom{n}{k} x^k y^{n-k}$; substitusi $x=1, y=1$ memberi $2^n$; substitusi $x=1, y=-1$ memberi jumlah selang-seling $= 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema binomial menyatakan bahwa koefisien suku $x^k y^{n-k}$ dalam $(x+y)^n$ tepat sama dengan $\binom{n}{k}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$(x + y)^n = \sum_{k=0}^n \binom{n}{k} x^k y^{n-k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencari suku yang memuat $x^3$ pada ekspansi $(2x - 1)^5$: suku ke-$k=3$ adalah $\binom{5}{3} (2x)^3 (-1)^2 = 10 \times 8x^3 \times 1 = 80 x^3$. Latihan: cari koefisien $x^2 y^4$ pada $(x + 3y)^6$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat bulat non-negatif $n \in \mathbb{N}_0$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju distribusi binomial di rumpun 02 (Variabel Acak Diskrit).</p>
  <h4>Kesalahan umum</h4><p>Lupa memangkatkan koefisien angka (seperti $2$ pada $2x$) bersama variabelnya.</p>
  </details>
  <details>
  <summary><h3>D. Identitas Vandermonde untuk pemilihan dari dua kelompok</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $\binom{m+n}{r} = \sum_{k=0}^r \binom{m}{k} \binom{n}{r-k}$ dan penerapannya pada distribusi hipergeometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pemilihan $r$ objek dari dua populasi terpisah dan memverifikasi totalnya sama dengan $\binom{m+n}{r}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Pemecahan kasus berdasarkan jumlah $k$ objek dari kelompok pertama ($m$) dan $r-k$ dari kelompok kedua ($n$); pembuktian bahwa $\sum_k \frac{\binom{m}{k}\binom{n}{r-k}}{\binom{m+n}{r}} = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Vandermonde menyatakan bahwa memilih $r$ objek dari gabungan dua kelompok terpisah berukuran $m$ dan $n$ dapat dipecah berdasarkan banyaknya wakil dari kelompok pertama [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sum_{k=0}^r \binom{m}{k} \binom{n}{r-k} = \binom{m+n}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 bola merah dan 6 bola biru diambil 3 bola sekaligus ($\binom{10}{3} = 120$). Pecahan menurut banyak bola merah: 0 merah $\binom{4}{0}\binom{6}{3}=20$, 1 merah $\binom{4}{1}\binom{6}{2}=60$, 2 merah $\binom{4}{2}\binom{6}{1}=36$, 3 merah $\binom{4}{3}\binom{6}{0}=4$. Jumlahnya: $20+60+36+4=120$ (cocok!). Latihan: buktikan $\sum_{k=0}^n \binom{n}{k}^2 = \binom{2n}{n}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ekspektasi/varians distribusi hipergeometrik (dibahas di rumpun 02).</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung kajian kasus pengambilan bola Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas $k$ yang menyebabkan $k > m$ atau $r-k > n$ tanpa menganggap kombinasinya nol.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung ukuran himpunan tangan kartu dan lotre</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan $\binom{n}{r}$ untuk menghitung total kombinasi tangan poker 5 kartu, bridge 13 kartu, dan tiket lotre.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran ruang sampel besar permainan kartu dan peluang satu kombinasi spesifik [S2].</p>
  <h4>Poin bahasan</h4><p>Lotre 6/49: $\binom{49}{6} = 13.983.816$; tangan poker 5 kartu: $\binom{52}{5} = 2.598.960$; tangan bridge 13 kartu: $\binom{52}{13} \approx 6{,}35 \times 10^{11}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang sampel kombinasi tangan adalah himpunan seluruh subset berukuran $r$ yang dapat ditarik sekaligus dari dek 52 kartu.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{jackpot } 6/49) = \frac{1}{\binom{49}{6}} = \frac{1}{13.983.816} \approx 7{,}15 \times 10^{-8}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak tangan poker 5 kartu yang seluruhnya berwarna Hati (flush Hati) adalah $\binom{13}{5} = 1.287$, sehingga peluangnya $\frac{1.287}{2.598.960} \approx 0{,}0004952$. Latihan: hitung banyak tangan 5 kartu yang memuat tepat 2 kartu As dan 3 kartu bukan As.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peringkat penuh semua 10 jenis tangan poker.</p>
  <h4>Keterkaitan</h4><p>Menjawab pertanyaan tertunda pada penutup Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Memakai permutasi $P(52, 5)$ pada penyebut padahal urutan memegang 5 kartu di tangan tidak mengubah jenis tangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kombinasi dengan pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik bintang dan sekat (stars and bars) untuk menghitung kombinasi dengan pengulangan $\binom{n + r - 1}{r}$ dan banyaknya solusi bilangan bulat non-negatif.</p>
  <details>
  <summary><h3>A. Gagasan bintang dan sekat (stars and bars)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pemilihan $r$ objek dari $n$ jenis dengan pengulangan menjadi susunan $r$ bintang dan $n-1$ sekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $\binom{n + r - 1}{r}$ dengan memetakan pilihan ke barisan simbol bintang dan sekat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identitas setiap jenis barang diwakili satu kotak di antara $n-1$ sekat; jumlah bintang di kotak ke-$i$ sama dengan banyak barang jenis ke-$i$ yang dipilih; total posisi simbol $r + n - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi dengan pengulangan memilih $r$ item tak terurut dari $n$ jenis berbeda ketika setiap jenis boleh dipilih berkali-kali [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\left(\!\binom{n}{r}\!\right) = \binom{n + r - 1}{r} = \binom{n + r - 1}{n - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membeli 5 buah dari toko yang menyediakan 3 jenis buah (apel, jeruk, mangga) memiliki $\binom{3+5-1}{5} = \binom{7}{5} = \binom{7}{2} = 21$ kombinasi berbeda. Latihan: hitung banyak hasil berbeda (tanpa memperhatikan urutan) saat melempar 4 dadu identik.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila stok setiap jenis buah tersedia minimal sebanyak $r$ (tidak ada batas atas per jenis).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi Bab 7 (penempatan objek identik ke kotak berbeda).</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $n$ dan $r$ sehingga menulis $\binom{n + r - 1}{n}$ (seharusnya $n - 1$, bukan $n$).</p>
  </details>
  <details>
  <summary><h3>B. Solusi bilangan bulat non-negatif $x_1 + ... + x_n = r$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kesetaraan bintang dan sekat untuk menghitung banyaknya vektor solusi bulat non-negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak solusi bulat $x_i \ge 0$ dari persamaan linier sederhana $\sum x_i = r$ [S2].</p>
  <h4>Poin bahasan</h4><p>Bijeksi antara kombinasi dengan pengulangan dan solusi $x_1 + ... + x_n = r$, $x_i \ge 0$; interpretasi peubah $x_i$ sebagai banyak bintang di kotak ke-$i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi bilangan bulat non-negatif adalah tupel $(x_1, ..., x_n) \in \mathbb{N}_0^n$ yang memenuhi $\sum_{i=1}^n x_i = r$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyak solusi $x_1 + ... + x_n = r$ dengan $x_i \ge 0$ adalah $\binom{n + r - 1}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan $x_1 + x_2 + x_3 + x_4 = 10$ dengan $x_i \ge 0$ memiliki $\binom{10 + 4 - 1}{4 - 1} = \binom{13}{3} = 286$ solusi bulat. Latihan: hitung banyak solusi $a + b + c = 8$ dengan $a, b, c \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak langsung mencakup kasus batas bawah berbeda atau batas atas (dibahas pada dua subbab berikut).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung untuk soal cerita pembagian hadiah identik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\binom{n + r}{r}$ karena lupa bahwa jumlah sekat untuk $n$ kotak adalah $n - 1$, bukan $n$.</p>
  </details>
  <details>
  <summary><h3>C. Solusi bilangan bulat positif dan batas bawah umum</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi syarat $x_i \ge 1$ atau $x_i \ge a_i$ dengan substitusi pergeseran variabel $y_i = x_i - a_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggeser batas bawah persamaan bulat ke nol dan menerapkan bintang dan sekat [S2].</p>
  <h4>Poin bahasan</h4><p>Kasus positif ketat $x_i \ge 1$ memberi $\binom{r - 1}{n - 1}$ (syarat $r \ge n$); kasus batas bawah berbeda $x_i \ge a_i$ memberi $y_1 + ... + y_n = r - \sum a_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi pergeseran variabel $y_i = x_i - a_i$ mengubah kendala $x_i \ge a_i$ menjadi $y_i \ge 0$ tanpa mengubah jumlah solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $x_1 + ... + x_n = r$ dengan $x_i \ge a_i$ dan $r' = r - \sum_{i=1}^n a_i \ge 0$, maka banyak solusinya adalah $\binom{r' + n - 1}{n - 1}$. Khusus $a_i = 1$: $\binom{r - 1}{n - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagikan 12 permen identik kepada 4 anak agar tiap anak mendapat minimal 1 permen: $\binom{12-1}{4-1} = \binom{11}{3} = 165$ cara. Jika anak sulung wajib minimal 3 dan lainnya minimal 1, maka $r' = 12 - (3+1+1+1) = 6$, sehingga banyaknya $\binom{6+3}{3} = \binom{9}{3} = 84$ cara. Latihan: hitung solusi $x_1+x_2+x_3=15$ dengan $x_1 \ge 2, x_2 \ge 3, x_3 \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Jika $\sum a_i > r$, maka tidak ada solusi (jawabannya tepat $0$).</p>
  <h4>Keterkaitan</h4><p>Dasar penting untuk distribusi kupon identik bersyarat Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi jumlah variabel $n$ alih-alih mengurangi jumlah total $r$ ketika melakukan pergeseran batas bawah.</p>
  </details>
  <details>
  <summary><h3>D. Menangani ketidaksamaan $\sum x_i \le r$ dengan variabel sisa</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ketidaksamaan menjadi persamaan dengan menambahkan satu variabel penampung (slack variable) $s \ge 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung solusi bulat non-negatif dari ketidaksamaan $x_1 + ... + x_n \le r$ [S1].</p>
  <h4>Poin bahasan</h4><p>Pengenalan variabel sisa $s = r - (x_1 + ... + x_n) \ge 0$; persamaan setara $x_1 + ... + x_n + s = r$; jumlah solusi menjadi $\binom{r + n}{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel sisa (slack variable) adalah variabel non-negatif tambahan yang menyerap selisih antara ruas kanan $r$ dan jumlah variabel asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyak solusi $x_1 + ... + x_n \le r$ ($x_i \ge 0$) sama dengan solusi $x_1 + ... + x_n + s = r$, yaitu $\binom{r + (n+1) - 1}{r} = \binom{r + n}{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih paling banyak 5 kue dari 3 jenis kue yang tersedia memiliki solusi $x_1 + x_2 + x_3 \le 5$, yaitu $\binom{5 + 3}{3} = \binom{8}{3} = 56$ cara (termasuk pilihan 0 kue). Latihan: hitung banyak solusi bulat non-negatif $x_1 + x_2 + x_3 < 6$.</p>
  <h4>Batas Cakupan</h4><p>Khusus ketidaksamaan $\le r$ dengan $x_i \ge 0$; untuk batas ketat $< r$ pada bilangan bulat, ubah dulu menjadi $\le r - 1$.</p>
  <h4>Keterkaitan</h4><p>Menyambung identitas tongkat hoki segitiga Pascal $\sum_{k=0}^r \binom{k+n-1}{n-1} = \binom{r+n}{n}$.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah $< r$ menjadi $\le r - 1$ sebelum menambahkan variabel sisa.</p>
  </details>
  <details>
  <summary><h3>E. Batas atas sederhana $x_i \le u$ lewat komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menangani kendala batas atas satu variabel menggunakan pengurangan kasus yang melanggar batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung solusi bulat dengan satu variabel terbatas atas memakai pencacahan komplemen [S2].</p>
  <h4>Poin bahasan</h4><p>Komplemen dari $x_1 \le u$ adalah $x_1 \ge u + 1$; reduksi ke batas bawah; catatan bahwa dua atau lebih batas atas saling beririsan diselesaikan di Buku 03.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencacahan batas atas tunggal mengurangkan solusi dengan $x_1 \ge u + 1$ dari total solusi tanpa batas atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>$N(x_1 \le u) = \binom{r + n - 1}{n - 1} - \binom{r - (u+1) + n - 1}{n - 1}$ (suku kedua bernilai $0$ jika $r < u + 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung solusi $x_1 + x_2 + x_3 = 8$ ($x_i \ge 0$) dengan syarat $x_1 \le 4$: total tanpa batas adalah $\binom{10}{2} = 45$. Kasus terlarang $x_1 \ge 5$ memiliki $r' = 8 - 5 = 3$, memberi $\binom{5}{2} = 10$. Jadi jawabannya $45 - 10 = 35$. Latihan: ulangi bila syaratnya $x_1 \le 3$.</p>
  <h4>Batas Cakupan</h4><p>Untuk tiga variabel yang semuanya dibatasi atas (misal $x_i \le 4$), irisan pelanggaran ganda wajib memakai inklusi-eksklusi Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Buku 02 ke prinsip inklusi-eksklusi Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Memakai $x_1 \ge u$ (bukan $u + 1$) sebagai komplemen dari $x_1 \le u$ sehingga membuang solusi $x_1 = u$ yang sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penempatan objek ke kotak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan empat kombinasi klasik penempatan $r$ bola ke dalam $n$ kotak (berbeda/identik x berbeda/identik) beserta syarat kapasitas kotak.</p>
  <details>
  <summary><h3>A. Bola berbeda ke kotak berbeda (bebas dan bersyarat)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan penempatan bola berlabel ke kotak berlabel sebagai fungsi $f: R \to N$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak cara menempatkan $r$ bola berbeda ke $n$ kotak berbeda baik bebas, maksimal satu per kotak, maupun kuota tetap [S1].</p>
  <h4>Poin bahasan</h4><p>Bebas (boleh kosong): $n^r$; maksimal satu bola per kotak (injektif): $P(n, r)$; kuota tetap $(r_1, ..., r_n)$: koefisien multinomial $\frac{r!}{r_1!...r_n!}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah penempatan bola ke kotak berlabel adalah pemodelan berbagai eksperimen peluang seperti melempar dadu, survei pilihan, dan pembagian tugas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bebas: $n^r$. Kuota tepat $(r_1, ..., r_n)$ dengan $\sum r_i = r$: $\frac{r!}{r_1! ... r_n!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan 5 tugas berbeda ke 3 karyawan berbeda: tanpa syarat ada $3^5 = 243$ cara. Jika karyawan A mendapat 2, B mendapat 2, dan C mendapat 1, banyaknya $\frac{5!}{2! 2! 1!} = 30$ cara. Latihan: hitung peluang pembagian acak 5 tugas itu tepat menghasilkan kuota $(2, 2, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Kasus 'tidak ada kotak kosong' (fungsi surjektif) membutuhkan prinsip inklusi-eksklusi Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1 dan Bab 4 ke dalam kerangka fungsi pemetaan.</p>
  <h4>Kesalahan umum</h4><p>Menulis $r^n$ alih-alih $n^r$ saat bola berbeda masuk ke kotak berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Bola identik ke kotak berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kembali masalah bola identik dan kotak berbeda ke metode bintang dan sekat Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kasus kotak boleh kosong versus wajib terisi pada penempatan bola identik [S2].</p>
  <h4>Poin bahasan</h4><p>Kotak boleh kosong: $\binom{n + r - 1}{r}$; setiap kotak minimal satu bola: $\binom{r - 1}{n - 1}$ ($r \ge n$).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena bola identik, yang menentukan satu hasil penempatan hanyalah vektor jumlah bola $(x_1, ..., x_n)$ di tiap kotak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Boleh kosong: $\binom{n + r - 1}{n - 1}$. Wajib terisi ($\ge 1$): $\binom{r - 1}{n - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagikan 7 kupon makan identik ke 3 mahasiswa: bila boleh ada yang tidak dapat, $\binom{9}{2} = 36$ cara; bila setiap mahasiswa minimal dapat 1 kupon, $\binom{6}{2} = 15$ cara. Latihan: bandingkan jumlahnya dengan kasus kupon bernomor berbeda ($3^7 = 2.187$).</p>
  <h4>Batas Cakupan</h4><p>Dalam pemodelan peluang fisik (misal statistik Bose-Einstein vs Maxwell-Boltzmann), asumsi sama-peluang harus dinyatakan jelas!</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap hasil bintang-dan-sekat sama-peluang untuk lemparan dadu atau pelemparan koin fisik (di fisika klasik/peluang standar, bola/lemparan selalu berlabel).</p>
  </details>
  <details>
  <summary><h3>C. Bola berbeda ke kotak identik (pengelompokan tim)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cara membagi $r$ orang berbeda ke dalam tim-tim tak berlabel dengan membagi faktorial ukuran tim yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi $n$ objek berbeda ke dalam kelompok berukuran sama maupun berbeda secara tepat [S2].</p>
  <h4>Poin bahasan</h4><p>Pembagian menjadi 2 tim berbeda ukuran (misal 3 dan 5): $\binom{8}{3} = 56$; pembagian menjadi 2 tim sama ukuran (4 dan 4) tak berlabel: $\frac{1}{2!}\binom{8}{4} = 35$; pembagian umum $k$ tim identik berukuran sama $m$: $\frac{(km)!}{(m!)^k k!}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagian ke kotak identik menghilangkan label tim sehingga menukar seluruh isi dua tim berukuran sama tidak menciptakan pengelompokan baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Membagi $2m$ objek ke $2$ kelompok tak berlabel berukuran $m$: $\frac{(2m)!}{(m!)^2 2!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 6 pemain berbeda menjadi 2 tim masing-masing 3 pemain untuk pertandingan persahabatan (nama tim tidak dibedakan): $\frac{6!}{3! 3! 2!} = \frac{720}{72} = 10$ cara (bukan 20). Jika dibagi menjadi 3 pasang ganda (@2 pemain), banyaknya $\frac{6!}{(2!)^3 3!} = \frac{720}{48} = 15$ cara. Latihan: bagi 8 orang menjadi 4 pasang.</p>
  <h4>Batas Cakupan</h4><p>Rumus bilangan Stirling jenis kedua $S(r, n)$ untuk ukuran tim bebas cukup diperkenalkan sebagai konsep tanpa tabel besar.</p>
  <h4>Keterkaitan</h4><p>Sangat penting pada soal cerita pembagian tim dan audit kesalahan ganda Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $k!$ juga pada kelompok-kelompok yang ukurannya berbeda (misal tim 5 orang dan tim 3 orang).</p>
  </details>
  <details>
  <summary><h3>D. Bola identik ke kotak identik (partisi bilangan bulat)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pencacahan manual partisi bilangan bulat $p(r)$ untuk $r$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar seluruh partisi bilangan bulat untuk $r \le 7$ dan membedakannya dari bintang dan sekat [S2].</p>
  <h4>Poin bahasan</h4><p>Arti urutan menurun $x_1 \ge x_2 \ge ... \ge x_n \ge 0$; daftar manual partisi $r = 4$ ($5$ partisi) dan $r = 5$ ($7$ partisi); ketiadaan rumus tertutup elementer sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi bilangan bulat dari $r$ ke dalam paling banyak $n$ bagian adalah cara menulis $r$ sebagai jumlah tak terurut bilangan asli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus faktorial elementer tunggal; lakukan pencacahan sistematis terurut menurun (lexicographic descending).</p>
  <h4>Contoh &amp; latihan</h4><p>Menempatkan 5 koin identik ke dalam 3 kantong identik (boleh kosong): partisi yang mungkin adalah $(5,0,0), (4,1,0), (3,2,0), (3,1,1), (2,2,1)$, tepat $5$ cara berbeda. Bila kantong wajib terisi semua, tersisa 2 cara: $(3,1,1)$ dan $(2,2,1)$. Latihan: daftarkan semua partisi 6 koin identik ke 3 kantong identik.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk nilai kecil ($r \le 8$); rumus asimtotik Hardy-Ramanujan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi empat kasus matriks penempatan bola ke kotak.</p>
  <h4>Kesalahan umum</h4><p>Memakai bintang dan sekat $\binom{7}{2} = 21$ untuk kotak identik padahal $(5,0,0), (0,5,0), (0,0,5)$ semuanya sama.</p>
  </details>
  <details>
  <summary><h3>E. Tabel empat kuadran penempatan bola ke kotak</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta referensi cepat empat kasus penempatan beserta contoh pemodelan nyata masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih baris tepat pada matriks $2 \times 2$ penempatan objek ke kotak dalam hitungan detik [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ringkasan (Bola Beda/Identik) $\times$ (Kotak Beda/Identik) untuk kondisi bebas dan minimal satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Twelvefold way (versi ringkas) adalah tabel klasifikasi masalah pencacahan menurut sifat keterbedaan objek dan wadah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beda $\to$ Beda: $n^r$ (bebas). 2) Identik $\to$ Beda: $\binom{n+r-1}{r}$ (bebas) / $\binom{r-1}{n-1}$ ($\ge 1$). 3) Beda $\to$ Identik: kuota sama bagi $k!$. 4) Identik $\to$ Identik: daftar partisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagikan 4 hadiah berbeda kepada 3 pemenang (1 orang boleh dapat banyak) adalah kasus (1): $3^4 = 81$. Membagikan 4 voucher identik kepada 3 pemenang adalah kasus (2): $\binom{6}{2} = 15$. Latihan: klasifikasikan masalah melempar 5 dadu berbeda dan membagi 10 mahasiswa ke 2 kelompok studi tak bernama.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup 4 kuadran bebas dan kuota dasar.</p>
  <h4>Keterkaitan</h4><p>Rangkuman Bab 7 yang digunakan langsung pada Bab 15 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menentukan identik/berbeda secara keliru dari sudut pandang kalimat soal (misal menganggap voucher diskon bernilai sama sebagai berbeda).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemilihan dengan syarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik pemecahan kasus saling lepas, komplemen, dan syarat kuota pada masalah pemilihan kombinasi maupun permutasi.</p>
  <details>
  <summary><h3>A. Pemilihan panitia dengan minimal atau maksimal satu kelompok</h3></summary>
  <p><strong>Catatan:</strong> Memecah syarat 'minimal $k$ wanita' atau 'maksimal $m$ pria' menjadi kasus jumlah yang saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan pemilihan komite dengan batas kuota gender, prodi, atau jabatan [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi komposisi total dua grup ($n_1$ dan $n_2$); perbandingan strategi langsung (jumlahkan kasus) vs komplemen (total dikurangi kasus terlarang).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuota pemilihan membatasi jumlah wakil dari satu sub-kelompok pada interval $[k_{\min}, k_{\max}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = \sum_{k=k_{\min}}^{k_{\max}} \binom{n_1}{k} \binom{n_2}{r - k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 6 pria dan 5 wanita dipilih panitia 4 orang dengan syarat minimal 1 wanita: cara komplemen memberi $\binom{11}{4} - \binom{6}{4} = 330 - 15 = 315$ cara (jauh lebih cepat dibanding menjumlah 4 kasus). Latihan: hitung jika disyaratkan minimal 2 pria dan minimal 1 wanita.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada 2 atau 3 sub-kelompok saling lepas.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung identitas Vandermonde Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 'minimal 1 wanita' dengan memilih 1 wanita dulu ($\binom{5}{1}$) lalu 3 orang bebas dari 10 sisa ($\binom{10}{3}$), yang menghasilkan $600 > 330$ karena menghitung ganda!</p>
  </details>
  <details>
  <summary><h3>B. Syarat dua orang tertentu menolak bersama (atau wajib bersama)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kendala relasional antar-individu tertentu dalam pemilihan subset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pemecahan kasus maupun komplemen untuk pasangan yang wajib atau dilarang bersama [S2].</p>
  <h4>Poin bahasan</h4><p>Wajib bersama ($A$ dan $B$ keduanya ikut atau keduanya tidak ikut): $\binom{n-2}{r-2} + \binom{n-2}{r}$; tidak mau bersama: $\binom{n}{r} - \binom{n-2}{r-2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala pasangan adalah syarat biner yang mengikat keputusan masuknya dua elemen tertentu $A$ dan $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak bersama: $\binom{n}{r} - \binom{n-2}{r-2}$. Wajib bersama: $\binom{n-2}{r-2} + \binom{n-2}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 9 orang dipilih tim 4 orang, namun Andi dan Budi menolak berada satu tim: total tanpa syarat $\binom{9}{4} = 126$. Tim yang memuat keduanya ada $\binom{7}{2} = 21$. Maka yang sah ada $126 - 21 = 105$ tim. Latihan: hitung banyak tim bila Andi dan Budi hanya mau ikut jika bersama-sama.</p>
  <h4>Batas Cakupan</h4><p>Untuk banyak pasangan bertentangan sekaligus, diperlukan teori himpunan bebas graf atau inklusi-eksklusi.</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 5 dan persiapan Bab 14 (latihan kombinasi).</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'wajib bersama' berarti keduanya wajib terpilih ($\binom{n-2}{r-2}$ saja) dan lupa kasus keduanya sama-sama tidak terpilih.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan terlebih dahulu baru penyusunan (pilih lalu tata)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan paradigma dua langkah: pilih subset menggunakan kombinasi, lalu susun urutannya dengan permutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah masalah kompleks menjadi tahap pemilihan dan tahap penataan [S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa memilih lalu menata menghindari hitung ganda; contoh memilih 2 vokal dan 3 konsonan lalu menyusunnya menjadi kata 5 huruf berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode pilih-lalu-tata (choose-then-arrange) memisahkan penentuan keanggotaan ($\binom{n}{r}$) dari penentuan urutan ($r!$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika subset berukuran $r$ terdiri atas $k_1$ dari grup 1 dan $k_2$ dari grup 2 ($k_1+k_2=r$), lalu disusun linier tanpa syarat: $\binom{n_1}{k_1} \binom{n_2}{k_2} \cdot r!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun kata 4 huruf berbeda terdiri atas 2 vokal (dari 5 vokal) dan 2 konsonan (dari 21 konsonan): pilih huruf $\binom{5}{2} \binom{21}{2} = 10 \times 210 = 2.100$, lalu susun $4! = 24$. Total $= 2.100 \times 24 = 50.400$ kata. Latihan: hitung banyak cara memilih 3 pria dan 2 wanita lalu menyusunnya dalam satu baris foto.</p>
  <h4>Batas Cakupan</h4><p>Jika ada huruf yang berulang di dalam grup terpilih, ganti $r!$ dengan permutasi objek kembar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kombinasi Bab 5 dan permutasi Bab 2 serta Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $P(5,2) \cdot P(21,2)$ untuk kata 4 huruf vokal-konsonan karena lupa posisi vokal dan konsonan dapat saling bertukar.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan dengan syarat jarak atau tidak bersebelahan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cara memilih $r$ objek dari barisan $1, 2, ..., n$ sehingga tidak ada dua objek terpilih yang bertetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode celah tak berurut untuk memilih $r$ kursi tidak bersebelahan dari $n$ kursi [S1].</p>
  <h4>Poin bahasan</h4><p>Susun $n - r$ kursi kosong (identik) terlebih dahulu, menciptakan $n - r + 1$ celah; pilih $r$ celah untuk ditempati ($\binom{n - r + 1}{r}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Subset non-konsekutif adalah himpunan bagian dari $\{1, ..., n\}$ yang tidak memuat pasangan bilangan berurutan $(i, i+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyak cara memilih $r$ posisi tidak berurutan yang saling tidak bersebelahan dari $n$ posisi berbaris adalah $\binom{n - r + 1}{r}$ (syarat $n \ge 2r - 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih 3 hari berbeda dalam 10 hari agar tidak ada dua hari berturutan: sisakan $10 - 3 = 7$ hari kosong, ada $8$ celah di antaranya. Pilih 3 celah: $\binom{8}{3} = 56$ cara. Latihan: hitung banyak cara memilih 4 bola dari 12 bola berjajar tanpa ada dua yang bersebelahan.</p>
  <h4>Batas Cakupan</h4><p>Khusus barisan linier; untuk susunan melingkar diperlukan pemecahan kasus posisi 1 terpilih vs tidak terpilih.</p>
  <h4>Keterkaitan</h4><p>Versi kombinasi dari metode celah Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung secara langsung dengan mengurangkan pasangan bersebelahan sekali saja (lupa irisan tiga bersebelahan).</p>
  </details>
  <details>
  <summary><h3>E. Audit kesalahan hitung ganda pada pemilihan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dan memperbaiki pola klasik hitung ganda 'pilih wakil wajib dulu lalu pilih bebas sisanya'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan terjadinya hitung ganda memakai contoh kecil ($n=4, r=2$) dan memperbaikinya [S1].</p>
  <h4>Poin bahasan</h4><p>Mengapa 'pilih 1 laki-laki lalu pilih 2 sisa bebas' menghitung ganda pasangan dua laki-laki; verifikasi dengan mendaftar seluruh subset.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung ganda (double counting error) terjadi ketika satu subset valid yang sama dapat dihasilkan melalui dua jalur pilihan bertahap yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib: jika suatu subset punya 2 elemen dari grup target (misal $L_1, L_2$), periksa apakah prosedur memilih $L_1$ lalu $L_2$ berbeda jalurnya dari memilih $L_2$ lalu $L_1$. Jika ya, terjadi hitung ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 2 laki-laki ($L_1, L_2$) dan 2 perempuan ($P_1, P_2$) dipilih 2 orang dengan minimal 1 laki-laki. Total yang benar hanya $5$ tim ($\binom{4}{2} - \binom{2}{2} = 6 - 1 = 5$). Prosedur keliru 'pilih 1 L lalu 1 bebas' memberi $2 \times 3 = 6$ karena tim $\{L_1, L_2\}$ terhitung dua kali. Latihan: jelaskan hitung ganda serupa pada pemilihan 2 kartu yang minimal berisi 1 kartu As.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk deteksi pola kesalahan pada prosedur bertahap.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan nomor satu pada Bab 12 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan strategi 'minimal satu' pada permutasi wajib masuk (Bab 3) dengan pemilihan kombinasi tanpa urutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menghitung besar ruang sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan penggunaan teknik pencacahan Bab 1 sampai Bab 8 untuk menentukan kardinalitas penyebut $|\Omega|$ pada berbagai eksperimen peluang klasik.</p>
  <details>
  <summary><h3>A. Menentukan $|\Omega|$ pada eksperimen multi-objek</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dadu, koin, kartu, dan bola dalam satu percobaan gabungan tanpa kehilangan konsistensi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $|\Omega|$ sama-peluang bagi percobaan gabungan dua hingga tiga komponen berbeda [S2].</p>
  <h4>Poin bahasan</h4><p>Pemakaian aturan perkalian antar-komponen; menjaga konsistensi semua komponen berurut atau semua sesuai definisi sama-peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang sampel gabungan adalah hasil kali Kartesius $\Omega = \Omega_1 \times ... \times \Omega_m$ dari ruang sampel tiap sub-percobaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>$|\Omega| = |\Omega_1| \times |\Omega_2| \times ... \times |\Omega_m|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melempar 2 dadu berbeda warna, 3 koin seimbang, dan menarik 1 kartu dari dek 52 kartu memberi $|\Omega| = 36 \times 8 \times 52 = 14.976$ hasil sama-peluang. Latihan: tentukan $|\Omega|$ untuk melempar 1 dadu dan menarik 2 kartu sekaligus tanpa pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bobot tak seragam antar-komponen.</p>
  <h4>Keterkaitan</h4><p>Menyambung ruang sampel Buku 01 dengan alat pencacahan Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Mencampur komponen yang dicacah dengan kombinasi dan komponen berurut tanpa menyesuaikan pembilang peristiwa.</p>
  </details>
  <details>
  <summary><h3>B. Memilih $|\Omega|$ berurut vs tak berurut secara konsisten</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemilihan penyebut $P(n,r)$ atau $C(n,r)$ menghasilkan peluang sama persis asalkan pembilang $|A|$ konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung satu soal peluang dengan dua pilihan $|\Omega|$ (berurut dan tak berurut) dan mengonfirmasi hasil identik [S1].</p>
  <h4>Poin bahasan</h4><p>Pembilang dan penyebut keduanya dikalikan $r!$ saat beralih dari tak berurut ke berurut; syarat konsistensi wajib.</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi representasi peluang berarti rasio $|A|/|\Omega|$ tidak berubah bila kedua sisi sama-sama menghitung urutan atau sama-sama mengabaikannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{|A_{\text{berurut}}|}{|\Omega_{\text{berurut}}|} = \frac{r! \cdot |A_{\text{tak urut}}|}{r! \cdot |\Omega_{\text{tak urut}}|} = \frac{|A_{\text{tak urut}}|}{|\Omega_{\text{tak urut}}|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menarik 2 bola dari 3 merah dan 2 biru tanpa pengembalian, peluang keduanya merah: (a) tak urut: $\frac{\binom{3}{2}}{\binom{5}{2}} = \frac{3}{10}$; (b) berurut: $\frac{3 \times 2}{5 \times 4} = \frac{6}{20} = \frac{3}{10}$. Keduanya tepat sama. Latihan: buktikan kesamaan serupa untuk peluang mendapat 1 merah dan 1 biru.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pengambilan tanpa pengembalian; pada pengambilan dengan pengembalian, pembilang/penyebut kombinasi tidak sama-peluang.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kesalahan pencampuran permutasi-kombinasi di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai kombinasi di penyebut ($\binom{5}{2}=10$) tetapi permutasi di pembilang ($3 \times 2 = 6$), menghasilkan $6/10$ yang salah dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari ruang sampel bintang-dan-sekat yang tak sama-peluang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hasil bintang-dan-sekat tidak boleh dipakai sebagai $|\Omega|$ peluang lemparan dadu fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan kegagalan peluang klasik pada ruang sampel tak berlabel untuk objek fisik acak [S1].</p>
  <h4>Poin bahasan</h4><p>Contoh 2 koin: $\{AA, AG, GG\}$ ($3$ bintang-sekat) tidak sama-peluang karena $AG$ punya $2$ cara berlabel; contoh 2 dadu identik (21 bintang-sekat vs 36 pasangan berurut).</p>
  <h4>Definisi &amp; notasi</h4><p>Non-equiprobabilitas bintang-dan-sekat terjadi pada percobaan independen karena konfigurasi seimbang memiliki lebih banyak realisasi berlabel daripada konfigurasi ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $r$ lemparan dadu, selalu gunakan $|\Omega| = 6^r$ (bukan $\binom{6+r-1}{r}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 2 dadu, peluang jumlah 7 dihitung dari $|\Omega| = 36$ memberi $6/36 = 1/6$. Jika salah memakai 21 hasil tak berurut, hasilnya menjadi $3/21 = 1/7$ (keliru karena $(1,6)$ dan $(3,4)$ masing-masing punya bobot $2/36$, sedangkan $(1,1)$ hanya $1/36$). Latihan: bandingkan bobot $(6,6)$ dan $(5,6)$ pada 2 dadu.</p>
  <h4>Batas Cakupan</h4><p>Pada mekanika kuantum boson (Bose-Einstein), ruang bintang-dan-sekat memang sama-peluang, tetapi itu di luar peluang klasik sehari-hari.</p>
  <h4>Keterkaitan</h4><p>Memperdalam peringatan Bab 1 Buku 01 dan Bab 7 Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua dadu yang berwarna sama mengubah peluang munculnya jumlah mata dadu.</p>
  </details>
  <details>
  <summary><h3>D. Besar ruang sampel pada permainan kartu, dadu, dan sandi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ukuran $|\Omega|$ baku untuk permainan standar agar siap dipakai sebagai penyebut soal peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menyebutkan dan memverifikasi $|\Omega|$ untuk 6 jenis percobaan standar [S2].</p>
  <h4>Poin bahasan</h4><p>5 koin ($32$); 3 dadu ($216$); 4 dadu ($1.296$); 5 kartu poker ($\binom{52}{5}=2.598.960$); 13 kartu bridge ($\binom{52}{13}=635.013.559.600$); PIN 6 digit ($10^6$).</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi kardinalitas baku memudahkan pengecekan kewajaran skala peluang pada masalah permainan klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tangan 5 kartu: $\binom{52}{5} = \frac{52 \times 51 \times 50 \times 49 \times 48}{120} = 2.598.960$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk peluang muncul tepat satu pasang angka sama pada 4 dadu, penyebutnya $|\Omega| = 6^4 = 1.296$. Latihan: hitung besar ruang sampel memilih 3 huruf kapital acak berbeda diikuti 3 angka berbeda.</p>
  <h4>Batas Cakupan</h4><p>Khusus dek standar 52 kartu dan dadu 6 sisi.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada Bab 10 (Peluang dengan pencacahan).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $120$ ($5!$) saat menghitung $\binom{52}{5}$ sehingga angkanya terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Uji skala kewajaran ruang sampel sebelum menghitung pembilang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kebiasaan memperkirakan orde besar $|\Omega|$ agar kesalahan eksponen atau faktorial segera tertangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek batas atas dan bawah $|\Omega|$ menggunakan estimasi cepat sebelum menyelesaikan soal peluang [S1].</p>
  <h4>Poin bahasan</h4><p>Membandingkan $\binom{n}{r}$ dengan $n^r / r!$; memastikan $P(n, r) \le n^r$; memastikan $\binom{n}{r} \le P(n, r)$; pemeriksaan nilai pembilang $|A| \le |\Omega|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji batas kardinalitas adalah verifikasi hierarki ketidaksamaan $\binom{n}{r} \le P(n, r) \le n^r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $1 \le r \le n$: $\frac{n^r}{r!} \ge \binom{n}{r}$ dan $P(n, r) \le n^r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila hasil perhitungan tangan 3 kartu dari 52 kartu memberi angka lebih dari $52^3 = 140.608$, pasti ada galat. Nilai benarnya $\binom{52}{3} = 22.100 < P(52,3) = 132.600 < 140.608$. Latihan: urutkan besar $\binom{10}{4}$, $P(10,4)$, dan $10^4$ lalu verifikasi angkanya.</p>
  <h4>Batas Cakupan</h4><p>Uji kewajaran menangkap galat besar, bukan galat aritmatika kecil.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 10 dan Bab 16 (menaksir banyak susunan).</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah memeriksa apakah $|A|$ lebih besar daripada $|\Omega|$ sebelum membagi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peluang dengan pencacahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan teknik pencacahan Bab 1 sampai Bab 9 ke dalam rumus peluang klasik Laplace $P(A) = |A|/|\Omega|$ untuk berbagai masalah permainan dan pemilihan acak.</p>
  <details>
  <summary><h3>A. Peluang memilih kelompok campuran (pola hipergeometrik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang mengambil tepat $k$ objek sukses dari populasi $m$ sukses dan $n$ gagal tanpa pengembalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus $P(k) = \frac{\binom{m}{k}\binom{n}{r-k}}{\binom{m+n}{r}}$ pada masalah bola, lampu cacat, dan panitia [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi total $N = m+n$, target sukses $m$, ukuran sampel $r$, dan jumlah target $k$; verifikasi batas $\max(0, r-n) \le k \le \min(m, r)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus hipergeometrik menghitung peluang komposisi sampel berukuran $r$ yang ditarik seragam tanpa pengembalian dari populasi dua kategori [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(k \text{ sukses}) = \frac{\binom{m}{k} \binom{n}{r - k}}{\binom{m + n}{r}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kotak berisi 12 komponen (4 cacat, 8 baik) dipilih 3 komponen acak tanpa pengembalian. Peluang tepat 2 cacat adalah $\frac{\binom{4}{2}\binom{8}{1}}{\binom{12}{3}} = \frac{6 \times 8}{220} = \frac{48}{220} = \frac{12}{55} \approx 0{,}2182$. Latihan: hitung peluang minimal 1 komponen cacat memakai komplemen.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat ekspektasi dan varians distribusi hipergeometrik berada di rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Penerapan utama Vandermonde Bab 5 dan kajian kasus bola Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus binomial $\binom{3}{2} (4/12)^2 (8/12)^1$ untuk pengambilan tanpa pengembalian dari populasi kecil.</p>
  </details>
  <details>
  <summary><h3>B. Peluang susunan tempat duduk dan blok berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang sekelompok orang tertentu duduk berdampingan atau tidak berdampingan dalam baris maupun meja bundar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang posisi berdampingan linier dan melingkar memakai rasio permutasi [S2].</p>
  <h4>Poin bahasan</h4><p>Baris linier: $\frac{(n-k+1)! k!}{n!}$; meja bundar untuk 2 orang ($k=2$): $\frac{2! (n-2)!}{(n-1)!} = \frac{2}{n-1}$; cek cepat lewat argumen simetri langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang posisi acak mengasumsikan seluruh $n!$ (atau $(n-1)!$) penataan sama-peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua orang tertentu duduk berdampingan di baris berisi $n$ kursi: $P = \frac{2}{n}$. Di meja bundar berisi $n$ kursi: $P = \frac{2}{n-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima teman duduk acak di meja bundar: peluang Andi dan Budi berdampingan adalah $\frac{2! \cdot 3!}{4!} = \frac{12}{24} = \frac{1}{2}$ (cek simetri: setelah Andi duduk, tersisa 4 kursi dan 2 di antaranya tepat di sebelah Andi, sehingga $2/4 = 1/2$). Latihan: hitung peluang 3 orang tertentu duduk berurutan dalam satu baris 7 kursi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan preferensi tempat duduk tertentu.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 ke perhitungan peluang klasik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang 2 orang berdampingan di meja bundar sama dengan di baris lurus ($2/n$ alih-alih $2/(n-1)$).</p>
  </details>
  <details>
  <summary><h3>C. Peluang tangan poker sederhana (pair, flush, full house)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang beberapa pola tangan 5 kartu dari dek standar 52 kartu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun pembilang untuk flush, four of a kind, dan full house serta membaginya dengan $\binom{52}{5}$ [S2].</p>
  <h4>Poin bahasan</h4><p>Four of a kind: $13 \times 48$; Full house (3 kembar + 2 kembar): $13 \binom{4}{3} \times 12 \binom{4}{2}$; Flush (termasuk straight flush): $4 \binom{13}{5}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang tangan poker klasik mengukur kelangkaan suatu pola 5 kartu yang diambil sekaligus tanpa pengembalian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Full house: $\frac{13 \cdot 4 \cdot 12 \cdot 6}{\binom{52}{5}} = \frac{3.744}{2.598.960} \approx 0{,}001441$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak cara mendapat Four of a Kind adalah memilih 1 peringkat ($13$ cara), mengambil semua 4 kartunya ($\binom{4}{4}=1$), dan 1 kartu pendamping ($48$ cara), total $624$ tangan. Peluangnya $\frac{624}{2.598.960} = \frac{1}{4.165} \approx 0{,}000240$. Latihan: hitung banyak tangan Two Pair (dua pasang peringkat berbeda plus satu kartu lain).</p>
  <h4>Batas Cakupan</h4><p>Pada full house dan two pair, penting membedakan pemilihan peringkat sama banyak (pakai kombinasi) vs berbeda banyak (pakai permutasi).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung paradigma pilih-lalu-susun Bab 5 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung Two Pair dengan $13 \binom{4}{2} \times 12 \binom{4}{2} \times 44$ (menghitung ganda urutan dua pasang, seharusnya $\binom{13}{2}$ bukan $13 \times 12$!).</p>
  </details>
  <details>
  <summary><h3>D. Peluang pembagian acak ke beberapa kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang bahwa dua pemain kuat terpisah di dua grup berbeda atau kartu As tersebar rata ke 4 pemain bridge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang pemisahan atau pengelompokan objek istimewa memakai argumen ruang kosong [S1].</p>
  <h4>Poin bahasan</h4><p>Memisahkan 2 pemain unggulan ke 2 grup berbeda berukuran $m$; penyebaran 4 kartu As ke 4 tangan bridge masing-masing 13 kartu.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang penyebaran merata mengukur kemungkinan setiap kelompok menerima tepat satu elemen dari himpunan objek khusus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $4$ kartu As di 4 pemain bridge (13 kartu/pemain): pilih 1 pemain untuk tiap As ($4! = 24$ cara penempatan berurut) atau gunakan pembagian $\frac{4! \cdot 48! / (12!)^4}{52! / (13!)^4}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam turnamen 8 tim dibagi acak menjadi 2 grup @4 tim, peluang dua tim unggulan berada di grup berbeda adalah $\frac{4}{7} \approx 0{,}5714$ (cek: setelah tim 1 masuk salah satu grup, tersisa 7 slot total dan 4 slot di grup lawan). Latihan: hitung peluang kedua tim berada di grup yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas turnamen sistem gugur multi-babak penuh (bracket seeding).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 (pembagian tim) dengan teknik argumen slot cepat.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang dua tim unggulan terpisah adalah $1/2$ (padahal salah satu slot di grup tim 1 sudah terisi oleh tim 1 itu sendiri!).</p>
  </details>
  <details>
  <summary><h3>E. Menghitung peluang dengan dua metode untuk verifikasi silang</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan penyelesaian satu soal peluang memakai pendekatan pencacahan dan pendekatan langsung/komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil pencacahan rumit dengan cara alternatif yang jauh lebih ringkas [S1].</p>
  <h4>Poin bahasan</h4><p>Bandingkan $|A|/|\Omega|$ vs $1 - |A^c|/|\Omega|$; bandingkan pencacahan global vs penelusuran objek target satu per satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi silang probabilistik memastikan dua metode konseptual berbeda menghasilkan pecahan sederhana yang persis identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika metode 1 memberi $p_1$ dan metode 2 memberi $p_2$, wajib pastikan $p_1 = p_2$ sebelum menyimpulkan jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 6 bola (2 merah, 4 biru) diambil 2 tanpa pengembalian, peluang berbeda warna: metode 1 (kombinasi) $= \frac{\binom{2}{1}\binom{4}{1}}{\binom{6}{2}} = \frac{8}{15}$; metode 2 (komplemen) $= 1 - \frac{\binom{2}{2}+\binom{4}{2}}{15} = 1 - \frac{7}{15} = \frac{8}{15}$. Latihan: verifikasi peluang '2 kartu berurutan memiliki warna sama' dengan dua cara.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pembuktian identitas kombinatorial umum.</p>
  <h4>Keterkaitan</h4><p>Menutup inti komputasi Bab 1 sampai Bab 10 sebelum perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada jawaban pecahan besar tanpa memverifikasi atau menyederhanakannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Membandingkan permutasi dan kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis kapan urutan membedakan keluaran dan kapan tidak, lengkap dengan uji balik serta matriks keputusan pencacahan.</p>
  <details>
  <summary><h3>A. Uji penentu urutan pada kalimat soal</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan frasa bahasa sehari-hari seperti susunan, panitia, jabatan, dan kelompok ke dalam model urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji secara tegas apakah pertukaran dua elemen menghasilkan hasil berbeda dalam konteks soal [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kata kunci penanda urutan (jabatan berbeda, kode, antrean, peringkat) versus penanda tanpa urutan (tim homogen, himpunan, sampel serentak); uji tukar posisi (swap test).</p>
  <h4>Definisi &amp; notasi</h4><p>Swap test adalah pemeriksaan mental dengan menukar dua objek terpilih $(a, b) \to (b, a)$: jika maknanya berubah maka gunakan permutasi; jika maknanya tetap sama maka gunakan kombinasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan langsung: $P(n, k) = k! \binom{n}{k}$, sehingga rasio perhitungan berlebih akibat mengabaikan urutan adalah tepat $k!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih 3 dari 10 siswa: (1) sebagai ketua, sekretaris, bendahara memberi $P(10,3) = 720$ susunan; (2) sebagai anggota tim kebersihan homogen memberi $\binom{10}{3} = 120$ tim. Latihan: uji 4 kasus (nomor kursi, grup musik, PIN ATM, tangan poker 5 kartu) memakai swap test.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan dengan pengulangan yang sudah diulas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjembatani definisi permutasi dan kombinasi (Bab 2 sampai Bab 5) menuju panduan anti-keliru Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan kata 'memilih' sebagai jaminan kombinasi padahal jabatan berbeda tersembunyi di kalimat berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Efek simetri label pada peluang klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel diagnostik untuk memastikan konsistensi model berurutan vs tak berurutan saat membandingkan peluang dari Bab 9B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesetaraan peluang klasik antara ruang sampel berurutan dan tak berurutan pada pengambilan tanpa pengembalian [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pembatalan faktor $k!$ antara pembilang dan penyebut; kasus ketika pembilang tidak boleh dicampur dengan penyebut berbeda model; jebakan simetri rusak pada pengambilan dengan pengembalian.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi model berarti ruang sampel $\Omega$ dan peristiwa $A$ sama-sama dinyatakan sebagai tupel berurutan atau sama-sama sebagai himpunan tak berurutan, dengan syarat seluruh elemen $\Omega$ berpeluang sama [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap himpunan bagian berukuran $k$ memiliki tepat $k!$ permutasi berpeluang sama, maka $\frac{|A_{\text{urut}}|}{|\Omega_{\text{urut}}|} = \frac{k! |A_{\text{tak urut}}|}{k! |\Omega_{\text{tak urut}}|} = \frac{|A_{\text{tak urut}}|}{|\Omega_{\text{tak urut}}|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengambil 2 kartu dari 52 kartu dan keduanya As: berurutan $\frac{4 \cdot 3}{52 \cdot 51} = \frac{12}{2652} = \frac{1}{221}$; tak berurutan $\frac{\binom{4}{2}}{\binom{52}{2}} = \frac{6}{1326} = \frac{1}{221}$. Latihan: buktikan peluang memperoleh 1 As dan 1 Raja sama pada kedua model.</p>
  <h4>Batas Cakupan</h4><p>Pada pengambilan dengan pengembalian, multiplisitas urutan berbeda-beda sehingga tidak semua himpunan multi memiliki bobot sama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep ukuran ruang sampel dari Bab 9B dengan tabel diagnostik perbandingan dan pemeriksaan dua metode di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai pembilang kombinasi tetapi penyebut permutasi sehingga peluang mengecil sebesar faktor $1/k!$.</p>
  </details>
  <details>
  <summary><h3>C. Masalah campuran: memilih lalu menyusun</h3></summary>
  <p><strong>Catatan:</strong> Memecah persoalan dua tahap di mana kombinasi dan permutasi bekerja berurutan secara saling melengkapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan masalah 'pilih dahulu, susun kemudian' menggunakan hasil kali kombinasi dan faktorial atau permutasi bertingkat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi tahap seleksi (tanpa urutan) dan tahap penempatan (berurutan); pembuktian identitas $P(n, k) = \binom{n}{k} k!$; perluasan pada kursi berlabel dengan beberapa kelompok.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi pilih-susun (choose-then-arrange) adalah pemecahan prosedur penempatan parsial menjadi pemilihan himpunan objek berukuran $k$ lalu permutasi internal himpunan tersebut [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memilih $r$ pria dari $m$, $s$ wanita dari $w$, lalu mendudukkan semua $r+s$ orang dalam satu baris: $N = \binom{m}{r}\binom{w}{s}(r+s)!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 6 pria dan 5 wanita dipilih 2 pria dan 2 wanita lalu didudukkan berjajar: $\binom{6}{2}\binom{5}{2} \cdot 4! = 15 \cdot 10 \cdot 24 = 3600$ susunan. Latihan: hitung banyak susunan bila 2 wanita terpilih harus duduk berdampingan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas susunan melingkar dengan kelompok majemuk; kasus melingkar dasar berada di Bab 2D.</p>
  <h4>Keterkaitan</h4><p>Memadukan aturan perkalian Bab 1 dengan permutasi dan kombinasi Bab 2 sampai Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $\binom{6}{2}\binom{5}{2}$ dengan $2!2!$ saja dan lupa mengacak posisi gabungan pria serta wanita.</p>
  </details>
  <details>
  <summary><h3>D. Kapan kombinasi tidak dapat diganti permutasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan diagnostik untuk mengenali jebakan ketidaksetaraan bobot ketika pembaca tergoda memakai kombinasi pada pengambilan dengan pengembalian (merujuk Bab 9C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kegagalan model tak berurutan naif saat ruang sampel tidak equiprobable [S1].</p>
  <h4>Poin bahasan</h4><p>Perbandingan lemparan 2 dadu: $\{1, 2\}$ terjadi 2 kali sedangkan $\{1, 1\}$ terjadi 1 kali; perbandingan distribusi Bose-Einstein vs Maxwell-Boltzmann; aturan aman memakai tupel berurutan untuk peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksetaraan bobot terjadi ketika himpunan multi berjumlah $k$ tidak memiliki jumlah permutasi yang sama (tergantung pola kembarnya), sehingga rasio pencacahan tak berurutan tidak sama dengan peluang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 2 dadu adil: $P(\{1,2\}) = \frac{2}{36} = \frac{1}{18}$, sedangkan $P(\{1,1\}) = \frac{1}{36}$, bukan $\frac{1}{21}$ dari $\binom{6+2-1}{2} = 21$ pasangan tak berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung peluang jumlah mata 2 dadu sama dengan 3: melalui pasangan berurutan $\{(1,2),(2,1)\}$ diperoleh $\frac{2}{36} = \frac{1}{18}$; jika salah memakai 21 pasangan tak berurutan diperoleh $\frac{1}{21}$. Latihan: hitung selisih galat untuk jumlah mata 7.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau dadu dan pengambilan dengan pengembalian terbatas; distribusi multinomial dibahas di Buku berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan diagnostik sebelum menyusun Tabel jenis pencacahan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua 21 pasangan tak berurutan pada dua dadu memiliki peluang sama besar $1/21$.</p>
  </details>
  <details>
  <summary><h3>E. Matriks empat sel pemilihan dengan dan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hubungan keempat rumus dasar pencacahan ke dalam satu peta komparatif 2x2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rumus tepat dari matriks 2x2 berdasarkan dua sumbu biner: urutan diperhatikan dan pengembalian diizinkan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Sumbu urutan (Ya/Tidak); sumbu pengembalian (Ya/Tidak); penurunan keempat rumus $n^k$, $P(n,k)$, $\binom{n}{k}$, dan $\binom{n+k-1}{k}$; uji batas $k=1$ dan $n=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pencacahan 2x2 (sampling table) memetakan jumlah cara mengambil $k$ sampel dari populasi $n$ objek berbeda menurut apakah urutan bermakna dan apakah objek boleh berulang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>(Urut, Kembali): $n^k$; (Urut, Tanpa): $\frac{n!}{(n-k)!}$; (Tak urut, Tanpa): $\binom{n}{k}$; (Tak urut, Kembali): $\binom{n+k-1}{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=4, k=2$: (Urut, Kembali) $= 16$; (Urut, Tanpa) $= 12$; (Tak urut, Tanpa) $= 6$; (Tak urut, Kembali) $= 10$. Untuk $n=4, k=2$, berlaku ketimpangan ketat $6 < 10 < 12 < 16$. Latihan: isi matriks yang sama untuk $n=5, k=3$ dan cek apakah urutannya selalu sama.</p>
  <h4>Batas Cakupan</h4><p>Kasus objek tidak identik dengan pengelompokan kuota atau batasan batas atas diserahkan ke studi kasus lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka rujukan cepat untuk Bab 17 (Tabel jenis pencacahan) dan Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara $\binom{n+k-1}{k}$ dan $\binom{n+k-1}{n-1}$ saat $k$ dan $n$ disubstitusi terbalik; keduanya sama hanya bila menggunakan indeks $k$ atau $n-1$ secara benar.</p>
  </details>
  <details>
  <summary><h3>F. Latihan diagnosis kasus ambigu dalam soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca memecah kalimat soal cerita yang kurang tegas menjadi dua penafsiran eksplisit lalu memilih model yang didukung konteks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan asumsi eksplisit saat kalimat soal tidak menyebutkan pengembalian atau urutan secara tegas [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi frasa ambigu seperti 'ambil 2 buah' atau 'bentuk pasangan'; penulisan asumsi serentak vs berurutan; verifikasi konsistensi hasil pada kedua penafsiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambiguitas pemodelan muncul ketika deskripsi verbal tidak menetapkan secara unik apakah pengambilan dilakukan berurutan atau serentak, atau apakah objek dianggap berbeda atau identik [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk peluang pengambilan tanpa pengembalian dari $n$ objek: $P_{\text{urut}} = P_{\text{tak urut}}$ asalkan pembilang dan penyebut memakai model yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kalimat 'pilih 2 siswa dari 6 siswa untuk tugas piket': karena kedua posisi setara, gunakan $\binom{6}{2} = 15$; jika ditambah keterangan 'satu penyapu dan satu pengepel', gunakan $P(6,2) = 30$. Latihan: tulis dua penafsiran berbeda untuk 'ambil 3 nomor undian dari 10 nomor'.</p>
  <h4>Batas Cakupan</h4><p>Soal yang membutuhkan pengondisian bersyarat dinamis antar-penarikan dibahas di rumpun peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan penegasan protokol pembacaan soal sebelum daftar kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih rumus kombinasi atau permutasi secara acak tanpa menyatakan asumsi model di awal penyelesaian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum pencacahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pola kekeliruan klasik yang paling sering menyebabkan perhitungan berlebih (overcounting), perhitungan kurang (undercounting), serta bias pemodelan.</p>
  <details>
  <summary><h3>A. Overcounting akibat pembagian kelompok tanpa label</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis lupa membagi dengan $m!$ ketika membagi objek ke dalam $m$ tim berukuran sama yang tidak bernama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki overcounting ketika himpunan dibagi menjadi beberapa bagian berukuran sama tanpa label [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan 'Tim A dan Tim B' dengan 'dua tim'; pembagian dengan faktorial jumlah kelompok berukuran sama; verifikasi dengan kasus kecil $n=4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Overcounting kelompok terjadi saat prosedur bertahap menciptakan urutan buatan antar-kelompok yang identik sehingga setiap partisi terhitung $m!$ kali [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Membagi $2k$ objek menjadi 2 kelompok tak berlabel berukuran $k$: $\frac{1}{2!}\binom{2k}{k} = \frac{(2k)!}{2(k!)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 4 pemain $\{A,B,C,D\}$ ke 2 pasangan tanding tak berlabel: $\binom{4}{2}=6$ menghitung $\{A,B\}|\{C,D\}$ dan $\{C,D\}|\{A,B\}$ sebagai dua cara berbeda; nilai benar adalah $\frac{6}{2!} = 3$. Latihan: bagi 6 siswa menjadi 3 pasang belajar tak berlabel dan verifikasi hasilnya 15.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bilangan Stirling jenis kedua untuk ukuran kelompok sebarang.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber kesalahan paling sering pada soal pembagian tim di Bab 7C dan Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $2!$ juga ketika kedua kelompok sudah diberi label berbeda seperti 'Regu Utara' dan 'Regu Selatan'.</p>
  </details>
  <details>
  <summary><h3>B. Overcounting dalam kasus 'paling sedikit satu'</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pola 'pilih 1 wajib dulu, lalu pilih sisanya bebas' hampir selalu menghitung hasil dengan lebih dari satu elemen wajib berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan terjadinya overcounting pada metode 'pilih satu wajib terlebih dahulu' dan memperbaikinya lewat pemecahan kasus saling lepas atau komplemen [S1].</p>
  <h4>Poin bahasan</h4><p>Contoh klasik tangan poker 'minimal 1 As'; pembuktian dengan elemen ganda; perbandingan dengan metode kasus tepat dan metode komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penjangkaran (anchoring overcount) terjadi saat satu slot dipilih dari himpunan khusus $S$ lalu sisa slot dipilih dari himpunan total, sehingga hasil yang memuat $r$ anggota $S$ terhitung sebanyak $r$ kali [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode salah untuk minimal 1 As dalam 5 kartu: $4 \binom{51}{4} = 999600$. Metode benar (komplemen): $\binom{52}{5} - \binom{48}{5} = 2598960 - 1712304 = 886656$.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih $999600 - 886656 = 112944$ berasal dari tangan 2 As (terhitung 2 kali), 3 As (3 kali), dan 4 As (4 kali): $\binom{4}{2}\binom{48}{3} + 2\binom{4}{3}\binom{48}{2} + 3\binom{4}{4}\binom{48}{1} = 103776 + 9024 + 144 = 112944$. Latihan: ulangi diagnosis untuk panitia 4 orang dari 5 guru dan 6 siswa dengan minimal 1 guru.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian umum gabungan banyak peristiwa memakai prinsip inklusi-eksklusi dibahas di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung mengapa Buku 03 tentang inklusi-eksklusi dan komplemen diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode 'pilih satu dulu' selalu aman karena sekilas tampak mengikuti aturan perkalian.</p>
  </details>
  <details>
  <summary><h3>C. Undercounting karena mengabaikan permutasi antarkelompok</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan menghitung blok terikat atau distribusi objek tanpa memperhitungkan perpindahan posisi antarblok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan konfigurasi sah yang hilang akibat pembatasan posisi buatan yang tidak diminta soal [S2].</p>
  <h4>Poin bahasan</h4><p>Lupa mengalikan permutasi internal dalam blok; melupakan kasus batas $0$ pada solusi bilangan bulat nonnegatif; mengabaikan posisi selipan yang valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Undercounting terjadi saat aturan pencacahan yang digunakan gagal meliputi seluruh ruang keluaran yang memenuhi syarat soal, sehingga hasil cacah lebih kecil dari ukuran sejati $|A|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga objek berbeda dalam blok tetap $B$ bersama $m$ objek lain memiliki $(m+1)! \times 3!$ susunan, bukan sekadar $(m+1)!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun kata D, A, T, A dengan huruf A berdampingan: jika memperlakukan {AA} sebagai 1 unit tanpa membedakan posisi, hanya ada $3! = 6$ kata; karena kedua A identik, permutasi internal adalah $\frac{2!}{2!}=1$, sehingga 6 benar. Namun untuk kata B, U, K, U dengan B dan K berdampingan, harus dikali $2!$ menjadi $\frac{3!}{2!} \cdot 2! = 6$, bukan 3. Latihan: cari berapa susunan hilang jika lupa mengalikan $2!$ pada soal 4 pria dan 2 wanita duduk berjajar dengan wanita berdampingan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan graf atau metode fungsi pembangkit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis overcounting pada Subbab A dan B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kasus huruf identik dan huruf berbeda saat menggunakan trik 'ikat menjadi satu paket'.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan asumsi pengembalian dan kebergantungan tahap</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kekeliruan menggunakan $n^k$ pada soal tanpa pengembalian atau sebaliknya saat sampel ditarik berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan konsekuensi numerik kesalahan pengembalian pada peluang kejadian berulang [S1].</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\frac{P(n,k)}{n^k}$ sebagai faktor koreksi; aproksimasi saat $n \gg k$; dampak ekstrem saat $k$ mendekati $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengambilan tanpa pengembalian mengurangi ukuran populasi tersisa menjadi $n-i$ pada langkah ke-$(i+1)$, sementara pengambilan dengan pengembalian mempertahankan ukuran tetap $n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio ukuran ruang berurutan tanpa vs dengan pengembalian: $R = \frac{P(n,k)}{n^k} = \prod_{i=0}^{k-1}\left(1 - \frac{i}{n}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kode 4 angka berbeda dari 10 digit: $P(10,4) = 5040$ vs $10^4 = 10000$, sehingga peluang semua digit berbeda secara acak adalah $0{,}504$ (bukan mendekati 1). Latihan: hitung rasio $R$ untuk $n=52, k=5$ dan tafsirkan.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi eksponensial untuk $R$ seperti pada masalah ulang tahun cukup diulas singkat di sini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kepekaan penaksiran yang dikembangkan lebih lanjut pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $n^k$ pada undian nomor yang tidak dapat keluar dua kali berturut-turut.</p>
  </details>
  <details>
  <summary><h3>E. Salah menafsirkan nol faktorial dan batas domain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti kombinatorik $0! = 1$, $\binom{n}{0}=1$, dan aturan $\binom{n}{k}=0$ untuk $k > n$ agar formula tidak gagal di titik tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menangani kasus tepi $k=0$, $k=n$, dan $k>n$ tanpa kesalahan aritmetika maupun pembagian nol [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Interpretasi 'tepat satu cara memilih tidak ada objek'; pembuktian rekursi $n! = n(n-1)!$ di $n=1$; konvensi $\binom{n}{k}=0$ bila $k<0$ atau $k>n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara kombinatorik, $0! = 1$ adalah banyak permutasi himpunan kosong $\emptyset$ (fungsi bijektif tunggal dari $\emptyset$ ke $\emptyset$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$0! = 1$, $\binom{n}{0} = \binom{n}{n} = 1$, dan $\binom{n}{k} = 0$ untuk $k > n$ atau $k < 0$ ($n \in \mathbb{Z}_{\ge 0}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam menghitung peluang memperoleh 0 kartu merah dari 3 kartu terambil dari 5 kartu (2 merah, 3 hitam): $\frac{\binom{2}{0}\binom{3}{3}}{\binom{5}{3}} = \frac{1 \cdot 1}{10} = 0{,}10$. Latihan: jelaskan mengapa menganggap $0! = 0$ membuat rumus $\binom{n}{n}$ tak terdefinisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi Gamma $\Gamma(z)$ sebagai perluasan kontinu faktorial.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebagai landasan validasi sebelum memasuki rangkaian latihan Bab 13 sampai Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $\binom{5}{5} = 0$ atau mengira tidak ada cara memilih 0 barang sehingga mengalikan seluruh suku peluang dengan 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank latihan permutasi bertingkat dari susunan linear sederhana, batasan berdampingan, unsur kembar, hingga susunan melingkar dan peluang berbasis permutasi.</p>
  <details>
  <summary><h3>A. Latihan susunan linear dengan dan tanpa pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran pengisian slot dan penggunaan $n^k$ serta $P(n,k)$ pada kode, nomor, dan antrean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal susunan linear dasar dan memeriksa hasil dengan batasan digit pertama [S1].</p>
  <h4>Poin bahasan</h4><p>Kode alfanumerik dengan syarat karakter awal; bilangan genap/ganjil tanpa digit berulang; pembatasan nilai minimum bilangan 3 digit.</p>
  <h4>Definisi &amp; notasi</h4><p>Susunan linear terbatas mengharuskan slot yang memiliki syarat terketat diisi terlebih dahulu agar jumlah pilihan slot berikutnya tetap konstan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bilangan 4 digit berbeda dari $\{0,1,2,3,4,5,6\}$ yang habis dibagi 5: kasus satuan $=0$ memberi $6 \cdot 5 \cdot 4 = 120$, kasus satuan $=5$ (ribuan $\ne 0$) memberi $5 \cdot 5 \cdot 4 = 100$, total $220$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari digit $\{0,1,2,3,4,5,6\}$ dibentuk bilangan 4 digit berbeda. Jika disyaratkan kelipatan 5, terdapat $220$ bilangan; jika disyaratkan ganjil dan lebih besar dari 4000, pisahkan digit ribuan genap $\{4,6\}$ ($2 \cdot 3 \cdot 5 \cdot 4 = 120$) dan ribuan ganjil $\{5\}$ ($1 \cdot 2 \cdot 5 \cdot 4 = 40$), total $160$. Latihan: hitung banyak bilangan 4 digit berbeda yang kurang dari 3000.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan pembagian angka kompleks seperti habis dibagi 7 atau 11.</p>
  <h4>Keterkaitan</h4><p>Melatih penerapan langsung Bab 1, Bab 2, dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengisi digit ratusan lebih dulu pada soal 'bilangan genap dengan digit 0 diperbolehkan' sehingga pilihan satuan bergantung secara tidak seragam.</p>
  </details>
  <details>
  <summary><h3>B. Latihan objek harus berdampingan dan dilarang berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Mengasah metode blok (pengikatan) dan metode selipan (gap method) pada persoalan barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode blok untuk syarat berdampingan serta metode selipan untuk syarat terpisah [S2].</p>
  <h4>Poin bahasan</h4><p>Pengikatan $r$ objek menjadi 1 paket; pengacakan internal $r!$; penghitungan celah $m+1$ di antara $m$ objek netral; pembedaan 'tidak semua bersama' vs 'tidak ada dua yang berdampingan'.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode selipan (gap method) menempatkan $m$ objek tanpa syarat terlebih dahulu lalu memilih $r$ celah berbeda dari $m+1$ celah tersedia bagi objek terlarang berdampingan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada dua dari $r$ objek khusus yang berdampingan di antara $m$ objek netral ($r \le m+1$): $m! \cdot P(m+1, r)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun 5 buku Matematika berbeda dan 3 buku Statistika berbeda sehingga tidak ada dua buku Statistika bersebelahan: susun Matematika $5! = 120$, terdapat 6 celah, tempatkan Statistika $P(6,3) = 120$, total $120 \cdot 120 = 14400$. Latihan: hitung kasus ketika 'tidak semua 3 buku Statistika berdampingan' dan bandingkan nilainya.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk objek berbeda; versi objek identik berada pada soal lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam teknik susunan linear dari Bab 2 dan Bab 3 serta mencegah undercounting Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan komplemen $7! - 5!3!$ untuk soal 'tidak ada dua buku Kimia bersebelahan', padahal itu hanya membuang kasus ketiganya rapat.</p>
  </details>
  <details>
  <summary><h3>C. Latihan permutasi huruf berulang dan anagram</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan koefisien multinomial pada kata dengan beberapa huruf identik dan batasan posisi awal/akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak anagram dari kata majemuk dengan syarat posisi huruf tertentu [S1].</p>
  <h4>Poin bahasan</h4><p>Faktorisasi frekuensi huruf; anagram yang dimulai dan diakhiri vokal/konsonan; anagram dengan huruf kembar tidak bersebelahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Permutasi dengan unsur sama (multinomial) menghitung banyak penyusunan $n$ objek yang terbagi atas $k$ jenis identik berfrekuensi $n_1, ..., n_k$ dengan $\sum n_i = n$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = \frac{n!}{n_1! n_2! ... n_k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kata PROBABILITAS (12 huruf: P=1, R=1, O=1, B=2, A=2, I=2, L=1, T=1, S=1): total anagram $= \frac{12!}{2!2!2!} = \frac{479001600}{8} = 59875200$. Latihan: hitung peluang anagram acak kata PROBABILITAS dimulai dan diakhiri huruf B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas urutan leksikografis penuh kata lebih dari 10 huruf.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan rumus permutasi objek kembar dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung huruf yang muncul 1 kali secara keliru atau membagi dengan jumlah jenis huruf, bukan faktorial frekuensinya.</p>
  </details>
  <details>
  <summary><h3>D. Latihan permutasi melingkar dan gelang simetris</h3></summary>
  <p><strong>Catatan:</strong> Membedakan susunan meja bundar yang hanya simetris terhadap rotasi dengan gelang yang juga simetris terhadap pencerminan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung susunan melingkar dengan syarat bersebelahan/berhadapan serta membedakan kasus refleksi [S2].</p>
  <h4>Poin bahasan</h4><p>Rotasi meja bundar $(n-1)!$; manik-manik gelang $\frac{(n-1)!}{2}$ untuk $n \ge 3$; posisi tetap seperti tuan rumah atau pasangan berdampingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Susunan melingkar menganggap dua konfigurasi sama bila satu dapat diperoleh dari rotasi siklik konfigurasi lain; pada gelang (necklace/bracelet) pencerminan dua dimensi juga dianggap sama [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Meja bundar $n$ orang: $(n-1)!$. Gelang $n$ manik berbeda ($n \ge 3$): $\frac{(n-1)!}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>6 orang duduk mengelilingi meja bundar dengan 2 orang tertentu wajib duduk bersebelahan: ikat keduanya menjadi 1 unit sehingga ada 5 unit melingkar $(5-1)! = 24$, dikali $2!$ tukar posisi internal $= 48$. Latihan: hitung peluang 2 orang tersebut tidak duduk bersebelahan jika kursi diacak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas Teorema Polya atau lema Burnside untuk manik berwarna identik.</p>
  <h4>Keterkaitan</h4><p>Melatih penerapan simetri rotasi dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Membagi $(n-1)!$ dengan $2$ pada soal meja makan padahal siapa duduk di sebelah kanan/kiri seseorang dianggap berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan peluang berbasis permutasi</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan hasil cacah permutasi ke dalam perhitungan peluang klasik untuk kode, antrean, dan peringkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah masalah permutasi menjadi rasio peluang lengkap dengan penyederhanaan pecahan dan interpretasi [S1].</p>
  <h4>Poin bahasan</h4><p>Peluang posisi tetap; peluang dua individu menempati kursi tertentu; peluang huruf membentuk pola tertentu saat diacak.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang berbasis permutasi adalah $P(A) = \frac{|A_{\text{urut}}|}{|\Omega_{\text{urut}}|}$ ketika seluruh susunan dalam $\Omega_{\text{urut}}$ memiliki peluang yang sama [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika 2 orang tertentu duduk di ujung barisan $n$ orang: $P = \frac{2!(n-2)!}{n!} = \frac{2}{n(n-1)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada barisan acak 5 mahasiswa $\{A,B,C,D,E\}$, peluang A di depan B (tidak harus tepat di samping): tepat separuh susunan, $\frac{5!/2}{5!} = \frac{1}{2}$. Latihan: hitung peluang urutan alfabetik A sebelum B sebelum C dalam barisan 6 orang.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk permutasi acak seragam; permutasi berbobot tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan rangkaian latihan permutasi dan menyiapkan latihan kombinasi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang 'A berada di depan B' sama dengan 'A tepat di depan B' sehingga menjawab $1/5$ alih-alih $1/2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur kombinasi mulai dari panitia, soal geometri titik dan garis, pembagian tim, hingga peluang kartu serta pengambilan bola.</p>
  <details>
  <summary><h3>A. Latihan pembentukan panitia bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan panitia dengan syarat jumlah minimum, maksimum, dan larangan dua individu masuk bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah syarat panitia majemuk menjadi kasus saling lepas atau komplemen tanpa overlap [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Syarat 'minimal $r$ dari kelompok A'; syarat dua orang menolak satu tim; syarat tepat 1 ketua dari kelompok tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Panitia bersyarat adalah himpunan bagian berukuran $k$ yang memenuhi predikat pembatasan anggota (kuota kelompok atau larangan pasangan) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Larangan $\{x, y\}$ bersama dalam tim $k$ dari $n$: $\binom{n}{k} - \binom{n-2}{k-2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 8 orang dipilih 4 orang, namun A dan B tidak mau satu tim: $\binom{8}{4} - \binom{6}{2} = 70 - 15 = 55$. Latihan: verifikasi jawaban 55 melalui penjumlahan 3 kasus saling lepas (hanya A, hanya B, tidak keduanya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman integer untuk kendala panitia skala besar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan materi Bab 5 dan Bab 8 serta menghindari jebakan anchoring overcount Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi $\binom{8}{4}$ dengan $2 \binom{6}{2}$ untuk kasus A dan B tidak mau bersama, padahal pasangan $\{A,B\}$ hanya punya 1 kombinasi pengisian.</p>
  </details>
  <details>
  <summary><h3>B. Latihan kombinasi pada objek geometri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak garis, segitiga, dan diagonal yang terbentuk dari sekumpulan titik dengan sebagian titik segaris (kolinear).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi hasil kombinasi geometri akibat adanya titik-titik kolinear [S2].</p>
  <h4>Poin bahasan</h4><p>Jumlah garis dari $n$ titik (dengan $m$ kolinear); jumlah segitiga valid; jumlah diagonal segi-$n$ cembung.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolinearitas menyatakan bahwa $m \ge 3$ titik terletak pada satu garis lurus sehingga tidak membentuk segitiga dan hanya menghasilkan 1 garis lurus bersama [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Garis berbeda: $\binom{n}{2} - \binom{m}{2} + 1$. Segitiga valid: $\binom{n}{3} - \binom{m}{3}$. Diagonal segi-$n$: $\binom{n}{2} - n = \frac{n(n-3)}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 titik dengan 4 titik segaris: banyak garis $= \binom{10}{2} - \binom{4}{2} + 1 = 45 - 6 + 1 = 40$; banyak segitiga $= \binom{10}{3} - \binom{4}{3} = 120 - 4 = 116$. Latihan: hitung banyak segiempat yang dapat dibentuk bila ada 3 titik segaris dari 8 titik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas garis sejajar pada bidang atau geometri projektif.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan penerapan visual kombinasi di luar konteks seleksi manusia.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan $+1$ setelah mengurangkan $\binom{m}{2}$ ketika menghitung banyak garis lurus.</p>
  </details>
  <details>
  <summary><h3>C. Latihan distribusi objek identik (stars and bars)</h3></summary>
  <p><strong>Catatan:</strong> Mengasah penyelesaian persamaan Diophantine linear sederhana dengan batas bawah nol maupun positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan $x_1 + ... + x_r = n$ dengan batas bawah $x_i \ge a_i$ memakai substitusi geser [S1].</p>
  <h4>Poin bahasan</h4><p>Substitusi $y_i = x_i - a_i$; kasus pertidaksamaan $\le n$ dengan variabel kendur (slack variable); verifikasi dengan pencacahan manual untuk nilai kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel kendur $s \ge 0$ mengubah pertidaksamaan $x_1 + ... + x_r \le n$ menjadi persamaan $x_1 + ... + x_r + s = n$ agar rumus stars and bars langsung berlaku [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $x_i \ge a_i$, tetapkan $n' = n - \sum_{i=1}^r a_i \ge 0$; banyak solusi bulat adalah $\binom{n' + r - 1}{r - 1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak solusi bulat $x_1 + x_2 + x_3 = 12$ dengan $x_1 \ge 2, x_2 \ge 1, x_3 \ge 0$: $n' = 12 - 3 = 9$, sehingga $\binom{9+3-1}{3-1} = \binom{11}{2} = 55$. Latihan: hitung banyak solusi untuk $x_1 + x_2 + x_3 \le 6$ dengan $x_i \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Batas atas per variabel $x_i \le b_i$ membutuhkan inklusi-eksklusi dan dibahas pada Buku 03.</p>
  <h4>Keterkaitan</h4><p>Memperkuat teknik Bab 6 tentang kombinasi dengan pengulangan.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan rumus langsung sebelum menggeser batas bawah $a_i$ ke nol.</p>
  </details>
  <details>
  <summary><h3>D. Latihan peluang pengambilan bola dan produk cacat</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan rasio kombinasi (pola hipergeometrik dasar) untuk kontrol kualitas sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang mendapatkan tepat $k$ item cacat atau minimal $1$ item cacat dari batch terbatas [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pemisahan subpopulasi target dan non-target; pemeriksaan jumlah atas $\sum$ dan bawah $\sum$ koefisien binomial; interpretasi risiko lolos inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sampel berukuran $n$ tanpa pengembalian dari lot berukuran $N$ dengan $M$ item cacat, peluang menemukan tepat $k$ item cacat dihitung lewat rasio kombinasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = \frac{\binom{M}{k}\binom{N-M}{n-k}}{\binom{N}{n}}$ untuk $\max(0, n-(N-M)) \le k \le \min(n, M)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak berisi 12 komponen (3 rusak, 9 baik), diambil 4 tanpa pengembalian. Peluang tepat 1 rusak: $\frac{\binom{3}{1}\binom{9}{3}}{\binom{12}{4}} = \frac{3 \cdot 84}{495} = \frac{252}{495} = \frac{28}{55} \approx 0{,}509$. Latihan: hitung peluang lot lolos jika syarat lolos adalah maksimal 1 rusak.</p>
  <h4>Batas Cakupan</h4><p>Sifat mean, varians, dan nama distribusi hipergeometrik formal dibahas pada rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan langsung menuju kajian kasus pengambilan bola di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\binom{3}{1}\binom{11}{3}$ alih-alih $\binom{3}{1}\binom{9}{3}$, sehingga komponen rusak lain ikut terhitung ganda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan kombinasi pada kartu remi standar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang pola tangan poker 5 kartu berbasis struktur peringkat ganda (*full house*, *two pair*, *straight*) sebagai pelengkap kasus *flush* pada Bab 10C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang pola tangan poker 5 kartu tanpa overcounting pada peringkat kembar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Struktur kartu 52 = 4 jenis x 13 nilai; pemilihan peringkat dengan frekuensi berbeda vs sama (*full house*, *two pair*, *straight*); verifikasi terhadap ruang sampel $\binom{52}{5} = 2598960$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola *full house* terdiri atas tiga kartu bernilai sama dan dua kartu lain bernilai sama berbeda jenis dari kelompok pertama; *two pair* terdiri atas dua pasang bernilai berbeda dan satu kartu tunggal [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Full house: $13 \binom{4}{3} \cdot 12 \binom{4}{2} = 3744$. Two pair: $\binom{13}{2}\binom{4}{2}^2 \cdot 11 \binom{4}{1} = 123552$.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang *full house* $= \frac{3744}{2598960} \approx 0{,}001441$. Peluang *two pair* $= \frac{123552}{2598960} \approx 0{,}047539$. Latihan: hitung banyak tangan *three of a kind* (bukan *full house* dan bukan *four of a kind*) dan verifikasi peluangnya sekitar $0{,}0211$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas strategi taruhan atau nilai ekspektasi permainan poker.</p>
  <h4>Keterkaitan</h4><p>Melengkapi contoh kartu pada Bab 10C (*flush* dan *four of a kind*) sebelum memasuki soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung *two pair* sebagai $13 \binom{4}{2} \cdot 12 \binom{4}{2} \cdot 44$ yang menghitung ganda urutan kedua pasang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita pembagian hadiah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kombinatorika ke dalam skenario kontekstual pembagian hadiah, beasiswa, bingkisan, serta alokasi sumber daya dengan beragam jenis keterbedaan.</p>
  <details>
  <summary><h3>A. Hadiah berbeda untuk penerima berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan distribusi barang unik (seperti buku, laptop, voucer bernilai berbeda) tanpa dan dengan syarat satu orang maksimal satu hadiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan model fungsi umum $r^n$ dan fungsi injektif $P(r, n)$ pada konteks pembagian hadiah [S1].</p>
  <h4>Poin bahasan</h4><p>Penerima boleh menerima lebih dari satu hadiah vs dibatasi tepat satu hadiah; arah pemetaan dari hadiah ke penerima (bukan terbalik).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $r$ hadiah berbeda dibagikan kepada $n$ penerima berbeda tanpa batas (mengikuti konvensi Bab 7A: $r$ objek ke $n$ wadah), setiap hadiah bebas memilih 1 dari $n$ penerima secara independen [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bebas batas: $n^r$. Maksimal 1 hadiah per penerima ($r \le n$): $P(n, r) = \frac{n!}{(n-r)!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>3 hadiah berbeda (emas, perak, perunggu) dibagikan kepada 5 pemenang: jika satu orang boleh memborong semua, $5^3 = 125$ cara; jika tiap orang maksimal 1 hadiah, $P(5,3) = 60$ cara. Latihan: hitung peluang tepat 1 orang mendapat ketiga hadiah pada skenario bebas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembagian adil berbasis utilitas atau teori permainan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung aturan perkalian Bab 1 serta permutasi Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis $r^n$ ($3^5$) alih-alih $n^r$ ($5^3$) karena tertukar antara domain (hadiah) dan kodomain (penerima).</p>
  </details>
  <details>
  <summary><h3>B. Hadiah identik untuk penerima berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan distribusi kupon, tiket, atau koin bernilai sama kepada sejumlah pemenang dengan syarat batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan syarat minimal hadiah per pemenang menjadi masalah stars and bars [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi barang identik dan penerima bernama; pemenuhan kuota wajib di awal; perhitungan sisa hadiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Hadiah identik hanya dibedakan oleh jumlah yang diterima masing-masing penerima, bukan oleh identitas tiap keping hadiah [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Membagi $n$ hadiah identik ke $r$ penerima berbeda dengan masing-masing minimal $1$: $\binom{n-1}{r-1}$ (untuk $n \ge r$). Jika boleh $0$: $\binom{n+r-1}{r-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 10 voucer belanja identik kepada 4 staf dengan tiap staf minimal mendapat 1 voucer: $\binom{10-1}{4-1} = \binom{9}{3} = 84$ cara. Latihan: hitung banyak cara jika manajer wajib mendapat minimal 2 voucer sedangkan 3 staf lainnya minimal 1.</p>
  <h4>Batas Cakupan</h4><p>Hadiah identik ke wadah identik (partisi bilangan bulat $p(r)$) hanya diulas untuk nilai kecil di Bab 7D.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung latihan stars and bars Bab 14 dalam konteks bisnis dan organisasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $r^n = 4^{10}$ untuk voucer identik sehingga dua distribusi berjumlah sama dianggap berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Pembagian hadiah dalam paket berukuran sama</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembagian $n$ hadiah berbeda ke dalam $m$ kotak paket berukuran sama (baik kotak berlabel penerima maupun kotak tak bernama).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi objek berbeda menggunakan koefisien multinomial dan koreksi $m!$ ketika kotak tidak berlabel [S2].</p>
  <h4>Poin bahasan</h4><p>Kotak berlabel pemenang vs kotak bungkus acak; koreksi simetri untuk kelompok berukuran sama; campuran kelompok berukuran beda dan sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien multinomial $\binom{n}{n_1, n_2, ..., n_m}$ membagi $n$ objek berbeda ke dalam $m$ kelompok berlabel dengan ukuran tetap $n_1, ..., n_m$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terdapat $t$ kelompok berukuran sama dan kotak tidak berlabel, bagi hasil multinomial dengan $t!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 8 buku berbeda ke dalam 4 bingkisan (masing-masing 2 buku): bila bingkisan sudah diberi label Ani, Budi, Cici, Dedi maka $\frac{8!}{2!2!2!2!} = 2520$; bila bingkisan polos tanpa label maka $\frac{2520}{4!} = 105$. Latihan: hitung pembagian 9 hadiah berbeda ke 3 kotak berukuran 3 tanpa label ($\frac{9!}{(3!)^3 3!} = 280$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembagian acak dengan bobot tidak seragam.</p>
  <h4>Keterkaitan</h4><p>Mempertegas peringatan overcounting kelompok dari Bab 12 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $3!$ padahal ukuran kelompoknya $(3, 2, 2)$, bukan $(2, 2, 2)$; seharusnya hanya dibagi $2!$ untuk dua ukuran yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Undian hadiah dengan kupon bernomor dan peluang menang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang seorang peserta memperoleh tepat $k$ hadiah atau minimal $1$ hadiah pada sistem undian tanpa dan dengan pengembalian kupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan peluang menang peserta yang membeli banyak kupon pada dua aturan pengundian [S1].</p>
  <h4>Poin bahasan</h4><p>Pengundian tanpa pengembalian kupon (satu orang bisa menang banyak); pengundian sistem 'satu orang maksimal satu hadiah'; verifikasi dengan peluang komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada undian $m$ hadiah dari $N$ kupon dengan seseorang memegang $c$ kupon, peluang tidak menang sama sekali pada pengundian tanpa pengembalian adalah $\frac{\binom{N-c}{m}}{\binom{N}{m}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{menang} \ge 1) = 1 - \frac{\binom{N-c}{m}}{\binom{N}{m}}$ untuk pengundian tanpa pengembalian kupon.</p>
  <h4>Contoh &amp; latihan</h4><p>Ada 100 kupon, 3 hadiah berbeda diundi tanpa pengembalian, Budi membeli 10 kupon. Peluang Budi menang minimal 1 hadiah: $1 - \frac{\binom{90}{3}}{\binom{100}{3}} = 1 - \frac{117480}{161700} \approx 0{,}2735$. Latihan: bandingkan dengan aturan pengembalian kupon $1 - (0{,}9)^3 = 0{,}2710$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung ekspektasi keuntungan finansial (EV) dari pembelian kupon.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan soal cerita hadiah ke teknik komplemen Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang menang minimal 1 hadiah adalah $3 \times \frac{10}{100} = 0{,}30$ padahal ada irisan menang lebih dari satu hadiah.</p>
  </details>
  <details>
  <summary><h3>E. Peluang distribusi hadiah merata vs terkonsentrasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa langka kejadian semua hadiah jatuh ke satu pemenang atau tersebar rata satu per orang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan rasio peluang antara distribusi merata sempurna dan distribusi terkonsentrasi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perhitungan skenario distribusi $n=r$ (semua mendapat tepat 1); skenario semua ke satu orang; intuisi mengapa hasil 'acak' jarang terlihat rata sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi terkonsentrasi (monopoli) adalah keadaan ketika seluruh $n$ hadiah jatuh ke 1 penerima dari $r$ kandidat; distribusi merata sempurna saat $n=r$ berarti setiap penerima mendapat tepat 1 hadiah [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=r$ hadiah berbeda dibagikan acak seragam ke $r$ orang: $P(\text{merata}) = \frac{r!}{r^r}$, sedangkan $P(\text{monopoli}) = \frac{r}{r^r} = \frac{1}{r^{r-1}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = r = 4$: ruang sampel $4^4 = 256$. $P(\text{merata}) = \frac{24}{256} = 0{,}09375$; $P(\text{monopoli}) = \frac{4}{256} = 0{,}015625$. Latihan: hitung keduanya untuk $n = r = 5$ dan perhatikan penurunan drastis peluang merata.</p>
  <h4>Batas Cakupan</h4><p>Distribusi keterisian umum (*occupancy problem*) dan aproksimasi Poisson dibahas di rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan menjadi pembuka intuisi pertumbuhan besar pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembagian merata (masing-masing tepat 1) adalah hasil yang paling mungkin sehingga peluangnya di atas 50 persen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak susunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan penaksiran orde besar untuk faktorial, permutasi, dan koefisien binomial menggunakan batas sederhana, logaritma, serta aproksimasi Stirling.</p>
  <details>
  <summary><h3>A. Pertumbuhan eksponensial dan faktorial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju pertumbuhan $n^k$, $c^n$, dan $n!$ untuk mengantisipasi ledakan kombinatorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan laju pertumbuhan polinomial, eksponensial, dan faktorial serta menjelaskan implikasinya pada ruang sampel [S1].</p>
  <h4>Poin bahasan</h4><p>Perbandingan tabel $n = 5, 10, 20, 52$; mengapa enumerasi manual gagal di atas $n=10$; jumlah digit desimal $n!$ melalui $\lfloor \log_{10}(n!) \rfloor + 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ledakan kombinatorial adalah fenomena ketika ukuran ruang sampel tumbuh sangat cepat (seperti $n!$ atau $c^n$) melampaui kemampuan enumerasi langsung meskipun $n$ tampak kecil [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n$ cukup besar, $n^k \ll 2^n \ll n! \ll n^n$; jumlah digit desimal $N$ adalah $\lfloor \log_{10} N \rfloor + 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n = 10$: $10^2 = 100$, $2^{10} = 1024$, $10! = 3628800$ (7 digit). Pada setumpuk kartu $n = 52$: $52! \approx 8{,}07 \times 10^{67}$ (68 digit). Latihan: hitung perbandingan $15! / 2^{15}$ dan simpulkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas notasi asimtotik kompleksitas algoritma tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi numerik sebelum aproksimasi Stirling di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan $n$ dari 10 menjadi 20 hanya menggandakan $n!$, padahal $20!/10! > 6{,}7 \times 10^{11}$.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Stirling untuk menaksir faktorial</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus Stirling untuk menaksir nilai $n!$ dan rasio faktorial secara cepat tanpa perkalian panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran Stirling beserta galat relatifnya untuk nilai $n$ kecil hingga menengah [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Bentuk utama $n! \sim \sqrt{2\pi n}(n/e)^n$; versi logaritmik $\ln(n!) \approx n\ln n - n + \frac{1}{2}\ln(2\pi n)$; sifat galat relatif mengecil seiring $n$ membesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi Stirling menyatakan bahwa rasio $n!$ terhadap $\sqrt{2\pi n}(n/e)^n$ mendekati $1$ ketika $n \to \infty$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$n! \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n$. Lebih akurat lagi untuk batas bawah dan atas: $\sqrt{2\pi n}(n/e)^n e^{1/(12n+1)} < n! < \sqrt{2\pi n}(n/e)^n e^{1/(12n)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 5$: $5! = 120$. Taksiran Stirling: $\sqrt{10\pi}(5/2{,}71828)^5 \approx 5{,}605 \times 21{,}064 \approx 118{,}02$ (galat relatif sekitar $-1{,}65\%$). Latihan: hitung taksiran Stirling untuk $n = 10$ dan bandingkan dengan $10! = 3628800$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian analitik Stirling lewat integral Gaussian atau fungsi Gamma tidak dibahas di buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat penaksiran utama bagi koefisien binomial tengah pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat absolut Stirling menuju nol; yang menuju nol adalah galat relatif $\frac{|n! - S_n|}{n!}$.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir koefisien binomial dan rasio tengah</h3></summary>
  <p><strong>Catatan:</strong> Menaksir $\binom{2n}{n}$ dan batas atas-bawah $\left(\frac{n}{k}\right)^k \le \binom{n}{k} \le \left(\frac{en}{k}\right)^k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir besar $\binom{n}{k}$ secara cepat dengan batas bawah/atas eksponensial dan rumus Stirling untuk kasus tengah [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Batas kasar $\binom{n}{k} \le \frac{n^k}{k!}$; batas tajam $\left(\frac{n}{k}\right)^k \le \binom{n}{k} \le \left(\frac{en}{k}\right)^k$; taksiran $\binom{2n}{n} \approx \frac{4^n}{\sqrt{\pi n}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien binomial tengah $\binom{2n}{n}$ adalah koefisien terbesar pada baris ke-$2n$ segitiga Pascal yang merepresentasikan jumlah cara memilih tepat separuh objek [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\binom{2n}{n} \approx \frac{4^n}{\sqrt{\pi n}}$, sehingga peluang tepat $n$ angka pada $2n$ lemparan koin adil adalah $P \approx \frac{1}{\sqrt{\pi n}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $2n = 10$ lemparan koin ($n=5$): nilai eksak $\binom{10}{5}/2^{10} = 252/1024 \approx 0{,}2461$. Taksiran Stirling: $1/\sqrt{5\pi} \approx 0{,}2523$. Latihan: taksir peluang memperoleh tepat 50 angka dari 100 lemparan koin adil.</p>
  <h4>Batas Cakupan</h4><p>Taksiran binomial miring ($k \ne n/2$) menggunakan entropi biner berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan alat penaksiran Bab 16 dengan intuisi peluang simetris Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang tepat 50 angka dari 100 lemparan koin mendekati $0{,}5$; nyatanya hanya sekitar $0{,}0798$.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir peluang tanpa kalkulator via logaritma</h3></summary>
  <p><strong>Catatan:</strong> Menghindari overflow numerik saat menghitung peluang sangat kecil atau sangat besar dengan beralih ke skala logaritma natural atau basis 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah perkalian dan pembagian faktorial menjadi penjumlahan dan pengurangan logaritma untuk mencegah overflow [S1].</p>
  <h4>Poin bahasan</h4><p>Identitas $\log(a \cdot b / c) = \log a + \log b - \log c$; konversi kembali ke notasi ilmiah $10^{x}$; contoh $\binom{52}{5}$ dan masalah kode panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode skala log (log-space calculation) memindahkan perhitungan kombinatorial dari ranah perkalian besar ke ranah penjumlahan agar nilai antara tetap kecil dan stabil [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\log_{10} P(A) = \log_{10} |A| - \log_{10} |\Omega|$, sehingga $P(A) = 10^{\log_{10}|A| - \log_{10}|\Omega|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung peluang urutan acak 10 kartu tertentu dari 52 kartu: $\log_{10}(1/P(52,10)) = -\sum_{i=43}^{52} \log_{10}(i) \approx -16{,}762$, sehingga $P \approx 1{,}73 \times 10^{-17}$. Latihan: taksir orde besar banyak kemungkinan urutan 20 lagu berbeda dalam satu daftar putar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi lgamma di bahasa pemrograman secara sintaktik.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi kewajaran jawaban numerik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan logaritma terlalu kasar di tengah perhitungan sehingga pangkat 10 meleset satu atau dua orde besar.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan kewajaran hasil (sanity check) berbasis batas</h3></summary>
  <p><strong>Catatan:</strong> Membangun kebiasaan memeriksa apakah hasil kombinatorik berada dalam rentang masuk akal sebelum menyimpulkan jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak jawaban pencacahan yang mustahil melalui uji batas atas, batas bawah, dan ketimpangan dasar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Uji $1 \le \binom{n}{k} \le P(n,k) \le n^k$; uji paritas dan faktor kelipatan; uji peluang akhir wajib berada di $[0, 1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sanity check berbasis batas adalah prosedur cepat untuk membandingkan hasil hitungan dengan batas bawah/atas sederhana yang pasti benar tanpa mengulang seluruh langkah hitung [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $1 \le k \le n$: $1 \le \binom{n}{k} \le \frac{n!}{(n-k)!} \le n^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seseorang menghitung banyak panitia 3 orang dari 7 siswa dan memperoleh $210$, uji batas langsung menunjukkan $210 = P(7,3) = 7 \cdot 6 \cdot 5$ (lupa membagi $3! = 6$); nilai benar adalah $35$. Latihan: buat batas bawah dan batas atas untuk banyak anagram 6 huruf dengan 2 huruf kembar.</p>
  <h4>Batas Cakupan</h4><p>Sanity check hanya mendeteksi kesalahan skala atau model besar, bukan kesalahan faktor kecil 1 atau 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat penyusunan tabel keputusan di Bab 17 dan audit Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai keluaran kalkulator meskipun hasil peluang bernilai $1{,}4$ atau hasil kombinasi lebih besar dari $n^k$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel jenis pencacahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun panduan klasifikasi menyeluruh lintas seluruh jenis pencacahan pada Buku 02 agar pembaca memiliki satu peta keputusan yang operasional.</p>
  <details>
  <summary><h3>A. Klasifikasi berbasis objek dan wadah (Twelvefold Way pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan tabel distribusi objek-ke-wadah untuk kasus yang paling sering muncul di teori peluang dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan soal distribusi bola-ke-kotak ke rumus yang tepat berdasarkan identitas bola dan identitas kotak [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bola berbeda vs identik; kotak berbeda vs identik; syarat kapasitas kotak (bebas, maksimal 1, minimal 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka objek-ke-wadah (balls-into-urns) mengklasifikasikan masalah pencacahan menurut keterbedaan bola, keterbedaan kotak, dan sifat fungsi (bebas, injektif, atau surjektif) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan 4 kasus utama untuk $r$ bola ke $n$ kotak (bola berbeda ke kotak berbeda bebas: $n^r$; injektif: $P(n,r)$; bola identik ke kotak berbeda bebas: $\binom{r+n-1}{n-1}$; minimal 1: $\binom{r-1}{n-1}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Ubah 3 soal berbeda menjadi bentuk bola-ke-kotak: (1) tanggal lahir 5 orang adalah 5 bola berbeda ke 365 kotak berbeda bebas ($365^5$); (2) 6 kue sama untuk 3 anak adalah 6 bola identik ke 3 kotak berbeda ($\binom{8}{2}=28$). Latihan: petakan soal pembagian 4 tugas berbeda ke 3 pegawai yang tiap pegawai harus mendapat minimal 1 tugas.</p>
  <h4>Batas Cakupan</h4><p>Kasus kotak identik umum (bilangan Stirling dan partisi bilangan bulat) hanya ditandai sebagai lanjutan di luar cakupan Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menyatukan aturan perkalian, permutasi, kombinasi, stars and bars, serta soal hadiah (Bab 1 sampai Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Tertukar menempatkan mana yang berperan sebagai 'bola' (domain) dan mana yang berperan sebagai 'kotak' (kodomain).</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan aturan penjumlahan, perkalian, dan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara operasional kapan operasi antar-tahap/kasus harus dikalikan, dijumlahkan, atau dikurangkan dari semesta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih operator gabung yang benar (kali, tambah, atau komplemen) saat merangkai sub-masalah [S1].</p>
  <h4>Poin bahasan</h4><p>Tahap berurutan (DAN) vs kasus saling lepas (ATAU); syarat tanpa irisan pada penjumlahan; kapan komplemen lebih ringkas daripada penjumlahan langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan komposisi menentukan bagaimana ukuran sub-himpunan digabung: perkalian untuk produk Kartesius tahap bebas, penjumlahan untuk gabungan saling lepas, dan komplemen untuk menyingkirkan kasus terlarang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>DAN: $|A \times B| = |A||B|$. ATAU saling lepas: $|A \cup B| = |A|+|B|$. Komplemen: $|A| = |\Omega| - |A^c|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuat sandi 3 karakter yang terdiri atas 1 huruf lalu 2 angka (DAN: $26 \cdot 10^2 = 2600$), vs sandi 1 karakter berupa huruf atau angka (ATAU: $26+10=36$). Latihan: susun diagram alir untuk menentukan apakah soal 'minimal 2 huruf sama' lebih cepat memakai kasus langsung atau komplemen.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan dengan irisan (gabungan tak saling lepas) adalah inti Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fondasi aturan penjumlahan, perkalian, dan komplemen dari Bab 1 dengan audit konsistensi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ukuran dua kasus yang seharusnya dijumlahkan, atau menjumlahkan dua tahap berurutan.</p>
  </details>
  <details>
  <summary><h3>C. Matriks penanda kata kunci soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kamus pemetaan frasa bahasa Indonesia pada soal cerita ke struktur matematis tanpa bergantung pada tebakan hafalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat soal yang ambigu menjadi asumsi model eksplisit beserta verifikasinya [S2].</p>
  <h4>Poin bahasan</h4><p>Frasa 'susun/urutkan/jabatan/kode'; frasa 'pilih/panitia/paket/tim'; frasa 'serentak/tanpa dikembalikan'; frasa 'boleh sama/bebas/berulang'.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi model eksplisit adalah pernyataan tertulis mengenai urutan, pengembalian, dan keterbedaan objek sebelum rumus ditulis [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus baru; protokol: (1) tulis tipe objek, (2) tentukan urutan Ya/Tidak, (3) tentukan pengembalian Ya/Tidak, (4) baru pilih rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Frasa '3 pemenang lomba lari' berarti urutan Ya (juara 1, 2, 3), pengembalian Tidak, rumus $P(n,3)$. Frasa '3 finalis melaju ke babak akhir' berarti urutan Tidak, pengembalian Tidak, rumus $\binom{n}{3}$. Latihan: terjemahkan 4 frasa soal lain dan cantumkan asumsi tertulisnya.</p>
  <h4>Batas Cakupan</h4><p>Bahasa alami tetap dapat bermakna ganda; soal yang benar-benar ambigu harus diklarifikasi asumsi kerjanya.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan swap test dari Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke rumus hanya karena melihat satu kata kunci tanpa memeriksa konteks keseluruhan kalimat.</p>
  </details>
  <details>
  <summary><h3>D. Tabel koreksi simetri dan faktor pembagi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh faktor pembagi ($k!$, $n_i!$, $n$, $2$, $m!$) yang sering dipakai untuk menghilangkan perhitungan ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih faktor pembagi simetri yang tepat dan menjelaskan asal geometris atau kombinatoriknya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bagi $k!$ (abaikan urutan terpilih); bagi $n_i!$ (huruf/objek identik); bagi $n$ (rotasi melingkar); bagi $2$ (refleksi gelang); bagi $m!$ (kelompok tak berlabel berukuran sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip pembagian (division rule) menyatakan jika setiap konfigurasi sah terhitung tepat $d$ kali akibat simetri buatan, maka jumlah sebenarnya adalah total mentah dibagi $d$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N_{\text{benar}} = \frac{N_{\text{mentah}}}{d}$ dengan syarat $d$ seragam untuk semua konfigurasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 8 siswa menjadi 2 kelompok 4 orang tak berlabel: urutan total $8!$, abaikan urutan dalam tiap kelompok $(4!)^2$, abaikan urutan kedua kelompok $2!$, sehingga $\frac{8!}{4!4!2!} = 35$. Latihan: identifikasi faktor pembagi untuk menyusun 5 manik berbeda pada sebuah gelang.</p>
  <h4>Batas Cakupan</h4><p>Prinsip pembagian gagal jika multiplisitas $d$ berbeda-beda antar-konfigurasi (misalnya rotasi manik dengan sebagian warna kembar).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 5, Bab 6, Bab 7, dan Bab 12 dalam satu tabel.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $d$ ketika tidak semua konfigurasi memiliki jumlah duplikat yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Lembar cek pemilihan rumus untuk naskah soal baru</h3></summary>
  <p><strong>Catatan:</strong> Memberi prosedur kerja 5 langkah untuk menyelesaikan soal pencacahan tak dikenal secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur 5 langkah secara disiplin saat menghadapi soal kombinatorika campuran baru [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Langkah 1 (identifikasi objek dan batas); Langkah 2 (pilih struktur dasar); Langkah 3 (terapkan koreksi simetri/syarat); Langkah 4 (uji pada kasus kecil $n$ kecil); Langkah 5 (hitung peluang dan sanity check).</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur 5 langkah adalah algoritma berpikir manusia untuk mengurangi kesalahan model dan aritmetika pada soal peluang kombinatorial [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan silang wajib: $N_{\text{metode 1}} = N_{\text{metode 2}}$ dan $0 \le P(A) \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji prosedur pada soal 'peluang 2 kartu dari 52 kartu keduanya bukan kartu bergambar (J,Q,K) dan berbeda warna': tanpa urutan, tanpa pengembalian; ada 40 kartu non-gambar (20 merah, 20 hitam). Hasil $\frac{20 \cdot 20}{\binom{52}{2}} = \frac{400}{1326} = \frac{200}{663} \approx 0{,}3017$. Latihan: terapkan 5 langkah tersebut untuk kasus 'kedua kartu bernilai sama'.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian rekurensi tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Dipraktikkan secara penuh dalam kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melewati langkah uji kasus kecil sehingga kesalahan model baru terlihat setelah angka menjadi ratusan ribu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus peluang pada pengambilan bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah satu kajian kasus komprehensif pengambilan bola berwarna dari satu maupun dua kotak untuk mengintegrasikan seluruh teknik Buku 02.</p>
  <details>
  <summary><h3>A. Model pengambilan serentak vs berurutan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara numerik kesetaraan peluang kedua model pada komposisi kotak 3 warna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membuktikan kesetaraan peluang pengambilan bola tiga warna dengan metode kombinasi maupun permutasi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kotak berisi 5 merah, 4 biru, 3 hijau (total 12 bola); pengambilan 3 bola; peluang ketiga warna berbeda; perbandingan cara kombinasi vs permutasi berbobot urutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengambilan serentak dimodelkan dengan kombinasi $\binom{12}{3}$, sedangkan pengambilan berurutan tanpa pengembalian dimodelkan dengan permutasi $P(12,3)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi: $\frac{\binom{5}{1}\binom{4}{1}\binom{3}{1}}{\binom{12}{3}} = \frac{60}{220} = \frac{3}{11}$. Berurutan: $3! \cdot \frac{5}{12}\cdot\frac{4}{11}\cdot\frac{3}{10} = 6 \cdot \frac{60}{1320} = \frac{3}{11}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh kotak 12 bola tersebut, peluang tepat 2 merah dan 1 bukan merah: $\frac{\binom{5}{2}\binom{7}{1}}{\binom{12}{3}} = \frac{10 \cdot 7}{220} = \frac{7}{22}$. Latihan: hitung peluang semua 3 bola berwarna sama dan verifikasi dengan metode berurutan.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan bersyarat yang memperbarui peluang setelah hasil pertama diketahui dibahas lebih dalam pada rumpun peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang kesetaraan model dari Bab 11 pada kasus 3 kategori warna.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $3! = 6$ pada perhitungan berurutan sehingga mendapat $\frac{1}{22}$ (kurang 6 kali lipat).</p>
  </details>
  <details>
  <summary><h3>B. Model pengambilan dengan pengembalian dan pergeseran peluang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan peluang tepat 2 merah dari 3 pengambilan saat bola dikembalikan versus tidak dikembalikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan secara kuantitatif dampak pengembalian bola terhadap peluang kejadian majemuk [S1].</p>
  <h4>Poin bahasan</h4><p>Pengembalian menghasilkan ruang $12^3 = 1728$; koefisien binomial posisi $\binom{3}{2}$ tetap diperlukan; perubahan selisih peluang saat populasi diperbesar menjadi 120 bola.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengambilan dengan pengembalian menjaga komposisi warna tetap konstan pada setiap penarikan sehingga hasil penarikan saling bebas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan pengembalian ($p = 5/12$): $\binom{3}{2}\left(\frac{5}{12}\right)^2\left(\frac{7}{12}\right) = \frac{525}{1728} \approx 0{,}3038$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan hasil dengan pengembalian ($0{,}3038$) terhadap tanpa pengembalian ($7/22 \approx 0{,}3182$): selisih absolut hanya $0{,}0144$. Latihan: ulangi perbandingan bila isi kotak menjadi 50 merah, 40 biru, 30 hijau (rasio sama, populasi 10 kali lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Teori formal distribusi Binomial dan Hipergeometrik dibahas pada rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbandingan pengembalian Bab 12 dengan aplikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan koefisien $\binom{3}{2} = 3$ untuk urutan kemunculan $(M,M,B), (M,B,M), (B,M,M)$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus minimal satu bola setiap warna (via komplemen)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang munculnya seluruh 3 warna saat mengambil 4 atau 5 bola dari kotak 12 bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memformulasikan kejadian 'tidak ada warna yang terlewat' melalui penggabungan komplemen warna kosong [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kasus $k=4$ bola dapat dihitung langsung lewat pola $(2,1,1)$; kasus $k=5$ bola memicu kebutuhan irisan dua warna kosong yang memotivasi Buku 03.</p>
  <h4>Definisi &amp; notasi</h4><p>Kejadian lengkap (all colors represented) terjadi ketika setiap sub-populasi warna memiliki minimal 1 bola dalam sampel terpilih [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k=4$ (langsung): pola $(2M,1B,1H), (1M,2B,1H), (1M,1B,2H)$, total $\frac{\binom{5}{2}4\cdot 3 + 5\binom{4}{2}3 + 5\cdot 4\binom{3}{2}}{\binom{12}{4}} = \frac{120+90+60}{495} = \frac{270}{495} = \frac{6}{11}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek lewat komplemen: total $\binom{12}{4}=495$; tidak ada M: $\binom{7}{4}=35$; tidak ada B: $\binom{8}{4}=70$; tidak ada H: $\binom{9}{4}=126$. Irisan dua warna kosong (hanya 1 warna): hanya M $\binom{5}{4}=5$, hanya B $\binom{4}{4}=1$, hanya H $0$. Maka $495 - (35+70+126) + (5+1+0) = 270$. Peluang $= 270/495 = 6/11$. Latihan: terapkan cara yang sama untuk $k = 5$ bola.</p>
  <h4>Batas Cakupan</h4><p>Rumus umum inklusi-eksklusi untuk $m$ warna sebarang menjadi fokus utama Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh pemantik terbaik menuju Buku 03 (*Prinsip Inklusi-Eksklusi*).</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $35+70+126$ tanpa menambahkan kembali irisan $(5+1)$ sehingga sampel satu warna terkurang dua kali.</p>
  </details>
  <details>
  <summary><h3>D. Kasus dua kotak: pemindahan lalu pengambilan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis skenario dua kotak berurutan menggunakan pohon kasus kombinasi tanpa mengabaikan bobot tiap cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah masalah dua kotak menjadi kasus warna bola yang dipindahkan secara saling lepas [S2].</p>
  <h4>Poin bahasan</h4><p>Pemisahan kasus pindah merah vs pindah biru; bobot peluang perpindahan; penjumlahan peluang total.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus pemindahan dua tahap membentuk ruang sampel majemuk di mana komposisi kotak tujuan bergantung pada identitas bola yang berpindah dari kotak asal [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan $T$ = terambil merah di Kotak 2, $M_{\text{pindah}}$ = pindah merah, $W_{\text{pindah}}$ = pindah putih. Maka $P(T) = P(M_{\text{pindah}} \cap T) + P(W_{\text{pindah}} \cap T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak 1 berisi 2 merah, 3 putih; Kotak 2 berisi 4 merah, 1 putih. Satu bola dipindah acak dari Kotak 1 ke Kotak 2, lalu 1 bola diambil dari Kotak 2. Peluang terambil merah: $\frac{2}{5}\cdot\frac{5}{6} + \frac{3}{5}\cdot\frac{4}{6} = \frac{10+12}{30} = \frac{22}{30} = \frac{11}{15}$. Latihan: hitung peluang terambil merah jika yang dipindahkan sekaligus 2 bola dari Kotak 1 ke Kotak 2.</p>
  <h4>Batas Cakupan</h4><p>Notasi formal teorema peluang total dan teorema Bayes diulas pada rumpun peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Memadukan diagram pohon dan tahap berurutan Bab 1 dengan pemecahan kasus saling lepas.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata sederhana dari peluang di Kotak 2 tanpa membobotkannya dengan peluang warna yang berpindah dari Kotak 1.</p>
  </details>
  <details>
  <summary><h3>E. Validasi akhir kajian kasus melalui verifikasi jumlah peluang</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah seluruh partisi kemungkinan warna sampel bola berjumlah tepat 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi seluruh tabel peluang hasil kajian kasus menggunakan hukum total peluang sama dengan 1 [S1].</p>
  <h4>Poin bahasan</h4><p>Daftar seluruh partisi $(m, b, h)$ dengan $m+b+h=k$; perhitungan pembilang masing-masing; penjumlahan seluruh pembilang wajib tepat sama dengan $\binom{12}{k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum partisi menjamin bahwa jika peristiwa $E_1, ..., E_t$ saling lepas dan mencakup seluruh $\Omega$, maka $\sum_{i=1}^t |E_i| = |\Omega|$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sum_{m+b+h=3} \binom{5}{m}\binom{4}{b}\binom{3}{h} = \binom{5+4+3}{3} = \binom{12}{3} = 220$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $k=3$: $(3,0,0)=10$, $(0,3,0)=4$, $(0,0,3)=1$, $(2,1,0)=40$, $(2,0,1)=30$, $(1,2,0)=30$, $(0,2,1)=18$, $(1,0,2)=15$, $(0,1,2)=12$, $(1,1,1)=60$. Total $= 10+4+1+40+30+30+18+15+12+60 = 220$. Latihan: susun tabel serupa untuk $k=2$ dan pastikan totalnya 66.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup generalisasi aljabar identitas Vandermonde multivariabel.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus empiris-kombinatorik sebelum audit konsistensi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melompati satu pola warna langka seperti $(0,0,3)$ sehingga total tabel tidak mencapai $220$.</p>
  </details>
  <details>
  <summary><h3>F. Perluasan kasus tiga kotak dan tabel sensitivitas komposisi</h3></summary>
  <p><strong>Catatan:</strong> Menguji bagaimana peluang terambil warna mayoritas berubah ketika komposisi bola antar-kotak digeser sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel sensitivitas peluang pengambilan bola ketika proporsi warna pada kotak diubah secara sistematis [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan kotak seimbang $(4,4,4)$ vs kotak miring $(6,4,2)$ dan $(8,2,2)$; perubahan peluang ketiga warna berbeda; interpretasi efek ketimpangan komposisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas komposisi mengukur besarnya perubahan $P(A)$ ketika jumlah bola tiap kategori berubah sementara total bola tetap konstan $N = 12$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk komposisi $(m, b, h)$ dengan $m+b+h=12$: $P(\text{3 warna beda}) = \frac{m \cdot b \cdot h}{\binom{12}{3}} = \frac{m \cdot b \cdot h}{220}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(4,4,4)$: $\frac{64}{220} \approx 0{,}2909$. Untuk $(5,4,3)$: $\frac{60}{220} \approx 0{,}2727$. Untuk $(6,4,2)$: $\frac{48}{220} \approx 0{,}2182$. Untuk $(8,2,2)$: $\frac{32}{220} \approx 0{,}1455$. Latihan: cari komposisi $(m,b,h)$ dengan jumlah 12 dan minimal 1 tiap warna yang meminimalkan peluang 3 warna berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum ketimpangan AM-GM untuk memaksimalkan hasil kali $m \cdot b \cdot h$ cukup dirujuk secara intuitif.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus Bab 18 dengan sudut pandang kuantitatif sebelum audit konsistensi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggeser 1 bola dari warna terbanyak ke warna tersedikit tidak mengubah peluang karena total bola tetap 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Audit konsistensi pencacahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi metode audit mandiri atas hasil perhitungan kombinatorik agar pembaca mampu menemukan kesalahan model, aritmetika, maupun batas cakupan secara sistematis.</p>
  <details>
  <summary><h3>A. Audit kasus kecil (small-n sanity test)</h3></summary>
  <p><strong>Catatan:</strong> Menguji rumus umum dengan menurunkan parameter menjadi $n=2, 3, 4$ lalu mendaftar seluruh anggota secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi rumus kombinatorik umum dengan enumerasi manual pada kasus parameter kecil [S1].</p>
  <h4>Poin bahasan</h4><p>Pemilihan nilai uji minimal yang masih memuat fitur soal; pencacahan daftar eksplisit; koreksi faktor konstan bila hasil meleset.</p>
  <h4>Definisi &amp; notasi</h4><p>Small-n sanity test adalah evaluasi rumus $f(n,k)$ pada nilai kecil yang dapat diverifikasi 100 persen melalui daftar eksplisit [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $f(n_0, k_0)$ dari rumus dengan $|\Omega_{\text{daftar}}(n_0, k_0)|$; jika berbeda, rumus pasti salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memverifikasi rumus pembagian $2k$ orang ke $k$ pasang tak berlabel $\frac{(2k)!}{2^k k!}$, uji $k=2$: rumus memberi $\frac{24}{4 \cdot 2} = 3$. Daftar eksplisit untuk $\{1,2,3,4\}$: $(12)(34)$, $(13)(24)$, $(14)(23)$ tepat 3 cara. Latihan: uji rumus diagonal segi-$n$ untuk $n=3, 4, 5$.</p>
  <h4>Batas Cakupan</h4><p>Lulus uji kasus kecil adalah syarat perlu, bukan syarat cukup mutlak untuk seluruh $n$.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol verifikasi terpenting setelah menyusun rumus di Bab 11 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya $n=1$ atau $k=0$, tempat banyak rumus berbeda kebetulan menghasilkan nilai 1 yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Audit batas cakupan terhadap Buku 01 dan Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh konsep fondasi Buku 01 tidak diulang panjang dan materi inklusi-eksklusi Buku 03 tidak diambil alih prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan konsep mana yang menjadi prasyarat Buku 01, inti Buku 02, dan lanjutan Buku 03 [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Prasyarat ruang sampel dan aksioma (Buku 01); inti pencacahan permutasi-kombinasi-stars and bars (Buku 02); lanjutan inklusi-eksklusi banyak peristiwa dan derangement (Buku 03).</p>
  <h4>Definisi &amp; notasi</h4><p>Audit batas cakupan menjaga agar setiap buku dalam rumpun *Fondasi dan Penghitungan Peluang* memiliki tanggung jawab konseptual yang tegas dan bebas tumpang tindih [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterpisahan: jika soal membutuhkan rumus $|A_1 \cup ... \cup A_m|$ untuk $m \ge 3$, rujuk ke Buku 03.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh komplemen 3 warna pada Bab 18 Subbab C hanya berfungsi sebagai pengantar kebutuhan irisan; analisis formal untuk $m$ peristiwa diserahkan ke Buku 03. Latihan: klasifikasikan 5 judul soal ke Buku 01, Buku 02, atau Buku 03.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan ini khusus untuk seri 01. Fondasi dan Penghitungan Peluang.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin arsitektur kurikulum terhadap Buku 01 dan Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh pembuktian inklusi-eksklusi ke dalam Buku 02 sehingga isi Buku 03 menjadi redundan.</p>
  </details>
  <details>
  <summary><h3>C. Audit verifikasi ganda melalui dua jalur pencacahan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jalur langsung versus komplemen serta jalur berurutan versus tak berurutan pada setiap soal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun bukti numerik independen memakai dua jalur hitung yang tidak berbagi kesalahan yang sama [S2].</p>
  <h4>Poin bahasan</h4><p>Kriteria independensi dua metode; rekonsiliasi selisih pembilang; pencatatan sumber galat jika dua metode berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi ganda adalah perhitungan nilai akhir melalui dua dekomposisi struktural berbeda yang wajib bertemu pada angka eksak sama [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat lolos audit: $|A_{\text{jalur 1}}| = |A_{\text{jalur 2}}|$ dan $P_{\text{jalur 1}}(A) = P_{\text{jalur 2}}(A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus 3 siswa terpilih dari 4 pria dan 4 wanita dengan minimal 1 pria: jalur langsung $\binom{4}{1}\binom{4}{2} + \binom{4}{2}\binom{4}{1} + \binom{4}{3} = 24+24+4=52$; jalur komplemen $\binom{8}{3} - \binom{4}{3} = 56 - 4 = 52$. Latihan: lakukan verifikasi ganda untuk soal 'tepat 2 kartu merah dari 4 kartu'.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian aljabar umum untuk semua nilai parameter.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan prosedur pemeriksaan yang dimulai di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengulang rumus yang sama dua kali lalu menyebutnya sebagai verifikasi ganda.</p>
  </details>
  <details>
  <summary><h3>D. Audit penyederhanaan pecahan dan presisi desimal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh pecahan peluang telah disederhanakan via FPB dan pembulatan desimal konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada galat pembulatan atau pecahan belum sederhana dalam laporan hasil peluang [S1].</p>
  <h4>Poin bahasan</h4><p>Menjaga pecahan eksak selama perhitungan antara; pembulatan hanya pada tahap akhir; penulisan tiga hingga empat angka desimal standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pembulatan kumulatif muncul ketika hasil antara dibulatkan terlalu dini lalu dikalikan atau dijumlahkan dalam tahap berikutnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan $\frac{p}{q}$ dengan membagi pembilang dan penyebut oleh $\gcd(p, q)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kajian kasus Bab 18 Subbab A, $\frac{60}{220}$ wajib disederhanakan dengan $\gcd(60,220)=20$ menjadi $\frac{3}{11} \approx 0{,}2727$. Jika dihitung sebagai $0{,}27 \times 3$, muncul selisih dari nilai eksak. Latihan: sederhanakan $\frac{252}{495}$ dan nyatakan hingga 4 desimal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan analisis numerik floating-point IEEE 754 di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi format jawaban pada latihan Bab 13 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase yang masing-masing telah dibulatkan lalu kaget saat jumlahnya $99{,}9\%$ atau $100{,}1\%$.</p>
  </details>
  <details>
  <summary><h3>E. Audit keterlacakan sumber rujukan buku teks</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsep, teorema, dan konvensi notasi merujuk ke tiga buku teks baku secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan topik utama Buku 02 ke rujukan standar [S1], [S2], dan [S3] tanpa mencampur notasi [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan notasi kombinasi ($\binom{n}{k}$ vs $C(n,k)$ vs ${}_nC_k$); perbedaan notasi permutasi ($P(n,k)$ vs $(n)_k$); pemetaan bab rujukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan notasi adalah kejelasan asal simbol matematika sehingga pembaca tidak bingung saat berpindah antar-buku teks peluang [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesetaraan notasi baku: $\binom{n}{k} \equiv C(n,k) \equiv {}_nC_k$; $(n)_k \equiv P(n,k) = \frac{n!}{(n-k)!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada *Introduction to Probability* [S1] digunakan $\binom{n}{k}$ untuk kombinasi dan cerita *story proof*; pada *A First Course in Probability* [S2] dipakai prinsip dasar pencacahan dan koefisien multinomial; pada *Probability and Random Processes* [S3] dipakai konteks asimtotik Stirling dan keterkaitannya dengan ruang peluang. Latihan: ubah rumus $3! \cdot {}_5C_2$ ke notasi baku buku ini.</p>
  <h4>Batas Cakupan</h4><p>Daftar pustaka dibatasi pada tiga rujukan utama yang terverifikasi pada Daftar Pustaka.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup audit teknis sebelum daftar periksa induk Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mencampur notasi $(n)_k$ yang bermakna permutasi di satu halaman dengan makna lain di halaman berbeda tanpa keterangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar periksa induk dan jembatan ke Buku 03</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum daftar periksa penguasaan seluruh kompetensi Buku 02 sekaligus membangun jembatan konseptual menuju Buku 03 (*Prinsip Inklusi-Eksklusi dan Peluang Kombinatorial*).</p>
  <details>
  <summary><h3>A. Daftar periksa penguasaan aturan dasar dan permutasi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesiapan pembaca pada Bab 1 hingga Bab 4 sebelum masuk ke pencacahan gabungan majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai sendiri penguasaan aturan perkalian, penjumlahan, diagram pohon, permutasi linear, melingkar, dan unsur kembar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Mampu membedakan DAN vs ATAU; mampu memakai metode blok dan selipan; mampu menerapkan pembagian $n_i!$ dan rotasi $(n-1)!$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa kompetensi adalah daftar indikator terukur yang mengonfirmasi kesiapan pembaca melangkah ke modul berikutnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang: $n_1 n_2 ... n_k$, $P(n,k)$, $(n-1)!$, dan $\frac{n!}{n_1! ... n_k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji cepat mandiri: (1) berapa sandi 3 huruf berbeda dari 5 huruf? ($60$); (2) berapa susunan meja bundar 5 orang? ($24$); (3) berapa anagram kata BUKU? ($12$). Latihan: jika ada satu jawaban belum tepat, ulangi Bab terkait.</p>
  <h4>Batas Cakupan</h4><p>Penilaian ini bersifat mandiri, bukan ujian sertifikasi resmi.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 sampai Bab 4 dan menyiapkan prasyarat Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke materi inklusi-eksklusi padahal masih sering tertukar antara permutasi linear dan melingkar.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa penguasaan kombinasi dan distribusi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi penguasaan Bab 5 hingga Bab 8 (kombinasi, stars and bars, penempatan objek, syarat) serta metode komplemen Bab 1E dan Bab 10E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai penguasaan kombinasi tanpa dan dengan pengulangan serta pemeriksaan dua metode [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penguasaan $\binom{n}{k} = \binom{n}{n-k}$; identitas Pascal $\binom{n}{k}=\binom{n-1}{k-1}+\binom{n-1}{k}$; stars and bars dengan batas bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompetensi distribusi memastikan pembaca mampu membedakan objek identik dan berbeda serta menyelesaikan masalah kuota dasar [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang: $\binom{n}{k}$, $\binom{n+k-1}{k}$, dan $|A| = |\Omega| - |A^c|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji cepat mandiri: (1) memilih 2 dari 6 orang ($15$); (2) solusi bulat $x+y+z=5, x,y,z \ge 0$ ($\binom{7}{2}=21$); (3) minimal 1 angka dari 4 lemparan koin ($1 - 1/16 = 15/16$). Latihan: buktikan identitas $\sum_{k=0}^n \binom{n}{k} = 2^n$ lewat cerita pemilihan himpunan bagian.</p>
  <h4>Batas Cakupan</h4><p>Identitas binomial dengan tanda selang-seling dibahas lebih dalam di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 5 sampai Bab 8 serta komplemen dari Bab 1E dan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus stars and bars tanpa mengingat kapan penyebut memakai $k$ atau $r-1$.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa strategi anti-error dan penaksiran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca terbiasa melakukan swap test, small-n test, penaksiran Stirling, dan sanity check batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan prosedur pencegahan overcounting/undercounting secara otomatis pada soal baru [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Uji tukar urutan; identifikasi kelompok tanpa label; pemeriksaan batas $0 \le P \le 1$; penaksiran orde besar via Stirling/logaritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebiasaan verifikasi adalah praktik memeriksa kembali asumsi dan skala angka setiap selesai menghitung [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: $\binom{n}{k} \le P(n,k) \le n^k$ dan $n! \approx \sqrt{2\pi n}(n/e)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji cepat mandiri: deteksi kesalahan pada kalimat 'banyak cara membagi 4 orang ke 2 tim sama besar adalah $\binom{4}{2}=6$' (seharusnya dibagi $2!$ menjadi 3 bila tim tak berlabel). Latihan: taksir orde besar banyak digit $20!$ memakai Stirling.</p>
  <h4>Batas Cakupan</h4><p>Penaksiran lanjut memakai distribusi normal dibahas pada rumpun teorema batas.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 11, Bab 12, Bab 16, dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tahap pemeriksaan akhir karena merasa yakin pada langkah pertama.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan kombinatorika murni saat irisan peristiwa bertumpuk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan titik batas di mana penjumlahan kasus saling lepas dan komplemen tunggal menjadi terlalu panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tipe soal yang memaksa penggunaan prinsip inklusi-eksklusi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Contoh masalah topi tertukar (derangement); contoh solusi bulat dengan batas atas $x_i \le b_i$; contoh gabungan 4 peristiwa bertumpang tindih.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik batas komplemen tunggal terjadi ketika himpunan komplemen $A^c$ berupa gabungan banyak peristiwa $B_1 \cup B_2 \cup ... \cup B_m$ yang saling beririsan secara tidak sepele [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$|B_1 \cup B_2 \cup B_3| = \sum |B_i| - \sum |B_i \cap B_j| + |B_1 \cap B_2 \cap B_3|$ (diperkenalkan penuh di Buku 03).</p>
  <h4>Contoh &amp; latihan</h4><p>Mencari banyak bilangan 1 sampai 1000 yang habis dibagi 2, 3, atau 5 membutuhkan koreksi irisan berpasangan dan irisan tiga arah; pendekatan kasus manual menjadi sangat rawan salah. Latihan: tuliskan daftar irisan yang harus dikoreksi untuk bilangan yang habis dibagi 2, 3, atau 5.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rumus umum $m$ himpunan, pembuktian, serta derangement penuh sengaja ditahan untuk Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu kebutuhan langsung untuk mempelajari Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $|B_1 \cup B_2 \cup B_3|$ hanya dengan menjumlahkan $|B_1| + |B_2| + |B_3|$ tanpa mengoreksi irisan.</p>
  </details>
  <details>
  <summary><h3>E. Peta transisi menuju Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan topik yang akan dibuka di Buku 03 (*Prinsip Inklusi-Eksklusi dan Peluang Kombinatorial*) beserta prasyarat yang harus dibawa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan kelanjutan belajar dari Buku 02 ke Buku 03 dengan peta prasyarat yang utuh [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Jembatan dari Bab 1E/10E (komplemen) ke gabungan $m$ peristiwa; dari Bab 6 (stars and bars) ke batas atas; dari Bab 18 (bola 3 warna) ke masalah *surjection* dan *derangement*.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta transisi buku menghubungkan modul yang telah tuntas di Buku 02 dengan kompetensi lanjutan di Buku 03 dalam rumpun *Fondasi dan Penghitungan Peluang* [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus baru; fokus pada alur prasyarat: Buku 01 (ruang sampel & aksioma) $\to$ Buku 02 (pencacahan) $\to$ Buku 03 (inklusi-eksklusi).</p>
  <h4>Contoh &amp; latihan</h4><p>Siapkan tiga bekal utama sebelum membuka Buku 03: (1) kemampuan menghitung koefisien binomial dengan cepat, (2) kebiasaan memakai komplemen untuk 'paling sedikit satu', dan (3) kesadaran memeriksa irisan sebelum menjumlahkan. Latihan: selesaikan satu soal pengantar 'peluang minimal 1 kartu dari 4 jenis warna muncul' pada 5 kartu.</p>
  <h4>Batas Cakupan</h4><p>Topik di luar rumpun 01 (seperti peluang bersyarat, teorema Bayes, dan variabel acak) baru dibuka pada rumpun berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 20 bab Buku 02 secara utuh dan mengarahkan pembaca langsung ke Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Melompat ke Buku 03 tanpa menyelesaikan audit konsistensi pencacahan pada Bab 19.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Sumber primer dan buku teks baku teori peluang yang digunakan pada buku ini.</p>
<ol>
<li><strong>[S1]</strong> Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (ed. ke-2). Chapman &amp; Hall/CRC Press. ISBN 978-1-138-36991-7. <a href="https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ">https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ</a></li>
<li><strong>[S2]</strong> Ross, S. M. (2018). <em>A First Course in Probability</em> (ed. ke-10). Pearson. ISBN 978-0-13-475311-9. <a href="https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889">https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889</a></li>
<li><strong>[S3]</strong> Grimmett, G., &amp; Stirzaker, D. (2020). <em>Probability and Random Processes</em> (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1. <a href="https://global.oup.com/academic/product/probability-and-random-processes-9780198847601">https://global.oup.com/academic/product/probability-and-random-processes-9780198847601</a></li>
</ol>
</details>
