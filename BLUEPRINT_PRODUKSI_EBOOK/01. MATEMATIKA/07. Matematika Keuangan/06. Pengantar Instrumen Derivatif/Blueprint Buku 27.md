<h1>Opsi: Konsep, Payoff, dan Paritas Put-Call</h1>

<h2>Daftar Bab Buku 27</h2>
<p><strong>Batas Cakupan:</strong> mekanisme hak vs kewajiban opsi beli (Call) dan opsi jual (Put), payoff dan laba bersih saat jatuh tempo, dekomposisi premi menjadi nilai intrinsik dan nilai waktu, klasifikasi moneyness (ITM/ATM/OTM), batas harga opsi tanpa arbitrase, persamaan dan pembuktian paritas put-call Eropa (serta pertidaksamaan Amerika), tabel imbal hasil strategi opsi sederhana, pengaruh waktu jatuh tempo, penaksiran premi wajar ATM, arbitrase conversion dan reversal, serta kajian kasus protective put dan zero-cost collar. Forwards/futures dibahas di Buku 25 dan swap di Buku 26.</p>
<ol>
<li>Bab 1: Gagasan opsi</li>
<li>Bab 2: Imbal hasil opsi beli saat jatuh tempo</li>
<li>Bab 3: Imbal hasil opsi jual saat jatuh tempo</li>
<li>Bab 4: Premi opsi dan nilai intrinsik</li>
<li>Bab 5: Opsi di dalam dan di luar nilai</li>
<li>Bab 6: Batas harga opsi</li>
<li>Bab 7: Paritas put-call</li>
<li>Bab 8: Membuktikan paritas tanpa arbitrase</li>
<li>Bab 9: Tabel imbal hasil opsi</li>
<li>Bab 10: Opsi dan waktu jatuh tempo</li>
<li>Bab 11: Kesalahan umum opsi</li>
<li>Bab 12: Latihan imbal hasil opsi beli</li>
<li>Bab 13: Latihan imbal hasil opsi jual</li>
<li>Bab 14: Soal cerita membeli opsi</li>
<li>Bab 15: Menaksir premi wajar</li>
<li>Bab 16: Paritas dan peluang arbitrase</li>
<li>Bab 17: Gabungan imbal hasil dan paritas</li>
<li>Bab 18: Kajian kasus strategi opsi sederhana</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan opsi</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan kontrak opsi sebagai hak (bukan kewajiban) untuk membeli atau menjual suatu aset pada harga pelaksanaan K hingga atau pada tanggal jatuh tempo T.</p>
<details>
<summary><h3>A. Hak bukan kewajiban</h3></summary>
<p><strong>Catatan:</strong> Memahami asimetri fundamental antara pemegang opsi (long/pembeli yang memiliki hak) dan penerbit opsi (short/penjual yang memikul kewajiban).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kontrak opsi dari kontrak forward/swap yang mewajibkan kedua pihak.</p>
<h4>Poin bahasan</h4><p>Pemegang opsi (bayar premi di awal, hak memilih), penulis opsi (terima premi, wajib memenuhi).</p>
<h4>Definisi &amp; notasi</h4><p>Karena pembeli memiliki hak membuang kontrak bila merugikan, nilai awal opsi selalu positif dan dibayar di muka sebagai premi c_0 &gt; 0 atau p_0 &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi posisi pembeli vs penjual; (2) periksa apakah harga pasar menguntungkan untuk dieksekusi; (3) putuskan exercise atau biarkan hangus.</p>
<h4>Contoh &amp; latihan</h4><p>Investor membeli hak beli saham A seharga K = Rp10.000 (premi Rp500) untuk 3 bulan. Jika saat jatuh tempo S_T = Rp8.000, ia tidak wajib membeli di Rp10.000 dan cukup membiarkan opsi hangus (rugi terbatas premi Rp500). Sebaliknya, pada kontrak forward ia wajib membeli di Rp10.000 (rugi Rp2.000). Latihan: Siapa yang wajib menyerahkan saham bila pembeli opsi memutuskan mengeksekusi? Kunci: Penjual/penerbit opsi (short call).</p>
<h4>Batas Cakupan</h4><p>Pengenalan opsi Eropa (eksekusi hanya di T) dan Amerika (kapan saja hingga T).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju pembedaan opsi beli dan jual di Subbab B. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Mengira pembeli opsi wajib membayar selisih negatif ketika harga saham bergerak berlawanan.</p>
</details>
<details>
<summary><h3>B. Opsi beli dan opsi jual</h3></summary>
<p><strong>Catatan:</strong> Membedakan opsi beli (call option: hak membeli pada K) dan opsi jual (put option: hak menjual pada K) pada posisi long maupun short.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi matriks 4 posisi dasar opsi: Long Call, Short Call, Long Put, Short Put.</p>
<h4>Poin bahasan</h4><p>Call (hak beli), Put (hak jual), harga pelaksanaan (strike price) K.</p>
<h4>Definisi &amp; notasi</h4><p>Ada 4 posisi tunggal dasar: long call (optimis naik), short call (netral/turun), long put (proteksi/turun), short put (netral/naik).</p>
<h4>Rumus &amp; prosedur</h4><p>Petakan dua pertanyaan: (1) hak membeli atau menjual? (2) pembeli hak atau penjual hak?</p>
<h4>Contoh &amp; latihan</h4><p>Pemegang saham yang takut harga saham turun dari Rp10.000 ke Rp7.000 membeli Put (hak menjual di K = Rp9.500). Investor yang yakin saham naik membeli Call (hak membeli di K = Rp10.500). Latihan: Posisi mana yang memberi hak menjual aset pada harga K? Kunci: Long Put.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada empat posisi dasar opsi tunggal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh kasus lengkap dengan premi di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan posisi Short Call (kewajiban menjual) dengan Long Put (hak menjual).</p>
</details>
<details>
<summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan satu skenario saham lengkap untuk keempat posisi opsi pada satu tanggal jatuh tempo T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung arus kas akhir (payoff) dan laba bersih (profit = payoff - premi) untuk Long/Short Call dan Put.</p>
<h4>Poin bahasan</h4><p>Payoff (tanpa premi) vs Profit (setelah premi).</p>
<h4>Definisi &amp; notasi</h4><p>Saat jatuh tempo T: Payoff Long Call = max(S_T - K, 0); Payoff Long Put = max(K - S_T, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung payoff terlebih dahulu, lalu kurangkan premi awal untuk pembeli (tambahkan untuk penjual).</p>
<h4>Contoh &amp; latihan</h4><p>Saham K = Rp10.000, premi call c_0 = Rp800, premi put p_0 = Rp600. Jika S_T = Rp11.500: Long Call payoff Rp1.500, profit +Rp700 (Short Call profit -Rp700); Long Put payoff Rp0, profit -Rp600 (Short Put profit +Rp600). Latihan: Hitung profit Long Call dan Long Put bila S_T = Rp9.000. Kunci: Long Call = -Rp800 (hangus); Long Put = (10.000 - 9.000) - 600 = +Rp400.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan bunga pendanaan premi (dibahas lebih rinci pada profit vs payoff di Bab 2-3).</p>
<h4>Keterkaitan</h4><p>Menyiapkan verifikasi hasil zero-sum di Subbab D. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Melupakan premi awal saat menyatakan 'untung bersih' pembeli opsi.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat zero-sum antara pembeli dan penjual opsi pada payoff maupun laba bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan Profit_long + Profit_short = 0 untuk kontrak opsi yang sama.</p>
<h4>Poin bahasan</h4><p>Uji zero-sum: Long + Short = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Semua opsi yang diperdagangkan tidak menciptakan kekayaan baru; laba pembeli tepat sama dengan rugi penjual.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan angka profit posisi long dan short pada skenario yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Dari contoh Subbab C (S_T = Rp11.500): Call (+700) + (-700) = 0; Put (-600) + (+600) = 0. Latihan: Bila Long Call tercatat profit +Rp500 dan Short Call -Rp300, apa indikasinya? Kunci: Terjadi salah hitung premi atau salah tanda pada salah satu posisi.</p>
<h4>Batas Cakupan</h4><p>Audit aritmetika dasar opsi.</p>
<h4>Keterkaitan</h4><p>Menuju latihan hitung imbal hasil opsi di Subbab E. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menghitung rugi maksimum Long Call lebih besar dari premi yang dibayarkan.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan titik impas (breakeven point) untuk posisi Long Call dan Long Put.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung BEP Call = K + c_0 dan BEP Put = K - p_0.</p>
<h4>Poin bahasan</h4><p>Titik impas (breakeven) saat profit = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Long Call impas saat S_T = K + c_0; Long Put impas saat S_T = K - p_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan premi ke K untuk Call; kurangkan premi dari K untuk Put.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk K = Rp10.000, c_0 = Rp800, p_0 = Rp600: BEP Long Call = Rp10.800; BEP Long Put = Rp9.400. Jika S_T = Rp10.500, Long Call dieksekusi (payoff Rp500) namun masih rugi bersih Rp300 karena di bawah BEP Rp10.800. Latihan: Berapa BEP untuk Short Put dengan K = Rp10.000 dan p_0 = Rp600? Kunci: Sama, Rp9.400 (penjual mulai rugi bila S_T &lt; Rp9.400).</p>
<h4>Batas Cakupan</h4><p>Titik impas nominal tanpa nilai waktu uang premi.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan di Subbab F. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Mengira pembeli Call langsung untung bersih begitu S_T &gt; K tanpa melewati K + c_0.</p>
</details>
<details>
<summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memastikan ukuran lot kontrak (misal 1 kontrak = 100 saham) dan kecocokan harga pelaksanaan K saat menghitung total uang transaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengalikan nilai per saham dengan multiplier kontrak (100 saham/kontrak).</p>
<h4>Poin bahasan</h4><p>Multiplier kontrak standar bursa = 100 lembar saham.</p>
<h4>Definisi &amp; notasi</h4><p>Total nilai premi = c_0 x 100 x jumlah kontrak.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah harga dikutip 'per lembar saham' atau 'per kontrak penuh'.</p>
<h4>Contoh &amp; latihan</h4><p>Jika 1 kontrak call (100 saham) dikutip c_0 = USD 3,50/saham dengan K = USD 50, total biaya premi yang dibayar pembeli adalah 3,50 x 100 = USD 350 (bukan USD 3,50). Bila S_T = USD 56, payoff kontrak = (56 - 50) x 100 = USD 600 dan laba bersih = USD 250. Latihan: Hitung total laba untuk 5 kontrak tersebut. Kunci: 5 x USD 250 = USD 1.250.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 mengenai konvensi harga pelaksanaan dan ukuran kontrak.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju payoff opsi beli di Bab 2. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan harga per lembar dengan ukuran kontrak 100 saham.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Imbal hasil opsi beli saat jatuh tempo</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah fungsi payoff dan profil laba/rugi opsi beli (Call) Eropa saat jatuh tempo T untuk posisi pembeli (Long) dan penjual (Short).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung payoff Long Call = max(S_T - K, 0) dan Short Call = -max(S_T - K, 0) di lima titik harga akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak kurva berbentuk tekukan (kinked payoff) tepat di S_T = K.</p>
<h4>Poin bahasan</h4><p>C_T = max(S_T - K, 0); Profit_long = max(S_T - K, 0) - c_0.</p>
<h4>Definisi &amp; notasi</h4><p>Rugi maksimum Long Call terbatas (-c_0), laba maksimumnya tak terbatas. Sebaliknya, laba maksimum Short Call terbatas (+c_0), rugi maksimumnya tak terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua titik di bawah K, tepat di K, dan dua titik di atas K.</p>
<h4>Contoh &amp; latihan</h4><p>Opsi beli K = Rp50.000, premi c_0 = Rp3.000. S_T = 40.000: payoff 0, profit -3.000. S_T = 50.000: payoff 0, profit -3.000. S_T = 53.000: payoff 3.000, profit 0 (impas). S_T = 60.000: payoff 10.000, profit +7.000. S_T = 70.000: payoff 20.000, profit +17.000. Latihan: Berapa rugi Short Call pada S_T = Rp70.000? Kunci: -Rp17.000.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada opsi beli Eropa atas saham tanpa dividen.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju pemeriksaan hasil titik impas di Subbab B. Sumber: Hull (2022), Ch. 10 &amp; Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menggambar payoff Long Call menembus ke bawah sumbu nol saat S_T &lt; K.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji dua fakta penting pada grafik profit Call: kemiringan 0 di kiri K, kemiringan +1 di kanan K (untuk long), dan titik potong sumbu X di K + c_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi nilai profit di sembarang titik dengan aturan kemiringan 1:1 di atas K.</p>
<h4>Poin bahasan</h4><p>Slope = 0 (S_T &lt; K) dan slope = +1 (S_T &gt; K) untuk Long Call.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap kenaikan Rp1.000 di atas BEP menambah profit Long Call tepat Rp1.000.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil selisih (S_T - BEP) ketika S_T &gt; K sebagai uji cepat profit.</p>
<h4>Contoh &amp; latihan</h4><p>Dari contoh Subbab A (BEP = Rp53.000): pada S_T = Rp60.000, profit = 60.000 - 53.000 = +Rp7.000 (cocok!). Pada S_T = Rp51.000 (&lt; BEP namun &gt; K), profit = 51.000 - 53.000 = -Rp2.000. Latihan: Berapa profit Long Call pada S_T = Rp51.000? Kunci: Payoff Rp1.000 - premi Rp3.000 = -Rp2.000.</p>
<h4>Batas Cakupan</h4><p>Verifikasi geometris profil opsi beli.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan ekonomi opsi beli di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Mengira opsi tidak pernah dieksekusi bila K &lt; S_T &lt; K + c_0 (padahal tetap dieksekusi untuk memangkas rugi premi!).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan alasan mengapa pemegang Call tetap mengeksekusi saat K &lt; S_T &lt; BEP: menerima Rp1.000 payoff lebih baik daripada Rp0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan 'keputusan eksekusi optimal' (S_T &gt; K) dari 'profit bersih positif' (S_T &gt; K + c_0).</p>
<h4>Poin bahasan</h4><p>Aturan eksekusi: exercise jika S_T &gt; K (karena premi adalah sunk cost saat T).</p>
<h4>Definisi &amp; notasi</h4><p>Premi c_0 yang sudah dibayar di t = 0 tidak memengaruhi keputusan eksekusi di t = T.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan dua pilihan di t = T: eksekusi dapat (S_T - K) vs hangus dapat 0.</p>
<h4>Contoh &amp; latihan</h4><p>Jika K = Rp50.000, c_0 = Rp3.000, dan S_T = Rp51.000: membiarkan hangus memberi rugi penuh -Rp3.000, sedangkan mengeksekusi memberi payoff Rp1.000 sehingga rugi mengecil menjadi -Rp2.000. Latihan: Kapan pemegang Call tepat indiferen antara eksekusi dan hangus? Kunci: Saat S_T = K.</p>
<h4>Batas Cakupan</h4><p>Prinsip rasionalitas ekonomi biaya hangus (sunk cost).</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan rumus ringkas Bab 2 di Subbab D. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Membiarkan opsi Call in-the-money hangus hanya karena S_T belum melewati BEP.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum rumus payoff, profit, rugi maksimum, laba maksimum, dan BEP untuk Long Call dan Short Call.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki tabel referensi cepat profil opsi beli.</p>
<h4>Poin bahasan</h4><p>Ringkasan 4 metrik: Payoff, Profit, Max Loss/Gain, BEP.</p>
<h4>Definisi &amp; notasi</h4><p>Long Call: rugi maks = c_0, laba maks = tak terbatas; Short Call: laba maks = c_0, rugi maks = tak terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>Salin tabel ringkas 2 baris (Long vs Short Call).</p>
<h4>Contoh &amp; latihan</h4><p>Long Call: BEP = K + c_0, max loss = c_0; Short Call: BEP = K + c_0, max gain = c_0. Latihan: Jika saham naik ke Rp150.000 dari K = Rp50.000 (c_0 = Rp3.000), berapa rugi Short Call? Kunci: -Rp97.000 per saham.</p>
<h4>Batas Cakupan</h4><p>Konsolidasi konsep Bab 2.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek harga pelaksanaan di Subbab E. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menuliskan laba maksimum Short Call sebagai tak terbatas.</p>
</details>
<details>
<summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua opsi beli dengan saham sama tetapi strike berbeda (K_1 &lt; K_2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa Call dengan K lebih rendah selalu memiliki payoff &gt;= Call dengan K lebih tinggi.</p>
<h4>Poin bahasan</h4><p>Monotonisitas terhadap strike: K_1 &lt; K_2 =&gt; c(K_1) &gt;= c(K_2).</p>
<h4>Definisi &amp; notasi</h4><p>Hak membeli di harga lebih murah (K_1) selalu minimal sama berharganya dengan hak membeli di harga lebih mahal (K_2).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji nilai max(S_T - K_1, 0) vs max(S_T - K_2, 0) di semua rentang S_T.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S_T = Rp60.000, Call K_1 = Rp50.000 memberi payoff Rp10.000, sedangkan Call K_2 = Rp55.000 memberi payoff Rp5.000. Oleh karena itu, premi c(50.000) wajib lebih mahal daripada c(55.000). Latihan: Berapa selisih maksimum harga dua opsi beli c(K_1) - c(K_2)? Kunci: Tidak boleh melebihi PV(K_2 - K_1).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju payoff opsi jual di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju payoff opsi jual Bab 3. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Menyangka Call dengan strike lebih tinggi (K_2) lebih mahal karena nilainya terlihat lebih besar.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Imbal hasil opsi jual saat jatuh tempo</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membedah profil payoff dan profit opsi jual (Put) Eropa saat jatuh tempo T serta peran proteksi penurunan harga (downside protection).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung payoff Long Put = max(K - S_T, 0) dan Short Put = -max(K - S_T, 0) di lima titik harga akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan kurva payoff opsi jual untuk S_T dari 0 hingga di atas K.</p>
<h4>Poin bahasan</h4><p>P_T = max(K - S_T, 0); Profit_long = max(K - S_T, 0) - p_0.</p>
<h4>Definisi &amp; notasi</h4><p>Laba maksimum Long Put tercapai saat S_T = 0, yaitu K - p_0 (karena harga saham tak bisa negatif).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung K - S_T; jika negatif ganti menjadi 0; lalu sesuaikan dengan premi p_0.</p>
<h4>Contoh &amp; latihan</h4><p>Opsi jual K = Rp50.000, premi p_0 = Rp2.500. S_T = 0: payoff 50.000, profit +47.500. S_T = 40.000: payoff 10.000, profit +7.500. S_T = 47.500: payoff 2.500, profit 0 (BEP). S_T = 50.000: payoff 0, profit -2.500. S_T = 60.000: payoff 0, profit -2.500. Latihan: Berapa rugi maksimum Short Put? Kunci: -Rp47.500 per saham (saat S_T = 0).</p>
<h4>Batas Cakupan</h4><p>Fokus pada opsi jual Eropa atas saham tanpa dividen.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju pemeriksaan hasil dan BEP di Subbab B. Sumber: Hull (2022), Ch. 10 &amp; Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Mengatakan laba maksimum Long Put adalah tak terbatas.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi aturan kemiringan Put: slope = -1 di kiri K dan slope = 0 di kanan K (untuk Long Put).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek cepat profit Put di bawah K melalui selisih (BEP - S_T).</p>
<h4>Poin bahasan</h4><p>Slope = -1 (S_T &lt; K) dan slope = 0 (S_T &gt; K).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk S_T &lt; K, profit Long Put = BEP - S_T = (K - p_0) - S_T.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pada S_T = 40.000 dan S_T = 49.000.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan BEP = Rp47.500: pada S_T = Rp40.000, profit = 47.500 - 40.000 = +Rp7.500 (cocok!). Pada S_T = Rp49.000 (antara BEP dan K), profit = 47.500 - 49.000 = -Rp1.500 (masih dieksekusi untuk dapat payoff Rp1.000!). Latihan: Berapa profit Short Put pada S_T = Rp49.000? Kunci: +Rp1.500.</p>
<h4>Batas Cakupan</h4><p>Verifikasi geometris profil opsi jual.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan ekonomi opsi jual di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Mengira Long Put untung tak terbatas seperti Long Call.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan peran opsi jual sebagai asuransi portofolio (protective put): mengunci lantai harga jual minimum di K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan saham + long put untuk membentuk payoff lantai minimum K.</p>
<h4>Poin bahasan</h4><p>Protective put = S_T + max(K - S_T, 0) = max(S_T, K).</p>
<h4>Definisi &amp; notasi</h4><p>Biaya asuransi adalah premi p_0; bila saham anjlok, total kekayaan tetap minimal K (sebelum premi).</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan nilai saham S_T dan payoff put pada kondisi jatuh (S_T &lt; K) serta naik (S_T &gt; K).</p>
<h4>Contoh &amp; latihan</h4><p>Investor memegang 1 saham (S_0 = Rp50.000) dan membeli put K = Rp45.000 (p_0 = Rp1.500). Bila saham ambruk ke Rp30.000, saham Rp30.000 + payoff put Rp15.000 = Rp45.000 (lantai terlindungi!). Bila saham naik ke Rp65.000, put hangus dan nilai saham penuh Rp65.000 tetap dinikmati. Latihan: Berapa laba bersih bila saham di Rp65.000? Kunci: 65.000 - 50.000 - 1.500 = +Rp13.500.</p>
<h4>Batas Cakupan</h4><p>Konsep dasar proteksi portofolio dengan opsi jual.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan rumus ringkas Bab 3 di Subbab D. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Mengira membeli put menghilangkan keuntungan saat harga saham naik.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum tabel perbandingan simetris Call vs Put (payoff, BEP, max loss, max gain).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan keempat posisi opsi secara cepat tanpa tertukar rumus.</p>
<h4>Poin bahasan</h4><p>Tabel 4 posisi: Long/Short Call, Long/Short Put.</p>
<h4>Definisi &amp; notasi</h4><p>Call untung saat naik; Put untung saat turun; pembeli membayar premi dengan rugi terbatas; penjual menerima premi dengan laba terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat baris demi baris dengan penekanan pada rumus max gain/loss.</p>
<h4>Contoh &amp; latihan</h4><p>Long Put: BEP = K - p_0, max loss = p_0, max gain = K - p_0. Short Put: BEP = K - p_0, max gain = p_0, max loss = K - p_0. Latihan: Posisi mana yang cocok bagi penjual yang ingin membatasi rugi maksimal? Kunci: Posisi pembeli opsi (Long Call atau Long Put), bukan posisi penjual telanjang (naked short).</p>
<h4>Batas Cakupan</h4><p>Ringkasan akhir Bab 3.</p>
<h4>Keterkaitan</h4><p>Menuju latihan hitung opsi jual di Subbab E. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menukar rumus BEP Call (K + c_0) dan BEP Put (K - p_0).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih perbandingan membeli saham langsung vs Short Put pada harga K yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat bahwa Short Put memberikan diskon premi p_0 saat harga turun, namun kehilangan potensi naik di atas K.</p>
<h4>Poin bahasan</h4><p>Bandingkan profit Short Put vs beli saham di S_0 = K.</p>
<h4>Definisi &amp; notasi</h4><p>Saat S_T &lt; K, Short Put selalu lebih baik Rp p_0 dibanding beli saham di K; saat S_T &gt; K, saham menang.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung profit keduanya pada S_T = 40.000, 50.000, dan 60.000.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan S_0 = K = Rp50.000, p_0 = Rp2.500: pada S_T = 40.000, saham rugi -10.000 vs Short Put rugi -7.500. Pada S_T = 60.000, saham untung +10.000 vs Short Put hanya +2.500. Latihan: Pada harga akhir berapa profit kedua strategi tepat sama? Kunci: S_T = 50.000 + 2.500 = Rp52.500.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju dekomposisi premi dan nilai intrinsik di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju premi opsi dan nilai intrinsik Bab 4. Sumber: Hull (2022), Ch. 10 &amp; Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menganggap Short Put sebagai strategi bebas risiko saat pasar bullish.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Premi opsi dan nilai intrinsik</h2></summary>
<p><strong>Catatan:</strong> Bab 4 menguraikan dekomposisi harga pasar opsi sebelum jatuh tempo menjadi nilai intrinsik (intrinsic value) dan nilai waktu (time value).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memisahkan premi opsi menjadi Nilai Intrinsik + Nilai Waktu pada call dan put.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kedua komponen secara eksak dari S_0, K, dan premi pasar.</p>
<h4>Poin bahasan</h4><p>Premi = Nilai Intrinsik + Nilai Waktu. IV_call = max(S_0 - K, 0); IV_put = max(K - S_0, 0).</p>
<h4>Definisi &amp; notasi</h4><p>Nilai intrinsik selalu &gt;= 0. Nilai waktu = Premi - Nilai Intrinsik (selalu &gt;= 0 pada opsi Amerika, dan umumnya &gt; 0 pada opsi Eropa sebelum T).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai intrinsik dahulu, lalu kurangkan dari harga premi pasar untuk memperoleh nilai waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp52.000. Call K = Rp50.000 diperdagangkan di premi c_0 = Rp4.200. Nilai intrinsik = max(52.000 - 50.000, 0) = Rp2.000. Nilai waktu = 4.200 - 2.000 = Rp2.200. Put K = Rp50.000 di premi p_0 = Rp1.600: nilai intrinsik = Rp0, seluruh Rp1.600 adalah nilai waktu! Latihan: Hitung IV dan TV untuk Put K = Rp55.000 bila S_0 = Rp52.000 dan p_0 = Rp4.100. Kunci: IV = Rp3.000, TV = Rp1.100.</p>
<h4>Batas Cakupan</h4><p>Pembedaan komponen nilai saat t &lt; T.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju pemeriksaan sifat nilai waktu di Subbab B. Sumber: Hull (2022), Ch. 10 &amp; Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira nilai intrinsik bisa bernilai negatif ketika opsi out-of-the-money.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa pada saat jatuh tempo (T = 0), nilai waktu meluruh tepat menjadi nol (time decay / theta).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa nilai waktu paling besar pada opsi at-the-money (S_0 ≈ K).</p>
<h4>Poin bahasan</h4><p>Peluruhan nilai waktu (time decay).</p>
<h4>Definisi &amp; notasi</h4><p>Semakin dekat ke jatuh tempo, peluang saham berbalik arah mengecil sehingga nilai waktu -&gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek: saat t -&gt; T, apakah Premi -&gt; Nilai Intrinsik?</p>
<h4>Contoh &amp; latihan</h4><p>Pada hari jatuh tempo dengan S_T = Rp52.000, Call K = Rp50.000 hanya bernilai tepat Rp2.000 (TV = 0), dan Put K = Rp50.000 bernilai tepat Rp0 (TV = 0). Latihan: Opsi mana yang umumnya memiliki nilai waktu paling besar untuk tenor sama: K = 30.000, K = 52.000, atau K = 80.000 (saat S_0 = 52.000)? Kunci: K = 52.000 (at-the-money), karena ketidakpastian berakhir ITM/OTM paling tinggi.</p>
<h4>Batas Cakupan</h4><p>Perilaku nilai waktu lintas uangness dan sisa tenor.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan nilai waktu dengan volatilitas di Subbab C. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menyangka opsi deep in-the-money memiliki nilai waktu terbesar.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa nilai waktu mencerminkan kompensasi atas ketidakpastian (volatilitas), sisa waktu, dan efek suku bunga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebutkan apakah nilai waktu opsi Eropa dalam kondisi khusus (deep ITM put) bisa sedikit negatif.</p>
<h4>Poin bahasan</h4><p>Pengecualian Eropa: deep ITM put Eropa dapat diperdagangkan di bawah K - S_0.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk put Eropa deep ITM dengan suku bunga tinggi, PV(K) - S_0 &lt; K - S_0 sehingga premi bisa sedikit di bawah nilai intrinsik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai put Eropa terhadap batas bawah PV(K) - S_0 (dibahas penuh di Bab 6).</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp10.000, Put Eropa K = Rp50.000, r = 10% kontinu, T = 1 tahun. Batas bawah Eropa = 50.000 e^{-0,10} - 10.000 = 45.242 - 10.000 = Rp35.242, di bawah nilai intrinsik Rp40.000! Latihan: Apakah hal ini bisa terjadi pada put Amerika? Kunci: Tidak, karena put Amerika boleh langsung dieksekusi sekarang untuk menerima Rp40.000.</p>
<h4>Batas Cakupan</h4><p>Nuansa penting perbedaan opsi Eropa dan Amerika.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan dekomposisi premi di Subbab D. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengatakan nilai waktu opsi put Eropa mustahil negatif dalam keadaan apa pun.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel pemisahan IV dan TV untuk tiga opsi berbeda strike dalam satu rantai opsi (option chain).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca option chain dengan cepat untuk melihat bagian mana yang berisiko tergerus waktu.</p>
<h4>Poin bahasan</h4><p>Kolom: Strike K | Premi | IV | TV | % TV.</p>
<h4>Definisi &amp; notasi</h4><p>Persentase nilai waktu menunjukkan seberapa besar porsi premi yang murni bergantung pada volatilitas dan waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung % TV = (TV / Premi) x 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Saat S_0 = Rp52.000: Call K=45.000 (Premi 8.000, IV 7.000, TV 1.000, 12,5%); Call K=52.000 (Premi 2.800, IV 0, TV 2.800, 100%); Call K=58.000 (Premi 800, IV 0, TV 800, 100%). Latihan: Opsi mana yang paling cepat kehilangan persentase nilainya jika saham diam saja? Kunci: K = 52.000 dan K = 58.000 (100% nilai waktu).</p>
<h4>Batas Cakupan</h4><p>Aplikasi pembacaan rantai opsi nyata.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung IV &amp; TV di Subbab E. Sumber: McDonald (2022), Ch. 2 &amp; Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Memilih opsi hanya karena nominal preminya murah (Rp800) tanpa sadar 100% adalah nilai waktu.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih perbandingan membeli Call K = 45.000 (rendah TV) vs Call K = 58.000 (tinggi TV) jika harga saham diam di S_T = 52.000.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung persentase kerugian modal pada kedua opsi saat saham tidak bergerak.</p>
<h4>Poin bahasan</h4><p>Dampak time decay terhadap modal.</p>
<h4>Definisi &amp; notasi</h4><p>Rugi jika S_T = S_0 tepat sama dengan besarnya nilai waktu (TV) yang dibayarkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung profit = IV_akhir - Premi_awal pada S_T = 52.000.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data Subbab D (S_T = 52.000): Call K=45.000 rugi Rp1.000 (12,5% dari modal Rp8.000). Call K=58.000 rugi Rp800 (100% dari modal Rp800!). Latihan: Bila saham naik ke Rp60.000, mana yang memberi persentase imbal hasil (ROI) lebih tinggi? Kunci: Call K=58.000 (payoff Rp2.000 dari modal Rp800 =&gt; ROI +150%), vs K=45.000 (payoff Rp15.000 dari modal Rp8.000 =&gt; ROI +87,5%).</p>
<h4>Batas Cakupan</h4><p>Trade-off leverage vs peluruhan waktu.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan penutup Bab 4 di Subbab F. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Membandingkan laba rupiah absolut tanpa melihat perbedaan modal awal premi.</p>
</details>
<details>
<summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memastikan perbedaan posisi K terhadap S_0 tidak dibalik saat menghitung nilai intrinsik Call vs Put.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji cepat: Call punya IV &gt; 0 bila S_0 &gt; K; Put punya IV &gt; 0 bila K &gt; S_0.</p>
<h4>Poin bahasan</h4><p>IV_call = max(S_0 - K, 0); IV_put = max(K - S_0, 0).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk satu nilai K yang sama (kecuali tepat S_0 = K), mustahil Call dan Put sama-sama memiliki nilai intrinsik positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda S_0 - K: positif berarti hanya Call ber-IV &gt; 0; negatif berarti hanya Put ber-IV &gt; 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S_0 = Rp52.000 dan K = Rp50.000: S_0 - K = +Rp2.000 =&gt; Call IV = Rp2.000, Put IV = Rp0. Latihan: Jika ada yang menulis Call IV = Rp0 dan Put IV = Rp2.000 pada S_0 = 52.000, K = 50.000, apa kesalahannya? Kunci: Rumus Call dan Put tertukar.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju istilah ITM/ATM/OTM di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju opsi di dalam dan di luar nilai Bab 5. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai intrinsik positif pada Call dan Put di strike yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Opsi di dalam dan di luar nilai</h2></summary>
<p><strong>Catatan:</strong> Bab 5 meresmikan klasifikasi moneyness opsi: in-the-money (ITM), at-the-money (ATM), dan out-of-the-money (OTM) berdasarkan hubungan S_t dan K.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Mengelompokkan satu rantai opsi berisi 5 strike berbeda ke kategori ITM, ATM, dan OTM untuk Call maupun Put.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan moneyness seketika dari pasangan (S_t, K).</p>
<h4>Poin bahasan</h4><p>Call: ITM (S &gt; K), ATM (S = K), OTM (S &lt; K). Put: ITM (S &lt; K), ATM (S = K), OTM (S &gt; K).</p>
<h4>Definisi &amp; notasi</h4><p>Kebalikan simetris: jika Call pada strike K sedang ITM, maka Put pada strike K yang sama sedang OTM.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis nilai S_t di tengah daftar K, lalu beri label ITM/ATM/OTM untuk kedua sisi Call dan Put.</p>
<h4>Contoh &amp; latihan</h4><p>Misal S_t = Rp10.000. K = 9.000: Call ITM, Put OTM. K = 10.000: Call ATM, Put ATM. K = 11.000: Call OTM, Put ITM. Latihan: Bila saham naik menjadi Rp11.500, bagaimana status Put K = 11.000? Kunci: Berubah dari ITM menjadi OTM.</p>
<h4>Batas Cakupan</h4><p>Konvensi klasifikasi moneyness spot (S vs K).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju pemeriksaan makna ITM vs profit di Subbab B. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Mengira Call ITM berarti pembeli opsi pasti mencetak laba bersih.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membedakan status in-the-money (payoff &gt; 0 jika dieksekusi sekarang) dari menguntungkan secara bersih (payoff &gt; premi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji kasus opsi yang ITM namun masih merugi bersih.</p>
<h4>Poin bahasan</h4><p>ITM berarti S_T &gt; K (call), bukan S_T &gt; K + c_0.</p>
<h4>Definisi &amp; notasi</h4><p>Seseorang bisa memegang Call ITM dengan nilai intrinsik Rp500 tetapi rugi bersih -Rp1.000 bila premi awalnya Rp1.500.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan payoff dengan premi awal untuk menilai profit, bukan hanya dengan K.</p>
<h4>Contoh &amp; latihan</h4><p>Call K = Rp10.000, premi c_0 = Rp1.500. Saat S_T = Rp10.500, statusnya ITM (IV = Rp500), tetapi profit bersih = 500 - 1.500 = -Rp1.000. Latihan: Berapa nilai S_T agar Call tersebut ITM sekaligus tepat impas? Kunci: Rp11.500.</p>
<h4>Batas Cakupan</h4><p>Menghilangkan salah tafsir paling umum pada istilah moneyness.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pemilihan strike di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menyamakan kata 'in-the-money' dengan 'sudah profit'.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum karakteristik tiga kategori moneyness dari segi peluang berakhir ITM, besarnya premi, dan sensitivitas harga (intuisi delta).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih kategori moneyness yang cocok untuk tujuan proteksi konservatif vs spekulasi agresif.</p>
<h4>Poin bahasan</h4><p>ITM (premi mahal, delta tinggi), ATM (seimbang, TV puncak), OTM (premi murah, risiko hangus tinggi).</p>
<h4>Definisi &amp; notasi</h4><p>Semakin dalam opsi OTM, semakin murah preminya tetapi semakin tinggi probabilitas berakhir bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan tiga baris perbandingan ringkas ITM / ATM / OTM.</p>
<h4>Contoh &amp; latihan</h4><p>Investor konservatif yang ingin mengganti pembelian saham memilih Call deep ITM (delta ~ 0,8-0,9), sedangkan hedger beranggaran kecil memilih Put OTM sebagai asuransi bencana (hanya bayar bila jatuh tajam). Latihan: Opsi mana yang paling berpeluang hangus tanpa nilai saat jatuh tempo? Kunci: Opsi OTM.</p>
<h4>Batas Cakupan</h4><p>Panduan kualitatif pemilihan moneyness.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan rantai opsi di Subbab D. Sumber: Hull (2022), Ch. 10 &amp; Ch. 19.</p>
<h4>Kesalahan umum</h4><p>Membeli opsi deep OTM karena tampak 'murah' tanpa memperhitungkan rendahnya peluang profit.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat rasio uangness (S/K untuk call, K/S untuk put) dalam tabel pemantauan posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengukur seberapa jauh opsi berada di dalam atau di luar nilai dalam satuan persen.</p>
<h4>Poin bahasan</h4><p>Persentase moneyness = (S - K)/K x 100%.</p>
<h4>Definisi &amp; notasi</h4><p>Mengukur jarak dalam persen memudahkan perbandingan antar-saham dengan harga nominal berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (S - K)/K untuk tiap baris strike.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S = Rp10.000: Call K = 9.000 (+11,1% ITM); Call K = 10.000 (0% ATM); Call K = 11.000 (-9,1% OTM). Latihan: Jika saham lain berharga Rp50.000 dengan Call K = Rp55.000, mana yang lebih jauh OTM secara persentase? Kunci: (50.000-55.000)/55.000 = -9,1% (jaraknya identik!).</p>
<h4>Batas Cakupan</h4><p>Standarisasi perbandingan antar-aset.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek harga pelaksanaan di Subbab E. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Membandingkan jarak rupiah absolut Rp1.000 pada saham Rp10.000 vs saham Rp100.000.</p>
</details>
<details>
<summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa opsi ATM tidak selalu memiliki nilai Call = Put di pasar nyata (karena efek suku bunga forward F_0 vs S_0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan ATM-spot (K = S_0) dari ATM-forward (K = F_0).</p>
<h4>Poin bahasan</h4><p>ATM-spot (K = S_0) vs ATM-forward (K = F_0).</p>
<h4>Definisi &amp; notasi</h4><p>Karena paritas put-call (Bab 7), harga Call dan Put Eropa baru tepat sama ketika K = F_0 = S_0 e^{rT}, bukan ketika K = S_0!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: bila r &gt; 0 dan q = 0, Call pada K = S_0 sedikit lebih mahal daripada Put pada K = S_0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S_0 = Rp10.000, r = 8%, T = 1 tahun, F_0 = Rp10.833. Jika K = Rp10.000 (ATM-spot), Call selalu lebih mahal dari Put sebesar S_0 - K e^{-rT} = 10.000 - 9.231 = Rp769! Latihan: Pada strike berapa Call Eropa tepat sama harganya dengan Put Eropa? Kunci: K = F_0 = Rp10.833 (ATM-forward).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju batas harga opsi tanpa arbitrase di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju batas harga opsi Bab 6. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira Call dan Put pada strike K = S_0 wajib berharga sama persis.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Batas harga opsi</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menurunkan batas atas dan batas bawah harga opsi Eropa tanpa arbitrase (sebelum memerlukan model Black-Scholes atau binomial).</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung batas atas dan batas bawah untuk Call dan Put Eropa pada saham tanpa dividen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rentang harga sah: max(S_0 - K e^{-rT}, 0) &lt;= c_0 &lt;= S_0 dan max(K e^{-rT} - S_0, 0) &lt;= p_0 &lt;= K e^{-rT}.</p>
<h4>Poin bahasan</h4><p>c_min = max(S_0 - K e^{-rT}, 0); p_min = max(K e^{-rT} - S_0, 0).</p>
<h4>Definisi &amp; notasi</h4><p>Call tidak pernah lebih mahal dari harga sahamnya (S_0). Put Eropa tidak pernah lebih mahal dari PV(K).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung PV(K) = K e^{-rT} terlebih dahulu, lalu evaluasi batas bawah dan atas.</p>
<h4>Contoh &amp; latihan</h4><p>Saham tanpa dividen S_0 = Rp100.000, K = Rp90.000, r = 8% kontinu, T = 1 tahun. PV(K) = 90.000 e^{-0,08} = Rp83.080. Batas Call: [100.000 - 83.080, 100.000] = [Rp16.920, Rp100.000]. Batas Put: [0, Rp83.080]. Latihan: Bila saham S_0 = Rp75.000 (di bawah PV(K)), berapa batas bawah Put Eropa? Kunci: max(83.080 - 75.000, 0) = Rp8.080.</p>
<h4>Batas Cakupan</h4><p>Batas harga ketat opsi Eropa tanpa dividen.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pembuktian arbitrase jika batas dilanggar di Subbab B. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira batas bawah Call Eropa adalah max(S_0 - K, 0) tanpa mendiskontokan K.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membuktikan strategi arbitrase sederhana ketika harga Call pasar jatuh di bawah batas bawah S_0 - K e^{-rT}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun transaksi beli Call + short saham + tabung PV(K) untuk mengunci laba bebas risiko.</p>
<h4>Poin bahasan</h4><p>Arbitrase pelanggaran batas bawah Call: long call + short stock.</p>
<h4>Definisi &amp; notasi</h4><p>Jika c_pasar &lt; S_0 - K e^{-rT}, arbitraseur mengantongi selisih (S_0 - K e^{-rT}) - c_pasar di t = 0 tanpa risiko di t = T.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa arus kas di t = 0 (positif) dan payoff di t = T (selalu &gt;= 0).</p>
<h4>Contoh &amp; latihan</h4><p>Pada data Subbab A (c_min = Rp16.920), misal c_pasar = Rp15.000. Di t = 0: beli Call (-15.000), short 1 saham (+100.000), sisihkan Rp83.080 ke deposito 8% =&gt; laba kas langsung = +Rp1.920 di t = 0! Di t = T, deposito menjadi Rp90.000: bila S_T &gt; 90.000, eksekusi Call pakai Rp90.000 untuk tutup short (net 0); bila S_T &lt;= 90.000, beli spot pakai &lt;= Rp90.000 (sisa untung!). Latihan: Apa yang terjadi bila c_pasar &gt; S_0? Kunci: Jual Call dan beli saham; untung langsung c_pasar - S_0 &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Bukti tanpa arbitrase batas bawah opsi.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan batas dengan opsi Amerika di Subbab C. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Lupa mendepositokan PV(K) untuk membayar harga pelaksanaan K saat jatuh tempo.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menarik konsekuensi terkenal dari batas bawah Call: tidak pernah optimal mengeksekusi dini Call Amerika pada saham tanpa dividen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa C_amer &gt;= c_eropa &gt;= S_0 - K e^{-rT} &gt; S_0 - K.</p>
<h4>Poin bahasan</h4><p>Teorema eksekusi dini Call tanpa dividen.</p>
<h4>Definisi &amp; notasi</h4><p>Jika dieksekusi dini hanya dapat S_0 - K, sedangkan jika dijual di pasar bernilai minimal S_0 - K e^{-rT} (lebih besar!).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai intrinsik (S_0 - K) terhadap batas bawah Eropa (S_0 - K e^{-rT}).</p>
<h4>Contoh &amp; latihan</h4><p>Pada data Subbab A (S_0 = 100.000, K = 90.000, PV(K) = 83.080): eksekusi dini hanya menghasilkan Rp10.000, sementara menjual opsi di pasar minimal menghasilkan Rp16.920 (rugi Rp6.920 bila eksekusi dini!). Latihan: Apakah teorema ini tetap berlaku jika saham membayar dividen besar? Kunci: Tidak; tepat sebelum ex-dividend besar, eksekusi dini Call Amerika bisa menjadi optimal.</p>
<h4>Batas Cakupan</h4><p>Implikasi besar bagi harga opsi Amerika vs Eropa.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan batas dengan dividen di Subbab D. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengeksekusi dini Call Amerika pada saham tanpa dividen untuk 'mengamankan untung'.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Memperluas rumus batas bawah opsi Eropa untuk saham yang membayar dividen tunai pasti dengan nilai sekarang I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti S_0 dengan (S_0 - I) pada kedua batas bawah.</p>
<h4>Poin bahasan</h4><p>c_min = max(S_0 - I - K e^{-rT}, 0); p_min = max(K e^{-rT} - (S_0 - I), 0).</p>
<h4>Definisi &amp; notasi</h4><p>Dividen menurunkan nilai Call dan menaikkan nilai Put karena saham turun sebesar dividen saat ex-dividend.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung I = PV(dividen sebelum T), lalu substitusi S_0 -&gt; S_0 - I.</p>
<h4>Contoh &amp; latihan</h4><p>Jika saham S_0 = Rp100.000 (K = 90.000, PV(K) = 83.080) membayar dividen dengan PV I = Rp4.000 sebelum T, maka batas bawah Call turun menjadi 100.000 - 4.000 - 83.080 = Rp12.920. Latihan: Berapa batas atas Call dengan dividen? Kunci: Tetap S_0 (atau lebih ketat S_0 - I untuk opsi Eropa).</p>
<h4>Batas Cakupan</h4><p>Penyesuaian batas harga untuk aset berdividen.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung batas harga di Subbab E. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menambahkan PV dividen I ke S_0 alih-alih mengurangkannya.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih identifikasi pelanggaran batas bawah pada Put Eropa (p_pasar &lt; K e^{-rT} - S_0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun strategi arbitrase long put + long stock + pinjam PV(K).</p>
<h4>Poin bahasan</h4><p>Arbitrase Put di bawah batas bawah.</p>
<h4>Definisi &amp; notasi</h4><p>Jika p_pasar &lt; PV(K) - S_0, laba bebas risiko di t = 0 adalah (PV(K) - S_0) - p_pasar.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan p_pasar terhadap K e^{-rT} - S_0.</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = Rp70.000, K = Rp90.000, PV(K) = Rp83.080 =&gt; p_min = Rp13.080. Jika pasar menjual Put hanya Rp11.000: beli Put (-11.000), beli saham (-70.000), pinjam Rp83.080 =&gt; sisa kas langsung = +Rp2.080! Di t = T, utang jadi Rp90.000: bila S_T &lt; 90.000, jual saham via Put dapat Rp90.000 (lunas); bila S_T &gt;= 90.000, jual di pasar &gt;= Rp90.000 (sisa untung!). Latihan: Apakah strategi ini berisiko bila saham jatuh ke Rp0? Kunci: Tidak; hak Put tetap menjamin penerimaan Rp90.000 untuk melunasi utang.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju paritas put-call di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju paritas put-call Bab 7. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira batas bawah Put Eropa adalah K - S_0 sehingga memicu arbitrase yang meleset.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Paritas put-call</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membahas salah satu persamaan terpenting dalam keuangan derivatif: paritas put-call untuk opsi Eropa pada strike K dan jatuh tempo T yang sama.</p>
<details>
<summary><h3>A. Hubungan opsi beli jual dan aset dasar</h3></summary>
<p><strong>Catatan:</strong> Memahami persamaan paritas put-call: c + K e^{-rT} = p + S_0 (aset tanpa dividen).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan harga salah satu dari empat instrumen (c, p, S_0, atau obligasi PV(K)) dari tiga lainnya.</p>
<h4>Poin bahasan</h4><p>Fiduciary call (c + K e^{-rT}) dan protective put (p + S_0).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk opsi Eropa tanpa dividen pada K dan T identik: c + K e^{-rT} = p + S_0. Dengan dividen PV=I: c + I + K e^{-rT} = p + S_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kedua opsi bertipe Eropa, beraset dasar sama, strike K sama, dan jatuh tempo T sama.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui S_0 = Rp100.000, K = Rp100.000, T = 1 tahun, r = 6% kontinu, harga call c = Rp11.000. PV(K) = 100.000 e^{-0,06} = Rp94.176,45. Maka harga put teoretis p = c + PV(K) - S_0 = 11.000 + 94.176,45 - 100.000 = Rp5.176,45. Latihan: Bila harga call naik Rp1.000 (S_0, K, r, T tetap), berapa kenaikan harga put menurut paritas? Kunci: Tepat Rp1.000 juga.</p>
<h4>Batas Cakupan</h4><p>Berlaku eksak hanya untuk opsi Eropa (pada Amerika berubah menjadi pertidaksamaan).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju contoh kasus lengkap dengan dividen di Subbab B. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Menerapkan persamaan paritas put-call pada sepasang opsi dengan strike K atau tanggal T berbeda.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung harga put Eropa dari call pada saham berdividen memakai c + K e^{-rT} = p + S_0 - I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan paritas untuk dividen tunai I atau dividend yield kontinu q.</p>
<h4>Poin bahasan</h4><p>Dengan I: c - p = S_0 - I - K e^{-rT}. Dengan q: c - p = S_0 e^{-qT} - K e^{-rT}.</p>
<h4>Definisi &amp; notasi</h4><p>Perhatikan bahwa sisi kanan c - p persis sama dengan nilai kontrak forward f_0 = S_0 - I - K e^{-rT}!</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi I atau q ke sisi kanan untuk memperoleh c - p lalu selesaikan untuk variabel yang dicari.</p>
<h4>Contoh &amp; latihan</h4><p>Melanjutkan data Subbab A (S_0 = 100.000, K = 100.000, PV(K) = 94.176,45, c = Rp9.000) dengan dividen PV I = Rp3.000. Maka p = 9.000 + 94.176,45 - (100.000 - 3.000) = Rp6.176,45. Latihan: Verifikasi c - p terhadap f_0. Kunci: c - p = 9.000 - 6.176,45 = Rp2.823,55; f_0 = 97.000 - 94.176,45 = Rp2.823,55 (identik!).</p>
<h4>Batas Cakupan</h4><p>Koneksi mendalam antara paritas put-call dan kontrak forward (Buku 25).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan nilai saat K = F_0 di Subbab C. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menambahkan I ke sisi kanan (S_0 + I) alih-alih mengurangkannya.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji paritas pada kondisi khusus K = F_0 (ATM-forward) di mana c wajib tepat sama dengan p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek rumus paritas dengan cepat menggunakan uji K = F_0.</p>
<h4>Poin bahasan</h4><p>c - p = (F_0 - K) e^{-rT}.</p>
<h4>Definisi &amp; notasi</h4><p>Ketika K = F_0, ruas kanan nol sehingga c = p. Ketika K &lt; F_0, c &gt; p. Ketika K &gt; F_0, c &lt; p.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan K terhadap F_0: langsung tahu apakah Call harus lebih mahal atau lebih murah dari Put.</p>
<h4>Contoh &amp; latihan</h4><p>Pada data Subbab A (S_0 = 100.000, r = 6%, T = 1), F_0 = Rp106.184. Untuk K = 100.000 (&lt; F_0), wajib c &gt; p (terbukti: 11.000 &gt; 5.176). Untuk K = 110.000 (&gt; F_0), wajib c &lt; p! Latihan: Jika K = 106.184 dan c = Rp7.500, berapa harga put Eropa? Kunci: Tepat Rp7.500.</p>
<h4>Batas Cakupan</h4><p>Uji cepat kewajaran relatif harga Call dan Put.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan instrumen sintetis di Subbab D. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Terkejut melihat Put lebih mahal dari Call ketika strike K = Rp110.000 &gt; F_0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun empat identitas sintetis langsung dari paritas put-call (saham sintetis, obligasi sintetis, call sintetis, put sintetis).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mereplikasi salah satu instrumen hanya dengan memperdagangkan tiga lainnya.</p>
<h4>Poin bahasan</h4><p>Synthetic call: c = p + S_0 - PV(K). Synthetic put: p = c + PV(K) - S_0.</p>
<h4>Definisi &amp; notasi</h4><p>Position Long Call + Short Put pada K yang sama identik dengan Long Forward pada strike K (dengan biaya awal (F_0 - K) e^{-rT}).</p>
<h4>Rumus &amp; prosedur</h4><p>Pindahkan satu variabel ke ruas kiri untuk membaca resep sintetisnya.</p>
<h4>Contoh &amp; latihan</h4><p>Ingin memiliki Put tetapi tidak tersedia di pasar? Cukup beli Call, short 1 saham, dan tabung PV(K) = K e^{-rT}. Payoff akhir di t = T persis sama dengan max(K - S_T, 0). Latihan: Resep apa yang membentuk 'saham sintetis' tanpa dividen? Kunci: Long Call + Short Put + Tabung PV(K).</p>
<h4>Batas Cakupan</h4><p>Fondasi rekayasa keuangan (financial engineering).</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung paritas di Subbab E. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat memindahkan variabel S_0 atau PV(K) antar ruas persamaan.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih pembuktian bahwa payoff fiduciary call (c + K e^{-rT}) dan protective put (p + S_0) identik di kedua sisi harga akhir S_T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi tabel payoff t = T untuk S_T &lt; K dan S_T &gt;= K.</p>
<h4>Poin bahasan</h4><p>Uji payoff: S_T &lt; K =&gt; keduanya K; S_T &gt;= K =&gt; keduanya S_T.</p>
<h4>Definisi &amp; notasi</h4><p>Karena kedua portofolio menghasilkan max(S_T, K) pada t = T, harganya di t = 0 wajib sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi masing-masing portofolio di dua cabang S_T &lt; K dan S_T &gt;= K.</p>
<h4>Contoh &amp; latihan</h4><p>Fiduciary call: bila S_T &lt; K, call hangus + kas K = K; bila S_T &gt;= K, bayar K pakai kas untuk tebus saham = S_T. Protective put: bila S_T &lt; K, jual saham via put = K; bila S_T &gt;= K, put hangus + pegang saham = S_T. Keduanya identik max(S_T, K)! Latihan: Apa dampak bila ada dividen tunai D selama umur opsi? Kunci: Protective put menerima tambahan D sehingga fiduciary call perlu ditambah PV(D) = I.</p>
<h4>Batas Cakupan</h4><p>Bukti langsung paritas put-call.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan penutup Bab 7 di Subbab F. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan pelunasan K saat menghitung payoff fiduciary call di cabang S_T &gt;= K.</p>
</details>
<details>
<summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa paritas put-call c - p = S_0 - K e^{-rT} bersifat sensitif terhadap perbedaan strike walaupun hanya Rp1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kegagalan paritas jika data Call dan Put diambil dari baris strike berbeda.</p>
<h4>Poin bahasan</h4><p>Syarat mutlak: K_call = K_put dan T_call = T_put.</p>
<h4>Definisi &amp; notasi</h4><p>Paritas tidak berlaku bila K_call != K_put (selisih strike akan memunculkan payoff berbedas).</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan ticker, tanggal kadaluarsa, dan angka K sebelum menggunakan rumus.</p>
<h4>Contoh &amp; latihan</h4><p>Data K_call = Rp100.000 (c = Rp11.000) dan K_put = Rp95.000 (p = Rp3.500) tidak boleh dimasukkan ke satu persamaan paritas! Latihan: Jika ada yang memaksakan kedua angka tersebut ke paritas, risiko apa yang terjadi? Kunci: Muncul ilusi arbitrase palsu yang sesungguhnya merupakan risiko selisih strike Rp5.000.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju pembuktian arbitrase paritas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju pembuktian paritas tanpa arbitrase Bab 8. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Memasukkan harga call dan put berbeda tanggal jatuh tempo ke rumus paritas.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Membuktikan paritas tanpa arbitrase</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperlihatkan langkah operasional arbitrase dua arah ketika harga pasar menyimpang dari persamaan paritas put-call.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membangun transaksi arbitrase ketika sisi fiduciary call lebih mahal daripada sisi protective put (c + PV(K) &gt; p + S_0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan prinsip baku arbitrase: jual portofolio mahal, beli portofolio murah.</p>
<h4>Poin bahasan</h4><p>Kasus 1: c + PV(K) &gt; p + S_0 =&gt; jual Call, pinjam PV(K), beli Put, beli Saham.</p>
<h4>Definisi &amp; notasi</h4><p>Laba kas bebas risiko langsung diterima di t = 0 sebesar (c + PV(K)) - (p + S_0) &gt; 0, dengan posisi t = T saling menutup tepat nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai kiri (L) dan nilai kanan (R); jual yang lebih besar, beli yang lebih kecil.</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = Rp100.000, K = Rp100.000, PV(K) = Rp94.176, c = Rp12.000 (kemahalan Rp1.000), p = Rp5.176. L = 12.000 + 94.176 = Rp106.176; R = 5.176 + 100.000 = Rp105.176. Selisih +Rp1.000. Jual Call (+12.000), pinjam (+94.176), beli Put (-5.176), beli Saham (-100.000) =&gt; kas bersih +Rp1.000 di t = 0! Latihan: Cek arus kas bersih di t = T bila S_T = Rp120.000. Kunci: Pembeli Call menebus saham dari kita (+100.000) tepat melunasi utang (-100.000), Put hangus =&gt; net Rp0.</p>
<h4>Batas Cakupan</h4><p>Bukti lengkap sisi mahal fiduciary call.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju pemeriksaan kasus kebalikan di Subbab B. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Membeli yang mahal (Call) dan menjual yang murah (Put) sehingga rugi pasti.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kasus kebalikan ketika protective put lebih mahal daripada fiduciary call (p + S_0 &gt; c + PV(K)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membalik keempat arah transaksi secara konsisten.</p>
<h4>Poin bahasan</h4><p>Kasus 2: p + S_0 &gt; c + PV(K) =&gt; jual Put, short Saham, beli Call, tabung PV(K).</p>
<h4>Definisi &amp; notasi</h4><p>Laba bersih t = 0 = (p + S_0) - (c + PV(K)) &gt; 0; arus kas t = T tepat nol di semua S_T.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji t = T pada kedua skenario: S_T = Rp80.000 dan S_T = Rp120.000.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan S_0 = 100.000, K = 100.000, PV(K) = 94.176, c = Rp10.000, p = Rp6.000: L = 104.176, R = 106.000. Jual Put (+6.000), short Saham (+100.000), beli Call (-10.000), tabung (-94.176) =&gt; kas bersih +Rp1.824! Di t = T (deposito = 100.000): bila S_T = 80.000, kita wajib beli saham via Put (-100.000) untuk tutup short (net 0); bila S_T = 120.000, eksekusi Call (-100.000) untuk tutup short (net 0). Latihan: Apakah hasil akhir bergantung pada volatilitas saham? Kunci: Tidak sama sekali.</p>
<h4>Batas Cakupan</h4><p>Bukti lengkap sisi mahal protective put.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan mekanisme penyesuaian harga di Subbab C. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Melupakan transaksi meminjam/menabung PV(K) dalam portofolio arbitrase.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan mengapa arbitrase paritas put-call berlangsung cepat oleh market maker sehingga selisih harga di pasar riil sangat kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh biaya transaksi (bid-ask spread) terhadap pita paritas.</p>
<h4>Poin bahasan</h4><p>Pita tanpa arbitrase dengan bid-ask spread.</p>
<h4>Definisi &amp; notasi</h4><p>Di dunia nyata, arbitrase hanya muncul jika nilai jual (bid) portofolio mahal melebihi nilai beli (ask) portofolio murah.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan harga bid saat menjual dan harga ask saat membeli.</p>
<h4>Contoh &amp; latihan</h4><p>Jika c_bid = 11.200, c_ask = 11.500, p_bid = 5.000, p_ask = 5.300, S_0 = 100.000, PV(K) = 94.176: uji jual L (11.200 + 94.176 = 105.376) vs beli R (5.300 + 100.000 = 105.300) =&gt; peluang hanya Rp76 (bisa terhapus komisi). Latihan: Apa dampak komisi Rp100 terhadap peluang Rp76 tadi? Kunci: Menghilangkan seluruh peluang arbitrase.</p>
<h4>Batas Cakupan</h4><p>Pengenalan friksi pasar pada bukti paritas.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan strategi arbitrase di Subbab D. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira selisih beberapa puluh rupiah pada mid-price berarti arbitrase gratis.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel verifikasi arus kas 2 waktu (t = 0 dan t = T) untuk mendokumentasikan setiap bukti arbitrase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis bukti arbitrase paritas yang bersih dan mudah diperiksa.</p>
<h4>Poin bahasan</h4><p>Tabel 4 baris instrumen x 3 kolom waktu (t=0, S_T &lt; K, S_T &gt;= K).</p>
<h4>Definisi &amp; notasi</h4><p>Baris Jumlah pada kolom S_T &lt; K dan S_T &gt;= K wajib tepat sama dengan nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi tiap sel dengan tanda + (uang masuk) atau - (uang keluar) lalu jumlahkan vertikal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Kasus 1: Baris Jumlah menghasilkan t = 0: +1.000; S_T &lt; K: 0; S_T &gt;= K: 0. Latihan: Apa artinya bila kolom S_T &gt;= K berjumlah -5.000? Kunci: Salah satu arah transaksi terbalik atau jumlah saham tidak cocok dengan jumlah opsi.</p>
<h4>Batas Cakupan</h4><p>Standar pembuktian formal arbitrase derivatif.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan harga pelaksanaan di Subbab E. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menulis argumen arbitrase tanpa menunjukkan bahwa kewajiban t = T saling menutup.</p>
</details>
<details>
<summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa paritas put-call untuk opsi Amerika berubah menjadi pertidaksamaan: S_0 - K &lt;= C - P &lt;= S_0 - K e^{-rT} (tanpa dividen).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan munculnya rentang pertidaksamaan akibat hak eksekusi dini put Amerika.</p>
<h4>Poin bahasan</h4><p>Pertidaksamaan paritas put-call Amerika (tanpa dividen).</p>
<h4>Definisi &amp; notasi</h4><p>S_0 - K &lt;= C - P &lt;= S_0 - K e^{-rT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan batas bawah S_0 - K dan batas atas S_0 - K e^{-rT} saat mengecek opsi Amerika.</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = 100.000, K = 100.000, PV(K) = 94.176: untuk opsi Amerika, C - P berada di antara [0, Rp5.824], bukan terkunci tepat di Rp5.824. Latihan: Bila diketahui C_amer = Rp11.000 dan P_amer = Rp4.000 (C - P = 7.000 &gt; 5.824), apakah ada arbitrase? Kunci: Ya, selisih melampaui batas atas Eropa Rp5.824.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju tabel imbal hasil opsi di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju tabel imbal hasil opsi Bab 9. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Memakai persamaan tepat c - p = S_0 - PV(K) untuk opsi saham Amerika tanpa catatan.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Tabel imbal hasil opsi</h2></summary>
<p><strong>Catatan:</strong> Bab 9 melatih pembangunan tabel payoff dan profit gabungan untuk satu opsi tunggal maupun kombinasi dua opsi (straddle atau spread sederhana).</p>
<details>
<summary><h3>A. Kolom harga saham akhir</h3></summary>
<p><strong>Catatan:</strong> Menentukan daftar titik harga S_T yang wajib muncul: 0, di bawah K terendah, tepat setiap strike K, BEP, dan di atas K tertinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih grid harga S_T agar tidak ada tekukan grafik yang terlewat.</p>
<h4>Poin bahasan</h4><p>Titik kritis S_T = seluruh nilai strike K dan titik impas BEP.</p>
<h4>Definisi &amp; notasi</h4><p>Karena fungsi payoff bersifat piecewise linear, mengevaluasi tepat di setiap tekukan K sudah menentukan seluruh kurva.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan nilai S_T dari terkecil ke terbesar dengan menyertakan setiap nilai K.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk bull call spread (beli Call K=45.000, jual Call K=55.000), titik wajib adalah 0, 40.000, 45.000, 50.000, 55.000, 60.000. Latihan: Mengapa wajib memasukkan titik 45.000 dan 55.000? Kunci: Karena kemiringan payoff berubah tepat pada kedua strike tersebut.</p>
<h4>Batas Cakupan</h4><p>Perancangan grid tabel payoff.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju kolom imbal hasil di Subbab B. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Membuat tabel dengan interval harga yang melompati strike K.</p>
</details>
<details>
<summary><h3>B. Kolom imbal hasil</h3></summary>
<p><strong>Catatan:</strong> Menambahkan kolom terpisah untuk setiap kaki opsi (kaki 1, kaki 2), total payoff, total premi bersih, dan total profit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjumlahkan secara horizontal agar bebas kesalahan tanda.</p>
<h4>Poin bahasan</h4><p>Total Profit = Payoff_1 + Payoff_2 - Premi_bersih.</p>
<h4>Definisi &amp; notasi</h4><p>Premi bersih bernilai konstan di setiap baris S_T.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kaki 1 dan kaki 2 masing-masing, lalu kurangkan premi bersih di kolom paling kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada bull call spread (beli Call K=45.000 premi 6.000; jual Call K=55.000 premi 2.000): premi bersih dibayar = 6.000 - 2.000 = Rp4.000. Baris S_T=50.000: P1=+5.000, P2=0, Total Payoff=+5.000, Profit=+1.000. Latihan: Berapa profit maksimum spread ini pada S_T &gt;= 55.000? Kunci: Payoff maks (55.000-45.000) - 4.000 = +Rp6.000.</p>
<h4>Batas Cakupan</h4><p>Tata letak kolom payoff komposit.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian penuh di Subbab C. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Lupa mengurangkan premi yang diterima pada kaki short dari premi awal yang dibayar.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi tabel penuh 5 baris untuk strategi straddle (beli Call dan Put pada strike K sama).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kedua titik impas straddle (K + c + p dan K - c - p).</p>
<h4>Poin bahasan</h4><p>Long straddle: profit saat saham bergerak sangat jauh naik atau turun.</p>
<h4>Definisi &amp; notasi</h4><p>Rugi maksimum = -(c + p) tepat di S_T = K.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi baris S_T = 40.000, 45.000, 50.000, 55.000, 60.000 untuk K = 50.000, c = 3.000, p = 2.000 (total premi = Rp5.000).</p>
<h4>Contoh &amp; latihan</h4><p>S_T=40.000: Call 0, Put +10.000, Profit +5.000. S_T=45.000: Profit 0 (BEP bawah). S_T=50.000: Profit -5.000 (rugi maks). S_T=55.000: Profit 0 (BEP atas). S_T=60.000: Profit +5.000. Latihan: Berapa profit straddle bila S_T = Rp62.000? Kunci: 12.000 - 5.000 = +Rp7.000.</p>
<h4>Batas Cakupan</h4><p>Contoh penuh strategi volatilitas sederhana.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan hasil tabel di Subbab D. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menyangka straddle untung saat harga saham diam stabil di sekitar K.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji batas atas, batas bawah, dan kemiringan di antara dua strike berdekatan pada tabel jadi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi perubahan profit antarbaris terhadap selisih S_T.</p>
<h4>Poin bahasan</h4><p>Uji slope lokal Delta Profit / Delta S_T.</p>
<h4>Definisi &amp; notasi</h4><p>Pada bull call spread, slope = 0 (S &lt; 45k), +1 (45k &lt; S &lt; 55k), 0 (S &gt; 55k). Pada straddle, slope = -1 (S &lt; K) dan +1 (S &gt; K).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek perubahan kolom profit tiap baris dibagi perubahan kolom S_T.</p>
<h4>Contoh &amp; latihan</h4><p>Pada straddle di Subbab C: dari 40k ke 45k, profit berubah -5k (+5k -&gt; 0) =&gt; slope = -1. Dari 50k ke 55k, profit berubah +5k (-5k -&gt; 0) =&gt; slope = +1 (cocok!). Latihan: Apa tanda bahwa salah satu baris S_T = 50.000 salah hitung? Kunci: Slope di kiri atau kanan tidak tepat -1 atau +1.</p>
<h4>Batas Cakupan</h4><p>Audit integritas tabel payoff.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan catatan kaki tabel di Subbab E. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Tidak memeriksa kemiringan antarbaris sehingga salah tanda di salah satu kaki lolos.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menambahkan ringkasan 1 baris di bawah tabel berisi Rugi Maks, Laba Maks, dan BEP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu meringkas karakter risiko sebuah strategi opsi dalam satu pandangan.</p>
<h4>Poin bahasan</h4><p>Ringkasan strategi: Max Loss | Max Gain | BEP.</p>
<h4>Definisi &amp; notasi</h4><p>Menyandingkan ketiga metrik langsung memperjelas profil risiko-imbal hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan satu baris kesimpulan tepat di bawah tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Bull Call Spread (45k/55k, debit 4k): Max Loss = -4k, Max Gain = +6k, BEP = 49k. Straddle (50k, debit 5k): Max Loss = -5k, Max Gain = tak terbatas, BEP = 45k &amp; 55k. Latihan: Strategi mana dari keduanya yang berisiko rugi lebih kecil bila saham diam tepat di K = 50k? Kunci: Bull call spread (rugi -4k vs -5k; bahkan di 50k spread untung +1k!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju pengaruh waktu jatuh tempo di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju opsi dan waktu jatuh tempo Bab 10. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menyajikan tabel 5 baris tanpa meringkas rugi maksimum dan titik impas.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Opsi dan waktu jatuh tempo</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menjelaskan pengaruh sisa waktu jatuh tempo T terhadap nilai opsi Amerika dan Eropa, termasuk fenomena time decay (theta) yang makin cepat menjelang kadaluarsa.</p>
<details>
<summary><h3>A. Pengaruh sisa waktu</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa opsi Amerika berjangka lebih panjang selalu minimal sama mahal dengan opsi berjangka lebih pendek (C(T_2) &gt;= C(T_1) untuk T_2 &gt; T_1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kepastian T_2 &gt;= T_1 pada opsi Amerika dari pengecualian dividen pada opsi Eropa.</p>
<h4>Poin bahasan</h4><p>Monotonisitas waktu: T_2 &gt; T_1 =&gt; C_amer(T_2) &gt;= C_amer(T_1) dan P_amer(T_2) &gt;= P_amer(T_1).</p>
<h4>Definisi &amp; notasi</h4><p>Opsi Amerika berumur panjang mencakup seluruh kesempatan eksekusi opsi pendek ditambah sisa waktu ekstra (T_2 - T_1).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tipe opsi (Amerika vs Eropa) dan keberadaan dividen di antara T_1 dan T_2.</p>
<h4>Contoh &amp; latihan</h4><p>Call Amerika 6 bulan berharga minimal sama dengan Call Amerika 3 bulan pada K dan saham sama. Namun untuk Call Eropa, jika saham membayar dividen tunai raksasa di bulan ke-4, Call 3 bulan (sebelum dividen) justru bisa lebih mahal daripada Call 6 bulan (setelah harga saham jatuh!). Latihan: Apakah Put Eropa selalu makin mahal bila T makin panjang? Kunci: Tidak selalu; pada deep ITM put Eropa, efek diskonto K e^{-rT} bisa membuat tenor panjang lebih murah.</p>
<h4>Batas Cakupan</h4><p>Pemahaman ketat sifat waktu opsi Amerika vs Eropa.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju contoh perbandingan dua tenor di Subbab B. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Menggeneralisasi bahwa seluruh opsi Eropa selalu makin mahal saat T diperpanjang.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan peluruhan nilai waktu (theta) pada opsi ATM berumur 9 bulan, 3 bulan, dan 1 minggu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat sifat non-linear time decay (sebanding dengan akar waktu sqrt(T)).</p>
<h4>Poin bahasan</h4><p>Pendekatan nilai waktu ATM: TV ~ 0,4 x S_0 x sigma x sqrt(T).</p>
<h4>Definisi &amp; notasi</h4><p>Karena bergantung pada sqrt(T), memotong sisa waktu menjadi seperempatnya hanya memangkas TV menjadi separuhnya!</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai sqrt(T) untuk T = 1,00, 0,25, dan 0,0625 tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk S_0 = Rp100.000, volatilitas sigma = 30%: T = 1 tahun (sqrt=1,0) =&gt; TV ~ Rp12.000; T = 3 bulan (sqrt=0,5) =&gt; TV ~ Rp6.000 (turun Rp6.000 dalam 9 bulan, ~Rp667/bln); T = 3 minggu (sqrt~0,25) =&gt; TV ~ Rp3.000 (turun Rp3.000 dalam 9 minggu, ~Rp1.333/bln!). Latihan: Pada periode mana pembeli opsi ATM mengalami peluruhan nilai waktu tercepat? Kunci: Di bulan-bulan/minggu terakhir menjelang jatuh tempo.</p>
<h4>Batas Cakupan</h4><p>Aproksimasi terkenal Brenner-Subrahmanyam untuk ATM.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil perbandingan di Subbab C. Sumber: McDonald (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Mengira nilai waktu opsi meluruh secara garis lurus (linear) tiap bulan.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi bahwa rata-rata peluruhan harian meningkat tajam saat mendekati T = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi rasio sqrt(T_2 / T_1) pada dua opsi ATM yang sama.</p>
<h4>Poin bahasan</h4><p>Rasio TV_2 / TV_1 ≈ sqrt(T_2 / T_1).</p>
<h4>Definisi &amp; notasi</h4><p>Opsi 1 tahun tidak 4 kali lebih mahal dari opsi 3 bulan; hanya sekitar sqrt(4) = 2 kali lebih mahal.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi harga ATM 1 tahun dengan 3 bulan dan bandingkan dengan 2,0.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data Subbab B: 12.000 / 6.000 = 2,0 = sqrt(1,0 / 0,25). Latihan: Bila opsi ATM 1 bulan berharga Rp3.500, berapa taksiran kasar opsi ATM 4 bulan pada volatilitas yang sama? Kunci: 3.500 x sqrt(4) = Rp7.000.</p>
<h4>Batas Cakupan</h4><p>Uji cepat rasio harga antar-tenor.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pemilihan tenor opsi di Subbab D. Sumber: Hull (2022), Ch. 11 &amp; Ch. 19.</p>
<h4>Kesalahan umum</h4><p>Mengalikan premi opsi 1 bulan dengan 12 untuk menaksir premi opsi 1 tahun.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum prinsip praktis pemilihan tenor: tenor panjang lebih mahal totalnya namun lebih murah per hari dan lebih lambat tergerus theta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menimbang anggaran premi total vs laju peluruhan harian.</p>
<h4>Poin bahasan</h4><p>Trade-off biaya total vs biaya per hari (theta).</p>
<h4>Definisi &amp; notasi</h4><p>Membeli opsi 6 bulan memberi ruang waktu lebih luas dengan biaya harian rata-rata lebih rendah dibanding membeli opsi 1 bulan berulang 6 kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya per bulan dari opsi 1 bulan vs 6 bulan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada data Subbab B: opsi 3 bulan berharga Rp6.000 (Rp2.000/bulan), sedangkan opsi 1 tahun berharga Rp12.000 (Rp1.000/bulan, separuhnya!). Latihan: Mengapa trader jangka pendek tetap sering membeli opsi 1 bulan? Kunci: Karena kebutuhan modal awalnya lebih kecil dan rasio sensitivitas pergerakan harga (gamma/leverage) lebih besar.</p>
<h4>Batas Cakupan</h4><p>Implikasi praktis manajemen posisi opsi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung imbal hasil opsi beda tenor di Subbab E. Sumber: McDonald (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan opsi 1 tahun selalu lebih jelek karena nominal awalnya dua kali lipat opsi 3 bulan.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih perbandingan ROI bila saham naik +15% dalam 1 bulan pada opsi tenor 1 bulan vs 1 tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan imbal hasil modal dari kedua pilihan tenor.</p>
<h4>Poin bahasan</h4><p>ROI = (Nilai akhir - Premi awal) / Premi awal.</p>
<h4>Definisi &amp; notasi</h4><p>Jika pergerakan besar terjadi cepat sebelum waktu habis, opsi tenor pendek memberi leverage ROI jauh lebih tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung profit masing-masing opsi pada skenario kenaikan cepat S_1 = Rp115.000.</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = 100.000, K = 100.000. Opsi 1 bln (premi Rp3.500) saat jatuh tempo di 115.000 =&gt; payoff Rp15.000, profit Rp11.500 (ROI +329%). Opsi 1 thn (premi Rp12.000) bila dijual di 115.000 (misal nilai jadi Rp23.000) =&gt; profit Rp11.000 (ROI +92%). Latihan: Bagaimana bila kenaikan +15% baru terjadi di bulan ke-4? Kunci: Opsi 1 bln sudah hangus rugi -100%, sedangkan opsi 1 thn tetap untung!</p>
<h4>Batas Cakupan</h4><p>Analisis risiko ketepatan waktu (timing risk).</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan penutup Bab 10 di Subbab F. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa leverage tinggi opsi tenor pendek datang bersama risiko hangus total bila timing meleset.</p>
</details>
<details>
<summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memastikan perbedaan efek waktu terhadap nilai PV(K) = K e^{-rT} saat suku bunga r cukup tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi mengapa Call makin diuntungkan dan Put Eropa sedikit dirugikan oleh T yang panjang saat r tinggi.</p>
<h4>Poin bahasan</h4><p>Efek suku bunga: d(PV(K))/dT = -r K e^{-rT} &lt; 0.</p>
<h4>Definisi &amp; notasi</h4><p>Menaikkan T menurunkan PV(K), sehingga menaikkan batas bawah Call (S_0 - PV(K)) dan menurunkan batas bawah Put (PV(K) - S_0).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa besarnya PV(K) pada T = 0,25 vs T = 2,0 tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan K = Rp100.000, r = 10%: pada T = 0,25, PV(K) = Rp97.531; pada T = 2,0, PV(K) = Rp81.873. Penurunan PV(K) sebesar Rp15.658 ini langsung mengangkat nilai relatif Call dibanding Put pada strike yang sama. Latihan: Pada r = 0%, apakah masih ada perbedaan PV(K) antar-tenor? Kunci: Tidak, PV(K) tepat sama dengan K.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju katalog kesalahan umum opsi di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju kesalahan umum opsi Bab 11. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan efek penurunan PV(K) saat membandingkan opsi Put Eropa 2 tahun vs 3 bulan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum opsi</h2></summary>
<p><strong>Catatan:</strong> Bab 11 merangkum kesalahan teknis paling sering dalam analisis opsi (mencampur hak dan kewajiban, salah tanda payoff, lupa premi) beserta cara memperbaikinya.</p>
<details>
<summary><h3>A. Mencampur hak dan kewajiban</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi kesalahan akibat memperlakukan penjual opsi (short) seolah memiliki hak memilih tidak menyerahkan aset.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi deskripsi hak dan kewajiban pada keempat posisi opsi.</p>
<h4>Poin bahasan</h4><p>Long = hak (pilihan); Short = kewajiban (terikat keputusan pembeli).</p>
<h4>Definisi &amp; notasi</h4><p>Penjual opsi (short) tidak pernah punya hak memutuskan apakah opsi dieksekusi atau tidak.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji: pada kalimat soal, apakah subjeknya 'pembeli' atau 'penjual'?</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_T = Rp120.000 dan K = Rp100.000, penerbit Call (short call) TIDAK boleh menolak menyerahkan saham dengan alasan harga pasar sudah terlalu mahal. Ia wajib menjual di Rp100.000 (rugi Rp20.000 dikurangi premi). Latihan: Siapa yang memegang kendali eksekusi pada kontrak Put? Kunci: Pembeli Put (Long Put).</p>
<h4>Batas Cakupan</h4><p>Pemisahan hak vs kewajiban.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kesalahan tanda imbal hasil di Subbab B. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Menyamakan Long Put dengan Short Call karena keduanya mengharapkan harga tidak naik tinggi.</p>
</details>
<details>
<summary><h3>B. Salah tanda imbal hasil</h3></summary>
<p><strong>Catatan:</strong> Mencegah kesalahan akibat menulis payoff Put sebagai max(S_T - K, 0) atau profit Short sebagai +max(S_T - K, 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa arah kurva profit dari ekspektasi naik/turun masing-masing posisi.</p>
<h4>Poin bahasan</h4><p>Call long/short vs Put long/short.</p>
<h4>Definisi &amp; notasi</h4><p>Uji cepat: Long Call (+saat naik), Short Call (-saat naik), Long Put (+saat turun), Short Put (-saat turun).</p>
<h4>Rumus &amp; prosedur</h4><p>Uji satu titik ekstrem (misal S_T = 2K atau S_T = 0) untuk memvalidasi tanda.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Short Put K = Rp50.000, premi Rp2.500: uji S_T = 0 (jatuh parah). Posisi Short Put harus rugi besar (-47.500), bukan untung! Latihan: Uji S_T = Rp100.000 pada Long Put K = Rp50.000. Kunci: Put hangus, profit = -Rp2.500 (bukan +50.000).</p>
<h4>Batas Cakupan</h4><p>Audit tanda aljabar opsi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesalahan lupa premi di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menuliskan rumus payoff Short Put sebagai max(K - S_T, 0) tanpa tanda minus.</p>
</details>
<details>
<summary><h3>C. Lupa premi</h3></summary>
<p><strong>Catatan:</strong> Memisahkan tegas istilah 'payoff' (arus kas hanya saat jatuh tempo T) dari 'profit' (payoff dikurangi/ditambah premi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi laporan yang mengklaim pembeli opsi langsung untung begitu S_T &gt; K.</p>
<h4>Poin bahasan</h4><p>Profit = Payoff - Premi (untuk Long); Profit = Premi - Payoff (untuk Short).</p>
<h4>Definisi &amp; notasi</h4><p>Melupakan premi melebih-lebihkan laba pembeli sebesar tepat 100% dari premi yang dibayarkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan kedua kolom 'Payoff' dan 'Profit' secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Long Call K = 50.000, premi c = 3.000, S_T = 52.000. Payoff = +Rp2.000, namun Profit = 2.000 - 3.000 = -Rp1.000 (tetap rugi!). Latihan: Berapa profit Short Call pada kondisi yang sama? Kunci: 3.000 - 2.000 = +Rp1.000.</p>
<h4>Batas Cakupan</h4><p>Pencegahan salah tafsir imbal hasil bersih.</p>
<h4>Keterkaitan</h4><p>Menyiapkan prosedur perbaikan 4 langkah di Subbab D. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Melaporkan payoff Rp2.000 sebagai keuntungan bersih investasi opsi.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan checklist 4 langkah untuk mengaudit jawaban opsi: cek tipe (Call/Put), cek sisi (Long/Short), cek premi, cek multiplier 100.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperbaiki kesalahan analisis opsi dalam hitungan detik.</p>
<h4>Poin bahasan</h4><p>Audit tipe -&gt; audit sisi -&gt; audit premi -&gt; audit multiplier -&gt; uji zero-sum.</p>
<h4>Definisi &amp; notasi</h4><p>Uji zero-sum memastikan tidak ada kekeliruan yang terlewat antara kedua sisi transaksi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerjakan kelima langkah berurutan setiap kali selesai menghitung strategi opsi.</p>
<h4>Contoh &amp; latihan</h4><p>Menemukan jawaban 'Long Call K=50k untung Rp200 saat S_T=52k (c=3k)': langkah premi menangkap minus Rp3.000; langkah multiplier memastikan satuan per saham vs per lot (100 saham). Latihan: Sebutkan pemeriksaan terakhir untuk memastikan hitungan Long dan Short konsisten. Kunci: Uji apakah Profit_long + Profit_short = 0.</p>
<h4>Batas Cakupan</h4><p>Standar kendali mutu opsi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan harga pelaksanaan di Subbab E. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Mengubah angka K tanpa memperbarui titik impas BEP.</p>
</details>
<details>
<summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Mencegah pencampuran opsi Eropa dan Amerika atau strike berbeda saat memakai rumus paritas put-call.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi tiga syarat kesamaan: aset dasar, strike K, dan jatuh tempo T.</p>
<h4>Poin bahasan</h4><p>Validasi K_call = K_put dan T_call = T_put.</p>
<h4>Definisi &amp; notasi</h4><p>Hampir seluruh kesalahan arbitrase palsu berasal dari salah mencocokkan K atau tanggal kadaluarsa.</p>
<h4>Rumus &amp; prosedur</h4><p>Garis bawahi K, T, dan tipe latihan (Eropa vs Amerika) sebelum menerapkan paritas.</p>
<h4>Contoh &amp; latihan</h4><p>Call 3 bulan K = Rp50.000 dan Put 6 bulan K = Rp50.000 tidak dapat dimasukkan ke rumus paritas c + PV(K) = p + S_0. Latihan: Apakah Call Eropa dan Put Eropa dengan K = Rp50.000 dan T = 3 bulan pada saham sama sah dipakai? Kunci: Ya, memenuhi seluruh syarat paritas.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju latihan imbal hasil opsi beli di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju latihan opsi beli Bab 12. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira paritas put-call berlaku untuk sepasang opsi beda bulan jatuh tempo.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Latihan imbal hasil opsi beli</h2></summary>
<p><strong>Catatan:</strong> Bab 12 menyajikan paket latihan bertahap untuk posisi Long Call dan Short Call mulai dari soal sederhana, pembanding, campuran, hingga pembahasan penuh.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan payoff, profit, dan BEP pada satu opsi beli tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan minimal 2 soal opsi beli dengan tepat tanda dan BEP.</p>
<h4>Poin bahasan</h4><p>Call: Payoff = max(S_T - K, 0); BEP = K + c_0.</p>
<h4>Definisi &amp; notasi</h4><p>Long Call rugi maks = c_0; Short Call laba maks = c_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung payoff, kurangkan c_0 (atau balik untuk short), lalu tentukan BEP.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: Long Call K = Rp20.000, c_0 = Rp1.500, S_T = Rp24.000 =&gt; Payoff Rp4.000, Profit +Rp2.500, BEP Rp21.500. Soal 2: Short Call K = Rp20.000, c_0 = Rp1.500, S_T = Rp18.000 =&gt; Payoff Rp0, Profit +Rp1.500. Latihan: Hitung profit Long Call pada S_T = Rp20.800. Kunci: 800 - 1.500 = -Rp700.</p>
<h4>Batas Cakupan</h4><p>Latihan inti opsi beli tunggal.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju soal pembanding dua strike di Subbab B. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Menulis profit Long Call pada S_T = 20.800 sebagai +Rp800 (lupa premi).</p>
</details>
<details>
<summary><h3>B. Soal pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan ROI persentase dua opsi beli ber-strike berbeda (K = 20.000 vs K = 24.000) pada saham yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat dampak leverage strike yang lebih tinggi saat reli besar.</p>
<h4>Poin bahasan</h4><p>ROI = Profit / c_0.</p>
<h4>Definisi &amp; notasi</h4><p>Opsi dengan strike lebih tinggi memiliki modal awal lebih kecil sehingga ROI bisa meledak saat reli melampaui BEP, namun lebih berisiko hangus 100%.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung profit dan ROI keduanya pada S_T = 25.000 dan S_T = 30.000.</p>
<h4>Contoh &amp; latihan</h4><p>Call A (K=20k, c=2.500) vs Call B (K=24k, c=800). Pada S_T = 25.000: Call A profit +2.500 (ROI +100%), Call B profit +200 (ROI +25%). Pada S_T = 30.000: Call A profit +7.500 (ROI +300%), Call B profit +5.200 (ROI +650%!). Latihan: Pada S_T = 23.500, berapa ROI masing-masing? Kunci: Call A profit +1.000 (+40%), Call B rugi -800 (-100%).</p>
<h4>Batas Cakupan</h4><p>Evaluasi leverage vs risiko hangus antar-strike.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran multiplier di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menilai Call B selalu lebih unggul tanpa memeriksa skenario S_T = 23.500.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan posisi Long Call dan Short Call dalam jumlah kontrak (multiplier 100 saham/kontrak) menjadi bull call spread.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung total rupiah untung/rugi bersih posisi gabungan.</p>
<h4>Poin bahasan</h4><p>Bull call spread = +m kontrak Call(K_1) - m kontrak Call(K_2), K_1 &lt; K_2.</p>
<h4>Definisi &amp; notasi</h4><p>Rugi maks = (c_1 - c_2) x 100 x m; Laba maks = ((K_2 - K_1) - (c_1 - c_2)) x 100 x m.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung debit bersih per saham, kalikan 100 dan jumlah kontrak m.</p>
<h4>Contoh &amp; latihan</h4><p>3 kontrak (300 saham) bull call spread: beli Call K=20k (c=2.500), jual Call K=24k (c=800). Debit bersih = 1.700/saham x 300 = Rp510.000 (rugi maks). Pada S_T = 26.000: payoff = (24k - 20k) x 300 = Rp1.200.000, profit = Rp690.000 (laba maks). Latihan: Berapa titik impas per saham? Kunci: 20.000 + 1.700 = Rp21.700.</p>
<h4>Batas Cakupan</h4><p>Latihan spread opsi beli berbasis kontrak.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan lengkap di Subbab D. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Mengira laba spread terus naik ketika S_T melonjak melewati K_2 = 24.000.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil bull call spread melalui rumus batas atas dan bawah spread serta uji titik tengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek cepat setiap komponen jawaban mandiri.</p>
<h4>Poin bahasan</h4><p>Uji 3 titik: S_T = K_1, S_T = BEP, S_T = K_2.</p>
<h4>Definisi &amp; notasi</h4><p>Di K_1 profit tepat sama dengan -debit; di BEP tepat 0; di K_2 tepat +(K_2 - K_1 - debit).</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan angka hasil sendiri dengan ketiga titik kunci tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal C (debit = 1.700): S_T=20.000 =&gt; profit -1.700 x 300 = -Rp510.000; S_T=21.700 =&gt; Rp0; S_T=24.000 =&gt; +2.300 x 300 = +Rp690.000. Latihan: Berapa profit di S_T = 23.000 (titik tengah di antara 21.700 dan 24.000)? Kunci: +1.300 x 300 = +Rp390.000.</p>
<h4>Batas Cakupan</h4><p>Koreksi mandiri terstruktur.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan hasil di Subbab E. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Menemukan BEP berbeda akibat lupa mengurangi premi c_2 dari c_1.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum rumus ringkas Call tunggal dan Bull Call Spread ke dalam catatan cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki acuan rapi menjelang latihan opsi jual di Bab 13.</p>
<h4>Poin bahasan</h4><p>Ringkasan: Call tunggal vs Bull Call Spread.</p>
<h4>Definisi &amp; notasi</h4><p>Menjual Call K_2 memangkas biaya premi sekaligus membatasi laba maksimum di K_2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua baris perbandingan rugi maks, laba maks, dan BEP.</p>
<h4>Contoh &amp; latihan</h4><p>Long Call (K=20k): debit 2.500, laba tak terbatas, BEP 22.500. Spread (20k/24k): debit 1.700, laba maks 2.300, BEP 21.700. Latihan: Mengapa BEP spread (21.700) lebih rendah dari Call tunggal (22.500)? Kunci: Karena premi bersih yang dibayar lebih kecil Rp800.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan opsi jual di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju latihan opsi jual Bab 13. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Lupa mencatat keuntungan penurunan BEP pada strategi spread.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan imbal hasil opsi jual</h2></summary>
<p><strong>Catatan:</strong> Bab 13 melatih perhitungan Long Put, Short Put, protective put, dan bear put spread secara bertahap.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Menghitung payoff, profit, dan BEP untuk Long Put dan Short Put tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan arah transfer dan profit opsi jual dengan tepat.</p>
<h4>Poin bahasan</h4><p>Put: Payoff = max(K - S_T, 0); BEP = K - p_0.</p>
<h4>Definisi &amp; notasi</h4><p>Laba maks Long Put = K - p_0 (saat S_T = 0); rugi maks = p_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung K - S_T (minimal 0), lalu sesuaikan dengan premi p_0.</p>
<h4>Contoh &amp; latihan</h4><p>Long Put K = Rp30.000, p_0 = Rp2.000, S_T = Rp25.000 =&gt; Payoff Rp5.000, Profit +Rp3.000, BEP Rp28.000. Short Put pada kondisi sama: Profit -Rp3.000. Latihan: Hitung profit Long Put bila S_T = Rp32.000. Kunci: -Rp2.000.</p>
<h4>Batas Cakupan</h4><p>Latihan dasar opsi jual tunggal.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju perbandingan dua strike di Subbab B. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Menghitung BEP Put sebagai K + p_0 = Rp32.000.</p>
</details>
<details>
<summary><h3>B. Soal pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan asuransi saham (protective put) memakai strike ATM (K=30k) vs strike OTM (K=27k).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menilai trade-off antara biaya asuransi dan besarnya risiko kerugian sendiri (deductible).</p>
<h4>Poin bahasan</h4><p>K = 30k (deductible 0, premi mahal) vs K = 27k (deductible Rp3.000, premi murah).</p>
<h4>Definisi &amp; notasi</h4><p>Seperti asuransi kendaraan, deductible lebih besar menurunkan premi namun memperbesar rugi awal yang ditanggung sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan rugi maksimum portofolio (saham + put) pada kedua pilihan strike.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp30.000. Put K=30k (p=2.200): lantai di 30k, rugi maks = -Rp2.200. Put K=27k (p=900): lantai di 27k, rugi maks = -(3.000 + 900) = -Rp3.900. Bila saham naik ke Rp35.000, Put 27k menang (net +4.100 vs +2.800!). Latihan: Pilihan mana yang lebih baik bila saham hanya turun tipis ke Rp29.000? Kunci: Put 27k (rugi -1.900 vs -2.200).</p>
<h4>Batas Cakupan</h4><p>Analogi praktis asuransi portofolio.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran bear put spread di Subbab C. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Menganggap asuransi termahal (ATM) selalu terbaik di segala kondisi pasar.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menghitung profil lengkap Bear Put Spread (beli Put K_2 tinggi, jual Put K_1 rendah).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi debit bersih, BEP, rugi maks, dan laba maks untuk 2 kontrak (200 saham).</p>
<h4>Poin bahasan</h4><p>Bear put spread: +Put(K_2) - Put(K_1), K_1 &lt; K_2.</p>
<h4>Definisi &amp; notasi</h4><p>Debit = p_2 - p_1; Laba maks = (K_2 - K_1) - Debit; BEP = K_2 - Debit.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung per saham terlebih dahulu lalu kalikan 200 saham.</p>
<h4>Contoh &amp; latihan</h4><p>2 kontrak (200 saham): beli Put K=30k (p=2.200), jual Put K=26k (p=700). Debit = 1.500/saham (total Rp300.000). Laba maks = (4.000 - 1.500) x 200 = Rp500.000 (saat S_T &lt;= 26.000). BEP = 30.000 - 1.500 = Rp28.500. Latihan: Hitung profit total pada S_T = Rp27.000. Kunci: (3.000 - 1.500) x 200 = +Rp300.000.</p>
<h4>Batas Cakupan</h4><p>Strategi penurunan harga berbiaya terkendali.</p>
<h4>Keterkaitan</h4><p>Menyiapkan kunci pembahasan terstruktur di Subbab D. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menukar strike sehingga menjual Put lebih tinggi daripada membeli Put (malah jadi credit spread).</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil Bear Put Spread melalui ketiga titik kritis: K_1, BEP, dan K_2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek cepat hasil spread opsi jual.</p>
<h4>Poin bahasan</h4><p>Uji titik: S_T = 26k (+2.500/sh), S_T = 28,5k (0), S_T = 30k (-1.500/sh).</p>
<h4>Definisi &amp; notasi</h4><p>Di bawah K_1 payoff rata datar di +(K_2 - K_1); di atas K_2 rata datar di 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan angka hitungan sendiri terhadap tiga titik kunci.</p>
<h4>Contoh &amp; latihan</h4><p>Dari soal C: S_T = 26k =&gt; payoff 4k - 1,5k = +2,5k/sh (+Rp500k total). S_T = 30k =&gt; payoff 0 - 1,5k = -1,5k/sh (-Rp300k total). Latihan: Mengapa di S_T = 20.000 profit tidak melebihi Rp500k? Kunci: Karena kewajiban Short Put K=26k mulai meniadakan tambahan keuntungan Long Put K=30k.</p>
<h4>Batas Cakupan</h4><p>Koreksi mandiri strategi Put.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung imbal hasil penutup di Subbab E. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan pembatasan laba dari kaki Short Put di bawah K_1.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih perbandingan ROI Bear Put Spread vs Long Put tunggal pada penurunan moderat ke Rp26.000.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan efisiensi modal dengan spread.</p>
<h4>Poin bahasan</h4><p>ROI = Profit / Debit.</p>
<h4>Definisi &amp; notasi</h4><p>Spread sering memberi ROI lebih tinggi pada penurunan moderat karena debit awal jauh lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung profit dan ROI keduanya pada S_T = Rp26.000.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S_T = 26.000: Long Put tunggal (K=30k, p=2.200) profit +1.800 =&gt; ROI +81,8%. Bear Put Spread (debit 1.500) profit +2.500 =&gt; ROI +166,7% (lebih dari dua kali lipat!). Latihan: Pada S_T berapa Long Put tunggal kembali mengungguli Bear Put Spread? Kunci: Saat S_T &lt; 25.300 (karena selisih premi hanya Rp700 di bawah K_1 = 26.000).</p>
<h4>Batas Cakupan</h4><p>Efisiensi modal spread pada target harga realistis.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan penutup Bab 13 di Subbab F. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Mengira bear put spread tetap menang bahkan bila saham jatuh mendekati nol.</p>
</details>
<details>
<summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memastikan lebar spread (K_2 - K_1) selalu lebih besar dari debit bersih (p_2 - p_1) agar tidak terjadi arbitrase rugi pasti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji batas wajar: 0 &lt;= p_2 - p_1 &lt;= K_2 - K_1.</p>
<h4>Poin bahasan</h4><p>Syarat bebas arbitrase spread Put.</p>
<h4>Definisi &amp; notasi</h4><p>Jika debit bersih p_2 - p_1 &gt;= K_2 - K_1, strategi mustahil untung di S_T mana pun.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan debit dengan selisih strike (K_2 - K_1).</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal C: K_2 - K_1 = Rp4.000, debit = Rp1.500 (memenuhi 0 &lt;= 1.500 &lt;= 4.000, sah!). Latihan: Apa artinya bila kuotasi pasar memberi debit Rp4.200 untuk spread selebar Rp4.000? Kunci: Pelanggaran batas tanpa arbitrase (cukup jual spread itu untuk laba pasti minimal Rp200!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju soal cerita membeli opsi di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju soal cerita membeli opsi Bab 14. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Membeli spread dengan harga debit melebihi lebar strike.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita membeli opsi</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menerjemahkan skenario investor atau perusahaan yang membeli opsi sebagai proteksi harga atau spekulasi terukur ke dalam perhitungan kontrak utuh.</p>
<details>
<summary><h3>A. Membaca penawaran</h3></summary>
<p><strong>Catatan:</strong> Menyaring data kunci dari penawaran broker opsi: aset dasar, tipe (Call/Put), strike K, tanggal jatuh tempo T, premi per saham, dan multiplier kontrak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung total dana premi yang wajib disiapkan di muka.</p>
<h4>Poin bahasan</h4><p>Total biaya premi = premi/saham x multiplier x jumlah kontrak + komisi.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan juga apakah opsi bertipe Eropa atau Amerika.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat keenam elemen penawaran sebelum menghitung BEP dan skenario laba.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang investor memegang 500 saham B (S_0 = Rp8.000/saham, total Rp4.000.000) dan mendapat penawaran Put Eropa 3 bulan, K = Rp7.500, premi Rp300/saham, multiplier 100 saham/kontrak. Untuk melindungi seluruh 500 saham perlu 5 kontrak; total premi = 300 x 500 = Rp150.000 (3,75% dari nilai portofolio). Latihan: Berapa biaya asuransi jika hanya 300 saham yang dilindungi? Kunci: 3 kontrak x 300 x 100 = Rp90.000.</p>
<h4>Batas Cakupan</h4><p>Penerjemahan penawaran praktis opsi.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju perhitungan profit/proteksi di Subbab B. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan biaya premi 3,75% terhadap nilai portofolio saat menilai murahnya asuransi.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai bersih portofolio terlindungi (saham + put - premi) di tiga skenario harga akhir: jatuh tajam, datar, dan naik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan lantai kerugian maksimum portofolio yang terproteksi.</p>
<h4>Poin bahasan</h4><p>Nilai bersih = max(S_T, K) x Q - Total Premi.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan S_0 = 8.000, K = 7.500, premi = 300/saham, rugi maksimum per saham = (8.000 - 7.500) + 300 = Rp800 (10%).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai saham, payoff put, lalu kurangkan premi Rp150.000.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario 1 (S_T = 6.000): saham Rp3,0 jt + put Rp750 rb - premi Rp150 rb = Rp3,60 jt (rugi -Rp400 rb vs -Rp1,0 jt tanpa put!). Skenario 2 (S_T = 8.000): Rp4,0 jt + 0 - Rp150 rb = Rp3,85 jt. Skenario 3 (S_T = 9.500): Rp4,75 jt + 0 - Rp150 rb = Rp4,60 jt (+Rp600 rb). Latihan: Berapa harga saham agar investor tepat impas? Kunci: 8.000 + 300 = Rp8.300/saham.</p>
<h4>Batas Cakupan</h4><p>Evaluasi numerik proteksi portofolio.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan keputusan di Subbab C. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Menghitung titik impas protective put sebagai K - p = Rp7.200 (padahal itu BEP put tunggal tanpa saham!).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun keputusan rasional apakah premi 3,75% untuk 3 bulan sepadan dengan potensi penurunan yang ditakuti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menimbang biaya proteksi disetahunkan (annualized ~15%) terhadap tujuan investasi.</p>
<h4>Poin bahasan</h4><p>Biaya asuransi disetahunkan vs risiko kejadian khusus (misal laporan laba / pemilu).</p>
<h4>Definisi &amp; notasi</h4><p>Membeli put 3,75% terus-menerus tiap kuartal memakan ~15%/tahun; paling masuk akal untuk melindungi dari risiko peristiwa jangka pendek.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung berapa kali premi 3 bulan akan membebani portofolio jika diulang sepanjang tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Premi Rp150.000 (3,75%) efektif memangkas potensi rugi skenario jatuh ke Rp6.000 dari Rp1,0 jt menjadi Rp400 rb. Namun bila tidak ada katalis risiko besar jangka pendek, ulangan biaya 15%/tahun terlalu mahal untuk investor jangka panjang.' Latihan: Sebutkan satu cara menurunkan biaya premi Put K = Rp7.500 tersebut. Kunci: Pilih strike lebih rendah (misal K = 7.000) atau jual Call OTM (strategi collar).</p>
<h4>Batas Cakupan</h4><p>Evaluasi biaya-manfaat nyata bagi investor.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan syarat kontrak di Subbab D. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Membeli protective put berulang-ulang tanpa menghitung dampak biaya tahunannya.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kecocokan likuiditas, bid-ask spread, dan kemungkinan dividen yang mengubah nilai Put selama 3 bulan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah opsi yang dibeli mudah dijual kembali sebelum jatuh tempo jika diperlukan.</p>
<h4>Poin bahasan</h4><p>Bid-ask spread, open interest, dan jadwal dividen.</p>
<h4>Definisi &amp; notasi</h4><p>Pada opsi kurang likuid, bid-ask spread lebar langsung memotong 5%-10% nilai premi begitu posisi dibuka.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek selisih harga beli (ask) dan harga jual (bid) sebelum menekan tombol beli.</p>
<h4>Contoh &amp; latihan</h4><p>Jika penawaran broker memiliki bid Rp270 dan ask Rp300, membeli di ask Rp300 berarti langsung menanggung biaya spread 10% (Rp15.000 pada 5 kontrak). Latihan: Apakah spread lebar ini masih bisa diatasi bila opsi ditahan hingga jatuh tempo? Kunci: Ya, karena penyelesaian di T didasarkan pada nilai intrinsik max(K - S_T, 0), bukan bid pasar.</p>
<h4>Batas Cakupan</h4><p>Faktor eksekusi dunia nyata.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan penutup Bab 14 di Subbab E. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Mengira harga jual kembali opsi sebelum T selalu tepat sama dengan harga beli ask.</p>
</details>
<details>
<summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memastikan apakah saham melakukan stock split atau dividen luar biasa yang mengharuskan penyesuaian strike K.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan jumlah kontrak dan K pada stock split 2:1 (K dibagi 2, jumlah saham dikali 2).</p>
<h4>Poin bahasan</h4><p>Penyesuaian kontrak standar atas corporate action.</p>
<h4>Definisi &amp; notasi</h4><p>Stock split tidak mengubah nilai ekonomi opsi karena strike dan ukuran kontrak disesuaikan proporsional.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi K dengan faktor split dan kalikan jumlah lembar saham dengan faktor split yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Jika saham B melakukan stock split 2:1 saat investor memegang 5 kontrak Put K = Rp7.500 (500 saham), posisinya otomatis disesuaikan menjadi K = Rp3.750 atas 1.000 saham (nilai nosional tetap Rp3,75 juta!). Latihan: Apakah dividen tunai reguler biasanya menurunkan strike K opsi bursa? Kunci: Umumnya tidak (itulah sebabnya dividen tunai menurunkan Call dan menaikkan Put).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju penaksiran premi wajar di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju penaksiran premi wajar Bab 15. Sumber: Hull (2022), Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Panik mengira stock split 2:1 membuat opsi Put K = 7.500 langsung untung berlipat ganda.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Menaksir premi wajar</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membahas penaksiran cepat kewajaran premi opsi tanpa model numerik rumit memakai batas bawah, paritas put-call, dan pendekatan ATM Brenner-Subrahmanyam.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menggunakan aproksimasi cepat ATM-forward c ≈ p ≈ 0,4 x S_0 x sigma x sqrt(T) untuk mengecek kewajaran kuotasi pasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir harga wajar opsi ATM dalam hitungan detik di kepala.</p>
<h4>Poin bahasan</h4><p>sigma = volatilitas tahunan (desimal), T = sisa waktu dalam tahun.</p>
<h4>Definisi &amp; notasi</h4><p>Konstanta 0,4 berasal dari 1/sqrt(2 pi) ≈ 0,3989 pada rumus Black-Scholes ATM-forward.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan 0,4 x S_0 x sigma x sqrt(T) lalu bandingkan dengan harga penawaran pasar.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp100.000, sigma = 25% (0,25), T = 0,25 tahun (3 bulan, sqrt(T) = 0,5). Taksiran ATM = 0,4 x 100.000 x 0,25 x 0,5 = Rp5.000. Jika pasar menawarkan Rp5.200, itu masih sangat wajar; bila menawarkan Rp15.000, pasar mungkin menyiratkan lonjakan volatilitas ekstrem (~75%!). Latihan: Taksir premi ATM untuk S_0 = Rp50.000, sigma = 40%, T = 1 tahun. Kunci: 0,4 x 50.000 x 0,40 x 1 = Rp8.000.</p>
<h4>Batas Cakupan</h4><p>Alat taksir cepat berbasis Black-Scholes ATM.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju pemeriksaan kewajaran kuotasi di Subbab B. Sumber: Hull (2022), Ch. 15.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus 0,4 x S_0 x sigma x sqrt(T) untuk opsi deep OTM atau deep ITM.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Menghitung volatilitas tersirat kasar (implied volatility) dari premi ATM: sigma_imp ≈ c / (0,4 x S_0 x sqrt(T)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membalik rumus untuk mengecek apakah premi pasar mahal atau murah dibanding volatilitas historis.</p>
<h4>Poin bahasan</h4><p>Implied volatility (IV) kasar vs historical volatility (HV).</p>
<h4>Definisi &amp; notasi</h4><p>Jika IV kasar jauh di atas HV historis tanpa jadwal peristiwa besar, premi opsi cenderung relatif mahal.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi premi ATM dengan (0,4 x S_0 x sqrt(T)).</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp100.000 dengan volatilitas historis 25%. Jika opsi ATM 3 bulan (sqrt = 0,5) ditawarkan di c = Rp7.000, maka sigma_imp ≈ 7.000 / (0,4 x 100.000 x 0,5) = 7.000 / 20.000 = 35% (10 poin di atas historis!). Latihan: Berapa taksiran sigma_imp bila premi ATM turun ke Rp4.000? Kunci: 4.000 / 20.000 = 20%.</p>
<h4>Batas Cakupan</h4><p>Kaitan langsung premi opsi dan ekspektasi volatilitas.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan evaluasi mahal/murah di Subbab C. Sumber: McDonald (2022), Ch. 12 &amp; Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Menilai premi Rp7.000 mahal hanya dari rupiah absolut tanpa mengonversinya ke sigma_imp.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum alasan mengapa premi opsi dapat wajar terlihat 'tinggi' menjelang rilis laporan laba (earning announcement) atau keputusan suku bunga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan lonjakan IV yang rasional (risiko peristiwa) dari kesalahan harga.</p>
<h4>Poin bahasan</h4><p>Volatility crush pasca-rilis berita.</p>
<h4>Definisi &amp; notasi</h4><p>Setelah ketidakpastian peristiwa selesai, sigma_imp langsung turun tajam sehingga harga opsi merosot meski saham bergerak sesuai arah.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kalender peristiwa penting perusahaan selama rentang (0, T].</p>
<h4>Contoh &amp; latihan</h4><p>Premi ATM 35% menjelang pengumuman laba kuartalan mencerminkan risiko lompatan harga 1 hari. Jika laba sesuai ekspektasi dan saham hanya bergerak 1%, IV jatuh ke 22% (volatility crush) sehingga baik pembeli Call maupun Put sama-sama rugi. Latihan: Siapa yang biasanya diuntungkan oleh volatility crush? Kunci: Penjual opsi (short straddle/short options), bukan pembeli.</p>
<h4>Batas Cakupan</h4><p>Wawasan pasar opsi menjelang peristiwa.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan taksiran wajar di Subbab D. Sumber: Hull (2022), Ch. 20.</p>
<h4>Kesalahan umum</h4><p>Membeli opsi mahal tepat sebelum rilis berita tanpa sadar risiko volatility crush.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat empat angka pemeriksaan kewajaran sebelum membeli: Batas Bawah, Premi Pasar, Taksiran ATM, dan sigma_imp.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki catatan disiplin verifikasi harga opsi.</p>
<h4>Poin bahasan</h4><p>Format: Batas Bawah | Kuotasi | Taksiran | sigma_imp vs HV.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak ada transaksi opsi yang dieksekusi tanpa mengecek apakah kuotasi melampaui batas bawah dan wajar secara volatilitas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis satu baris perbandingan untuk opsi kandidat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'S_0=100k, K=100k, T=0,25 | Batas Bawah Call: Rp1.980 | Kuotasi: Rp5.200 | Taksiran (HV 25%): Rp5.000 | sigma_imp: 26% (Wajar).' Latihan: Apakah kuotasi Rp5.200 layak dibeli jika HV hanya 25%? Kunci: Ya, selisih hanya 1% volatilitas.</p>
<h4>Batas Cakupan</h4><p>Disiplin pra-transaksi opsi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung taksiran di Subbab E. Sumber: McDonald (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Hanya mencatat harga kuotasi tanpa membandingkan terhadap batas bawah dan volatilitas historis.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih pengecekan konsistensi dua premi (Call dan Put) pada ATM-spot dengan menggabungkan taksiran ATM dan paritas put-call.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan taksiran Put wajar dari taksiran Call menggunakan paritas.</p>
<h4>Poin bahasan</h4><p>Gabungan c ≈ 0,4 S_0 sigma sqrt(T) (di K = F_0) dan paritas p = c + PV(K) - S_0.</p>
<h4>Definisi &amp; notasi</h4><p>Karena K = S_0 sedikit di bawah F_0, Call ATM-spot sedikit lebih mahal daripada Put ATM-spot sebesar S_0 - PV(K).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung c dari taksiran, lalu sesuaikan dengan selisih (S_0 - PV(K)) untuk mendapat p.</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = 100.000, K = 100.000, r = 6%, T = 0,25 (PV(K) = 98.511). Misal c ≈ Rp5.000; menurut paritas, p = 5.000 + 98.511 - 100.000 = Rp3.511. Latihan: Jika pasar justru menawarkan Put di Rp4.800 dan Call di Rp5.000, mana yang kemahalan? Kunci: Put kemahalan sekitar Rp1.289 (pelanggaran paritas!).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju paritas dan peluang arbitrase di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju Bab 16. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus aproksimasi sama persis untuk Call dan Put ATM-spot saat suku bunga tinggi.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Paritas dan peluang arbitrase</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menerapkan paritas put-call secara langsung untuk mendeteksi peluang arbitrase konversi (conversion) dan pembalikan (reversal) di pasar opsi.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi peluang conversion (short call + long put + long stock) ketika c - p &gt; S_0 - K e^{-rT}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung laba arbitrase bersih dari ketidakseimbangan harga Call dan Put terhadap saham.</p>
<h4>Poin bahasan</h4><p>Conversion: jual call mahal, beli put murah, beli saham, pinjam PV(K).</p>
<h4>Definisi &amp; notasi</h4><p>Laba pasti t = 0 pada conversion = (c - p) - (S_0 - K e^{-rT}) &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih pasar (c - p) dan bandingkan terhadap selisih teoretis (S_0 - PV(K)).</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = Rp50.000, K = Rp50.000, r = 8% kontinu, T = 0,5 tahun. PV(K) = 50.000 e^{-0,04} = Rp48.039,47. Teoretis c - p = 50.000 - 48.039,47 = Rp1.960,53. Di pasar: c = Rp4.800, p = Rp2.000 =&gt; c - p = Rp2.800 (&gt; Rp1.960,53!). Conversion memberi laba bebas risiko 2.800 - 1.960,53 = Rp839,47/saham. Latihan: Berapa laba total untuk 10 kontrak (1.000 saham)? Kunci: Rp839.470.</p>
<h4>Batas Cakupan</h4><p>Strategi conversion arbitrage klasik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan kasus kebalikan (reversal) di Subbab B. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengira conversion rugi bila saham jatuh ke Rp30.000 (padahal long put melindungi saham tepat di K = Rp50.000).</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi strategi reversal (long call + short put + short stock) ketika c - p &lt; S_0 - K e^{-rT}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan arus kas t = T saling menutup tepat nol pada strategi reversal.</p>
<h4>Poin bahasan</h4><p>Reversal: beli call murah, jual put mahal, short saham, tabung PV(K).</p>
<h4>Definisi &amp; notasi</h4><p>Laba pasti t = 0 pada reversal = (S_0 - K e^{-rT}) - (c - p) &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kedua cabang S_T &lt; K dan S_T &gt;= K di t = T.</p>
<h4>Contoh &amp; latihan</h4><p>Data sama (teoretis c - p = Rp1.960,53). Di pasar: c = Rp3.500, p = Rp2.500 =&gt; c - p = Rp1.000 (&lt; Rp1.960,53!). Reversal memberi laba 1.960,53 - 1.000 = Rp960,53/saham. Di t = T (tabungan menjadi Rp50.000): bila S_T &lt; 50k, Put mewajibkan kita beli saham di 50k untuk tutup short (net 0); bila S_T &gt;= 50k, Call menebus saham di 50k untuk tutup short (net 0). Latihan: Risiko praktis apa yang bisa mengganggu reversal? Kunci: Kesulitan/biaya pinjam saham untuk short-selling.</p>
<h4>Batas Cakupan</h4><p>Strategi reversal arbitrage.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan kecepatan arbitrase pasar di Subbab C. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menukar arah short/long saham antara conversion dan reversal.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana biaya transaksi, biaya pinjam saham (borrow fee), dan dividen tak terduga dapat mengubah laba di atas kertas menjadi rugi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyaring peluang arbitrase semu sebelum mengambil posisi.</p>
<h4>Poin bahasan</h4><p>Laba bersih = Laba teoretis - (komisi + bid-ask + borrow fee).</p>
<h4>Definisi &amp; notasi</h4><p>Di pasar modern, algoritma market maker menutup celah paritas dalam milidetik; peluang tersisa sering kali mencerminkan biaya pinjam saham tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan seluruh biaya friksi dari laba teoretis sebelum menyimpulkan layak eksekusi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada reversal Subbab B (laba teoretis Rp960/saham), jika biaya pinjam saham 6 bulan mencapai Rp1.100/saham, strategi tersebut sebenarnya merugi Rp140/saham! Latihan: Mengapa saham yang sangat sulit dipinjam sering menunjukkan c - p jauh di bawah S_0 - PV(K)? Kunci: Karena harga Put naik tinggi mencerminkan mahalnya biaya short-selling saham tersebut.</p>
<h4>Batas Cakupan</h4><p>Realitas mikrostruktur pasar opsi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan kalkulasi arbitrase di Subbab D. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan biaya pinjam saham pada strategi reversal.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun format lembar kerja deteksi paritas: S_0, K, PV(K), c_bid/ask, p_bid/ask, Sisi Kiri, Sisi Kanan, Sinyal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki template audit paritas put-call yang rapi.</p>
<h4>Poin bahasan</h4><p>Kolom sinyal: 'Conversion', 'Reversal', atau 'Tidak Ada'.</p>
<h4>Definisi &amp; notasi</h4><p>Sinyal hanya muncul bila selisih bersih positif melampaui total spread bid-ask.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi selalu dua uji arah (jual L vs beli R, dan jual R vs beli L).</p>
<h4>Contoh &amp; latihan</h4><p>Template menunjukkan 'Conversion' bila (c_bid - p_ask) &gt; (S_ask - PV(K)). Sebaliknya 'Reversal' bila (S_bid - PV(K)) &gt; (c_ask - p_bid). Latihan: Bila kedua ketidaksamaan bernilai salah, apa status sinyalnya? Kunci: 'Tidak Ada Arbitrase'.</p>
<h4>Batas Cakupan</h4><p>Alat bantu pemeriksaan praktis.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung paritas &amp; arbitrase di Subbab E. Sumber: McDonald (2022), Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Memakai harga tengah (mid) alih-alih harga bid/ask yang dapat dieksekusi.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung imbal hasil opsi</h3></summary>
<p><strong>Catatan:</strong> Melatih deteksi sinyal conversion/reversal pada opsi saham yang memiliki dividen tunai I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasukkan I ke persamaan c - p = S_0 - I - PV(K).</p>
<h4>Poin bahasan</h4><p>Sertakan PV dividen I sebelum menyimpulkan ada arbitrase.</p>
<h4>Definisi &amp; notasi</h4><p>Melupakan dividen I sering membuat harga pasar tampak seperti peluang reversal palsu.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung S_0 - I - PV(K) terlebih dahulu sebelum membandingkan dengan c - p.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp50.000, K = 50.000, PV(K) = Rp48.039, dividen PV I = Rp1.000. Teoretis c - p = 50.000 - 1.000 - 48.039 = Rp961. Jika pasar mengutip c = Rp3.500, p = Rp2.500 (c - p = Rp1.000), tampak murah bila lupa dividen (vs Rp1.961), tetapi sebenarnya hanya selisih Rp39 (tidak ada arbitrase berarti!). Latihan: Berapa laba conversion palsu jika seseorang mengira nilai teoretis Rp1.961 lalu membuka posisi? Kunci: Rugi sekitar Rp961 akibat dividen yang terlewat!</p>
<h4>Batas Cakupan</h4><p>Pencegahan kesalahan fatal arbitrase berdividen.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan harga pelaksanaan penutup Bab 16 di Subbab F. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan dividen yang jatuh sebelum tanggal kadaluarsa T.</p>
</details>
<details>
<summary><h3>F. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi bahwa pada saham ber-dividend yield q, nilai PV(K) dibandingkan terhadap S_0 e^{-qT}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih varian paritas yang tepat: tanpa dividen, dividen tunai I, atau indeks ber-yield q.</p>
<h4>Poin bahasan</h4><p>c - p = S_0 e^{-qT} - K e^{-rT}.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk indeks saham (seperti IDX30 atau S&amp;P 500), gunakan selalu varian kontinu S_0 e^{-qT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis aset terlebih dahulu: saham tunggal (I) vs indeks/valas (q/r_f).</p>
<h4>Contoh &amp; latihan</h4><p>Indeks S_0 = 7.000, K = 7.000, r = 6%, q = 2%, T = 0,5. Teoretis c - p = 7.000 e^{-0,01} - 7.000 e^{-0,03} = 6.930,35 - 6.793,12 = +137,23. Latihan: Bila r = q = 4%, berapa c - p pada K = S_0? Kunci: Tepat 0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju gabungan payoff dan paritas di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju Bab 17. Sumber: Hull (2022), Ch. 11.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan S_0 dengan r domestik alih-alih dividend yield q.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan imbal hasil dan paritas</h2></summary>
<p><strong>Catatan:</strong> Bab 17 memadukan perhitungan harga melalui paritas put-call di t = 0 dengan evaluasi profil payoff &amp; profit di t = T dalam satu soal terpadu.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Memetakan dua tahap: (1) temukan premi opsi yang hilang via paritas di t = 0; (2) bangun tabel profit strategi gabungan di t = T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi kedua tahap secara berurutan tanpa kehilangan konsistensi angka.</p>
<h4>Poin bahasan</h4><p>Alur: input t = 0 -&gt; paritas (cari c atau p) -&gt; strategi &amp; profit t = T.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan kecil pada tahap paritas akan menggeser BEP dan seluruh baris profit tahap kedua.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat data (S_0, K, r, T, premi diketahui) lalu pastikan harga opsi kedua terhitung dulu.</p>
<h4>Contoh &amp; latihan</h4><p>Diketahui S_0 = Rp40.000, K = Rp40.000, r = 6% kontinu, T = 0,5 tahun, dan premi Call c = Rp3.200 (tidak ada dividen). Pembaca diminta mencari premi Put Eropa p lalu menghitung profit straddle (Long Call + Long Put) di S_T = 30.000, 40.000, dan 50.000. Latihan: Langkah pertama apa yang wajib dilakukan? Kunci: Hitung PV(K) = 40.000 e^{-0,03} = Rp38.817,82.</p>
<h4>Batas Cakupan</h4><p>Integrasi Bab 1-3, 7, dan 9.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju perhitungan utuh di Subbab B. Sumber: Hull (2022), Ch. 11-12.</p>
<h4>Kesalahan umum</h4><p>Langsung menaksir premi put sama dengan call (Rp3.200) tanpa menghitung paritas.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung harga put wajar p dan mengevaluasi profit straddle pada ketiga titik S_T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh p, total debit straddle, kedua titik BEP, dan profit tiap skenario.</p>
<h4>Poin bahasan</h4><p>p = c + PV(K) - S_0; Total Debit = c + p.</p>
<h4>Definisi &amp; notasi</h4><p>Pada K = S_0 dengan r &gt; 0, selalu berlaku p &lt; c.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung p, jumlahkan c + p, lalu hitung max(S_T - K, 0) + max(K - S_T, 0) - (c + p).</p>
<h4>Contoh &amp; latihan</h4><p>p = 3.200 + 38.817,82 - 40.000 = Rp2.017,82. Total debit straddle = 3.200 + 2.017,82 = Rp5.217,82. BEP bawah = Rp34.782,18; BEP atas = Rp45.217,82. S_T = 30.000: payoff 10.000, profit +Rp4.782,18. S_T = 40.000: profit -Rp5.217,82. S_T = 50.000: payoff 10.000, profit +Rp4.782,18. Latihan: Bila saham naik ke Rp46.000, apakah straddle untung? Kunci: Ya, payoff 6.000 - 5.217,82 = +Rp782,18.</p>
<h4>Batas Cakupan</h4><p>Penyelesaian lengkap dua tahap.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil di Subbab C. Sumber: McDonald (2022), Ch. 3 &amp; Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Menghitung BEP straddle hanya dari salah satu premi (lupa menjumlahkan c + p).</p>
</details>
<details>
<summary><h3>C. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Menguji simetri payoff straddle (di S_T = 30k dan 50k hasilnya identik) dan mengecek c - p terhadap S_0 - PV(K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan audit dua arah pada soal gabungan.</p>
<h4>Poin bahasan</h4><p>Uji simetri: |30.000 - 40.000| = |50.000 - 40.000| = 10.000.</p>
<h4>Definisi &amp; notasi</h4><p>Pada straddle murni, keuntungan di jarak d di bawah K tepat sama dengan keuntungan di jarak d di atas K.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek kedua persamaan: (1) c - p = S_0 - PV(K); (2) Profit(K - d) = Profit(K + d).</p>
<h4>Contoh &amp; latihan</h4><p>Cek 1: c - p = 3.200 - 2.017,82 = 1.182,18; S_0 - PV(K) = 40.000 - 38.817,82 = 1.182,18 (identik!). Cek 2: Profit(30k) = Profit(50k) = +Rp4.782,18 (identik!). Latihan: Jika ada yang mendapat Profit(30k) berbeda dari Profit(50k), apa kesalahannya? Kunci: Salah hitung salah satu payoff atau premi.</p>
<h4>Batas Cakupan</h4><p>Audit ganda soal lintas-bab.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan strategi di Subbab D. Sumber: Hull (2022), Ch. 11-12.</p>
<h4>Kesalahan umum</h4><p>Melupakan cek paritas setelah menghitung harga opsi kedua.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kapan strategi straddle layak dipilih dibanding membeli saham langsung atau forward.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan taruhan arah (directional) dari taruhan volatilitas (non-directional).</p>
<h4>Poin bahasan</h4><p>Straddle = taruhan pergerakan besar (naik atau turun &gt; 13%).</p>
<h4>Definisi &amp; notasi</h4><p>Pada debit Rp5.218 dari S_0 = 40.000, saham harus bergerak lebih dari 5.218/40.000 ≈ 13,04% ke salah satu arah dalam 6 bulan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung persentase pergerakan impas = (c + p) / S_0 x 100%.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Straddle Rp5.218 menuntut pergerakan harga &gt; 13,04% naik (&gt; Rp45.218) atau turun (&lt; Rp34.782) dalam 6 bulan. Bila investor hanya memperkirakan gerak 5%-8%, straddle berisiko besar merugi.' Latihan: Apa strategi sebaliknya bila investor yakin saham akan diam di kisaran Rp38.000-Rp42.000? Kunci: Short straddle (atau iron condor untuk membatasi risiko ekstrem).</p>
<h4>Batas Cakupan</h4><p>Interpretasi probabilitas praktis.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek harga pelaksanaan penutup Bab 17 di Subbab E. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Membeli straddle hanya karena merasa 'saham akan ramai' tanpa menghitung ambang 13,04%.</p>
</details>
<details>
<summary><h3>E. Memeriksa harga pelaksanaan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kebutuhan gerak impas bila strike digeser ke ATM-forward (K = F_0) alih-alih ATM-spot (K = S_0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung F_0 dan melihat apakah straddle di K = F_0 lebih seimbang.</p>
<h4>Poin bahasan</h4><p>F_0 = 40.000 e^{0,03} = Rp41.218,18.</p>
<h4>Definisi &amp; notasi</h4><p>Pada K = F_0, c dan p tepat sama besar sehingga biaya kedua sisi seimbang.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung F_0 dan bandingkan letak tengah kurva payoff.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk K = 40.000 (ATM-spot), titik tengah rugi maks berada di bawah harga forward Rp41.218. Bila investor memilih K = Rp41.218 (ATM-forward), posisi menjadi netral terhadap ekspektasi drift suku bunga bebas risiko. Latihan: Berapa nilai c dibanding p bila K = Rp41.218? Kunci: Tepat sama (c = p).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju studi kasus puncak di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus strategi opsi sederhana Bab 18. Sumber: Hull (2022), Ch. 11-12.</p>
<h4>Kesalahan umum</h4><p>Mengira titik netral opsi Eropa selalu berada tepat di S_0.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus strategi opsi sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menerapkan seluruh konsep Buku 27 pada satu studi kasus portofolio saham: membandingkan tanpa proteksi, protective put, dan collar (zero-cost collar).</p>
<details>
<summary><h3>A. Membaca data pasar</h3></summary>
<p><strong>Catatan:</strong> Menyusun parameter lengkap studi kasus: investor memegang 1.000 saham X (S_0 = Rp10.000, nilai Rp10 juta), horizon T = 0,5 tahun, r = 6% kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan tiga alternatif perlindungan beserta harga opsi pasar.</p>
<h4>Poin bahasan</h4><p>S_0 = 10.000, Q = 1.000 saham, T = 0,5, r = 6%, Put K_1 = 9.000 (p = Rp400), Call K_2 = 11.400 (c = Rp400).</p>
<h4>Definisi &amp; notasi</h4><p>Dengan membeli Put K_1 = 9.000 dan menjual Call K_2 = 11.400 yang sama-sama berharga Rp400, terbentuk zero-cost collar (biaya premi bersih = Rp0).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat seluruh data kasus dan identifikasi profil risiko masing-masing opsi.</p>
<h4>Contoh &amp; latihan</h4><p>Investor memegang 1.000 saham X senilai Rp10 juta. Pilihan 1: tahan saham saja (tanpa proteksi). Pilihan 2: Protective Put (beli 10 kontrak Put K=9.000 @ Rp400 =&gt; biaya Rp400.000). Pilihan 3: Zero-Cost Collar (beli Put K=9.000 @ Rp400 + jual Call K=11.400 @ Rp400 =&gt; biaya Rp0). Latihan: Mengapa Call K = 11.400 dijual dalam strategi collar? Kunci: Untuk membiayai pembelian Put K = 9.000 agar tidak keluar uang tunai premi.</p>
<h4>Batas Cakupan</h4><p>Satu studi kasus terpadu sepanjang Bab 18.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan lengkap ketiga strategi di Subbab B. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Mengira zero-cost collar tidak memiliki biaya peluang (opportunity cost) saat saham melonjak.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai bersih portofolio (dalam juta rupiah) ketiga strategi pada 5 titik S_T: 7.000, 9.000, 10.000, 11.400, dan 13.000.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan lantai rugi dan plafon untung ketiga alternatif secara kuantitatif.</p>
<h4>Poin bahasan</h4><p>Tabel 3 strategi x 5 skenario harga akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Zero-cost collar mengunci hasil di rentang [Rp9,0 jt, Rp11,4 jt] tanpa biaya premi awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai akhir = Q x S_T + payoff opsi - premi bersih untuk setiap baris.</p>
<h4>Contoh &amp; latihan</h4><p>S_T=7.000: Saham Rp7,0 jt | Prot.Put Rp8,6 jt | Collar Rp9,0 jt. S_T=9.000: Rp9,0 jt | Rp8,6 jt | Rp9,0 jt. S_T=10.000: Rp10,0 jt | Rp9,6 jt | Rp10,0 jt. S_T=11.400: Rp11,4 jt | Rp11,0 jt | Rp11,4 jt. S_T=13.000: Rp13,0 jt | Rp12,6 jt | Rp11,4 jt. Latihan: Pada S_T = Rp13.000, berapa keuntungan yang dikorbankan Collar dibanding Saham saja? Kunci: Rp1,6 juta (Rp13,0 jt - Rp11,4 jt).</p>
<h4>Batas Cakupan</h4><p>Perbandingan angka lengkap tiga strategi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan pemilihan strategi di Subbab C. Sumber: McDonald (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Lupa memotong premi Rp400.000 pada strategi Protective Put di skenario S_T = 13.000.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menilai kecocokan masing-masing strategi sesuai profil risiko investor: rugi maksimum, biaya premi, dan keterbukaan potensi naik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimpulkan keunggulan Zero-Cost Collar ketika dana kas premi terbatas.</p>
<h4>Poin bahasan</h4><p>Perbandingan: Tanpa Hedge (rugi tak berbatas di bawah, naik bebas), Prot.Put (rugi maks -14%, premi 4%), Collar (rugi maks -10%, laba maks +14%, premi 0%).</p>
<h4>Definisi &amp; notasi</h4><p>Collar memberikan rentang hasil simetris [-10%, +14%] dibanding modal Rp10 juta tanpa menguras kas premi.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan batas bawah &amp; atas dengan tujuan keuangan investor.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Zero-Cost Collar paling ideal jika investor butuh kepastian dana minimal Rp9,0 juta dalam 6 bulan tanpa ingin membayar premi Rp400.000, serta bersedia membatasi kenaikan di Rp11,4 juta (+14%). Protective Put lebih baik jika investor yakin potensi reli jauh di atas Rp13.000.' Latihan: Pada skenario harga berapa Protective Put kembali mengungguli Collar? Kunci: Saat S_T &gt; Rp11.800 (Rp11,4 jt + Rp0,4 jt premi).</p>
<h4>Batas Cakupan</h4><p>Keputusan berbasis trade-off terukur.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan ringkas di Subbab D. Sumber: Hull (2022), Ch. 12.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan Collar selalu unggul karena biayanya Rp0 tanpa menyebut batas atas Rp11,4 juta.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Merancang ringkasan laporan satu paragraf berisi posisi saham, spesifikasi opsi, tabel rentang hasil, dan syarat penutupan dini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyampaikan rekomendasi opsi secara ringkas dan transparan.</p>
<h4>Poin bahasan</h4><p>Format: Posisi Awal | Rekomendasi | Rentang Hasil | Catatan Risiko.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan opsi selalu mencantumkan lantai kerugian, plafon keuntungan, dan tanggal jatuh tempo.</p>
<h4>Rumus &amp; prosedur</h4><p>Rangkai 4 poin tersebut dalam bahasa Indonesia baku.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Portofolio 1.000 saham X (Rp10,0 jt, 6 bulan). Direkomendasikan Zero-Cost Collar: beli 10 Put K=9.000 (@ Rp400) dan jual 10 Call K=11.400 (@ Rp400), biaya bersih Rp0. Nilai portofolio terlindungi di rentang Rp9,0 jt (-10%) hingga Rp11,4 jt (+14%). Risiko utama: biaya peluang bila S_T &gt; Rp11.400.' Latihan: Tambahkan 1 syarat eksekusi untuk memastikan benar-benar zero-cost. Kunci: Eksekusi kedua kaki secara bersamaan (combo order) agar terhindar dari risiko pergeseran harga.</p>
<h4>Batas Cakupan</h4><p>Format pelaporan praktis kasus puncak.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir seluruh Rumpun 06 di Subbab E. Sumber: McDonald (2022), Ch. 3 &amp; Ch. 9.</p>
<h4>Kesalahan umum</h4><p>Mengeksekusi kedua kaki collar di hari berbeda sehingga meleset dari harga Rp400.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum peta konsep keseluruhan Rumpun 06 (Pengantar Instrumen Derivatif): Forwards/Futures (Buku 25), Swaps (Buku 26), dan Opsi (Buku 27).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan instrumen linear tanpa premi (forward/swap) dari instrumen non-linear berpremi (opsi).</p>
<h4>Poin bahasan</h4><p>Sintesis Rumpun 06 (Buku 25-27).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus inti Buku 27: Call = max(S_T - K, 0); Put = max(K - S_T, 0); Paritas Eropa c + K e^{-rT} = p + S_0 - I.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun satu lembar perbandingan akhir ketiga instrumen derivatif utama.</p>
<h4>Contoh &amp; latihan</h4><p>Peta akhir: (1) Forward/Futures (Buku 25): kewajiban tunggal linear, F_0 = (S_0+U-I)e^{rT}; (2) Interest Rate Swap (Buku 26): rangkaian pertukaran bunga bersih linear, V = B_float - B_fix; (3) Opsi (Buku 27): hak asimetris berpremi, c + PV(K) = p + S_0 - I. Latihan: Instrumen mana dari ketiganya yang tidak membatasi potensi keuntungan di atas K saat melindungi risiko turun? Kunci: Long Put (opsi jual) pada strategi protective put.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 27.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 27 dalam Rumpun 06. Pengantar Instrumen Derivatif. Sumber: Hull (2022), Ch. 1, Ch. 5, Ch. 7, Ch. 10-12.</p>
<h4>Kesalahan umum</h4><p>Menutup catatan tanpa membedakan instrumen kewajiban (forward/swap) dari instrumen hak (opsi).</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks instrumen opsi dan derivatif resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Hull, J. C. (2022). <em>Options, Futures, and Other Derivatives</em> (11th ed., Ch. 10-12, Ch. 15, &amp; Ch. 19-20). Pearson Education.</li>
<li>McDonald, R. L. (2022). <em>Derivatives Markets</em> (3rd ed., Ch. 2-3, Ch. 9, &amp; Ch. 12). Pearson Education.</li>
</ul>
</details>
