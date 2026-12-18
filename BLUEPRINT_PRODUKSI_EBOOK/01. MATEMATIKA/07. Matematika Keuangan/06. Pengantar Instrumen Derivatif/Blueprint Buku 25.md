<h1>Forwards dan Futures: Harga Tanpa-Arbitrase</h1>

<h2>Daftar Bab Buku 25</h2>
<p><strong>Batas Cakupan:</strong> mekanisme kontrak forward OTC dan futures bursa beserta margin harian, rumus harga forward tanpa arbitrase (aset tanpa pendapatan, ber-yield, berdividen diskrit, dan komoditas dengan biaya simpan serta convenience yield), pembuktian cash-and-carry dan reverse cash-and-carry, valuasi kontrak berjalan, basis dan konvergensi, struktur tabel harga forward, lindung nilai, risiko kredit pihak lawan, serta kajian kasus penguncian harga panen. Swap suku bunga dibahas di Buku 26 dan opsi di Buku 27.</p>
<ol>
<li>Bab 1: Gagasan kontrak forward</li>
<li>Bab 2: Gagasan kontrak futures</li>
<li>Bab 3: Harga forward tanpa arbitrase</li>
<li>Bab 4: Prinsip tanpa arbitrase</li>
<li>Bab 5: Imbal hasil aset dan harga forward</li>
<li>Bab 6: Forward pada aset berdividen</li>
<li>Bab 7: Nilai kontrak forward</li>
<li>Bab 8: Basis dan konvergensi harga</li>
<li>Bab 9: Tabel harga forward</li>
<li>Bab 10: Lindung nilai dengan forward</li>
<li>Bab 11: Kesalahan umum harga forward</li>
<li>Bab 12: Latihan harga forward</li>
<li>Bab 13: Latihan nilai kontrak</li>
<li>Bab 14: Soal cerita eksportir</li>
<li>Bab 15: Menaksir biaya simpan</li>
<li>Bab 16: Forward dan risiko kredit</li>
<li>Bab 17: Gabungan harga dan lindung nilai</li>
<li>Bab 18: Kajian kasus penguncian harga panen</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kontrak forward</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan kontrak forward sebagai perjanjian bilateral untuk membeli atau menjual suatu aset pada tanggal jatuh tempo tertentu dengan harga pengiriman yang disepakati hari ini.</p>
<details>
<summary><h3>A. Kesepakatan beli di masa depan</h3></summary>
<p><strong>Catatan:</strong> Memahami struktur posisi panjang (long/pembeli) dan posisi pendek (short/penjual) pada kontrak forward OTC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan hak dan kewajiban pihak long dan short pada kontrak forward tanpa pertukaran uang di awal.</p>
<h4>Poin bahasan</h4><p>Posisi long (wajib membeli), posisi short (wajib menjual), aset dasar S, tanggal jatuh tempo T.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kontrak forward, nilai awal kontrak saat dinegosiasikan adalah f_0 = 0; tidak ada premi awal yang dibayarkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan aset dasar dan ukuran kontrak; (2) tetapkan tanggal jatuh tempo T; (3) identifikasi pihak long dan short.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah pabrik roti menyepakati kontrak forward untuk membeli 10 ton gandum pada 6 bulan mendatang (T = 0,5) seharga Rp6.200/kg. Pabrik berada di posisi long (wajib beli 10 ton), pemasok di posisi short (wajib jual 10 ton). Latihan: Jika harga pasar saat jatuh tempo menjadi Rp6.800/kg, siapa yang diuntungkan dari kontrak ini? Kunci: Pihak long (pabrik roti) untung Rp600/kg x 10.000 kg = Rp6.000.000.</p>
<h4>Batas Cakupan</h4><p>Kontrak forward adalah kesepakatan wajib bilateral OTC, bukan opsi yang memberi hak memilih.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju konsep harga pengiriman yang disepakati di Subbab B. Sumber: Hull (2022), Ch. 1 &amp; Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira pembeli kontrak forward boleh membatalkan transaksi jika harga spot turun.</p>
</details>
<details>
<summary><h3>B. Harga yang disepakati</h3></summary>
<p><strong>Catatan:</strong> Membedakan harga pengiriman (delivery price K) yang dikunci tetap dengan harga pasar spot S_t yang berubah setiap hari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung payoff akhir pihak long dan short dari selisih S_T dan K.</p>
<h4>Poin bahasan</h4><p>Harga pengiriman K = F_0 (saat inisiasi); harga spot akhir S_T.</p>
<h4>Definisi &amp; notasi</h4><p>Payoff long saat jatuh tempo: S_T - K. Payoff short saat jatuh tempo: K - S_T. Permainan berjumlah nol (zero-sum).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung S_T - K per unit, lalu kalikan dengan total kuantitas kontrak Q.</p>
<h4>Contoh &amp; latihan</h4><p>Jika K = Rp15.000/USD untuk kontrak forward Q = USD 100.000 dan saat jatuh tempo S_T = Rp15.450/USD, payoff long = (15.450 - 15.000) x 100.000 = +Rp45.000.000, sedangkan payoff short = -Rp45.000.000. Latihan: Hitung payoff long bila S_T = Rp14.700/USD. Kunci: (14.700 - 15.000) x 100.000 = -Rp30.000.000.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada perhitungan payoff pada saat jatuh tempo T.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh kontrak komoditas fisik di Subbab C. Sumber: McDonald (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menukar tanda payoff sehingga menulis payoff long sebagai K - S_T.</p>
</details>
<details>
<summary><h3>C. Contoh komoditas</h3></summary>
<p><strong>Catatan:</strong> Menerapkan kontrak forward pada komoditas pertanian nyata dengan penyelesaian fisik maupun tunai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan arus kas penyelesaian fisik (physical delivery) dan penyelesaian tunai (cash settlement).</p>
<h4>Poin bahasan</h4><p>Penyelesaian fisik (serah terima barang) vs penyelesaian tunai (selisih harga x kuantitas).</p>
<h4>Definisi &amp; notasi</h4><p>Secara ekonomi, laba bersih kedua metode penyelesaian identik bila harga beli/jual di pasar spot tepat S_T.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat dua jalur arus kas pada tanggal T: jalur kontrak vs jalur transaksi pasar spot.</p>
<h4>Contoh &amp; latihan</h4><p>Petani kopi mengunci forward jual 5.000 kg biji kopi pada K = Rp42.000/kg. Saat panen S_T = Rp40.000/kg. Penyelesaian fisik: petani menyerahkan 5.000 kg dan menerima 5.000 x 42.000 = Rp210.000.000. Penyelesaian tunai: petani jual ke pasar Rp200.000.000 dan terima selisih (42.000 - 40.000) x 5.000 = Rp10.000.000, total tetap Rp210.000.000. Latihan: Berapa total penerimaan petani bila S_T = Rp45.000/kg? Kunci: Tetap Rp210.000.000 (jual spot Rp225.000.000 dikurangi bayar selisih Rp15.000.000).</p>
<h4>Batas Cakupan</h4><p>Mengabaikan biaya angkut dan perbedaan mutu lokal antar lokasi pengiriman.</p>
<h4>Keterkaitan</h4><p>Mengantar ke verifikasi hasil perhitungan payoff di Subbab D. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Mengira penyelesaian tunai menghilangkan seluruh pendapatan dari komoditas fisik.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi zero-sum: jumlah payoff long dan payoff short harus selalu tepat sama dengan nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan hitung tanda maupun satuan kuantitas pada transaksi forward.</p>
<h4>Poin bahasan</h4><p>Uji zero-sum: Payoff_long + Payoff_short = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa biaya transaksi dan gagal bayar, keuntungan satu pihak persis sama dengan kerugian pihak lawan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan hasil long dan short; periksa pula kesesuaian satuan harga (misal per kg vs per ton).</p>
<h4>Contoh &amp; latihan</h4><p>Pada kontrak 2 ton kakao (2.000 kg) dengan K = Rp50.000/kg dan S_T = Rp52.500/kg, long untung +Rp5.000.000 dan short rugi -Rp5.000.000; jumlah = 0. Latihan: Jika ada analis menulis 'long untung Rp5.000 karena 2 x 2.500', kesalahan apa yang terjadi? Kunci: Salah satuan; 2 ton harus dikonversi menjadi 2.000 kg sehingga hasil benar Rp5.000.000.</p>
<h4>Batas Cakupan</h4><p>Audit kewajaran tanda dan satuan kuantitas kontrak.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung harga forward dasar di Subbab E. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengalikan selisih harga per kilogram langsung dengan jumlah dalam satuan ton.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan awal harga forward F_0 dari harga spot S_0 dan bunga sederhana/diskrit r untuk jatuh tempo T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung F_0 = S_0 (1 + r)^T pada aset tanpa pendapatan dan tanpa biaya simpan.</p>
<h4>Poin bahasan</h4><p>Harga spot S_0, suku bunga bebas risiko r, tenor T dalam tahun.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk pemajemukan tahunan diskrit pada aset tanpa dividen: F_0 = S_0 (1 + r)^T.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi tenor bulan ke tahun (T = bulan/12), lalu hitung S_0 dikali (1 + r)^T.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah saham tak berdividen bernilai S_0 = Rp100.000 dengan suku bunga bebas risiko r = 8% per tahun dan T = 1 tahun. Harga forward teoretis adalah F_0 = 100.000 x (1,08)^1 = Rp108.000. Latihan: Hitung F_0 untuk T = 0,5 tahun dengan r = 8% tahunan. Kunci: 100.000 x (1,08)^0,5 = 100.000 x 1,03923 = Rp103.923.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada aset keuangan tanpa dividen dan pemajemukan diskrit sederhana.</p>
<h4>Keterkaitan</h4><p>Memantapkan hitungan awal sebelum pemeriksaan biaya simpan di Subbab F. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tenor dalam satuan bulan langsung sebagai eksponen T.</p>
</details>
<details>
<summary><h3>F. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi apakah suatu aset dasar memiliki biaya penyimpanan fisik (seperti gudang dan asuransi komoditas) atau tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan aset investasi keuangan (biaya simpan ~ 0) dari komoditas fisik (biaya simpan &gt; 0).</p>
<h4>Poin bahasan</h4><p>Biaya simpan diskrit U (nilai sekarang) vs biaya simpan proporsional u.</p>
<h4>Definisi &amp; notasi</h4><p>Jika aset memiliki biaya simpan dengan nilai sekarang U, maka harga forward meningkat sebesar U(1+r)^T atau Ue^{rT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kategori aset: saham/obligasi/valas umumnya tidak memiliki biaya simpan gudang; biji-bijian/logam/energi memiliki biaya simpan.</p>
<h4>Contoh &amp; latihan</h4><p>Emas batangan membutuhkan biaya sewa brankas dan asuransi Rp15.000/gram dibayar di muka hari ini (U = 15.000). Bila S_0 = Rp1.300.000/gram, r = 6%, T = 1 tahun (diskrit), maka F_0 = (1.300.000 + 15.000) x 1,06 = Rp1.393.900/gram. Latihan: Tanpa biaya simpan, berapa F_0? Kunci: 1.300.000 x 1,06 = Rp1.378.000/gram.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 mengenai pembedaan awal biaya simpan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju mekanisme kontrak futures di Bab 2. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan biaya simpan dari S_0 padahal biaya simpan menambah beban pemegang aset.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Gagasan kontrak futures</h2></summary>
<p><strong>Catatan:</strong> Bab 2 menjelaskan bagaimana kontrak futures menstandarkan kontrak forward di bursa resmi melalui lembaga kliring (CCP) dan mekanisme mark-to-market harian.</p>
<details>
<summary><h3>A. Kontrak terstandar di bursa</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kontrak forward OTC yang fleksibel dengan kontrak futures yang ukuran, mutu, dan jatuh temponya baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyebutkan empat parameter utama yang distandarkan pada bursa futures.</p>
<h4>Poin bahasan</h4><p>Ukuran kontrak (lot size), mutu/grade, tanggal pengiriman, batas pergerakan harga harian, lembaga kliring (CCP).</p>
<h4>Definisi &amp; notasi</h4><p>Lembaga kliring (central counterparty) berdiri di antara pembeli dan penjual untuk meminimalkan risiko gagal bayar bilateral.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel perbandingan 2 kolom: Forward (OTC, fleksibel, risiko pihak lawan) vs Futures (bursa, baku, margin harian).</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak futures emas COMEX distandarkan 100 troy ons per lot dengan kemurnian minimal 99,5% dan bulan pengiriman tertentu. Sebaliknya, kontrak forward bank dapat dibuat untuk 37 troy ons dengan tanggal bebas. Latihan: Mengapa bursa menstandarkan ukuran dan mutu? Kunci: Untuk menciptakan likuiditas tinggi sehingga posisi mudah ditutup (offset) sebelum jatuh tempo.</p>
<h4>Batas Cakupan</h4><p>Cakupan perbandingan struktural dasar tanpa aturan bursa yurisdiksi spesifik.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju mekanisme margin harian di Subbab B. Sumber: Hull (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menganggap kontrak futures dapat dinegosiasikan ukurannya sesuka hati oleh dua investor ritel.</p>
</details>
<details>
<summary><h3>B. Margin harian</h3></summary>
<p><strong>Catatan:</strong> Memahami cara kerja margin awal (initial margin), margin pemeliharaan (maintenance margin), dan panggilan margin (margin call).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak saldo akun margin dari hari ke hari akibat perubahan harga penyelesaian (settlement price).</p>
<h4>Poin bahasan</h4><p>Margin awal M_0, margin pemeliharaan M_m, variation margin, margin call.</p>
<h4>Definisi &amp; notasi</h4><p>Jika saldo akun turun di bawah maintenance margin M_m, nasabah wajib menambah kas hingga kembali ke margin awal M_0 (bukan sekadar ke M_m).</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap akhir hari: hitung perubahan harga x ukuran kontrak; tambahkan ke saldo long (kurangkan dari short); cek apakah saldo &lt; M_m.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak futures 1 lot = 100 unit. M_0 = Rp10.000.000, M_m = Rp7.500.000. Posisi long masuk di harga Rp500.000. Hari 1 harga turun ke Rp480.000: rugi = 20.000 x 100 = Rp2.000.000, saldo = Rp8.000.000 (&gt; M_m, aman). Hari 2 harga turun lagi ke Rp470.000: rugi = Rp1.000.000, saldo = Rp7.000.000 (&lt; M_m). Margin call wajib top-up Rp10.000.000 - Rp7.000.000 = Rp3.000.000. Latihan: Berapa top-up jika hanya diminta kembali ke M_m? (Salah tafsir umum!). Kunci: Aturan baku bursa mengembalikan ke M_0 (Rp3.000.000), bukan Rp500.000.</p>
<h4>Batas Cakupan</h4><p>Tidak memperhitungkan bunga saldo kas margin atau biaya komisi broker.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju simulasi multi-hari di Subbab C. Sumber: Hull (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Menyetor margin call hanya sampai batas maintenance margin, bukan initial margin.</p>
</details>
<details>
<summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel mark-to-market 4 hari penuh dan memverifikasi total arus kas kumulatif terhadap selisih harga masuk-keluar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa total untung/rugi harian futures sama dengan (F_akhir - F_awal) x ukuran kontrak.</p>
<h4>Poin bahasan</h4><p>Tabel harian: Harga settlement, laba/rugi harian, laba/rugi kumulatif, saldo margin.</p>
<h4>Definisi &amp; notasi</h4><p>Sigma laba/rugi harian = (F_T - F_0) x Q.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun baris dari Hari 0 sampai Hari 4, jumlahkan kolom laba/rugi harian, lalu bandingkan dengan (F_4 - F_0) x Q.</p>
<h4>Contoh &amp; latihan</h4><p>Posisi short 500 unit pada F_0 = Rp20.000, M_0 = Rp2.000.000, M_m = Rp1.400.000. Hari 1: F_1 = Rp20.500 (rugi Rp250.000, saldo Rp1.750.000). Hari 2: F_2 = Rp19.800 (untung Rp350.000, saldo Rp2.100.000). Hari 3: F_3 = Rp19.600 (untung Rp100.000, saldo Rp2.200.000). Total harian = -250 + 350 + 100 = +Rp200.000. Cek langsung: (20.000 - 19.600) x 500 = +Rp200.000. Latihan: Berapa laba/rugi short bila Hari 4 harga naik ke Rp20.200? Kunci: (19.600 - 20.200) x 500 = -Rp300.000 (kumulatif menjadi -Rp100.000).</p>
<h4>Batas Cakupan</h4><p>Asumsi tidak ada penarikan keuntungan margin di tengah periode.</p>
<h4>Keterkaitan</h4><p>Mengarah pada audit hasil saldo harian di Subbab D. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tanda positif saat harga naik untuk posisi short.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi saldo akhir akun margin dengan persamaan: Saldo akhir = M_0 + Total Setoran Tambahan + Laba/Rugi Kumulatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi selisih pembukuan satu hari pada tabel mark-to-market.</p>
<h4>Poin bahasan</h4><p>Rekonsiliasi saldo margin akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Saldo_T = M_0 + Sigma Margin_Call + Sigma Laba/Rugi_Harian - Sigma Penarikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung sisi kanan persamaan secara terpisah dan pastikan tepat sama dengan angka saldo pada baris terakhir tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus Subbab B (2 hari): M_0 = 10.000.000, rugi kumulatif = -3.000.000, margin call = +3.000.000. Saldo akhir setelah top-up = 10.000.000 + 3.000.000 - 3.000.000 = Rp10.000.000. Latihan: Jika nasabah menarik surplus Rp500.000 saat saldo mencapai Rp10.500.000, berapa saldo barunya? Kunci: Rp10.000.000.</p>
<h4>Batas Cakupan</h4><p>Validasi aritmetika rekening futures.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan biaya simpan pada harga futures di Subbab E. Sumber: Hull (2022), Ch. 2.</p>
<h4>Kesalahan umum</h4><p>Melupakan penambahan setoran margin call saat merekonsiliasi saldo akhir.</p>
</details>
<details>
<summary><h3>E. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa dalam kondisi suku bunga konstan, harga teoretis futures sama dengan harga teoretis forward dengan biaya simpan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyatakan kondisi kapan harga futures dapat sedikit berbeda dari forward (korelasi positif/negatif dengan suku bunga).</p>
<h4>Poin bahasan</h4><p>Teorema ekuivalensi forward-futures saat suku bunga deterministik.</p>
<h4>Definisi &amp; notasi</h4><p>Jika suku bunga bebas risiko konstan atau deterministik, F_futures = F_forward; bila suku bunga berkorelasi positif dengan harga aset, futures cenderung sedikit lebih tinggi dari forward.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek asumsi: bila soal tidak memodelkan volatilitas suku bunga, gunakan rumus biaya simpan yang sama dengan forward.</p>
<h4>Contoh &amp; latihan</h4><p>Pada komoditas jagung dengan S_0 = Rp4.000/kg, suku bunga konstan r = 5% dan biaya simpan u = 2% per tahun kontinu (T = 1), baik harga forward maupun futures teoretis sama-sama F_0 = 4.000 e^{0,07} ≈ Rp4.290/kg. Latihan: Apa penyebab utama sedikit perbedaan harga futures dan forward saat suku bunga acak? Kunci: Efek arus kas harian mark-to-market yang harus diinvestasikan ulang atau didanai pada suku bunga berubah-ubah.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 sebelum penurunan formal harga tanpa arbitrase di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju harga forward tanpa arbitrase di Bab 3. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menganggap harga futures dan forward selalu identik bahkan ketika suku bunga sangat volatil dan berkorelasi kuat.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Harga forward tanpa arbitrase</h2></summary>
<p><strong>Catatan:</strong> Bab 3 menurunkan rumus harga forward tanpa arbitrase F_0 = S_0 e^{rT} dan memperluasnya dengan biaya simpan kontinu maupun diskrit.</p>
<details>
<summary><h3>A. Biaya simpan dan bunga</h3></summary>
<p><strong>Catatan:</strong> Memahami konsep cost of carry c = r + u - y yang menggabungkan biaya pendanaan, biaya simpan, dan imbal hasil kenyamanan/pendapatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun rumus F_0 = S_0 e^{cT} untuk aset investasi dan komoditas.</p>
<h4>Poin bahasan</h4><p>Suku bunga bebas risiko r, biaya simpan proporsional u, imbal hasil/dividen q atau convenience yield y.</p>
<h4>Definisi &amp; notasi</h4><p>Rumus kontinu umum: F_0 = S_0 e^{(r + u - q - y)T}. Untuk aset tanpa pendapatan dan tanpa biaya simpan: F_0 = S_0 e^{rT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi semua komponen carry positif (bunga r, biaya simpan u) dan negatif (pendapatan q, convenience yield y), lalu masukkan ke eksponen.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah aset bernilai S_0 = Rp50.000 memiliki suku bunga kontinu r = 6%, biaya simpan u = 1,5%, dan tanpa pendapatan (q = 0, y = 0) untuk T = 1 tahun. Maka c = 0,075 dan F_0 = 50.000 e^{0,075} ≈ Rp53.894. Latihan: Hitung F_0 jika r = 6%, q = 2%, u = 0, y = 0, T = 0,5. Kunci: 50.000 e^{(0,06-0,02)(0,5)} = 50.000 e^{0,02} ≈ Rp51.010.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada pasar tanpa friksi, biaya transaksi nol, dan suku bunga pinjam = simpan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju contoh kasus numerik kontinu vs diskrit di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan q atau y alih-alih mengurangkannya dari biaya pendanaan r.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung harga forward pada dua kasus: pemajemukan kontinu e^{rT} dan biaya simpan bernilai uang tetap U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus F_0 = (S_0 + U) e^{rT} untuk biaya simpan tetap yang diketahui jadwalnya.</p>
<h4>Poin bahasan</h4><p>U = nilai sekarang (PV) seluruh biaya simpan selama umur kontrak.</p>
<h4>Definisi &amp; notasi</h4><p>Diskontokan terlebih dahulu biaya simpan yang dibayar di masa depan ke waktu t = 0 sebelum menambahkannya ke S_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung PV tiap pembayaran biaya simpan: U = Sigma c_i e^{-r t_i}; (2) hitung F_0 = (S_0 + U) e^{rT}.</p>
<h4>Contoh &amp; latihan</h4><p>Minyak mentah spot S_0 = USD 80/barel. Biaya simpan USD 1/barel dibayar di akhir bulan ke-3 (t = 0,25) dan akhir bulan ke-6 (t = 0,5). Kontrak T = 0,5 tahun, r = 4% kontinu. U = 1 e^{-0,01} + 1 e^{-0,02} = 0,99005 + 0,98020 = USD 1,97025. Maka F_0 = (80 + 1,97025) e^{0,02} = 81,97025 x 1,02020 = USD 83,63/barel. Latihan: Bila biaya simpan USD 2 dibayar di awal (t = 0), berapa F_0? Kunci: (80 + 2) e^{0,02} = USD 83,66/barel.</p>
<h4>Batas Cakupan</h4><p>Tidak memasukkan convenience yield pada contoh biaya murni ini.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan kewajaran hasil di Subbab C. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Menambahkan biaya simpan nominal USD 2 langsung ke S_0 tanpa mendiskontokannya ke t = 0.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi bahwa F_0 &gt; S_0 (contango) ketika biaya carry positif dan F_0 &lt; S_0 (backwardation) ketika q atau y melebihi r + u.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan tanda eksponen dari perbandingan cepat F_0 dan S_0.</p>
<h4>Poin bahasan</h4><p>Contango (F_0 &gt; S_0) vs normal backwardation / inverted market (F_0 &lt; S_0).</p>
<h4>Definisi &amp; notasi</h4><p>Karena e^x &gt; 1 untuk x &gt; 0 dan e^x &lt; 1 untuk x &lt; 0, tanda c = r + u - q - y langsung menentukan apakah F_0 di atas atau di bawah S_0.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda (r + u - q - y): jika positif wajib F_0 &gt; S_0; jika negatif wajib F_0 &lt; S_0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada minyak mentah di Subbab B (r = 4%, u &gt; 0, q = y = 0), F_0 = USD 83,63 &gt; S_0 = USD 80 (contango, wajar). Pada saham dengan r = 5% dan dividen kontinu q = 8%, tanda r - q = -3% &lt; 0, sehingga F_0 harus lebih kecil dari S_0. Latihan: Bila seorang analis mendapat F_0 = Rp98.000 dari S_0 = Rp100.000 pada aset r = 7%, u = 0, q = 0, apa kesalahannya? Kunci: Kemungkinan besar ia memakai eksponen negatif e^{-rT} alih-alih e^{rT}.</p>
<h4>Batas Cakupan</h4><p>Uji cepat logika finansial pada setiap perhitungan harga forward.</p>
<h4>Keterkaitan</h4><p>Menuju penulisan simpulan harga wajar di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira backwardation hanya terjadi karena pasar panik, bukan karena imbal hasil q atau convenience yield y lebih tinggi dari r.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merumuskan makna ekonomi F_0: harga impas yang membuat biaya meminjam dan menahan aset hingga T sama persis dengan membeli lewat forward.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan ekuivalensi antara strategi beli-simpan (cash-and-carry) dan kontrak forward.</p>
<h4>Poin bahasan</h4><p>Ekuivalensi harga forward dan strategi cash-and-carry.</p>
<h4>Definisi &amp; notasi</h4><p>F_0 bukan ramalan terbaik harga spot masa depan E[S_T], melainkan harga tanpa arbitrase dari biaya membawa aset hingga T.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis kesimpulan dengan menegaskan bahwa F_0 ditentukan oleh S_0, r, u, q/y, dan T hari ini.</p>
<h4>Contoh &amp; latihan</h4><p>Dari S_0 = USD 80 dan F_0 = USD 83,63, kita menyimpulkan USD 83,63 adalah titik keseimbangan tanpa arbitrase untuk pengiriman 6 bulan; bukan berarti pasar yakin minyak pasti berharga USD 83,63 di bulan ke-6. Latihan: Mengapa ekspektasi kenaikan harga saham yang tinggi tidak langsung menaikkan F_0 relatif terhadap S_0? Kunci: Karena ekspektasi itu sudah tercermin di harga spot S_0.</p>
<h4>Batas Cakupan</h4><p>Membedakan konsep harga tanpa arbitrase dari prediksi statistik E[S_T].</p>
<h4>Keterkaitan</h4><p>Menyiapkan pencatatan rumus ringkas Bab 3 di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan F_0 = E[S_T] pada aset berisiko.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun kartu ringkasan rumus cost of carry dalam satu tabel rapi untuk aset tanpa pendapatan, berdividen, dan komoditas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki referensi cepat pemilihan rumus F_0 berdasarkan sifat aset dasar.</p>
<h4>Poin bahasan</h4><p>Ringkasan 4 kasus: tanpa pendapatan, dividen tunai I, dividen kontinu q, biaya simpan U/u.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat rumus merupakan kasus khusus dari F_0 = (S_0 + U - I) e^{(r + u - q - y)T}.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kolom: Jenis aset, Arus kas/biaya, Rumus F_0 kontinu, Contoh singkat.</p>
<h4>Contoh &amp; latihan</h4><p>Rekap: (1) Tanpa pendapatan: S_0 e^{rT}; (2) Dividen tunai PV=I: (S_0 - I) e^{rT}; (3) Yield kontinu q: S_0 e^{(r-q)T}; (4) Biaya simpan PV=U: (S_0 + U) e^{rT}. Latihan: Rumus mana yang cocok untuk kontrak valas USD/IDR dengan bunga domestik r dan asing r_f? Kunci: Kasus (3) dengan q = r_f, yaitu F_0 = S_0 e^{(r - r_f)T}.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 sebagai jembatan ke pembuktian tanpa arbitrase di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju prinsip tanpa arbitrase Bab 4. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mencampurkan rumus PV tunai (S_0 - I) dengan tingkat bunga kontinu yang keliru satuan waktu.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Prinsip tanpa arbitrase</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membuktikan rumus harga forward secara operasional melalui strategi arbitrase cash-and-carry (ketika F_pasar terlalu mahal) dan reverse cash-and-carry (ketika F_pasar terlalu murah).</p>
<details>
<summary><h3>A. Dua cara harus sama hasilnya</h3></summary>
<p><strong>Catatan:</strong> Memahami hukum satu harga (law of one price): dua portofolio yang menghasilkan payoff identik di masa depan harus memiliki harga sama hari ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan dua jalur mendapatkan 1 unit aset pada waktu T.</p>
<h4>Poin bahasan</h4><p>Strategi A (beli spot + simpan dengan dana pinjaman) vs Strategi B (posisi long forward + simpan kas).</p>
<h4>Definisi &amp; notasi</h4><p>Di bawah hukum satu harga, tidak boleh ada laba bebas risiko dengan modal bersih nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun arus kas pada t = 0 dan t = T untuk kedua strategi lalu samakan nilainya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mendapatkan 1 saham di t = T (tanpa dividen): Strategi A pinjam S_0 hari ini, beli saham, bayar utang S_0 e^{rT} di t = T. Strategi B masuk long forward pada F_0 (biaya 0) dan lunasi F_0 di t = T. Karena keduanya sama-sama menghasilkan 1 saham di t = T, wajib berlaku F_0 = S_0 e^{rT}. Latihan: Apa yang terjadi bila F_pasar &gt; S_0 e^{rT}? Kunci: Strategi short forward + beli aset spot (cash-and-carry) menghasilkan laba bebas risiko F_pasar - S_0 e^{rT} &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Asumsi pasar sempurna tanpa biaya transaksi atau pembatasan short-selling.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju contoh numerik tabel arbitrase di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira arbitrase membutuhkan modal awal yang besar dari kekayaan sendiri.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membangun tabel arus kas arbitrase cash-and-carry ketika harga forward pasar lebih tinggi dari harga wajar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan keuntungan pasti bebas risiko tanpa memandang berapa pun harga S_T di masa depan.</p>
<h4>Poin bahasan</h4><p>Cash-and-carry: jual forward (short), pinjam kas sebesar S_0, beli aset spot.</p>
<h4>Definisi &amp; notasi</h4><p>Laba pasti di t = T = F_pasar - S_0 e^{rT} &gt; 0, independen dari nilai S_T.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat transaksi pada t = 0 (net kas = 0) dan transaksi penyelesaian pada t = T.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp200.000, r = 10% kontinu, T = 0,5 tahun =&gt; F_teoretis = 200.000 e^{0,05} ≈ Rp210.254. Misal pasar menawarkan F_pasar = Rp215.000 (&gt; 210.254). Arbitraseur: (t=0) pinjam Rp200.000, beli 1 saham, masuk short forward F=215.000 (kas bersih = 0). (t=0,5) serahkan saham lewat forward terima Rp215.000, lunasi utang Rp210.254 =&gt; laba bebas risiko = Rp4.746 per saham. Latihan: Apakah laba berubah bila S_T jatuh ke Rp120.000? Kunci: Tidak; saham tetap diserahkan sesuai harga forward Rp215.000.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan spread beli-jual (bid-ask) dan biaya pinjaman margin.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan arus kas reverse cash-and-carry di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan bunga atas pinjaman Rp200.000 selama 6 bulan.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji kasus kebalikan (reverse cash-and-carry) ketika harga forward pasar terlalu murah (F_pasar &lt; S_0 e^{rT}).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membalik seluruh arah transaksi arbitrase secara konsisten ketika F_pasar &lt; F_teoretis.</p>
<h4>Poin bahasan</h4><p>Reverse cash-and-carry: beli forward (long), short-sell aset spot, investasikan hasil penjualan di bunga r.</p>
<h4>Definisi &amp; notasi</h4><p>Laba pasti di t = T = S_0 e^{rT} - F_pasar &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji total kas pada t = 0 = 0, dan total saham bersih pada t = T = 0 (saham dari forward menutup posisi short).</p>
<h4>Contoh &amp; latihan</h4><p>Melanjutkan data Subbab B (F_teoretis = Rp210.254), misal F_pasar = Rp206.000. Arbitraseur: (t=0) short-sell 1 saham dapat Rp200.000, tabung di bunga 10% kontinu, masuk long forward F = Rp206.000 (kas bersih = 0). (t=0,5) tabungan menjadi Rp210.254, beli 1 saham lewat forward bayar Rp206.000 untuk menutup short =&gt; laba bebas risiko = Rp4.254. Latihan: Hambatan dunia nyata apa yang sering membatasi strategi ini? Kunci: Larangan/biaya tinggi short-selling dan pembatasan penggunaan dana hasil short-sale.</p>
<h4>Batas Cakupan</h4><p>Analisis arah transaksi dua sisi arbitrase.</p>
<h4>Keterkaitan</h4><p>Menyiapkan perumusan kondisi keseimbangan di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menukar posisi long/short sehingga malah mengalami kerugian pasti.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana aksi arbitrase otomatis mendorong F_pasar kembali menuju F_teoretis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguraikan mekanisme tekanan jual/beli yang memulihkan keseimbangan pasar.</p>
<h4>Poin bahasan</h4><p>Tekanan harga (price pressure) pada pasar spot dan forward.</p>
<h4>Definisi &amp; notasi</h4><p>Ketika F_pasar &gt; F_teoretis, banyak pelaku menjual forward dan membeli spot sehingga F turun dan S naik sampai celah arbitrase tertutup.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan tindakan kolektif arbitraseur dengan arah gerak S_0 dan F_0.</p>
<h4>Contoh &amp; latihan</h4><p>Jika ratusan dana kuantitatif melakukan cash-and-carry pada selisih Rp4.746, pasokan posisi short forward melonjak (menekan F_pasar turun) sementara permintaan saham spot naik (mendorong S_0 naik) hingga F_pasar = S_0 e^{rT}. Latihan: Apa dampak reverse cash-and-carry terhadap harga forward? Kunci: Meningkatkan permintaan long forward sehingga harga forward naik kembali ke F_teoretis.</p>
<h4>Batas Cakupan</h4><p>Penjelasan ekonomi mekanisme penentuan harga tanpa arbitrase.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung selisih arbitrase di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira celah arbitrase besar dapat bertahan lama di pasar likuid.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Melatih pembaca menentukan ada/tidaknya peluang arbitrase dan menghitung laba per unit bila muncul spread bid-ask atau biaya transaksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung pita tanpa arbitrase (no-arbitrage band) akibat biaya transaksi k.</p>
<h4>Poin bahasan</h4><p>Pita batas bawah dan batas atas: [F_bawah, F_atas].</p>
<h4>Definisi &amp; notasi</h4><p>Dengan suku bunga pinjam r_b &gt; suku bunga simpan r_l, pita tanpa arbitrase menjadi S_0 e^{r_l T} &lt;= F_0 &lt;= S_0 e^{r_b T}.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan F_pasar terhadap batas bawah (pakai r_l) dan batas atas (pakai r_b).</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = Rp100.000, T = 1 tahun, bunga simpan r_l = 5% kontinu, bunga pinjam r_b = 8% kontinu. Batas bawah = 100.000 e^{0,05} = Rp105.127; batas atas = 100.000 e^{0,08} = Rp108.329. Jika F_pasar = Rp107.000, tidak ada arbitrase karena berada di dalam pita. Latihan: Apakah ada arbitrase bila F_pasar = Rp110.000? Kunci: Ya, cash-and-carry meminjam di 8% memberi laba 110.000 - 108.329 = Rp1.671 per unit.</p>
<h4>Batas Cakupan</h4><p>Perluasan realistis terhadap friksi bunga pinjam vs simpan.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan biaya simpan pada pita arbitrase di Subbab F. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rata-rata bunga (r_l + r_b)/2 alih-alih dua batas terpisah.</p>
</details>
<details>
<summary><h3>F. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Meninjau bagaimana biaya simpan fisik menggeser batas atas dan bawah pita tanpa arbitrase komoditas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan rumus laba arbitrase komoditas bila ada biaya sewa gudang.</p>
<h4>Poin bahasan</h4><p>Pengurangan laba bersih oleh biaya simpan dan asuransi.</p>
<h4>Definisi &amp; notasi</h4><p>Cash-and-carry pada komoditas hanya menguntungkan bila F_pasar &gt; (S_0 + U) e^{rT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan PV biaya simpan U ke S_0 sebelum menguji apakah F_pasar melampaui batas atas.</p>
<h4>Contoh &amp; latihan</h4><p>Komoditas S_0 = Rp50.000, PV biaya simpan U = Rp2.000, r = 6%, T = 1 tahun. Batas atas = (50.000 + 2.000) e^{0,06} ≈ Rp55.215. Bila F_pasar = Rp54.000, terlihat lebih besar dari 50.000 e^{0,06} = Rp53.092, namun sesungguhnya TIDAK ada arbitrase karena di bawah Rp55.215! Latihan: Berapa laba/rugi bila memaksa cash-and-carry di F = Rp54.000? Kunci: Rugi Rp1.215 per unit.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 tentang arbitrase realistis komoditas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju imbal hasil aset pada harga forward di Bab 5. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Melupakan biaya simpan sehingga memicu perdagangan arbitrase yang sebenarnya merugi.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Imbal hasil aset dan harga forward</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membahas pengaruh imbal hasil berkelanjutan (seperti dividend yield q pada indeks saham, bunga asing r_f pada valas, atau convenience yield y pada komoditas) terhadap harga forward.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung harga forward indeks saham dengan dividend yield kontinu q serta kontrak valas dengan paritas suku bunga tertutup (CIP).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan F_0 = S_0 e^{(r - q)T} pada indeks saham dan mata uang asing.</p>
<h4>Poin bahasan</h4><p>Yield kontinu q (indeks), suku bunga asing r_f (valas), suku bunga domestik r.</p>
<h4>Definisi &amp; notasi</h4><p>Indeks saham: F_0 = S_0 e^{(r - q)T}. Valas (kurs IDR per 1 USD): F_0 = S_0 e^{(r_IDR - r_USD)T}.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi suku bunga bebas risiko domestik r dan imbal hasil aset q (atau r_f), hitung selisih r - q, lalu kalikan T.</p>
<h4>Contoh &amp; latihan</h4><p>Indeks saham S_0 = 7.000, r = 6,5% kontinu, dividen yield q = 2,5% kontinu, T = 0,25 tahun (3 bulan). F_0 = 7.000 e^{(0,065 - 0,025)(0,25)} = 7.000 e^{0,01} ≈ 7.070,35. Untuk valas: S_0 = Rp15.500/USD, r_IDR = 6%, r_USD = 4%, T = 0,5 tahun =&gt; F_0 = 15.500 e^{(0,06 - 0,04)(0,5)} = 15.500 e^{0,01} ≈ Rp15.655,78/USD. Latihan: Bila r_IDR = 6% dan r_USD = 7%, apakah F_0 di atas atau di bawah S_0? Kunci: Di bawah S_0 karena r_IDR - r_USD = -1% &lt; 0.</p>
<h4>Batas Cakupan</h4><p>Asumsi dividen atau bunga asing diinvestasikan kembali secara kontinu.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju verifikasi strategi investasi ulang di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menukar posisi r_domestik dan r_asing pada rumus valas.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membuktikan mengapa pemilik aset ber-yield q hanya perlu membeli e^{-qT} unit hari ini agar tumbuh tepat menjadi 1 unit di waktu T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor e^{-qT} dengan prinsip reinvestasi pendapatan aset.</p>
<h4>Poin bahasan</h4><p>Modal awal dikurangi menjadi S_0 e^{-qT} unit aset.</p>
<h4>Definisi &amp; notasi</h4><p>Jika seluruh dividen/bunga asing langsung dipakai membeli tambahan aset dasar, 1 unit di t = 0 berkembang menjadi e^{qT} unit di t = T; sehingga membeli e^{-qT} unit menghasilkan tepat 1 unit di t = T.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji nilai masa depan dari pinjaman S_0 e^{-qT}: kalikan e^{rT} =&gt; S_0 e^{(r - q)T} = F_0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus valas (S_0 = Rp15.500, r_IDR = 6%, r_USD = 4%, T = 0,5): untuk punya USD 1 di t = 0,5, cukup beli e^{-0,02} = 0,98020 USD hari ini seharga 0,98020 x 15.500 = Rp15.193,08. Pinjaman rupiah ini berbunga menjadi 15.193,08 x e^{0,03} = Rp15.655,78 (identik!). Latihan: Berapa USD awal yang harus dibeli jika r_USD = 4% dan T = 1 tahun? Kunci: e^{-0,04} ≈ 0,96079 USD.</p>
<h4>Batas Cakupan</h4><p>Bukti langsung paritas suku bunga tertutup (covered interest parity).</p>
<h4>Keterkaitan</h4><p>Mengarah ke kesimpulan perbandingan convenience yield vs yield keuangan di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira e^{-qT} adalah pajak yang dipotong bursa.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Membedakan imbal hasil kas eksplisit (q dan r_f) dari convenience yield implisit (y) pada komoditas konsumsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca tanda F_0 terhadap S_0 e^{(r + u)T} untuk menaksir besarnya convenience yield y.</p>
<h4>Poin bahasan</h4><p>Convenience yield y: manfaat memiliki persediaan fisik untuk menjaga kelancaran produksi.</p>
<h4>Definisi &amp; notasi</h4><p>F_0 = S_0 e^{(r + u - y)T}, sehingga y = r + u - (1/T) ln(F_0 / S_0).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan harga forward pasar dengan harga tanpa convenience yield; selisih bawah mencerminkan nilai y.</p>
<h4>Contoh &amp; latihan</h4><p>Minyak mentah S_0 = USD 80, r = 4%, biaya simpan u = 2%, T = 1 tahun. Tanpa convenience yield, F = 80 e^{0,06} = USD 84,95. Jika pasar memperdagangkan F_0 = USD 82,00, maka y = 0,06 - ln(82/80) = 0,06 - 0,02469 ≈ 3,53%. Latihan: Apakah convenience yield y bisa bernilai negatif pada komoditas? Kunci: Secara teori tidak untuk aset yang dapat disimpan bebas (y &gt;= 0).</p>
<h4>Batas Cakupan</h4><p>Interpretasi pasar komoditas konsumsi (energi dan pangan).</p>
<h4>Keterkaitan</h4><p>Menyiapkan pencatatan pola yield Bab 5 di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan dividen saham yang berupa kas dengan convenience yield yang tak berupa kas.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum rumus ekuivalensi carry untuk empat kelas aset: saham ber-yield, indeks, mata uang asing, dan komoditas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih parameter pengurang eksponen secara tepat sesuai kelas aset.</p>
<h4>Poin bahasan</h4><p>Tabel pemetaan: kelas aset -&gt; komponen carry positif &amp; negatif.</p>
<h4>Definisi &amp; notasi</h4><p>Semua kelas mengikuti satu struktur tunggal: F_0 = S_0 e^{(carry_positif - carry_negatif)T}.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat pasangan (positif, negatif) tiap aset dalam buku catatan.</p>
<h4>Contoh &amp; latihan</h4><p>Saham indeks: (r, q); Valas: (r_domestik, r_asing); Komoditas investasi: (r + u, 0); Komoditas konsumsi: (r + u, y). Latihan: Jika saham tidak bayar dividen tapi ada biaya sewa/simpan nol, apa pasangan carry-nya? Kunci: (r, 0).</p>
<h4>Batas Cakupan</h4><p>Konsolidasi konsep Bab 5.</p>
<h4>Keterkaitan</h4><p>Melengkapi verifikasi akhir biaya simpan di Subbab E. Sumber: McDonald (2022), Ch. 5-6.</p>
<h4>Kesalahan umum</h4><p>Memasukkan r_asing ke sisi positif pada kurs domestik/asing.</p>
</details>
<details>
<summary><h3>E. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Meninjau apakah sebuah komoditas memiliki keduanya sekaligus: biaya simpan u dan convenience yield y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung net cost of carry (r + u - y) tanpa melupakan salah satu suku.</p>
<h4>Poin bahasan</h4><p>Net cost of carry = r + u - y.</p>
<h4>Definisi &amp; notasi</h4><p>Pada komoditas konsumsi, contango terjadi bila r + u &gt; y; backwardation terjadi bila y &gt; r + u.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r + u terlebih dahulu, lalu bandingkan terhadap y.</p>
<h4>Contoh &amp; latihan</h4><p>Bila r = 5%, biaya simpan u = 3%, dan convenience yield y = 10% (kelangkaan stok), net carry = 5% + 3% - 10% = -2%. Maka F_0 = S_0 e^{-0,02T} &lt; S_0 (backwardation meski ada biaya simpan). Latihan: Pada stok melimpah ketika y = 1%, apakah pasar contango atau backwardation? Kunci: r + u - y = 5% + 3% - 1% = +7% &gt; 0 (contango).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju forward aset berdividen tunai di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju forward aset berdividen diskrit di Bab 6. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menganggap komoditas yang punya biaya simpan tidak pernah bisa berada dalam backwardation.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Forward pada aset berdividen</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menangani saham tunggal dan obligasi berkupon yang membayar pendapatan tunai diskrit pada tanggal tertentu sebelum jatuh tempo kontrak forward.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung harga forward saham yang membayar satu atau lebih dividen tunai D_i pada waktu t_i &lt; T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung I = PV(dividen) dan memasukkannya ke F_0 = (S_0 - I) e^{rT}.</p>
<h4>Poin bahasan</h4><p>Dividen tunai D_i, waktu pembayaran t_i, nilai sekarang I = Sigma D_i e^{-r t_i}.</p>
<h4>Definisi &amp; notasi</h4><p>F_0 = (S_0 - I) e^{rT} dengan hanya memasukkan dividen yang tanggal ex-dividend-nya berada dalam rentang (0, T].</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) saring dividen yang jatuh pada 0 &lt; t_i &lt;= T; (2) diskontokan tiap dividen ke t = 0 untuk mendapat I; (3) hitung (S_0 - I) e^{rT}.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp50.000 membayar dividen Rp1.500 pada bulan ke-3 (t = 0,25) dan Rp1.500 pada bulan ke-6 (t = 0,5). Kontrak forward T = 0,75 tahun (9 bulan), r = 8% kontinu. I = 1.500 e^{-0,02} + 1.500 e^{-0,04} = 1.470,30 + 1.441,18 = Rp2.911,48. Maka F_0 = (50.000 - 2.911,48) e^{0,06} = 47.088,52 x 1,06184 = Rp50.000,25. Latihan: Bila ada dividen ke-3 pada bulan ke-12 (t = 1,0), apakah ikut dimasukkan ke I? Kunci: Tidak, karena jatuh setelah jatuh tempo kontrak T = 0,75.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada dividen pasti (diketahui nominal dan tanggalnya).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju pengecekan ekuivalensi nilai masa depan dividen di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Ikut mengurangkan dividen yang dibayarkan setelah tanggal jatuh tempo T.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kesetaraan bentuk F_0 = (S_0 - I) e^{rT} = S_0 e^{rT} - FV(dividen).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung F_0 dengan kedua cara dan memastikan angkanya identik.</p>
<h4>Poin bahasan</h4><p>FV(dividen) = I e^{rT} = Sigma D_i e^{r(T - t_i)}.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua rumus ekuivalen secara aljabar: (S_0 - I) e^{rT} = S_0 e^{rT} - Sigma D_i e^{r(T - t_i)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Majemukkan tiap dividen dari t_i ke T lalu kurangkan dari S_0 e^{rT}.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A: S_0 e^{0,06} = 50.000 x 1,0618365 = Rp53.091,83. FV dividen 1 (t=0,25-&gt;0,75): 1.500 e^{0,04} = Rp1.561,22. FV dividen 2 (t=0,5-&gt;0,75): 1.500 e^{0,02} = Rp1.530,30. Total FV = Rp3.091,52. F_0 = 53.091,83 - 3.091,52 = Rp50.000,31 (identik hingga pembulatan!). Latihan: Apa intuisi pengurangan FV dividen? Kunci: Pemegang saham spot menikmati dividen beserta bunganya hingga T, sedangkan pemegang long forward tidak.</p>
<h4>Batas Cakupan</h4><p>Verifikasi aljabar dua arah.</p>
<h4>Keterkaitan</h4><p>Mengarah ke kesimpulan perbandingan saham berdividen vs tanpa dividen di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengurangkan nominal dividen mentah (Rp3.000) dari S_0 e^{rT} tanpa memajemukannya ke T.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa dividen tunai selalu menurunkan harga forward dibandingkan aset serupa tanpa dividen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperkirakan dampak pengumuman kenaikan dividen terhadap harga kontrak forward yang ada.</p>
<h4>Poin bahasan</h4><p>Efek penurunan harga spot saat ex-dividend.</p>
<h4>Definisi &amp; notasi</h4><p>Kenaikan tak terduga dividen sebesar Delta D (PV = Delta I) menurunkan harga forward teoretis sebesar Delta I x e^{rT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan arah gerak F_0 ketika nominal dividen naik atau jadwalnya maju.</p>
<h4>Contoh &amp; latihan</h4><p>Jika dividen bulan ke-3 di Subbab A naik Rp500 (dari Rp1.500 ke Rp2.000), PV dividen naik 500 e^{-0,02} = Rp490,10, sehingga F_0 turun sebesar 490,10 e^{0,06} = Rp520,41. Latihan: Bila dividen dibayar tepat di t = 0 vs t = 0,5, mana yang menurunkan F_0 lebih besar? Kunci: Yang dibayar lebih awal (t = 0) memiliki PV lebih besar sehingga menurunkan F_0 lebih besar.</p>
<h4>Batas Cakupan</h4><p>Sensitivitas komparatif statis terhadap jadwal dividen.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pencatatan rumus kupon obligasi di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira dividen yang dibayar lebih lambat menurunkan harga forward lebih besar.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Memperluas rumus aset berpendapatan tunai diskrit ke kontrak forward pada obligasi berkupon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperlakukan kupon obligasi sama persis seperti dividen tunai pada saham.</p>
<h4>Poin bahasan</h4><p>Harga kotor (dirty price) S_0 dan PV kupon I selama [0, T].</p>
<h4>Definisi &amp; notasi</h4><p>Untuk obligasi berkupon: F_0 = (S_0 - I) e^{rT}, dengan S_0 adalah harga kotor (clean price + bunga berjalan).</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi harga bersih ke harga kotor sebelum mengurangi I = PV(kupon).</p>
<h4>Contoh &amp; latihan</h4><p>Obligasi harga kotor S_0 = Rp1.020.000 membayar kupon Rp40.000 pada t = 0,25 tahun. Forward T = 0,5 tahun, r = 6% kontinu. I = 40.000 e^{-0,015} = Rp39.404,48. Maka F_0 = (1.020.000 - 39.404,48) e^{0,03} = 980.595,52 x 1,03045 = Rp1.010.459. Latihan: Bila kupon jatuh tepat 1 hari setelah T, apakah ikut dikurangkan? Kunci: Tidak, kupon tersebut diterima oleh pihak long setelah mengambil alih obligasi.</p>
<h4>Batas Cakupan</h4><p>Pengenalan prinsip forward obligasi; detail durasi &amp; konveksitas ada di buku obligasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung forward berdividen di Subbab E. Sumber: Hull (2022), Ch. 5 &amp; Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Memakai clean price obligasi tanpa menambahkan bunga berjalan (accrued interest).</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Melatih satu soal terpadu saham berdividen dua kali sekaligus uji arbitrase bila F_pasar menyimpang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi perhitungan I, F_0, dan strategi arbitrase lengkap pada saham berdividen.</p>
<h4>Poin bahasan</h4><p>Kombinasi cash-and-carry dan pelunasan dividen.</p>
<h4>Definisi &amp; notasi</h4><p>Jika F_pasar &gt; (S_0 - I) e^{rT}, pinjam I di t = 0 dengan jaminan dividen dan pinjam S_0 - I hingga T.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan dana pinjaman menjadi dua pos: pos jangka pendek (dilunasi dividen) dan pos hingga jatuh tempo T.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp80.000 bayar dividen Rp2.000 pada t = 0,5; T = 1 tahun, r = 5% kontinu. I = 2.000 e^{-0,025} = Rp1.950,62. F_0 = (80.000 - 1.950,62) e^{0,05} = 78.049,38 x 1,05127 = Rp82.051. Bila F_pasar = Rp84.000, arbitrase menghasilkan laba pasti 84.000 - 82.051 = Rp1.949 di t = 1. Latihan: Berapa besar pinjaman jangka pendek yang dilunasi tepat oleh dividen di t = 0,5? Kunci: Rp1.950,62.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju valuasi kontrak forward yang sudah berjalan di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju nilai kontrak forward Bab 7. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Lupa menggunakan dividen untuk melunasi bagian pinjaman jangka pendek pada perhitungan arbitrase.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Nilai kontrak forward</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membedakan secara tegas harga forward F_t dari nilai kontrak forward f_t setelah posisi dibuka pada harga pengiriman tetap K.</p>
<details>
<summary><h3>A. Nilai setelah harga pasar bergerak</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa kontrak forward bernilai f_0 = 0 saat ditandatangani, namun segera menjadi positif atau negatif ketika S_t atau F_t bergerak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan simbol F_t (harga pasar forward baru) dan f_t (nilai uang kontrak lama).</p>
<h4>Poin bahasan</h4><p>Harga pengiriman lama K, harga forward pasar baru F_t, nilai kontrak long f_t.</p>
<h4>Definisi &amp; notasi</h4><p>f_t (long) = (F_t - K) e^{-r(T - t)}. Untuk posisi short: f_t (short) = (K - F_t) e^{-r(T - t)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih harga forward baru F_t terhadap K, lalu diskontokan sisa waktu (T - t) ke hari ini t.</p>
<h4>Contoh &amp; latihan</h4><p>Posisi long forward dikunci di K = Rp100.000 untuk T = 1 tahun. Tiga bulan kemudian (t = 0,25, sisa 0,75 tahun), harga forward baru di pasar menjadi F_t = Rp106.000 dan r = 8% kontinu. Nilai kontrak long f_t = (106.000 - 100.000) e^{-0,08(0,75)} = 6.000 e^{-0,06} = Rp5.650,59. Latihan: Berapa nilai kontrak tersebut dari sisi pihak short? Kunci: -Rp5.650,59.</p>
<h4>Batas Cakupan</h4><p>Valuasi mark-to-market posisi forward OTC yang sudah berjalan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju contoh valuasi langsung dari harga spot di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Lupa mendiskontokan selisih (F_t - K) dengan faktor e^{-r(T - t)}.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai kontrak forward secara langsung dari harga spot S_t pada aset tanpa dividen dan aset berdividen tunai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai f_t = S_t - K e^{-r(T - t)} (tanpa pendapatan) dan f_t = S_t - I_t - K e^{-r(T - t)} (berdividen).</p>
<h4>Poin bahasan</h4><p>PV dividen tersisa I_t (hanya dividen yang jatuh antara t dan T).</p>
<h4>Definisi &amp; notasi</h4><p>Karena F_t = (S_t - I_t) e^{r(T-t)}, substitusi ke f_t = (F_t - K) e^{-r(T-t)} menghasilkan f_t = S_t - I_t - K e^{-r(T-t)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan sisa tenor (T - t), hitung PV(K) dan PV(dividen tersisa), lalu kurangkan dari S_t.</p>
<h4>Contoh &amp; latihan</h4><p>Melanjutkan kontrak K = Rp100.000 (T = 1, t = 0,25, sisa = 0,75, r = 8%). Bila saham bayar dividen tersisa dengan PV I_t = Rp2.000 dan harga spot sekarang S_t = Rp102.000, maka f_t = 102.000 - 2.000 - 100.000 e^{-0,06} = 100.000 - 94.176,45 = Rp5.823,55. Latihan: Tanpa dividen tersisa (I_t = 0), berapa f_t? Kunci: 102.000 - 94.176,45 = Rp7.823,55.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada aset dengan jadwal pendapatan tunai pasti.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan ekuivalensi dua rumus di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Memakai sisa waktu T penuh alih-alih T - t saat mendiskontokan K.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji apakah kedua rumus valuasi memberi hasil tepat sama dan mengecek kondisi batas saat t = 0 (f_0 = 0) serta t = T (f_T = S_T - K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi nilai kontrak pada tiga titik waktu: t = 0, t di tengah, dan t = T.</p>
<h4>Poin bahasan</h4><p>Uji batas t = 0 =&gt; f_0 = 0; t = T =&gt; f_T = S_T - K.</p>
<h4>Definisi &amp; notasi</h4><p>Saat t -&gt; T, faktor e^{-r(T - t)} -&gt; 1 dan F_t -&gt; S_T sehingga f_t konvergen ke payoff akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan t = 0 dengan K = F_0 dan periksa apakah f_0 = 0; masukkan t = T dan periksa apakah f_T = S_T - K.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus Subbab B (S_t = 102.000, I_t = 2.000, sisa 0,75, r = 8%): harga forward baru F_t = (102.000 - 2.000) e^{0,06} = Rp106.183,65. Cek dengan rumus (F_t - K) e^{-0,06} = (106.183,65 - 100.000) x 0,9417645 = Rp5.823,55 (identik!). Latihan: Bila F_t tepat sama dengan K, berapa nilai kontrak f_t? Kunci: 0.</p>
<h4>Batas Cakupan</h4><p>Verifikasi matematis konsistensi valuasi.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan ekonomi perbedaan nilai dan harga di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengatakan 'harga forward bernilai nol saat kontrak dimulai' padahal yang bernilai nol adalah nilai kontrak f_0, bukan F_0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun kalimat pembeda tegas antara F_t (dinyatakan dalam harga per unit aset) dan f_t (nilai wajar kontrak bagi pemegang posisi).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan kepada pihak manajemen mengapa laporan keuangan mencatat f_t (bukan F_t).</p>
<h4>Poin bahasan</h4><p>Nilai aset/liabilitas derivatif f_t di neraca.</p>
<h4>Definisi &amp; notasi</h4><p>Jika f_t &gt; 0, kontrak dicatat sebagai aset bagi pihak long dan liabilitas bagi pihak short.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan dua angka terpisah: 'harga pengiriman baru F_t' dan 'nilai kontrak lama f_t'.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah kontrak forward USD 1 juta yang dikunci di K = Rp15.000 saat ini memiliki F_t = Rp15.300 (sisa 0,5 tahun, r = 6%). Harga forward pasar adalah Rp15.300/USD, sedangkan nilai kontrak (aset di neraca pihak long) adalah (15.300 - 15.000) e^{-0,03} x 1.000.000 ≈ Rp291,13 juta. Latihan: Bagaimana dicatat pada neraca pihak short? Kunci: Liabilitas sebesar Rp291,13 juta.</p>
<h4>Batas Cakupan</h4><p>Relevansi akuntansi nilai wajar (mark-to-market).</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan valuasi kontrak di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menyamakan istilah 'nilai forward' dengan 'harga forward' dalam laporan keuangan.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Melatih valuasi kontrak forward valas yang sudah berjalan memakai yield mata uang asing r_f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan f_t = S_t e^{-r_f(T-t)} - K e^{-r(T-t)}.</p>
<h4>Poin bahasan</h4><p>Kurs spot S_t, bunga domestik r, bunga asing r_f.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk kontrak forward ber-yield q (atau valas r_f): f_t = S_t e^{-q(T-t)} - K e^{-r(T-t)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Diskontokan S_t dengan bunga asing r_f dan diskontokan K dengan bunga domestik r.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak long forward membeli USD 1 dikunci di K = Rp15.200. Sisa tenor 0,5 tahun, S_t = Rp15.600, r_IDR = 6% kontinu, r_USD = 4% kontinu. f_t = 15.600 e^{-0,02} - 15.200 e^{-0,03} = 15.291,11 - 14.750,77 = Rp540,34 per USD. Latihan: Berapa nilai total untuk kontrak USD 500.000? Kunci: 540,34 x 500.000 = Rp270.170.000.</p>
<h4>Batas Cakupan</h4><p>Penerapan valuasi derivatif mata uang.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan biaya simpan pada valuasi berjalan di Subbab F. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan S_t dan K dengan suku bunga yang sama (lupa r_f).</p>
</details>
<details>
<summary><h3>F. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Memastikan sisa PV biaya simpan U_t ditambahkan pada S_t saat menilai kontrak forward komoditas berjalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan f_t = S_t + U_t - K e^{-r(T-t)} untuk komoditas fisik.</p>
<h4>Poin bahasan</h4><p>U_t = PV biaya simpan yang masih harus dibayar pada rentang (t, T].</p>
<h4>Definisi &amp; notasi</h4><p>Menaikkan biaya simpan masa depan meningkatkan harga forward baru F_t sehingga menaikkan nilai kontrak long lama.</p>
<h4>Rumus &amp; prosedur</h4><p>Saring hanya biaya simpan yang belum dibayar antara t dan T, diskontokan ke t.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak long komoditas K = Rp60.000, sisa 0,5 tahun, r = 6%, S_t = Rp61.000, dan masih ada PV biaya simpan U_t = Rp1.500. Maka f_t = 61.000 + 1.500 - 60.000 e^{-0,03} = 62.500 - 58.227,33 = Rp4.272,67. Latihan: Jika biaya simpan ternyata sudah dibayar lunas kemarin (U_t = 0), berapa f_t? Kunci: 61.000 - 58.227,33 = Rp2.772,67.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju basis dan konvergensi di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju basis dan konvergensi Bab 8. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Ikut memasukkan biaya simpan masa lalu yang sudah hangus (sunk cost) ke dalam U_t.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Basis dan konvergensi harga</h2></summary>
<p><strong>Catatan:</strong> Bab 8 membahas basis b_t = S_t - F_t, risiko basis dalam lindung nilai tidak sempurna, dan hukum konvergensi basis menuju nol saat mendekati jatuh tempo.</p>
<details>
<summary><h3>A. Selisih harga spot dan futures</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan basis b_t = S_t - F_t dan melacak penguatan/pelemahan basis terhadap hedger.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung basis serta menafsirkan dampak perubahan basis pada posisi short hedge maupun long hedge.</p>
<h4>Poin bahasan</h4><p>Basis b_t = S_t - F_t (atau F_t - S_t bila dinyatakan eksplisit; buku ini memakai standar Hull: S_t - F_t).</p>
<h4>Definisi &amp; notasi</h4><p>Harga jual efektif pada short hedge = F_1 + b_2 (dengan b_2 = S_2 - F_2 saat posisi ditutup). Penguatan basis (b_2 &gt; b_1) menguntungkan short hedger.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat S_t dan F_t pada tanggal pembukaan (t_1) dan penutupan (t_2), lalu hitung b_1 dan b_2.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t_1, S_1 = Rp10.000 dan F_1 = Rp10.400 =&gt; b_1 = -Rp400 (contango). Pada t_2, S_2 = Rp9.500 dan F_2 = Rp9.600 =&gt; b_2 = -Rp100 (basis menguat +Rp300). Short hedger menerima jual spot Rp9.500 + untung futures (10.400 - 9.600) = Rp10.300 = F_1 + b_2. Latihan: Siapa yang diuntungkan bila basis justru melemah ke -Rp600? Kunci: Long hedger (harga beli efektif menjadi lebih murah).</p>
<h4>Batas Cakupan</h4><p>Konvensi tanda baku Hull: basis = Spot - Futures.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju contoh konvergensi jatuh tempo di Subbab B. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Menukar tanda basis menjadi F_t - S_t tanpa menginformasikan perubahan konvensi.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Melacak penyempitan basis b_t -&gt; 0 saat T - t mendekati 0 (konvergensi harga spot dan futures).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa |S_T - F_T| tidak bisa bertahan besar pada hari jatuh tempo.</p>
<h4>Poin bahasan</h4><p>Hukum konvergensi: limit_{t -&gt; T} F_t = S_t.</p>
<h4>Definisi &amp; notasi</h4><p>Jika pada t = T masih berlaku F_T &gt; S_T, arbitraseur langsung membeli spot, menjual futures, dan melakukan pengiriman untuk laba bebas risiko F_T - S_T.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai b_t pada 6 bulan, 3 bulan, 1 bulan, dan hari jatuh tempo.</p>
<h4>Contoh &amp; latihan</h4><p>Komoditas kopi S_0 = Rp40.000, r = 6%, u = 2%, y = 0. Harga futures teoretis: 6 bulan (T=0,5) = 41.632 (b = -1.632); 3 bulan (T=0,25) = 40.808 (b = -808); 1 bulan (T=1/12) = 40.268 (b = -268); jatuh tempo (T=0) = 40.000 (b = 0). Latihan: Mengapa pada hari jatuh tempo di dunia nyata bisa ada selisih sangat kecil? Kunci: Karena biaya transaksi, biaya pengiriman lokal, dan variasi mutu kontrak.</p>
<h4>Batas Cakupan</h4><p>Analisis konvergensi teoretis pada pasar likuid.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan risiko basis di Subbab C. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Mengira harga futures yang selalu turun ke spot berarti pasar futures pasti merugikan.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konsistensi persamaan harga efektif short hedge: S_2 + (F_1 - F_2) = F_1 + b_2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merekonsiliasi perhitungan dua langkah (spot + derivatif) dengan rumus basis singkat.</p>
<h4>Poin bahasan</h4><p>Uji dua jalur: S_2 + (F_1 - F_2) vs F_1 + (S_2 - F_2).</p>
<h4>Definisi &amp; notasi</h4><p>Aljabar identitas: S_2 + F_1 - F_2 = F_1 + (S_2 - F_2) = F_1 + b_2. Untuk long hedge, harga beli efektif = S_2 - (F_2 - F_1) = F_1 + b_2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua sisi persamaan secara terpisah dan pastikan tepat sama.</p>
<h4>Contoh &amp; latihan</h4><p>Long hedger masuk futures di F_1 = Rp10.400. Saat t_2, S_2 = Rp11.200 dan F_2 = Rp11.000 (b_2 = +Rp200). Jalur 1: beli spot 11.200 dikurangi untung futures (11.000 - 10.400) = Rp10.600. Jalur 2: F_1 + b_2 = 10.400 + 200 = Rp10.600 (identik!). Latihan: Bila b_2 = -Rp150, berapa harga beli efektif long hedger? Kunci: 10.400 - 150 = Rp10.250.</p>
<h4>Batas Cakupan</h4><p>Rekonsiliasi risiko basis pada lindung nilai.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan basis dan ketidakpastian lindung nilai di Subbab D. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Salah tanda pada laba/rugi futures ketika menghitung harga beli efektif long hedger.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa lindung nilai dengan futures menggantikan risiko harga (yang besar) dengan risiko basis (yang jauh lebih kecil).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua sumber utama risiko basis: beda waktu jatuh tempo dan beda aset dasar (cross-hedging).</p>
<h4>Poin bahasan</h4><p>Risiko basis = ketidakpastian nilai b_2 saat posisi hedge ditutup sebelum T.</p>
<h4>Definisi &amp; notasi</h4><p>Hedge sempurna hanya tercapai jika aset yang dilindungi identik dengan aset futures dan tanggal t_2 tepat sama dengan T (sehingga b_2 = 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah t_2 &lt; T dan apakah spesifikasi aset lokal berbeda dari kontrak bursa.</p>
<h4>Contoh &amp; latihan</h4><p>Maskapai melindungi bahan bakar avtur (jet fuel) memakai futures minyak pemanas (heating oil). Walau berkorelasi tinggi, selisih harga avtur dan heating oil menciptakan risiko basis yang tidak akan menjadi nol saat jatuh tempo. Latihan: Sebutkan dua cara memperkecil risiko basis waktu. Kunci: Pilih bulan jatuh tempo futures sedekat mungkin dengan (namun tidak sebelum) tanggal eksposur kas.</p>
<h4>Batas Cakupan</h4><p>Penjelasan kualitatif berbasis mekanisme pasar nyata.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek biaya simpan terhadap basis di Subbab E. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Menganggap kontrak futures selalu menghilangkan 100% risiko perubahan harga.</p>
</details>
<details>
<summary><h3>E. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan besarnya basis awal b_0 = S_0 - F_0 secara langsung dengan cost of carry (r + u - y).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa basis negatif (S_0 &lt; F_0) melebar saat biaya simpan atau suku bunga naik.</p>
<h4>Poin bahasan</h4><p>b_0 = S_0 (1 - e^{(r + u - y)T}).</p>
<h4>Definisi &amp; notasi</h4><p>Semakin tinggi suku bunga r atau biaya simpan u, semakin besar F_0 di atas S_0 sehingga basis b_0 semakin negatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa perubahan S_0 dan F_0 saat r naik 1%.</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_0 = Rp10.000, T = 1, r + u = 8%, y = 0 =&gt; F_0 = Rp10.833 (b_0 = -Rp833). Jika biaya gudang u naik 2% (carry menjadi 10%), F_0 naik ke Rp11.052 sehingga basis melemah ke -Rp1.052. Latihan: Jika tiba-tiba muncul kelangkaan stok (y naik ke 12%), berapa basis barunya? Kunci: F_0 = 10.000 e^{-0,02} ≈ Rp9.802, basis menjadi positif +Rp198.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju penyusunan kurva/tabel harga forward di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju tabel harga forward Bab 9. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Mengira basis selalu negatif pada seluruh komoditas sepanjang tahun.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Tabel harga forward</h2></summary>
<p><strong>Catatan:</strong> Bab 9 melatih penyusunan dan pembacaan tabel struktur jangka waktu (term structure) harga forward di berbagai tanggal jatuh tempo T.</p>
<details>
<summary><h3>A. Kolom jatuh tempo</h3></summary>
<p><strong>Catatan:</strong> Menetapkan konvensi pecahan tahun (day-count fraction) yang konsisten untuk setiap tenor kontrak (30/360, Act/365, atau Act/360).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi daftar tanggal jatuh tempo ke angka T dalam satuan tahun.</p>
<h4>Poin bahasan</h4><p>Konvensi Act/365, Act/360, bulan/12.</p>
<h4>Definisi &amp; notasi</h4><p>Perbedaan kecil day-count menghasilkan sedikit selisih pada F_0; seluruh baris dalam satu tabel wajib memakai satu konvensi yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat jumlah hari d ke jatuh tempo, lalu bagi dengan pembagi konvensi (365 atau 360).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan konvensi Act/365: tenor 91 hari -&gt; T = 91/365 ≈ 0,2493 tahun; tenor 182 hari -&gt; T = 182/365 ≈ 0,4986 tahun; tenor 365 hari -&gt; T = 1,0000 tahun. Latihan: Ubah 90 hari memakai konvensi Act/360. Kunci: 90/360 = 0,2500 tahun.</p>
<h4>Batas Cakupan</h4><p>Konsistensi kolom tenor pada tabel kurva forward.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju pengisian kolom harga di Subbab B. Sumber: Hull (2022), Ch. 4-5.</p>
<h4>Kesalahan umum</h4><p>Mencampur Act/360 untuk baris 3 bulan dan Act/365 untuk baris 1 tahun dalam satu tabel.</p>
</details>
<details>
<summary><h3>B. Kolom harga</h3></summary>
<p><strong>Catatan:</strong> Melengkapi kolom harga spot S_0, faktor bunga e^{rT}, harga forward teoretis F_0, dan selisih basis F_0 - S_0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa monotonisitas harga forward saat suku bunga r dan carry c konstan.</p>
<h4>Poin bahasan</h4><p>Kolom: Tenor T, r(T), e^{cT}, F_0(T), Basis S_0 - F_0(T).</p>
<h4>Definisi &amp; notasi</h4><p>Pada carry konstan c &gt; 0, F_0(T) naik secara eksponensial terhadap T.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung e^{cT} tiap baris hingga minimal 5 angka desimal agar tidak terjadi galat pembulatan.</p>
<h4>Contoh &amp; latihan</h4><p>Aset S_0 = Rp10.000, c = 6% konstan: T=0,25 -&gt; e^{0,015} = 1,01511 -&gt; F_0 = Rp10.151; T=0,50 -&gt; e^{0,030} = 1,03045 -&gt; F_0 = Rp10.305; T=1,00 -&gt; e^{0,060} = 1,06184 -&gt; F_0 = Rp10.618. Latihan: Hitung F_0 untuk T = 2,00 tahun. Kunci: 10.000 e^{0,12} = 10.000 x 1,12750 = Rp11.275.</p>
<h4>Batas Cakupan</h4><p>Tabel dasar kurva harga forward datar (flat carry).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian tabel lengkap di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Membulatkan faktor e^{cT} ke dua desimal (1,02) sehingga harga forward meleset puluhan rupiah.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi satu tabel kurva forward nyata yang memadukan struktur suku bunga menanjak (zero curve) dengan yield dividen tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung F_0(T) ketika r(T) berbeda untuk tiap baris jatuh tempo.</p>
<h4>Poin bahasan</h4><p>Zero rate r(T) spesifik per tenor.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan r(T) yang sesuai dengan tenor masing-masing baris: F_0(T) = S_0 e^{(r(T) - q)T}.</p>
<h4>Rumus &amp; prosedur</h4><p>Salin r(T) dari kurva nol, kurangkan q, kalikan T, lalu hitung eksponensial.</p>
<h4>Contoh &amp; latihan</h4><p>Indeks S_0 = 5.000, q = 2%. Baris 1 (T=0,25, r=5%): 5.000 e^{(0,03)(0,25)} = 5.037,64. Baris 2 (T=0,50, r=5,5%): 5.000 e^{(0,035)(0,50)} = 5.088,27. Baris 3 (T=1,00, r=6%): 5.000 e^{(0,04)(1,00)} = 5.204,05. Latihan: Bila kurva suku bunga mendatar di r = 5%, apakah F_0(1,0) naik atau turun? Kunci: Turun menjadi 5.000 e^{0,03} = 5.152,27.</p>
<h4>Batas Cakupan</h4><p>Penerapan praktis kurva zero rate tak datar.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan konsistensi antarbaris tabel di Subbab D. Sumber: Hull (2022), Ch. 4-5.</p>
<h4>Kesalahan umum</h4><p>Memakai satu nilai r 1-tahun untuk menghitung seluruh baris tenor 3 bulan dan 6 bulan.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Mengecek tingkat implied forward carry antarbaris tabel untuk mendeteksi salah ketik angka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung implied carry c_imp = (1/T) ln(F_0(T)/S_0) dari tabel jadi.</p>
<h4>Poin bahasan</h4><p>Audit terbalik c_imp dari angka F_0(T).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap baris tabel wajib mengembalikan c_imp yang persis sama dengan r(T) - q input.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil logaritma natural rasio F_0(T)/S_0 dan bagi T untuk tiap baris.</p>
<h4>Contoh &amp; latihan</h4><p>Pada baris T = 0,50 di Subbab C: c_imp = (1/0,50) ln(5.088,27/5.000) = 2 x 0,01750 = 3,50%, tepat sama dengan r(0,5) - q = 5,5% - 2% = 3,50%. Latihan: Jika ada baris T = 1,0 menunjukkan F_0 = 5.400, berapa c_imp-nya dan apakah wajar? Kunci: ln(5.400/5.000) = 7,70%; terlalu tinggi dibanding 4%, indikasi salah ketik.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan kualitas data tabel pasar.</p>
<h4>Keterkaitan</h4><p>Menuju dokumentasi akhir tabel di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Tidak menjalankan cek balik sehingga angka salah ketik lolos ke laporan.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menuliskan catatan kaki wajib di bawah tabel forward: satuan, sumber suku bunga, konvensi hari, dan apakah angka merupakan harga teoretis atau kuotasi bursa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat tabel kurva forward yang dapat direproduksi analis lain.</p>
<h4>Poin bahasan</h4><p>Metadata tabel: as-of date, S_0, day-count, sumber r(T), catatan q/u.</p>
<h4>Definisi &amp; notasi</h4><p>Tabel harga forward tanpa catatan konvensi hari dan satuan waktu tidak dapat diaudit.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan satu blok catatan kaki 2-3 baris tepat di bawah baris terakhir tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh catatan: 'Harga forward teoretis per 18 Desember 2026, S_0 = 5.000, dividen yield kontinu q = 2,00%, bunga nol kontinu r(T), konvensi Act/365.' Latihan: Sebutkan satu parameter yang jika dihilangkan dari catatan kaki membuat angka F_0 tak bisa dihitung ulang. Kunci: Nilai suku bunga r(T) atau konvensi pemajemukan (kontinu vs diskrit).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju lindung nilai dengan forward di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju lindung nilai dengan forward Bab 10. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Melupakan label apakah suku bunga r(T) bersifat kontinu atau pemajemukan tahunan.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Lindung nilai dengan forward</h2></summary>
<p><strong>Catatan:</strong> Bab 10 menjelaskan penerapan kontrak forward untuk mengunci harga jual (short hedge) atau harga beli (long hedge) sehingga menghilangkan ketidakpastian arus kas.</p>
<details>
<summary><h3>A. Mengunci harga jual</h3></summary>
<p><strong>Catatan:</strong> Memahami kapan produsen menggunakan short forward hedge dan kapan konsumen menggunakan long forward hedge.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih arah posisi forward sesuai eksposur alami bisnis.</p>
<h4>Poin bahasan</h4><p>Short hedge (eksposur alami punya aset/ingin jual); long hedge (akan membeli aset).</p>
<h4>Definisi &amp; notasi</h4><p>Total kas terproteksi (short hedge) = Q x S_T + Q x (K - S_T) = Q x K.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan dulu: apakah kenaikan harga spot merugikan atau menguntungkan bisnis? Ambil posisi forward yang memberi laba saat kondisi yang merugikan itu terjadi.</p>
<h4>Contoh &amp; latihan</h4><p>Perkebunan sawit akan menjual 100 ton CPO 3 bulan lagi; penurunan harga spot merugikan mereka. Solusi: short forward 100 ton pada K = Rp12.000/kg. Total kas terkunci = 100.000 x 12.000 = Rp1,2 miliar berapa pun harga spot saat jatuh tempo. Latihan: Arah forward apa yang dipilih maskapai penerbangan untuk melindungi rencana pembelian avtur? Kunci: Long forward (untung saat harga avtur naik).</p>
<h4>Batas Cakupan</h4><p>Asumsi volume fisik tepat sama dengan volume kontrak (tidak ada quantity risk).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju contoh simulasi dua skenario harga di Subbab B. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Mengambil posisi long forward padahal perusahaan berencana menjual komoditas.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyajikan tabel hasil bersih lindung nilai pada tiga skenario harga pasar: turun tajam, tetap, dan naik tajam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara numerik bahwa total penerimaan bersih tetap konstan di semua skenario.</p>
<h4>Poin bahasan</h4><p>Tiga kolom: tanpa hedge, payoff forward, dengan hedge.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan forward tanpa risiko basis, variansi arus kas bersih tepat sama dengan nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung penerimaan spot + payoff derivatif untuk masing-masing skenario S_T.</p>
<h4>Contoh &amp; latihan</h4><p>Eksportir menerima USD 200.000 dalam 6 bulan, mengunci short forward pada K = Rp15.400/USD. Skenario 1 (S_T = 14.800): spot Rp2,96 miliar + forward +Rp120 juta = Rp3,08 miliar. Skenario 2 (S_T = 15.400): Rp3,08 miliar + 0 = Rp3,08 miliar. Skenario 3 (S_T = 16.000): Rp3,20 miliar - Rp120 juta = Rp3,08 miliar. Latihan: Mengapa eksportir rela kehilangan potensi Rp120 juta di skenario 3? Kunci: Untuk menghilangkan risiko kerugian Rp120 juta di skenario 1 (kepastian anggaran).</p>
<h4>Batas Cakupan</h4><p>Fokus pada lindung nilai penuh (hedge ratio h = 1).</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan rasio lindung nilai di Subbab C. Sumber: McDonald (2022), Ch. 4.</p>
<h4>Kesalahan umum</h4><p>Menganggap kerugian derivatif di skenario 3 sebagai bukti kegagalan strategi lindung nilai.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa rasio lindung nilai optimal (minimum-variance hedge ratio) ketika lindung nilai dilakukan dengan aset berkorelasi (cross-hedge).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung h* = rho x (sigma_S / sigma_F) untuk menentukan ukuran kontrak optimal.</p>
<h4>Poin bahasan</h4><p>Korelasi rho, simpangan baku perubahan spot sigma_S, simpangan baku perubahan futures sigma_F.</p>
<h4>Definisi &amp; notasi</h4><p>h* = rho * (sigma_S / sigma_F), dengan jumlah kontrak optimal N* = h* * (Q_A / Q_F).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung rasio volatilitas, kalikan korelasi rho, lalu kalikan rasio ukuran eksposur terhadap ukuran 1 lot.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan melindungi 200.000 galon bahan bakar (ukuran kontrak futures Q_F = 42.000 galon). Diketahui sigma_S = 0,03, sigma_F = 0,04, rho = 0,80. Maka h* = 0,80 x (0,03/0,04) = 0,60. Jumlah kontrak optimal N* = 0,60 x (200.000/42.000) = 2,86 ≈ 3 kontrak. Latihan: Kapan h* tepat sama dengan 1? Kunci: Saat aset identik (rho = 1 dan sigma_S = sigma_F).</p>
<h4>Batas Cakupan</h4><p>Pengenalan singkat rasio variansi minimum untuk cross-hedging.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan evaluasi lindung nilai di Subbab D. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Selalu memakai h = 1 pada cross-hedge padahal volatilitas aset dan futures berbeda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menekankan tujuan utama lindung nilai: mengurangi risiko arus kas, bukan memaksimalkan laba spekulatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjawab kritik peninjau kinerja yang hanya melihat untung/rugi akun derivatif secara terpisah.</p>
<h4>Poin bahasan</h4><p>Evaluasi portofolio gabungan (eksposur fisik + derivatif).</p>
<h4>Definisi &amp; notasi</h4><p>Lindung nilai yang baik dinilai dari kestabilan kas gabungan, bukan dari warna hijau/merah kontrak forward semata.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan selalu kedua baris secara berdampingan: arus kas fisik dan arus kas forward.</p>
<h4>Contoh &amp; latihan</h4><p>Pada skenario kurs menguat ke Rp16.000, akun forward mencatat rugi -Rp120 juta, tetapi penjualan dolar spot naik +Rp120 juta di atas anggaran. Gabungan keduanya tepat Rp3,08 miliar sesuai rencana kas. Latihan: Bagaimana cara terbaik menyampaikan hasil tersebut dalam rapat direksi? Kunci: Laporkan realisasi kurs efektif Rp15.400/USD bersama target anggaran, bukan rugi derivatif terisolasi.</p>
<h4>Batas Cakupan</h4><p>Tata kelola komunikasi lindung nilai korporat.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung posisi hedge di Subbab E. Sumber: McDonald (2022), Ch. 4.</p>
<h4>Kesalahan umum</h4><p>Menutup posisi lindung nilai lebih awal hanya karena kontrak derivatif sedang menunjukkan kerugian mark-to-market.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan kurs/harga efektif hasil penguncian forward pada impor bahan baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan kas keluar tanpa hedge vs dengan long forward.</p>
<h4>Poin bahasan</h4><p>Long forward valas untuk importir.</p>
<h4>Definisi &amp; notasi</h4><p>Kas keluar terkunci = Q x K; penghematan (atau tambahan biaya) dibanding spot akhir = Q x (S_T - K).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total kewajiban dalam mata uang lokal di harga K lalu bandingkan dengan S_T.</p>
<h4>Contoh &amp; latihan</h4><p>Importir wajib membayar USD 500.000 dalam 3 bulan. S_0 = Rp15.200, r_IDR = 6%, r_USD = 4%, T = 0,25. Kurs forward F_0 = 15.200 e^{(0,02)(0,25)} ≈ Rp15.276/USD. Total kas keluar terkunci = 500.000 x 15.276 = Rp7,638 miliar. Latihan: Jika S_T ternyata Rp15.800/USD, berapa kas yang berhasil dihemat oleh long forward? Kunci: (15.800 - 15.276) x 500.000 = Rp262 juta.</p>
<h4>Batas Cakupan</h4><p>Perhitungan praktis lindung nilai importir.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan biaya simpan pada lindung nilai komoditas di Subbab F. Sumber: Hull (2022), Ch. 3 &amp; Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan suku bunga domestik dan asing saat mengunci kurs forward 3 bulan.</p>
</details>
<details>
<summary><h3>F. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Membandingkan alternatif mengunci harga lewat forward vs membeli komoditas fisik hari ini dan menyimpannya di gudang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan kapan membeli via forward sama murahnya dengan beli fisik + biaya simpan.</p>
<h4>Poin bahasan</h4><p>Pilihan 'buy &amp; store' vs 'long forward'.</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa arbitrase, biaya efektif kedua alternatif tepat sama: F_0 = (S_0 + U) e^{rT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total biaya beli fisik + bunga modal + gudang hingga T, lalu bandingkan dengan F_0 di pasar.</p>
<h4>Contoh &amp; latihan</h4><p>Pabrik membutuhkan 1 ton logam 6 bulan lagi. S_0 = Rp40 juta, biaya gudang dibayar di awal U = Rp1 juta, r = 6% kontinu. Beli &amp; simpan menuntut dana (40+1) e^{0,03} = Rp42,25 juta. Jika kuotasi forward pasar Rp42,00 juta, pabrik lebih baik memakai forward (hemat Rp250 ribu/ton). Latihan: Kapan pabrik tetap memilih beli fisik meski sedikit lebih mahal? Kunci: Bila ada risiko gangguan pasokan (convenience yield tinggi).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju kesalahan umum harga forward di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju katalog kesalahan umum Bab 11. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Membandingkan harga forward dengan harga spot S_0 saja tanpa menghitung biaya bunga modal dan gudang.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum harga forward</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membedah tiga kekeliruan teknis paling sering pada perhitungan forward (lupa biaya simpan, salah satuan waktu, mencampur spot dan forward) beserta langkah perbaikannya.</p>
<details>
<summary><h3>A. Lupa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi kekeliruan saat menerapkan rumus aset keuangan F_0 = S_0 e^{rT} secara membabi buta pada komoditas fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung besarnya understatement harga forward akibat melupakan biaya gudang dan asuransi.</p>
<h4>Poin bahasan</h4><p>Bias harga = U e^{rT} (atau S_0 e^{rT}(e^{uT} - 1)).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk komoditas dengan biaya simpan U &gt; 0, mengabaikan U menyebabkan harga forward teoretis terlalu rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa sifat aset di soal: apakah berwujud fisik yang butuh gudang, pendingin, atau asuransi?</p>
<h4>Contoh &amp; latihan</h4><p>Emas S_0 = Rp1.200.000/gram, T = 1 tahun, r = 5%, biaya simpan U = Rp24.000 dibayar di muka. Rumus salah: 1.200.000 e^{0,05} = Rp1.261.525. Rumus benar: (1.200.000 + 24.000) e^{0,05} = Rp1.286.756 (melenceng Rp25.231/gram). Latihan: Apa dampak kesalahan itu jika dipakai mencari peluang arbitrase? Kunci: Memicu ilusi arbitrase palsu padahal sebenarnya merugi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketelitian komponen biaya simpan U dan u.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kesalahan satuan waktu di Subbab B. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Memakai rumus saham tak berdividen untuk komoditas pertanian atau energi.</p>
</details>
<details>
<summary><h3>B. Salah satuan waktu</h3></summary>
<p><strong>Catatan:</strong> Mencegah kesalahan akibat mengalikan suku bunga tahunan r dengan tenor dalam satuan bulan atau hari tanpa konversi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyeragamkan seluruh parameter r, u, q, dan T ke basis tahunan sebelum menghitung eksponen.</p>
<h4>Poin bahasan</h4><p>T = hari/365 atau bulan/12.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam rumus e^{rT}, satuan r dan T harus saling meniadakan (tak berdimensi): jika r per tahun, T wajib dalam tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek hasil kali r x T: untuk tenor pendek &lt; 1 tahun dan bunga normal, r x T biasanya berkisar 0,005 hingga 0,10.</p>
<h4>Contoh &amp; latihan</h4><p>S_0 = Rp100.000, r = 6% per tahun, tenor 3 bulan. Salah: e^{0,06 x 3} = e^{0,18} = 1,1972 (hasil Rp119.722, tak masuk akal!). Benar: T = 3/12 = 0,25 =&gt; e^{0,06 x 0,25} = e^{0,015} = 1,01511 (hasil Rp101.511). Latihan: Berapa nilai r x T yang benar untuk r = 8% per tahun dan tenor 91 hari (Act/365)? Kunci: 0,08 x (91/365) ≈ 0,01995.</p>
<h4>Batas Cakupan</h4><p>Audit dimensi satuan waktu.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju bahaya mencampur spot dan forward di Subbab C. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengalikan suku bunga bulanan 0,5% dengan T dalam tahun (0,25) alih-alih jumlah bulan (3).</p>
</details>
<details>
<summary><h3>C. Mencampur spot dan forward</h3></summary>
<p><strong>Catatan:</strong> Memisahkan tegas simbol S_t (harga pasar tunai), F_t (harga pengiriman forward baru), K (harga pengiriman kontrak lama), dan f_t (nilai kontrak).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi rumus valuasi yang mencampur S_t langsung dengan K tanpa faktor diskonto.</p>
<h4>Poin bahasan</h4><p>S_t vs F_t vs K vs f_t.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai kontrak bukan S_t - K melainkan S_t - K e^{-r(T - t)} (atau (F_t - K) e^{-r(T - t)}). Pengurangan langsung S_t - K hanya berlaku saat t = T.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah waktu evaluasi t &lt; T; jika ya, wajib ada faktor diskonto e^{-r(T - t)}.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak long K = Rp100.000, sisa 1 tahun, r = 10%, S_t = Rp100.000. Analis keliru menulis 'nilai kontrak = 100.000 - 100.000 = 0'. Benar: f_t = 100.000 - 100.000 e^{-0,10} = 100.000 - 90.484 = +Rp9.516! Latihan: Mengapa nilainya positif meski S_t = K? Kunci: Karena hak membayar Rp100.000 satu tahun lagi lebih ringan secara nilai sekarang.</p>
<h4>Batas Cakupan</h4><p>Pencegahan kekeliruan konseptual terbesar pada valuasi forward.</p>
<h4>Keterkaitan</h4><p>Menyiapkan daftar periksa perbaikan 4 langkah di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengatakan 'bila S_t = K sebelum jatuh tempo maka nilai kontrak pasti nol'.</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan daftar periksa 4 langkah untuk mengaudit dan memperbaiki perhitungan forward yang keliru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan dan membenarkan error perhitungan dalam waktu singkat.</p>
<h4>Poin bahasan</h4><p>Audit aset -&gt; audit satuan waktu -&gt; audit arus kas/biaya -&gt; audit titik waktu valuasi.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat pemeriksaan mencakup hampir seluruh kesalahan teknis pada soal forward dasar.</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek jenis aset (q, I, U, y). 2. Cek konversi T ke tahun. 3. Cek tanda + biaya / - pendapatan. 4. Cek diskonto e^{-r(T-t)}.</p>
<h4>Contoh &amp; latihan</h4><p>Menemukan jawaban 'F_0 = Rp98.000 untuk saham tanpa dividen S_0 = Rp100.000, r = 6%, T = 3 bulan': Langkah 3 langsung mendeteksi tanda eksponen negatif yang terbalik. Perbaikan: F_0 = 100.000 e^{0,015} = Rp101.511. Latihan: Perbaiki 'nilai kontrak f_t = F_t - K = Rp5.000 (sisa 0,5 tahun, r = 8%)'. Kunci: Diskontokan 5.000 e^{-0,04} = Rp4.803,95.</p>
<h4>Batas Cakupan</h4><p>Prosedur kendali mutu perhitungan derivatif.</p>
<h4>Keterkaitan</h4><p>Menutup dengan audit biaya simpan di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Langsung menekan tombol kalkulator tanpa memeriksa tanda dan dimensi eksponen.</p>
</details>
<details>
<summary><h3>E. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak terjadi penghitungan ganda (double counting) ketika biaya simpan sudah termasuk dalam kuotasi convenience yield bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan komponen bruto (u dan y terpisah) dari net cost of carry.</p>
<h4>Poin bahasan</h4><p>u bruto vs net carry (r + u - y).</p>
<h4>Definisi &amp; notasi</h4><p>Jika soal sudah memberikan 'net convenience yield y_net = y - u', jangan mengurangkan u lagi atau menambah u dua kali.</p>
<h4>Rumus &amp; prosedur</h4><p>Baca ulang apakah angka yang diberikan bersifat bruto atau bersih.</p>
<h4>Contoh &amp; latihan</h4><p>Bila r = 5%, biaya simpan u = 2%, y = 4%, maka net carry = 5% + 2% - 4% = 3%. Jika soal langsung menyebut 'net convenience yield = 2%', berarti r - y_net = 5% - 2% = 3% (identik!). Latihan: Apa kesalahan bila seseorang menulis 5% + 2% - 2% saat diberi y_net = 2%? Kunci: Menghitung ganda biaya simpan u sebesar 2%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju latihan harga forward di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju latihan harga forward Bab 12. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan u pada angka yang sudah berlabel 'net convenience yield'.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Latihan harga forward</h2></summary>
<p><strong>Catatan:</strong> Bab 12 menyajikan paket latihan bertahap untuk menghitung harga forward teoretis F_0 dari kasus sederhana, berdividen, campuran, hingga pembahasan lengkap.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan cepat F_0 = S_0 e^{rT} dan F_0 = S_0 e^{(r-q)T} pada aset keuangan dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung minimal 2 soal harga forward sederhana dengan akurasi hingga satuan rupiah.</p>
<h4>Poin bahasan</h4><p>Aset tanpa pendapatan dan aset ber-yield q.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan 5 desimal pada faktor eksponensial e^{cT}.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi S_0, r, q, T (dalam tahun), lalu evaluasi F_0.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: Saham tak berdividen S_0 = Rp40.000, r = 6% kontinu, T = 0,5 tahun =&gt; F_0 = 40.000 e^{0,03} = Rp41.218. Soal 2: Indeks S_0 = 6.000, r = 7%, q = 2%, T = 1 tahun =&gt; F_0 = 6.000 e^{0,05} = 6.307,63. Latihan: Hitung F_0 untuk kontrak USD/IDR S_0 = Rp15.000, r_IDR = 6%, r_USD = 5%, T = 0,5 tahun. Kunci: 15.000 e^{0,005} = Rp15.075,19.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ketepatan aritmetika eksponensial.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju soal aset berdividen tunai di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pemajemukan diskrit (1 + r)^T saat soal eksplisit menyatakan suku bunga kontinu.</p>
</details>
<details>
<summary><h3>B. Soal berdividen</h3></summary>
<p><strong>Catatan:</strong> Melatih penyaringan dividen yang jatuh sebelum atau tepat pada tanggal jatuh tempo T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung I = PV(dividen relevan) lalu mengevaluasi F_0 = (S_0 - I) e^{rT}.</p>
<h4>Poin bahasan</h4><p>Dividen diskrit terjadwal; batas 0 &lt; t_i &lt;= T.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya dividen dengan tanggal ex-dividend &lt;= T yang masuk perhitungan I.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan tanggal dividen terhadap T, coret yang &gt; T, diskontokan sisanya ke t = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Saham S_0 = Rp90.000, r = 6% kontinu, kontrak T = 0,5 tahun. Dividen Rp2.000 pada t = 0,25 dan Rp2.500 pada t = 0,75. Hanya t = 0,25 relevan: I = 2.000 e^{-0,015} = Rp1.970,22. F_0 = (90.000 - 1.970,22) e^{0,03} = 88.029,78 x 1,03045 = Rp90.711. Latihan: Bagaimana bila T diperpanjang menjadi 1 tahun? Kunci: Kedua dividen masuk: I = 1.970,22 + 2.500 e^{-0,045} = 4.360,22; F_0 = (90.000 - 4.360,22) e^{0,06} = Rp90.935.</p>
<h4>Batas Cakupan</h4><p>Latihan penyaringan jadwal kas diskrit.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran komoditas di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Memasukkan dividen pada t = 0,75 ke kontrak bertenor T = 0,5.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan kasus biaya simpan tetap U, biaya simpan proporsional u, dan convenience yield y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih formula paling sesuai dari sifat aset pada tiap soal.</p>
<h4>Poin bahasan</h4><p>Kombinasi (U, r), (u, y, r), dan arbitrase.</p>
<h4>Definisi &amp; notasi</h4><p>Formula gabungan: F_0 = (S_0 + U - I) e^{(r + u - q - y)T}.</p>
<h4>Rumus &amp; prosedur</h4><p>Klasifikasikan setiap arus kas soal sebagai U, I, u, q, atau y sebelum menghitung.</p>
<h4>Contoh &amp; latihan</h4><p>Perak S_0 = USD 25/ons, biaya simpan USD 0,50/ons dibayar di t = 0,25, T = 0,5, r = 4% kontinu. U = 0,50 e^{-0,01} = USD 0,49502. F_0 = (25 + 0,49502) e^{0,02} = USD 26,01. Latihan: Bila harga forward pasar perak tersebut USD 26,50, berapa laba arbitrase per ons? Kunci: 26,50 - 26,01 = USD 0,49/ons (cash-and-carry).</p>
<h4>Batas Cakupan</h4><p>Latihan diskriminasi antar-model forward.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan terstruktur di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan biaya simpan U sebelum mengalikan e^{rT}.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan kunci langkah demi langkah yang menampilkan angka antara (I, U, rT, e^{rT}) agar mudah diaudit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan letak persis kesalahan bila hasil akhirnya selisih beberapa rupiah.</p>
<h4>Poin bahasan</h4><p>Tampilan langkah: Data -&gt; Nilai PV antara -&gt; Faktor eksponensial -&gt; Hasil akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Audit numerik mandiri selalu memeriksa nilai antara sebelum melihat angka akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan nilai I atau U Anda dengan kunci, lalu baru cocokkan faktor e^{rT}.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal perak: cek U = 0,49502 (bukan 0,50), cek S_0 + U = 25,49502, cek e^{0,02} = 1,020201, cek produk = 26,010. Latihan: Berapa selisih bila lupa mendiskontokan biaya simpan USD 0,50? Kunci: (25,50 - 25,49502) x 1,0202 = USD 0,005/ons (kecil di sini, namun besar pada tenor panjang).</p>
<h4>Batas Cakupan</h4><p>Pedoman koreksi mandiri Bab 12.</p>
<h4>Keterkaitan</h4><p>Mengarah ke pencatatan hasil latihan di Subbab E. Sumber: McDonald (2022), Ch. 5-6.</p>
<h4>Kesalahan umum</h4><p>Langsung menyalahkan rumus saat selisih hanya akibat pembulatan awal.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum kesalahan hitung pribadi selama mengerjakan latihan harga forward ke dalam daftar pantau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki catatan pengingat khusus menjelang latihan valuasi kontrak berjalan di Bab 13.</p>
<h4>Poin bahasan</h4><p>Daftar cek error pribadi: satuan waktu, saringan dividen, tanda biaya simpan.</p>
<h4>Definisi &amp; notasi</h4><p>Pencatatan pola kesalahan mempercepat akurasi pada soal ujian atau pemodelan nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai maksimal 3 kesalahan paling sering Anda lakukan pada Subbab A-C.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh catatan: '(1) Pastikan T = bulan/12; (2) Hanya kurangkan dividen dengan t_i &lt;= T; (3) Tambahkan U ke S_0 sebelum e^{rT}.' Latihan: Rumus mana yang dipakai jika soal menyebut r pemajemukan tahunan diskrit? Kunci: Ganti e^{rT} menjadi (1 + r)^T.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan valuasi kontrak Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju latihan nilai kontrak Bab 13. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menghafal jawaban akhir tanpa mencatat langkah pemeriksaan.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan nilai kontrak</h2></summary>
<p><strong>Catatan:</strong> Bab 13 melatih perhitungan nilai wajar f_t kontrak forward yang sudah berjalan setelah harga pasar spot atau forward bergerak.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai f_t untuk posisi long dan short pada aset tanpa dividen memakai kedua rumus valuasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung f_t secara cepat dari (F_t - K) e^{-r(T-t)} maupun S_t - K e^{-r(T-t)}.</p>
<h4>Poin bahasan</h4><p>Sisa waktu tau = T - t.</p>
<h4>Definisi &amp; notasi</h4><p>f_t(long) = S_t - K e^{-r tau}; f_t(short) = -f_t(long).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tau = T - t, evaluasi K e^{-r tau}, lalu kurangkan dari S_t.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak long saham tanpa dividen dikunci di K = Rp75.000. Sisa tenor tau = 0,5 tahun, r = 6% kontinu, harga spot kini S_t = Rp80.000. f_t(long) = 80.000 - 75.000 e^{-0,03} = 80.000 - 72.783,42 = +Rp7.216,58. Latihan: Berapa nilai posisi short? Kunci: -Rp7.216,58.</p>
<h4>Batas Cakupan</h4><p>Kasus dasar valuasi tanpa pendapatan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju perbandingan dua kontrak di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan tenor awal T alih-alih sisa waktu tau = T - t.</p>
</details>
<details>
<summary><h3>B. Soal pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan nilai dua kontrak forward dengan tanggal masuk dan harga pengiriman K berbeda pada aset yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan selisih nilai dua kontrak: f_1 - f_2 = (K_2 - K_1) e^{-r tau}.</p>
<h4>Poin bahasan</h4><p>Perbandingan K_1 vs K_2 pada sisa waktu tau yang sama.</p>
<h4>Definisi &amp; notasi</h4><p>Kontrak long dengan harga pengiriman K lebih rendah selalu bernilai lebih tinggi sebesar selisih diskonto (K_2 - K_1) e^{-r tau}.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan K_2 - K_1 lalu diskontokan dengan sisa waktu tau.</p>
<h4>Contoh &amp; latihan</h4><p>Dua kontrak long saham sama (tau = 0,5, r = 6%): Kontrak A (K_1 = Rp75.000) dan Kontrak B (K_2 = Rp79.000). Selisih nilai = (79.000 - 75.000) e^{-0,03} = 4.000 x 0,970446 = Rp3.881,78 lebih tinggi untuk Kontrak A. Latihan: Apakah selisih ini bergantung pada harga spot S_t saat ini? Kunci: Tidak, S_t saling meniadakan saat f_1 - f_2.</p>
<h4>Batas Cakupan</h4><p>Analisis nilai relatif antar-kontrak.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran berdividen &amp; valas di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menghitung selisih nominal Rp4.000 tanpa mendiskontokannya.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Melatih valuasi kontrak forward yang melibatkan dividen tersisa I_t atau bunga mata uang asing r_f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyesuaikan rumus f_t untuk dividen diskrit maupun kontinu.</p>
<h4>Poin bahasan</h4><p>f_t = S_t - I_t - K e^{-r tau} dan f_t = S_t e^{-q tau} - K e^{-r tau}.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya dividen pada rentang waktu (t, T] yang dihitung dalam I_t.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan tau, saring dividen masa depan dari t, lalu diskontokan tiap arus kas.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak long valas K = Rp15.000/USD, sisa tau = 0,25 tahun, S_t = Rp15.500, r_IDR = 6%, r_USD = 4%. f_t = 15.500 e^{-0,01} - 15.000 e^{-0,015} = 15.345,77 - 14.776,68 = +Rp569,09/USD. Latihan: Bila kontraknya berposisi short untuk USD 100.000, berapa nilai kontraknya? Kunci: -Rp56.909.000.</p>
<h4>Batas Cakupan</h4><p>Cakupan valuasi multi-aset.</p>
<h4>Keterkaitan</h4><p>Menyiapkan kunci pembahasan lengkap di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan S_t dengan bunga domestik pada kontrak valas.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Menyajikan cek silang valuasi: hitung F_t baru dari S_t, lalu uji (F_t - K) e^{-r tau}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan bebas kesalahan aljabar melalui metode dua jalur.</p>
<h4>Poin bahasan</h4><p>Uji silang rumus spot vs rumus harga forward baru.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua metode wajib menghasilkan nilai f_t identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil metode langsung dengan (F_t - K) e^{-r tau}.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal valas Subbab C: F_t = 15.500 e^{(0,06 - 0,04)(0,25)} = 15.577,69. Cek: (15.577,69 - 15.000) e^{-0,015} = 577,69 x 0,985112 = Rp569,09 (identik!). Latihan: Apa arti tanda positif Rp569,09 bagi pihak long? Kunci: Berarti kontrak tersebut merupakan aset yang dapat dijual (unwind) seharga Rp569,09/USD hari ini.</p>
<h4>Batas Cakupan</h4><p>Verifikasi dua arah valuasi kontrak.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung ulang harga forward di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira nilai Rp569,09 baru diterima dalam bentuk tunai tanpa menutup kontrak.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian harga pengiriman K yang membuat suatu kontrak baru kembali bernilai nol (f_t = 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan kembali F_t sebagai nilai K yang memenuhi f_t = 0.</p>
<h4>Poin bahasan</h4><p>Definisi implisit F_t: f_t(K = F_t) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Selesaikan S_t - I_t - K e^{-r tau} = 0 untuk K =&gt; K = (S_t - I_t) e^{r tau} = F_t.</p>
<h4>Rumus &amp; prosedur</h4><p>Setel persamaan f_t = 0 lalu isolasi K di ruas kiri.</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_t = Rp50.000, I_t = Rp1.000, tau = 0,5, r = 6%, maka kontrak forward baru bernilai nol pada K = (50.000 - 1.000) e^{0,03} = Rp50.492,26. Latihan: Bila investor ingin kontrak bernilai awal -Rp1.000 bagi long, apakah K harus lebih tinggi atau lebih rendah dari F_t? Kunci: Lebih tinggi sebesar 1.000 e^{0,03} = Rp1.030,45.</p>
<h4>Batas Cakupan</h4><p>Menghubungkan kembali valuasi dan penetapan harga.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan biaya simpan penutup Bab 13 di Subbab F. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira harga pengiriman K boleh dipilih sembarang dan kontrak tetap bernilai nol.</p>
</details>
<details>
<summary><h3>F. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi dampak sisa biaya simpan U_t terhadap nilai kontrak forward komoditas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan penambahan U_t yang tepat pada kontrak berjalan.</p>
<h4>Poin bahasan</h4><p>f_t = S_t + U_t - K e^{-r tau}.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya biaya simpan yang masih akan terjadi pada (t, T] yang memengaruhi f_t.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dua tanggal: bila tidak ada lagi biaya simpan tersisa setelah t, setel U_t = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak long minyak K = USD 82, S_t = USD 81, sisa 0,25 tahun, r = 4%, sisa PV biaya simpan U_t = USD 1,50. f_t = 81 + 1,50 - 82 e^{-0,01} = 82,50 - 81,184 = +USD 1,316/barel. Latihan: Tanpa sisa biaya simpan (U_t = 0), berapa f_t? Kunci: 81 - 81,184 = -USD 0,184/barel.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju soal cerita eksportir di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju soal cerita eksportir Bab 14. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Lupa memperbarui sisa biaya simpan U_t ketika sebagian bulan sewa sudah berlalu.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita eksportir</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menerjemahkan skenario bisnis eksportir riil ke dalam model kontrak forward valas: membaca kebutuhan arus kas, menghitung kurs wajar, menyimpulkan, dan memeriksa risiko.</p>
<details>
<summary><h3>A. Membaca kebutuhan</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi mata uang dasar, mata uang asing, jumlah tagihan, tanggal jatuh tempo, dan arah eksposur eksportir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan angka relevan dari detail komersial yang tidak memengaruhi kurs forward.</p>
<h4>Poin bahasan</h4><p>Nominal tagihan USD/EUR, tanggal pelunasan, bunga domestik dan asing.</p>
<h4>Definisi &amp; notasi</h4><p>Eksportir yang akan menerima valas selalu memiliki eksposur alami long valas, sehingga membutuhkan short forward valas.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat: (1) nominal &amp; mata uang tagihan; (2) sisa hari ke pelunasan; (3) S_0, r_domestik, dan r_asing.</p>
<h4>Contoh &amp; latihan</h4><p>Eksportir furnitur di Jepara menagih USD 250.000 yang jatuh tempo dalam 180 hari (Act/365: T = 180/365 ≈ 0,4932). Kurs spot S_0 = Rp15.400/USD, r_IDR = 6,2% kontinu, r_USD = 4,5% kontinu. Latihan: Risiko kurs apa yang ditakuti eksportir tersebut? Kunci: Penguatan rupiah (penurunan kurs USD/IDR di bawah Rp15.400).</p>
<h4>Batas Cakupan</h4><p>Fokus pada eksposur transaksi eksportir.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju perhitungan kurs forward wajar di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengambil posisi long forward USD sehingga justru menggandakan risiko penurunan kurs.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung kurs forward teoretis F_0 dan nilai penerimaan rupiah terkunci penuh serta membandingkannya dengan kuotasi bank.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah kuotasi bank wajar atau mengandung spread biaya tersembunyi.</p>
<h4>Poin bahasan</h4><p>F_0 teoretis vs F_bank (kurs beli bank).</p>
<h4>Definisi &amp; notasi</h4><p>F_0 = S_0 e^{(r_IDR - r_USD)T}. Selisih (F_0 - F_bank) x Nominal adalah biaya spread bank.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (r_IDR - r_USD) x T, evaluasi F_0, lalu bandingkan dengan kurs yang ditawarkan bank.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data Subbab A: (0,062 - 0,045) x 0,49315 = 0,008384. F_0 = 15.400 e^{0,008384} = Rp15.529,65/USD. Total terkunci teoretis = 250.000 x 15.529,65 = Rp3,882 miliar. Bila bank menawar kurs forward Rp15.480/USD, spread bank = Rp49,65/USD (total biaya ≈ Rp12,41 juta). Latihan: Berapa persen biaya spread tersebut relatif terhadap F_0? Kunci: 49,65 / 15.529,65 ≈ 0,32%.</p>
<h4>Batas Cakupan</h4><p>Evaluasi transparansi harga kuotasi OTC.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju penarikan kesimpulan bisnis di Subbab C. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menerima kurs forward bank tanpa membandingkannya dengan paritas suku bunga tertutup.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun rekomendasi praktis apakah eksportir perlu mengunci penuh (100%), bertahap (50%), atau menegosiasikan spread kurs bank.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum angka rupiah pasti yang masuk anggaran perusahaan.</p>
<h4>Poin bahasan</h4><p>Anggaran pasti = Nominal x F_bank.</p>
<h4>Definisi &amp; notasi</h4><p>Pada spread rendah (misal 0,32%), short forward menjaga margin keuntungan pabrik dari guncangan kurs yang jauh lebih besar.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua hal: (1) angka penerimaan rupiah pasti; (2) catatan apakah spread bank masih wajar.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan untuk eksportir: 'Mengunci short forward USD 250.000 pada Rp15.480 menjamin penerimaan Rp3,87 miliar untuk melunasi biaya produksi dalam rupiah. Negosiasikan spread Rp49,65/USD (0,32%) dengan dua bank pembanding.' Latihan: Bila biaya produksi Rp3,60 miliar, berapa laba kotor terkunci? Kunci: Rp270 juta.</p>
<h4>Batas Cakupan</h4><p>Pengambilan keputusan keuangan praktis eksportir.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan risiko pembatalan order di Subbab D. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Hanya menyebutkan 'aman' tanpa menyertakan nominal rupiah pasti dan perbandingan margin.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi risiko non-pembayaran atau penundaan pelunasan pembeli asing terhadap kontrak forward yang terlanjur dibuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi risiko ketidakcocokan tanggal (mismatch) arus kas dan kontrak forward.</p>
<h4>Poin bahasan</h4><p>Risiko kredit pembeli vs kewajiban tetap forward bank.</p>
<h4>Definisi &amp; notasi</h4><p>Jika pembeli gagal membayar USD tepat waktu, eksportir tetap wajib menyerahkan USD 250.000 ke bank pada tanggal jatuh tempo kontrak forward.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji skenario: apa yang terjadi bila pelunasan molor 30 hari?</p>
<h4>Contoh &amp; latihan</h4><p>Jika pelunasan molor 30 hari dan saat jatuh tempo kurs melonjak ke Rp16.000, eksportir harus menutup posisi forward (roll/buy back) dan membayar selisih (16.000 - 15.480) x 250.000 = Rp130 juta sambil menunggu pembayaran. Latihan: Cara apa untuk mengurangi risiko keterlambatan ini? Kunci: Gunakan sebagian hedge bertahap atau minta Letter of Credit (L/C).</p>
<h4>Batas Cakupan</h4><p>Manajemen risiko operasional kontrak forward OTC.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke cek biaya simpan komoditas ekspor di Subbab E. Sumber: Hull (2022), Ch. 2 &amp; Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira kontrak forward otomatis batal jika pembeli asing menunda pembayaran.</p>
</details>
<details>
<summary><h3>E. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Meninjau apakah kontrak valas memiliki biaya simpan fisik atau digantikan oleh selisih suku bunga r_USD.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menegaskan bahwa pada valas, bunga mata uang asing r_USD berperan sebagai imbal hasil (negatif dari biaya simpan).</p>
<h4>Poin bahasan</h4><p>Tidak ada biaya gudang pada valas; ekuivalennya adalah r_IDR - r_USD.</p>
<h4>Definisi &amp; notasi</h4><p>Bunga mata uang asing r_USD justru menurunkan kurs forward (seperti dividen pada saham).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek: bila seseorang ingin memasukkan 'biaya simpan uang tunai USD', ganti dengan memeriksa tingkat bunga deposito r_USD.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus eksportir Jepara, USD 250.000 tidak memerlukan gudang penyimpanan; sebaliknya USD menghasilkan bunga r_USD = 4,5% yang menurunkan kurs forward dari 15.400 e^{0,0306} = Rp15.878 menjadi Rp15.530. Latihan: Mengapa forward USD/IDR hampir selalu berada di atas kurs spot S_0? Kunci: Karena historically r_IDR &gt; r_USD sehingga r_IDR - r_USD &gt; 0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju penaksiran biaya simpan di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju penaksiran biaya simpan Bab 15. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menambahkan biaya simpan fisik pada perhitungan kurs forward valas.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Menaksir biaya simpan</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membalik persamaan harga forward untuk menaksir besarnya biaya simpan implisit u (atau net carry) dari dua kuotasi pasar futures berbeda tenor.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Menghitung implied cost of carry c = ln(F_2/F_1) / (T_2 - T_1) dari dua kontrak futures bertenor T_1 dan T_2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekstrak biaya simpan implisit u = c - r (dengan asumsi y = 0).</p>
<h4>Poin bahasan</h4><p>Dua harga futures F_1(T_1) dan F_2(T_2).</p>
<h4>Definisi &amp; notasi</h4><p>c_imp = ln(F_2 / F_1) / (T_2 - T_1); jika y = 0 maka u_imp = c_imp - r.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil rasio F_2/F_1, hitung logaritma naturalnya, bagi selisih tenor (T_2 - T_1), lalu kurangkan r.</p>
<h4>Contoh &amp; latihan</h4><p>Dua kontrak futures emas: T_1 = 0,5 tahun pada F_1 = USD 2.400 dan T_2 = 1,0 tahun pada F_2 = USD 2.475. Maka c_imp = ln(2.475/2.400) / 0,5 = 0,03077 / 0,5 = 6,15% per tahun. Bila r = 5,0%, maka biaya simpan implisit u_imp = 6,15% - 5,0% = 1,15% per tahun. Latihan: Hitung c_imp jika F_2 = USD 2.520. Kunci: ln(2.520/2.400)/0,5 = 0,04879/0,5 = 9,76%.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada aset investasi dengan y ~ 0 (seperti emas/perak).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju pemeriksaan kewajaran angka u_imp di Subbab B. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menggunakan pembagian linear (F_2 - F_1)/F_1 tanpa logaritma natural saat membandingkan terhadap suku bunga kontinu r.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Membandingkan u_imp hasil ekstraksi pasar dengan tarif sewa gudang/brankas dan asuransi aktual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi apakah u_imp wajar secara fisik atau mengindikasikan keberadaan convenience yield.</p>
<h4>Poin bahasan</h4><p>Tolok ukur fisik tarif gudang/asuransi per tahun.</p>
<h4>Definisi &amp; notasi</h4><p>Jika u_imp jauh lebih kecil dari tarif gudang aktual (bahkan negatif), berarti ada convenience yield y &gt; 0 yang menekan F_2.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan u_imp = c_imp - r dengan tarif aktual gudang u_riil; selisihnya adalah taksiran y.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh emas di Subbab A (u_imp = 1,15%): tarif brankas &amp; asuransi bank berkisar 0,5%-1,5%, sehingga angka 1,15% sangat wajar. Sebaliknya, jika pada minyak mentah diperoleh c_imp = 1% saat r = 5% dan u_riil = 3%, maka y implisit = 5% + 3% - 1% = 7%. Latihan: Apa yang mungkin terjadi jika u_imp emas justru negatif -2%? Kunci: Kesulitan pasokan fisik sesaat atau kesalahan kuotasi data.</p>
<h4>Batas Cakupan</h4><p>Uji realitas ekonomi parameter implisit.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan interpretasi pasar di Subbab C. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan biaya gudang negatif ketika c_imp &lt; r.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum informasi struktur pasokan yang terbaca dari kurva futures (contango tajam vs backwardation).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca tanda selisih u_riil - y pada kondisi persediaan tinggi vs persediaan ketat.</p>
<h4>Poin bahasan</h4><p>Interpretasi pasar: surplus stok (contango) vs defisit stok (backwardation).</p>
<h4>Definisi &amp; notasi</h4><p>Semakin ketat stok komoditas, semakin tinggi y sehingga c_imp semakin rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis satu kalimat interpretasi yang menghubungkan c_imp, r, dan kondisi stok fisik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada komoditas gandum, jika kurva 3 bulan ke 6 bulan menunjukkan c_imp = 10% saat r = 5%, itu menandakan gudang relatif penuh dan pasar memberi kompensasi penuh untuk biaya simpan. Latihan: Saat terjadi gagal panen mendadak, ke arah mana c_imp bergerak? Kunci: Turun tajam (bahkan negatif) karena melonjaknya convenience yield y.</p>
<h4>Batas Cakupan</h4><p>Kaitan langsung teori harga dengan sinyal ekonomi makro.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan parameter implisit di Subbab D. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan c_imp tinggi otomatis berarti harga spot akan jatuh.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan asumsi di balik taksiran biaya simpan implisit: tenor, suku bunga r, dan asumsi y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan angka taksiran u_imp yang transparan dan mudah diperbarui.</p>
<h4>Poin bahasan</h4><p>Format catatan: F_1, F_2, T_1, T_2, r, c_imp, u_imp.</p>
<h4>Definisi &amp; notasi</h4><p>Karena c_imp hanya mengukur (r + u - y), pemisahan u selalu bergantung pada asumsi r dan y.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat rumus yang dipakai bersama sumber r.</p>
<h4>Contoh &amp; latihan</h4><p>Catatan ringkas: 'T_1 = 0,5 (2.400), T_2 = 1,0 (2.475), r = 5,0%, asumsi y = 0 =&gt; c_imp = 6,15%, u_imp = 1,15%.' Latihan: Bila r ternyata 5,5%, berapa u_imp baru? Kunci: 6,15% - 5,5% = 0,65%.</p>
<h4>Batas Cakupan</h4><p>Disiplin pelaporan hasil kalibrasi.</p>
<h4>Keterkaitan</h4><p>Menutup dengan latihan hitung balik harga forward di Subbab E. Sumber: McDonald (2022), Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Melaporkan u_imp tanpa menyebut suku bunga r yang digunakan.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Menggunakan u_imp hasil taksiran dari tenor pendek untuk memproyeksikan harga forward teoretis pada tenor yang lebih panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekstrapolasi F_3(T_3) = F_2 e^{(r + u_imp)(T_3 - T_2)}.</p>
<h4>Poin bahasan</h4><p>Interpolasi/ekstrapolasi kurva forward.</p>
<h4>Definisi &amp; notasi</h4><p>Jika carry konstan di antara dua tenor, log harga forward bersifat linear terhadap T.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan c_imp = r + u_imp untuk memproyeksikan F_0 pada tenor T_3.</p>
<h4>Contoh &amp; latihan</h4><p>Melanjutkan data emas Subbab A (F_2 = USD 2.475 di T_2 = 1,0, c_imp = 6,15%): proyeksi harga forward pada T_3 = 1,5 tahun adalah 2.475 e^{0,0615(0,5)} = 2.475 x 1,03123 = USD 2.552,29. Latihan: Hitung estimasi F_0 pada T = 0,75 tahun (titik tengah antara 0,5 dan 1,0). Kunci: 2.400 e^{0,0615(0,25)} = USD 2.437,19.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju risiko kredit pihak lawan di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju risiko kredit forward Bab 16. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai rupiah selisih secara linear (2.400+2.475)/2 = 2.437,50 sebagai rumus eksak kontinu.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Forward dan risiko kredit</h2></summary>
<p><strong>Catatan:</strong> Bab 16 menjelaskan mengapa kontrak forward OTC mengandung risiko gagal bayar pihak lawan (counterparty credit risk) serta cara menaksir eksposur dan memitigasinya.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa hanya pihak dengan nilai kontrak positif (in-the-money, f_t &gt; 0) yang menghadapi risiko gagal bayar pihak lawan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung eksposur kredit saat ini max(f_t, 0) pada kontrak forward OTC.</p>
<h4>Poin bahasan</h4><p>Current Exposure (CE) = max(f_t, 0); Loss Given Default (LGD) = CE x (1 - Recovery Rate).</p>
<h4>Definisi &amp; notasi</h4><p>Jika f_t &lt; 0 bagi pihak A dan pihak B bangkrut, pihak A tidak mengalami kerugian pasar (bahkan tetap wajib melunasi kewajiban |f_t|).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f_t terlebih dahulu; bila positif, itulah eksposur maksimum sebelum tingkat pemulihan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bank memiliki kontrak forward OTC bernilai f_t = +Rp500 juta terhadap perusahaan X. Bila perusahaan X gagal bayar dengan tingkat pemulihan (recovery rate) 40%, kerugian kredit langsung = 500 juta x (1 - 0,40) = Rp300 juta. Latihan: Berapa eksposur kredit bank jika f_t = -Rp200 juta? Kunci: Rp0 (nol).</p>
<h4>Batas Cakupan</h4><p>Konsep dasar eksposur kredit derivatif OTC.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan perbedaan risiko kredit forward vs futures di Subbab B. Sumber: Hull (2022), Ch. 2 &amp; Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Mengira eksposur kredit kontrak forward selalu sebesar nilai nosional kontrak.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membandingkan profil eksposur kredit kontrak forward (membengkak hingga T) dengan futures (dipangkas tiap hari lewat mark-to-market).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa lembaga kliring (CCP) menurunkan risiko kredit sistemik.</p>
<h4>Poin bahasan</h4><p>Agunan harian (variation margin) pada futures vs penyelesaian tunggal di akhir pada forward.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan mark-to-market harian, eksposur futures hanya sebesar pergerakan harga 1-2 hari terakhir yang umumnya tertutup oleh initial margin.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan puncak eksposur: forward memuncak di T, futures direset menjadi 0 setiap penutupan harian.</p>
<h4>Contoh &amp; latihan</h4><p>Jika harga valas bergerak Rp800/USD selama 6 bulan pada kontrak USD 1 juta: eksposur forward OTC bisa mencapai Rp800 juta, sedangkan pada futures dengan pergerakan harian rata-rata Rp50/USD eksposur harian hanya sekitar Rp50 juta (sudah ditutup margin awal). Latihan: Sebutkan satu mitigasi pada forward OTC yang meniru futures. Kunci: Perjanjian agunan (CSA / collateralization).</p>
<h4>Batas Cakupan</h4><p>Perbandingan mekanisme mitigasi risiko kredit.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan strategi mitigasi di Subbab C. Sumber: McDonald (2022), Ch. 1 &amp; Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menganggap kontrak futures bebas 100% dari segala risiko ekstrem (risiko gap harian tetap ada namun jauh lebih kecil).</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun prinsip pengelolaan risiko pihak lawan pada forward: batas kredit per bank, netting agreement (ISDA), dan agunan (CSA).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan bagaimana close-out netting menurunkan eksposur dari penjumlahan positif menjadi nilai bersih.</p>
<h4>Poin bahasan</h4><p>Netting: max(Sigma f_i, 0) &lt;= Sigma max(f_i, 0).</p>
<h4>Definisi &amp; notasi</h4><p>Melalui netting ISDA, kontrak bernilai +Rp500 juta dan -Rp300 juta pada pihak lawan yang sama menghasilkan eksposur bersih hanya Rp200 juta.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total eksposur tanpa netting (jumlahkan yang positif saja) lalu bandingkan dengan dengan netting (jumlahkan semua lalu ambil max dengan 0).</p>
<h4>Contoh &amp; latihan</h4><p>Dua kontrak forward dengan bank yang sama bernilai f_1 = +Rp500 juta dan f_2 = -Rp300 juta. Tanpa netting: eksposur = Rp500 juta. Dengan netting: max(500 - 300, 0) = Rp200 juta (turun 60%!). Latihan: Jika f_2 = -Rp600 juta, berapa eksposur dengan netting? Kunci: max(500 - 600, 0) = Rp0.</p>
<h4>Batas Cakupan</h4><p>Dasar legal dan kuantitatif mitigasi OTC.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan profil kredit di Subbab D. Sumber: Hull (2022), Ch. 2 &amp; Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai absolut (500 + 300 = 800 juta) sebagai eksposur kredit.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat eksposur kredit aktual vs nilai nosional kontrak dalam laporan risiko kas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kedua kolom tersebut agar tidak membesar-besarkan atau meremehkan risiko.</p>
<h4>Poin bahasan</h4><p>Kolom laporan: Nosional, Nilai f_t, Eksposur CE = max(f_t, 0), Agunan, Eksposur Bersih.</p>
<h4>Definisi &amp; notasi</h4><p>Eksposur Bersih = max(CE - Agunan, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kelima kolom secara terpisah untuk setiap pihak lawan.</p>
<h4>Contoh &amp; latihan</h4><p>Kontrak nosional Rp15 miliar, f_t = +Rp400 juta, agunan kas diterima Rp250 juta =&gt; CE = Rp400 juta, Eksposur Bersih = Rp150 juta. Latihan: Berapa eksposur bersih bila agunan yang diterima Rp500 juta? Kunci: max(400 - 500, 0) = Rp0.</p>
<h4>Batas Cakupan</h4><p>Template pelaporan risiko pihak lawan ringkas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung ulang dampak kredit pada harga forward di Subbab E. Sumber: Hull (2022), Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Melaporkan angka nosional Rp15 miliar sebagai potensi kerugian kredit harian.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung harga forward</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa risiko kredit pihak lawan membuat kurs/harga forward efektif disesuaikan dengan credit valuation adjustment (CVA) sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran CVA satu periode = PV(EE) x PD x LGD.</p>
<h4>Poin bahasan</h4><p>Probabilitas gagal bayar PD, LGD = 1 - RR, perkiraan eksposur EE.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai wajar disesuaikan kredit = f_bebas_risiko - CVA.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan nilai sekarang eksposur yang diharapkan dengan PD dan LGD.</p>
<h4>Contoh &amp; latihan</h4><p>Forward dengan taksiran eksposur PV(EE) = Rp400 juta, PD = 2%, dan LGD = 60% memiliki CVA sederhana ≈ 400 juta x 0,02 x 0,60 = Rp4,8 juta. Latihan: Jika PD turun menjadi 0,5% (pihak lawan berperingkat tinggi), berapa CVA-nya? Kunci: 400 juta x 0,005 x 0,60 = Rp1,2 juta.</p>
<h4>Batas Cakupan</h4><p>Pengenalan intuitif CVA pada forward OTC.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek biaya simpan penutup Bab 16 di Subbab F. Sumber: Hull (2022), Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Menambahkan CVA alih-alih mengurangkannya dari nilai wajar aset derivatif.</p>
</details>
<details>
<summary><h3>F. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa biaya simpan dan biaya pendanaan agunan (funding cost) berbeda dari premi risiko kredit CVA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen fisik/pasar (r, u, q) dari komponen kredit pihak lawan (PD, LGD).</p>
<h4>Poin bahasan</h4><p>Pemisahan harga pasar tanpa arbitrase vs penyesuaian kredit.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan F_0 tanpa arbitrase sebagai patokan harga pasar utama, lalu hitung CVA sebagai lapisan penyesuaian kredit terpisah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan F_0 murni dan penyesuaian CVA pada dua baris terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kontrak komoditas F_0 = Rp50.000/kg, jika CVA terhitung Rp150/kg akibat risiko kredit pihak short, harga forward yang sudah disesuaikan menjadi Rp49.850/kg. Latihan: Mengapa penyesuaian ini menurunkan harga yang bersedia dibayar pembeli? Kunci: Karena pembeli menanggung risiko tidak menerima barang saat harga pasar naik.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju gabungan harga dan lindung nilai di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju Bab 17. Sumber: Hull (2022), Ch. 5 &amp; Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Menyelipkan premi kredit ke dalam variabel biaya simpan gudang u.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan harga dan lindung nilai</h2></summary>
<p><strong>Catatan:</strong> Bab 17 memadukan perhitungan harga forward tanpa arbitrase, valuasi kontrak berjalan f_t, dan strategi lindung nilai ke dalam satu alur penyelesaian soal terpadu.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak dua tahap masalah: (1) penetapan F_0 saat t = 0; (2) evaluasi f_t dan kas akhir saat t = t_1 atau T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun garis waktu tiga titik (t = 0, t_1, T) untuk soal gabungan.</p>
<h4>Poin bahasan</h4><p>Garis waktu: inisiasi (0) -&gt; evaluasi antara (t_1) -&gt; jatuh tempo (T).</p>
<h4>Definisi &amp; notasi</h4><p>Setiap titik waktu menggunakan harga spot S dan suku bunga r yang relevan pada titik tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar garis waktu sederhana dan tempatkan setiap arus kas (dividen, biaya simpan, jatuh tempo) di posisinya.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan mengunci forward jual 10 ton tembaga di t = 0 (T = 1 tahun, S_0 = Rp120.000/kg, r = 6%, u = 2%). Enam bulan kemudian (t_1 = 0,5), S_1 = Rp115.000/kg. Latihan: Informasi apa saja yang harus dihitung di t = 0 sebelum melompat ke t_1? Kunci: Harga pengiriman terkunci K = F_0.</p>
<h4>Batas Cakupan</h4><p>Integrasi Bab 3, 7, dan 10.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju perhitungan lengkap dua tahap di Subbab B. Sumber: Hull (2022), Ch. 3 &amp; Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Langsung menghitung f_1 di t_1 tanpa memastikan nilai K = F_0 yang terkunci di t = 0.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung F_0 di t = 0, harga forward baru F_1 di t_1, nilai kontrak f_1 di t_1, dan arus kas akhir pada T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi ketiga metrik secara berurutan tanpa tertukar tanda long/short.</p>
<h4>Poin bahasan</h4><p>Rangkaian: F_0 -&gt; F_1 -&gt; f_1(short) -&gt; kas akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk posisi short: f_1(short) = (K - F_1) e^{-r(T - t_1)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung F_0 = S_0 e^{(r+u)T}, lalu F_1 = S_1 e^{(r+u)(T-t_1)}, lalu f_1(short).</p>
<h4>Contoh &amp; latihan</h4><p>Tahap 1: K = F_0 = 120.000 e^{0,08} = Rp129.994/kg. Tahap 2 (t_1 = 0,5, sisa 0,5): F_1 = 115.000 e^{0,04} = Rp119.693/kg. Tahap 3: f_1(short) = (129.994 - 119.693) e^{-0,03} = 10.301 x 0,970446 = +Rp9.997/kg (total 10 ton = +Rp99,97 juta). Latihan: Mengapa bernilai positif bagi perusahaan? Kunci: Karena harga pasar turun, hak menjual di Rp129.994 sangat menguntungkan.</p>
<h4>Batas Cakupan</h4><p>Perhitungan utuh posisi lindung nilai berjalan.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan konsistensi di Subbab C. Sumber: McDonald (2022), Ch. 5-6.</p>
<h4>Kesalahan umum</h4><p>Memakai faktor carry penuh (r + u) saat mendiskontokan selisih (K - F_1), padahal diskonto uang hanya memakai bunga r.</p>
</details>
<details>
<summary><h3>C. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi total kas terkunci akhir di T pada dua skenario harga akhir S_T yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa total kas akhir tetap tepat Q x K = 10.000 x Rp129.994.</p>
<h4>Poin bahasan</h4><p>Uji invariansi kas bersih.</p>
<h4>Definisi &amp; notasi</h4><p>Kas spot S_T + payoff forward (K - S_T) = K.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji dengan S_T = Rp110.000 dan S_T = Rp140.000.</p>
<h4>Contoh &amp; latihan</h4><p>Skenario turun (S_T = 110.000): 110.000 + (129.994 - 110.000) = Rp129.994/kg. Skenario naik (S_T = 140.000): 140.000 + (129.994 - 140.000) = Rp129.994/kg. Total 10 ton selalu Rp1,29994 miliar. Latihan: Berapa payoff forward di skenario S_T = 140.000? Kunci: -Rp10.006/kg (total -Rp100,06 juta).</p>
<h4>Batas Cakupan</h4><p>Uji konsistensi akhir lindung nilai.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan terpadu di Subbab D. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Mendapati total kas berbeda antar-skenario akibat salah hitung K atau salah tanda.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyatukan nilai f_1 di neraca tengah tahun dan kepastian kas akhir di akhir tahun ke dalam satu ringkasan eksekutif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan keduanya tanpa membingungkan nilai mark-to-market sementara dengan kas terealisasi.</p>
<h4>Poin bahasan</h4><p>Pelaporan posisi tengah tahun vs arus kas jatuh tempo.</p>
<h4>Definisi &amp; notasi</h4><p>f_1 adalah estimasi nilai wajar hari ini, sedangkan Q x K adalah arus kas final saat T.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua kalimat terpisah: satu untuk laporan neraca tengah tahun, satu untuk proyeksi kas akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan: 'Per bulan ke-6, kontrak short forward tembaga mencatat aset derivatif Rp99,97 juta (f_1). Bila ditahan hingga jatuh tempo bulan ke-12, total pendapatan perusahaan terkunci penuh di Rp1,30 miliar.' Latihan: Apakah aset Rp99,97 juta itu sudah pasti menjadi kas akhir? Kunci: Tidak, nilainya akan berubah mengikuti S_t hingga jatuh tempo.</p>
<h4>Batas Cakupan</h4><p>Komunikasi keuangan lintas-departemen.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek biaya simpan penutup Bab 17 di Subbab E. Sumber: McDonald (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai wajar f_1 ke total kas akhir Q x K (penghitungan ganda!).</p>
</details>
<details>
<summary><h3>E. Memeriksa biaya simpan</h3></summary>
<p><strong>Catatan:</strong> Memastikan biaya simpan aktual selama menunggu penjualan fisik hingga T diperhitungkan terhadap pendapatan bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pendapatan kotor terkunci (Q x K) dari margin bersih setelah biaya gudang fisik.</p>
<h4>Poin bahasan</h4><p>Arus kas bersih produsen = Q x K - FV(biaya simpan fisik).</p>
<h4>Definisi &amp; notasi</h4><p>Karena perusahaan sendiri yang menyimpan fisik 10 ton sebelum diserahkan di T, biaya simpan selama 1 tahun tetap harus dibayar dari kas Q x K.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan nilai masa depan biaya simpan 1 tahun dari pendapatan forward terkunci.</p>
<h4>Contoh &amp; latihan</h4><p>Pendapatan kotor terkunci di Subbab B = Rp129.994/kg. Jika biaya simpan aktual 2% kontinu ≈ Rp120.000 (e^{0,02}-1) ≈ Rp2.424/kg, pendapatan bersih setelah biaya simpan ≈ Rp127.570/kg. Latihan: Berapa selisihnya dibanding harga spot awal S_0 = Rp120.000? Kunci: Rp7.570/kg (mencerminkan imbal hasil bunga modal bebas risiko ~6%).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju studi kasus puncak panen di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus penguncian harga panen Bab 18. Sumber: Hull (2022), Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Mengira forward jual membebaskan produsen dari membayar biaya gudang selama memegang barang.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus penguncian harga panen</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menyatukan seluruh konsep Buku 25 pada satu studi kasus koperasi pertanian: melindungi panen 50 ton beras premium 6 bulan sebelum panen.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyusun parameter lengkap kasus koperasi: volume panen Q = 50.000 kg, S_0 = Rp12.000/kg, biaya simpan U = Rp300/kg (di muka), r = 6% kontinu, T = 0,5 tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh data kasus ke simbol baku forward dan menentukan arah posisi (short hedge).</p>
<h4>Poin bahasan</h4><p>Q = 50.000 kg, S_0 = Rp12.000/kg, U = Rp300/kg, r = 6%, T = 0,5.</p>
<h4>Definisi &amp; notasi</h4><p>Biaya pokok produksi (HPP) koperasi Rp11.200/kg sehingga titik impas total = Rp560 juta.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat seluruh data input kasus dalam satu kotak parameter sebelum melakukan perhitungan.</p>
<h4>Contoh &amp; latihan</h4><p>Koperasi berencana memanen 50 ton (50.000 kg) dalam 6 bulan (T = 0,5) dengan HPP Rp11.200/kg. Harga pasar tunai hari ini S_0 = Rp12.000/kg, biaya simpan gudang &amp; pengeringan U = Rp300/kg, bunga bebas risiko r = 6% kontinu. Latihan: Arah kontrak mana yang melindungi harga jual koperasi? Kunci: Short forward 50.000 kg.</p>
<h4>Batas Cakupan</h4><p>Satu studi kasus terpadu sepanjang Bab 18.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan harga forward dan laba di Subbab B. Sumber: Hull (2022), Ch. 3 &amp; Ch. 5.</p>
<h4>Kesalahan umum</h4><p>Lupa mengonversi 50 ton menjadi 50.000 kg.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung harga forward tanpa arbitrase F_0, membandingkannya dengan tawaran distributor, serta menghitung laba bersih koperasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelayakan tawaran distributor Rp12.500/kg terhadap F_0 teoretis.</p>
<h4>Poin bahasan</h4><p>F_0 = (S_0 + U) e^{rT}; total kas masuk dan laba bersih.</p>
<h4>Definisi &amp; notasi</h4><p>F_0 = (12.000 + 300) e^{0,03} = 12.300 x 1,0304545 = Rp12.674,59/kg.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung F_0, bandingkan dengan kuotasi distributor, hitung total kas masuk Q x K dan kurangkan HPP.</p>
<h4>Contoh &amp; latihan</h4><p>Harga teoretis F_0 = Rp12.675/kg. Distributor menawar kontrak forward K = Rp12.500/kg (selisih diskon Rp175/kg atau 1,38%). Total penerimaan terkunci di K = Rp12.500: 50.000 x 12.500 = Rp625 juta. Dikurangi HPP Rp560 juta =&gt; laba kotor terkunci = Rp65 juta (margin 10,4% dari omzet). Latihan: Bila harga spot saat panen anjlok ke Rp10.500/kg, berapa rugi koperasi jika TIDAK melakukan lindung nilai? Kunci: 50.000 x (10.500 - 11.200) = rugi -Rp35 juta.</p>
<h4>Batas Cakupan</h4><p>Analisis numerik lengkap kasus koperasi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pengambilan keputusan di Subbab C. Sumber: McDonald (2022), Ch. 4 &amp; Ch. 6.</p>
<h4>Kesalahan umum</h4><p>Menilai tawaran Rp12.500 terlalu murah dibanding Rp12.675 tanpa membandingkan risiko kerugian -Rp35 juta jika tanpa hedge.</p>
</details>
<details>
<summary><h3>C. Memutuskan</h3></summary>
<p><strong>Catatan:</strong> Menilai tiga pilihan kebijakan: tanpa hedge (0%), hedge sebagian (50% = 25 ton), atau hedge penuh (100% = 50 ton).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan profil risiko dan laba ketiga strategi pada tiga skenario harga panen (Rp10.500, Rp12.500, Rp14.000).</p>
<h4>Poin bahasan</h4><p>Tabel keputusan 3 strategi x 3 skenario harga.</p>
<h4>Definisi &amp; notasi</h4><p>Hedge 50% mengunci sebagian laba sekaligus tetap memberi ruang kenaikan bila harga panen melonjak.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung laba kotor = (Q_hedge x K + Q_sisa x S_T) - Rp560 juta.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S_T = Rp10.500: hedge 0% (-Rp35 juta), hedge 50% (+Rp15 juta), hedge 100% (+Rp65 juta). Pada S_T = Rp14.000: hedge 0% (+Rp140 juta), hedge 50% (+Rp102,5 juta), hedge 100% (+Rp65 juta). Bila prioritas koperasi adalah menutup seluruh biaya anggota tanpa risiko gagal bayar, hedge 100% (atau 70%-80% untuk menyisakan cadangan risiko gagal panen) paling tepat. Latihan: Apa risiko mengunci hedge 100% bila panen tiba-tiba gagal dan hanya menghasilkan 35 ton? Kunci: Koperasi harus membeli 15 ton di pasar spot untuk memenuhi kontrak forward.</p>
<h4>Batas Cakupan</h4><p>Pertimbangan risiko kuantitas (quantity risk) pertanian.</p>
<h4>Keterkaitan</h4><p>Menuju penulisan kesimpulan kasus di Subbab D. Sumber: Hull (2022), Ch. 3.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan risiko cuaca/gagal panen saat menyarankan kontrak forward 100%.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum rekomendasi operasional yang mengaitkan harga forward tanpa arbitrase, margin laba, dan risiko cuaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun kesimpulan manajerial yang ringkas, berbasis angka, dan dapat ditindaklanjuti.</p>
<h4>Poin bahasan</h4><p>Rekomendasi: porsi hedge, batas negosiasi harga, mitigasi pihak lawan.</p>
<h4>Definisi &amp; notasi</h4><p>Keputusan lindung nilai harus menyebut angka nominal, alasan, serta batas risikonya.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun 3 kalimat: (1) target harga negosiasi; (2) porsi hedge; (3) mitigasi risiko gagal panen &amp; kredit.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan koperasi: 'Negosiasikan kurs forward mendekati harga wajar Rp12.675/kg (batas terima minimal Rp12.500/kg). Kunci short forward sebesar 75% (37,5 ton) untuk mengamankan titik impas sekaligus melindungi dari risiko gagal panen cuaca. Pastikan perjanjian memuat uang muka atau agunan distributor untuk menekan risiko gagal bayar.' Latihan: Pada porsi 75% di K = Rp12.500 dan sisa 25% terjual di Rp10.500, berapa total kas diterima? Kunci: 37.500 x 12.500 + 12.500 x 10.500 = 468,75 + 131,25 = Rp600 juta (tetap untung +Rp40 juta di atas HPP).</p>
<h4>Batas Cakupan</h4><p>Sintesis keputusan kasus puncak.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir seluruh Buku 25 di Subbab E. Sumber: McDonald (2022), Ch. 4-6.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan rekomendasi tanpa menyertakan uji sensitivitas bila panen meleset.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum empat pilar utama Buku 25 sebagai jembatan menuju Buku 26 (Interest Rate Swaps).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kontrak forward tunggal dari swap (rangkaian pertukaran arus kas berkala).</p>
<h4>Poin bahasan</h4><p>Sintesis Buku 25: F_0 tanpa arbitrase, f_t mark-to-market, basis &amp; konvergensi, lindung nilai &amp; risiko kredit.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat pilar Buku 25 menjadi landasan bagi Buku 26 (Interest Rate Swaps) dan Buku 27 (Opsi).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat rumus inti tiap pilar dalam satu lembar ringkasan penutup.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 25: F_0 = (S_0 + U - I) e^{(r + u - q - y)T}; f_t = (F_t - K) e^{-r(T-t)}; b_t = S_t - F_t -&gt; 0 saat t -&gt; T; short hedge mengunci harga jual namun memunculkan risiko basis dan kredit OTC. Latihan: Bagaimana hubungan sebuah interest rate swap (Buku 26) dengan kontrak forward suku bunga? Kunci: Swap merupakan portofolio beberapa kontrak forward suku bunga (FRA) dengan berbagai jatuh tempo.</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 25.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 25 dan mengantar ke Buku 26 (Interest Rate Swaps). Sumber: Hull (2022), Ch. 5 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menutup catatan tanpa menegaskan beda harga forward F_t dan nilai kontrak f_t.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks instrumen derivatif resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Hull, J. C. (2022). <em>Options, Futures, and Other Derivatives</em> (11th ed., Ch. 1-5, Ch. 6, Ch. 7, &amp; Ch. 24). Pearson Education.</li>
<li>McDonald, R. L. (2022). <em>Derivatives Markets</em> (3rd ed., Ch. 1-2, Ch. 4-6). Pearson Education.</li>
</ul>
</details>
