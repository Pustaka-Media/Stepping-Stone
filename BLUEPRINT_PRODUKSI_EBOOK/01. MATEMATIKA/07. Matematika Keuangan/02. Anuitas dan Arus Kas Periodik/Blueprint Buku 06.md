<h1>Anuitas Biasa: Nilai Sekarang dan Nilai Akhir</h1>

<h2>Identitas dan Ruang Lingkup Buku</h2>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 07. Matematika Keuangan | <strong>Rumpun:</strong> 02. Anuitas dan Arus Kas Periodik | <strong>Kode Buku:</strong> Blueprint Buku 06</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas secara menyeluruh anuitas biasa (annuity-immediate) berjangka terbatas, meliputi faktor nilai akhir s_{n|i}, faktor nilai sekarang a_{n|i}, hubungan aljabar antar-faktor, inversi pencarian pembayaran R, pencarian jumlah periode n beserta penyesuaian drop dan balloon payment, penaksiran tingkat bunga tersirat i, variasi pembayaran bertahap terbatas, perubahan rezim suku bunga, anuitas umum dengan frekuensi bayar berbeda dari konversi bunga (p-thly), anuitas kontinu (force of interest), pengendalian galat pembulatan tabel, katalog kesalahan umum, aplikasi dana pendidikan, analisis tanggal fokus gabungan, serta kajian kasus simpanan bulanan 60 bulan. Anuitas di muka (annuity-due) dan anuitas ditunda diserahkan ke Buku 07; anuitas bertumbuh dan perpetuitas ke Buku 08; konversi tingkat bunga nominal-efektif murni ke Buku 03; nilai uang tunggal ke Buku 01.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed., Chapter 2: Valuation of Annuities, Section 2.1: Level Payment Annuities). New Hartford, CT: ACTEX Learning. ISBN 978-1-63588-221-6.</li>
<li>Chan, W.-S., &amp; Tse, Y.-K. (2022). <em>Financial Mathematics for Actuaries</em> (3rd ed.). Singapore: World Scientific Publishing. ISBN 978-981-124-327-1.</li>
<li>Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed., Chapter 3: Basic Annuities; Chapter 4: More General Annuities). New York: McGraw-Hill. ISBN 978-0-07-127627-6.</li>
<li>Vaaler, L. J. F., Harper, S. K., &amp; Daniel, J. W. (2019). <em>Mathematical Interest Theory</em> (3rd ed., Chapter 3: Annuities, Sections 3.1-3.2, 3.5-3.7, 3.10-3.12; Chapter 4: Annuities with Different Payment and Conversion Periods, Sections 4.2-4.3, 4.6). Providence, RI: AMS/MAA Press. ISBN 978-1-4704-4393-1.</li>
</ul>

