<h1>Interest Rate Swaps: Struktur dan Pembayaran Bersih</h1>

<h2>Daftar Bab Buku 26</h2>
<p><strong>Batas Cakupan:</strong> struktur swap suku bunga plain vanilla satu mata uang, jadwal pembayaran dan konvensi day-count, netting pembayaran bersih, valuasi swap berbasis kurva forward maupun dekomposisi dua obligasi (B_float - B_fix), lindung nilai utang mengambang, faktor diskonto dan bootstrap, tabel jadwal multi-periode, risiko suku bunga (DV01) dan risiko kredit pihak lawan, keunggulan komparatif, struktur jatuh tempo, serta kajian kasus pengelolaan utang daerah. Forwards/futures dibahas di Buku 25 dan opsi di Buku 27.</p>
<ol>
<li>Bab 1: Gagasan kontrak swap suku bunga</li>
<li>Bab 2: Struktur pembayaran swap</li>
<li>Bab 3: Pembayaran bersih</li>
<li>Bab 4: Nilai swap</li>
<li>Bab 5: Swap sebagai tukar obligasi</li>
<li>Bab 6: Swap dan lindung nilai utang</li>
<li>Bab 7: Faktor diskonto pada swap</li>
<li>Bab 8: Swap pada beberapa periode</li>
<li>Bab 9: Tabel jadwal swap</li>
<li>Bab 10: Risiko dalam swap</li>
<li>Bab 11: Kesalahan umum swap</li>
<li>Bab 12: Latihan pembayaran bersih</li>
<li>Bab 13: Latihan nilai swap</li>
<li>Bab 14: Soal cerita perusahaan berutang</li>
<li>Bab 15: Menaksir manfaat swap</li>
<li>Bab 16: Swap dan struktur jatuh tempo</li>
<li>Bab 17: Gabungan pembayaran dan nilai</li>
<li>Bab 18: Kajian kasus pengelolaan utang daerah</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan kontrak swap suku bunga</h2></summary>
<p><strong>Catatan:</strong> Bab 1 memperkenalkan swap suku bunga plain vanilla sebagai kesepakatan bilateral untuk menukar serangkaian pembayaran bunga tetap dengan bunga mengambang atas suatu nilai pokok nosional yang sama.</p>
<details>
<summary><h3>A. Tukar pembayaran bunga</h3></summary>
<p><strong>Catatan:</strong> Memahami mekanisme pertukaran arus kas bunga periodik tanpa pertukaran pokok nosional pada swap suku bunga mata uang tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pokok nosional (notional principal) dari pinjaman pokok yang benar-benar diserahkan.</p>
<h4>Poin bahasan</h4><p>Pokok nosional N, tingkat bunga tetap c (swap rate), tingkat acuan mengambang r_float (misal SOFR/JIBOR).</p>
<h4>Definisi &amp; notasi</h4><p>Pada interest rate swap satu mata uang, pokok nosional N tidak pernah berpindah tangan; N hanya digunakan sebagai pengali perhitungan bunga.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan pokok nosional N; (2) tentukan tenor total T dan frekuensi bayar m; (3) identifikasi acuan mengambang dan suku bunga tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Bank A dan Perusahaan B menyepakati swap 2 tahun dengan nosional N = Rp100 miliar, bayar tahunan. B membayar bunga tetap 7% (Rp7 miliar/tahun) dan menerima bunga mengambang acuan. Pokok Rp100 miliar tidak pernah dikirim di awal maupun akhir kontrak. Latihan: Mengapa pokok nosional tidak perlu dipertukarkan pada swap mata uang tunggal? Kunci: Karena kedua pihak sama-sama wajib membayar pokok yang identik dalam mata uang yang sama sehingga saling meniadakan.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada interest rate swap (IRS) satu mata uang; cross-currency swap di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 1 menuju pembedaan pihak tetap dan mengambang di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira pokok nosional Rp100 miliar benar-benar dicairkan seperti kredit bank.</p>
</details>
<details>
<summary><h3>B. Pihak tetap dan mengambang</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi posisi fixed-rate payer (pembayar tetap / penerima mengambang) dan floating-rate payer (pembayar mengambang / penerima tetap).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan siapa yang diuntungkan ketika suku bunga acuan naik di atas tingkat swap tetap.</p>
<h4>Poin bahasan</h4><p>Payer swap (bayar tetap, terima mengambang) vs Receiver swap (terima tetap, bayar mengambang).</p>
<h4>Definisi &amp; notasi</h4><p>Jika acuan mengambang naik melebihi tingkat tetap K, fixed-rate payer menerima selisih positif; jika turun di bawah K, floating-rate payer yang menerima selisih positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai siapa yang membayar 'Fixed' dan siapa yang membayar 'Floating', lalu uji skenario kenaikan suku bunga +1%.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan B adalah fixed-rate payer pada K = 7,0% dengan N = Rp50 miliar. Saat acuan naik menjadi 8,5%, B diuntungkan sebesar (8,5% - 7,0%) x Rp50 miliar = +Rp750 juta/tahun (menerima 8,5%, membayar 7,0%). Latihan: Bagaimana dampaknya bagi Bank A (receiver swap) pada kondisi acuan 8,5%? Kunci: Bank A membayar selisih bersih Rp750 juta kepada B.</p>
<h4>Batas Cakupan</h4><p>Konvensi terminologi pasar swap global.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh kasus numerik pertama di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menyebut fixed-rate payer sebagai pihak yang merugi saat suku bunga acuan melonjak.</p>
</details>
<details>
<summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menjalankan satu periode penuh pembayaran swap plain vanilla untuk membandingkan arus kas kotor dan arus kas bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kewajiban tetap, kewajiban mengambang, dan selisih bersih pada satu periode kupon.</p>
<h4>Poin bahasan</h4><p>Arus kas tetap = N x K x delta; arus kas mengambang = N x r_float x delta.</p>
<h4>Definisi &amp; notasi</h4><p>Pada periode dengan pecahan tahun delta = 0,5 (semesteran): Net_payer = N x (r_float - K) x delta.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua kaki secara terpisah lalu kurangkan untuk memperoleh selisih bersih.</p>
<h4>Contoh &amp; latihan</h4><p>Swap semesteran N = Rp200 miliar, K = 6,0%/tahun, acuan semester ini r_float = 6,8%/tahun, delta = 0,5. Kaki tetap = 200M x 6,0% x 0,5 = Rp6,0 miliar. Kaki mengambang = 200M x 6,8% x 0,5 = Rp6,8 miliar. Pembayaran bersih: floating payer mengirim Rp0,8 miliar (Rp800 juta) ke fixed payer. Latihan: Bila r_float turun ke 5,4%, berapa dan ke arah mana pembayaran bersih? Kunci: 200M x (6,0% - 5,4%) x 0,5 = Rp600 juta dari fixed payer ke floating payer.</p>
<h4>Batas Cakupan</h4><p>Asumsi tanpa margin spread tambahan di atas acuan mengambang.</p>
<h4>Keterkaitan</h4><p>Menyiapkan verifikasi hasil perhitungan di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan faktor periode delta = 0,5 pada swap semesteran.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji prinsip zero-sum pada setiap tanggal pembayaran swap: arus kas bersih pihak A + pihak B = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan tidak ada selisih tanda atau salah faktor periode antara kedua pihak.</p>
<h4>Poin bahasan</h4><p>Net_A + Net_B = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih pembayaran selalu tepat sama dengan N x |r_float - K| x delta.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek dengan rumus langsung N x (r_float - K) x delta dan bandingkan dengan selisih dua kaki bruto.</p>
<h4>Contoh &amp; latihan</h4><p>Dari contoh Subbab C: kaki mengambang Rp6,8M - kaki tetap Rp6,0M = Rp0,8M. Cek langsung: 200M x (0,068 - 0,060) x 0,5 = 200M x 0,004 = Rp0,8M (identik!). Latihan: Bila keduanya dijumlah dengan tanda arah (+0,8M dan -0,8M), berapa hasilnya? Kunci: 0.</p>
<h4>Batas Cakupan</h4><p>Audit rekonsiliasi dasar setiap tanggal reset.</p>
<h4>Keterkaitan</h4><p>Menuju latihan hitung pembayaran bersih di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menganggap total arus kas bruto (Rp6,8M + Rp6,0M) adalah dana yang dikirim antarbank.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan pembayaran bersih pada frekuensi kuartalan (delta = 0,25) dan semesteran (delta = 0,5).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi tingkat tahunan ke nominal pembayaran periode pendek dengan tepat.</p>
<h4>Poin bahasan</h4><p>Kuartalan: delta = 0,25 (atau Act/360); semesteran: delta = 0,5 (atau 180/360).</p>
<h4>Definisi &amp; notasi</h4><p>Net_fixed_payer = N x (r_float - K) x delta (positif = menerima, negatif = membayar).</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan N, selisih (r_float - K), dan pecahan waktu delta.</p>
<h4>Contoh &amp; latihan</h4><p>Swap kuartalan (delta = 0,25), N = Rp80 miliar, K = 7,2%, r_float = 6,4%. Net bagi fixed-rate payer = 80M x (0,064 - 0,072) x 0,25 = 80M x (-0,008) x 0,25 = -Rp160 juta (membayar Rp160 juta). Latihan: Hitung pembayaran bersih untuk N = Rp120 miliar, K = 5,5%, r_float = 6,0%, semesteran (delta = 0,5). Kunci: 120M x 0,005 x 0,5 = +Rp300 juta (fixed payer menerima Rp300 juta).</p>
<h4>Batas Cakupan</h4><p>Fokus pada kelancaran hitung pembayaran bersih.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan di Subbab F. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Memakai delta = 4 untuk kuartalan alih-alih 0,25 (1/4).</p>
</details>
<details>
<summary><h3>F. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memahami peran tingkat acuan pasar (seperti SOFR pasca-penghapusan LIBOR, Euribor, atau JIBOR/IndONIA) dan waktu penetapan (reset date vs payment date).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan penetapan di muka (in advance) yang dibayar di belakang (in arrears).</p>
<h4>Poin bahasan</h4><p>Reset date t_{i-1} dan payment date t_i; referensi overnight risk-free rate (RFR) seperti SOFR.</p>
<h4>Definisi &amp; notasi</h4><p>Pada swap standar, bunga mengambang yang dibayar pada t_i ditentukan pada t_{i-1} (atau rata-rata majemuk harian RFR sepanjang periode [t_{i-1}, t_i]).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: angka acuan mana yang berlaku untuk periode i, dan apakah ada spread tetap (misal SOFR + 20 bps)?</p>
<h4>Contoh &amp; latihan</h4><p>Pada swap yang menetapkan acuan di awal periode (in advance): acuan 6 bulan yang teramati pada 1 Januari (5,8%) digunakan untuk menghitung pembayaran tunai pada 1 Juli, bukan acuan yang baru muncul 1 Juli. Latihan: Mengapa pasar global beralih dari LIBOR ke SOFR dalam edisi terbaru buku teks derivatif? Kunci: Karena SOFR berbasis transaksi repo Treasury riil tanpa risiko kredit antarbank.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 1 mengenai acuan suku bunga modern.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju struktur jadwal pembayaran swap di Bab 2. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Memakai suku bunga yang baru diamati di tanggal pembayaran untuk menghitung bunga periode lampau pada kontrak in-advance.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Struktur pembayaran swap</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membahas kalender pembayaran swap, perbedaan konvensi dasar hari (day-count) antara kaki tetap dan kaki mengambang, serta rekonsiliasi jumlah hari aktual.</p>
<details>
<summary><h3>A. Jadwal pembayaran</h3></summary>
<p><strong>Catatan:</strong> Menyusun tanggal awal (effective date), tanggal reset, tanggal pembayaran (payment dates), dan tanggal jatuh tempo (maturity date).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan jumlah periode pembayaran dari tenor dan frekuensi kupon.</p>
<h4>Poin bahasan</h4><p>Tenor T (tahun), frekuensi m (2 = semesteran, 4 = kuartalan), total periode n = m x T.</p>
<h4>Definisi &amp; notasi</h4><p>Swap 3 tahun semesteran memiliki 6 tanggal pembayaran; swap 2 tahun kuartalan memiliki 8 tanggal pembayaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat daftar tanggal berurutan dari t_0 sampai t_n dan catat selisih hari aktual tiap interval.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 2 tahun semesteran dimulai 1 Januari 2026: tanggal pembayaran adalah 1 Juli 2026 (181 hari), 1 Januari 2027 (184 hari), 1 Juli 2027 (181 hari), dan 1 Januari 2028 (184 hari). Latihan: Berapa total jumlah pembayaran bunga pada swap 5 tahun kuartalan? Kunci: 5 x 4 = 20 pembayaran.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian akhir pekan kompleks (modified following) secara mendalam.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 menuju dasar perhitungan bunga (day-count) di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira tanggal mulai t_0 sudah termasuk satu pembayaran bunga.</p>
</details>
<details>
<summary><h3>B. Dasar perhitungan bunga</h3></summary>
<p><strong>Catatan:</strong> Membedakan konvensi day-count yang lazim berbeda di antara dua kaki swap: 30/360 (sering kaki tetap) vs Act/360 atau Act/365 (sering kaki mengambang).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung pecahan tahun delta_fix dan delta_flt secara tepat.</p>
<h4>Poin bahasan</h4><p>delta_30/360 = 180/360 (semesteran); delta_Act/360 = hari_aktual/360; delta_Act/365 = hari_aktual/365.</p>
<h4>Definisi &amp; notasi</h4><p>Karena kedua kaki bisa memakai day-count berbeda, pecahan tahun delta_fix tidak selalu tepat sama dengan delta_flt.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung jumlah hari aktual antar dua tanggal pembayaran, lalu bagi dengan pembagi konvensi masing-masing kaki.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk interval 184 hari (1 Juli 2026 ke 1 Januari 2027): kaki tetap 30/360 memakai delta_fix = 180/360 = 0,5000, sedangkan kaki mengambang Act/360 memakai delta_flt = 184/360 ≈ 0,5111. Latihan: Untuk interval 181 hari dengan konvensi Act/365, berapa nilai delta-nya? Kunci: 181/365 ≈ 0,49589.</p>
<h4>Batas Cakupan</h4><p>Penerapan praktis konvensi pasar swap.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh perhitungan dua day-count berbeda di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Memakai delta = 0,5 untuk kedua kaki saat kontrak eksplisit menyebut Act/360 di kaki mengambang.</p>
</details>
<details>
<summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung pembayaran tetap, pembayaran mengambang, dan selisih bersih ketika kedua kaki memakai konvensi hari berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan pengaruh selisih hari (184 vs 180) terhadap nilai rupiah pembayaran bersih.</p>
<h4>Poin bahasan</h4><p>Net = N x (r_float x delta_flt - K x delta_fix).</p>
<h4>Definisi &amp; notasi</h4><p>Rumus ringkas N x (r_float - K) x delta hanya berlaku bila delta_flt = delta_fix.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tiap kaki dengan delta masing-masing terlebih dahulu, lalu kurangkan.</p>
<h4>Contoh &amp; latihan</h4><p>N = Rp100 miliar, interval 184 hari, K = 6,0% (30/360 =&gt; delta = 0,5), r_float = 6,0% (Act/360 =&gt; delta = 184/360 = 0,51111). Walau kedua suku bunga sama-sama 6,0%, kaki tetap = 100M x 0,06 x 0,5 = Rp3,000 miliar, sedangkan kaki mengambang = 100M x 0,06 x 0,51111 = Rp3,0667 miliar! Selisih = Rp66,7 juta diterima oleh fixed payer. Latihan: Mengapa tetap ada pembayaran Rp66,7 juta padahal K = r_float = 6%? Kunci: Karena kaki mengambang memakai 184/360 &gt; 180/360.</p>
<h4>Batas Cakupan</h4><p>Contoh tajam pentingnya akurasi konvensi day-count.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan hasil perhitungan di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan pembayaran bersih pasti nol setiap kali K = r_float tanpa mengecek day-count.</p>
</details>
<details>
<summary><h3>D. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi rasio konversi antara Act/360 dan Act/365: r_{365} = r_{360} x (365/360).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kesetaraan ekonomi tingkat bunga antar dua konvensi pembagi hari.</p>
<h4>Poin bahasan</h4><p>Faktor konversi 365/360 ≈ 1,01389.</p>
<h4>Definisi &amp; notasi</h4><p>Tingkat bunga 6,00% basis Act/360 setara dengan 6,00% x (365/360) = 6,083% basis Act/365.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan tingkat Act/360 dengan 365/360 sebelum membandingkannya dengan tingkat Act/365.</p>
<h4>Contoh &amp; latihan</h4><p>Jika Bank X mengutip kaki mengambang 6,00% Act/360 dan Bank Y mengutip 6,05% Act/365, konversi Bank X ke Act/365 memberi 6,083%. Jadi kutipan Bank Y (6,05%) lebih rendah secara ekonomi! Latihan: Konversi 5,40% Act/360 ke basis Act/365. Kunci: 5,40% x (365/360) = 5,475%.</p>
<h4>Batas Cakupan</h4><p>Perbandingan apple-to-apple dua kuotasi suku bunga.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan tingkat acuan di Subbab E. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Membandingkan angka 6,00% Act/360 dan 6,05% Act/365 secara langsung tanpa konversi.</p>
</details>
<details>
<summary><h3>E. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan dasar hari yang digunakan tingkat acuan cocok dengan spesifikasi konfirmasi swap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek apakah tingkat acuan yang dikutip berupa tingkat tahunan nominal sederhana (simple annualized) atau majemuk.</p>
<h4>Poin bahasan</h4><p>Simple annualized rate (konvensi pasar uang/swap) vs compounded rate.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kontrak swap standar, pembayaran periode dihitung dengan bunga sederhana N x r x delta (bukan (1 + r)^delta - 1).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa konfirmasi kontrak: gunakan rumus linear N x r x delta untuk kupon swap standar.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 1 tahun semesteran dengan N = Rp50 miliar dan K = 6% nominal semesteran (3% per semester) membayar tepat Rp1,5 miliar per semester, bukan 50M x ((1,06)^0,5 - 1) = Rp1,478 miliar. Latihan: Kapan faktor (1+r)^delta dipakai? Kunci: Ketika mengonversi tingkat efektif tahunan (EAR) ke tingkat periodik.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 2 menuju mekanisme pembayaran bersih di Bab 3.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju pembayaran bersih Bab 3. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Memakai pangkat eksponensial (1 + K)^0,5 - 1 untuk menghitung kupon swap tetap standar.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Pembayaran bersih</h2></summary>
<p><strong>Catatan:</strong> Bab 3 memfokuskan pembahasan pada mekanisme netting pembayaran (hanya selisih yang ditransfer) dan manfaat efisiensi likuiditas serta penurunan risiko penyelesaian.</p>
<details>
<summary><h3>A. Hanya selisih yang dibayar</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa kontrak swap menukar pembayaran bersih (net settlement) alih-alih mengirim dua arus kas penuh berlawanan arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat operasional dan kredit dari netting pembayaran.</p>
<h4>Poin bahasan</h4><p>Gross payment (bruto) vs Net payment (bersih).</p>
<h4>Definisi &amp; notasi</h4><p>Jika A berutang Rp3,4 miliar ke B dan B berutang Rp3,0 miliar ke A pada hari yang sama, satu transfer Rp400 juta dari A ke B melunasi keduanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah uang tunai yang berpindah pada gross vs net settlement.</p>
<h4>Contoh &amp; latihan</h4><p>Pada swap N = Rp100 miliar (semesteran, K = 6%, r_float = 6,8%): gross membutuhkan transfer keluar Rp3,0M dan masuk Rp3,4M (total perputaran Rp6,4M). Dengan netting, hanya Rp400 juta yang berpindah (menghemat kebutuhan likuiditas harian 93,75%!). Latihan: Apa dampak netting bila salah satu pihak bangkrut tepat pada hari pembayaran? Kunci: Mencegah risiko settlement (mengirim Rp3,0M namun tidak menerima Rp3,4M).</p>
<h4>Batas Cakupan</h4><p>Fokus pada netting pembayaran dalam satu kontrak swap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju contoh kasus perhitungan arus kas bersih multi-skenario di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menyiapkan dana kas sebesar pembayaran bruto Rp3,4M padahal kontrak menggunakan net settlement.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung pembayaran bersih untuk tiga skenario tingkat acuan (di bawah, sama dengan, dan di atas tingkat tetap K).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan nominal dan arah transfer yang jelas (siapa membayar siapa).</p>
<h4>Poin bahasan</h4><p>Tiga kasus: r_float &lt; K, r_float = K, r_float &gt; K.</p>
<h4>Definisi &amp; notasi</h4><p>Arah selalu ke pihak dengan bunga lebih rendah? Bukan: pihak dengan suku bunga yang wajib dibayarnya lebih besar membayar selisihnya ke pihak lawan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Fixed - Floating; bila positif fixed payer membayar, bila negatif floating payer membayar.</p>
<h4>Contoh &amp; latihan</h4><p>Swap semesteran (delta = 0,5), N = Rp60 miliar, K = 6,5%. Skenario 1 (r = 5,5%): Fixed Rp1,95M vs Float Rp1,65M =&gt; Fixed payer bayar Rp300 juta. Skenario 2 (r = 6,5%): Rp0 (tidak ada transfer). Skenario 3 (r = 7,3%): Fixed Rp1,95M vs Float Rp2,19M =&gt; Floating payer bayar Rp240 juta. Latihan: Berapa pembayaran bersih bila r = 8,0%? Kunci: 60M x (0,080 - 0,065) x 0,5 = Rp450 juta dari floating payer ke fixed payer.</p>
<h4>Batas Cakupan</h4><p>Pelatihan ketepatan arah pembayaran bersih.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan tanda dan satuan di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menulis angka 'Rp300 juta' tanpa menyatakan siapa pembayar dan siapa penerima.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil pembayaran bersih menggunakan basis poin (1 bps = 0,01% = 0,0001) sebagai pemeriksaan mental cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek angka transfer bersih dalam hitungan detik memakai konversi bps.</p>
<h4>Poin bahasan</h4><p>1 bps pada Rp1 miliar selama 1 tahun = Rp100.000.</p>
<h4>Definisi &amp; notasi</h4><p>Net = N x (selisih bps / 10.000) x delta.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah selisih suku bunga ke bps, kalikan nilai 1 bps (DV01 sederhana satu periode).</p>
<h4>Contoh &amp; latihan</h4><p>Pada N = Rp60 miliar, delta = 0,5: nilai 1 bps = 60.000.000.000 x 0,0001 x 0,5 = Rp3 juta. Untuk selisih 80 bps (7,3% - 6,5%), pembayaran bersih = 80 x Rp3 juta = Rp240 juta (cocok!). Latihan: Cek mental untuk selisih 150 bps (8,0% - 6,5%). Kunci: 150 x Rp3 juta = Rp450 juta.</p>
<h4>Batas Cakupan</h4><p>Alat audit mental cepat praktisi treasuri.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan hubungan swap dan volatilitas bunga di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Salah mengonversi 1 bps menjadi 0,1% (meleset faktor 10 kali).</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan bahwa profil arus kas bersih swap bersifat simetris dan berisiko dua arah, berbeda dari kontrak opsi suku bunga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa fixed-rate payer tetap harus membayar selisih saat bunga turun tajam.</p>
<h4>Poin bahasan</h4><p>Simetri payoff linear terhadap tingkat acuan r_float.</p>
<h4>Definisi &amp; notasi</h4><p>Pembayaran bersih adalah fungsi linear dari (r_float - K) tanpa batas atas maupun bawah.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan kontrak cap suku bunga (tidak perlu bayar saat r_float &lt; K, tetapi ada premi di awal).</p>
<h4>Contoh &amp; latihan</h4><p>Jika bunga acuan turun 200 bps di bawah K, fixed-rate payer pada swap N = Rp60M semesteran membayar Rp600 juta tiap semester. Itu merupakan harga atas kepastian bunga tetap 6,5% tanpa membayar premi awal. Latihan: Instrumen apa yang melindungi dari kenaikan bunga namun tidak memaksa bayar saat bunga turun? Kunci: Interest rate cap (serangkaian opsi beli suku bunga).</p>
<h4>Batas Cakupan</h4><p>Membedakan karakter kewajiban linear swap dari opsi.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan arus kas bersih di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira fixed-rate payer tidak perlu membayar apa pun ketika suku bunga acuan jatuh di bawah K.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun format jurnal/catatan pembayaran bersih tiap tanggal settlement agar mudah direkonsiliasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menata kolom tanggal reset, tanggal bayar, r_float, K, delta, arah transfer, dan nominal bersih.</p>
<h4>Poin bahasan</h4><p>Kolom: Periode | Reset | Bayar | r_float | K | delta | Net | Arah.</p>
<h4>Definisi &amp; notasi</h4><p>Pencatatan yang lengkap mencegah sengketa rekonsiliasi antar-treasuri.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan setiap periode ke satu baris dengan tanda konsisten (+ terima, - bayar).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh baris 1 (sudut pandang fixed payer): Periode 1 | 1 Jan | 1 Jul | 6,80% | 6,00% | 0,50 | +Rp400 jt | Terima dari Bank. Latihan: Bagaimana tanda di sudut pandang Bank (floating payer)? Kunci: -Rp400 jt (Bayar ke Perusahaan).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 3 menuju valuasi nilai wajar swap di Bab 4.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju nilai swap Bab 4. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mencatat arus kas tanpa menuliskan sudut pandang pihak mana yang dipakai.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Nilai swap</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membahas nilai wajar (mark-to-market) interest rate swap sebagai nilai sekarang dari seluruh selisih pembayaran tetap dan mengambang yang diharapkan di masa depan.</p>
<details>
<summary><h3>A. Nilai sekarang selisih pembayaran</h3></summary>
<p><strong>Catatan:</strong> Memahami bahwa saat swap baru ditandatangani pada par swap rate K = s_0, nilai awalnya adalah V_0 = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung V_t sebagai PV seluruh arus kas bersih sisa periode menggunakan faktor diskonto pasar terkini.</p>
<h4>Poin bahasan</h4><p>Nilai swap V_t, faktor diskonto P(t, t_i), tingkat forward f_i.</p>
<h4>Definisi &amp; notasi</h4><p>Dari sisi fixed-rate payer: V_t = Sigma N x (f_i - K) x delta_i x P(t, t_i).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ambil forward rate f_i tiap periode tersisa; (2) hitung selisih (f_i - K); (3) kalikan N x delta_i x P(t, t_i); (4) jumlahkan.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 1 tahun sisa 2 periode semesteran (delta = 0,5), N = Rp100 miliar, K = 6,0%. Kurva pasar saat ini memberi forward rate f_1 = 6,5%, f_2 = 6,8%, dengan faktor diskonto P_1 = 0,970, P_2 = 0,938. Periode 1: 100M x 0,005 x 0,5 x 0,970 = +Rp242,5 juta. Periode 2: 100M x 0,008 x 0,5 x 0,938 = +Rp375,2 juta. Total nilai V_t bagi fixed payer = +Rp617,7 juta. Latihan: Berapa nilai swap dari sisi floating payer? Kunci: -Rp617,7 juta.</p>
<h4>Batas Cakupan</h4><p>Valuasi menggunakan kurva tunggal bebas risiko (single-curve OIS/SOFR).</p>
<h4>Keterkaitan</h4><p>Membuka Bab 4 menuju contoh perubahan suku bunga pasar di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan seluruh arus kas sisa memakai tingkat tetap kontrak K alih-alih kurva diskonto pasar terkini.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung perubahan nilai swap ketika seluruh kurva suku bunga naik atau turun sejajar (parallel shift).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat bagaimana nilai swap bagi fixed-rate payer melonjak positif saat suku bunga pasar naik.</p>
<h4>Poin bahasan</h4><p>Sensitivitas nilai swap terhadap pergerakan suku bunga pasar.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai swap fixed payer ≈ (s_t - K) x Annuity(t), di mana Annuity(t) = N x Sigma delta_i P(t, t_i).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung par swap rate baru s_t dan kalikan selisih (s_t - K) dengan nilai sekarang anuitas PV01/Annuity.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A (K = 6,0%, N = Rp100M, P_1 = 0,970, P_2 = 0,938, delta = 0,5): Annuity = 100M x 0,5 x (0,970 + 0,938) = Rp95,4 miliar. Jika par swap rate pasar baru s_t = 6,647%, nilai swap = (0,06647 - 0,06000) x 95,4M ≈ +Rp617,2 juta. Latihan: Bila s_t turun ke 5,50%, berapa taksiran nilai swap fixed payer? Kunci: (0,055 - 0,060) x 95,4M = -Rp477 juta.</p>
<h4>Batas Cakupan</h4><p>Metode cepat valuasi via par swap rate baru.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan tanda dan rekonsiliasi di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira nilai swap naik bagi fixed-rate payer ketika suku bunga pasar turun.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji konsistensi bahwa pada saat t = 0 dengan K = s_0 (par swap rate), V_0 tepat sama dengan nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan rumus par swap rate s_0 = (1 - P(0, T)) / Sigma delta_i P(0, t_i).</p>
<h4>Poin bahasan</h4><p>Rumus par swap rate s_0.</p>
<h4>Definisi &amp; notasi</h4><p>s_0 adalah tingkat bunga tetap tunggal yang menyamakan PV kaki tetap dengan PV kaki mengambang.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan K = s_0 ke rumus V_0 dan pastikan hasilnya tepat nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 2 periode semesteran (delta = 0,5) dengan P_1 = 0,970 dan P_2 = 0,938: s_0 = (1 - 0,938) / (0,5 x (0,970 + 0,938)) = 0,062 / 0,954 = 6,499%. Latihan: Berapa nilai awal swap bila K ditetapkan 6,499%? Kunci: Tepat Rp0 (nol).</p>
<h4>Batas Cakupan</h4><p>Verifikasi kesetaraan nilai awal nol.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan interpretasi nilai swap di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Lupa menyertakan pecahan periode delta = 0,5 pada penyebut rumus par swap rate.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan arti praktis nilai swap V_t: harga tunai yang harus dibayar atau diterima untuk menutup kontrak lebih awal (early termination / unwind).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan apakah perusahaannya harus membayar atau menerima kas saat menghentikan swap di tengah jalan.</p>
<h4>Poin bahasan</h4><p>Unwind / termination value = V_t.</p>
<h4>Definisi &amp; notasi</h4><p>Pihak dengan V_t &gt; 0 berhak menerima kas sebesar V_t jika kontrak dihentikan hari ini; pihak dengan V_t &lt; 0 wajib membayar |V_t|.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan tanda V_t dengan arah kas masuk/keluar saat penutupan kontrak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus Subbab A (V_t = +Rp617,7 juta untuk fixed payer), jika perusahaan mengakhiri swap hari ini, bank wajib membayar Rp617,7 juta tunai ke perusahaan. Latihan: Mengapa bank mau membayar Rp617,7 juta? Kunci: Karena kontrak lama memberi bunga tetap 6,0% saat pasar sudah 6,65%, sehingga menghentikannya membebaskan bank dari kewajiban selisih masa depan.</p>
<h4>Batas Cakupan</h4><p>Makna ekonomi mark-to-market swap.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung pembayaran bersih dan nilai di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menyangka penutupan swap lebih awal selalu gratis tanpa pembayaran selisih nilai wajar.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan satu arus kas periode pertama yang sudah diketahui acuan reset-nya bersama PV sisa periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasukkan tingkat reset historis untuk periode terdekat dan forward rate untuk periode berikutnya.</p>
<h4>Poin bahasan</h4><p>Periode 1 memakai r_reset (sudah terkunci), periode 2..n memakai f_i pasar.</p>
<h4>Definisi &amp; notasi</h4><p>Jangan mengganti acuan periode 1 yang sudah dikunci pada tanggal reset lalu dengan forward rate baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan arus kas periode 1 (tetap) dari arus kas periode 2..n (berbasis forward curve).</p>
<h4>Contoh &amp; latihan</h4><p>Swap sisa 1 tahun (2 periode semesteran, N = Rp50M, K = 6%, delta = 0,5). Acuan periode 1 sudah terkunci di 6,2%; forward periode 2 = 6,6%. Diskonto P_1 = 0,975, P_2 = 0,945. PV_1 = 50M x 0,002 x 0,5 x 0,975 = +Rp48,75 juta. PV_2 = 50M x 0,006 x 0,5 x 0,945 = +Rp141,75 juta. Total V_t = +Rp190,50 juta. Latihan: Bagaimana bila r_reset periode 1 ternyata 5,8%? Kunci: PV_1 = -Rp48,75 juta, sehingga total V_t = +Rp93,00 juta.</p>
<h4>Batas Cakupan</h4><p>Penanganan praktis swap di antara dua tanggal pembayaran.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan di Subbab F. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menimpa tingkat bunga reset periode 1 yang sudah terkunci dengan forward rate hari ini.</p>
</details>
<details>
<summary><h3>F. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa kurva forward f_i dan faktor diskonto P(t, t_i) diambil dari kurva suku bunga yang saling konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi rumus hubungan forward rate f_i = (1/delta_i) x (P(t, t_{i-1})/P(t, t_i) - 1).</p>
<h4>Poin bahasan</h4><p>Konsistensi P(t, t_i) dan f_i.</p>
<h4>Definisi &amp; notasi</h4><p>Jika f_i konsisten dengan P(t, t_i), maka PV seluruh kaki mengambang + PV pokok akhir tepat sama dengan N.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek: dari P_0 = 1, P_1 = 0,970, P_2 = 0,938, delta = 0,5 =&gt; f_1 = 2(1/0,970 - 1) = 6,186%; f_2 = 2(0,970/0,938 - 1) = 6,823%.</p>
<h4>Contoh &amp; latihan</h4><p>Menggunakan f_1 = 6,186% dan f_2 = 6,823% dari kurva P di atas memastikan tidak ada celah arbitrase antar-periode dalam valuasi swap. Latihan: Hitung f_2 bila P_1 = 0,975 dan P_2 = 0,945 (delta = 0,5). Kunci: 2 x (0,975/0,945 - 1) = 6,349%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 4 menuju pandangan swap sebagai tukar obligasi di Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju swap sebagai tukar obligasi Bab 5. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengambil f_i dari satu sumber kurva dan P(t, t_i) dari sumber lain yang tidak konsisten.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Swap sebagai tukar obligasi</h2></summary>
<p><strong>Catatan:</strong> Bab 5 menunjukkan dekomposisi klasik bahwa interest rate swap setara dengan posisi panjang pada satu obligasi dan posisi pendek pada obligasi lain.</p>
<details>
<summary><h3>A. Obligasi bunga tetap dan mengambang</h3></summary>
<p><strong>Catatan:</strong> Memahami identitas V_swap(fixed payer) = B_float - B_fix dan V_swap(floating payer) = B_fix - B_float.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penambahan pertukaran pokok virtual N di tanggal jatuh tempo tidak mengubah nilai swap.</p>
<h4>Poin bahasan</h4><p>B_fix (nilai sekarang obligasi kupon tetap K), B_float (nilai sekarang obligasi bunga mengambang).</p>
<h4>Definisi &amp; notasi</h4><p>Pada tanggal reset tepat setelah kupon dibayar, obligasi bunga mengambang selalu bernilai tepat sama dengan nilai pari: B_float = N.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan pokok N pada kedua kaki swap di t = T sehingga berubah menjadi dua obligasi penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 2 tahun N = Rp100 miliar (bayar tetap K = 6%, terima mengambang). Di t = T, menambahkan penerimaan Rp100M dan pembayaran Rp100M bernilai bersih nol. Maka fixed payer setara memegang obligasi mengambang (B_float) dan menjual obligasi tetap (B_fix): V_swap = B_float - B_fix. Latihan: Pada saat t = 0 (baru terbit di par rate), berapa nilai B_fix jika B_float = Rp100M? Kunci: Tepat Rp100M sehingga V_0 = 0.</p>
<h4>Batas Cakupan</h4><p>Dekomposisi klasik valuasi swap tanpa menghitung forward rate eksplisit.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 5 menuju contoh numerik perhitungan B_fix dan B_float di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Membalik tanda sehingga menulis nilai fixed payer sebagai B_fix - B_float.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai swap pada tanggal di antara dua pembayaran kupon memakai rumus B_float = (N + k_1) P(t, t_1) dan B_fix = Sigma C P(t, t_i) + N P(t, T).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi V_swap = B_float - B_fix dengan data riil.</p>
<h4>Poin bahasan</h4><p>k_1 = kupon mengambang periode berjalan yang sudah ditetapkan pada reset terakhir.</p>
<h4>Definisi &amp; notasi</h4><p>B_float = (N + k_1) x P(t, t_1), karena tepat pada t_1 nilai obligasi mengambang reset kembali ke N.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung B_fix (semua kupon tetap + pokok), hitung B_float ((N + k_1) x P_1), lalu kurangkan.</p>
<h4>Contoh &amp; latihan</h4><p>Swap N = Rp100 miliar, K = 6% semesteran (kupon Rp3M), sisa 2 periode (t_1 = 0,5, t_2 = 1,0). Kupon mengambang periode 1 sudah ditetapkan 6,4% (k_1 = Rp3,2M). Diskonto pasar P_1 = 0,970, P_2 = 0,938. B_float = (100 + 3,2) x 0,970 = Rp100,104M. B_fix = 3(0,970) + 103(0,938) = 2,910 + 96,614 = Rp99,524M. V_swap(fixed payer) = 100,104 - 99,524 = +Rp580 juta. Latihan: Berapa nilai B_float jika hari ini tepat tanggal reset baru (t_1 = 0,5)? Kunci: Tepat Rp100M.</p>
<h4>Batas Cakupan</h4><p>Aplikasi metode selisih dua obligasi.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan kesamaan dengan metode forward di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan seluruh kupon mengambang sampai t_n padahal cukup satu periode ke t_1 karena reset ke par.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa metode B_float - B_fix memberikan hasil tepat sama dengan metode PV(forward - K) dari Bab 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan cek silang kedua metode valuasi swap.</p>
<h4>Poin bahasan</h4><p>Identitas: B_float - B_fix = Sigma N (f_i - K) delta_i P_i.</p>
<h4>Definisi &amp; notasi</h4><p>Kedua pendekatan adalah dua wajah aljabar yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f_2 tersirat dari P_1 = 0,970 dan P_2 = 0,938, lalu bandingkan PV selisih kupon.</p>
<h4>Contoh &amp; latihan</h4><p>Dari P_1 = 0,970, P_2 = 0,938: f_2 = 2(0,970/0,938 - 1) = 6,823%. PV_1 = (3,2 - 3,0) x 0,970 = Rp194 juta. PV_2 = 100(0,06823 - 0,060)(0,5)(0,938) = Rp386 juta. Total = 194 + 386 = Rp580 juta (tepat sama dengan B_float - B_fix!). Latihan: Apa keunggulan utama metode B_float - B_fix dibanding metode FRA? Kunci: Lebih singkat pada swap bertenor panjang (misal 10 tahun) karena tak perlu menghitung 20 forward rate.</p>
<h4>Batas Cakupan</h4><p>Validasi silang dua kerangka valuasi utama.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan interpretasi durasi swap di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mendapati angka berbeda karena lupa menyertakan pokok N pada B_fix atau B_float.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan sensitivitas suku bunga (durasi) swap langsung dari selisih durasi dua obligasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa fixed-rate payer diuntungkan saat suku bunga naik.</p>
<h4>Poin bahasan</h4><p>Durasi B_fix jauh lebih panjang daripada durasi B_float (yang hanya sampai tanggal reset berikutnya).</p>
<h4>Definisi &amp; notasi</h4><p>Saat suku bunga naik, harga B_fix turun tajam sementara B_float hampir tidak berubah; maka V = B_float - B_fix melonjak naik.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan intuisi durasi untuk mengecek tanda perubahan nilai swap.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 5 tahun N = Rp100M memiliki durasi B_fix ~ 4,5 tahun dan B_float ~ 0,25 tahun. Kenaikan bunga 100 bps menurunkan B_fix ~ Rp4,5M sedangkan B_float turun sedikit sekali (~Rp0,25M), sehingga fixed payer untung ~ Rp4,25M. Latihan: Siapa yang diuntungkan bila suku bunga pasar turun 100 bps? Kunci: Floating-rate payer (receiver swap), sekitar Rp4,25M.</p>
<h4>Batas Cakupan</h4><p>Intuisi manajemen risiko durasi swap.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan tingkat acuan di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira durasi obligasi mengambang sama panjangnya dengan tenor akhir swap 5 tahun.</p>
</details>
<details>
<summary><h3>E. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan bahwa asumsi B_float = N pada tanggal reset berlaku hanya bila tingkat kupon mengambang sama dengan tingkat diskonto pasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa pada era multi-curve (pasca-2008), spread antara kurva proyeksi dan diskonto OIS/SOFR dapat menggeser nilai tipis B_float.</p>
<h4>Poin bahasan</h4><p>Asumsi single-curve vs realitas multi-curve.</p>
<h4>Definisi &amp; notasi</h4><p>Pada tingkat pengantar (buku ini), kurva proyeksi dan diskonto dianggap satu (single-curve) sehingga B_float tepat N pada tanggal reset.</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan asumsi single-curve secara eksplisit pada setiap penyelesaian soal B_float - B_fix.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tanggal reset t_0, bila proyeksi memakai JIBOR dan diskonto memakai OIS yang lebih rendah 10 bps, B_float sedikit di atas N. Namun dengan asumsi single-curve buku ini, B_float = N persis. Latihan: Kapan asumsi single-curve tepat 100%? Kunci: Ketika acuan kupon mengambang swap sama persis dengan acuan kurva diskonto bebas risiko (seperti SOFR OIS swap).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 5 menuju aplikasi lindung nilai utang di Bab 6.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju lindung nilai utang Bab 6. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa B_float hanya bernilai tepat par di tanggal reset dalam kerangka single-curve.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Swap dan lindung nilai utang</h2></summary>
<p><strong>Catatan:</strong> Bab 6 menunjukkan aplikasi paling populer swap suku bunga di dunia nyata: mengubah utang berbunga mengambang perusahaan menjadi biaya bunga tetap sintetis (atau sebaliknya).</p>
<details>
<summary><h3>A. Mengubah bunga mengambang jadi tetap</h3></summary>
<p><strong>Catatan:</strong> Merangkai pinjaman bank berbunga mengambang (acuan + spread) dengan fixed-rate payer swap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa komponen suku bunga acuan saling meniadakan.</p>
<h4>Poin bahasan</h4><p>Pinjaman: -(r_float + s); Swap fixed payer: +r_float - K; Gabungan: -(K + s).</p>
<h4>Definisi &amp; notasi</h4><p>Total biaya bunga efektif menjadi tetap sebesar (K + spread kredit s), terlepas dari naik-turunnya r_float.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan tiga arus kas: bayar bunga pinjaman, terima kaki mengambang swap, bayar kaki tetap swap.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan memiliki kredit bank Rp100 miliar berbunga JIBOR + 150 bps. Untuk menghindari risiko kenaikan suku bunga, perusahaan masuk fixed-rate payer swap pada K = 6,5% (menerima JIBOR). Total biaya tahunan = -(JIBOR + 1,5%) + JIBOR - 6,5% = -8,0% tetap! Latihan: Jika JIBOR melesat ke 9,0%, berapa total bunga efektif perusahaan? Kunci: Tetap 8,0% (bayar kredit 10,5%, terima swap bersih +2,5%).</p>
<h4>Batas Cakupan</h4><p>Konversi utang mengambang ke tetap sintetis.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju contoh tabel tiga skenario di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira tingkat tetap K = 6,5% adalah total biaya bunga akhir tanpa menambahkan spread kredit 150 bps.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel verifikasi 3 skenario (acuan 4%, 6,5%, dan 9%) untuk membuktikan kestabilan total biaya bunga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung arus kas pinjaman, arus kas bersih swap, dan biaya bunga gabungan.</p>
<h4>Poin bahasan</h4><p>Kolom: r_float | Bunga kredit | Net swap | Total bayar | % efektif.</p>
<h4>Definisi &amp; notasi</h4><p>Bila nosional, tanggal reset, dan day-count swap tepat cocok dengan kredit, biaya bunga efektif konstan di setiap baris.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung total bayar untuk masing-masing skenario dan bagi dengan pokok Rp100 miliar.</p>
<h4>Contoh &amp; latihan</h4><p>Pokok Rp100M, kredit acuan + 1,5%, swap K = 6,5% (tahunan). Skenario 4%: kredit -5,5M, swap -2,5M, total -8,0M (8,0%). Skenario 6,5%: kredit -8,0M, swap 0, total -8,0M (8,0%). Skenario 9%: kredit -10,5M, swap +2,5M, total -8,0M (8,0%). Latihan: Bagaimana bila pokok swap hanya Rp50M (partial hedge 50%) pada skenario 9%? Kunci: Kredit -10,5M, swap +1,25M, total -9,25M (9,25%).</p>
<h4>Batas Cakupan</h4><p>Bukti angka kepastian anggaran bunga.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan kecocokan parameter di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menganggap kerugian swap Rp2,5M di skenario 4% membuat biaya bunga melampaui anggaran 8,0%.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah ada mismatch antara pokok kredit, tanggal pembayaran, atau acuan indeks swap dengan pinjaman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber ketidaksempurnaan lindung nilai (basis risk dan amortization mismatch).</p>
<h4>Poin bahasan</h4><p>Kecocokan: pokok, jadwal jatuh tempo, acuan indeks, day-count.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kredit yang dicicil pokoknya (amortizing loan), pokok swap plain vanilla yang datar akan menyebabkan over-hedging di tahun-tahun akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan keempat parameter kredit vs swap dalam satu checklist.</p>
<h4>Contoh &amp; latihan</h4><p>Jika kredit Rp100M dicicil Rp20M tiap tahun, memakai swap datar Rp100M pada tahun ke-5 membuat perusahaan memiliki swap 5 kali lebih besar dari sisa utang Rp20M! Solusi: gunakan amortizing swap. Latihan: Apa akibat bila kredit memakai acuan JIBOR 3 bulan namun swap memakai JIBOR 6 bulan? Kunci: Timbul basis risk antara dua tenor indeks.</p>
<h4>Batas Cakupan</h4><p>Pengenalan risiko mismatch dalam lindung nilai utang.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan strategi swap bagi bendahara perusahaan di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Memakai swap nosional datar untuk melindungi kredit KPR/investasi yang pokoknya terus menyusut.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan keuntungan komparatif swap: perusahaan tetap menjaga hubungan kredit dengan bank asal sambil memilih profil bunga tetap/mengambang terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkum mengapa banyak korporasi memilih swap daripada merestrukturisasi kontrak kredit.</p>
<h4>Poin bahasan</h4><p>Fleksibilitas pemisahan risiko kredit dan risiko suku bunga.</p>
<h4>Definisi &amp; notasi</h4><p>Swap memungkinkan perusahaan mengubah sifat bunga utang tanpa biaya penalti pelunasan dini pinjaman bank.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun dua poin alasan: kemudahan negosiasi terpisah dan efisiensi biaya transaksi.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan yang memegang kredit mengambang ber-spread murah dari bank lokal dapat mengubahnya ke bunga tetap 8,0% lewat swap dengan bank lain dalam hitungan menit tanpa membuka ulang akad kredit utama. Latihan: Kapan perusahaan justru memilih receiver swap (menerima tetap, membayar mengambang)? Kunci: Ketika perusahaan memiliki obligasi bunga tetap namun memperkirakan suku bunga akan turun.</p>
<h4>Batas Cakupan</h4><p>Aplikasi manajerial lindung nilai utang.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan struktur utang sintetis di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira swap membatalkan kewajiban perusahaan untuk tetap membayar bunga ke bank pemberi pinjaman.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mendokumentasikan biaya bunga sintetis final lengkap dengan keterangan spread dan risiko residual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan satu baris ringkasan posisi utang terlindung nilai untuk manajemen.</p>
<h4>Poin bahasan</h4><p>Ringkasan posisi: Pokok | Acuan asli | Spread | Swap K | Biaya tetap efektif.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan utang wajib memisahkan biaya bunga tetap sintetis dari risiko kredit pihak lawan swap.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ringkasan 1 kalimat dengan angka persentase dan nominal tahunan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'Kredit Rp100M (acuan + 150 bps) yang dilindungi fixed-rate payer swap 6,5% menghasilkan biaya tetap sintetis 8,0% (Rp8,0 miliar/tahun).' Latihan: Jika bank lawan swap mengenakan tambahan fee 10 bps, berapa biaya efektif baru? Kunci: 8,1% (Rp8,1 miliar/tahun).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 6 menuju faktor diskonto swap di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju faktor diskonto pada swap Bab 7. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Melupakan biaya spread kredit atau fee eksekusi saat melaporkan total beban bunga.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Faktor diskonto pada swap</h2></summary>
<p><strong>Catatan:</strong> Bab 7 menguraikan penurunan faktor diskonto P(0, t_i) dari kurva nol (zero curve) serta prosedur bootstrap sederhana dari par swap rate pasar.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Menghitung faktor diskonto P(0, t_i) dari suku bunga nol kontinu r_i melalui P(0, t_i) = e^{-r_i t_i}.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun kolom faktor diskonto untuk tenor 0,5 hingga 2,0 tahun.</p>
<h4>Poin bahasan</h4><p>Faktor diskonto P(0, t_i) = e^{-r_i t_i} (kontinu) atau (1 + r_i/m)^{-m t_i} (diskrit).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk suku bunga positif, P(0, t_i) selalu berada di antara 0 dan 1 serta menurun monoton terhadap t_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung r_i x t_i lalu evaluasi e^{-r_i t_i} minimal 5 desimal.</p>
<h4>Contoh &amp; latihan</h4><p>Kurva nol kontinu: t=0,5 (r=5,0%), t=1,0 (r=5,5%), t=1,5 (r=5,8%), t=2,0 (r=6,0%). Faktor diskonto: P(0,5) = e^{-0,025} = 0,97531; P(1,0) = e^{-0,055} = 0,94649; P(1,5) = e^{-0,087} = 0,91668; P(2,0) = e^{-0,120} = 0,88692. Latihan: Hitung par swap rate 2 tahun semesteran dari keempat angka P ini. Kunci: (1 - 0,88692) / (0,5 x (0,97531+0,94649+0,91668+0,88692)) = 0,11308 / 1,86270 = 6,071%.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kurva nol dan konversi ke faktor diskonto.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 menuju verifikasi sifat dan bootstrap di Subbab B. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira faktor diskonto P(0, t) bisa lebih besar dari 1 pada suku bunga positif.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Mengenali teknik bootstrap untuk mengekstrak faktor diskonto P(0, t_n) secara berurutan dari par swap rate s_1, s_2, ..., s_n yang dikutip pasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung P(0, 1,0) bila P(0, 0,5) dan s_2 diketahui.</p>
<h4>Poin bahasan</h4><p>Rumus bootstrap: P_n = (1 - s_n x Sigma_{i=1}^{n-1} delta_i P_i) / (1 + s_n x delta_n).</p>
<h4>Definisi &amp; notasi</h4><p>Karena s_n membuat harga obligasi tetap tepat pari (1), isolasi P_n langsung menghasilkan faktor diskonto baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan P_1..P_{n-1} yang sudah ditemukan bersama kuotasi s_n.</p>
<h4>Contoh &amp; latihan</h4><p>Misal delta = 0,5, s_1 = 5,0% =&gt; P_1 = 1/(1 + 0,025) = 0,97561. Bila s_2 = 5,6% (1 tahun), maka P_2 = (1 - 0,056 x 0,5 x 0,97561) / (1 + 0,056 x 0,5) = (1 - 0,027317) / 1,028 = 0,94619. Latihan: Uji kembali apakah P_1 dan P_2 memberi par rate tepat 5,6%. Kunci: (1 - 0,94619) / (0,5 x (0,97561 + 0,94619)) = 0,05381 / 0,96090 = 5,600% (identik!).</p>
<h4>Batas Cakupan</h4><p>Bootstrap dasar tanpa interpolasi spline rumit.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan peran kurva diskonto di Subbab C. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan pecahan periode delta = 0,5 pada pembilang dan penyebut rumus bootstrap.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa ketelitian 5 desimal pada faktor diskonto sangat penting bagi swap bernosional ratusan miliar rupiah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dampak pembulatan 0,001 pada faktor diskonto terhadap valuasi kontrak.</p>
<h4>Poin bahasan</h4><p>Sensitivitas pembulatan pada nosional besar N.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan 0,001 pada P(0, t) untuk N = Rp1 triliun bernilai Rp1 miliar!</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan galat pembulatan dengan nosional N.</p>
<h4>Contoh &amp; latihan</h4><p>Pada swap N = Rp500 miliar, membulatkan P(2,0) dari 0,88692 menjadi 0,89 menimbulkan selisih 0,00308 x 500M = Rp1,54 miliar pada nilai pokok yang didiskontokan! Latihan: Minimal berapa digit desimal sebaiknya dipakai dalam spreadsheet valuasi swap? Kunci: Minimal 5-6 desimal (atau biarkan presisi penuh Excel tanpa pembulatan antara).</p>
<h4>Batas Cakupan</h4><p>Disiplin presisi numerik pada buku teks keuangan.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan kurva diskonto di Subbab D. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Membulatkan faktor diskonto ke 2 desimal (misal 0,95) pada perhitungan tengah.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyusun tabel kurva diskonto ringkas: Tenor | Zero rate | P(0, t) | Forward rate | Par swap rate.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki format standar kurva suku bunga untuk semua perhitungan swap.</p>
<h4>Poin bahasan</h4><p>Lima kolom standar kurva suku bunga.</p>
<h4>Definisi &amp; notasi</h4><p>Kelima kolom saling terkunci melalui rumus eksak sehingga satu kesalahan ketik langsung terlihat.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi kolom dari kiri ke kanan dan lakukan uji par rate.</p>
<h4>Contoh &amp; latihan</h4><p>Pada data Subbab B: t=0,5 (P=0,97561, f=5,00%, par=5,00%); t=1,0 (P=0,94619, f=6,219%, par=5,60%). Latihan: Cek f_2 = 2(0,97561/0,94619 - 1). Kunci: 2 x 0,03109 = 6,219%.</p>
<h4>Batas Cakupan</h4><p>Dokumentasi kurva pasar untuk audit ulang.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan pembayaran bersih berbasis forward dari P di Subbab E. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menuliskan zero rate dan par swap rate pada satu kolom yang sama tanpa pembedaan.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan arus kas bersih yang diharapkan (expected net cash flow) dari faktor diskonto bootstrap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan f_i dari P dan langsung menghitung N(f_i - K) delta.</p>
<h4>Poin bahasan</h4><p>Integrasi bootstrap -&gt; forward rate -&gt; expected net cash flow.</p>
<h4>Definisi &amp; notasi</h4><p>Arus kas bersih periode ke-i yang diharapkan = N x (f_i - K) x delta_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil f_2 = 6,219% dari Subbab D dan bandingkan dengan K = 5,8%.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = Rp100M, delta = 0,5, K = 5,8%, f_2 = 6,219%: ekspektasi pembayaran bersih periode 2 = 100M x (0,06219 - 0,05800) x 0,5 = +Rp209,5 juta (PV = 209,5 x 0,94619 = +Rp198,2 juta). Latihan: Berapa nilai PV periode 1 (f_1 = 5,00%, P_1 = 0,97561)? Kunci: 100M x (-0,008) x 0,5 x 0,97561 = -Rp390,2 juta.</p>
<h4>Batas Cakupan</h4><p>Penyatuan faktor diskonto dan pembayaran bersih.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan penutup Bab 7 di Subbab F. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira expected net cash flow sudah merupakan nilai sekarang tanpa dikalikan P(0, t_i).</p>
</details>
<details>
<summary><h3>F. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Menegaskan bahwa kurva forward yang dipakai untuk memproyeksikan tingkat acuan harus cocok dengan basis pemajemukan kupon swap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi tingkat kontinu f_kont ke tingkat sederhana periode f_sederhana = (e^{f_kont delta} - 1) / delta.</p>
<h4>Poin bahasan</h4><p>Konversi tingkat kontinu ke simple period rate.</p>
<h4>Definisi &amp; notasi</h4><p>f_sederhana = (e^{f_kont delta} - 1) / delta.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan memasukkan tingkat kontinu langsung ke rumus kupon sederhana tanpa konversi bila selisihnya signifikan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk f_kont = 6,0% dan delta = 0,5: f_sederhana = (e^{0,03} - 1)/0,5 = 0,0304545 / 0,5 = 6,091%. Latihan: Pada N = Rp100M, berapa selisih pembayaran satu semester antara 6,000% dan 6,091%? Kunci: Rp45,5 juta.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 7 menuju swap multi-periode di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju swap beberapa periode Bab 8. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mencampur tingkat kontinu dan tingkat sederhana semesteran dalam satu perhitungan kupon.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Swap pada beberapa periode</h2></summary>
<p><strong>Catatan:</strong> Bab 8 memperluas analisis pembayaran dan valuasi ke swap berjangka menengah (3-6 periode) dalam satu tabel arus kas terpadu.</p>
<details>
<summary><h3>A. Tabel pembayaran</h3></summary>
<p><strong>Catatan:</strong> Merancang tabel multi-periode yang menampilkan arus kas tetap, proyeksi arus kas mengambang, selisih bersih, faktor diskonto, dan PV tiap periode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjumlahkan kolom PV untuk langsung memperoleh nilai wajar swap V_t.</p>
<h4>Poin bahasan</h4><p>Kolom: t | delta | f_i | K | Net | P(0,t) | PV(Net).</p>
<h4>Definisi &amp; notasi</h4><p>Total nilai swap V_t = Sigma PV(Net_i).</p>
<h4>Rumus &amp; prosedur</h4><p>Isi tiap baris secara teratur lalu jumlahkan kolom paling kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan 4 baris semesteran pada N = Rp100M dan K = 6,0%, setiap baris menghitung PV(Net_i) lalu dijumlah di baris total paling bawah. Latihan: Apa arti nilai total baris paling bawah sama dengan 0 pada t = 0? Kunci: Berarti K yang dipilih tepat sama dengan par swap rate s_0.</p>
<h4>Batas Cakupan</h4><p>Kerangka kerja spreadsheet valuasi swap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju contoh lengkap 4 periode di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan kolom Net nominal (tanpa diskonto) sebagai nilai wajar swap.</p>
</details>
<details>
<summary><h3>B. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Mengerjakan lengkap tabel swap 2 tahun (4 periode semesteran) dengan kurva menanjak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengisi seluruh sel dan menemukan nilai V_0.</p>
<h4>Poin bahasan</h4><p>N = Rp100M, K = 6,0%, delta = 0,5, 4 periode.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan f_i dan P_i dari kurva nol konsisten.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung baris 1 sampai 4 dan jumlahkan PV(Net).</p>
<h4>Contoh &amp; latihan</h4><p>Data: t=0,5 (f=5,0%, P=0,9756); t=1,0 (f=5,6%, P=0,9490); t=1,5 (f=6,2%, P=0,9205); t=2,0 (f=6,8%, P=0,8902). Net (Rp juta): P1=-500 (PV=-487,8); P2=-200 (PV=-189,8); P3=+100 (PV=+92,1); P4=+400 (PV=+356,1). Total V_0 = -229,4 juta bagi fixed payer. Latihan: Bagaimana agar V_0 menjadi tepat 0? Kunci: Turunkan K sedikit di bawah 6,0%.</p>
<h4>Batas Cakupan</h4><p>Contoh multi-periode lengkap.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan hasil dengan par rate di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan kontrak rugi hanya karena periode awal bernilai negatif tanpa menghitung periode akhir yang positif.</p>
</details>
<details>
<summary><h3>C. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Menguji hasil V_0 = -Rp229,4 juta menggunakan rumus cepat (s_0 - K) x Annuity.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung s_0 dan memverifikasi kesesuaian hingga selisih pembulatan.</p>
<h4>Poin bahasan</h4><p>Annuity = N x Sigma delta_i P_i; s_0 = (1 - P_4) / Sigma delta_i P_i.</p>
<h4>Definisi &amp; notasi</h4><p>Pada contoh Subbab B: Sigma delta_i P_i = 0,5 x (0,9756 + 0,9490 + 0,9205 + 0,8902) = 1,86765.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung s_0 dan bandingkan (s_0 - 0,06) x 186,765M.</p>
<h4>Contoh &amp; latihan</h4><p>s_0 = (1 - 0,8902) / 1,86765 = 0,1098 / 1,86765 = 5,879%. Cek: (0,05879 - 0,06000) x Rp186,765 miliar = -Rp226,0 juta (cocok dalam toleransi pembulatan 4 desimal P!). Latihan: Apa penyebab selisih kecil Rp3,4 juta di sini? Kunci: Pembulatan f_i dan P_i ke 4 desimal (presisi penuh akan tepat identik).</p>
<h4>Batas Cakupan</h4><p>Uji silang multi-periode.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan interpretasi profil arus kas di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Lupa memperbarui faktor diskonto di baris terakhir saat menghitung s_0.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan fenomena umum kurva menanjak: pada par swap, fixed payer membayar bersih di periode awal dan menerima bersih di periode akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca profil arus kas waktu-ke-waktu (cash-flow timing).</p>
<h4>Poin bahasan</h4><p>Front-loaded outflow (awal negatif) dan back-loaded inflow (akhir positif) saat kurva menanjak.</p>
<h4>Definisi &amp; notasi</h4><p>Walaupun NPV total tepat nol di t = 0, risiko kredit tetap membesar di tengah tenor karena arus kas positif menumpuk di akhir.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan tanda Net_1..Net_2 dengan Net_3..Net_4 pada kurva menanjak.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab B, fixed payer membayar Rp500 jt (P1) dan Rp200 jt (P2), lalu menerima Rp100 jt (P3) dan Rp400 jt (P4). Ini menuntut perencanaan likuiditas awal bagi perusahaan. Latihan: Bagaimana profilnya saat kurva suku bunga terbalik (inverted)? Kunci: Kebalikannya: fixed payer menerima bersih di awal lalu membayar bersih di akhir.</p>
<h4>Batas Cakupan</h4><p>Wawasan risiko likuiditas dan kredit multi-periode.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek tingkat acuan di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira swap bernilai awal nol berarti pembayaran bersih tiap periode juga mendekati nol.</p>
</details>
<details>
<summary><h3>E. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan setiap baris periode memakai tingkat acuan yang sesuai dengan jatuh tempo masing-masing (bukan tingkat spot rata-rata).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan forward rate f(t_{i-1}, t_i) dari zero rate r(0, t_i).</p>
<h4>Poin bahasan</h4><p>Zero rate r_i (rata-rata sejak t = 0) vs forward rate f_i (hanya selama periode ke-i).</p>
<h4>Definisi &amp; notasi</h4><p>Pada kurva menanjak, f_i &gt; r_i untuk setiap periode i &gt;= 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan kolom acuan memakai forward rate periode tunggal, bukan zero rate.</p>
<h4>Contoh &amp; latihan</h4><p>Pada t = 2,0, zero rate mungkin 5,8%, namun forward rate untuk semester ke-4 saja mencapai 6,8%. Memakai 5,8% akan meremehkan proyeksi arus kas mengambang akhir! Latihan: Untuk periode pertama (t = 0 ke t = 0,5), apakah f_1 sama dengan r_1? Kunci: Ya, karena interval awalnya sama-sama mulai dari t = 0.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 8 menuju pengisian tabel jadwal swap di Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju tabel jadwal swap Bab 9. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Memasukkan zero rate langsung ke kolom pembayaran mengambang tiap periode.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Tabel jadwal swap</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mempraktikkan tata letak operasional tabel jadwal swap (swap schedule) yang siap dipakai untuk rekonsiliasi akuntansi dan pembayaran kas.</p>
<details>
<summary><h3>A. Kolom periode</h3></summary>
<p><strong>Catatan:</strong> Menetapkan struktur kolom waktu wajib: Nomor Periode, Tanggal Reset, Tanggal Mulai, Tanggal Akhir, Jumlah Hari, dan Pecahan Tahun delta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun kerangka jadwal bebas ambiguitas tanggal.</p>
<h4>Poin bahasan</h4><p>Start date, end date, accrual days, day-count fraction.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap hari kalender dalam umur swap harus tercatat tepat satu kali tanpa celah atau tumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek: tanggal akhir periode i harus sama persis dengan tanggal mulai periode i + 1.</p>
<h4>Contoh &amp; latihan</h4><p>Periode 1: 1 Jan 2026 s.d. 1 Jul 2026 (181 hari). Periode 2: 1 Jul 2026 s.d. 1 Jan 2027 (184 hari). Total hari 1 tahun = 181 + 184 = 365 hari (tepat!). Latihan: Apa tanda adanya salah ketik tanggal pada tabel? Kunci: Total hari 1 tahun biasa tidak sama dengan 365 (atau 366 pada tahun kabisat).</p>
<h4>Batas Cakupan</h4><p>Kerapian administratif jadwal swap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju kolom pembayaran tetap &amp; mengambang di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Melewatkan 1 hari atau menghitung ganda tanggal 1 Juli di dua periode.</p>
</details>
<details>
<summary><h3>B. Kolom pembayaran tetap dan mengambang</h3></summary>
<p><strong>Catatan:</strong> Menambahkan kolom Nosional, Tingkat Tetap K, Bayar Tetap, Acuan r_float, dan Terima Mengambang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memisahkan input suku bunga dari hasil hitung rupiah.</p>
<h4>Poin bahasan</h4><p>Input (N, K, r_float) terpisah dari output (Bayar Tetap, Terima Mengambang).</p>
<h4>Definisi &amp; notasi</h4><p>Bayar Tetap = N x K x delta_fix; Terima Mengambang = N x r_float x delta_flt.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan format satuan konsisten (seluruh tabel dalam juta rupiah atau penuh rupiah).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk N = Rp100.000 juta, K = 6,00%, delta_fix = 0,5000: Bayar Tetap = Rp3.000,00 juta. Untuk r_float = 6,40%, delta_flt = 181/360 = 0,50278: Terima Mengambang = Rp3.217,78 juta. Latihan: Berapa angka Terima Mengambang bila delta_flt = 184/360? Kunci: 100.000 x 0,064 x (184/360) = Rp3.271,11 juta.</p>
<h4>Batas Cakupan</h4><p>Transparansi kolom perhitungan bruto.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh pengisian lengkap di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menulis nilai rupiah bruto tanpa memisahkan kolom tingkat bunga dan delta.</p>
</details>
<details>
<summary><h3>C. Contoh pengisian</h3></summary>
<p><strong>Catatan:</strong> Mengisi lengkap 2 periode swap nyata dari awal hingga kolom selisih bersih dan status realisasi/proyeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan baris historis (sudah fix) dari baris proyeksi (masih estimasi forward).</p>
<h4>Poin bahasan</h4><p>Label status: 'Realisasi' vs 'Proyeksi'.</p>
<h4>Definisi &amp; notasi</h4><p>Hanya baris berstatus Realisasi/Locked yang boleh dijadikan instruksi transfer bank.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan satu kolom Status di ujung kanan tabel jadwal.</p>
<h4>Contoh &amp; latihan</h4><p>Baris 1 (1 Jul 2026): r_float = 6,40% (Realisasi), Terima Rp3.217,78 jt, Bayar Rp3.000,00 jt, Net +Rp217,78 jt. Baris 2 (1 Jan 2027): f_2 = 6,60% (Proyeksi), Terima Rp3.373,33 jt, Bayar Rp3.000,00 jt, Net +Rp373,33 jt. Latihan: Kolom mana yang akan diperbarui saat memasuki tanggal reset 1 Jul 2026? Kunci: Baris 2 berganti dari proyeksi f_2 menjadi acuan aktual r_float dan status menjadi Locked.</p>
<h4>Batas Cakupan</h4><p>Praktik pelaporan dinamis treasuri.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan selisih bersih di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengirim instruksi pembayaran berdasarkan angka proyeksi forward.</p>
</details>
<details>
<summary><h3>D. Memeriksa selisih bersih</h3></summary>
<p><strong>Catatan:</strong> Menambahkan baris total di bawah tabel untuk memverifikasi Total Net = Total Mengambang - Total Tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan audit aritmetika horizontal dan vertikal pada jadwal.</p>
<h4>Poin bahasan</h4><p>Cek silang: Sigma(Net) = Sigma(Float) - Sigma(Fix).</p>
<h4>Definisi &amp; notasi</h4><p>Jika jumlah horizontal dan vertikal berbeda walau Rp0,01 juta, berarti ada kesalahan formula atau pembulatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan kolom Terima Mengambang, Bayar Tetap, dan Net secara terpisah lalu bandingkan.</p>
<h4>Contoh &amp; latihan</h4><p>Dari Subbab C: Total Terima = 3.217,78 + 3.373,33 = 6.591,11 jt; Total Bayar = 6.000,00 jt; selisih = +Rp591,11 jt. Jumlah kolom Net: 217,78 + 373,33 = +Rp591,11 jt (cocok sempurna!). Latihan: Bila satu baris salah tanda, apakah cek vertikal-horizontal menangkapnya? Kunci: Ya, selisihnya akan sebesar dua kali nilai baris tersebut.</p>
<h4>Batas Cakupan</h4><p>Audit integritas tabel jadwal swap.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan akhir jadwal di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Tidak menyertakan baris total rekonsiliasi pada jadwal pembayaran.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menambahkan blok informasi header jadwal: pihak lawan, nomor konfirmasi ISDA, mata uang, konvensi hari tiap kaki, dan sudut pandang posisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca menghasilkan lembar jadwal yang lengkap dan siap diarsipkan.</p>
<h4>Poin bahasan</h4><p>Header metadata konfirmasi swap.</p>
<h4>Definisi &amp; notasi</h4><p>Jadwal tanpa metadata pihak lawan dan sudut pandang posisi rentan memicu salah transfer.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan 4 baris header ringkas di atas tabel.</p>
<h4>Contoh &amp; latihan</h4><p>Header: 'Posisi: Fixed-Rate Payer (Perusahaan B) | Lawan: Bank A | Nosional: Rp100M | Kaki Tetap: 6,00% 30/360 | Kaki Mengambang: Acuan Act/360.' Latihan: Informasi mana yang paling krusial untuk mencegah transfer terbalik? Kunci: Baris 'Posisi' (sudut pandang tanda positif/negatif).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 9 menuju risiko dalam swap di Bab 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju risiko dalam swap Bab 10. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menyimpan file jadwal tanpa mencantumkan apakah angka positif berarti kas masuk atau kas keluar.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Risiko dalam swap</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mengulas dua risiko utama pada interest rate swap: risiko pergerakan suku bunga (market risk) dan risiko gagal bayar pihak lawan (counterparty credit risk).</p>
<details>
<summary><h3>A. Risiko suku bunga</h3></summary>
<p><strong>Catatan:</strong> Mengukur sensitivitas nilai wajar swap terhadap perubahan sejajar 1 bps (DV01) pada kurva suku bunga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung DV01 swap dari nilai anuitas: DV01 ≈ N x Sigma delta_i P_i x 0,0001.</p>
<h4>Poin bahasan</h4><p>DV01 (dollar value of 1 basis point) / PV01.</p>
<h4>Definisi &amp; notasi</h4><p>Perubahan nilai swap ≈ DV01 x Delta s (dalam bps). Untuk fixed payer, naik 1 bps memberi +DV01.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Annuity = N x Sigma delta_i P_i, lalu bagi 10.000.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 2 tahun N = Rp100M (Annuity = Rp186,8M). DV01 = 186,8M x 0,0001 = Rp18,68 juta per bps. Bila par swap rate turun 50 bps, fixed payer mencatat rugi mark-to-market ≈ 50 x 18,68 = -Rp934 juta. Latihan: Berapa taksiran untung jika par swap rate justru naik 40 bps? Kunci: 40 x 18,68 = +Rp747,2 juta.</p>
<h4>Batas Cakupan</h4><p>Pendekatan linear DV01 tanpa konveksitas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 menuju risiko kredit pihak lawan di Subbab B. Sumber: Hull (2022), Ch. 7 &amp; Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Menghitung DV01 sebagai N x 0,0001 tanpa mengalikan umur/anuitas swap.</p>
</details>
<details>
<summary><h3>B. Risiko kredit pihak lawan</h3></summary>
<p><strong>Catatan:</strong> Memahami mengapa eksposur kredit swap lebih kecil dari obligasi bernilai nosional sama (karena pokok tidak dipertukarkan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung current exposure CE = max(V_t, 0) dan membandingkannya terhadap nosional N.</p>
<h4>Poin bahasan</h4><p>Current Exposure (CE) = max(V_t, 0); Potential Future Exposure (PFE).</p>
<h4>Definisi &amp; notasi</h4><p>Jika V_t &lt; 0 bagi pihak A dan lawan gagal bayar, A tidak rugi atas nilai pasar negatif tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda V_t terlebih dahulu; hanya V_t &gt; 0 yang menjadi eksposur kredit.</p>
<h4>Contoh &amp; latihan</h4><p>Swap N = Rp200M saat ini bernilai V_t = +Rp3,2 miliar bagi bank. Bila lawan gagal bayar dengan recovery rate 50%, kerugian = 3,2M x 50% = Rp1,6 miliar (jauh lebih kecil dari 100M pada pinjaman Rp200M). Latihan: Berapa eksposur kredit bila V_t = -Rp1,5 miliar? Kunci: Rp0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada eksposur kredit swap mata uang tunggal.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju contoh mitigasi risiko di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menyamakan eksposur kredit swap Rp200M dengan eksposur kredit pinjaman Rp200M.</p>
</details>
<details>
<summary><h3>C. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan profil eksposur swap berbentuk punuk (humped profile) dari t = 0 hingga t = T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa puncak eksposur swap muncul di sekitar sepertiga hingga separuh tenor.</p>
<h4>Poin bahasan</h4><p>Efek difusi (suku bunga bergerak makin jauh) vs efek amortisasi (sisa pembayaran makin sedikit).</p>
<h4>Definisi &amp; notasi</h4><p>Di awal, V_0 = 0 sehingga eksposur kecil; di akhir, sisa kupon tinggal 1 sehingga eksposur mengecil lagi; puncaknya berada di tengah tenor.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sisa pembayaran di t = 0,2T, t = 0,5T, dan t = 0,9T.</p>
<h4>Contoh &amp; latihan</h4><p>Pada swap 5 tahun, pada bulan ke-3 volatilitas bunga baru sedikit sehingga potensi V_t kecil. Di tahun ke-2,5 masih ada 5 semester sisa dan bunga sudah banyak bergerak (puncak PFE). Di bulan ke-59 hanya tersisa 1 kupon sehingga eksposur meluruh menuju nol. Latihan: Apakah hal yang sama berlaku untuk cross-currency swap? Kunci: Tidak, karena ada pertukaran pokok di akhir sehingga eksposur terus naik sampai T.</p>
<h4>Batas Cakupan</h4><p>Perbedaan profil eksposur IRS vs CCS.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan mitigasi risiko di Subbab D. Sumber: Hull (2022), Ch. 24.</p>
<h4>Kesalahan umum</h4><p>Mengira eksposur kredit IRS memuncak tepat pada hari terakhir jatuh tempo.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum instrumen mitigasi utama risiko kredit swap: central clearing (CCP), agunan harian (CSA/VM), dan perjanjian netting ISDA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi mitigasi yang sesuai untuk swap korporat vs antarbank.</p>
<h4>Poin bahasan</h4><p>CCP clearing, Initial Margin (IM), Variation Margin (VM), netting.</p>
<h4>Definisi &amp; notasi</h4><p>Mayoritas swap antarbank standar saat ini wajib dikliring lewat CCP untuk memangkas risiko gagal bayar sistemik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungkan jenis pihak lawan (bank vs perusahaan non-keuangan) dengan mekanisme agunan yang lazim.</p>
<h4>Contoh &amp; latihan</h4><p>Swap antarbank dikliring melalui CCP (misal LCH) dengan margin awal dan margin variasi harian. Swap bank-korporat sering menggunakan batas kredit bilateral atau CSA dengan ambang batas (threshold). Latihan: Apa manfaat close-out netting ISDA bila dua bank punya 10 swap saling berlawanan? Kunci: Eksposur hanya dihitung dari jumlah bersih semua swap, bukan penjumlahan yang positif saja.</p>
<h4>Batas Cakupan</h4><p>Praktik pasar swap pasca-reformasi keuangan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung pembayaran bersih dan risiko di Subbab E. Sumber: Hull (2022), Ch. 2 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira ISDA netting meniadakan seluruh risiko suku bunga pasar.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan arus kas bersih maksimum pada skenario stres kenaikan bunga +300 bps.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung lonjakan arus kas keluar bagi floating-rate payer dalam stress test.</p>
<h4>Poin bahasan</h4><p>Stress test +300 bps pada satu periode pembayaran.</p>
<h4>Definisi &amp; notasi</h4><p>Delta Net = N x 0,03 x delta.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan nosional N dengan 0,03 dan pecahan tahun delta.</p>
<h4>Contoh &amp; latihan</h4><p>Floating payer swap semesteran N = Rp150M menghadapi kenaikan acuan +300 bps di atas K. Tambahan beban kas bersih satu semester = 150M x 0,03 x 0,5 = Rp2,25 miliar (setahun Rp4,5 miliar). Latihan: Berapa tambahan beban bila tenor kuartalan (delta = 0,25)? Kunci: 150M x 0,03 x 0,25 = Rp1,125 miliar per kuartal.</p>
<h4>Batas Cakupan</h4><p>Uji ketahanan likuiditas (stress testing).</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan penutup Bab 10 di Subbab F. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan faktor delta saat melaporkan beban per periode kupon.</p>
</details>
<details>
<summary><h3>F. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Meninjau risiko penghentian/transisi tingkat acuan (benchmark transition risk) seperti perubahan LIBOR ke SOFR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami perlunya klausul fallback dan spread adjustment dalam kontrak swap panjang.</p>
<h4>Poin bahasan</h4><p>Fallback language &amp; credit spread adjustment (ISDA).</p>
<h4>Definisi &amp; notasi</h4><p>SOFR bersifat risk-free sedangkan LIBOR mengandung risiko kredit bank; konversi memerlukan spread adjustment agar nilai swap tidak melompat.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek klausul fallback pada kontrak swap berjangka &gt; 3 tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Ketika kontrak berbasis LIBOR dialihkan ke SOFR, penambahan spread adjustment (misal +26 bps pada tenor 3 bulan) menjaga kesetaraan ekonomi kedua pihak. Latihan: Apa akibat bila kontrak lama langsung mengganti LIBOR ke SOFR tanpa spread adjustment? Kunci: Transfer nilai tidak adil dari penerima mengambang ke pembayar mengambang.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 10 menuju katalog kesalahan umum swap di Bab 11.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju kesalahan umum swap Bab 11. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menganggap SOFR dan LIBOR dapat ditukar 1:1 tanpa penyesuaian spread.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum swap</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membedah kesalahan teknis paling sering dalam perhitungan swap: salah dasar hari, lupa pembayaran bersih, dan salah tingkat acuan.</p>
<details>
<summary><h3>A. Salah dasar hari</h3></summary>
<p><strong>Catatan:</strong> Mendeteksi kesalahan akibat menyamakan delta_fix (30/360) dengan delta_flt (Act/360) pada interval bulan tak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung selisih rupiah yang timbul dari kesalahan day-count pada nosional besar.</p>
<h4>Poin bahasan</h4><p>Interval 184 hari: 184/360 = 0,5111 vs 180/360 = 0,5000.</p>
<h4>Definisi &amp; notasi</h4><p>Galat sebesar 4/360 ≈ 0,0111 pada nosional Rp100M dan bunga 6% mencapai Rp66,7 juta dalam satu semester!</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa pembagi masing-masing kaki (360 vs 365 vs 30/360) secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Swap N = Rp100M, K = 6% (30/360), r = 6% (Act/360), 184 hari. Salah: mengira pembayaran bersih 0. Benar: 100M x 0,06 x (184/360 - 180/360) = Rp66,7 juta. Latihan: Bagaimana untuk interval 181 hari? Kunci: 100M x 0,06 x (181/360 - 180/360) = Rp16,67 juta.</p>
<h4>Batas Cakupan</h4><p>Audit konvensi day-count swap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju kesalahan lupa pembayaran bersih di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan perbedaan jumlah hari aktual tiap semester.</p>
</details>
<details>
<summary><h3>B. Lupa pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Mencegah kesalahan pencatatan arus kas bruto atau memandang nilai pokok nosional sebagai arus kas yang harus disiapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi proyeksi kebutuhan kas harian treasury.</p>
<h4>Poin bahasan</h4><p>Net settlement vs gross settlement; pokok nosional tidak ditransfer.</p>
<h4>Definisi &amp; notasi</h4><p>Dana kas yang berpindah di tanggal bayar hanya N x |r_float - K| x delta.</p>
<h4>Rumus &amp; prosedur</h4><p>Ganti dua baris transfer penuh menjadi satu baris transfer selisih bersih.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang staf baru menganggarkan Rp100M pokok + Rp3,4M bunga = Rp103,4M pada tanggal reset swap. Padahal yang benar hanyalah selisih bersih (misal Rp400 juta). Latihan: Berapa persen kesalahan penganggaran jika hanya Rp400 juta yang benar-benar keluar? Kunci: Over-estimasi lebih dari 250 kali lipat!</p>
<h4>Batas Cakupan</h4><p>Kendali likuiditas pembayaran swap.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesalahan tingkat acuan di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Memasukkan pokok nosional ke proyeksi arus kas keluar jatuh tempo.</p>
</details>
<details>
<summary><h3>C. Salah tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Membedakan reset acuan in-advance (ditentukan awal periode), zero rate, dan forward rate saat menilai swap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoreksi pemakaian zero rate atau suku bunga K sebagai pengganti forward rate f_i.</p>
<h4>Poin bahasan</h4><p>r_reset (periode 1) vs f_i (periode 2..n) vs zero rate r_i.</p>
<h4>Definisi &amp; notasi</h4><p>Pada periode ke-i (i &gt;= 2), arus kas mengambang yang diharapkan harus memakai forward rate f_i, bukan zero rate r_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: apakah kolom proyeksi periode ke-4 lebih tinggi dari zero rate 2-tahun pada kurva menanjak?</p>
<h4>Contoh &amp; latihan</h4><p>Pada kurva menanjak (zero 1 thn = 5,5%, zero 2 thn = 6,0%), memakai 6,0% untuk semester ke-4 akan meremehkan proyeksi mengambang karena f_4 yang benar sekitar 6,5%+. Latihan: Tingkat mana yang dipakai untuk mendiskontokan seluruh arus kas tersebut ke hari ini? Kunci: Zero rate r_i (melalui P(0, t_i)), bukan forward rate.</p>
<h4>Batas Cakupan</h4><p>Pencegahan kekeliruan pemakaian kurva suku bunga.</p>
<h4>Keterkaitan</h4><p>Menyiapkan langkah perbaikan terstruktur di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan arus kas periode ke-4 memakai forward rate f_4 saja alih-alih P(0, t_4).</p>
</details>
<details>
<summary><h3>D. Cara memperbaiki</h3></summary>
<p><strong>Catatan:</strong> Menerapkan checklist 4 langkah untuk mengaudit tabel swap: cek pihak (payer/receiver), cek day-count, cek f_i vs P_i, cek DV01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menemukan sumber perbedaan nilai swap dalam waktu singkat.</p>
<h4>Poin bahasan</h4><p>Audit tanda -&gt; audit day-count -&gt; audit kurva -&gt; audit besaran.</p>
<h4>Definisi &amp; notasi</h4><p>Uji cepat: jika par swap rate s_t &gt; K maka V_t(fixed payer) wajib &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan tanda V_t terhadap tanda (s_t - K); jika berlawanan, tanda rumus terbalik.</p>
<h4>Contoh &amp; latihan</h4><p>Analis memperoleh V_t = -Rp500 jt untuk fixed payer saat K = 5% dan par rate pasar s_t = 6%. Cek tanda langsung mengungkap error: karena s_t &gt; K, nilai fixed payer wajib positif (+Rp500 jt). Latihan: Sebutkan pemeriksaan kedua setelah tanda. Kunci: Periksa konvensi delta_fix dan delta_flt.</p>
<h4>Batas Cakupan</h4><p>Daftar periksa kendali mutu valuasi swap.</p>
<h4>Keterkaitan</h4><p>Menutup dengan cek tingkat acuan di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Melompati uji kewajaran tanda terhadap (s_t - K).</p>
</details>
<details>
<summary><h3>E. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan tidak mencampur mata uang acuan (misal memakai acuan SOFR USD untuk swap berdenominasi IDR).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kesesuaian mata uang tingkat acuan dengan mata uang pokok nosional.</p>
<h4>Poin bahasan</h4><p>Currency consistency: IRS IDR pakai acuan IDR; IRS USD pakai acuan USD.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih suku bunga antar mata uang dapat mencapai 200-500 bps dan merusak valuasi total bila tertukar.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan tiga item: mata uang nosional, mata uang acuan mengambang, mata uang kurva diskonto.</p>
<h4>Contoh &amp; latihan</h4><p>Swap IDR tidak boleh menggunakan kurva diskonto SOFR USD secara langsung; ia wajib memakai kurva diskonto IDR (atau cross-currency basis adjustment). Latihan: Mengapa memakai SOFR 4,5% untuk mendiskontokan arus kas IDR akan menggelembungkan nilai swap? Kunci: Karena tingkat diskonto IDR lebih tinggi (misal 6,5%), sehingga faktor P_IDR lebih kecil.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 11 menuju latihan pembayaran bersih di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju latihan pembayaran bersih Bab 12. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menerapkan kurva diskonto USD pada kontrak swap rupiah.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Latihan pembayaran bersih</h2></summary>
<p><strong>Catatan:</strong> Bab 12 melatih keterampilan hitung pembayaran bersih swap dari satu periode sederhana, dua periode beruntun, hingga kasus campuran day-count.</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Menghitung nominal dan arah pembayaran bersih pada satu periode semesteran atau kuartalan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan minimal 2 soal pembayaran bersih dengan tepat arah.</p>
<h4>Poin bahasan</h4><p>Net_fixed_payer = N x (r_float - K) x delta.</p>
<h4>Definisi &amp; notasi</h4><p>Hasil positif berarti fixed payer menerima; hasil negatif berarti fixed payer membayar.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih (r_float - K), kalikan N dan delta, lalu tulis arah transfer.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: N = Rp100M, K = 6,2%, r = 6,7%, semesteran (0,5) =&gt; +Rp250 jt (floating payer bayar ke fixed payer). Soal 2: N = Rp80M, K = 7,0%, r = 6,5%, kuartalan (0,25) =&gt; -Rp100 jt (fixed payer bayar ke floating payer). Latihan: Hitung untuk N = Rp50M, K = 5,8%, r = 5,8%, delta = 0,5. Kunci: Rp0.</p>
<h4>Batas Cakupan</h4><p>Latihan dasar mekanisme settlement.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju soal dua periode beruntun di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Melupakan kalimat arah 'siapa membayar siapa'.</p>
</details>
<details>
<summary><h3>B. Soal dua periode</h3></summary>
<p><strong>Catatan:</strong> Menghitung dua pembayaran bersih berurutan ketika suku bunga acuan berubah arah di tengah tahun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjumlahkan arus kas kumulatif dua semester dari sudut pandang satu pihak.</p>
<h4>Poin bahasan</h4><p>Kumulatif nominal (belum didiskontokan) = Net_1 + Net_2.</p>
<h4>Definisi &amp; notasi</h4><p>Tanda harus konsisten sepanjang baris (selalu dari sudut pandang yang sama).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun baris Semester 1 dan Semester 2 lalu jumlahkan.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 1 tahun N = Rp100M, K = 6,0%, delta = 0,5. S1: r_1 = 5,6% =&gt; Net_1 = -Rp200 jt. S2: r_2 = 6,8% =&gt; Net_2 = +Rp400 jt. Total kumulatif nominal bagi fixed payer = -200 + 400 = +Rp200 jt. Latihan: Berapa kumulatif nominal bagi bank (floating payer)? Kunci: -Rp200 jt.</p>
<h4>Batas Cakupan</h4><p>Pelacakan konsistensi tanda lintas periode.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran day-count di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menghitung Net_1 dari sudut fixed payer lalu Net_2 dari sudut floating payer.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan perbedaan day-count (30/360 vs Act/360) dengan spread tambahan pada kaki mengambang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus umum N x ((r_float + s) x delta_flt - K x delta_fix).</p>
<h4>Poin bahasan</h4><p>Spread s (bps -&gt; desimal) dan dua delta berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Pastikan spread s dikonversi ke desimal (misal 25 bps = 0,0025).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kaki mengambang penuh lalu kurangkan kaki tetap penuh.</p>
<h4>Contoh &amp; latihan</h4><p>N = Rp100M, interval 182 hari. Tetap: K = 6,5% (30/360 =&gt; delta = 0,5) =&gt; Rp3.250 jt. Mengambang: r = 6,0% + 25 bps = 6,25% (Act/360 =&gt; 182/360 = 0,50556) =&gt; Rp3.159,72 jt. Net fixed payer = 3.159,72 - 3.250 = -Rp90,28 jt (membayar). Latihan: Bila spread naik menjadi 50 bps, berapa Net barunya? Kunci: 100M x 0,065 x 0,50556 - 3.250 jt = 3.286,11 - 3.250 = +Rp36,11 jt.</p>
<h4>Batas Cakupan</h4><p>Kondisi riil konfirmasi swap bank.</p>
<h4>Keterkaitan</h4><p>Menyiapkan kunci pembahasan terstruktur di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menambahkan spread 25 bps sebagai 0,25 (25%) alih-alih 0,0025.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi hasil soal campuran melalui cek bps mental dan pemisahan komponen bunga vs hari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek cepat setiap komponen jawaban mandiri.</p>
<h4>Poin bahasan</h4><p>Uji pemisahan komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu pisahkan (r_float - K) x delta dan efek selisih hari r_float x (delta_flt - delta_fix).</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan angka antara kedua kaki sebelum melihat angka Net akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Pada soal C (s = 50 bps =&gt; r_flt total = 6,5% = K): seluruh pembayaran bersih +Rp36,11 jt murni berasal dari selisih hari 2/360 x 0,065 x 100M = +Rp36,11 jt (cocok sempurna!). Latihan: Apa arti cek ini bagi analis? Kunci: Membuktikan bahwa perhitungan sudah bebas error pembulatan maupun salah tanda.</p>
<h4>Batas Cakupan</h4><p>Koreksi mandiri terstruktur.</p>
<h4>Keterkaitan</h4><p>Mengarah ke pencatatan hasil di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek angka akhir tanpa membandingkan masing-masing kaki.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan tiga kebiasaan hitung pembayaran bersih yang mencegah kesalahan transfer nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki catatan operasional singkat sebelum masuk ke latihan nilai swap Bab 13.</p>
<h4>Poin bahasan</h4><p>Kebiasaan: cek tanda, cek day-count, cek bps.</p>
<h4>Definisi &amp; notasi</h4><p>Ketiga cek ini hanya memakan waktu 15 detik namun mencegah galat ratusan juta rupiah.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat tiga aturan dalam format daftar periksa 1 baris.</p>
<h4>Contoh &amp; latihan</h4><p>Checklist: '(1) Tetapkan sudut pandang payer/receiver; (2) Hitung delta_fix dan delta_flt terpisah; (3) Verifikasi selisih dengan nilai 1 bps.' Latihan: Berapa nilai 1 bps untuk N = Rp200M dan delta = 0,25? Kunci: 200M x 0,0001 x 0,25 = Rp5 juta.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 12 menuju latihan nilai swap di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju latihan nilai swap Bab 13. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Langsung berpindah bab tanpa mencatat konvensi tanda yang sering tertukar.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Latihan nilai swap</h2></summary>
<p><strong>Catatan:</strong> Bab 13 melatih perhitungan nilai wajar swap V_t menggunakan metode arus kas forward maupun metode selisih dua obligasi (B_float - B_fix).</p>
<details>
<summary><h3>A. Soal sederhana</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai swap sisa 1 periode pembayaran dari kupon tetap, tingkat reset yang sudah terkunci, dan satu faktor diskonto P_1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan valuasi swap 1 periode sisa dengan cepat.</p>
<h4>Poin bahasan</h4><p>V_t(fixed payer) = N x (r_reset - K) x delta x P_1.</p>
<h4>Definisi &amp; notasi</h4><p>Dengan hanya 1 periode tersisa, risiko suku bunga hampir habis karena r_reset sudah terkunci.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan selisih (r_reset - K), N, delta, dan faktor diskonto P_1.</p>
<h4>Contoh &amp; latihan</h4><p>Swap N = Rp100M, sisa 1 semester (delta = 0,5), K = 6,0%, r_reset = 6,6%, P_1 = 0,970. V_t(fixed payer) = 100M x 0,006 x 0,5 x 0,970 = +Rp291 juta. Latihan: Berapa V_t bagi floating payer? Kunci: -Rp291 juta.</p>
<h4>Batas Cakupan</h4><p>Kasus paling dasar valuasi swap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 menuju perbandingan dua swap di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Lupa mengalikan faktor diskonto P_1 (menulis Rp300 juta alih-alih Rp291 juta).</p>
</details>
<details>
<summary><h3>B. Soal pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan nilai dua swap identik yang hanya berbeda tingkat tetap kontraknya (K_1 vs K_2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung selisih nilai V_1 - V_2 = (K_2 - K_1) x Annuity.</p>
<h4>Poin bahasan</h4><p>Annuity = N x Sigma delta_i P_i.</p>
<h4>Definisi &amp; notasi</h4><p>Fixed payer pada swap dengan K lebih rendah selalu lebih berharga sebesar (K_2 - K_1) x Annuity.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangkan K_2 - K_1 lalu kalikan Annuity.</p>
<h4>Contoh &amp; latihan</h4><p>Dua swap N = Rp100M dengan Annuity = Rp186M: Swap A (K_1 = 5,8%) dan Swap B (K_2 = 6,3%). Selisih nilai fixed payer = (0,063 - 0,058) x 186M = Rp930 juta lebih tinggi untuk Swap A. Latihan: Apakah selisih ini bergantung pada tingkat bunga acuan? Kunci: Tidak secara langsung, hanya lewat faktor diskonto P_i di dalam Annuity.</p>
<h4>Batas Cakupan</h4><p>Analisis harga relatif antar-swap.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju soal campuran metode obligasi di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan Swap B lebih mahal bagi fixed payer karena tingkat K-nya lebih besar.</p>
</details>
<details>
<summary><h3>C. Soal campuran</h3></summary>
<p><strong>Catatan:</strong> Menghitung nilai swap sisa 2 periode memakai metode B_float - B_fix lengkap dengan kupon berjalan k_1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengeksekusi kedua komponen obligasi secara terpisah lalu mengurangkannya.</p>
<h4>Poin bahasan</h4><p>B_float = (N + k_1) P_1; B_fix = C P_1 + (N + C) P_2.</p>
<h4>Definisi &amp; notasi</h4><p>V_t(fixed payer) = B_float - B_fix.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung B_float dan B_fix masing-masing lalu kurangkan.</p>
<h4>Contoh &amp; latihan</h4><p>N = Rp50M, K = 6,0% semesteran (C = Rp1,5M), k_1 = Rp1,6M (reset 6,4%), P_1 = 0,972, P_2 = 0,940. B_float = 51,6 x 0,972 = Rp50,1552M. B_fix = 1,5(0,972) + 51,5(0,940) = 1,4580 + 48,4100 = Rp49,8680M. V_t = 50,1552 - 49,8680 = +Rp287,2 juta. Latihan: Berapa V_t bila K = 7,0% (C = Rp1,75M)? Kunci: B_fix = 1,75(0,972) + 51,75(0,940) = 50,3460M =&gt; V_t = -Rp190,8 juta.</p>
<h4>Batas Cakupan</h4><p>Penguasaan metode selisih dua obligasi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan cek silang di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan kupon berjalan k_1 ke N pada B_float.</p>
</details>
<details>
<summary><h3>D. Pembahasan</h3></summary>
<p><strong>Catatan:</strong> Melakukan cek silang soal C dengan metode forward rate tersirat f_2 = 2(P_1/P_2 - 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan kesamaan hasil kedua metode valuasi.</p>
<h4>Poin bahasan</h4><p>Uji silang B_float - B_fix vs Sigma PV(Net).</p>
<h4>Definisi &amp; notasi</h4><p>Kedua metode wajib menghasilkan angka +Rp287,2 juta yang identik.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f_2 dan jumlahkan PV periode 1 dan 2.</p>
<h4>Contoh &amp; latihan</h4><p>f_2 = 2(0,972/0,940 - 1) = 6,8085%. PV_1 = (1,6 - 1,5) x 0,972 = +Rp97,2 jt. PV_2 = 50(0,068085 - 0,060)(0,5)(0,940) = +Rp190,0 jt. Total = 97,2 + 190,0 = +Rp287,2 juta (identik!). Latihan: Apa tanda bahwa B_fix dihitung salah pada salah satu baris? Kunci: Selisih kedua metode tidak sama dengan nol.</p>
<h4>Batas Cakupan</h4><p>Audit numerik dua arah.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung pembayaran bersih dan par rate di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Membulatkan f_2 terlalu kasar (misal 6,8%) sehingga cek silang selisih beberapa juta.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian pembayaran terminasi atau tingkat tetap baru K_baru saat merestrukturisasi swap lama menjadi swap baru bernilai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung blend-and-extend atau penyesuaian kupon K_baru = K_lama + V_t / Annuity.</p>
<h4>Poin bahasan</h4><p>Restrukturisasi par swap baru: K_baru = K_lama + V_t / Annuity.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai positif V_t pada swap lama dapat dikonversi menjadi pengurangan/penambahan tingkat tetap swap baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Bagi nilai V_t dengan Annuity sisa periode.</p>
<h4>Contoh &amp; latihan</h4><p>Dari soal C (V_t = +Rp287,2 jt, Annuity = 50M x 0,5 x (0,972 + 0,940) = Rp47,8M), bila perusahaan mereset swap ke par rate baru, tingkat tetap baru = 6,0% + (0,2872/47,8) = 6,0% + 0,601% = 6,601%. Latihan: Cek apakah s_t = (1 - 0,940) / 0,956 juga tepat 6,60%? Kunci: 0,060 / 0,956 = 6,276%? Tunggu: kupon periode 1 sudah fix di 6,4% (bukan f_1 dari P_1 = 5,76%), itulah sebabnya K_baru berbeda sedikit!</p>
<h4>Batas Cakupan</h4><p>Aplikasi praktis restrukturisasi swap.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan penutup Bab 13 di Subbab F. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menyamakan K_baru dengan par rate spot saat kupon periode 1 sudah fix berbeda.</p>
</details>
<details>
<summary><h3>F. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kembali bahwa seluruh faktor diskonto P_1, P_2 berasal dari tanggal valuasi t yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan bebas bias waktu pada perhitungan nilai sekarang.</p>
<h4>Poin bahasan</h4><p>P(t, t_i) harus dihitung dari t, bukan dari t_0 awal.</p>
<h4>Definisi &amp; notasi</h4><p>Sisa waktu (t_i - t) selalu berkurang seiring berjalannya waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa: bila sudah lewat 3 bulan dari swap 2 tahun, tenor tersisa adalah 0,25, 0,75, 1,25, dan 1,75 tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Jika t = 0,25 tahun setelah mulai, jangan memakai P(0, 0,5) melainkan P(0,25, 0,5) untuk pembayaran terdekat yang tersisa 0,25 tahun lagi. Latihan: Apa dampak bila tetap memakai tenor awal? Kunci: Nilai swap menjadi terlalu kecil karena terlalu berat didiskontokan.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 13 menuju soal cerita perusahaan berutang di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju soal cerita perusahaan berutang Bab 14. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mendiskontokan dengan sisa waktu yang tidak diperbarui.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita perusahaan berutang</h2></summary>
<p><strong>Catatan:</strong> Bab 14 menerjemahkan kasus perusahaan manufaktur berutang mengambang ke keputusan swap suku bunga terukur.</p>
<details>
<summary><h3>A. Membaca struktur utang</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak pokok utang, sisa tenor, frekuensi bayar bunga, tingkat acuan, dan spread kredit perusahaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan biaya yang dapat dilindungi swap (acuan r_float) dari yang tetap ditanggung (spread kredit).</p>
<h4>Poin bahasan</h4><p>Utang Rp250M, 3 tahun semesteran, JIBOR 6B + 175 bps.</p>
<h4>Definisi &amp; notasi</h4><p>Spread kredit 175 bps mencerminkan risiko perusahaan sendiri dan tidak dihapus oleh IRS plain vanilla.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kelima parameter struktur utang sebelum meminta kuotasi swap dari bank.</p>
<h4>Contoh &amp; latihan</h4><p>PT Nusantara memegang kredit Rp250 miliar tenor 3 tahun, bunga semesteran JIBOR 6B + 175 bps. Bank menawarkan fixed-rate payer swap 3 tahun dengan K = 6,60% (menerima JIBOR 6B). Latihan: Berapa total bunga tetap efektif yang dikunci PT Nusantara? Kunci: 6,60% + 1,75% = 8,35%/tahun.</p>
<h4>Batas Cakupan</h4><p>Aplikasi nyata manajemen utang korporat.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 menuju perhitungan anggaran bunga di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira swap 6,60% akan menggantikan seluruh biaya bunga termasuk spread 175 bps.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung beban bunga tahunan pasti (dengan swap) dibanding proyeksi tiga skenario suku bunga (tanpa swap).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung arus kas tiap semester pada skenario turun, dasar, dan stres.</p>
<h4>Poin bahasan</h4><p>Perbandingan 3 skenario JIBOR: 5,0%, 6,6%, dan 8,5%.</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa swap, tiap kenaikan 100 bps pada Rp250M menambah beban Rp2,5 miliar/tahun (Rp1,25 miliar/semester).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung beban tahunan untuk masing-masing skenario tanpa dan dengan swap.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan swap: tetap 8,35% x 250M = Rp20,875 miliar/tahun (Rp10,4375M/semester). Tanpa swap: JIBOR 5,0% =&gt; 6,75% (Rp16,875M/thn); JIBOR 6,6% =&gt; 8,35% (Rp20,875M/thn); JIBOR 8,5% =&gt; 10,25% (Rp25,625M/thn). Latihan: Pada JIBOR 8,5%, berapa penghematan kas dari swap? Kunci: 25,625 - 20,875 = Rp4,75 miliar/tahun.</p>
<h4>Batas Cakupan</h4><p>Analisis anggaran bunga dan risiko kenaikan suku bunga.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan keputusan di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan biaya bunga tahunan dibanding semesteran.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menilai apakah penguncian 100% atau 60% paling sejalan dengan rasio cakupan bunga (interest coverage ratio) perusahaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaitkan hasil simulasi swap dengan ambang batas kovenan kredit bank.</p>
<h4>Poin bahasan</h4><p>Interest coverage ratio (ICR) = EBIT / Beban Bunga.</p>
<h4>Definisi &amp; notasi</h4><p>Jika EBIT tahunan perusahaan Rp35 miliar dan kovenan mensyaratkan ICR &gt;= 1,5x, beban bunga maksimal adalah Rp23,33 miliar.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan beban bunga skenario stres Rp25,625M terhadap batas kovenan Rp23,33M.</p>
<h4>Contoh &amp; latihan</h4><p>Tanpa swap, kenaikan JIBOR ke 8,5% mendorong beban ke Rp25,625M (ICR turun ke 1,37x -&gt; MELANGGAR kovenan!). Dengan swap penuh, beban terkunci Rp20,875M (ICR aman 1,68x). Latihan: Pada EBIT Rp35M, berapa tingkat JIBOR maksimum sebelum tanpa swap melanggar kovenan? Kunci: 23,33/250 - 0,0175 = 7,58%.</p>
<h4>Batas Cakupan</h4><p>Menghubungkan keputusan swap dengan kepatuhan kovenan utang.</p>
<h4>Keterkaitan</h4><p>Menuju pemeriksaan syarat kontrak di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menyarankan hedge hanya berdasarkan tebakan arah bunga tanpa mengecek batas kovenan.</p>
</details>
<details>
<summary><h3>D. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memeriksa apakah kredit Rp250M dapat dilunasi dipercepat tanpa penalti, dan risiko over-hedging bila sebagian utang dilunasi lebih dulu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa pelunasan dini utang tidak otomatis menghentikan kontrak swap.</p>
<h4>Poin bahasan</h4><p>Risiko mismatch akibat prepayment.</p>
<h4>Definisi &amp; notasi</h4><p>Jika kredit dilunasi di tahun ke-2 sementara swap masih jalan, perusahaan menanggung posisi swap terbuka (naked swap) yang spekulatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah ada rencana pelunasan dini dari dana kas operasi atau ekuitas?</p>
<h4>Contoh &amp; latihan</h4><p>Bila PT Nusantara melunasi Rp100M utang di akhir tahun ke-1 saat suku bunga turun, swap Rp250M harus dikurangi (partial unwind) sebesar Rp100M dan perusahaan mungkin harus membayar biaya terminasi V_t. Latihan: Cara apa untuk menjaga fleksibilitas bila ada peluang pelunasan? Kunci: Lindungi hanya pokok inti yang pasti bertahan 3 tahun (misal 70%).</p>
<h4>Batas Cakupan</h4><p>Manajemen risiko kontrak utang vs derivatif.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan penutup Bab 14 di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira pelunasan kredit otomatis menutup kontrak swap.</p>
</details>
<details>
<summary><h3>E. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan definisi JIBOR 6B, hari reset, dan day-count pada konfirmasi swap sama persis dengan perjanjian kredit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun tabel pencocokan 4 baris antara kontrak kredit dan kontrak swap.</p>
<h4>Poin bahasan</h4><p>Pencocokan tenor indeks, tanggal reset, day-count, dan pembulatan.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap perbedaan kecil menciptakan basis risk yang sedikit menggeser angka 8,35%.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan halaman jadwal bunga kredit dengan draf konfirmasi ISDA swap.</p>
<h4>Contoh &amp; latihan</h4><p>Jika kredit mereset bunga setiap 1 Maret &amp; 1 September (Act/360) sementara swap mereset 15 Maret &amp; 15 September (Act/365), kedua kaki tidak lagi saling meniadakan secara sempurna. Latihan: Mana yang paling mudah disesuaikan sebelum teken kontrak? Kunci: Draf konfirmasi swap (dirancang mengikuti jadwal kredit).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 14 menuju penaksiran manfaat swap di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju penaksiran manfaat swap Bab 15. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menandatangani swap sebelum mencocokkan tanggal reset dengan perjanjian kredit.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Menaksir manfaat swap</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membahas perbandingan keunggulan komparatif (comparative advantage argument) serta cara menaksir penghematan biaya bunga bersih dari swap.</p>
<details>
<summary><h3>A. Contoh pembanding</h3></summary>
<p><strong>Catatan:</strong> Membandingkan total selisih kuotasi tetap dan mengambang antara dua perusahaan berperingkat kredit berbeda (misal AA vs BBB).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung potensi penghematan total: Total Gain = |(Fixed_A - Fixed_B) - (Float_A - Float_B)|.</p>
<h4>Poin bahasan</h4><p>Spread kualitas kredit di pasar tetap (QSD tetap) vs di pasar mengambang (QSD mengambang).</p>
<h4>Definisi &amp; notasi</h4><p>Peluang keunggulan komparatif ada ketika |spread tetap - spread mengambang| &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih kedua pasar lalu kurangkan untuk memperoleh total penghematan sebelum dibagi.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan AA ditawari Tetap 6,0% atau Acuan + 0,2%. Perusahaan BBB ditawari Tetap 7,8% atau Acuan + 1,0%. Selisih tetap = 1,8%, selisih mengambang = 0,8%. Total penghematan gabungan = 1,8% - 0,8% = 1,0% (100 bps) per tahun! Latihan: Jika ada fee perantara bank 10 bps, berapa penghematan bersih yang bisa dibagi dua perusahaan? Kunci: 90 bps (masing-masing 45 bps).</p>
<h4>Batas Cakupan</h4><p>Argumen klasik keunggulan komparatif Hull.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 menuju pemeriksaan kewajaran asumsi argumen di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan 1,8% + 0,8% alih-alih mengurangkannya.</p>
</details>
<details>
<summary><h3>B. Memeriksa kewajaran</h3></summary>
<p><strong>Catatan:</strong> Mengkritisi batas nyata argumen keunggulan komparatif: mengapa spread tetap AA-BBB biasanya lebih lebar dari spread mengambang?</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan faktor risiko kredit dan opsi reset ulang spread pada pinjaman mengambang.</p>
<h4>Poin bahasan</h4><p>Reset spread jangka pendek vs penguncian spread jangka panjang.</p>
<h4>Definisi &amp; notasi</h4><p>Pinjaman mengambang biasanya memungkinkan pemberi pinjaman meninjau ulang spread kredit bila kondisi BBB memburuk, sedangkan bunga tetap mengunci spread sampai T.</p>
<h4>Rumus &amp; prosedur</h4><p>Pertimbangkan apakah penghematan 45 bps benar-benar 'gratis' atau sebagian merupakan kompensasi risiko rollover.</p>
<h4>Contoh &amp; latihan</h4><p>Perusahaan BBB meminjam jangka pendek mengambang lalu masuk swap jangka panjang untuk menghemat 45 bps. Namun jika peringkatnya turun menjadi BB di tahun ke-2, spread kredit barunya bisa melompat dari 1,0% ke 2,5%, menghapus seluruh penghematan swap! Latihan: Apa syarat agar penghematan 45 bps tersebut pasti? Kunci: Spread kredit pinjaman mengambang harus dikunci tetap selama seluruh tenor swap.</p>
<h4>Batas Cakupan</h4><p>Evaluasi kritis keterbatasan teori.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan taksiran manfaat bersih di Subbab C. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menganggap keunggulan komparatif pada swap selalu berupa arbitrase bebas risiko 100%.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Merangkum bahwa manfaat utama swap bagi sebagian besar perusahaan adalah manajemen risiko dan akses pasar, bukan semata arbitrase spread.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menimbang manfaat kepastian arus kas bersama biaya fee dan risiko rollover.</p>
<h4>Poin bahasan</h4><p>Trade-off biaya transaksi vs penurunan risiko.</p>
<h4>Definisi &amp; notasi</h4><p>Swap layak digunakan bila nilai pengurangan risiko dan kepastian kovenan melampaui biaya spread bank.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua poin manfaat (kepastian, efisiensi) dan dua poin risiko (basis, rollover).</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan analisis: 'Selain potensi efisiensi biaya 45 bps pada kondisi ideal, nilai terbesar swap tetap berasal dari kemampuannya mengunci kepastian beban bunga.' Latihan: Sebutkan satu biaya implisit saat bertransaksi swap langsung dengan bank dealer. Kunci: Bid-ask spread antara tingkat bid (bayar tetap) dan offer (terima tetap).</p>
<h4>Batas Cakupan</h4><p>Sintesis manfaat kuantitatif dan kualitatif.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan pembagian manfaat di Subbab D. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Melupakan bid-ask spread bank ketika menaksir manfaat bersih swap.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Menyajikan skema pembagian penghematan antara dua pihak dan perantara bank dalam satu tabel bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi bahwa jumlah penghematan A + B + fee bank = Total Gain.</p>
<h4>Poin bahasan</h4><p>Rekonsiliasi: Gain_A + Gain_B + Fee = Total Gain.</p>
<h4>Definisi &amp; notasi</h4><p>Pada pembagian rata dengan fee 10 bps dari total 100 bps: AA hemat 45 bps, BBB hemat 45 bps, Bank dapat 10 bps.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan tarif efektif akhir kedua perusahaan setelah swap.</p>
<h4>Contoh &amp; latihan</h4><p>AA (ingin mengambang): awalnya acuan + 0,2%, setelah swap membayar acuan - 0,25% (hemat 45 bps!). BBB (ingin tetap): awalnya 7,8%, setelah swap membayar 7,35% tetap (hemat 45 bps!). Latihan: Cek jumlah: 45 + 45 + 10 = ? Kunci: 100 bps (cocok dengan 1,8% - 0,8%).</p>
<h4>Batas Cakupan</h4><p>Rekonsiliasi keunggulan komparatif.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung pembagian manfaat di Subbab E. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mendapati total penghematan pihak A dan B melebihi Total Gain akibat salah hitung arah kupon.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan tingkat tetap K pada kontrak swap yang membagi rata manfaat antara AA dan BBB tanpa perantara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung K yang membuat AA dan BBB masing-masing menghemat 50 bps.</p>
<h4>Poin bahasan</h4><p>AA pinjam tetap 6,0% dan bayar acuan ke BBB; BBB pinjam acuan + 1,0% dan bayar tetap K ke AA.</p>
<h4>Definisi &amp; notasi</h4><p>Agar AA hemat 50 bps (efektif acuan - 0,3%): -6,0% + K - acuan = -acuan - (-0,3%) =&gt; K = 6,3%.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi juga biaya efektif BBB dengan K = 6,3%.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan K = 6,3%: BBB bayar kredit -(acuan + 1,0%), terima +acuan dari AA, bayar tetap -6,3% =&gt; total -7,3% tetap (hemat 50 bps dari 7,8%!). Latihan: Jika ada bank perantara mengambil 10 bps, berapa K yang dibayar BBB dan yang diterima AA? Kunci: AA terima 6,25%, BBB bayar 6,35% (hemat masing-masing 45 bps).</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 15 menuju struktur jatuh tempo swap di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju struktur jatuh tempo swap Bab 16. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menukar K_bayar dan K_terima sehingga bank perantara malah menanggung kerugian 10 bps.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Swap dan struktur jatuh tempo</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mengaitkan bentuk kurva par swap rate (menanjak, datar, terbalik) dengan ekspektasi pasar dan pemilihan tenor lindung nilai.</p>
<details>
<summary><h3>A. Contoh kasus</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kuotasi par swap rate pada tenor 1, 2, 3, dan 5 tahun pada kurva menanjak normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menafsirkan selisih tenor 1 tahun vs 5 tahun (slope = s_5 - s_1).</p>
<h4>Poin bahasan</h4><p>Kurva swap (swap curve): s_1, s_2, s_3, s_5.</p>
<h4>Definisi &amp; notasi</h4><p>Pada kurva menanjak (s_5 &gt; s_1), mengunci bunga tetap jangka panjang terasa lebih mahal di tahun ke-1, karena pasar memperkirakan bunga pendek akan naik di tahun ke-3 sampai ke-5.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung slope s_5 - s_1 dalam basis poin.</p>
<h4>Contoh &amp; latihan</h4><p>Kurva swap: 1Y = 5,50%, 2Y = 5,90%, 3Y = 6,25%, 5Y = 6,70%. Slope 5Y-1Y = +120 bps (kurva menanjak). Latihan: Bila perusahaan mengunci tetap 5Y pada 6,70% sementara bunga acuan hari ini 5,50%, berapa biaya awal (negative carry) di tahun pertama? Kunci: 120 bps (6,70% - 5,50%).</p>
<h4>Batas Cakupan</h4><p>Pembacaan praktis kurva swap.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 menuju pemeriksaan implikasi forward rate di Subbab B. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan swap 5Y 'terlalu mahal' hanya karena lebih tinggi dari suku bunga hari ini.</p>
</details>
<details>
<summary><h3>B. Memeriksa hasil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bahwa kurva menanjak tajam menyiratkan forward rate masa depan jauh lebih tinggi dari par swap rate hari ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menaksir tingkat forward tahun ke-5 dari s_3 dan s_5 secara cepat.</p>
<h4>Poin bahasan</h4><p>Taksiran forward: f(3, 5) ≈ (5 x s_5 - 3 x s_3) / 2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk kurva yang tidak terlalu curam, forward rate jangka menengah sedikit di atas pendekatan linear tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung (5 s_5 - 3 s_3) / 2.</p>
<h4>Contoh &amp; latihan</h4><p>Dari data Subbab A (s_3 = 6,25%, s_5 = 6,70%): taksiran rata-rata suku bunga tahun ke-4 dan ke-5 adalah (5 x 6,70 - 3 x 6,25) / 2 = (33,50 - 18,75) / 2 = 7,375%. Latihan: Apa artinya bagi perusahaan yang tetap memilih utang mengambang selama 5 tahun? Kunci: Bila pasar benar, bunga yang dibayar tahun ke-4 dan 5 akan berada di sekitar 7,4%.</p>
<h4>Batas Cakupan</h4><p>Hubungan par curve dan forward rate tersirat.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan pemilihan tenor di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengira f(3, 5) sama dengan rata-rata sederhana (6,25% + 6,70%)/2 = 6,475%.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan strategi tangga jatuh tempo (laddered swaps) untuk menyeimbangkan biaya penguncian dan risiko perpanjangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan penguncian tunggal 5Y vs pembagian ke 2Y, 3Y, dan 5Y.</p>
<h4>Poin bahasan</h4><p>Ladder strategy (diversifikasi tenor).</p>
<h4>Definisi &amp; notasi</h4><p>Memecah tenor mencegah seluruh eksposur utang jatuh tempo dan di-reset pada satu titik siklus suku bunga.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji pengaruh jika suku bunga turun tajam di tahun ke-2.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan laddering Rp300M (masing-masing Rp100M di 2Y, 3Y, dan 5Y), perusahaan langsung menikmati bunga rendah pada sepertiga utang di tahun ke-2 tanpa mengorbankan perlindungan jangka panjang pada Rp100M di 5Y. Latihan: Apa keunggulan ladder dibanding semua di 1Y? Kunci: Melindungi dari lonjakan bunga berkelanjutan selama 3-5 tahun.</p>
<h4>Batas Cakupan</h4><p>Strategi konstruksi portofolio swap.</p>
<h4>Keterkaitan</h4><p>Menuju pencatatan profil kurva di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menaruh 100% lindung nilai hanya di tenor terpendek karena tertarik kupon awal termurah.</p>
</details>
<details>
<summary><h3>D. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Mencatat tabel perbandingan tenor, kupon tetap s_T, DV01 per Rp100M, dan selisih carry terhadap bunga spot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca memiliki matriks keputusan tenor yang jernih.</p>
<h4>Poin bahasan</h4><p>Kolom: Tenor | Par Rate | Carry awal | DV01.</p>
<h4>Definisi &amp; notasi</h4><p>DV01 meningkat hampir sebanding dengan tenor pada kurva datar.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi empat kolom tersebut berdampingan untuk setiap tenor.</p>
<h4>Contoh &amp; latihan</h4><p>Pada N = Rp100M: 1Y (s=5,50%, carry=0, DV01~Rp9,6 jt), 3Y (s=6,25%, carry=+75 bps, DV01~Rp27 jt), 5Y (s=6,70%, carry=+120 bps, DV01~Rp42 jt). Latihan: Mengapa DV01 5Y tidak tepat 5 x DV01 1Y? Kunci: Karena faktor diskonto P(0, t) makin kecil untuk arus kas tahun ke-4 dan ke-5.</p>
<h4>Batas Cakupan</h4><p>Visualisasi trade-off tenor dan sensitivitas.</p>
<h4>Keterkaitan</h4><p>Menyiapkan latihan hitung pembayaran bersih tahun pertama di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengalikan DV01 1Y langsung dengan 5 untuk menaksir DV01 5Y.</p>
</details>
<details>
<summary><h3>E. Latihan menghitung pembayaran bersih</h3></summary>
<p><strong>Catatan:</strong> Menghitung selisih arus kas bersih tahun pertama ketika perusahaan memilih swap 5Y dibanding swap 1Y pada kurva menanjak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung biaya carry tahun pertama secara presisi.</p>
<h4>Poin bahasan</h4><p>Selisih pembayaran = N x (s_5 - s_1) x 1 tahun.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk N = Rp100M, slope 120 bps bernilai Rp1,2 miliar pada tahun pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung selisih s_5 - s_1 lalu kalikan N.</p>
<h4>Contoh &amp; latihan</h4><p>Fixed payer pada swap 5Y (6,70%) dibanding 1Y (5,50%) untuk N = Rp100M membayar tambahan Rp1,2 miliar pada tahun pertama (Rp600 jt per semester) jika acuan berada di 5,50%. Latihan: Berapa tambahan biaya tersebut pada N = Rp250M? Kunci: 250M x 0,012 = Rp3,0 miliar/tahun.</p>
<h4>Batas Cakupan</h4><p>Kuantifikasi biaya penguncian tenor panjang.</p>
<h4>Keterkaitan</h4><p>Berlanjut ke pemeriksaan tingkat acuan penutup Bab 16 di Subbab F. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menganggap tambahan Rp1,2 miliar di tahun pertama adalah kerugian murni padahal itu mengunci perlindungan untuk tahun 2-5.</p>
</details>
<details>
<summary><h3>F. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan seluruh tenor s_1, s_2, s_3, s_5 pada kurva swap mengacu pada indeks mengambang dan frekuensi kupon yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghindari distorsi kurva akibat mencampur kuotasi kuartalan dan semesteran.</p>
<h4>Poin bahasan</h4><p>Homogenitas spesifikasi kurva swap.</p>
<h4>Definisi &amp; notasi</h4><p>Kuotasi par swap semesteran tidak identik dengan tahunan; selisih pemajemukan harus diseragamkan sebelum menghitung slope.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek metadata kuotasi: frekuensi tetap, day-count, dan acuan mengambang.</p>
<h4>Contoh &amp; latihan</h4><p>Par swap rate tahunan selalu sedikit lebih tinggi daripada par swap rate semesteran pada kurva normal (sekitar r_a = (1 + r_s/2)^2 - 1). Latihan: Jika s_s = 6,00% semesteran, berapa tingkat efektif tahunannya? Kunci: (1,03)^2 - 1 = 6,09%.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 16 menuju gabungan pembayaran dan nilai di Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju gabungan pembayaran dan nilai Bab 17. Sumber: Hull (2022), Ch. 4 &amp; Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Membandingkan swap 1Y tahunan langsung dengan swap 5Y semesteran tanpa konversi frekuensi.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Gabungan pembayaran dan nilai</h2></summary>
<p><strong>Catatan:</strong> Bab 17 menyatukan perhitungan arus kas bersih periodik (Bab 3) dan valuasi sisa periode V_t (Bab 4-5) pada satu kontrak swap yang sedang berjalan.</p>
<details>
<summary><h3>A. Membaca soal</h3></summary>
<p><strong>Catatan:</strong> Memisahkan dua komponen pada tanggal pembayaran t_1: arus kas terealisasi yang dibayar hari ini (CF_1) dan nilai wajar sisa kontrak masa depan (V_1 ex-coupon).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan nilai dirty (termasuk CF_1) dari nilai clean/ex-coupon (setelah CF_1 dibayar).</p>
<h4>Poin bahasan</h4><p>Dirty value = CF_1 + V_1(ex-coupon).</p>
<h4>Definisi &amp; notasi</h4><p>Pada hari pembayaran tepat setelah CF_1 berpindah tangan, nilai kontrak yang tersisa adalah V_1(ex-coupon).</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai mana pembayaran yang jatuh tepat hari ini dan mana yang masih di masa depan.</p>
<h4>Contoh &amp; latihan</h4><p>Swap 2 tahun semesteran N = Rp100M, K = 6,0%. Hari ini tepat akhir semester ke-2 (t = 1,0): kupon mengambang periode 2 yang sudah reset di t = 0,5 sebesar 6,8% dibayar hari ini, dan masih tersisa 2 semester lagi (t = 1,5 dan 2,0). Latihan: Komponen mana yang masuk CF_1 hari ini? Kunci: 100M x (6,8% - 6,0%) x 0,5 = +Rp400 juta.</p>
<h4>Batas Cakupan</h4><p>Pemisahan arus kas jatuh tempo hari ini vs sisa nilai.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 menuju perhitungan lengkap di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menghitung ulang CF_1 ke dalam nilai sisa masa depan V_1.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung CF_1 hari ini serta V_1(ex-coupon) memakai sisa 2 periode dengan faktor diskonto terkini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memperoleh total nilai ekonomis posisi pada tanggal pembayaran.</p>
<h4>Poin bahasan</h4><p>CF_1 hari ini + V_1(ex-coupon).</p>
<h4>Definisi &amp; notasi</h4><p>V_1(ex-coupon) = N x [(f_3 - K) delta P(1, 1,5) + (f_4 - K) delta P(1, 2,0)].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung CF_1, lalu hitung PV sisa periode 3 dan 4, lalu sajikan keduanya secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>CF_1 hari ini = +Rp400 juta. Kurva baru di t = 1,0 memberi f_3 = 6,4%, f_4 = 6,6%, P(1, 1,5) = 0,969, P(1, 2,0) = 0,938. PV_3 = 100M x 0,004 x 0,5 x 0,969 = +Rp193,8 jt. PV_4 = 100M x 0,006 x 0,5 x 0,938 = +Rp281,4 jt. Jadi V_1(ex-coupon) = +Rp475,2 juta. Total nilai ekonomis (dirty) = 400 + 475,2 = +Rp875,2 juta. Latihan: Bila pihak lawan membayar Rp400 juta hari ini lalu kontrak diteruskan, berapa nilai buku kontrak besok? Kunci: +Rp475,2 juta.</p>
<h4>Batas Cakupan</h4><p>Integrasi arus kas dan valuasi swap.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju pemeriksaan dengan metode B_float - B_fix di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Lupa mengeluarkan CF_1 saat melaporkan nilai kontrak pasca-pembayaran.</p>
</details>
<details>
<summary><h3>C. Memeriksa</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi V_1(ex-coupon) dengan metode obligasi: tepat setelah CF_1 dibayar, B_float = N = Rp100M!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengecek V_1 = 100M - B_fix dalam satu langkah.</p>
<h4>Poin bahasan</h4><p>Uji tepat di tanggal reset: V_1(ex) = N - B_fix.</p>
<h4>Definisi &amp; notasi</h4><p>Karena B_float tepat kembali ke pari Rp100M setelah pembayaran kupon, V_1 = 100M - (3 P_3 + 103 P_4).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung B_fix = 3(0,969) + 103(0,938) dan kurangkan dari 100.</p>
<h4>Contoh &amp; latihan</h4><p>B_fix = 2,907 + 96,614 = Rp99,521M. Maka V_1 = 100 - 99,521 = +Rp479 juta (selisih tipis Rp3,8 jt karena f_3, f_4 contoh di atas dibulatkan ke 0,1%). Latihan: Pada presisi kurva penuh, berapa selisih kedua metode? Kunci: Tepat Rp0.</p>
<h4>Batas Cakupan</h4><p>Uji cepat pada tanggal reset.</p>
<h4>Keterkaitan</h4><p>Menuju kesimpulan pelaporan gabungan di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menambahkan kupon CF_1 ke B_float ketika menghitung V_1 ex-coupon.</p>
</details>
<details>
<summary><h3>D. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyusun laporan posisi dua baris: Kas Diterima Hari Ini (terealisasi) dan Nilai Wajar Sisa Kontrak (mark-to-market).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan posisi derivatif secara akurat untuk akuntansi dan kas.</p>
<h4>Poin bahasan</h4><p>Realized cash flow vs unrealized mark-to-market.</p>
<h4>Definisi &amp; notasi</h4><p>Pemisahan ini mencegah penghitungan ganda laba dalam laporan laba rugi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tampilkan dua baris terpisah dan jumlahkan hanya bila ditanya nilai kotor sebelum pembayaran.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Kas bersih diterima t = 1,0: +Rp400,0 juta. Nilai wajar sisa swap (ex-coupon): +Rp475,2 juta. Total nilai posisi sebelum settlement: +Rp875,2 juta.' Latihan: Bila kontrak langsung dihentikan sebelum kupon dibayar, berapa total yang wajib diterima fixed payer? Kunci: +Rp875,2 juta.</p>
<h4>Batas Cakupan</h4><p>Kejelasan pelaporan kas vs akuntansi derivatif.</p>
<h4>Keterkaitan</h4><p>Menutup dengan pemeriksaan tingkat acuan di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan kas terealisasi dan nilai wajar tanpa label dirty/clean.</p>
</details>
<details>
<summary><h3>E. Memeriksa tingkat acuan</h3></summary>
<p><strong>Catatan:</strong> Memastikan tingkat reset untuk periode berikutnya (periode 3) sudah dikunci tepat pada tanggal t = 1,0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi peralihan f_3 menjadi r_reset periode 3.</p>
<h4>Poin bahasan</h4><p>Reset date t = 1,0 mengunci kupon periode 3 (dibayar di t = 1,5).</p>
<h4>Definisi &amp; notasi</h4><p>Setelah t = 1,0, perubahan suku bunga tidak lagi memengaruhi pembayaran periode 3; hanya periode 4 yang masih berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat r_reset baru untuk periode 3 pada jadwal swap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tanggal reset t = 1,0, nilai acuan 6 bulan yang muncul hari ini (6,40%) menjadi angka final untuk pembayaran tanggal t = 1,5 sebesar Rp200 juta (fixed payer terima). Latihan: Kapan pembayaran Rp200 juta tersebut dikirim? Kunci: Enam bulan kemudian di t = 1,5.</p>
<h4>Batas Cakupan</h4><p>Penutup Bab 17 menuju kajian kasus utang daerah di Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju kajian kasus pengelolaan utang daerah Bab 18. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Mengira r_reset yang muncul di t = 1,0 mengubah arus kas CF_1 yang dibayar di t = 1,0.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengelolaan utang daerah</h2></summary>
<p><strong>Catatan:</strong> Bab 18 menerapkan seluruh konsep Buku 26 pada satu studi kasus utang infrastruktur daerah: mengonversi utang berbunga mengambang Rp400 miliar tenor 3 tahun ke bunga tetap sintetis.</p>
<details>
<summary><h3>A. Membaca data</h3></summary>
<p><strong>Catatan:</strong> Menyusun parameter lengkap kasus: pokok Rp400 miliar, tenor 3 tahun (6 semester), utang awal JIBOR 6B + 150 bps, tawaran fixed-rate payer swap K = 6,50% (delta = 0,5).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan data anggaran daerah ke struktur swap tanpa kesalahan satuan.</p>
<h4>Poin bahasan</h4><p>N = Rp400M, T = 3 tahun (6 semester), K = 6,50%, spread = 1,50%.</p>
<h4>Definisi &amp; notasi</h4><p>Pagu anggaran bunga daerah (APBD) menetapkan batas maksimum Rp34 miliar/tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat seluruh data input dan pagu anggaran dalam satu tabel ringkas.</p>
<h4>Contoh &amp; latihan</h4><p>Pemerintah daerah meminjam Rp400 miliar untuk proyek air bersih (3 tahun, bunga semesteran JIBOR 6B + 150 bps). Pagu APBD untuk bunga = Rp34 miliar/tahun (8,50%). Tawaran bank: fixed-rate payer swap K = 6,50% (menerima JIBOR 6B). Latihan: Berapa total bunga tetap efektif dengan swap tersebut? Kunci: 6,50% + 1,50% = 8,00% (Rp32 miliar/tahun, di bawah pagu Rp34M!).</p>
<h4>Batas Cakupan</h4><p>Satu studi kasus terpadu sepanjang Bab 18.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 menuju perhitungan skenario &amp; nilai swap di Subbab B. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Melupakan spread 150 bps saat membandingkan dengan pagu APBD 8,50%.</p>
</details>
<details>
<summary><h3>B. Menghitung</h3></summary>
<p><strong>Catatan:</strong> Menghitung beban bunga tahunan di tiga skenario suku bunga (5,0%, 6,5%, 8,5%) serta DV01 portofolio swap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengkuantifikasi risiko melampaui pagu APBD tanpa swap dan DV01 posisi swap.</p>
<h4>Poin bahasan</h4><p>Beban tahunan, selisih terhadap pagu Rp34M, dan DV01.</p>
<h4>Definisi &amp; notasi</h4><p>Tanpa swap, titik tembus pagu terjadi saat JIBOR = 8,50% - 1,50% = 7,00%.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun perhitungan 3 skenario dan taksiran DV01 (Annuity ~ Rp400M x 2,65 thn = Rp1.060M).</p>
<h4>Contoh &amp; latihan</h4><p>Dengan swap: beban selalu Rp32M/tahun (sisa ruang pagu Rp2M). Tanpa swap: JIBOR 5,0% =&gt; Rp26M (hemat Rp8M); JIBOR 6,5% =&gt; Rp32M; JIBOR 8,5% =&gt; Rp40M (defisit Rp6M di atas pagu!). Taksiran DV01 swap 3Y = Rp1.060M x 0,0001 = Rp106 juta/bps. Latihan: Jika suku bunga pasar turun 100 bps setelah swap ditandatangani, berapa taksiran rugi mark-to-market swap? Kunci: 100 x Rp106 juta = -Rp10,6 miliar.</p>
<h4>Batas Cakupan</h4><p>Analisis skenario dan sensitivitas DV01 kasus daerah.</p>
<h4>Keterkaitan</h4><p>Meneruskan Subbab A menuju kesimpulan risiko &amp; keputusan di Subbab C. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan risiko mark-to-market negatif Rp10,6 miliar saat melaporkan kebijakan ke DPRD.</p>
</details>
<details>
<summary><h3>C. Menyimpulkan</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan rekomendasi lindung nilai yang melindungi pagu APBD sekaligus menjelaskan mengapa swap bisa mencatat nilai negatif tanpa merusak anggaran kas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merangkai argumen akuntansi lindung nilai (hedge accounting) untuk pemangku kepentingan publik.</p>
<h4>Poin bahasan</h4><p>Kepastian kas APBD vs fluktuasi nilai wajar mark-to-market.</p>
<h4>Definisi &amp; notasi</h4><p>Swap penuh Rp400M menghilangkan 100% risiko menembus pagu Rp34M dan menyisakan cadangan Rp2M/tahun.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis dua poin utama: kepastian batas APBD dan penjelasan komunikasi nilai mark-to-market.</p>
<h4>Contoh &amp; latihan</h4><p>Kesimpulan: 'Swap fixed-rate payer Rp400M pada K = 6,50% mengunci beban bunga pada Rp32M/tahun (Rp2M di bawah pagu APBD). Walau penurunan bunga memunculkan nilai mark-to-market negatif, total kas keluar tetap persis Rp32M/tahun selama swap tidak dihentikan dini.' Latihan: Apa konsekuensi jika kontrak swap ternyata dihentikan dini saat JIBOR turun 100 bps? Kunci: Pemerintah daerah wajib membayar biaya terminasi sekitar Rp10,6 miliar tunai.</p>
<h4>Batas Cakupan</h4><p>Pengambilan keputusan sektor publik yang bertanggung jawab.</p>
<h4>Keterkaitan</h4><p>Menuju penyusunan laporan ringkas di Subbab D. Sumber: Hull (2022), Ch. 7.</p>
<h4>Kesalahan umum</h4><p>Menutup posisi swap saat suku bunga turun hanya karena takut kritik angka negatif mark-to-market.</p>
</details>
<details>
<summary><h3>D. Menyusun laporan</h3></summary>
<p><strong>Catatan:</strong> Merancang ringkasan laporan satu paragraf berisi pokok, bunga efektif, perbandingan pagu APBD, DV01, dan syarat mitigasi pihak lawan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyajikan angka utama kasus secara transparan dan siap diaudit.</p>
<h4>Poin bahasan</h4><p>Format: Tujuan | Parameter | Hasil Uji Stres | Mitigasi Risiko.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan publik wajib memuat batas risiko kredit pihak lawan dan risiko penghentian dini.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun 4 baris metrik utama dan 1 kalimat mitigasi risiko.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan: 'Pokok Rp400M (3Y semesteran) dikonversi dari JIBOR+150 bps ke tetap 8,00% (Rp32M/tahun) lewat swap K = 6,50%. Pada skenario stres JIBOR 8,5%, swap menghemat Rp8M/tahun dan mencegah pelanggaran pagu APBD Rp34M. DV01 tercatat Rp106 jt/bps; wajib memakai perjanjian ISDA/CSA dan bank lawan berperingkat kredit tinggi.' Latihan: Tambahkan 1 syarat keselarasan kontrak dengan pinjaman. Kunci: Tanggal reset dan day-count swap wajib disamakan persis dengan jadwal kredit.</p>
<h4>Batas Cakupan</h4><p>Format komunikasi eksekutif kasus puncak.</p>
<h4>Keterkaitan</h4><p>Menutup dengan rangkuman akhir seluruh Buku 26 di Subbab E. Sumber: McDonald (2022), Ch. 8.</p>
<h4>Kesalahan umum</h4><p>Melupakan syarat peringkat kredit pihak lawan pada laporan risiko derivatif daerah.</p>
</details>
<details>
<summary><h3>E. Mencatat hasil</h3></summary>
<p><strong>Catatan:</strong> Merangkum empat pilar utama Buku 26 sebagai jembatan menuju Buku 27 (Opsi, Payoff, dan Paritas Put-Call).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan instrumen linear (forward dan swap di Buku 25-26) dari instrumen non-linear (opsi di Buku 27).</p>
<h4>Poin bahasan</h4><p>Sintesis Buku 26: pembayaran bersih, valuasi PV/dua obligasi, lindung nilai utang, risiko suku bunga &amp; kredit.</p>
<h4>Definisi &amp; notasi</h4><p>Swap dan forward memiliki profil payoff simetris tanpa premi awal; opsi memiliki profil payoff asimetris dengan premi awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat rumus inti tiap pilar dalam satu lembar ringkasan penutup.</p>
<h4>Contoh &amp; latihan</h4><p>Ringkasan akhir Buku 26: Net = N(r_float - K) delta; V_swap = B_float - B_fix = Sigma N(f_i - K) delta_i P_i; s_0 = (1 - P_n)/Sigma delta_i P_i; DV01 ≈ Annuity x 0,0001. Latihan: Bagaimana cara pemerintah daerah tadi melindungi dari kenaikan JIBOR di atas 7% tanpa terkunci di 6,50% saat bunga turun? Kunci: Membeli interest rate cap (rangkaian opsi beli suku bunga, dibahas konsep dasarnya di Buku 27).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh rangkaian Bab 1 hingga Bab 18 Buku 26.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 26 dan mengantar ke Buku 27 (Opsi: Konsep, Payoff, dan Paritas Put-Call). Sumber: Hull (2022), Ch. 7 &amp; Ch. 10.</p>
<h4>Kesalahan umum</h4><p>Mengira swap sama dengan opsi karena keduanya bisa melindungi kenaikan suku bunga.</p>
</details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan buku teks derivatif suku bunga resmi yang dipetakan sesuai topik pada Bab 1 hingga Bab 18.</p>
<ul>
<li>Hull, J. C. (2022). <em>Options, Futures, and Other Derivatives</em> (11th ed., Ch. 2, Ch. 4, Ch. 7, Ch. 10, &amp; Ch. 24). Pearson Education.</li>
<li>McDonald, R. L. (2022). <em>Derivatives Markets</em> (3rd ed., Ch. 8). Pearson Education.</li>
</ul>
</details>