<h2>Daftar Bab Buku 06</h2>
<ol>
<li>Bab 1: Konsep dan Struktur Anuitas Biasa (5 subbab)</li>
<li>Bab 2: Nilai Akhir Anuitas Biasa (s_{n|i}) (5 subbab)</li>
<li>Bab 3: Nilai Sekarang Anuitas Biasa (a_{n|i}) (5 subbab)</li>
<li>Bab 4: Hubungan Aljabar Antara a_{n|i} dan s_{n|i} (5 subbab)</li>
<li>Bab 5: Menentukan Besar Setoran dari Target Nilai Akhir (5 subbab)</li>
<li>Bab 6: Menentukan Besar Angsuran dari Nilai Sekarang (5 subbab)</li>
<li>Bab 7: Menentukan Jumlah Periode Pembayaran (n) (6 subbab)</li>
<li>Bab 8: Menentukan Tingkat Bunga Tersirat (i) (5 subbab)</li>
<li>Bab 9: Anuitas Biasa dengan Perubahan Pembayaran atau Setoran Tambahan (5 subbab)</li>
<li>Bab 10: Anuitas Biasa pada Suku Bunga Berubah per Subperiode (5 subbab)</li>
<li>Bab 11: Anuitas Biasa dengan Frekuensi Pembayaran Berbeda dari Konversi Bunga (6 subbab)</li>
<li>Bab 12: Anuitas Kontinu (ā_{n|} dan s̄_{n|}) (5 subbab)</li>
<li>Bab 13: Tabel Faktor Anuitas dan Pengendalian Galat Pembulatan (5 subbab)</li>
<li>Bab 14: Kesalahan Umum dalam Perhitungan Anuitas Biasa (5 subbab)</li>
<li>Bab 15: Paket Soal Terhitung Nilai Akhir dan Nilai Sekarang (5 subbab)</li>
<li>Bab 16: Aplikasi Perencanaan Dana Pendidikan (5 subbab)</li>
<li>Bab 17: Analisis Gabungan Nilai Sekarang dan Nilai Akhir (5 subbab)</li>
<li>Bab 18: Kajian Kasus Komprehensif Simpanan Bulanan dan Evaluasi Kontrak (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Konsep dan Struktur Anuitas Biasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan definisi formal anuitas biasa (annuity-immediate), konvensi waktu pembayaran pada akhir setiap periode, dan asumsi dasar tingkat bunga konstan per periode. Pembahasan dibatasi pada arus kas pasti dengan besar pembayaran seragam; variasi waktu bayar awal dan tunda diserahkan ke Buku 07.</p>

  <details>
  <summary><h3>A. Definisi anuitas biasa (annuity-immediate)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat matematis arus kas periodik seragam yang dibayarkan pada akhir setiap periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan anuitas biasa dari arus kas tunggal maupun anuitas di muka berdasarkan waktu jatuh tempo pembayaran pertama dan terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi anuitas pasti (annuity-certain) versus anuitas kontinjensi.</li>
    <li>Ciri khas annuity-immediate: pembayaran pertama pada t = 1 dan terakhir pada t = n.</li>
    <li>Syarat besar pembayaran R konstan dan interval waktu antar-pembayaran sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anuitas biasa berjangka n periode dengan suku bunga efektif i per periode adalah barisan n pembayaran sebesar R pada titik waktu t = 1, 2, ..., n. Notasi standar aktuaria: n menyatakan banyaknya pembayaran, R besar setiap pembayaran, dan i tingkat bunga efektif per periode pembayaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan klasifikasi arus kas: (1) Hitung jumlah titik pembayaran T; pastikan T = n. (2) Verifikasi pembayaran pertama berada tepat 1 periode setelah tanggal evaluasi nilai sekarang (t = 0). (3) Pastikan selisih waktu antar-pembayaran konstan sebesar 1 periode bunga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontrak cicilan ponsel 6 bulan sebesar Rp1.000.000,00 per bulan yang dibayar setiap akhir bulan (t = 1 sampai t = 6) termasuk anuitas biasa dengan n = 6 dan R = Rp1.000.000,00. Latihan: tentukan apakah sewa ruang dibayar tiap tanggal 1 untuk bulan berjalan termasuk anuitas biasa dan berikan alasan berdasarkan posisi t = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anuitas kontinjensi (asuransi jiwa/pensiun seumur hidup) maupun anuitas di muka (Buku 07). Nilai tunggal pada satu titik waktu merujuk Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh Bab 2 hingga Bab 18. Sumber: Kellison (2009), Bab 3 bagian 3.1-3.2; Vaaler, Harper, & Daniel (2019), Bab 3 bagian 3.1-3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tanggal tanda tangan kontrak (t = 0) dengan tanggal pembayaran pertama sehingga keliru memperlakukan kontrak sebagai anuitas di muka.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi garis waktu arus kas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun representasi visual diskret t = 0, 1, ..., n untuk mencegah salah geser tanggal fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar garis waktu lengkap dengan penandaan titik evaluasi nilai sekarang (t = 0) dan nilai akhir (t = n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan indeks periode ke-k dengan titik waktu t = k.</li>
    <li>Penandaan arah arus kas masuk (+) dan keluar (-) pada garis waktu.</li>
    <li>Identifikasi tanggal fokus awal (PV) dan akhir (FV).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis waktu anuitas biasa memuat n+1 titik diskret: t = 0 (awal periode ke-1) hingga t = n (akhir periode ke-n). Arus kas pada t = k terjadi di ujung kanan selang [k-1, k].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi: (1) Tulis titik 0, 1, 2, ..., n secara berurutan. (2) Tempatkan anak panah R tepat di bawah atau atas titik 1, 2, ..., n (kosong di t = 0). (3) Beri tanda panah putus-putus ke t = 0 untuk PV dan ke t = n untuk FV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabungan akhir kuartal selama 1 tahun memiliki 4 pembayaran pada t = 1, 2, 3, 4 (bukan 5 titik bayar). Latihan: gambarkan garis waktu cicilan rumah 10 semester dengan pembayaran Rp15.000.000,00 per semester mulai akhir semester pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat arus kas seragam berjangka terbatas; garis waktu dengan masa tunda m periode dibahas pada Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan definisi Subbab 1A dan menjadi alat bantu wajib untuk derivasi Bab 2 dan Bab 3. Sumber: Broverman (2017), Bab 2 bagian 2.1; Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pembayaran di t = 0 sekaligus di t = n sehingga total pembayaran terbaca n+1 kali padahal jangka waktu kontrak n periode.</p>
  </details>

  <details>
  <summary><h3>C. Kesesuaian satuan periode dan suku bunga efektif</h3></summary>
  <p><strong>Catatan:</strong> Menjamin satuan waktu pembayaran R sama dengan periode berlakunya tingkat bunga efektif i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keselarasan antara frekuensi pembayaran dan satuan tingkat bunga sebelum memakai rumus faktor anuitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi anuitas sederhana: frekuensi bayar sama dengan frekuensi majemuk bunga.</li>
    <li>Mengapa suku bunga tahunan tidak boleh langsung dipakai pada cicilan bulanan.</li>
    <li>Rujukan batas ke Buku 03 untuk konversi nominal-ke-efektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada anuitas biasa sederhana, tingkat bunga efektif per periode pembayaran i memenuhi periode majemuk yang tepat sama dengan jarak antar-pembayaran. Jika bunga dikutip nominal tahunan j^(m) dengan konversi m kali setahun dan m sama dengan frekuensi bayar, maka i = j^(m)/m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cek satuan: (1) Catat satuan jarak antar-pembayaran (bulan, kuartal, semester, tahun). (2) Catat satuan tingkat bunga yang diberikan. (3) Jika sama, lanjutkan; jika berbeda dengan frekuensi bayar, selaraskan dahulu memakai kaidah Buku 03 atau metode anuitas umum Bab 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman berangsur bulanan dengan bunga nominal 12% per tahun dimajemukkan bulanan memakai i = 12%/12 = 1% = 0,01 per bulan, bukan 12%. Nilai a_{12|0,01} = 11,255077, sedangkan memakai i = 0,12 keliru jauh menjadi 6,194374. Latihan: tentukan i per kuartal jika bunga nominal 8% per tahun dimajemukkan kuartalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi konversi antar-tingkat bunga efektif dan nominal bukan fokus buku ini dan berada di Buku 03. Anuitas dengan frekuensi bayar berbeda dari konversi bunga dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat dari Buku 03; dipakai konsisten di Bab 2 hingga Bab 18. Sumber: Kellison (2009), Bab 3 bagian 3.2; Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku bunga tahunan 12% langsung ke dalam rumus anuitas dengan n = 12 bulan tanpa membaginya dengan 12.</p>
  </details>

  <details>
  <summary><h3>D. Contoh pemetaan kontrak nyata ke parameter (R, n, i)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan deskripsi tekstual kontrak cicilan dan tabungan ke dalam triplet parameter matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstraksi nilai R, n, dan i dari soal cerita atau klausul kontrak keuangan tanpa kehilangan informasi waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi kata kunci 'setiap akhir bulan', 'mulai satu tahun dari sekarang', dan 'selama k tahun'.</li>
    <li>Konversi lama kontrak dalam tahun menjadi total periode pembayaran n.</li>
    <li>Pengecekan apakah uang muka (down payment) dikeluarkan dari arus anuitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uang muka D yang dibayar pada t = 0 berada di luar barisan anuitas biasa. Nilai pokok pinjaman yang dicicil adalah Harga Tunai dikurangi D, yaitu L = P - D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) Pisahkan transaksi t = 0 (uang muka/biaya admin) dari pembayaran berkala. (2) Hitung n = lama tahun × frekuensi bayar per tahun. (3) Tentukan i sesuai satuan periode pembayaran. (4) Catat apakah nilai yang dicari berada di t = 0 (PV) atau t = n (FV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendaraan seharga Rp180.000.000,00 dibeli dengan uang muka Rp30.000.000,00 dan sisanya dicicil bulanan selama 3 tahun dengan bunga 1% efektif per bulan. Parameter anuitas: PV = Rp150.000.000,00, n = 3 × 12 = 36, i = 0,01. Latihan: petakan tabungan Rp500.000,00 tiap akhir kuartal selama 5 tahun dengan bunga efektif 1,5% per kuartal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak, denda keterlambatan, atau biaya asuransi tersembunyi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep Subbab 1A-1C ke kasus terhitung pada Bab 2, Bab 3, Bab 5, dan Bab 6. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan uang muka Rp30.000.000,00 ke dalam pokok anuitas sehingga menghitung cicilan dari harga penuh Rp180.000.000,00.</p>
  </details>

  <details>
  <summary><h3>E. Batas cakupan terhadap uang tunggal dan anuitas lain</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peta pembagian materi di cabang Matematika Keuangan agar tidak terjadi tumpang tindih antar-buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu persoalan keuangan cukup diselesaikan dengan rumus Buku 06 atau memerlukan perangkat Buku 01, 07, atau 08.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan arus kas tunggal (Buku 01) vs seragam akhir periode (Buku 06).</li>
    <li>Perbedaan posisi pembayaran awal/tunda (Buku 07).</li>
    <li>Perbedaan arus kas bertumbuh dan tak terbatas (Buku 08).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat klasifikasi dasar arus kas: tunggal (1 kali), anuitas biasa (n kali, akhir periode, tetap), anuitas di muka/ditunda (n kali, geser waktu), dan anuitas bertumbuh/perpetuitas (berubah atau n → ∞).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan cepat: Apakah jumlah pembayaran > 1? Jika tidak → Buku 01. Apakah pembayaran konstan dan berakhir pada n terhingga? Jika tidak → Buku 08. Apakah pembayaran pertama jatuh tepat pada t = 1? Jika tidak → Buku 07. Jika ya → Buku 06.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontrak sewa gedung 5 tahun dengan pembayaran awal tahun (t = 0, 1, 2, 3, 4) diarahkan ke Buku 07, bukan Buku 06. Sebaliknya, pembayaran dividen tetap selamanya (n → ∞) diarahkan ke Buku 08. Latihan: klasifikasikan 3 kontrak berikut ke buku yang tepat: deposito 2 tahun, KPR cicilan akhir bulan 15 tahun, dan beasiswa abadi tahunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa klasifikasi konseptual tanpa menurunkan rumus anuitas di muka, ditunda, atau perpetuitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan selaras dengan Batas Cakupan global Buku 06. Sumber: Broverman (2017), Bab 2 bagian 2.1; Kellison (2009), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus anuitas biasa untuk pembayaran yang sudah dimulai pada t = 0 tanpa faktor penyesuaian waktu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Nilai Akhir Anuitas Biasa (s_{n|i})</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus akumulasi nilai akhir anuitas biasa pada akhir periode ke-n tepat setelah pembayaran terakhir dilakukan, termasuk sifat monotonik dan kasus akumulasi lanjutan setelah periode ke-n berakhir.</p>

  <details>
  <summary><h3>A. Derivasi deret geometri faktor akumulasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus tertutup s_{\overline{n}|i} dari penjumlahan nilai akhir setiap setoran tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus tertutup faktor nilai akhir anuitas biasa tanpa menghafal secara mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi nilai akumulasi tiap setoran dari t = 1 hingga t = n.</li>
    <li>Identifikasi rasio deret geometri r = 1 + i.</li>
    <li>Penyederhanaan bentuk tertutup untuk i > 0 dan kasus batas i = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor akumulasi anuitas biasa s_{\overline{n}|i} menyatakan nilai pada t = n dari pembayaran 1 satuan uang pada setiap akhir periode selama n periode pada tingkat bunga efektif i per periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>s_{\overline{n}|i} = 1 + (1+i) + (1+i)^2 + ... + (1+i)^{n-1} = [(1+i)^n - 1] / i untuk i > 0, dan s_{\overline{n}|0} = n. Nilai akhir untuk pembayaran R adalah FV = R · s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 5 dan i = 6% (0,06), s_{5|0,06} = (1,06^5 - 1)/0,06 = 5,637093. Cek penjumlahan manual: 1 + 1,06 + 1,1236 + 1,191016 + 1,262477 = 5,637093. Latihan: buktikan rumus untuk n = 3 dengan mengalikan (1+i)s_{3|i} - s_{3|i}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derivasi s̈_{\overline{n}|i} (anuitas di muka, Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai garis waktu Subbab 1B; menjadi dasar Bab 4 dan Bab 5. Sumber: Kellison (2009), Bab 3 bagian 3.2; Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku (1+i)^n ke dalam penjumlahan padahal setoran pertama di t = 1 hanya berbunga selama n - 1 periode.</p>
  </details>

  <details>
  <summary><h3>B. Sifat batas bawah dan monotonisitas s_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perilaku nilai faktor akumulasi saat i dan n membesar untuk uji kewajaran hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan batas bawah dan arah perubahan nilai akhir anuitas sebelum atau sesudah perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah s_{\overline{n}|i} > n untuk semua i > 0 dan n ≥ 2.</li>
    <li>Monoton naik terhadap n dan terhadap i.</li>
    <li>Aproksimasi orde pertama s_{\overline{n}|i} ≈ n + [n(n-1)/2]·i untuk i kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih s_{\overline{n}|i} - n mencerminkan total komponen bunga majemuk per 1 satuan setoran. Untuk i = 0, bunga bernilai nol sehingga FV = nR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kewajaran cepat: pastikan s_{\overline{n}|i} ≥ n dan s_{\overline{n}|i} - n > 0 untuk i > 0, n ≥ 2. Pada n = 1, s_{\overline{1}|i} = 1 berapa pun nilai i karena setoran baru saja dilakukan tepat di tanggal evaluasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 10 dan i = 8%, batas bawah adalah 10 dan nilai eksak s_{10|0,08} = 14,486562, sehingga porsi bunga adalah 4,486562 kali setoran. Aproksimasi orde pertama memberi 10 + 45(0,08) = 13,60 (di bawah eksak karena mengabaikan suku i^2 ke atas). Latihan: uji batas bawah untuk n = 12, i = 1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis ekspansi Taylor tinggi untuk manajemen risiko suku bunga (durasi/konveksitas).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus Subbab 2A; dipakai sebagai alat verifikasi mandiri di Bab 13 dan Bab 15. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil hitung FV < nR ketika i > 0 tanpa menyadari adanya galat tanda atau input pangkat.</p>
  </details>

  <details>
  <summary><h3>C. Akumulasi tepat setelah setoran ke-n</h3></summary>
  <p><strong>Catatan:</strong> Menghitung saldo akhir tabungan pada t = n dan memisahkan pokok setoran serta total bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FV = R · s_{\overline{n}|i} beserta rincian total pokok dan total bunga yang diperoleh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan FV langsung dari (R, n, i).</li>
    <li>Rumus total pokok nR dan total bunga I = FV - nR.</li>
    <li>Pelacakan saldo periode demi periode untuk n kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada akhir periode ke-n, setoran terakhir sebesar R masuk tanpa sempat memperoleh bunga (saldo langsung bertambah R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>FV = R · [(1+i)^n - 1] / i. Total setoran = n · R. Total bunga = FV - n · R. Hubungan rekursif saldo: B_k = B_{k-1}(1+i) + R dengan B_0 = 0 dan B_n = FV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menabung Rp1.000.000,00 setiap akhir bulan selama 12 bulan dengan bunga efektif 1% per bulan menghasilkan FV = 1.000.000 × 12,682503 = Rp12.682.503,01. Total setoran Rp12.000.000,00 dan total bunga Rp682.503,01. Latihan: hitung FV untuk setoran Rp500.000,00 per akhir kuartal selama 2 tahun (n = 8) dengan i = 4% per kuartal.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tidak ada penarikan maupun biaya administrasi bulanan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Subbab 2A; berlanjut ke kasus pengendapan lanjut di Subbab 2D. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan satu faktor (1+i) ekstra sehingga menghasilkan nilai pada t = n+1 padahal diminta saldo tepat setelah setoran ke-n.</p>
  </details>

  <details>
  <summary><h3>D. Nilai akumulasi beberapa periode setelah setoran terakhir</h3></summary>
  <p><strong>Catatan:</strong> Menangani saldo dana yang tetap diendapkan k periode tambahan setelah arus setoran berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir anuitas biasa pada tanggal t = n + k dengan k > 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan fase setoran (0 sampai n) dan fase pengendapan murni (n sampai n+k).</li>
    <li>Perkalian FV_n dengan faktor majemuk tunggal (1+i)^k.</li>
    <li>Pengecekan kesetaraan dengan selisih s_{\overline{n+k}|i} - s_{\overline{k}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tidak ada setoran pada t = n+1, ..., n+k, maka nilai pada t = n+k adalah AV_{n+k} = R · s_{\overline{n}|i} · (1+i)^k = R · (s_{\overline{n+k}|i} - s_{\overline{k}|i}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) Hitung saldo tepat pada t = n: FV_n = R · s_{\overline{n}|i}. (2) Majemukkan FV_n sebagai uang tunggal selama k periode: AV_{n+k} = FV_n · (1+i)^k. (3) Verifikasi dengan identitas selisih faktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setoran Rp2.000.000,00 per bulan selama 24 bulan (i = 0,5% per bulan) lalu dibiarkan 12 bulan tanpa setoran tambahan (k = 12). Pada t = 24: FV_{24} = 2.000.000 × 25,431955 = Rp50.863.910,48. Pada t = 36: AV_{36} = FV_{24} × (1,005)^{12} = Rp54.001.085,18. Cek identitas: 2.000.000 × (s_{36|0,005} - s_{12|0,005}) = Rp54.001.085,18. Latihan: ubah k menjadi 6 bulan dan hitung saldo akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus kas dengan masa tunda sebelum setoran pertama (milik Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 2C dengan bunga majemuk tunggal Buku 01. Sumber: Broverman (2017), Bab 2 bagian 2.1.1; Vaaler dkk. (2019), Bab 3 bagian 3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor s_{\overline{n+k}|i} penuh sehingga diam-diam menambahkan k setoran fiktif.</p>
  </details>

  <details>
  <summary><h3>E. Contoh rekonsiliasi tabel pertumbuhan saldo</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rumus tertutup s_{\overline{n}|i} melalui pencatatan saldo, bunga, dan setoran per baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel akumulasi singkat untuk membuktikan kecocokan antara rumus tertutup dan bunga berjalan tiap periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Format kolom: Periode, Saldo Awal, Bunga Periode, Setoran Akhir, Saldo Akhir.</li>
    <li>Pencocokan jumlah kolom bunga dengan FV - nR.</li>
    <li>Penerapan pada audit tabungan jangka pendek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada baris k, Bunga_k = i · SaldoAwal_k dan SaldoAkhir_k = SaldoAwal_k + Bunga_k + R dengan SaldoAwal_1 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi baris: hitung B_k untuk k = 1, ..., n secara berurutan, jumlahkan seluruh bunga, lalu pastikan ∑Bunga_k + nR = R · s_{\overline{n}|i} hingga toleransi pembulatan sen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = Rp1.000.000,00, n = 4, i = 8%. k=1: awal 0, bunga 0, akhir Rp1.000.000,00. k=2: bunga Rp80.000,00, akhir Rp2.080.000,00. k=3: bunga Rp166.400,00, akhir Rp3.246.400,00. k=4: bunga Rp259.712,00, akhir Rp4.506.112,00. Cek rumus: 1.000.000 × s_{4|0,08} = 1.000.000 × 4,506112 = Rp4.506.112,00. Latihan: buat tabel serupa untuk n = 3, i = 5%, R = Rp2.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk n kecil sebagai alat verifikasi konsep; bukan jadwal dana pelunasan pinjaman (sinking fund) multi-tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mempersiapkan verifikasi nilai sekarang di Bab 3. Sumber: Chan & Tse (2022), Bab 2; Kellison (2009), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung bunga pada setoran periode ke-k itu sendiri sehingga nilai saldo melampaui nilai eksak anuitas biasa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Nilai Sekarang Anuitas Biasa (a_{n|i})</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus diskonto nilai sekarang anuitas biasa pada t = 0 tepat satu periode sebelum pembayaran pertama, beserta sifat konvergensi, interpretasi pokok pinjaman, dan contoh perhitungan kontrak.</p>

  <details>
  <summary><h3>A. Derivasi deret geometri faktor diskonto</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup a_{\overline{n}|i} menggunakan faktor diskonto v = 1/(1+i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan faktor nilai sekarang anuitas biasa dari penjumlahan nilai sekarang setiap pembayaran tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi faktor diskonto v = (1+i)^{-1}.</li>
    <li>Ekspansi v + v^2 + ... + v^n.</li>
    <li>Bentuk tertutup (1 - v^n)/i dan kasus batas i = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor nilai sekarang anuitas biasa a_{\overline{n}|i} adalah nilai pada t = 0 dari pembayaran 1 satuan uang pada t = 1, 2, ..., n dengan bunga efektif i per periode dan v = 1/(1+i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_{\overline{n}|i} = v + v^2 + ... + v^n = [1 - (1+i)^{-n}] / i = (1 - v^n)/i untuk i > 0, dan a_{\overline{n}|0} = n. Nilai sekarang total adalah PV = R · a_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 5 dan i = 6%, v = 1/1,06 = 0,943396. Faktor a_{5|0,06} = (1 - 1,06^{-5})/0,06 = 4,212364. Cek manual: 0,943396 + 0,889996 + 0,839619 + 0,792094 + 0,747258 = 4,212364. Latihan: turunkan rumus memakai perkalian (1+i)a_{n|i} - a_{n|i}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup anuitas di muka ä_{\overline{n}|i} maupun perpetuitas tak hingga sebagai topik utama (Buku 07 dan 08).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Subbab 2A; menjadi dasar Bab 4 dan Bab 6. Sumber: Kellison (2009), Bab 3 bagian 3.2; Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai penjumlahan dari v^0 = 1 sehingga menghitung nilai sekarang dari anuitas di muka.</p>
  </details>

  <details>
  <summary><h3>B. Batas atas dan perilaku saat i atau n berubah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batas nilai a_{\overline{n}|i} < min(n, 1/i) untuk menguji kewajaran angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah hasil nilai sekarang masuk akal terhadap batas atas matematis dan arah perubahan suku bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan a_{\overline{n}|i} < n untuk i > 0 (efek diskonto).</li>
    <li>Ketaksamaan a_{\overline{n}|i} < 1/i karena v^n > 0.</li>
    <li>Hubungan berbanding terbalik antara PV dan suku bunga i.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena 0 < v^n < 1 untuk setiap n ≥ 1 dan i > 0, maka 0 < 1 - v^n < 1 sehingga a_{\overline{n}|i} selalu lebih kecil dari 1/i sekaligus lebih kecil dari n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan uji cepat: pastikan hasil PV memenuhi 0 < PV < R · min(n, 1/i). Ketika suku bunga i naik, PV turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 10 dan i = 8%, batas atas adalah min(10; 1/0,08 = 12,50) = 10. Nilai eksak a_{10|0,08} = 6,710081 memenuhi 0 < 6,710081 < 10. Untuk n = 20, i = 5%, min(20; 20) = 20 dan a_{20|0,05} = 12,462210. Latihan: tentukan batas atas untuk n = 60, i = 2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori perpetuitas secara lengkap (diserahkan ke Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 3A dan sejajar dengan uji batas bawah Subbab 2B. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendapatkan PV > nR akibat salah memberi tanda positif pada eksponen -n di rumus (1 - (1+i)^{-n})/i.</p>
  </details>

  <details>
  <summary><h3>C. Interpretasi saldo awal pinjaman dan harga kontrak</h3></summary>
  <p><strong>Catatan:</strong> Memaknai PV sebagai jumlah maksimum yang dapat dipinjam dan dilunasi tepat habis oleh n angsuran sebesar R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai sekarang kontrak cicilan serta menafsirkan selisih nR - PV sebagai total biaya bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai sekarang arus pembayaran sebagai pokok pinjaman setara.</li>
    <li>Rumus total pembayaran nR dan total bunga I = nR - PV.</li>
    <li>Contoh kredit kendaraan atau kontrak jasa bernilai tetap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seorang peminjam membayar R setiap akhir periode selama n periode pada tingkat bunga efektif i, pokok pinjaman awal adalah PV = R · a_{\overline{n}|i} dan total beban bunga adalah I = nR - PV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV = R · [1 - (1+i)^{-n}] / i. Total dibayar = n · R. Total bunga = n · R - PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sanggup mencicil Rp2.500.000,00 tiap akhir bulan selama 36 bulan dengan bunga efektif 1% per bulan. Pokok pinjaman maksimal = 2.500.000 × 30,107505 = Rp75.268.762,59. Total pembayaran Rp90.000.000,00 sehingga total bunga Rp14.731.237,41. Latihan: hitung PV untuk R = Rp1.200.000,00, n = 24, i = 0,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya provisi, penalti pelunasan dipercepat, atau bunga mengambang.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Subbab 3A; menjadi kebalikan Bab 6. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih bunga sebagai PV - nR sehingga menghasilkan angka negatif.</p>
  </details>

  <details>
  <summary><h3>D. Jadwal penyusutan nilai sekarang (pelunasan sampai nol)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara rekursif bahwa saldo awal sebesar PV benar-benar menjadi nol tepat setelah pembayaran ke-n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal penyusutan singkat untuk memvalidasi kebenaran nilai PV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan saldo rekursif B_k = B_{k-1}(1+i) - R.</li>
    <li>Pemisahan setiap angsuran R menjadi porsi bunga dan porsi pokok.</li>
    <li>Validasi bahwa saldo akhir B_n = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan B_0 = PV = R · a_{\overline{n}|i}, pada periode ke-k bunga berjalan adalah I_k = i · B_{k-1} dan pengurangan pokok adalah P_k = R - I_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jadwal: pastikan untuk setiap k, I_k + P_k = R, B_k = B_{k-1} - P_k, serta ∑P_k = PV dan B_n = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = Rp1.000.000,00, n = 4, i = 8% memberi PV = 1.000.000 × 3,312127 = Rp3.312.126,84. k=1: bunga Rp264.970,15, pokok Rp735.029,85, sisa Rp2.577.096,99. Setelah k=4 sisa tepat Rp0,00. Latihan: susun jadwal lengkap 3 periode untuk R = Rp5.000.000,00, i = 5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Jadwal penuh amortisasi multi-dekade dan modifikasi pinjaman berada di cabang/buku amortisasi tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan tabel akumulasi Subbab 2E dan memperkuat Bab 6. Sumber: Kellison (2009), Bab 3 bagian 3.2; Vaaler dkk. (2019), Bab 3 bagian 3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan saldo antara terlalu kasar (misalnya ke ribuan terdekat) sehingga saldo akhir tidak mendekati nol.</p>
  </details>

  <details>
  <summary><h3>E. Dampak horizon panjang terhadap kenaikan marginal PV</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menggandakan tenor tidak menggandakan nilai sekarang pada suku bunga positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan pertambahan marginal nilai sekarang saat jangka waktu diperpanjang dua kali lipat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan a_{\overline{60}|i} vs a_{\overline{120}|i}.</li>
    <li>Peluruhan nilai sekarang pembayaran yang sangat jauh.</li>
    <li>Rasio efisiensi tambahan tenor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan nilai sekarang akibat memperpanjang tenor dari n menjadi 2n adalah a_{\overline{2n}|i} - a_{\overline{n}|i} = v^n · a_{\overline{n}|i} < a_{\overline{n}|i}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio pertumbuhan: a_{\overline{2n}|i} / a_{\overline{n}|i} = 1 + v^n < 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada i = 1% per bulan, a_{60|0,01} = 44,9550 dan a_{120|0,01} = 69,7005. Tenor naik 100% (dari 5 tahun ke 10 tahun), tetapi nilai sekarang hanya naik 55,04% (v^{60} = 0,5504). Latihan: hitung rasio a_{48|0,005} / a_{24|0,005}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensitivitas derivatif (durasi Macaulay/modifikasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Subbab 3B ke identitas penjumlahan di Bab 4. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa memperpanjang masa cicilan dua kali lipat otomatis menggandakan plafon pinjaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Hubungan Aljabar Antara a_{n|i} dan s_{n|i}</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum identitas aljabar kunci yang menghubungkan faktor nilai sekarang, nilai akhir, dan dekomposisi waktu sehingga pembaca dapat berpindah antar-tanggal fokus secara efisien.</p>

  <details>
  <summary><h3>A. Identitas penghubung s_{n|i} = (1+i)^n a_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan nilai sekarang anuitas pada t = 0 ke tanggal t = n sebagai uang tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menerapkan kesetaraan FV = PV · (1+i)^n untuk anuitas biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar langsung dari rumus tertutup.</li>
    <li>Interpretasi garis waktu sebagai pemindahan tanggal fokus dari t = 0 ke t = n.</li>
    <li>Penerapan timbal balik a_{\overline{n}|i} = v^n · s_{\overline{n}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kedua ekspresi mewakili nilai pada tanggal berbeda dari himpunan pembayaran yang sama, berlaku s_{\overline{n}|i} = (1+i)^n a_{\overline{n}|i} dan a_{\overline{n}|i} = v^n s_{\overline{n}|i}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1+i)^n · [1 - (1+i)^{-n}]/i = [(1+i)^n - 1]/i = s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan n = 10, i = 8%, a_{10|0,08} = 6,710081 dan (1,08)^{10} = 2,158925. Hasil kali: 14,486562, persis sama dengan s_{10|0,08} = 14,486562. Latihan: hitung a_{12|0,01} dari s_{12|0,01} = 12,682503 tanpa menghitung ulang (1 - v^{12})/0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila suku bunga efektif i konstan sepanjang seluruh n periode.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan Bab 3; dipakai luas pada Bab 17. Sumber: Kellison (2009), Bab 3 bagian 3.2; Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan a_{\overline{n}|i} dengan (1+i)^{n-1} alih-alih (1+i)^n ketika memindahkan nilai dari t = 0 ke t = n.</p>
  </details>

  <details>
  <summary><h3>B. Identitas resiprokal 1/a_{n|i} = 1/s_{n|i} + i</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kaitan matematis antara cicilan pinjaman dan setoran dana pelunasan (sinking fund).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menafsirkan secara finansial bahwa selisih antara faktor pemulihan modal dan faktor dana pelunasan tepat sama dengan suku bunga i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar 1/a_{\overline{n}|i} - 1/s_{\overline{n}|i} = i.</li>
    <li>Interpretasi: membayar angsuran = membayar bunga pinjaman (i·PV) + menyetor pokok ke sinking fund (PV/s_{\overline{n}|i}).</li>
    <li>Aplikasi pemeriksaan tabel faktor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>1/a_{\overline{n}|i} disebut faktor pemulihan modal (capital recovery factor), sedangkan 1/s_{\overline{n}|i} disebut faktor dana pelunasan (sinking fund factor).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: 1/s_{\overline{n}|i} + i = i/[(1+i)^n - 1] + i[(1+i)^n - 1]/[(1+i)^n - 1] = i(1+i)^n/[(1+i)^n - 1] = i/[1 - (1+i)^{-n}] = 1/a_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 10, i = 8%. 1/a_{10|0,08} = 0,149029. 1/s_{10|0,08} + 0,08 = 0,069029 + 0,08 = 0,149029. Untuk pinjaman Rp100.000.000,00, bunga murni Rp8.000.000,00 ditambah setoran sinking fund Rp6.902.948,87 sama dengan angsuran Rp14.902.948,87. Latihan: verifikasi identitas untuk n = 12, i = 1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika tingkat bunga pinjaman dan tingkat bunga dana pelunasan bernilai sama.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual langsung menuju Bab 5 dan Bab 6. Sumber: Kellison (2009), Bab 3 bagian 3.2; Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah arah menuliskan 1/s_{\overline{n}|i} = 1/a_{\overline{n}|i} + i sehingga membuat setoran dana pelunasan tampak lebih besar daripada angsuran pinjaman.</p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi penjumlahan nilai sekarang a_{m+n|i}</h3></summary>
  <p><strong>Catatan:</strong> Memecah anuitas panjang m+n periode menjadi dua segmen berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah faktor nilai sekarang panjang menjadi segmen awal m periode dan segmen lanjut n periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas a_{\overline{m+n}|i} = a_{\overline{m}|i} + v^m · a_{\overline{n}|i}.</li>
    <li>Penggunaan untuk arus kas dengan dua tahap nilai.</li>
    <li>Pengecekan khusus m = 1: a_{\overline{n+1}|i} = v + v·a_{\overline{n}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bilangan bulat positif m dan n, segmen kedua dimulai pada t = m+1 sehingga nilai sekarangnya pada t = m adalah a_{\overline{n}|i} lalu didiskonto v^m ke t = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_{\overline{m+n}|i} = a_{\overline{m}|i} + (1+i)^{-m} · a_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 60, i = 0,5% dipecah menjadi m = 24 dan n = 36. a_{24|0,005} = 22,562866, v^{24} = 0,887186, a_{36|0,005} = 32,871016. Jumlah: 51,725561 = a_{60|0,005} (51,725561). Latihan: pecah a_{12|0,01} menjadi m = 4 dan n = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Diterapkan pada tingkat bunga tetap; perubahan tingkat antar-segmen dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk memecah pembayaran bertingkat di Bab 9. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan segmen kedua a_{\overline{n}|i} dengan faktor diskonto v^m.</p>
  </details>

  <details>
  <summary><h3>D. Dekomposisi penjumlahan nilai akhir s_{m+n|i}</h3></summary>
  <p><strong>Catatan:</strong> Memecah akumulasi m+n periode menjadi segmen awal yang terus mengendap ditambah segmen lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah faktor nilai akhir panjang untuk perhitungan arus kas bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas s_{\overline{m+n}|i} = s_{\overline{m}|i}(1+i)^n + s_{\overline{n}|i}.</li>
    <li>Interpretasi saldo akhir segmen pertama sebagai modal awal segmen kedua.</li>
    <li>Alternatif ekuivalen s_{\overline{m+n}|i} = s_{\overline{m}|i} + (1+i)^m s_{\overline{n}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah m setoran pertama selesai pada t = m, saldonya sebesar s_{\overline{m}|i} berbunga selama n periode berikutnya menjadi s_{\overline{m}|i}(1+i)^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>s_{\overline{m+n}|i} = s_{\overline{m}|i}(1+i)^n + s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: s_{60|0,005} = s_{24|0,005}(1,005)^{36} + s_{36|0,005} = 25,431955 × 1,196681 + 39,336105 = 69,770031, cocok tepat dengan s_{60|0,005} = 69,770031. Latihan: verifikasi dekomposisi s_{10|0,08} dengan m = 4 dan n = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan suku bunga antara segmen m dan n (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 2D dan digunakan pada Bab 9 dan Bab 10. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memajemukkan segmen kedua dengan (1+i)^m atau menjumlahkan s_{\overline{m}|i} + s_{\overline{n}|i} tanpa faktor pertumbuhan.</p>
  </details>

  <details>
  <summary><h3>E. Rekonsiliasi silang semua identitas pada satu titik data</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan seluruh identitas Bab 4 secara terpadu untuk memvalidasi satu paket nilai faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji konsistensi sekumpulan faktor anuitas hasil kalkulator atau tabel melalui tiga identitas sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa 3 identitas: penghubung, resiprokal, dan dekomposisi.</li>
    <li>Deteksi kesalahan entri nilai v atau i pada perhitungan panjang.</li>
    <li>Toleransi pembulatan desimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi numerik tercapai apabila selisih antara ruas kiri dan ruas kanan setiap identitas berada di bawah 10^{-5} untuk faktor berketelitian 6 desimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan berurutan: (1) |s_{\overline{n}|i} - (1+i)^n a_{\overline{n}|i}|, (2) |1/a_{\overline{n}|i} - (1/s_{\overline{n}|i} + i)|, (3) |a_{\overline{m+n}|i} - (a_{\overline{m}|i} + v^m a_{\overline{n}|i})|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji n = 6, i = 5%. a_{6|0,05} = 5,075692, s_{6|0,05} = 6,801913. Cek 1: a·(1,05)^6 = 6,801913 (selisih 0,000000). Cek 2: 1/a = 0,197017 dan 1/s + 0,05 = 0,197017 (selisih 0,000000). Latihan: uji konsistensi pada n = 8, i = 4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian numerik tingkat lanjut untuk titik mengambang IEEE-754.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan melatih ketelitian sebelum masuk inversi parameter di Bab 5-8. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan faktor antara terlalu dini (2 desimal) lalu menyangka identitas aljabar tidak berlaku karena selisih pembulatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menentukan Besar Setoran dari Target Nilai Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah inversi mencari besar pembayaran periodik R apabila target nilai akhir FV, jangka waktu n, dan tingkat bunga i telah ditetapkan.</p>

  <details>
  <summary><h3>A. Rumus setoran dana pelunasan (sinking fund factor)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan FV = R · s_{\overline{n}|i} terhadap R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar setoran periodik tetap untuk mencapai target saldo tertentu pada akhir periode ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk eksplisit R = FV / s_{\overline{n}|i}.</li>
    <li>Makna faktor 1/s_{\overline{n}|i} per 1 satuan target.</li>
    <li>Pembulatan setoran ke atas bila target tidak boleh kurang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besar setoran periodik R untuk menghasilkan FV pada t = n dengan n setoran akhir periode pada bunga efektif i adalah R = FV · [i / ((1+i)^n - 1)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung s_{\overline{n}|i} terlebih dahulu, lalu R = FV / s_{\overline{n}|i}. Verifikasi balik dengan menghitung R · s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target Rp100.000.000,00 dalam 60 bulan dengan bunga efektif 0,5% per bulan. s_{60|0,005} = 69,770031. Maka R = 100.000.000 / 69,770031 = Rp1.433.280,15. Total setoran pokok Rp85.996.809,18 dan bunga terkumpul Rp14.003.190,82. Latihan: hitung R untuk target Rp50.000.000,00 dalam 36 bulan pada i = 0,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak atas bunga tabungan maupun penyesuaian inflasi.</p>
  <h4>Keterkaitan</h4>
  <p>Inversi langsung Subbab 2C; dipakai pada Bab 16. Sumber: Broverman (2017), Bab 2 bagian 2.1.1; Kellison (2009), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi target FV dengan n saja (mengabaikan bunga) sehingga setoran selalu berlebih dari kebutuhan riil.</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh perpanjangan horizon terhadap besar setoran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penurunan kebutuhan setoran R ketika jangka waktu menabung n diperpanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan besar setoran bulanan untuk target yang sama pada beberapa pilihan jangka waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan R pada n = 24, 36, 48, dan 60 bulan.</li>
    <li>Porsi bunga terhadap target seiring bertambahnya n.</li>
    <li>Trade-off waktu menunggu vs beban kas bulanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk FV dan i tetap, R(n) menurun secara konveks terhadap n karena dua faktor sekaligus: pembagian waktu yang lebih lama dan akumulasi bunga majemuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R(n) = FV / s_{\overline{n}|i} untuk setiap kandidat n, lalu bandingkan persentase bunga [FV - n·R(n)] / FV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target FV = Rp60.000.000,00 pada i = 0,5%/bulan. n=24: R = Rp2.359.236,62 (bunga 5,63%). n=36: R = Rp1.525.316,25 (bunga 8,48%). n=48: R = Rp1.109.101,74 (bunga 11,27%). n=60: R = Rp859.968,09 (bunga 14,00%). Latihan: tentukan berapa bulan minimal agar setoran di bawah Rp1.200.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan risiko perubahan suku bunga selama perpanjangan horizon.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Subbab 5A; menyiapkan analisis skenario dana pendidikan di Bab 16. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan waktu menabung selalu memangkas setoran tepat setengahnya.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas setoran terhadap perubahan suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar setoran R harus berubah apabila imbal hasil i meleset dari asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan uji skenario konservatif, dasar, dan optimistis pada perencanaan setoran berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak kenaikan/penurunan suku bunga pada R.</li>
    <li>Selisih kas total sepanjang horizon.</li>
    <li>Margin pengaman dalam perencanaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena s_{\overline{n}|i} naik terhadap i, setoran yang diperlukan R = FV / s_{\overline{n}|i} turun saat i naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ΔR = R(i_uji) - R(i_dasar) dan ΔTotal = n · ΔR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target Rp100.000.000,00 dalam 60 bulan. Pada i = 0,4%/bulan: s_{60|0,004} = 67,6602, R = Rp1.477.974,20. Pada i = 0,5%/bulan: R = Rp1.433.280,15. Pada i = 0,6%/bulan: s_{60|0,006} = 71,9647, R = Rp1.389.569,48. Latihan: hitung selisih total setoran antara i = 0,4% dan i = 0,6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo atau distribusi stokastik suku bunga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 5A-5B dan mendasari Bab 18. Sumber: Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai asumsi imbal hasil optimistis tanpa memeriksa beban tambahan apabila bunga aktual lebih rendah.</p>
  </details>

  <details>
  <summary><h3>D. Dampak pembulatan setoran terhadap kekurangan atau kelebihan saldo</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih saldo akhir ketika setoran R dibulatkan ke kelipatan praktis (misalnya ribuan atau puluh ribuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bahwa pembulatan setoran tetap memenuhi target minimum dan mengukur selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan ke atas vs pembulatan terdekat.</li>
    <li>Rumus selisih saldo ΔFV = (R_bulat - R_eksak) · s_{\overline{n}|i}.</li>
    <li>Penyesuaian setoran terakhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setoran aktual dibulatkan sebesar δR = R_bulat - R_eksak, maka saldo pada t = n bergeser sebesar ΔFV = δR · s_{\overline{n}|i}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_bulat, lalu FV_aktual = R_bulat · s_{\overline{n}|i} dan ΔFV = FV_aktual - FV_target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari Subbab 5A, R_eksak = Rp1.433.280,15. Jika dibulatkan ke bawah menjadi Rp1.430.000,00, FV_aktual = 1.430.000 × 69,770031 = Rp99.771.143,63 (kurang Rp228.856,37). Jika dibulatkan ke atas ke Rp1.440.000,00, FV_aktual = Rp100.468.843,93 (surplus Rp468.843,93). Latihan: hitung selisih jika dibulatkan ke Rp1.435.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembatasan lot instrumen investasi pasar modal.</p>
  <h4>Keterkaitan</h4>
  <p>Pengendalian ketelitian praktis dari Subbab 5A. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan setoran ke bawah lalu terkejut ketika target dana tidak tercapai pada akhir kontrak.</p>
  </details>

  <details>
  <summary><h3>E. Contoh kasus dana pembelian peralatan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh prosedur Bab 5 pada pengadaan mesin usaha berjangka menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan rencana dana pelunasan lengkap mulai dari parameter hingga rekonsiliasi saldo akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan nilai target dikurangi nilai sisa.</li>
    <li>Perhitungan setoran kuartalan.</li>
    <li>Pelaporan total pokok dan bunga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target bersih dana penggantian aset adalah FV = Harga Baru - Nilai Sisa Aset Lama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan FV bersih, hitung n dalam kuartal, i per kuartal, lalu R = FV / s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: usaha percetakan memerlukan mesin baru Rp80.000.000,00 dalam 3 tahun (12 kuartal). Nilai jual mesin lama ditaksir Rp8.000.000,00 sehingga target FV = Rp72.000.000,00. Dengan i = 1,5%/kuartal, s_{12|0,015} = 13,041211 sehingga R = Rp5.520.959,49 per kuartal. Latihan: hitung ulang bila nilai sisa mesin lama hanya Rp5.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung penyusutan akuntansi pajak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan berpasangan dengan aplikasi pinjaman di Bab 6. Sumber: Kellison (2009), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan estimasi nilai sisa aset lama dari target pengadaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Menentukan Besar Angsuran dari Nilai Sekarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas inversi PV = R · a_{\overline{n}|i} untuk mencari angsuran tetap R, pemisahan bunga-pokok periode awal, dan uji kelayakan tenor.</p>

  <details>
  <summary><h3>A. Rumus angsuran pinjaman (capital recovery factor)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan cicilan tetap R dari pokok pinjaman PV, tenor n, dan suku bunga i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar angsuran tetap per periode yang melunasi pinjaman tepat pada periode ke-n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk eksplisit R = PV / a_{\overline{n}|i}.</li>
    <li>Makna faktor 1/a_{\overline{n}|i}.</li>
    <li>Perhitungan total pembayaran dan total bunga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pinjaman awal PV yang dilunasi n angsuran tetap pada akhir setiap periode dengan suku bunga efektif i, besar angsuran adalah R = PV · [i / (1 - (1+i)^{-n})].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R = PV / a_{\overline{n}|i}. Total bayar = nR. Total bunga = nR - PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp60.000.000,00 dengan tenor 36 bulan dan bunga efektif 1% per bulan. a_{36|0,01} = 30,107505, maka R = 60.000.000 / 30,107505 = Rp1.992.858,59. Total bayar = Rp71.742.909,20, total bunga = Rp11.742.909,20. Latihan: hitung angsuran untuk pinjaman Rp25.000.000,00, n = 24, i = 0,8%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup suku bunga mengambang atau biaya administrasi di muka.</p>
  <h4>Keterkaitan</h4>
  <p>Inversi langsung Bab 3; melengkapi Subbab 4B. Sumber: Broverman (2017), Bab 2 bagian 2.1.2; Vaaler dkk. (2019), Bab 3 bagian 3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung cicilan menggunakan bunga flat (PV/n + i·PV) padahal kontrak memakai bunga efektif menurun.</p>
  </details>

  <details>
  <summary><h3>B. Pemisahan komponen bunga dan pokok angsuran pertama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan komposisi awal pembayaran cicilan tetap sebelum saldo menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan porsi bunga dan porsi pengurangan pokok pada periode pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga periode pertama I_1 = i · PV.</li>
    <li>Pokok periode pertama P_1 = R - I_1.</li>
    <li>Sisa saldo setelah bayar pertama B_1 = PV - P_1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada anuitas biasa, pembayaran pertama sepenuhnya harus menutup bunga berjalan i·PV agar saldo tidak bertambah; sisa kelebihannya mengurangi pokok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>I_1 = i · PV; P_1 = R - i · PV = PV / s_{\overline{n}|i}; B_1 = PV - P_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari pinjaman Rp60.000.000,00 (n = 36, i = 1%), R = Rp1.992.858,59. I_1 = 0,01 × 60.000.000 = Rp600.000,00. P_1 = Rp1.392.858,59 (cek identitas PV/s_{36|0,01} = Rp1.392.858,59). Sisa saldo B_1 = Rp58.607.141,41. Latihan: hitung I_2 dan P_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau periode awal; tabel amortisasi penuh multi-tahun dibahas pada buku amortisasi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung identitas resiprokal Subbab 4B. Sumber: Kellison (2009), Bab 3 bagian 3.2; Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi total bunga merata ke setiap bulan seakan porsi bunga periode pertama sama dengan periode terakhir.</p>
  </details>

  <details>
  <summary><h3>C. Batas bawah angsuran terhadap bunga murni i·PV</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa angsuran selalu melampaui bunga periodik i·PV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bahwa besar angsuran R > i·PV agar pinjaman berkurang setiap periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa R = i·PV membuat pokok tidak pernah lunas.</li>
    <li>Kondisi amortisasi negatif saat R < i·PV.</li>
    <li>Selisih R - i·PV = PV / s_{\overline{n}|i} > 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah absolut agar saldo pinjaman dapat turun menuju nol pada periode ke-n berhingga adalah R > i · PV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kelayakan: hitung R_min = i · PV. Pastikan R > R_min sebelum menyimpulkan bahwa suatu skema cicilan mampu melunasi utang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: utang Rp100.000.000,00 dengan bunga 1%/bulan memiliki bunga murni R_min = Rp1.000.000,00. Jika peminjam hanya membayar Rp900.000,00 per bulan, saldo justru membengkak Rp100.000,00 pada bulan pertama menjadi Rp100.100.000,00. Latihan: tentukan batas bawah pembayaran untuk utang Rp45.000.000,00 dengan bunga 0,8%/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas restrukturisasi pinjaman bermasalah.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat mutlak bagi eksistensi solusi logaritma n di Bab 7. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan cicilan bulanan terlalu kecil tanpa memeriksa apakah cukup menutup bunga bulan pertama.</p>
  </details>

  <details>
  <summary><h3>D. Dampak perpanjangan tenor terhadap cicilan vs total bunga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penurunan beban bulanan dengan lonjakan total bunga saat tenor diperpanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai trade-off finansial antara angsuran bulanan rendah dan total biaya bunga tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan R dan total bunga untuk n = 12, 24, 36, 60 bulan.</li>
    <li>Rasio bunga terhadap pokok pinjaman.</li>
    <li>Kriteria pengambilan keputusan likuiditas vs biaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika n membesar untuk PV dan i tetap, R(n) turun tetapi total bunga I(n) = n·R(n) - PV selalu meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap tenor kandidat n, hitung R = PV / a_{\overline{n}|i} dan I = nR - PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PV = Rp60.000.000,00, i = 1%/bulan. n=12: R = Rp5.330.927,32, total bunga Rp3.971.127,85. n=36: R = Rp1.992.858,59, total bunga Rp11.742.909,20. n=60: R = Rp1.334.666,86, total bunga Rp20.080.011,67. Latihan: hitung selisih total bunga antara tenor 24 dan 48 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan nilai waktu uang atas selisih arus kas untuk investasi alternatif.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan analisis horizon tabungan pada Subbab 5B. Sumber: Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tenor terpanjang semata-mata berdasarkan cicilan terkecil tanpa menghitung lonjakan total bunga.</p>
  </details>

  <details>
  <summary><h3>E. Contoh perbandingan penawaran kredit konsumtif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua tawaran pinjaman dengan tenor dan suku bunga berbeda menggunakan angsuran efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua skema pinjaman secara adil berdasarkan besar angsuran R dan total beban bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi tingkat bunga ke periode yang sama.</li>
    <li>Perbandingan R bulanan dan total bunga.</li>
    <li>Penyusunan rekomendasi singkat berbasis angka.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua tawaran pinjaman dibandingkan pada pokok bersih PV yang sama setelah keduanya menggunakan basis tingkat bunga efektif bulanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_A = PV / a_{\overline{n_A}|i_A} dan R_B = PV / a_{\overline{n_B}|i_B}, lalu bandingkan I_A = n_A R_A - PV dengan I_B = n_B R_B - PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp50.000.000,00. Opsi A: n = 24 bulan, i = 0,8%/bulan → R_A = Rp2.298.026,25, bunga = Rp5.152.630,08. Opsi B: n = 36 bulan, i = 0,7%/bulan → R_B = Rp1.576.061,06, bunga = Rp6.738.198,02. Opsi B lebih ringan per bulan namun total bunganya lebih tinggi Rp1.585.567,94. Latihan: hitung ulang jika Opsi B berjangka 24 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya admin atau asuransi jiwa kredit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan pencarian jumlah periode di Bab 7. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih opsi hanya karena angka suku bunga lebih kecil tanpa memperhitungkan panjang tenor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menentukan Jumlah Periode Pembayaran (n)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus logaritma untuk menghitung jumlah periode n dari FV atau PV, syarat kelayakan pembayaran, serta penyesuaian pembayaran terakhir bila n tidak bulat.</p>

  <details>
  <summary><h3>A. Mencari n dari target nilai akhir (FV dan R)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan FV = R · s_{\overline{n}|i} terhadap n menggunakan logaritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah periode setoran yang diperlukan untuk mencapai target dana akhir tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi suku (1+i)^n = 1 + (FV · i) / R.</li>
    <li>Penerapan logaritma natural atau basis 10.</li>
    <li>Interpretasi hasil n non-bulat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk FV > 0, R > 0, dan i > 0, solusi kontinu n selalu ada dan unik karena (1+i)^n tumbuh tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n = ln(1 + FV · i / R) / ln(1 + i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menabung Rp2.000.000,00 per akhir bulan (i = 0,5%/bulan) untuk mencapai FV = Rp100.000.000,00. n = ln(1 + 500.000/2.000.000) / ln(1,005) = ln(1,25) / ln(1,005) = 44,7402 bulan (dibulatkan ke atas menjadi 45 bulan). Saldo tepat setelah setoran ke-44 adalah Rp98.157.540,60. Latihan: hitung n untuk target Rp60.000.000,00 dengan R = Rp1.500.000,00, i = 0,5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak bunga atau kenaikan setoran berkala.</p>
  <h4>Keterkaitan</h4>
  <p>Inversi kedua Bab 2 setelah Bab 5. Sumber: Kellison (2009), Bab 3 bagian 3.6; Vaaler dkk. (2019), Bab 3 bagian 3.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma dari FV/R saja tanpa mengalikan i terlebih dahulu pada persamaan.</p>
  </details>

  <details>
  <summary><h3>B. Mencari n dari nilai sekarang (PV dan R)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan PV = R · a_{\overline{n}|i} terhadap n menggunakan logaritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung berapa kali angsuran R dibutuhkan untuk melunasi pinjaman sebesar PV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi v^n = 1 - (PV · i) / R.</li>
    <li>Penarikan logaritma dengan tanda negatif.</li>
    <li>Makna praktis nilai n desimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi real n pada pelunasan pinjaman hanya ada apabila 1 - (PV·i)/R > 0, yaitu R > i·PV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n = -ln(1 - PV · i / R) / ln(1 + i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp50.000.000,00 dengan bunga 1%/bulan dicicil Rp2.500.000,00/bulan. Argumen log = 1 - 500.000/2.500.000 = 0,80. Maka n = -ln(0,80)/ln(1,01) = 22,4257 bulan (antara 22 dan 23 bulan). Latihan: hitung n untuk PV = Rp40.000.000,00, R = Rp2.000.000,00, i = 1%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan ulang tenor atau denda pelunasan dini.</p>
  <h4>Keterkaitan</h4>
  <p>Inversi kedua Bab 3; menggunakan syarat batas dari Subbab 6C. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus di depan ln(1 - PV·i/R) sehingga menghasilkan nilai n negatif.</p>
  </details>

  <details>
  <summary><h3>C. Pemeriksaan syarat kelayakan R > i·PV</h3></summary>
  <p><strong>Catatan:</strong> Menangani kondisi domain logaritma ketika cicilan terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi sejak awal kasus pinjaman yang tidak akan pernah lunas karena R ≤ i·PV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi batas R = i·PV menghasilkan argumen log nol (n → ∞).</li>
    <li>Kondisi R < i·PV menghasilkan argumen log negatif (tidak ada solusi real).</li>
    <li>Rekomendasi besaran kenaikan angsuran minimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat domain wajib sebelum menghitung n pada persamaan nilai sekarang adalah R > i · PV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan: hitung margin Δ = R - i · PV. Jika Δ ≤ 0, hentikan perhitungan n dan laporkan bahwa angsuran tidak cukup untuk melunasi pokok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PV = Rp100.000.000,00 dan i = 1%/bulan memberi i·PV = Rp1.000.000,00. Pada R = Rp1.000.000,00 pinjaman berubah menjadi pembayaran bunga terus-menerus tanpa melunasi pokok (Δ = 0). Latihan: tentukan nilai R minimal bilangan bulat ratusan ribu agar pinjaman Rp75.000.000,00 (i = 0,8%/bulan) dapat lunas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembayaran bunga abadi (R = i·PV) sebagai perpetuitas dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Subbab 6C sebagai penjaga galat sebelum Subbab 7B. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan tombol kalkulator untuk ln(angka negatif) tanpa memeriksa apakah R melampaui bunga bulan pertama.</p>
  </details>

  <details>
  <summary><h3>D. Penyesuaian pembayaran terakhir lebih kecil (drop payment)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembayaran penutup pecahan pada periode ke-(k+1) setelah k angsuran penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan besar drop payment tepat pada t = k + 1 sehingga saldo utang menjadi nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan bagian bulat k = ⌊n⌋.</li>
    <li>Menghitung sisa pokok B_k setelah k angsuran penuh.</li>
    <li>Menambahkan bunga 1 periode pada sisa pokok: X_drop = B_k (1+i).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Drop payment adalah pembayaran tambahan lebih kecil dari R pada satu periode setelah k pembayaran penuh (t = k + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>B_k = PV(1+i)^k - R · s_{\overline{k}|i}; X_drop = B_k · (1+i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan Subbab 7B (PV = Rp50.000.000,00, R = Rp2.500.000,00, i = 1%, n = 22,4257), maka k = 22. Sisa saldo setelah bulan ke-22: B_{22} = Rp1.056.828,05. Drop payment pada bulan ke-23: X_drop = Rp1.056.828,05 × 1,01 = Rp1.067.396,33 (< R). Latihan: verifikasi bahwa X_drop + R·a_{22|0,01} pada t = 0 tepat sama dengan Rp50.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya penalti pelunasan akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung hasil n desimal dari Subbab 7B. Sumber: Kellison (2009), Bab 3 bagian 3.6; Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar sisa saldo B_k saja di t = k+1 tanpa menambahkan bunga 1 periode terakhir.</p>
  </details>

  <details>
  <summary><h3>E. Penyesuaian pembayaran terakhir lebih besar (balloon payment)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembayaran penutup yang diperbesar pada periode ke-k agar pinjaman selesai tepat di t = k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan besar balloon payment tepat pada t = k sebagai alternatif dari drop payment.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan waktu lunas: balloon di t = k vs drop di t = k + 1.</li>
    <li>Rumus balloon payment total = [PV(1+i)^{k-1} - R·s_{\overline{k-1}|i}](1+i).</li>
    <li>Perbandingan total uang keluar antara drop dan balloon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Balloon payment adalah pembayaran tunggal pada t = k yang nilainya lebih besar dari R (gabungan R terakhir dan sisa pokok).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>B_{k-1} = PV(1+i)^{k-1} - R · s_{\overline{k-1}|i}; X_balloon = B_{k-1} · (1+i) = R + B_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan kasus Subbab 7D dengan k = 22. Balloon payment total pada bulan ke-22 adalah R + B_{22} = 2.500.000 + Rp1.056.828,05 = Rp3.556.828,05. Total dibayar (balloon): Rp56.056.828,05, lebih hemat dibanding skema drop Rp56.067.396,33 karena berhenti 1 bulan lebih cepat. Latihan: hitung selisih kedua total pembayaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembiayaan ulang (refinancing) saldo balloon.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 7D dalam menangani n tidak bulat. Sumber: Kellison (2009), Bab 3 bagian 3.6; Vaaler dkk. (2019), Bab 3 bagian 3.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan balloon payment dengan B_k saja tanpa menambahkan angsuran reguler ke-k sebesar R.</p>
  </details>

  <details>
  <summary><h3>F. Menentukan lama menabung dengan tambahan setoran tetap</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan saldo awal P_0 > 0 dengan setoran berkala R dalam pencarian jumlah periode n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu pencapaian target FV bila penabung sudah memiliki modal awal P_0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan nilai FV = P_0(1+i)^n + R·s_{\overline{n}|i}.</li>
    <li>Isolasi (1+i)^n = (FV + R/i) / (P_0 + R/i).</li>
    <li>Uji khusus saat P_0 = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan modal awal P_0 di t = 0 dan setoran R di akhir tiap periode, kedua arus digabungkan pada t = n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n = ln[(FV + R/i) / (P_0 + R/i)] / ln(1 + i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modal awal P_0 = Rp20.000.000,00, setoran R = Rp2.000.000,00/bulan, i = 0,5%/bulan, target FV = Rp100.000.000,00. R/i = Rp400.000.000,00. Maka n = ln(500.000.000 / 420.000.000) / ln(1,005) = 34,9578 bulan. Latihan: cek rumus kembali bila P_0 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan modal awal dan setoran berkala menikmati suku bunga i yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi jembatan menuju pencarian suku bunga i di Bab 8. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung n hanya dari (FV - P_0) / R sehingga mengabaikan bunga atas modal awal maupun setoran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Menentukan Tingkat Bunga Tersirat (i)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencarian suku bunga efektif tersirat i ketika PV (atau FV), R, dan n diketahui menggunakan pengurungan interval, interpolasi linear, dan iterasi Newton-Raphson.</p>

  <details>
  <summary><h3>A. Mengapa i tidak memiliki rumus tertutup untuk n ≥ 3</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat polinomial derajat n pada persamaan faktor anuitas terhadap i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan perlunya metode numerik saat mencari tingkat bunga efektif tersirat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan polinomial dari a_{\overline{n}|i} = k.</li>
    <li>Keunikan akar positif (aturan tanda Descartes).</li>
    <li>Perlunya metode pengurungan dan iterasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai rasio k = PV/R (atau k = FV/R) mendefinisikan persamaan implisit a_{\overline{n}|i} = k yang untuk n ≥ 3 tidak diselesaikan dengan aljabar elementer sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah awal: hitung nilai rasio k = PV / R. Pastikan 0 < k < n (untuk PV) atau k > n (untuk FV) agar terdapat akar positif i > 0 yang unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PV = Rp10.000.000,00, R = Rp2.400.000,00, n = 5 memberi k = 4,166667. Karena 0 < 4,166667 < 5, dijamin ada satu suku bunga positif i > 0 yang unik. Latihan: periksa apakah ada solusi i > 0 bila PV = Rp12.000.000,00, R = Rp2.000.000,00, n = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Galois maupun analisis akar kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi inversi R (Bab 5-6) dan n (Bab 7). Sumber: Kellison (2009), Bab 3 bagian 3.7; Vaaler dkk. (2019), Bab 3 bagian 3.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengisolasi i dari rumus [1 - (1+i)^{-n}]/i dengan logaritma padahal i muncul baik di basis pangkat maupun penyebut.</p>
  </details>

  <details>
  <summary><h3>B. Pengurungan interval (bracketing) akar suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Mencari dua nilai uji i_1 < i_2 yang mengapit target faktor k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas bawah dan batas atas yang sempit bagi suku bunga tersirat i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanfaatkan sifat monoton turun a_{\overline{n}|i} terhadap i.</li>
    <li>Memanfaatkan sifat monoton naik s_{\overline{n}|i} terhadap i.</li>
    <li>Memilih lebar interval Δi ≤ 1% untuk akurasi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval [i_1, i_2] mengapit solusi PV jika a_{\overline{n}|i_1} ≥ k ≥ a_{\overline{n}|i_2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua nilai tebakan berurutan; persempit interval dengan membagi dua (bisection) bila selisih masih lebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target a_{5|i} = 4,166667. Pada i = 6%: a_{5|0,06} = 4,212364 (> target). Pada i = 7%: a_{5|0,07} = 4,100197 (< target). Jadi 6% < i < 7%. Latihan: apit akar untuk target s_{6|i} = 7,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk suku bunga efektif konstan pada satu arus kas anuitas biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input wajib bagi interpolasi linear Subbab 8C. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik arah menaikkan i ketika a_{\overline{n}|i} masih terlalu kecil dari target.</p>
  </details>

  <details>
  <summary><h3>C. Interpolasi linear dari dua nilai uji</h3></summary>
  <p><strong>Catatan:</strong> Menaksir nilai i di antara i_1 dan i_2 dengan garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran suku bunga tersirat menggunakan interpolasi linear dan menilai arah biasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus interpolasi linear untuk a_{\overline{n}|i}.</li>
    <li>Efek konveksitas: interpolasi pada kurva a_{\overline{n}|i} sedikit melebihi nilai eksak.</li>
    <li>Validasi residu |a_{\overline{n}|i_taksir} - k|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi linear mendekati kurva faktor di antara [i_1, i_2] dengan segmen lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>i ≈ i_1 + [(a_{\overline{n}|i_1} - k) / (a_{\overline{n}|i_1} - a_{\overline{n}|i_2})] · (i_2 - i_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan Subbab 8B, i ≈ 0,06 + (4,212364 - 4,166667) / (4,212364 - 4,100197) × 0,01 = 6,4074%. Cek residu: a_{5|0,064074} = 4,166085. Latihan: lakukan interpolasi ulang memakai interval [6,2%, 6,6%].</p>
  <h4>Batas Cakupan</h4>
  <p>Akurasi menurun jika lebar interval i_2 - i_1 terlalu besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 8B dan mendahului metode Newton-Raphson Subbab 8D. Sumber: Kellison (2009), Bab 3 bagian 3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perbandingan (k - a_1) tanpa memperhatikan urutan tanda sehingga hasil jatuh di luar [i_1, i_2].</p>
  </details>

  <details>
  <summary><h3>D. Iterasi Newton-Raphson untuk ketelitian tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat konvergensi pencarian i dengan memanfaatkan turunan analitik f'(i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan 2-3 langkah Newton-Raphson untuk memperoleh i hingga ketelitian 5 desimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi f(i) = a_{\overline{n}|i} - k.</li>
    <li>Turunan f'(i) = [n·i·(1+i)^{-(n+1)} - (1 - (1+i)^{-n})] / i^2.</li>
    <li>Kriteria berhenti |i_{t+1} - i_t| < 10^{-6}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Newton-Raphson memperbarui tebakan akar melalui i_{t+1} = i_t - f(i_t)/f'(i_t).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari i_0 (hasil interpolasi atau titik tengah bracket), evaluasi f(i_t) dan f'(i_t), lalu perbarui hingga konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target a_{5|i} = 4,166667. Mulai i_0 = 0,065000, iterasi Newton-Raphson konvergen cepat ke i = 6,40224% (a_{5|i} = 4,166667, residu < 10^{-6}). Latihan: bandingkan jumlah iterasi bila i_0 dipilih 0,04 vs 0,065.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode numerik untuk arus kas tak teratur dengan banyak perubahan tanda (IRR ganda).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan taksiran Subbab 8C. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.10; Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada turunan f'(i) sehingga iterasi menjauh dari akar.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi satuan suku bunga tersirat dan perbandingan nominal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tingkat bunga hasil inversi dinyatakan jelas dalam satuan per periode dan efektif tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi tingkat bunga efektif per periode hasil pencarian ke tingkat tahunan yang sebanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan i mengikuti satuan periode pembayaran R.</li>
    <li>Konversi ke efektif tahunan i_eff = (1 + i)^m - 1 (rujuk Buku 03).</li>
    <li>Perbedaan bunga tersirat vs klaim bunga flat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat bunga efektif tersirat selalu mengacu pada jarak antar-pembayaran; untuk pelaporan tahunan gunakan i_eff = (1+i)^m - 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika i per bulan, maka bunga nominal tahunan m=12 adalah j^(12) = 12·i dan efektif tahunan adalah (1+i)^{12} - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cicilan bulanan menghasilkan i = 1,00% per bulan → nominal 12,00% per tahun (m=12), efektif tahunan (1,01)^{12} - 1 = 12,68% per tahun. Latihan: nyatakan suku bunga tersirat 6,402% per semester ke efektif tahunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi mendalam antar-tingkat bunga dibahas penuh di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyelaraskan kembali dengan Subbab 1C. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan i bulanan 1,2% seolah-olah 1,2% per tahun atau mengalikannya 12 lalu menyebutnya bunga efektif tahunan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Anuitas Biasa dengan Perubahan Pembayaran atau Setoran Tambahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani arus kas anuitas biasa yang disisipi satu setoran tambahan (top-up) atau terbagi dalam dua tahap besar pembayaran yang tetap.</p>

  <details>
  <summary><h3>A. Nilai akhir dengan satu setoran tambahan (top-up)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan arus anuitas biasa dengan satu arus kas tunggal ekstra pada t = k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung saldo akhir ketika ada tambahan dana sekaligus di tengah masa tabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan arus kas seragam dan arus kas tunggal X di t = k.</li>
    <li>Lama pertumbuhan setoran tambahan sebesar n - k periode.</li>
    <li>Penjumlahan langsung di tanggal fokus t = n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan setoran rutin R (t = 1..n) dan tambahan X di t = k (0 ≤ k ≤ n), nilai akhir total adalah FV = R·s_{\overline{n}|i} + X·(1+i)^{n-k}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung FV_anuitas = R·s_{\overline{n}|i}, lalu tambahkan X·(1+i)^{n-k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setoran Rp1.000.000,00/bulan selama 12 bulan (i = 1%/bulan) ditambah bonus Rp5.000.000,00 tepat pada akhir bulan ke-6 (k = 6). FV = 1.000.000 × 12,682503 + 5.000.000 × (1,01)^6 = Rp17.990.103,77. Latihan: hitung ulang jika bonus masuk di t = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bonus tahunan berulang dengan pola berbeda (dicakup oleh dekomposisi arus kas umum).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 2C dengan uang tunggal Buku 01. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memajemukkan setoran tambahan X di t = k selama k periode alih-alih sisa waktu n - k.</p>
  </details>

  <details>
  <summary><h3>B. Nilai akhir dua tahap pembayaran tetap (piecewise level)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung akumulasi saat besar setoran berubah dari R_1 menjadi R_2 setelah periode ke-m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir anuitas dua tahap dengan dua cara ekuivalen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode segmen terpisah: R_1·s_{\overline{m}|i}(1+i)^{n-m} + R_2·s_{\overline{n-m}|i}.</li>
    <li>Metode lapisan (layering): R_1·s_{\overline{n}|i} + (R_2 - R_1)·s_{\overline{n-m}|i}.</li>
    <li>Rekonsiliasi kedua metode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus kas dua tahap memiliki R_1 pada t = 1..m dan R_2 pada t = m+1..n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>FV = R_1·s_{\overline{m}|i}(1+i)^{n-m} + R_2·s_{\overline{n-m}|i} = R_1·s_{\overline{n}|i} + (R_2 - R_1)·s_{\overline{n-m}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = Rp1.000.000,00 (bulan 1-12), R_2 = Rp1.500.000,00 (bulan 13-24), i = 1%/bulan. FV = 1.000.000·s_{12|0,01}·(1,01)^{12} + 1.500.000·s_{12|0,01} = Rp33.314.716,36. Cek layering: 1.000.000·s_{24|0,01} + 500.000·s_{12|0,01} = Rp33.314.716,36. Latihan: ubah R_2 menjadi Rp800.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembayaran yang naik persentase tetap atau selisih tetap setiap periode dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dekomposisi Subbab 4D. Sumber: Broverman (2017), Bab 2 bagian 2.1.1; Vaaler dkk. (2019), Bab 3 bagian 3.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memajemukkan akumulasi tahap pertama selama n - m periode saat tahap kedua berlangsung.</p>
  </details>

  <details>
  <summary><h3>C. Nilai sekarang dua tahap pembayaran tetap</h3></summary>
  <p><strong>Catatan:</strong> Mendiskonto kontrak dengan dua tingkat cicilan berbeda ke tanggal t = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan PV dari kontrak cicilan bertahap (step-up atau step-down terbatas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode segmen: R_1·a_{\overline{m}|i} + R_2·v^m·a_{\overline{n-m}|i}.</li>
    <li>Metode lapisan: R_1·a_{\overline{n}|i} + (R_2 - R_1)·v^m·a_{\overline{n-m}|i}.</li>
    <li>Penggunaan untuk evaluasi kontrak jasa bertahap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tahap kedua dimulai pada t = m+1 sehingga nilai sekarang tahap kedua berada di t = m lalu didiskonto v^m ke t = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV = R_1·a_{\overline{m}|i} + R_2·(1+i)^{-m}·a_{\overline{n-m}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_1 = Rp2.000.000,00 (bulan 1-12), R_2 = Rp3.000.000,00 (bulan 13-24), i = 1%/bulan. PV = 2.000.000·a_{12|0,01} + 3.000.000·a_{12|0,01}·(1,01)^{-12} = Rp52.475.084,30. Latihan: verifikasi dengan metode lapisan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan suku bunga (lihat Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dekomposisi Subbab 4C. Sumber: Kellison (2009), Bab 3; Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendiskonto R_2·a_{\overline{n-m}|i} dengan v^{m+1} sehingga menggeser pembayaran pertama tahap dua ke t = m+2.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan besar pembayaran tahap kedua dari target saldo</h3></summary>
  <p><strong>Catatan:</strong> Mencari R_2 yang diperlukan bila setoran tahap pertama sudah berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan setoran sisa periode ketika kemampuan menabung berubah di tengah jalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung kontribusi terakumulasi dari tahap pertama.</li>
    <li>Menentukan sisa target FV_sisa = FV - FV_1.</li>
    <li>Menghitung R_2 = FV_sisa / s_{\overline{n-m}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekurangan target bersih setelah memperhitungkan saldo tahap pertama adalah FV_sisa = FV - R_1·s_{\overline{m}|i}(1+i)^{n-m}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_2 = [FV - R_1·s_{\overline{m}|i}(1+i)^{n-m}] / s_{\overline{n-m}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target Rp50.000.000,00 dalam 24 bulan (i = 1%/bulan). Tahun pertama R_1 = Rp1.000.000,00 → kontribusi di t=24 sebesar Rp14.290.961,84. Sisa target Rp35.709.038,16, maka R_2 = Rp2.815.614,40. Latihan: hitung ulang jika target Rp40.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan penalti perubahan jadwal kontrak.</p>
  <h4>Keterkaitan</h4>
  <p>Gabungan Subbab 5A dan 9B. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengurangkan m·R_1 dari target tanpa memperhitungkan bunga yang dihasilkan selama n - m periode sisa.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi silang metode segmen vs layering</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada kesalahan pemindahan tanggal fokus dengan menghitung melalui dua rute independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan akurasi jawaban soal anuitas bertahap melalui dua dekomposisi berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan hasil akhir kedua metode hingga selisih < Rp1,00.</li>
    <li>Kapan metode layering lebih cepat (lebih dari 2 tahap).</li>
    <li>Pencatatan asumsi tiap segmen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode segmen memotong secara vertikal berdasarkan waktu, sedangkan metode layering memotong secara horizontal berdasarkan besaran pembayaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek |FV_segmen - FV_layering| < 0,01.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari Subbab 9B, FV_segmen = Rp33.314.716,36 dan FV_layering = Rp33.314.716,36, selisih tepat Rp0,00. Latihan: uji kesetaraan kedua metode untuk PV Subbab 9C.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila suku bunga tetap di seluruh horizon.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum masuk variasi tingkat bunga di Bab 10. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan indeks s_{\overline{m}|i} alih-alih s_{\overline{n-m}|i} pada selisih lapisan (R_2 - R_1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Anuitas Biasa pada Suku Bunga Berubah per Subperiode</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas perhitungan nilai akhir dan nilai sekarang ke kondisi ketika tingkat bunga berubah di tengah jangka waktu kontrak (dua rezim i_1 dan i_2).</p>

  <details>
  <summary><h3>A. Nilai akhir dengan dua rezim suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung akumulasi ketika tingkat bunga berpindah dari i_1 menjadi i_2 setelah periode ke-m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung FV anuitas biasa saat suku bunga berganti di tengah masa menabung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: R·s_{\overline{m}|i_1} dimajemukkan dengan i_2 selama n - m periode.</li>
    <li>Tahap 2: R·s_{\overline{n-m}|i_2}.</li>
    <li>Penjumlahan pada t = n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bunga i_1 pada selang [0, m] dan i_2 pada selang [m, n], saldo pada t = m tumbuh mengikuti (1+i_2)^{n-m}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>FV = R · [s_{\overline{m}|i_1}(1+i_2)^{n-m} + s_{\overline{n-m}|i_2}].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = Rp1.000.000,00, n = 12 bulan, i_1 = 1%/bulan (bulan 1-6), i_2 = 1,5%/bulan (bulan 7-12). FV = 1.000.000 × [s_{6|0,01}(1,015)^6 + s_{6|0,015}] = Rp12.956.430,36. Latihan: hitung ulang jika urutan bunga dibalik (1,5% dulu baru 1%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model suku bunga stokastik atau kurva imbal hasil spot/forward (Bab 10 Kellison).</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung Bab 2 dan Bab 9. Sumber: Broverman (2017), Bab 2 bagian 2.1.1; Vaaler dkk. (2019), Bab 3 bagian 3.12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memajemukkan saldo tahap pertama memakai i_1 selama n - m periode padahal bunga sudah berubah ke i_2.</p>
  </details>

  <details>
  <summary><h3>B. Nilai sekarang dengan dua rezim suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Mendiskonto setiap segmen pembayaran melalui suku bunga yang tepat berlaku di tiap selang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan PV anuitas biasa ketika suku bunga diskon berganti pada t = m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen 1 (t = 1..m) didiskonto dengan i_1.</li>
    <li>Segmen 2 (t = m+1..n) didiskonto ke t = m dengan i_2 lalu ke t = 0 dengan i_1.</li>
    <li>Pentingnya faktor v_1^m sebagai penghubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor diskonto dari t = n ke t = 0 adalah v_1^m · v_2^{n-m}, sehingga segmen kedua memakai (1+i_1)^{-m} · a_{\overline{n-m}|i_2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV = R · [a_{\overline{m}|i_1} + (1+i_1)^{-m} · a_{\overline{n-m}|i_2}].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = Rp1.000.000,00, n = 12, i_1 = 1% (bulan 1-6), i_2 = 1,5% (bulan 7-12). PV = 1.000.000 × [a_{6|0,01} + (1,01)^{-6} a_{6|0,015}] = Rp11.162.484,50. Latihan: cek bahwa PV × (1,01)^6 × (1,015)^6 tepat sama dengan FV Subbab 10A.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada perubahan diskret tetap (bukan gaya bunga kontinu berubah-ubah).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab 10A dan memanfaatkan dekomposisi Subbab 4C. Sumber: Broverman (2017), Bab 2 bagian 2.1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendiskonto segmen kedua ke t = 0 menggunakan (1+i_2)^{-m} alih-alih (1+i_1)^{-m}.</p>
  </details>

  <details>
  <summary><h3>C. Uji perbandingan terhadap rata-rata aritmetika suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa rata-rata sederhana (i_1 + i_2)/2 tidak menggantikan perhitungan dua rezim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan besar penyimpangan yang terjadi bila suku bunga berubah dirata-ratakan secara naif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih FV rezim aktual vs FV suku bunga rata-rata.</li>
    <li>Pengaruh urutan suku bunga (naik vs turun) pada tabungan.</li>
    <li>Kapan efek urutan paling besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabungan berkala, suku bunga yang lebih tinggi di akhir periode menghasilkan saldo lebih besar karena mengenai pokok yang sudah terakumulasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ΔFV = FV_aktual - R·s_{\overline{n}|\bar{i}} dengan \bar{i} = (i_1 + i_2)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari Subbab 10A, rata-rata sederhana adalah 1,25%/bulan → FV_avg = Rp12.860.361,42, berbeda Rp96.068,94 dari FV aktual (Rp12.956.430,36). Latihan: bandingkan FV ketika rezim 1,5% terjadi di awal (bulan 1-6) lalu 1% di akhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi tingkat bunga rata-rata geometrik umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pemahaman Subbab 10A-10B. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata (i_1 + i_2)/2 begitu saja padahal saldo pada paruh kedua jauh lebih besar daripada paruh pertama.</p>
  </details>

  <details>
  <summary><h3>D. Identitas penghubung PV dan FV pada bunga berubah</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi nilai sekarang dan akhir melalui faktor akumulasi majemuk gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan PV ke FV pada kontrak multi-rezim menggunakan faktor akumulasi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor pertumbuhan gabungan a(n) = (1+i_1)^m (1+i_2)^{n-m}.</li>
    <li>Uji kesetaraan FV = PV · a(n).</li>
    <li>Penerapan untuk audit perhitungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan FV = PV · (1+i_1)^m (1+i_2)^{n-m} tetap berlaku persis untuk arus kas apa pun di sepanjang [0, n].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek |FV - PV · (1+i_1)^m (1+i_2)^{n-m}| < 0,01.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PV Subbab 10B = Rp11.162.484,50. Dikalikan (1,01)^6 × (1,015)^6 = 1,160712 menghasilkan Rp12.956.430,36, cocok tepat dengan FV Subbab 10A (Rp12.956.430,36). Latihan: lakukan uji serupa untuk n = 10 dengan perubahan di t = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan suku bunga yang bersifat acak.</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi Subbab 4A untuk dua rezim bunga. Sumber: Kellison (2009), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor (1+i_1)^n atau (1+i_2)^n tunggal untuk memindahkan PV ke t = n.</p>
  </details>

  <details>
  <summary><h3>E. Penyesuaian setoran R pada paruh kedua setelah bunga turun</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kenaikan setoran yang dibutuhkan agar target FV tetap tercapai ketika bunga turun di t = m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merevisi rencana tabungan apabila terjadi penurunan suku bunga di tengah jalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung saldo aktual tepat di t = m.</li>
    <li>Memajemukkan saldo t = m ke t = n dengan i_2 baru.</li>
    <li>Menentukan R_2 = [FV - B_m(1+i_2)^{n-m}] / s_{\overline{n-m}|i_2}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo pada t = m adalah B_m = R_1·s_{\overline{m}|i_1}. Sisa target pada t = n harus ditutup oleh setoran R_2 pada tingkat bunga i_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_2 = [FV - B_m(1+i_2)^{n-m}] / s_{\overline{n-m}|i_2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target Rp100.000.000,00 dalam 24 bulan dengan i_1 = 0,6%/bulan dan R_1 = Rp3.886.330,23. Di bulan ke-12 bunga turun ke i_2 = 0,4%/bulan. B_{12} = Rp48.206.148,75. Setoran baru R_2 = Rp4.029.195,56. Latihan: hitung selisih R_2 - R_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya satu kali penyesuaian bunga pada tanggal m.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan sintesis Bab 5, 9, dan 10. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang setoran dari nol menggunakan i_2 selama 24 bulan penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Anuitas Biasa dengan Frekuensi Pembayaran Berbeda dari Konversi Bunga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas anuitas umum (general annuity-immediate), yaitu saat frekuensi pembayaran p kali per periode bunga tidak sama dengan frekuensi konversi bunga m.</p>

  <details>
  <summary><h3>A. Konsep dan notasi p-thly annuity-immediate</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti pembayaran 1/p pada setiap akhir 1/p tahun selama n tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan notasi aktuaria a_{\overline{n}|i}^{(p)} dan s_{\overline{n}|i}^{(p)} beserta besar pembayaran total tahunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total banyaknya pembayaran adalah n·p kali.</li>
    <li>Besar tiap pembayaran adalah 1/p (bukan 1) pada notasi standar.</li>
    <li>Total pembayaran per tahun tetap 1 satuan uang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simbol a_{\overline{n}|i}^{(p)} menyatakan nilai sekarang pada tingkat bunga efektif tahunan i dari n·p pembayaran masing-masing sebesar 1/p yang dibayar pada t = 1/p, 2/p, ..., n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pembayaran aktual sebesar K setiap 1/p tahun (total per tahun R = p·K), PV = (p·K) · a_{\overline{n}|i}^{(p)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran Rp1.000.000,00 tiap akhir bulan selama 3 tahun berarti p = 12, n = 3, total pembayaran per tahun R = Rp12.000.000,00 (sehingga K = R/12 = Rp1.000.000,00). Latihan: nyatakan pembayaran Rp2.500.000,00 tiap akhir kuartal selama 5 tahun dalam notasi R dan p.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup p-thly annuity-due (Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1-3 ke kasus frekuensi berbeda. Sumber: Kellison (2009), Bab 4 bagian 4.2-4.3; Vaaler dkk. (2019), Bab 4 bagian 4.1-4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan faktor a_{\overline{n}|i}^{(p)} dengan besar cicilan bulanan K alih-alih total pembayaran tahunan R = p·K.</p>
  </details>

  <details>
  <summary><h3>B. Rumus tertutup menggunakan tingkat nominal i^{(p)}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan langsung a_{\overline{n}|i}^{(p)} = [1 - v^n] / i^{(p)} dan s_{\overline{n}|i}^{(p)} = [(1+i)^n - 1] / i^{(p)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai rumus faktor p-thly melalui suku bunga nominal i^{(p)}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi i^{(p)} = p[(1+i)^{1/p} - 1].</li>
    <li>Bukti bahwa a_{\overline{n}|i}^{(p)} = (i / i^{(p)}) · a_{\overline{n}|i}.</li>
    <li>Bukti bahwa s_{\overline{n}|i}^{(p)} = (i / i^{(p)}) · s_{\overline{n}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor konversi i / i^{(p)} disebut s_{\overline{1}|i}^{(p)}, yaitu nilai akhir pada akhir tahun dari pembayaran 1/p sebanyak p kali dalam setahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_{\overline{n}|i}^{(p)} = [1 - (1+i)^{-n}] / i^{(p)}; s_{\overline{n}|i}^{(p)} = [(1+i)^n - 1] / i^{(p)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: i = 12% efektif tahunan, p = 12, n = 3 tahun. i^{(12)} = 12[(1,12)^{1/12} - 1] = 11,38655%. Maka a_{3|0,12}^{(12)} = 2,531230 dan s_{3|0,12}^{(12)} = 3,556195. Untuk cicilan Rp1.000.000,00/bulan (R = Rp12.000.000,00), PV = Rp30.374.754,11. Latihan: hitung s_{3|0,12}^{(12)} × 12.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan sifat umum konversi i ↔ i^{(p)} tetap mengacu ke Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Subbab 11A. Sumber: Kellison (2009), Bab 4 bagian 4.3; Broverman (2017), Bab 2 bagian 2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bunga efektif i langsung sebagai penyebut alih-alih i^{(p)}.</p>
  </details>

  <details>
  <summary><h3>C. Metode alternatif: konversi ke suku bunga efektif per periode bayar</h3></summary>
  <p><strong>Catatan:</strong> Mengubah anuitas umum menjadi anuitas sederhana dengan menyamakan i_pay = (1+i)^{1/p} - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai sekarang dan akhir p-thly annuity dengan rumus sederhana a_{\overline{np}|j}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tingkat efektif per bulan/kuartal j = (1+i)^{1/p} - 1.</li>
    <li>Kesetaraan K · a_{\overline{np}|j} = (p·K) · a_{\overline{n}|i}^{(p)}.</li>
    <li>Keunggulan praktis di kalkulator/spreadsheet.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika j = (1+i)^{1/p} - 1 adalah bunga efektif per 1/p tahun, maka arus K sebanyak n·p kali adalah anuitas biasa sederhana pada tingkat bunga j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV = K · a_{\overline{n·p}|j}; FV = K · s_{\overline{n·p}|j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan Subbab 11B (i = 12% efektif tahunan, K = Rp1.000.000,00/bulan, 36 bulan). j = (1,12)^{1/12} - 1 = 0,948879%. PV = 1.000.000 × a_{36|j} = Rp30.374.754,11, persis sama dengan hasil Subbab 11B (Rp30.374.754,11). Latihan: verifikasi FV dengan metode yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah aturan bahwa n·p harus berupa bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Alat verifikasi silang terbaik untuk Subbab 11B. Sumber: Vaaler dkk. (2019), Bab 4 bagian 4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi bunga efektif tahunan 12% dengan 12 menjadi 1% per bulan (seolah nominal), bukan menghitung (1,12)^{1/12} - 1.</p>
  </details>

  <details>
  <summary><h3>D. Pembayaran lebih jarang daripada konversi bunga (p < m)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus pembayaran tiap k periode bunga (misalnya tiap 2 tahun pada bunga tahunan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai sekarang dan akhir untuk anuitas yang dibayar lebih jarang daripada periode majemuk bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat bunga efektif antar-pembayaran i_eff_k = (1+i)^k - 1.</li>
    <li>Rumus ekuivalen memakai faktor rasio s_{\overline{nk}|i} / s_{\overline{k}|i}.</li>
    <li>Interpretasi pembayaran berkala tiap k tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pembayaran K dilakukan setiap k periode bunga sebanyak r pembayaran (total horizon n = r·k), maka bunga efektif per jarak pembayaran adalah (1+i)^k - 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>FV = K · [(1+i)^{rk} - 1] / [(1+i)^k - 1] = K · s_{\overline{rk}|i} / s_{\overline{k}|i}; PV = K · [1 - (1+i)^{-rk}] / [(1+i)^k - 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembayaran Rp5.000.000,00 setiap akhir 2 tahun selama 6 tahun (3 pembayaran) dengan bunga efektif 8% per tahun. i_2thn = 1,08^2 - 1 = 16,64%. FV = 5.000.000 × 3,526889 = Rp17.634.444,80; PV = 5.000.000 × 2,222538 = Rp11.112.691,50. Latihan: verifikasi FV dengan penjumlahan manual 3 pembayaran tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembayaran tidak beraturan antar-interval bukan cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus p > m pada Subbab 11B-11C. Sumber: Kellison (2009), Bab 4 bagian 4.2; Vaaler dkk. (2019), Bab 4 bagian 4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor s_{\overline{3}|0,08} biasa alih-alih mengubah bunga menjadi (1,08)^2 - 1 = 16,64%.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan nilai a_{n|i}^{(p)} terhadap a_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menerima uang lebih sering dalam setahun selalu menaikkan nilai sekarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menafsirkan ketaksamaan a_{\overline{n}|i}^{(p)} > a_{\overline{n}|i} untuk p > 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa i > i^{(p)} untuk p > 1 dan i > 0.</li>
    <li>Penerimaan lebih awal dalam setahun menghasilkan bunga lebih lama.</li>
    <li>Kenaikan persentase s_{\overline{1}|i}^{(p)} = i / i^{(p)}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk total pembayaran tahunan yang sama, pembayaran yang dipecah p kali dalam setahun memiliki faktor nilai sekarang dan akhir tepat i / i^{(p)} kali lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>a_{\overline{n}|i}^{(p)} / a_{\overline{n}|i} = i / i^{(p)} = s_{\overline{1}|i}^{(p)} > 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada i = 12% efektif tahunan, p = 12 memberi i / i^{(12)} = 0,12 / 0,113866 = 1,053875, artinya pembayaran bulanan bernilai 5,39% lebih tinggi dibandingkan pembayaran sekali di akhir tahun. Latihan: hitung rasio yang sama untuk p = 4 (kuartalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya transaksi per transfer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi limit p → ∞ pada Bab 12. Sumber: Kellison (2009), Bab 4 bagian 4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembayaran Rp1.000.000,00 per bulan setara tepat dengan Rp12.000.000,00 di akhir tahun.</p>
  </details>

  <details>
  <summary><h3>F. Contoh kasus cicilan bulanan dengan bunga efektif tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan angsuran bulanan untuk kontrak yang hanya mengutip tingkat bunga efektif tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan besar cicilan bulanan dari pokok pinjaman ketika bunga dikutip efektif per tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi pokok pinjaman PV dan jangka tahun n.</li>
    <li>Konversi tingkat efektif tahunan ke tingkat bulanan j.</li>
    <li>Perhitungan K = PV / a_{\overline{12n}|j}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pinjaman dengan bunga efektif tahunan i yang diangsur bulanan selama n tahun, cicilan bulanan K memenuhi K = PV / a_{\overline{12n}|j} dengan j = (1+i)^{1/12} - 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>K = PV / [12 · a_{\overline{n}|i}^{(12)}] = PV / a_{\overline{12n}|j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp100.000.000,00 selama 3 tahun dengan bunga efektif 12%/tahun. Memakai j = 0,948879% per bulan, K = 100.000.000 / a_{36|j} = Rp3.292.207,72 per bulan. Cek dengan faktor p-thly: 100.000.000 / (12 × 2,531230) = Rp3.292.207,72. Latihan: hitung ulang untuk bunga efektif 10%/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya admin bank atau asuransi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menyambungkan ke kasus kontinu Bab 12. Sumber: Broverman (2017), Bab 2 bagian 2.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 12% dengan 12 menjadi 1% sehingga angsuran terlalu tinggi dari nilai kontrak efektif tahunan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Anuitas Kontinu (ā_{n|} dan s̄_{n|})</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan limit anuitas biasa ketika frekuensi pembayaran p menuju tak hingga dengan gaya bunga (force of interest) konstan δ.</p>

  <details>
  <summary><h3>A. Limit p → ∞ dan gaya bunga (force of interest) δ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor anuitas kontinu sebagai limit p → ∞ dari i^{(p)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan anuitas kontinu dengan gaya bunga konstan δ = ln(1+i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit lim_{p→∞} i^{(p)} = ln(1+i) = δ.</li>
    <li>Definisi simbol ā_{\overline{n}|} dan s̄_{\overline{n}|}.</li>
    <li>Makna arus kas kontinu 1 satuan uang per tahun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya bunga konstan δ = ln(1+i) memenuhi e^δ = 1+i. Anuitas kontinu berjangka n menyatakan aliran pembayaran dengan laju konstan 1 satuan uang per tahun selama [0, n].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ā_{\overline{n}|} = (1 - e^{-δn}) / δ = (1 - v^n) / δ; s̄_{\overline{n}|} = (e^{δn} - 1) / δ = [(1+i)^n - 1] / δ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk i = 8% efektif tahunan, δ = ln(1,08) = 0,076961. Pada n = 5 tahun, ā_{5|} = (1 - 1,08^{-5})/0,076961 = 4,150370 dan s̄_{5|} = 6,098255. Latihan: hitung δ dan ā_{10|} untuk i = 5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada gaya bunga konstan; δ(t) bergantung waktu merupakan topik kalkulus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Limit langsung dari Subbab 11B. Sumber: Kellison (2009), Bab 4 bagian 4.6; Vaaler dkk. (2019), Bab 4 bagian 4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku bunga efektif i = 0,08 langsung sebagai pembagi di rumus (1 - e^{-δn})/i alih-alih dibagi δ.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk integral ∫₀ⁿ e^{-δt} dt</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rumus tertutup anuitas kontinu menggunakan integral tentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan mengevaluasi integral nilai sekarang dan nilai akhir dari aliran kas kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen nilai sekarang dt · e^{-δt}.</li>
    <li>Evaluasi integral ∫₀ⁿ e^{-δt} dt = (1 - e^{-δn})/δ.</li>
    <li>Evaluasi integral nilai akhir ∫₀ⁿ e^{δ(n-t)} dt.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interval waktu sangat kecil [t, t+dt], pembayaran sebesar dt didiskonto e^{-δt} ke t = 0 atau dimajemukkan e^{δ(n-t)} ke t = n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ā_{\overline{n}|} = ∫₀ⁿ e^{-δt} dt; s̄_{\overline{n}|} = ∫₀ⁿ e^{δ(n-t)} dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju pendapatan Rp120.000.000,00 per tahun secara kontinu selama 5 tahun dengan δ = ln(1,08) = 0,076961 memiliki PV = 120.000.000 × ā_{5|} = Rp498.044.410,39. Latihan: verifikasi hubungan turunan d/dn(ā_{\overline{n}|}) = e^{-δn}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas laju pembayaran yang berubah sebagai fungsi f(t) kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Penegasan kalkulus untuk Subbab 12A. Sumber: Broverman (2017), Bab 2 bagian 2.3; Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah batas integral atau lupa membagi dengan -δ saat mengintegralkan e^{-δt}.</p>
  </details>

  <details>
  <summary><h3>C. Identitas hubungan s̄_{n|} = e^{δn} ā_{n|} dan konversi dari a_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan faktor kontinu dengan faktor tahunan biasa melalui rasio i/δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi faktor anuitas tahunan menjadi faktor kontinu dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas s̄_{\overline{n}|} = e^{δn} ā_{\overline{n}|} = (1+i)^n ā_{\overline{n}|}.</li>
    <li>Identitas ā_{\overline{n}|} = (i / δ) a_{\overline{n}|i}.</li>
    <li>Identitas s̄_{\overline{n}|} = (i / δ) s_{\overline{n}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengali s̄_{\overline{1}|} = i/δ > 1 mengubah pembayaran akhir tahun menjadi aliran kontinu sepanjang tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ā_{\overline{n}|} = (i/δ) · a_{\overline{n}|i}; s̄_{\overline{n}|} = (1+i)^n · ā_{\overline{n}|}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 5, i = 8%, δ = 0,076961. a_{5|0,08} = 3,992710. Cek: (0,08/0,076961) × 3,992710 = 4,150370 = ā_{5|} (4,150370). Cek 2: ā_{5|} × (1,08)^5 = 6,098255 = s̄_{5|} (6,098255). Latihan: uji identitas untuk n = 10, i = 6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk laju kas konstan dan δ konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Subbab 4A dan Subbab 11E. Sumber: Kellison (2009), Bab 4 bagian 4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik rasio menjadi δ/i sehingga menghasilkan ā_{\overline{n}|} < a_{\overline{n}|i}.</p>
  </details>

  <details>
  <summary><h3>D. Aproksimasi anuitas bulanan dan harian dengan anuitas kontinu</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa dekat nilai ā_{\overline{n}|} terhadap a_{\overline{n}|i}^{(12)} dan a_{\overline{n}|i}^{(365)}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kelayakan penggunaan rumus kontinu sebagai pendekatan cepat arus kas berfrekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan ketaksamaan a_{\overline{n}|i} < a_{\overline{n}|i}^{(12)} < a_{\overline{n}|i}^{(365)} < ā_{\overline{n}|}.</li>
    <li>Selisih relatif kecil antara bulanan dan kontinu.</li>
    <li>Penggunaan untuk estimasi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin besar p, nilai a_{\overline{n}|i}^{(p)} meningkat monoton mendekati batas atas ā_{\overline{n}|}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat relatif ≈ [ā_{\overline{n}|} - a_{\overline{n}|i}^{(p)}] / a_{\overline{n}|i}^{(p)}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 5, i = 8%. Tahunan: a_{5|0,08} = 3,992710. Bulanan: a_{5|0,08}^{(12)} = 4,137075. Kontinu: ā_{5|} = 4,150370. Galat relatif kontinu terhadap bulanan hanya 0,321%. Latihan: hitung selisih persentase terhadap p = 4 (kuartalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kontrak hukum bernilai besar, perhitungan akhir tetap memakai p eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 11 dan Bab 12 secara kuantitatif. Sumber: Vaaler dkk. (2019), Bab 4 bagian 4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi kontinu untuk pembayaran tahunan (p = 1) sehingga galatnya cukup besar.</p>
  </details>

  <details>
  <summary><h3>E. Contoh pemodelan arus pendapatan usaha terus-menerus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan anuitas kontinu untuk menaksir nilai kini aliran penjualan harian toko ritel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir PV dan FV aliran kas masuk yang terjadi hampir setiap hari menggunakan rumus kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan pendapatan harian dalam laju tahunan.</li>
    <li>Memilih δ = ln(1+i).</li>
    <li>Menghitung nilai sekarang proyek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pendapatan tahunan sebesar R diterima merata sepanjang hari, model kontinu memakai PV = R · ā_{\overline{n}|}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV = R · (1 - e^{-δn}) / δ; FV = R · (e^{δn} - 1) / δ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gerai kopi menghasilkan arus kas bersih stabil Rp180.000.000,00 per tahun secara merata selama 4 tahun dengan tingkat diskonto efektif 10%/tahun (δ = ln(1,10) = 0,095310). PV = 180.000.000 × (1 - 1,10^{-4})/δ = Rp598.651.457,29. Latihan: bandingkan hasilnya dengan pembayaran tahunan biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan musiman penjualan atau pertumbuhan pendapatan tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menyelesaikan seluruh teori inti Buku 06 sebelum masuk tabel, kesalahan umum, dan aplikasi (Bab 13-18). Sumber: Broverman (2017), Bab 2 bagian 2.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah tingkat efektif 10% menjadi δ = ln(1,10) = 0,095310.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Tabel Faktor Anuitas dan Pengendalian Galat Pembulatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca membaca tabel faktor standar a_{\overline{n}|i} dan s_{\overline{n}|i}, melakukan interpolasi antar-kolom, serta mengukur dampak pembulatan desimal pada nominal rupiah besar.</p>

  <details>
  <summary><h3>A. Struktur baris n dan kolom i pada tabel faktor</h3></summary>
  <p><strong>Catatan:</strong> Membaca nilai a_{\overline{n}|i} dan s_{\overline{n}|i} tanpa tertukar kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak faktor yang tepat dari tabel tercetak dan membedakan tabel akumulasi dari tabel diskonto.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pemindaian cepat: semua nilai a_{\overline{n}|i} < n, semua nilai s_{\overline{n}|i} > n (i > 0, n ≥ 2).</li>
    <li>Indeks baris n menyatakan jumlah pembayaran, bukan jumlah tahun.</li>
    <li>Catatan ketelitian desimal standar (4-6 desimal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel faktor anuitas biasa menyusun nilai numerik per 1 satuan pembayaran dengan baris n = 1, 2, ... dan kolom suku bunga efektif i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat sebelum mengalikan: pastikan kolom s_{\overline{n}|i} > n dan kolom a_{\overline{n}|i} < n untuk i > 0, n ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada baris n = 10 dan kolom i = 5%, nilai a_{10|0,05} = 7,721735 (< 10) dan s_{10|0,05} = 12,577893 (> 10). Latihan: jika seseorang mencatat faktor sebesar 12,577893 untuk mencari nilai sekarang 10 periode pada i = 5%, jelaskan kekeliruannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk tabel faktor anuitas biasa; tabel anuitas di muka dikalikan (1+i) (Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai sifat batas Bab 2 dan Bab 3. Sumber: Kellison (2009), Bab 3 bagian 3.2; Broverman (2017), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar membaca tabel s_{\overline{n}|i} saat diminta menghitung nilai sekarang pinjaman.</p>
  </details>

  <details>
  <summary><h3>B. Interpolasi linear antar-kolom suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Menaksir faktor untuk suku bunga pecahan yang tidak tercetak di tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai faktor di antara dua kolom tabel dan menilai besar galatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus interpolasi linear di antara i_1 dan i_2.</li>
    <li>Perbandingan nilai interpolasi vs nilai eksak kalkulator.</li>
    <li>Arah bias konveksitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk i di antara [i_1, i_2], taksiran linear adalah f(i) ≈ f(i_1) + [(i - i_1)/(i_2 - i_1)] · [f(i_2) - f(i_1)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selisih Δ = f_interpolasi - f_eksak untuk mengetahui arah bias.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaksir a_{10|0,055} dari kolom 5% (7,721735) dan 6% (7,360087). Taksiran titik tengah: 7,540911. Nilai eksak: 7,537626. Selisih 0,003285 (selalu sedikit lebih besar karena kurva a_{n|i} konveks terhadap i). Latihan: lakukan hal yang sama untuk s_{10|0,055}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi kuadratik/Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung teknik interpolasi Bab 8. Sumber: Vaaler dkk. (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan interpolasi antar-kolom dengan jarak terlalu lebar (misalnya 2% ke 10%).</p>
  </details>

  <details>
  <summary><h3>C. Propagasi galat pembulatan pada nominal besar</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih rupiah nyata akibat memotong desimal faktor terlalu awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan berapa angka desimal minimum agar galat nominal tidak melebihi toleransi kontrak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat absolut ΔPV ≤ R · |Δfaktor|.</li>
    <li>Perbandingan pembulatan 2 desimal vs 4 desimal vs penuh.</li>
    <li>Aturan praktis: simpan minimal 6 desimal di langkah antara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika faktor dibulatkan dengan galat δf, maka galat pada hasil akhir adalah |ΔPV| = R · |δf|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV_bulat = R · f_bulat dan bandingkan dengan PV_eksak = R · f_eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = Rp100.000.000,00, n = 10, i = 5%. Faktor eksak 7,721735 → PV = Rp772.173.492,92. Dibulatkan 2 desimal (7,72) → Rp772.000.000,00 (galat Rp-173.492,92). Dibulatkan 4 desimal (7,7217) → Rp772.170.000,00 (galat Rp-3.492,92). Latihan: tentukan jumlah desimal agar galat < Rp1.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan pembulatan akuntansi pajak.</p>
  <h4>Keterkaitan</h4>
  <p>Pengendalian mutu numerik untuk seluruh bab hitungan. Sumber: Broverman (2017), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan nilai faktor ke 2 angka di belakang koma pada perhitungan bernilai ratusan juta rupiah.</p>
  </details>

  <details>
  <summary><h3>D. Rekonsiliasi hasil tabel terhadap kalkulator dan spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan pemakaian tabel tercetak dengan fungsi finansial elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil fungsi PV/FV/PMT di spreadsheet terhadap rumus tertutup anuitas biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi tanda arus kas masuk (+) dan keluar (-) pada spreadsheet.</li>
    <li>Argumen type = 0 untuk anuitas biasa (akhir periode).</li>
    <li>Pencocokan hasil hingga ketelitian sen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada spreadsheet standar, type = 0 menandakan pembayaran akhir periode (annuity-immediate) sedangkan type = 1 untuk awal periode (annuity-due, Buku 07).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus spreadsheet: PV = -PV(i, n, R, 0, 0) dan FV = -FV(i, n, R, 0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk i = 0,05, n = 10, R = 1.000.000, fungsi -PV(0,05; 10; 1000000; 0; 0) menghasilkan Rp7.721.734,93, cocok eksak dengan 1.000.000 × 7,721735. Latihan: cek rumus PMT(0,01; 36; -60000000; 0; 0) terhadap hasil Subbab 6A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman makro atau API perangkat lunak keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Alat bantu praktis untuk verifikasi Bab 15-18. Sumber: Vaaler dkk. (2019), Bab 0 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengisi argumen type = 0 atau memasukkan type = 1 sehingga hasilnya meleset sebesar faktor (1+i).</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi mandiri sebelum menyerahkan hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan 4 langkah pemeriksaan cepat untuk mencegah kesalahan hitung fatal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan audit mandiri pada setiap perhitungan anuitas biasa dalam waktu singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satuan i dan n.</li>
    <li>Cek batas nilai PV < nR dan FV > nR.</li>
    <li>Cek tanggal fokus t = 0 vs t = n dan uji balik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat lapis pemeriksaan: (1) satuan, (2) posisi waktu, (3) batas numerik, (4) uji balik persamaan asal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap jawaban akhir: substitusikan kembali ke persamaan asal dan pastikan residu < Rp1,00.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila R = Rp1.433.280,15 diuji ulang pada n = 60, i = 0,5%, hasilnya 1.433.280,15 × 69,770031 = Rp99.999.999,79, mengonfirmasi target Rp100.000.000,00. Latihan: uji balik salah satu hasil Subbab 6D.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan prosedur audit eksternal laporan keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka katalog kesalahan di Bab 14. Sumber: Kellison (2009), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis jawaban akhir tanpa melakukan substitusi balik ke rumus semula.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum dalam Perhitungan Anuitas Biasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengompilasi lima kesalahan konseptual dan teknis yang paling sering terjadi dalam soal maupun kontrak nyata, lengkap dengan diagnosis numerik dan cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Salah menghitung banyaknya pembayaran (n vs n-1 atau n+1)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kekeliruan batas inklusif saat menghitung banyak setoran dari tanggal awal dan tanggal akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah pembayaran eksak antara dua indeks waktu t_a dan t_b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan inklusif: banyak pembayaran dari t_a ke t_b adalah t_b - t_a + 1.</li>
    <li>Penerapan pada kontrak bulanan dan tahunan.</li>
    <li>Dampak galat 1 pembayaran pada FV dan PV.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari t = 1 sampai t = n terdapat tepat n pembayaran; dari t = k sampai t = n terdapat n - k + 1 pembayaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selisih: galat akibat memakai n - 1 alih-alih n pada FV sebesar R · (1+i)^{n-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setoran tiap akhir bulan dari Januari 2026 sampai Desember 2026 berjumlah 12 - 1 + 1 = 12 pembayaran (bukan 11). Pada R = Rp1.000.000,00 dan i = 1%, salah memakai n = 11 memberi Rp11.566.834,67 vs benar Rp12.682.503,01, meleset Rp1.115.668,35. Latihan: hitung banyak setoran dari akhir bulan ke-4 sampai akhir bulan ke-18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi hari kerja atau kalender libur perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 1B. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan tahun atau bulan akhir dengan awal tanpa menambahkan 1 ketika kedua ujung termasuk tanggal bayar.</p>
  </details>

  <details>
  <summary><h3>B. Salah meletakkan tanggal fokus terhadap rumus a_{n|i} dan s_{n|i}</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki pergeseran satu periode yang muncul saat menilai pembayaran di t = 0 atau t = n+1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan bahwa a_{\overline{n}|i} tepat berada 1 periode sebelum pembayaran pertama dan s_{\overline{n}|i} tepat pada pembayaran terakhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi baku a_{\overline{n}|i} pada t_first - 1.</li>
    <li>Lokasi baku s_{\overline{n}|i} pada t_last.</li>
    <li>Cara menggeser ke tanggal lain menggunakan (1+i)^k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran 1 periode menyebabkan seluruh hasil hitung meleset tepat sebesar faktor (1+i) atau 1/(1+i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gambar titik t_first dan t_last pada garis waktu sebelum memilih faktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 pembayaran Rp1.000.000,00 pada t = 2, 3, 4, 5, 6 (i = 6%). Nilai a_{5|0,06} = 4,2124 menempatkan nilai di t = 1, bukan t = 0. Untuk membawanya ke t = 0 wajib dibagi 1,06 menjadi Rp3.973.928,10. Latihan: tentukan di titik waktu mana s_{5|0,06} berada untuk arus tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sistematis anuitas ditunda berada di Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 1B dan 2D. Sumber: Broverman (2017), Bab 2 bagian 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap a_{\overline{n}|i} otomatis berada di t = 0 meskipun pembayaran pertama baru terjadi pada t = 2.</p>
  </details>

  <details>
  <summary><h3>C. Lupa menyamakan satuan periode pembayaran dan suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan skala kesalahan akibat memasukkan bunga tahunan pada arus kas bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki ketidakselarasan satuan i dan n secara instan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan nominal tahunan m=12 vs efektif tahunan.</li>
    <li>Contoh kuantitatif salah bagi 12 vs (1+i)^{1/12} - 1.</li>
    <li>Penggunaan tabel cek satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat bunga yang dimasukkan ke rumus sederhana harus selalu berlaku tepat untuk satu interval pembayaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nominal j^(m) → i = j^(m)/m; efektif tahunan i → j = (1+i)^{1/p} - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp10.000.000,00, 12 bulan, nominal 12%/tahun (m=12). Salah pakai i = 0,12 memberi angsuran Rp1.614.368,08/bulan; benar i = 0,01 memberi Rp888.487,89/bulan. Latihan: hitung galat persen antara keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi tingkat bunga lebih rinci dirujuk ke Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Subbab 1C dan 11C. Sumber: Kellison (2009), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua suku bunga yang tertulis di soal otomatis siap pakai per periode bayar.</p>
  </details>

  <details>
  <summary><h3>D. Memperlakukan pembayaran akhir seperti pembayaran awal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas faktor anuitas biasa vs faktor anuitas di muka sebesar rasio (1+i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan nilai (1+i) antara pembayaran akhir periode dan awal periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio nilai akhir dan sekarang: ä/a = s̈/s = 1 + i.</li>
    <li>Petunjuk tekstual: 'akhir bulan' vs 'setiap tanggal 1/awal bulan'.</li>
    <li>Dampak kesalahan pada tabungan 60 bulan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anuitas di muka membayar 1 periode lebih awal sehingga nilainya selalu (1+i) kali anuitas biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek frasa kontrak sebelum memilih rumus; tidak perlu menghafal dua set rumus bila hubungan (1+i) dipahami.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabungan Rp2.000.000,00 × 60 bulan pada i = 0,5%/bulan. Anuitas biasa menghasilkan Rp139.540.061,02, sedangkan anuitas di muka menghasilkan Rp140.237.761,32 (selisih Rp697.700,31). Latihan: hitung selisih yang sama pada i = 1%/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman lengkap anuitas di muka berada di Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas terhadap Buku 07. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2-3.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan rumus anuitas biasa dengan (1+i) padahal kata kuncinya jelas 'setiap akhir bulan'.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan bunga pada setoran atau mencampur rumus flat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan umum pemula yang menyederhanakan anuitas menjadi aritmetika linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara numerik mengapa R = FV/n dan bunga flat menghasilkan hasil yang salah pada kontrak efektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>R = FV/n selalu melebihi kebutuhan setoran tabungan berbunga.</li>
    <li>Rumus bunga flat membuat tingkat efektif riil hampir dua kali lipat bunga dikutip.</li>
    <li>Cara menjelaskan perbedaan dengan contoh sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bunga efektif menurun, bunga dihitung hanya atas sisa pokok; pada bunga flat, bunga dihitung atas pokok awal penuh sepanjang tenor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan R_efektif = PV / a_{\overline{n}|i} dengan R_flat = PV/n + i·PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pinjaman Rp12.000.000,00 selama 12 bulan dengan klaim 1%/bulan. Cicilan efektif = 12.000.000 / 11,255077 = Rp1.066.185,46. Cicilan flat = 1.000.000 + 120.000 = Rp1.120.000,00 (lebih mahal Rp53.814,54/bulan). Latihan: taksir suku bunga efektif bulanan tersirat dari cicilan Rp1.120.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi perlindungan konsumen perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan kaitan ke Bab 6 dan Bab 8. Sumber: Broverman (2017), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bunga flat 1% per bulan sama biayanya dengan bunga efektif 1% per bulan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Paket Soal Terhitung Nilai Akhir dan Nilai Sekarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan terstruktur dengan kunci angka terverifikasi untuk menguji penguasaan Bab 2 hingga Bab 12 secara menyeluruh.</p>

  <details>
  <summary><h3>A. Soal faktor akumulasi dan pencarian setoran FV</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan FV dan R dari data tabungan periodik sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua tipe soal nilai akhir anuitas biasa dengan benar hingga ketelitian rupiah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: hitung FV dari (R, n, i).</li>
    <li>Soal 2: hitung R dari (FV, n, i) dan pisahkan pokok vs bunga.</li>
    <li>Pengecekan batas bawah FV > nR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan soal langsung dan invers pada rumus FV = R · s_{\overline{n}|i}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>FV = R · s_{\overline{n}|i}; R = FV / s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: R = Rp1.500.000,00, n = 18 bulan, i = 0,6%/bulan → s_{18|0,006} = 18,948048, FV = Rp28.422.072,31. Latihan: tentukan R agar terkumpul Rp40.000.000,00 dalam 18 bulan pada i = 0,6%/bulan (kunci cek: Rp2.111.035,37).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan pajak bunga atau biaya admin.</p>
  <h4>Keterkaitan</h4>
  <p>Uji terpadu Bab 2 dan Bab 5. Sumber: Vaaler dkk. (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi pembagian sehingga menulis R = FV · s_{\overline{n}|i}.</p>
  </details>

  <details>
  <summary><h3>B. Soal faktor diskonto dan pencarian angsuran PV</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan PV dan angsuran R dari kontrak pinjaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal langsung dan invers nilai sekarang anuitas biasa secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: hitung PV maksimum dari kemampuan cicilan R.</li>
    <li>Soal 2: hitung R dan bunga bulan pertama I_1.</li>
    <li>Pengecekan batas PV < nR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan soal langsung dan invers pada rumus PV = R · a_{\overline{n}|i}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV = R · a_{\overline{n}|i}; R = PV / a_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: kemampuan cicilan Rp3.000.000,00/bulan selama 24 bulan, i = 0,8%/bulan → a_{24|0,008} = 21,757802, PV maks = Rp65.273.405,72. Latihan: hitung angsuran untuk pinjaman Rp80.000.000,00, n = 24, i = 0,8% (kunci cek: Rp3.676.842,01).</p>
  <h4>Batas Cakupan</h4>
  <p>Bunga efektif konstan tanpa biaya provisi.</p>
  <h4>Keterkaitan</h4>
  <p>Uji terpadu Bab 3 dan Bab 6. Sumber: Broverman (2017), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan s_{\overline{n}|i} ketika soal menanyakan nilai sekarang pinjaman.</p>
  </details>

  <details>
  <summary><h3>C. Soal inversi mencari n beserta drop dan balloon payment</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan logaritma pencarian n dengan penyesuaian sisa akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah angsuran penuh beserta nilai drop atau balloon payment dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan n desimal dan k = ⌊n⌋.</li>
    <li>Perhitungan sisa pokok B_k.</li>
    <li>Perbandingan X_drop vs X_balloon.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyesuaian sisa memastikan saldo utang menjadi tepat nol pada akhir transaksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n = -ln(1 - PV·i/R)/ln(1+i); X_drop = B_k(1+i); X_balloon = R + B_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: PV = Rp30.000.000,00, R = Rp2.000.000,00/bulan, i = 1%/bulan. n = -ln(0,85)/ln(1,01) = 16,3330 bulan (k = 16). B_{16} = Rp661.630,36. X_drop (bulan 17) = Rp668.246,67. Latihan: hitung X_balloon di bulan 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan penalti pelunasan dini.</p>
  <h4>Keterkaitan</h4>
  <p>Uji terpadu Bab 7. Sumber: Kellison (2009), Bab 3 bagian 3.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan B_k dengan (1+i) untuk menghitung drop payment.</p>
  </details>

  <details>
  <summary><h3>D. Soal penaksiran tingkat bunga tersirat i</h3></summary>
  <p><strong>Catatan:</strong> Melatih interpolasi linear dan verifikasi residu pada persamaan faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir suku bunga efektif per periode dari data PV, R, dan n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan rasio k = PV/R.</li>
    <li>Pengurungan interval [i_1, i_2].</li>
    <li>Interpolasi linear dan uji balik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar suku bunga dianggap akurat apabila residu |a_{\overline{n}|i} - k| < 0,001 untuk interpolasi linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>i ≈ i_1 + [(a_1 - k)/(a_1 - a_2)] · (i_2 - i_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: PV = Rp20.000.000,00, R = Rp4.600.000,00, n = 5 → k = 4,347826. Karena a_{5|0,04} = 4,451822 dan a_{5|0,05} = 4,329477, maka 4% < i < 5%. Interpolasi: 4,850%. Latihan: persempit interval ke [4,8%, 5,0%].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup arus kas dengan perubahan tanda ganda.</p>
  <h4>Keterkaitan</h4>
  <p>Uji terpadu Bab 8. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaksir di luar rentang interval [i_1, i_2] karena salah urutan pengurangan.</p>
  </details>

  <details>
  <summary><h3>E. Soal campuran p-thly dan anuitas kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan berpindah antara anuitas bulanan berbasis efektif tahunan dan anuitas kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan penerapan a_{\overline{n}|i}^{(12)} dan ā_{\overline{n}|} pada satu soal yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung j = (1+i)^{1/12} - 1 dan δ = ln(1+i).</li>
    <li>Membandingkan hasil tahunan, bulanan, dan kontinu.</li>
    <li>Rubrik pemeriksaan tanda dan satuan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk total arus tahunan R yang sama, selalu berlaku PV_tahunan < PV_bulanan < PV_kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>PV_1 = R·a_{\overline{n}|i}; PV_2 = R·a_{\overline{n}|i}^{(12)}; PV_3 = R·ā_{\overline{n}|}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: R = Rp12.000.000,00/tahun, n = 4 tahun, i = 8% efektif tahunan. Tahunan: Rp39.745.522,08. Bulanan: Rp41.182.609,14. Kontinu: Rp41.314.952,60. Latihan: cek urutan ketiga hasil tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup anuitas bertumbuh atau perpetuitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan uji terpadu Bab 11-12. Sumber: Kellison (2009), Bab 4 bagian 4.3 & 4.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan pembayaran Rp1.000.000,00/bulan memakai faktor tahunan langsung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Perencanaan Dana Pendidikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep nilai akhir dan sinking fund pada penyusunan target dana pendidikan berjangka 3-5 tahun beserta simulasi keterlambatan mulai menabung.</p>

  <details>
  <summary><h3>A. Menetapkan target biaya pendidikan pada tanggal masuk</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan nilai target FV bersih yang harus tersedia tepat pada akhir masa tabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan dana awal yang sudah dimiliki dari target bersih yang harus dikumpulkan melalui setoran rutin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi kebutuhan biaya masuk pada t = n.</li>
    <li>Pengurangan saldo tabungan awal yang sudah ada (diakumulasikan ke t = n).</li>
    <li>Penentuan target bersih FV_bersih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FV_bersih = FV_total - P_0(1+i)^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan FV_total, P_0, n (dalam bulan), dan i efektif per bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya pendidikan 5 tahun lagi ditaksir Rp150.000.000,00. Dana tersedia sekarang P_0 = Rp22.241.165,89 di instrumen 0,5%/bulan (tumbuh menjadi tepat Rp30.000.000,00 di t = 60). Target bersih dari setoran bulanan: FV_bersih = Rp120.000.000,00. Latihan: hitung FV_bersih jika P_0 = Rp10.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan inflasi stokastik biaya kuliah.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Subbab 5A dan 7F. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan P_0 langsung dari FV_total tanpa memajemukkannya selama n bulan.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan setoran bulanan dengan sinking fund</h3></summary>
  <p><strong>Catatan:</strong> Menentukan beban setoran rutin per akhir bulan selama 60 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung setoran bulanan eksak beserta porsi total pokok dan bunganya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R = FV_bersih / s_{\overline{60}|i}.</li>
    <li>Pemisahan total pokok 60R dan total bunga.</li>
    <li>Pengecekan kewajaran terhadap pendapatan keluarga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setoran bulanan konstan yang ditempatkan di setiap akhir bulan hingga t = 60.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R = FV_bersih / s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: target FV_bersih = Rp120.000.000,00, n = 60 bulan, i = 0,5%/bulan → R = Rp1.719.936,18/bulan. Total pokok disetor Rp103.196.171,01, total bunga Rp16.803.828,99. Latihan: hitung ulang jika bunga efektif bulanan 0,6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak bunga deposito/obligasi.</p>
  <h4>Keterkaitan</h4>
  <p>Lanjutan langsung Subbab 16A. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor s_{\overline{5}|0,06} tahunan lalu membagi setoran tahunannya dengan 12.</p>
  </details>

  <details>
  <summary><h3>C. Biaya penundaan: perbandingan mulai sekarang vs menunda 2 tahun</h3></summary>
  <p><strong>Catatan:</strong> Mengukur lonjakan setoran bulanan bila menabung baru dimulai pada sisa 36 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih beban bulanan dan selisih total pokok akibat menunda mulai menabung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan R untuk n = 36 bulan.</li>
    <li>Kenaikan setoran per bulan (persentase).</li>
    <li>Penurunan porsi bunga yang diperoleh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menunda selama k bulan memangkas jumlah periode menjadi n - k sekaligus mengurangi waktu majemuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>ΔR = R_{n-k} - R_n; ΔPokok = (n-k)R_{n-k} - nR_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menunda 2 tahun (n = 36 bulan) untuk target Rp120.000.000,00 (i = 0,5%/bulan) menaikkan setoran menjadi Rp3.050.632,49/bulan (naik 77,4%). Total pokok yang harus keluar dari kantong naik Rp6.626.598,78. Latihan: hitung dampak penundaan 1 tahun (n = 48 bulan).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suku bunga tetap 0,5%/bulan pada kedua skenario.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi praktis Subbab 5B. Sumber: Kellison (2009), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menunda 2 tahun dari 5 tahun hanya membutuhkan tambahan setoran sebesar bunga 2 tahun pertama.</p>
  </details>

  <details>
  <summary><h3>D. Penyesuaian setoran bila target biaya naik di tengah masa tabungan</h3></summary>
  <p><strong>Catatan:</strong> Merevisi setoran sisa periode ketika estimasi biaya pendidikan diperbarui pada bulan ke-24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ulang R_baru berdasarkan saldo aktual dan target baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung saldo terakumulasi B_{24}.</li>
    <li>Memajemukkan B_{24} selama 36 bulan sisa.</li>
    <li>Membagi kekurangan dengan s_{\overline{36}|i}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika target naik dari FV_1 menjadi FV_2 pada t = m, kekurangan baru adalah FV_2 - B_m(1+i)^{n-m}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_baru = [FV_2 - B_m(1+i)^{n-m}] / s_{\overline{n-m}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari Subbab 16B, setelah 24 bulan saldo B_{24} = Rp43.741.340,04. Target naik menjadi Rp135.000.000,00 (tambahan Rp15.000.000,00). Tambahan setoran untuk 36 bulan sisa = 15.000.000 / s_{36|0,005} = Rp381.329,06/bulan sehingga R_baru = Rp2.101.265,25. Latihan: hitung ulang bila kenaikan terjadi di bulan ke-36.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah asumsi imbal hasil 0,5%/bulan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Subbab 9D pada kasus dana pendidikan. Sumber: Broverman (2017), Bab 2 bagian 2.1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi tambahan Rp15.000.000,00 dengan 36 tanpa memperhitungkan bunga majemuk.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi ringkas kelayakan dan pencapaian saldo akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun verifikasi akhir rencana dana pendidikan dalam satu ringkasan angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi bahwa jadwal setoran memenuhi target dan siap dijalankan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan parameter: FV, n, i, R.</li>
    <li>Rasio bunga terhadap target.</li>
    <li>Cek pembulatan setoran praktis ke atas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rencana dianggap layak apabila setoran bulat ke atas menghasilkan FV_aktual ≥ FV_target.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi FV_aktual = R_bulat · s_{\overline{n}|i} ≥ FV_target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membulatkan Rp1.719.936,18 ke Rp1.720.000,00/bulan menghasilkan saldo akhir 1.720.000 × s_{60|0,005} = Rp120.004.452,48 (surplus tipis Rp4.452,48). Latihan: uji pembulatan ke Rp1.725.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat alokasi instrumen investasi atau asuransi pendidikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan selaras dengan Subbab 5D. Sumber: Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memverifikasi dampak pembulatan ke bawah pada saldo bulan ke-60.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Analisis Gabungan Nilai Sekarang dan Nilai Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan faktor nilai sekarang dan nilai akhir melalui persamaan nilai pada tanggal fokus sembarang, termasuk transisi dari fase menabung ke fase penarikan.</p>

  <details>
  <summary><h3>A. Persamaan nilai pada tanggal fokus tengah t = k</h3></summary>
  <p><strong>Catatan:</strong> Menilai seluruh arus kas anuitas di satu titik tengah t = k (0 < k < n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah anuitas menjadi nilai akhir segmen kiri ditambah nilai sekarang segmen kanan di t = k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan arus 1..k (diakumulasi ke t = k) dan k+1..n (didiskonto ke t = k).</li>
    <li>Rumus V_k = R·s_{\overline{k}|i} + R·a_{\overline{n-k}|i}.</li>
    <li>Bukti kesetaraan dengan PV(1+i)^k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tanggal fokus t = k, segmen masa lalu bernilai s_{\overline{k}|i} sedangkan segmen masa depan bernilai a_{\overline{n-k}|i}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V_k = R · [s_{\overline{k}|i} + a_{\overline{n-k}|i}] = PV · (1+i)^k = FV · v^{n-k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R = Rp1.000.000,00, n = 12, i = 1%, tanggal fokus t = 6. V_6 = 1.000.000 × [s_{6|0,01} + a_{6|0,01}] = Rp11.947.491,53. Cek: V_6 × (1,01)^6 = Rp12.682.503,01 = 1.000.000 × s_{12|0,01} (Rp12.682.503,01). Latihan: hitung V_4 untuk kasus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk suku bunga efektif konstan i.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 2, 3, dan 4. Sumber: Kellison (2009), Bab 3 bagian 3.5; Vaaler dkk. (2019), Bab 3 bagian 3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai n - k - 1 pada faktor a_{\overline{n-k}|i} sehingga mengabaikan pembayaran terakhir.</p>
  </details>

  <details>
  <summary><h3>B. Mengubah anuitas biasa menjadi satu pembayaran tunggal setara</h3></summary>
  <p><strong>Catatan:</strong> Menentukan besar pembayaran tunggal pada t = 0 atau t = n yang secara finansial setara dengan seluruh arus R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi jadwal pembayaran berkala menjadi opsi pelunasan tunai di awal atau akhir kontrak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi tunai di t = 0 sebesar PV.</li>
    <li>Opsi tunai di t = n sebesar FV.</li>
    <li>Perbandingan nilai nominal PV vs nR vs FV.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kesetaraan waktu menyatakan bahwa tidak ada pihak yang diuntungkan jika dua arus kas memiliki nilai sama pada tanggal fokus yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setara di t = 0: X_0 = R · a_{\overline{n}|i}. Setara di t = n: X_n = R · s_{\overline{n}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kontrak 12 pembayaran Rp2.000.000,00 (i = 1%/bulan) setara dengan pembayaran tunggal Rp22.510.154,95 di t = 0 atau Rp25.365.006,03 di t = 12. Latihan: tentukan pembayaran tunggal setara di t = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan risiko gagal bayar atau diskon negosiasi komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Subbab 4A dan 17A. Sumber: Broverman (2017), Bab 2 bagian 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap opsi bayar sekaligus di akhir (t = n) cukup sebesar nR.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan fase akumulasi dan fase penarikan terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar penarikan berkala X selama n_2 periode dari dana yang dikumpulkan selama n_1 periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan nilai akhir tabungan (s_{\overline{n_1}|i}) langsung dengan nilai sekarang penarikan (a_{\overline{n_2}|i}).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan keseimbangan R·s_{\overline{n_1}|i} = X·a_{\overline{n_2}|i} di t = n_1.</li>
    <li>Penentuan besar penarikan X agar saldo tepat habis di t = n_1 + n_2.</li>
    <li>Interpretasi dana beasiswa atau dana transisi pensiun terbatas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik sambung t = n_1 berperan ganda sebagai tanggal akhir tabungan sekaligus tanggal awal penarikan (t = 0 bagi fase penarikan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>X = [R · s_{\overline{n_1}|i}] / a_{\overline{n_2}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menabung Rp2.000.000,00/akhir bulan selama 24 bulan (i = 0,5%/bulan) menghasilkan saldo Rp50.863.910,48 di t = 24. Selanjutnya dana ditarik setiap akhir bulan selama 12 bulan (bulan 25-36). Besar penarikan maksimum X = Rp50.863.910,48 / a_{12|0,005} = Rp4.377.675,18/bulan. Latihan: hitung ulang jika fase penarikan berlangsung 24 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penarikan seumur hidup (anuitas kontinjensi) bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 2, 3, 5, dan 6 dalam satu alur. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi saldo akhir tabungan dengan n_2 saja sehingga melupakan bunga yang masih bekerja selama fase penarikan.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan dua skema pembayaran pada satu tanggal fokus</h3></summary>
  <p><strong>Catatan:</strong> Memilih skema pembayaran yang paling menguntungkan secara kuantitatif berdasarkan PV atau FV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua alternatif arus kas berbeda durasi atau nominal tanpa bias nominal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan tanggal fokus seragam (t = 0 paling umum).</li>
    <li>Evaluasi PV skema A vs skema B.</li>
    <li>Pengecekan bahwa kesimpulan tetap sama jika dievaluasi di t = n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk arus kas biaya, pilih PV terkecil; untuk arus kas penerimaan, pilih PV terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan PV_A dan PV_B pada tingkat diskonto efektif i yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memilih cicilan penerimaan. Skema A: Rp2.000.000,00/bulan selama 12 bulan → PV = Rp22.510.154,95. Skema B: Rp1.100.000,00/bulan selama 24 bulan → PV = Rp23.367.725,98. Meskipun nominal total B lebih besar (Rp26,4 jt vs Rp24 jt), pada i = 1%/bulan PV A lebih tinggi sebesar Rp-857.571,04. Latihan: cek apakah pilihan berubah pada i = 0,5%/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan risiko likuiditas dan inflasi berbeda antar-skema.</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan dari Subbab 6E. Sumber: Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua skema hanya dari total nominal pembayaran nR tanpa mendiskontokannya.</p>
  </details>

  <details>
  <summary><h3>E. Uji saldo nol pada akhir horizon gabungan</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa skema akumulasi-penarikan benar-benar habis tepat pada periode terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi kebenaran hasil Subbab 17C melalui uji saldo nol di t = n_1 + n_2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan nilai di t = n_1 + n_2: R·s_{\overline{n_1}|i}(1+i)^{n_2} - X·s_{\overline{n_2}|i} = 0.</li>
    <li>Toleransi pembulatan sen.</li>
    <li>Makna saldo positif (kurang tarik) atau negatif (overdraft).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo akhir gabungan pada t = n_1 + n_2 harus bernilai nol bila seluruh perhitungan akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa = R·s_{\overline{n_1}|i}(1+i)^{n_2} - X·s_{\overline{n_2}|i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari Subbab 17C, Rp50.863.910,48 × (1,005)^{12} - Rp4.377.675,18 × s_{12|0,005} = Rp0,00. Latihan: hitung sisa saldo di bulan ke-36 apabila penarikan dibulatkan ke Rp4.300.000,00/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suku bunga tidak berubah selama fase akumulasi dan penarikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terpadu Bab 18. Sumber: Kellison (2009), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji saldo hanya pada t = n_1 tanpa membawa keduanya ke ujung akhir horizon t = n_1 + n_2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Komprehensif Simpanan Bulanan dan Evaluasi Kontrak</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat ukur Buku 06 dalam satu studi kasus simpanan bulanan 60 bulan lengkap dengan analisis sensitivitas, alternatif tenor, dan ringkasan keputusan.</p>

  <details>
  <summary><h3>A. Spesifikasi data kasus simpanan bulanan 60 bulan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan asumsi kontrak, jadwal setoran, dan indikator kinerja yang diukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan data studi kasus ke seluruh parameter (R, n, i, tanggal fokus) secara rapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setoran rutin R = Rp2.500.000,00 setiap akhir bulan.</li>
    <li>Jangka waktu n = 60 bulan (5 tahun).</li>
    <li>Bunga nominal 6% per tahun dimajemukkan bulanan (i = 0,5% efektif per bulan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus dasar mengikuti anuitas biasa sederhana dengan saldo awal B_0 = 0 dan tanpa penarikan selama 60 bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat parameter baku: R = 2.500.000, n = 60, i = 0,06/12 = 0,005.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh verifikasi dimulai dari memastikan pembayaran pertama jatuh pada akhir bulan ke-1 dan terakhir pada akhir bulan ke-60. Latihan: identifikasi parameter mana yang berubah bila bunga 6% dikutip sebagai efektif tahunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak bunga, biaya transfer, maupun asuransi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1 hingga Bab 17. Sumber: Broverman (2017), Bab 2; Vaaler dkk. (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keterangan 'dimajemukkan bulanan' sehingga memakai i = (1,06)^{1/12} - 1.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan akumulasi dan porsi pokok terhadap bunga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung saldo akhir bulan ke-60 beserta dekomposisi kontribusi setoran dan bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan angka akhir terverifikasi lengkap dengan persentase kontribusi pokok dan bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai faktor s_{\overline{60}|0,005}.</li>
    <li>Perhitungan FV, total pokok, dan total bunga.</li>
    <li>Uji konsistensi melalui hubungan PV·(1,005)^{60}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio bunga = (FV - nR) / FV menunjukkan bagian pertumbuhan saldo yang berasal dari bunga majemuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>FV = R · s_{\overline{60}|0,005}; Pokok = 60 · R; Bunga = FV - Pokok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: s_{60|0,005} = 69,770031. Saldo akhir FV = 2.500.000 × 69,770031 = Rp174.425.076,27. Total pokok = Rp150.000.000,00, total bunga = Rp24.425.076,27 (14,00% dari saldo akhir). Uji balik dari PV: a_{60|0,005} = 51,725561, PV = Rp129.313.901,88, PV × (1,005)^{60} = Rp174.425.076,27. Latihan: hitung saldo tepat di tengah jalan (bulan ke-30).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk skenario suku bunga dasar 6%/tahun nominal.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2 dan Bab 4. Sumber: Kellison (2009), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membulatkan s_{\overline{60}|0,005} menjadi 69,77 sehingga menimbulkan galat puluhan ribu rupiah.</p>
  </details>

  <details>
  <summary><h3>C. Analisis sensitivitas perubahan suku bunga ±1% per tahun</h3></summary>
  <p><strong>Catatan:</strong> Mengukur rentang hasil akhir pada skenario konservatif (5%/tahun) dan optimistis (7%/tahun).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tiga skenario suku bunga secara berdampingan untuk menilai risiko selisih saldo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario rendah: nominal 5%/tahun (i = 0,05/12).</li>
    <li>Skenario dasar: nominal 6%/tahun (i = 0,06/12).</li>
    <li>Skenario tinggi: nominal 7%/tahun (i = 0,07/12).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sensitivitas adalah selisih FV_tinggi - FV_rendah terhadap perubahan suku bunga ±1% per tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung FV(i) = R · s_{\overline{60}|i} untuk masing-masing tingkat bunga bulanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 5%/tahun, FV = Rp170.015.207,10 (selisih Rp-4.409.869,17). Pada 6%/tahun, FV = Rp174.425.076,27. Pada 7%/tahun, FV = Rp178.982.254,12 (selisih +Rp4.557.177,85). Rentang total Rp8.967.047,02. Latihan: hitung persentase selisih FV_tinggi terhadap FV_dasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan suku bunga di tengah periode (lihat Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 5C dan Subbab 18B. Sumber: Chan & Tse (2022), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan i bulanan sebesar 1% penuh alih-alih 1%/12 = 0,0833% per bulan.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi alternatif: percepatan target menjadi 48 bulan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kenaikan setoran yang dibutuhkan jika target saldo Subbab 18B ingin dicapai 1 tahun lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efisiensi pokok dan beban bulanan antara rencana 60 bulan dan rencana 48 bulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung R_{48} = FV / s_{\overline{48}|0,005}.</li>
    <li>Membandingkan total pokok 48·R_{48} vs 60·R_{60}.</li>
    <li>Menjelaskan mengapa total pokok naik walau selesai lebih cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada target saldo akhir yang sama, memperpendek masa menabung mengurangi waktu majemuk sehingga porsi pokok yang disetor wajib meningkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R_{48} = FV / s_{\overline{48}|0,005}; ΔPokok = 48·R_{48} - 60·R_{60}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mencapai Rp174.425.076,27 dalam 48 bulan (i = 0,5%/bulan), R_{48} = Rp3.224.252,60/bulan. Total pokok yang disetor Rp154.764.124,88, lebih tinggi Rp4.764.124,88 daripada rencana 60 bulan karena kehilangan 12 bulan bunga majemuk. Latihan: hitung berapa besar bunga pada rencana 48 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai biaya peluang kas tambahan bulanan di luar skema ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan terpadu Bab 5 dan Bab 16. Sumber: Vaaler dkk. (2019), Bab 3 bagian 3.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menyelesaikan tabungan lebih cepat akan mengurangi total uang yang disetor.</p>
  </details>

  <details>
  <summary><h3>E. Penyusunan ringkasan keputusan kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil analisis kasus secara padat untuk mendukung pilihan akhir penabung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan rekomendasi akhir yang terukur lengkap dengan batasan asumsi dan tindak lanjut ke buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap perbandingan 60 bulan vs 48 bulan.</li>
    <li>Peringatan asumsi suku bunga konstan.</li>
    <li>Arah kelanjutan ke Buku 07 (anuitas di muka/ditunda) dan Buku 08 (bertumbuh/perpetuitas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan keputusan wajib menyebutkan angka hasil akhir, selisih risiko bunga, dan asumsi pembatas secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format ringkas: Target | Tenor | Setoran/bln | Total Pokok | Total Bunga | Rentang ±1%/thn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ringkasan: untuk target Rp174.425.076,27, skema 60 bulan menuntut Rp2.500.000,00/bulan (pokok Rp150.000.000,00, bunga Rp24.425.076,27), sedangkan skema 48 bulan menuntut Rp3.224.252,60/bulan (pokok Rp154.764.124,88). Jika penabung ingin memulai setoran pada awal bulan alih-alih akhir bulan, lanjutkan ke Buku 07. Latihan: tulis rekomendasi singkat 3 kalimat berdasarkan batas kas bulanan Rp3.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh cakupan Blueprint Buku 06 tanpa melangkah ke materi Buku 07 maupun Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Blueprint Buku 06; jembatan langsung menuju Buku 07 (Anuitas di Muka dan Ditunda). Sumber: Broverman (2017), Bab 2; Kellison (2009), Bab 3; Vaaler dkk. (2019), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup kajian kasus tanpa mencantumkan asumsi bunga konstan atau tanpa menghubungkan batas cakupan ke seri berikutnya.</p>
  </details>

</details>
