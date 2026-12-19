<h1>Kurva yang Menentukan Umur: Kelelahan, Batas Daya Tahan, dan Faktor Marin</h1>
<h2>Daftar Bab Buku 42</h2>
<p><strong>Batas Cakupan:</strong> Fenomena kelelahan dan mekanismenya; kurva S-N (Basquin) dan batas daya tahan (endurance limit); faktor Marin: jenis beban (k_c), ukuran (k_b), kondisi permukaan (k_a), temperatur (k_d), keandalan (k_e), dan efek lain-lain (k_f); pemakaian K_f (dari K_t dan q) pada kelelahan; jenis beban siklik (fully reversed, repeated, fluctuating); poros berputar lentur murni; kurva S-N aluminium; korosi-lelah dan batas sambungan las FAT. TIDAK membahas kriteria tegangan rata-rata secara lengkap (milik Buku 43), kegagalan creep (Buku 45), maupun mekanika retakan Paris (Buku 46).</p>

<details><summary><h2>Bab 1: Fenomena Kelelahan Logam dan Mekanisme Awal Retak Lelah Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menjelaskan mengapa komponen logam dapat patah di bawah tegangan yang jauh lebih rendah daripada kekuatan luluh maupun kekuatan tarik statiknya.</p>
<details><summary><h3>A. Mengapa Komponen Patah di Bawah Beban Statik Izin</h3></summary>
<p><strong>Catatan:</strong> Membedakan kegagalan statik tunggal dari akumulasi kerusakan akibat beban berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan ciri utama patah lelah pada komponen mesin berputar.</p>
<h4>Poin bahasan</h4><ul><li>Kegagalan terjadi setelah ribuan hingga jutaan siklus beban.</li><li>Tegangan kerja berada di dalam batas elastis nominal.</li><li>Tidak ada deformasi plastis global yang memperingatkan sebelum patah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelelahan (fatigue) = kerusakan progresif lokal akibat tegangan atau regangan siklik.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah beban komponen bersifat tetap atau berulang sebelum memilih kriteria statik (Buku 38) vs kelelahan (Buku 42).</p>
<h4>Contoh &amp; latihan</h4><p>Poros baja karbon dengan Sy = 350 MPa yang hanya memikul tegangan lentur bolak-balik 220 MPa tetap dapat patah setelah 500.000 siklus meskipun tampak aman secara statik. Latihan: sifat beban apa yang memicu patah lelah? (kunci: beban siklik/berulang).</p>
<h4>Batas Cakupan</h4><p>Mekanika perambatan retak Paris dibahas pada Buku 46.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar bagi seluruh analisis kurva S-N (Bab 3) dan faktor Marin (Bab 4–7).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Shigley's MED, 11th ed., Sec. 6-1; Dowling (2013), 4th ed., Bab 9.</p>
</details>
<details><summary><h3>B. Tiga Tahap Kelelahan: Inisiasi, Propagasi, dan Patah Akhir</h3></summary>
<p><strong>Catatan:</strong> Memetakan tanda fisik khas permukaan patahan lelah (beach marks dan zona kasar).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali permukaan patahan lelah saat inspeksi kegagalan di bengkel.</p>
<h4>Poin bahasan</h4><ul><li>Tahap 1: inisiasi retak mikro di permukaan/takik (pita slip).</li><li>Tahap 2: perambatan stabil dengan pola beach marks / striations.</li><li>Tahap 3: patah akhir cepat (fast fracture) bertekstur kasar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Beach marks = garis batas perkembangan retak makroskopis; fast fracture zone = sisa penampang yang tak lagi kuat menahan beban.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat memeriksa poros patah: area halus mengkilap menandakan progres lelah; area kasar menandakan luas sisa saat patah akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Jika area kasar fast fracture kecil (~20% luas), berarti tegangan nominal kerja relatif rendah tetapi umur lelah habis; bila besar (~60%), beban kerja terlalu tinggi. Latihan: di mana lokasi umum tahap 1 inisiasi retak dimulai? (kunci: di permukaan bebas atau akar takik).</p>
<h4>Batas Cakupan</h4><p>Analisis fraktografi mikroskopis SEM berada di rumpun Ilmu Material.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kegagalan permukaan ke faktor k_a (Bab 6).</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 11, Failure Analysis and Prevention; Callister & Rethwisch (2020), Sec. 8.8.</p>
</details>
<details><summary><h3>C. Kelelahan Siklus Rendah (LCF) vs Siklus Tinggi (HCF)</h3></summary>
<p><strong>Catatan:</strong> Memisahkan domain regangan plastis (N < 10^3) dari domain tegangan elastis (N >= 10^3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih pendekatan stress-life (S-N) untuk domain HCF.</p>
<h4>Poin bahasan</h4><ul><li>LCF (N < 10^3 siklus): deformasi plastis signifikan, pendekatan Coffin-Manson.</li><li>HCF (N >= 10^3 hingga > 10^6 siklus): dominan elastis, pendekatan kurva S-N (Basquin).</li><li>Transisi umum di sekitar 10^3 siklus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N = jumlah siklus beban hingga patah.</p>
<h4>Rumus &amp; prosedur</h4><p>Buku 42 berfokus pada pendekatan stress-life (S-N) untuk HCF (N >= 10^3 siklus).</p>
<h4>Contoh &amp; latihan</h4><p>Poros motor listrik berputar 1500 rpm menempuh 10^6 siklus hanya dalam 11,1 jam! Itulah sebabnya poros wajib dirancang pada rezim HCF umur tak terhingga. Latihan: berapa menit waktu yang dibutuhkan poros 3000 rpm untuk mencapai 10^6 siklus? (kunci: 333,3 menit atau 5,56 jam).</p>
<h4>Batas Cakupan</h4><p>Pendekatan regangan-umur (strain-life) LCF di luar fokus utama buku ini.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 3 (kurva S-N).</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.2; Budynas & Nisbett (2020), Sec. 6-2.</p>
</details>
<details><summary><h3>D. Mengapa Kekuatan Lelah Bersifat Statistik dan Tersebar Lebar</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan sebaran acak hasil uji kelelahan akibat cacat mikro dan ketidakhomogenan logam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami perlunya faktor keandalan k_e dalam desain kelelahan.</p>
<h4>Poin bahasan</h4><ul><li>Dua spesimen identik dapat patah pada jumlah siklus berbeda jauh.</li><li>Standar deviasi batas daya tahan baja umumnya sekitar 8%.</li><li>Kurva S-N laboratorium standar merepresentasikan peluang selamat 50%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peluang keandalan R (50%, 90%, 99%, 99,9%).</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan memakai nilai uji rata-rata (50%) untuk komponen kritis tanpa koreksi keandalan k_e (Bab 7).</p>
<h4>Contoh &amp; latihan</h4><p>Jika rata-rata S_e' = 300 MPa dengan simpangan baku 8% (24 MPa), perancangan keandalan 99% menuntut pengurangan sebesar 2,326 * 24 = 55,8 MPa -> faktor k_e = 0,814. Latihan: hitung nilai S_e pada 99% bila S_e' = 300 MPa (kunci: 244,2 MPa).</p>
<h4>Batas Cakupan</h4><p>Analisis distribusi Weibull penuh berada di rumpun Statistika Terapan.</p>
<h4>Keterkaitan</h4><p>Dasar bagi Bab 7 (faktor keandalan k_e).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9, Table 6-4.</p>
</details>
<details><summary><h3>E. Peta Cakupan Buku 42 terhadap Buku 43 dan 46</h3></summary>
<p><strong>Catatan:</strong> Menegaskan batasan kerja antara batas daya tahan terkoreksi (Buku 42), diagram tegangan rata-rata (Buku 43), dan mekanika retakan (Buku 46).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan setiap rumus kelelahan pada buku yang tepat.</p>
<h4>Poin bahasan</h4><ul><li>Buku 42: siklus tegangan, kurva S-N, S_e', faktor Marin (k_a–k_f), dan K_f.</li><li>Buku 43: kriteria Goodman, Gerber, Soderberg, dan beban multi-sumbu.</li><li>Buku 46: laju tumbuh retak Paris da/dN.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas disiplin tiga buku seri kelelahan dan retakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Buku 42 untuk mendapatkan S_e terkoreksi dan K_f sebelum masuk diagram Goodman di Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk poros berputar dengan lentur murni bolak-balik (sigma_m = 0), analisis dapat selesai di Buku 42 (Bab 11). Jika ada torsi konstan tambahan, teruskan ke Buku 43. Latihan: buku mana yang membahas laju tumbuh retak las? (kunci: Buku 46).</p>
<h4>Batas Cakupan</h4><p>Mencegah tumpang tindih topik lintas buku.</p>
<h4>Keterkaitan</h4><p>Menjadi panduan navigasi hingga Bab 18.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 6.</p>
</details>
</details>

<details><summary><h2>Bab 2: Siklus Tegangan Murni Bolak-Balik, Berulang, dan Berfluktuasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan parameter dasar gelombang tegangan terhadap waktu: sigma_max, sigma_min, sigma_a, sigma_m, dan rasio tegangan R.</p>
<details><summary><h3>A. Definisi Tegangan Maksimum, Minimum, Amplitudo, dan Rata-Rata</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak empat parameter kunci dari grafik tegangan-waktu siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sigma_m dan sigma_a secara tepat dari sigma_max dan sigma_min.</p>
<h4>Poin bahasan</h4><ul><li>sigma_m = (sigma_max + sigma_min) / 2.</li><li>sigma_a = |sigma_max - sigma_min| / 2.</li><li>Rentang tegangan Delta_sigma = sigma_max - sigma_min = 2 * sigma_a.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_m = tegangan rata-rata (mean); sigma_a = amplitudo (alternating).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan sigma_max (terbesar aljabar, tarik positif) dan sigma_min (terkecil aljabar, tekan negatif) terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4><p>Siklus antara +140 MPa dan +20 MPa memberi sigma_m = +80 MPa, sigma_a = 60 MPa, dan Delta_sigma = 120 MPa. Latihan: hitung sigma_m dan sigma_a untuk siklus antara +100 MPa dan -60 MPa (kunci: sigma_m = +20 MPa, sigma_a = 80 MPa).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada beban amplitudo konstan (constant amplitude).</p>
<h4>Keterkaitan</h4><p>Dipakai pada seluruh evaluasi kelelahan Bab 9 dan Buku 43.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-7, Eq. (6-36).</p>
</details>
<details><summary><h3>B. Rasio Tegangan R dan Rasio Amplitudo A</h3></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan jenis siklus menggunakan dua bilangan tak berdimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan siklus fully reversed (R = -1) dari repeated (R = 0).</p>
<h4>Poin bahasan</h4><ul><li>R = sigma_min / sigma_max.</li><li>A = sigma_a / sigma_m.</li><li>Fully reversed: R = -1 (sigma_m = 0); repeated: R = 0 (sigma_min = 0); statik: R = +1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R = rasio tegangan; A = rasio amplitudo.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek tanda sigma_min dan sigma_max sebelum membagi.</p>
<h4>Contoh &amp; latihan</h4><p>Poros berputar dengan lentur murni memiliki siklus +100 MPa ke -100 MPa -> R = -1 (fully reversed). Pegas katup tertekan berulang 0 ke -200 MPa -> R = 0 (repeated). Latihan: hitung R untuk siklus +150 MPa ke +50 MPa (kunci: R = 0,333).</p>
<h4>Batas Cakupan</h4><p>Bila sigma_max = 0 (misal tekan murni 0 ke -100 MPa), R menuju tak hingga.</p>
<h4>Keterkaitan</h4><p>Klasifikasi langsung kurva S-N (berbasis R = -1).</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.3; Budynas & Nisbett (2020), Sec. 6-7.</p>
</details>
<details><summary><h3>C. Siklus Bolak-Balik Murni (Fully Reversed) pada Uji Laboratorium</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa semua kurva S-N baku dan batas S_e' selalu diukur pada R = -1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami keterbatasan langsung pemakaian kurva S-N bila sigma_m != 0.</p>
<h4>Poin bahasan</h4><ul><li>Mesin uji balok putar R.R. Moore menghasilkan sigma_m = 0.</li><li>Nilai S_e' berlaku hanya untuk R = -1.</li><li>Bila sigma_m > 0 (tarik), kapasitas amplitudo turun nyata.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R = -1 -> sigma_max = +sigma_a, sigma_min = -sigma_a.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversikan kasus sigma_m != 0 menggunakan kriteria Buku 43; gunakan langsung S_e hanya saat sigma_m = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah poros berputar membawa roda gigi bermomen tetap mengalami tegangan lentur bolak-balik murni R = -1 pada setiap putarannya. Latihan: sebutkan mengapa satu putaran penuh poros menimbulkan satu siklus lentur penuh.</p>
<h4>Batas Cakupan</h4><p>Efek tegangan rata-rata tekan maupun tarik penuh dibahas di Buku 43.</p>
<h4>Keterkaitan</h4><p>Jembatan menuju Bab 3 (S-N) dan Bab 11 (poros berputar).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-2.</p>
</details>
<details><summary><h3>D. Siklus Berulang (Repeated) dan Berfluktuasi (Fluctuating)</h3></summary>
<p><strong>Catatan:</strong> Membedakan siklus satu arah dari nol (R = 0) dan siklus dengan prabeban (R > 0).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali jenis beban siklik pada baut, pegas, dan gigi roda gigi.</p>
<h4>Poin bahasan</h4><ul><li>Gigi roda gigi hanya tertekan di satu sisi -> repeated (R = 0).</li><li>Baut dengan preload mengalami siklus tarik tinggi -> fluctuating (R > 0).</li><li>Kompresor bolak-balik dapat menimbulkan R negatif asimetris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Repeated: sigma_min = 0 -> sigma_a = sigma_m = sigma_max/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kedua komponen sigma_a dan sigma_m untuk diserahterimakan ke Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah gigi roda gigi memikul tegangan akar 0 ke 180 MPa tiap kali bersinggungan -> sigma_m = 90 MPa dan sigma_a = 90 MPa (R = 0). Latihan: hitung sigma_a dan sigma_m untuk baut preload berfluktuasi 300 MPa hingga 380 MPa (kunci: sigma_m = 340 MPa, sigma_a = 40 MPa).</p>
<h4>Batas Cakupan</h4><p>Belum memasukkan metode pencacahan rainflow untuk beban acak.</p>
<h4>Keterkaitan</h4><p>Diperdalam pada Bab 9 dan Bab 13.</p>
<p><strong>Sumber:</strong> Juvinall & Marshek (2020), 7th ed., Bab 8.</p>
</details>
<details><summary><h3>E. Frekuensi Siklus dan Estimasi Total Siklus selama Umur Desain</h3></summary>
<p><strong>Catatan:</strong> Menghitung target N_desain dari kecepatan putar (rpm) dan jam operasi mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah komponen berada di umur terbatas atau umur tak terhingga.</p>
<h4>Poin bahasan</h4><ul><li>N = rpm * 60 * jam_operasi.</li><li>Untuk mesin kontinu (8 jam/hari x 250 hari x 10 tahun = 20.000 jam), putaran 1000 rpm memberi 1,2 x 10^9 siklus!</li><li>Mayoritas poros industri wajib dirancang infinite life.</li></ul>
<h4>Definisi &amp; notasi</h4><p>N_desain = total siklus selama umur layanan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung N_desain terlebih dahulu sebelum membuka kurva S-N.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas angin industri berputar 1450 rpm selama 5 tahun (8760 jam/tahun kontinu) mencapai N = 1450 * 60 * 43.800 = 3,81 x 10^9 siklus. Latihan: hitung N untuk poros yang berputar 600 rpm selama 1000 jam (kunci: 3,6 x 10^7 siklus).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas korosi-lelah laju rendah.</p>
<h4>Keterkaitan</h4><p>Penting bagi pemilihan target siklus aluminium Bab 16.</p>
<p><strong>Sumber:</strong> Norton (2020), Machine Design, 6th ed., Bab 6.</p>
</details>
</details>

<details><summary><h2>Bab 3: Kurva S-N dan Batas Daya Tahan (Endurance Limit) Baja</h2></summary>
<p><strong>Catatan:</strong> Menguraikan kurva Wöhler (S-N), estimasi batas daya tahan laboratorium S_e' baja, dan persamaan Basquin untuk umur terbatas.</p>
<details><summary><h3>A. Anatomi Kurva S-N Baja (Skala Log-Log)</h3></summary>
<p><strong>Catatan:</strong> Membaca tiga zona kurva S-N: LCF (< 10^3), HCF umur terbatas (10^3–10^6), dan dataran tak terhingga (>= 10^6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kekuatan lelah S_f pada jumlah siklus target N.</p>
<h4>Poin bahasan</h4><ul><li>Sumbu horizontal: log(N); sumbu vertikal: log(S_f).</li><li>Lutut kurva (knee) baja karbon berada di sekitar 10^6 siklus.</li><li>Di bawah S_e, baja secara teoretis mampu bertahan tak terhingga.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_e' = batas daya tahan spesimen uji poles halus R.R. Moore (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Tarik garis vertikal dari N target ke kurva S-N untuk membaca S_f.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kurva S-N baja, tegangan sedikit di atas S_e (misal +15%) bisa memangkas umur dari tak terhingga menjadi hanya ratusan ribu siklus. Latihan: di jumlah siklus berapa garis mendatar batas daya tahan baja umumnya dimulai? (kunci: sekitar 10^6 siklus).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada suhu ruang tanpa lingkungan korosif.</p>
<h4>Keterkaitan</h4><p>Memisahkan baja (punya S_e) dari aluminium (Bab 16).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-2 & 6-3; CAEFlo (2025).</p>
</details>
<details><summary><h3>B. Estimasi Awal Batas Daya Tahan S_e&#x27; dari Kekuatan Tarik S_ut</h3></summary>
<p><strong>Catatan:</strong> Rumus empiris klasik Shigley saat data uji S-N baja belum tersedia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung S_e' secara cepat dengan batas atas 700 MPa (100 ksi).</p>
<h4>Poin bahasan</h4><ul><li>S_ut <= 1400 MPa: S_e' = 0,5 * S_ut.</li><li>S_ut > 1400 MPa: S_e' = 700 MPa.</li><li>Batas atas mencegah over-prediction pada baja ultra-kuat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_ut = kekuatan tarik ultimit (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek apakah S_ut <= 1400 MPa sebelum mengalikan 0,5.</p>
<h4>Contoh &amp; latihan</h4><p>Baja AISI 1045 (S_ut = 625 MPa) memiliki estimasi S_e' = 312,5 MPa. Baja perkakas S_ut = 1600 MPa (> 1400 MPa) dibatasi pada S_e' = 700 MPa. Latihan: hitung S_e' untuk baja S_ut = 1020 MPa (kunci: 510,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Hanya estimasi awal untuk spesimen poles halus diameter ~7,6 mm.</p>
<h4>Keterkaitan</h4><p>Wajib dikoreksi faktor Marin (Bab 4–7) sebelum dipakai pada komponen nyata.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-10); MSTECH (2026).</p>
</details>
<details><summary><h3>C. Persamaan Basquin untuk Umur Terbatas (10^3 &lt;= N &lt;= 10^6)</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan dua titik (10^3, f*S_ut) dan (10^6, S_e) menjadi persamaan pangkat S_f = a * N^b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kekuatan lelah S_f maupun perkiraan umur N dari amplitudo tegangan sigma_a.</p>
<h4>Poin bahasan</h4><ul><li>a = (f * S_ut)^2 / S_e.</li><li>b = -(1/3) * log10(f * S_ut / S_e).</li><li>N = (sigma_a / a)^(1/b).</li></ul>
<h4>Definisi &amp; notasi</h4><p>f = fraksi kekuatan lelah pada 10^3 siklus (sering didekati 0,9 untuk baja sedang, atau Fig. 6-18 Shigley).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung a dan b memakai S_e terkoreksi (bukan S_e'!), lalu evaluasi N = (sigma_a/a)^(1/b).</p>
<h4>Contoh &amp; latihan</h4><p>Baja S_ut = 600 MPa, f = 0,9 (f*S_ut = 540 MPa), S_e = 174 MPa memberi a = 1676 MPa dan b = -0,164. Pada sigma_a = 250 MPa, perkiraan umur N = 109,6x10^3 siklus. Latihan: hitung S_f pada N = 10^5 siklus memakai a dan b yang sama (kunci: 253,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak valid di bawah 10^3 siklus atau jika sigma_a <= S_e.</p>
<h4>Keterkaitan</h4><p>Dipakai pada studi kasus Bab 14 dan latihan Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-13) to (6-16); MSTECH (2026).</p>
</details>
<details><summary><h3>D. Hubungan Kekerasan Brinell (HB) dengan S_ut dan S_e&#x27;</h3></summary>
<p><strong>Catatan:</strong> Estimasi cepat S_ut = 3,4 * HB (MPa) untuk baja karbon saat uji tarik belum dilakukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir S_e' dari hasil uji kekerasan portabel di bengkel.</p>
<h4>Poin bahasan</h4><ul><li>S_ut ~ 3,4 * HB (MPa) (valid untuk HB <= 400).</li><li>S_e' ~ 1,7 * HB (MPa) selama HB <= 400.</li><li>Sangat berguna untuk audit poros lama tanpa sertifikat material.</li></ul>
<h4>Definisi &amp; notasi</h4><p>HB = kekerasan Brinell.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukur HB di zona tak berbeban, konversi ke S_ut, lalu hitung S_e'.</p>
<h4>Contoh &amp; latihan</h4><p>Poros tua dengan hasil uji kekerasan 300 HB diperkirakan memiliki S_ut = 1020 MPa dan S_e' = 510 MPa. Latihan: taksir S_ut dan S_e' untuk baja 200 HB (kunci: S_ut = 680 MPa, S_e' = 340 MPa).</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk baja karbon dan baja paduan rendah.</p>
<h4>Keterkaitan</h4><p>Membantu pemeriksaan silang data material.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (2-21).</p>
</details>
<details><summary><h3>E. Mengapa Kekuatan Lelah Baja Ultra-Kuat Tidak Naik Linear</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan efek inklusi non-logam dan sensitivitas cacat mikro pada baja di atas 1400 MPa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari harapan palsu dari pemakaian baja sangat keras pada komponen permukaan kasar.</p>
<h4>Poin bahasan</h4><ul><li>Inklusi mikro berperilaku seperti retak internal.</li><li>Faktor permukaan k_a juga turun tajam saat S_ut naik.</li><li>Batas 700 MPa mencerminkan plateau empiris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Plateau endurance limit pada S_ut > 1400 MPa.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa produk k_a * S_e' saat membandingkan baja 1000 MPa vs 1600 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk permukaan hot-rolled atau bubut kasar, menaikkan S_ut di atas 1200 MPa sering kali hampir tidak menambah batas daya tahan aktual! Latihan: mengapa grinding/polishing wajib bila memakai baja ultra-kuat?</p>
<h4>Batas Cakupan</h4><p>Khusus baja struktural/permesinan standar.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 6 (k_a) dan Bab 10 (tegangan sisa).</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.6; MSTECH (2026).</p>
</details>
</details>

<details><summary><h2>Bab 4: Faktor Marin Jenis Beban dan Perbedaan Lentur, Aksial, serta Torsi</h2></summary>
<p><strong>Catatan:</strong> Memulai rangkaian faktor koreksi Marin (S_e = k_a*k_b*k_c*k_d*k_e*k_f*S_e') dengan faktor jenis beban k_c.</p>
<details><summary><h3>A. Persamaan Induk Marin (S_e = k_a*k_b*k_c*k_d*k_e*k_f*S_e&#x27;)</h3></summary>
<p><strong>Catatan:</strong> Memetakan keenam faktor pengurang dari spesimen ideal menuju komponen mesin aktual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung S_e komponen dengan seluruh faktor terpasang secara sistematis.</p>
<h4>Poin bahasan</h4><ul><li>k_a: permukaan; k_b: ukuran; k_c: jenis beban.</li><li>k_d: temperatur; k_e: keandalan; k_f: efek lain-lain.</li><li>Semua faktor bernilai <= 1 (kecuali k_d tertentu atau perlakuan khusus).</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_e = batas daya tahan terkoreksi komponen nyata (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan keenam faktor terhadap S_e' secara berurutan dan laporkan setiap nilai faktornya.</p>
<h4>Contoh &amp; latihan</h4><p>Gabungan faktor Marin sering memangkas S_e hingga hanya 40–60% dari S_e' laboratorium! Latihan: jika S_e' = 300 MPa dan hasil kali seluruh faktor k adalah 0,55, hitung S_e (kunci: 165,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Seluruh nilai faktor k mengikuti Shigley 11th ed. Bab 6.</p>
<h4>Keterkaitan</h4><p>Kerangka kerja utama untuk Bab 4, 5, 6, 7, dan latihan Bab 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-17); CAEFlo (2025).</p>
</details>
<details><summary><h3>B. Nilai Faktor Jenis Beban k_c untuk Lentur, Aksial, dan Torsi</h3></summary>
<p><strong>Catatan:</strong> Menyajikan angka baku Shigley Eq. (6-25) untuk tiga mode pembebanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih k_c tepat sesuai tegangan dominan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Lentur (bending): k_c = 1,0.</li><li>Aksial (axial): k_c = 0,85.</li><li>Torsi (torsion): k_c = 0,59 (berasal dari 1/sqrt(3) ~ 0,577 kriteria von Mises).</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_c = faktor modifikasi jenis beban (tak berdimensi).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila torsi murni, kalikan k_c = 0,59 untuk memperoleh batas lelah geser S_se.</p>
<h4>Contoh &amp; latihan</h4><p>Baja dengan S_e' = 300 MPa memiliki batas lelah aksial sekitar 255 MPa (sebelum k lain) dan torsi murni sekitar 177 MPa. Latihan: hitung k_c*S_e' untuk beban torsi murni bila S_e' = 400 MPa (kunci: 236,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Untuk beban kombinasi lentur + torsi, pakai k_c = 1,0 lalu gabungkan tegangan secara von Mises (Buku 43).</p>
<h4>Keterkaitan</h4><p>Menghindarkan kesalahan memasukkan k_c = 0,59 ke lentur.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-25); MSTECH (2026).</p>
</details>
<details><summary><h3>C. Mengapa Beban Aksial Lebih Lemah dari Lentur (k_c = 0,85)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan volume material bertegangan puncak pada tarik aksial dibanding lentur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alasan fisis mengapa seluruh penampang aksial teruji cacat secara bersamaan.</p>
<h4>Poin bahasan</h4><ul><li>Pada lentur, tegangan maksimum hanya di serat kulit terluar.</li><li>Pada aksial, 100% luas penampang memikul tegangan maksimum seragam.</li><li>Peluang menemukan cacat mikro kritis lebih besar + risiko eksentrisitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efek volume terbebani (statistical size effect).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan k_c = 0,85 dipasang sekaligus k_b = 1,0 untuk beban aksial murni.</p>
<h4>Contoh &amp; latihan</h4><p>Batang tarik berulir mengalami tegangan tinggi di seluruh inti penampang sehingga lebih sensitif terhadap inklusi internal dibanding balok lentur. Latihan: sebutkan nilai k_b khusus beban aksial (kunci: k_b = 1,0).</p>
<h4>Batas Cakupan</h4><p>Diperjelas bersama Bab 5 (k_b).</p>
<h4>Keterkaitan</h4><p>Mencegah salah pasang k_b pada batang aksial.</p>
<p><strong>Sumber:</strong> Juvinall & Marshek (2020), Sec. 8.3.</p>
</details>
<details><summary><h3>D. Hubungan k_c Torsi (0,59) dengan Kriteria Energi Distorsi von Mises</h3></summary>
<p><strong>Catatan:</strong> Menurunkan asal angka 0,59 dari rasio geser-normal 1/sqrt(3) = 0,577.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa tidak boleh membagi lagi dengan sqrt(3) saat memakai S_se.</p>
<h4>Poin bahasan</h4><ul><li>Di bawah von Mises, luluh geser = 0,577 * luluh tarik.</li><li>Secara eksperimental untuk baja, rasionya ~0,59.</li><li>Maka tau_a langsung dibandingkan dengan S_se (tanpa faktor sqrt(3) ganda).</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_se = batas daya tahan geser torsi (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika memakai tegangan von Mises ekivalen, gunakan k_c = 1,0 dan S_e lentur.</p>
<h4>Contoh &amp; latihan</h4><p>Poros torsi murni dengan S_se = 150 MPa dibandingkan langsung terhadap K_fs * tau_a. Latihan: mengapa mengalikan k_c = 0,59 lalu membandingkannya dengan tau_vm = sqrt(3)*tau adalah kesalahan? (kunci: menghitung penalti sqrt(3) dua kali!).</p>
<h4>Batas Cakupan</h4><p>Kesalahan paling sering pada analisis poros torsi.</p>
<h4>Keterkaitan</h4><p>Menyiapkan transisi bersih menuju Buku 43.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-14.</p>
</details>
<details><summary><h3>E. Ringkasan Pemilihan k_c untuk Kasus Kombinasi</h3></summary>
<p><strong>Catatan:</strong> Aturan praktis menentukan k_c bila lentur, aksial, dan torsi hadir bersamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih jalur von Mises ekivalen yang paling bersih.</p>
<h4>Poin bahasan</h4><ul><li>Kombinasi lentur + torsi: pakai k_c = 1,0 dan hitung sigma_a' (von Mises).</li><li>Lentur + aksial: pakai k_c = 1,0 atau bagi beban aksial dengan 0,85 sebelum dijumlah.</li><li>Torsi murni: pakai k_c = 0,59.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jalur tegangan ekivalen von Mises.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu catat basis (normal atau geser) tepat di samping nilai k_c.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros gearbox yang menahan momen lentur dan torsi bersamaan, pakai k_c = 1,0 pada perhitungan S_e, lalu terapkan kriteria Buku 43. Latihan: sebutkan nilai k_c untuk batang piston aksial murni (kunci: 0,85).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada beban sefase (in-phase).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju faktor ukuran k_b (Bab 5).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9 & 6-14.</p>
</details>
</details>

<details><summary><h2>Bab 5: Faktor Marin Ukuran dan Pengaruh Diameter Poros terhadap Batas Daya Tahan</h2></summary>
<p><strong>Catatan:</strong> Mengapa poros berdiameter besar selalu memiliki batas daya tahan lebih rendah dibanding spesimen uji kecil 7,6 mm.</p>
<details><summary><h3>A. Rumus Faktor Ukuran k_b untuk Poros Berputar Bulat</h3></summary>
<p><strong>Catatan:</strong> Persamaan pangkat Shigley Eq. (6-19) dalam satuan milimeter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung k_b secara akurat pada rentang 2,79 mm hingga 254 mm.</p>
<h4>Poin bahasan</h4><ul><li>2,79 <= d <= 51 mm: k_b = 1,24 * d^(-0,107).</li><li>51 < d <= 254 mm: k_b = 1,51 * d^(-0,157).</li><li>Untuk d > 254 mm gunakan estimasi konservatif atau data uji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d = diameter poros bulat berputar (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Cek batas d = 51 mm terlebih dahulu untuk memilih pasangan koefisien yang tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 30 mm memberi k_b = 1,24*(30)^(-0,107) = 0,862. Poros d = 80 mm memberi k_b = 1,51*(80)^(-0,157) = 0,759. Latihan: hitung k_b untuk d = 50 mm (kunci: 0,816).</p>
<h4>Batas Cakupan</h4><p>Hanya untuk beban lentur dan torsi; aksial selalu k_b = 1,0.</p>
<h4>Keterkaitan</h4><p>Dipakai pada studi kasus Bab 11 dan 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-19); MSTECH (2026).</p>
</details>
<details><summary><h3>B. Diameter Ekivalen d_e untuk Poros Tidak Berputar</h3></summary>
<p><strong>Catatan:</strong> Menghitung d_e berdasarkan kriteria luas 95% tegangan puncak (A_0,95).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan k_b untuk balok persegi atau poros bulat diam berbeban lentur.</p>
<h4>Poin bahasan</h4><ul><li>Bulat solid tidak berputar: d_e = 0,370 * d.</li><li>Persegi (h x b): d_e = 0,808 * sqrt(h * b).</li><li>Substitusikan d_e ke rumus k_b bulat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_e = diameter ekivalen (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah memperoleh d_e, cek rentang 2,79–51 mm vs 51–254 mm lalu hitung k_b.</p>
<h4>Contoh &amp; latihan</h4><p>Poros diam d = 30 mm memberi d_e = 11,1 mm sehingga k_b = 0,958 (lebih tinggi dari poros berputar 0,862!). Latihan: hitung d_e untuk balok persegi 20 mm x 40 mm (kunci: 22,9 mm).</p>
<h4>Batas Cakupan</h4><p>Khusus lentur; untuk torsi batang bulat diam tetap pakai d aktual.</p>
<h4>Keterkaitan</h4><p>Menjelaskan perbedaan berputar vs diam.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-23) & (6-24).</p>
</details>
<details><summary><h3>C. Alasan Fisik Efek Ukuran (Volume Tegangan Tinggi)</h3></summary>
<p><strong>Catatan:</strong> Mengapa komponen besar lebih berpeluang memuat cacat mikro kritis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa k_b terus menurun saat diameter membesar.</p>
<h4>Poin bahasan</h4><ul><li>Gradien tegangan lebih landai pada poros besar.</li><li>Volume material dekat puncak tegangan tumbuh cepat.</li><li>Probabilitas adanya inklusi tajam di kulit luar meningkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Statistical volume effect.</p>
<h4>Rumus &amp; prosedur</h4><p>Waspadai penurunan tajam k_b pada poros turbin atau propeller kapal berdiameter besar.</p>
<h4>Contoh &amp; latihan</h4><p>Poros berputar d = 200 mm hanya memiliki k_b = 1,51*(200)^(-0,157) = 0,657 (kehilangan 34% batas daya tahan hanya dari ukuran!). Latihan: mengapa aksial murni memakai k_b = 1,0? (kunci: efek gradien/volume sudah diwakili oleh k_c = 0,85).</p>
<h4>Batas Cakupan</h4><p>Konsep statistik dasar.</p>
<h4>Keterkaitan</h4><p>Terhubung dengan Bab 1D dan 4C.</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.6.</p>
</details>
<details><summary><h3>D. Kesalahan Memakai k_b &lt; 1 pada Beban Aksial Murni</h3></summary>
<p><strong>Catatan:</strong> Mencegah penalti ukuran ganda pada batang tarik/tekan siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan k_b = 1,0 selalu dipakai pada batang aksial.</p>
<h4>Poin bahasan</h4><ul><li>Shigley secara eksplisit menetapkan k_b = 1,0 untuk beban aksial.</li><li>Penurunan akibat keseragaman tegangan ditangani k_c = 0,85.</li><li>Memakai k_b < 1 terlalu konservatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aksial: k_b = 1,0; k_c = 0,85.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek mode beban sebelum mengaktifkan rumus pangkat k_b.</p>
<h4>Contoh &amp; latihan</h4><p>Batang tarik berdiameter 50 mm memakai k_b = 1,0 dan k_c = 0,85 (produk 0,85), bukan 0,816*0,85 = 0,694. Latihan: sebutkan dua parameter Marin untuk poros lentur d = 50 mm berputar (kunci: k_c = 1,0 dan k_b = 0,816).</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh batang aksial homogen.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 4C.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
<details><summary><h3>E. Titik Acuan d = 7,62 mm (0,30 in) Spesimen R.R. Moore</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan mengapa rumus memberi k_b ~ 1,0 tepat di ukuran spesimen laboratorium.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melakukan cek kewajaran rumus pangkat dengan titik referensi.</p>
<h4>Poin bahasan</h4><ul><li>1,24 * (7,62)^(-0,107) = 0,998 ~ 1,00.</li><li>Untuk d < 2,79 mm, batasi k_b <= 1,0.</li><li>Bukti konsistensi rumus terhadap data lab.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_ref = 7,62 mm.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan d = 7,62 mm sebagai sanity check cepat bahwa Anda tidak salah menyalin eksponen negatif.</p>
<h4>Contoh &amp; latihan</h4><p>Evaluasi pada d = 7,62 mm memberi 0,998. Bila rumus Anda memberi 1,50 atau 0,50 di d = 7,62 mm, pasti ada salah ketik! Latihan: hitung k_b di batas transisi d = 51 mm dari kedua rumus (kunci: 0,814 dan 0,814).</p>
<h4>Batas Cakupan</h4><p>Menutup verifikasi rumus ukuran.</p>
<h4>Keterkaitan</h4><p>Menuju faktor permukaan k_a (Bab 6).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-19).</p>
</details>
</details>

<details><summary><h2>Bab 6: Faktor Marin Kondisi Permukaan: Gerinda, Bubut, dan Korosi</h2></summary>
<p><strong>Catatan:</strong> Mengapa permukaan kasar adalah faktor Marin paling merusak pada baja berkekuatan tinggi.</p>
<details><summary><h3>A. Persamaan Pangkat Faktor Permukaan k_a = a * S_ut^b</h3></summary>
<p><strong>Catatan:</strong> Tabel koefisien Shigley Table 6-2 dalam satuan MPa untuk empat kelas permukaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung k_a secara akurat dari proses manufaktur komponen.</p>
<h4>Poin bahasan</h4><ul><li>Ground (gerinda): a = 1,58; b = -0,085.</li><li>Machined / cold-drawn: a = 4,51; b = -0,265.</li><li>Hot-rolled: a = 57,7; b = -0,718.</li><li>As-forged: a = 272; b = -0,995.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_ut dalam MPa; hasil k_a dibatasi <= 1,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih baris proses akhir terkasar pada zona bertegangan maksimum komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Baja S_ut = 600 MPa: ground memberi k_a = 0,917; machined memberi 0,828; hot-rolled memberi 0,584. Latihan: hitung k_a machined untuk S_ut = 1000 MPa (kunci: 0,723).</p>
<h4>Batas Cakupan</h4><p>Koefisien khusus untuk baja (MSTECH/Shigley Table 6-2).</p>
<h4>Keterkaitan</h4><p>Dipakai pada seluruh contoh Bab 11, 14, dan 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 6-2; MSTECH (2026).</p>
</details>
<details><summary><h3>B. Sensitivitas Baja Kuat terhadap Kekasaran Permukaan</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kurva k_a menurun makin curam seiring naiknya S_ut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alasan praktis memoles area kritis baja paduan tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Pada S_ut = 1200 MPa, permukaan as-forged menyisakan k_a hanya 0,235!</li><li>Gerinda halus mempertahankan k_a di atas 0,86.</li><li>Investasi pemolesan jauh lebih murah dari mengganti baja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penalti kekasaran tinggi pada S_ut tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi k_a untuk dua pilihan finishing sebelum menaikkan grade baja.</p>
<h4>Contoh &amp; latihan</h4><p>Baja S_ut = 1200 MPa berpermukaan hot-rolled memiliki k_a = 0,355 sehingga S_e' = 600 MPa langsung tergerus menjadi 213 MPa! Latihan: berapa k_a jika digerinda halus (kunci: 0,865 -> S_e naik ke 519 MPa).</p>
<h4>Batas Cakupan</h4><p>Cukup gerinda/poles zona akar fillet atau bentang bermomen tinggi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan ke Bab 17 Buku 39.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Fig. 6-19.</p>
</details>
<details><summary><h3>C. Dampak Arah Goresan Pemesinan terhadap Inisiasi Retak</h3></summary>
<p><strong>Catatan:</strong> Membedakan goresan melingkar hasil bubut dari pemolesan aksial sejajar tegangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan instruksi pemolesan yang tepat di gambar kerja.</p>
<h4>Poin bahasan</h4><ul><li>Goresan melintang sumbu beban bertindak seperti takik mikro.</li><li>Poles searah sumbu beban menekan pembentukan retak lelah.</li><li>Pada poros berputar, permukaan fillet paling peka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Arah lay kekasaran permukaan (ISO 21920).</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan catatan polishing lokal searah sumbu bila margin lelah sangat tipis.</p>
<h4>Contoh &amp; latihan</h4><p>Goresan melingkar kasar hasil bubut di dasar fillet bahu menjadi tempat favorit retak lelah merambat melingkar. Latihan: mengapa poles longitudinal lebih baik daripada poles melingkar pada poros lentur?</p>
<h4>Batas Cakupan</h4><p>Rincian simbol kekasaran ISO ada di Gambar Teknik.</p>
<h4>Keterkaitan</h4><p>Melengkapi aspek manufaktur Bab 11.</p>
<p><strong>Sumber:</strong> ISO 21920; Norton (2020), Bab 6.</p>
</details>
<details><summary><h3>D. Korosi sebagai Faktor Penghancur Permukaan (Pengantar Bab 17)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan secara singkat bahwa sumuran korosi (pits) melumpuhkan faktor k_a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari mengapa tabel 6-2 tidak berlaku di air laut atau bahan kimia.</p>
<h4>Poin bahasan</h4><ul><li>Sumuran korosi membentuk takik mikro tajam sekaligus mempercepat reaksi kimia di ujung retak.</li><li>Dapat menghilangkan dataran batas daya tahan baja!</li><li>Menuntut lapisan pelindung atau baja tahan karat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Corrosion fatigue.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan memakai rumus k_a standar untuk komponen terendam air laut; rujuk Bab 17.</p>
<h4>Contoh &amp; latihan</h4><p>Baja karbon yang awet di udara kering dapat patah hanya dalam 10% tegangan S_e saat terendam air asin tanpa proteksi. Latihan: sebutkan dua cara mencegah korosi-lelah (kunci: cat/pelapisan protektif atau ganti baja tahan karat).</p>
<h4>Batas Cakupan</h4><p>Diperdalam khusus pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan lingkungan ekstrem Bab 17.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020), Sec. 8.10.</p>
</details>
<details><summary><h3>E. Strategi Hemat: Finishing Lokal di Zona Kritis Saja</h3></summary>
<p><strong>Catatan:</strong> Menerapkan gerinda/polishing hanya pada irisan bermomen tinggi untuk menekan biaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih k_a berbeda untuk tiap irisan poros bila prosesnya berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Tidak semua permukaan poros perlu Ra 0,4 um.</li><li>Fokuskan biaya gerinda di dudukan bantalan dan fillet bahu.</li><li>Verifikasi nilai k_a tiap irisan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_a lokal sesuai proses akhir zona tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan k_a paling konservatif yang mewakili zona tegangan puncak.</p>
<h4>Contoh &amp; latihan</h4><p>Poros sepanjang 800 mm dapat dibiarkan machined pada daerah tak bertegangan tinggi, sementara fillet bahu utamanya digerinda untuk menaikkan k_a lokal dari 0,80 ke 0,89. Latihan: bila dua irisan berbeda proses, apakah nilai k_a keduanya sama?</p>
<h4>Batas Cakupan</h4><p>Pastikan kontrol proses bengkel konsisten.</p>
<h4>Keterkaitan</h4><p>Menuju faktor temperatur k_d dan keandalan k_e (Bab 7).</p>
<p><strong>Sumber:</strong> Boothroyd et al. (2011); Budynas & Nisbett (2020).</p>
</details>
</details>

<details><summary><h2>Bab 7: Faktor Marin Temperatur dan Keandalan Statistik Hasil Uji Lelah</h2></summary>
<p><strong>Catatan:</strong> Dua faktor akhir inti Marin: penyesuaian suhu operasi (k_d) dan jaminan peluang selamat statistik (k_e).</p>
<details><summary><h3>A. Faktor Temperatur k_d untuk Baja pada Suhu Ruang hingga 550 C</h3></summary>
<p><strong>Catatan:</strong> Menyesuaikan batas daya tahan terhadap perubahan sifat elastis dan luluh baja karena suhu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengambil nilai k_d dari tabel Shigley Table 6-4 (dan polinomial pendekatan).</p>
<h4>Poin bahasan</h4><ul><li>Suhu ruang (20 C): k_d = 1,000.</li><li>Suhu 100 C: k_d ~ 1,020; 250 C: ~ 1,020; 350 C: ~ 0,975.</li><li>Suhu 500 C: k_d turun tajam ke ~ 0,768 (dan makin curam di atas 550 C).</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_d = S_T / S_RT (rasio kekuatan tarik pada suhu T terhadap suhu ruang).</p>
<h4>Rumus &amp; prosedur</h4><p>Bila S_ut pada suhu operasi tidak tersedia, gunakan k_d Tabel 6-4 Shigley.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen baja pada suhu operasi 450 C mengalami penurunan k_d sekitar 0,843 (turun 15,7% batas daya tahan dibanding suhu ruang). Latihan: pada suhu ruang 20 C, berapa nilai k_d? (kunci: 1,000).</p>
<h4>Batas Cakupan</h4><p>Di atas 0,4*T_m, evaluasi creep (Buku 45) wajib ditambahkan.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 4–6 dalam rantai faktor Marin.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 6-4.</p>
</details>
<details><summary><h3>B. Faktor Keandalan k_e dan Tabel Peluang Selamat</h3></summary>
<p><strong>Catatan:</strong> Menurunkan S_e dari rata-rata 50% menuju tingkat keyakinan rekayasa 90%, 99%, atau 99,9%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih k_e sesuai tingkat risiko kegagalan komponen.</p>
<h4>Poin bahasan</h4><ul><li>50%: k_e = 1,000 (nilai uji rata-rata).</li><li>90%: k_e = 0,897; 95%: k_e = 0,868.</li><li>99%: k_e = 0,814; 99,9%: k_e = 0,753.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_e = 1 - 0,08 * z_a (simpangan baku diasumsikan 8% dari S_e').</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih persentase keandalan berdasarkan konsekuensi keselamatan (poros biasa 90–99%, komponen kritis >= 99,9%).</p>
<h4>Contoh &amp; latihan</h4><p>Mengubah target keandalan dari 50% ke 99% langsung mengurangi S_e sebesar 18,6%. Latihan: hitung S_e bila S_e sebelum k_e adalah 250 MPa dan target keandalan 99,9% (kunci: 188,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Asumsi standar deviasi 8% berlaku bila data statistik spesifik material tidak tersedia.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1D.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 6-5; MSTECH (2026).</p>
</details>
<details><summary><h3>C. Keandalan Sistem Seri Beberapa Komponen Kritis</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan mengapa 4 komponen masing-masing 99% hanya memberi keandalan sistem 96%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan target keandalan per komponen dari target sistem utuh.</p>
<h4>Poin bahasan</h4><ul><li>R_sistem = R_1 * R_2 * ... * R_n (sistem seri).</li><li>Bila 10 komponen sama pentingnya, tiap komponen butuh R = (R_sistem)^(1/10).</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_komponen = (R_sistem)^(1/n).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung R_komponen terlebih dahulu sebelum membaca k_e Tabel 6-5.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk poros dengan 3 bahu kritis yang harus memiliki keandalan total 99%, tiap bahu wajib mencapai (0,99)^(1/3) = 99,67% (k_e sekitar 0,78). Latihan: hitung R_sistem dua komponen seri masing-masing 95% (kunci: 90,25%).</p>
<h4>Batas Cakupan</h4><p>Asumsi kegagalan tiap titik saling bebas.</p>
<h4>Keterkaitan</h4><p>Penerapan nyata pada poros banyak bahu.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 6.</p>
</details>
<details><summary><h3>D. Faktor Lain-Lain k_f (Miscellaneous Effects)</h3></summary>
<p><strong>Catatan:</strong> Menampung efek non-standar yang tidak masuk k_a sampai k_e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali faktor yang mengubah S_e secara signifikan di luar 5 faktor utama.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan sisa (shot peening/rolling -> k_f > 1; las tarik -> k_f < 1).</li><li>Pelapisan krom keras/nikel (bisa menurunkan S_e 20–50% bila tanpa baking).</li><li>Korosi aktif (Bab 17).</li></ul>
<h4>Definisi &amp; notasi</h4><p>k_f = faktor efek lain-lain (jangan tertukar dengan K_f konsentrasi lelah!).</p>
<h4>Rumus &amp; prosedur</h4><p>Setel k_f = 1,0 bila tidak ada efek khusus yang terkuantifikasi; gunakan data pengujian bila ada.</p>
<h4>Contoh &amp; latihan</h4><p>Hati-hati perbedaan kapitalisasi: k_f kecil = faktor Marin lain-lain; K_f besar = faktor konsentrasi tegangan lelah! Latihan: sebutkan perbedaan fungsi k_f vs K_f.</p>
<h4>Batas Cakupan</h4><p>Menutup enam faktor Marin.</p>
<h4>Keterkaitan</h4><p>Transisi langsung ke Bab 8 (K_f).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
<details><summary><h3>E. Checklist Penulisan Lengkap Enam Faktor Marin</h3></summary>
<p><strong>Catatan:</strong> Format dokumentasi standar agar tidak ada faktor yang diam-diam terlewat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan S_e dengan jejak audit lengkap.</p>
<h4>Poin bahasan</h4><ul><li>Cantumkan S_e', k_a, k_b, k_c, k_d, k_e, k_f, dan hasil akhir S_e.</li><li>Tulis asumsi suhu dan target keandalan.</li><li>Verifikasi setiap faktor memakai satuan tepat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Template audit faktor Marin.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis semua enam faktor secara eksplisit meskipun nilainya 1,0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 'S_e = 0,828 * 0,862 * 1 * 1 * 0,814 * 1 * 300 = 174,3 MPa (machined, d=30 mm, lentur, 20 C, R=99%).' Latihan: hitung ulang jika k_e diubah ke 95% (0,868) (kunci: 185,9 MPa).</p>
<h4>Batas Cakupan</h4><p>Standar dokumentasi internal.</p>
<h4>Keterkaitan</h4><p>Dipakai pada Bab 14 dan 15.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
</details>

<details><summary><h2>Bab 8: Pemakaian Kf dari Kt dan q pada Perhitungan Kelelahan</h2></summary>
<p><strong>Catatan:</strong> Menyambungkan output Buku 39 (Kt, q, Kf) ke dalam persamaan tegangan siklik komponen bertakik.</p>
<details><summary><h3>A. Menerapkan K_f pada Amplitudo Tegangan Siklik (sigma_a,lokal = K_f * sigma_a,nom)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa K_f adalah pengganda tegangan siklik lokal di akar takik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung tegangan amplitudo efektif untuk evaluasi S_e.</p>
<h4>Poin bahasan</h4><ul><li>K_f = 1 + q * (K_t - 1) (dari Buku 39).</li><li>sigma_a,lokal = K_f * sigma_a,nom.</li><li>Cek umur tak terhingga: n_f = S_e / (K_f * sigma_a,nom) untuk sigma_m = 0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>K_f = faktor konsentrasi tegangan lelah; n_f = faktor keamanan lelah.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan K_f (bukan membagi S_e dengan K_f sekaligus mengalikan sigma_a, pilih satu sisi saja!).</p>
<h4>Contoh &amp; latihan</h4><p>Poros dengan S_e = 180 MPa, K_f = 1,60, dan sigma_a,nom = 80 MPa memberi sigma_a,lokal = 128 MPa dan n_f = 180 / 128 = 1,41. Latihan: hitung n_f bila K_f turun ke 1,25 (kunci: 1,80).</p>
<h4>Batas Cakupan</h4><p>Rumus penurunan K_t dan q lengkap tidak diulang (ada di Buku 39).</p>
<h4>Keterkaitan</h4><p>Jembatan resmi dari Buku 39 ke Buku 42.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-10 & 6-11.</p>
</details>
<details><summary><h3>B. Menghindari Kesalahan Memakai K_f Ganda di Dua Sisi Persamaan</h3></summary>
<p><strong>Catatan:</strong> Mencegah pembagian S_e oleh K_f sekaligus perkalian sigma_a oleh K_f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga konsistensi konvensi Shigley (K_f di sisi tegangan).</p>
<h4>Poin bahasan</h4><ul><li>Benar: n_f = S_e / (K_f * sigma_a).</li><li>Salah: n_f = (S_e / K_f) / (K_f * sigma_a) -> penalti K_f^2!</li><li>Shigley 11th ed. meletakkan K_f di sisi tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konsistensi sisi penerapan K_f.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu terapkan K_f pada sigma_a (dan K_fs pada tau_a) agar konsisten dengan kriteria Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Pada K_f = 1,8, kesalahan menerapkan di dua sisi menghasilkan penalti 3,24x sehingga ukuran poros membengkak jauh melampaui kebutuhan. Latihan: kapan K_f diletakkan sebagai pembagi S_e? (kunci: hanya sebagai pendekatan alternatif lama bila tidak dikalikan ke tegangan).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh soal Buku 42 dan 43.</p>
<h4>Keterkaitan</h4><p>Menghindari kesalahan fatal perancang pemula.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-10.</p>
</details>
<details><summary><h3>C. Penerapan K_fs pada Kelelahan Torsi Bolak-Balik</h3></summary>
<p><strong>Catatan:</strong> Menggunakan K_fs dan tau_a untuk memeriksa alur pasak dan bahu poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan faktor geser K_fs dari faktor lentur K_f.</p>
<h4>Poin bahasan</h4><ul><li>K_fs = 1 + q_s * (K_ts - 1).</li><li>n_f,torsi = S_se / (K_fs * tau_a,nom).</li><li>S_se sudah memuat k_c = 0,59.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_se = batas daya tahan geser terkoreksi (MPa).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan tau_a dibandingkan langsung dengan S_se (tanpa membagi sqrt(3) lagi).</p>
<h4>Contoh &amp; latihan</h4><p>Poros beralur pasak dengan S_se = 110 MPa, K_fs = 2,20, tau_a,nom = 35 MPa memberi tau_a,lokal = 77 MPa dan n_f = 1,43. Latihan: hitung n_f bila tau_a,nom naik menjadi 55 MPa (kunci: 0,91, GAGAL!).</p>
<h4>Batas Cakupan</h4><p>Torsi berfluktuasi dengan tau_m != 0 diselesaikan di Buku 43.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 4D.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-14.</p>
</details>
<details><summary><h3>D. Sensitivitas Umur Terbatas terhadap K_f (Garis Basquin Takik)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan secara singkat bahwa pada N = 10^3 siklus efek takik K_f lebih kecil daripada di 10^6 siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali batas aman konservatif memakai K_f penuh di semua umur HCF.</p>
<h4>Poin bahasan</h4><ul><li>Pada material liat 10^3 siklus, luluh lokal menumpulkan efek K_f.</li><li>Konservatif aman: kalikan K_f pada sigma_a sepanjang 10^3 <= N <= 10^6.</li><li>Bila butuh presisi tinggi, gunakan faktor K_f' dari Shigley Fig. 6-22.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pendekatan konservatif K_f pada umur terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pakai K_f konstan sepanjang kurva S-N untuk keamanan tahap awal.</p>
<h4>Contoh &amp; latihan</h4><p>Penggunaan K_f konstan pada N = 10^4 siklus memberikan prediksi umur yang lebih aman dibanding tanpa K_f. Latihan: pada umur berapa efek K_f paling merusak, 10^3 atau 10^6 siklus? (kunci: 10^6 siklus).</p>
<h4>Batas Cakupan</h4><p>Evaluasi regangan-umur presisi di luar cakupan buku.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 3C.</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.8; Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>E. Ringkasan Integrasi Buku 39 ke Buku 42</h3></summary>
<p><strong>Catatan:</strong> Checklist tiga langkah memastikan K_f siap pakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan geometri takik ke batas daya tahan.</p>
<h4>Poin bahasan</h4><ul><li>Ambil K_t dan q dari Buku 39.</li><li>Hitung K_f dan K_fs.</li><li>Kalikan sekali saja ke tegangan amplitudo nominal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alur antarmuka Buku 39 -> 42.</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan sumber K_t/q di dekat perhitungan sigma_a,lokal.</p>
<h4>Contoh &amp; latihan</h4><p>Poros tanpa takik memiliki K_f = 1,0; begitu ada bahu atau alur pasak, K_f langsung menjadi salah satu faktor penurun keamanan terbesar. Latihan: apakah material rapuh memakai q mendekati 0 atau 1? (kunci: besi cor kelabu q rendah karena takik alami grafit; keramik sangat sensitif terhadap retak).</p>
<h4>Batas Cakupan</h4><p>Batas tugas Buku 42 selesai di penyiapan tegangan lokal dan S_e.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 9 (tegangan amplitudo dan rata-rata).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-10.</p>
</details>
</details>

<details><summary><h2>Bab 9: Tegangan Amplitudo dan Tegangan Rata-Rata pada Siklus Berfluktuasi Sekilas</h2></summary>
<p><strong>Catatan:</strong> Pengantar singkat mengapa tegangan rata-rata tarik memperpendek umur lelah sedangkan tekan justru memperpanjangnya.</p>
<details><summary><h3>A. Efek Merusak Tegangan Rata-Rata Tarik (sigma_m &gt; 0)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mekanisme pembukaan ujung retak mikro oleh beban tarik statik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa kurva S-N murni R = -1 terlalu optimistis saat sigma_m > 0.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan tarik rata-rata menjaga muka retak mikro terbuka.</li><li>Menurunkan amplitudo tegangan izin di bawah S_e.</li><li>Kritis pada baut, pegas tarik, dan batang hubung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pasangan (sigma_m, sigma_a).</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tandai bila sigma_m > 0 dan teruskan evaluasinya ke kriteria Goodman/Gerber di Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah poros yang aman pada R = -1 (sigma_m = 0, sigma_a = 150 MPa) dapat gagal dini bila ditambah gaya tarik statik sigma_m = +200 MPa. Latihan: apakah sigma_m > 0 menaikkan atau menurunkan amplitudo izin? (kunci: menurunkan).</p>
<h4>Batas Cakupan</h4><p>Rumus penuh Goodman, Gerber, dan Soderberg berada di Buku 43.</p>
<h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 13 dan Buku 43.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12; Dowling (2013), Sec. 9.4.</p>
</details>
<details><summary><h3>B. Efek Menguntungkan Tegangan Rata-Rata Tekan (sigma_m &lt; 0)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan mekanisme penutupan retak oleh beban tekan rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami alasan praktis konservatif mengabaikan bonus tekan di desain awal.</p>
<h4>Poin bahasan</h4><ul><li>Tekan rata-rata menutup permukaan retak mikro dan menahan perambatan.</li><li>Standar konservatif Shigley: abaikan pengaruh tekan (perlakukan sigma_m = 0).</li><li>Tetap wajib cek batas luluh tekan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Crack closure effect pada sigma_m < 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk desain awal konservatif, gunakan saja n_f = S_e / sigma_a saat sigma_m < 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pegas tekan otomotif dirancang beroperasi pada tegangan tekan berulang (R > 1) sehingga jauh lebih tahan lelah dibanding pegas tarik sama. Latihan: apa batas kegagalan lain yang wajib dicek bila sigma_m tekan sangat besar? (kunci: luluh tekan dan tekuk).</p>
<h4>Batas Cakupan</h4><p>Analisis penuh tekan di Buku 43.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan tegangan sisa tekan Bab 10.</p>
<p><strong>Sumber:</strong> Juvinall & Marshek (2020), Sec. 8.8.</p>
</details>
<details><summary><h3>C. Mengenali Garis Beban Statik vs Dinamik dari Komponen</h3></summary>
<p><strong>Catatan:</strong> Memetakan jenis siklus nyata pada empat komponen mesin harian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memisahkan komponen ke rezim sigma_m = 0 vs sigma_m != 0.</p>
<h4>Poin bahasan</h4><ul><li>Poros lentur putar: sigma_m = 0.</li><li>Gigi roda gigi: sigma_m = sigma_a (R = 0).</li><li>Baut preload: sigma_m >> sigma_a.</li><li>Kabel lift: sigma_m > 0 besar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemetaan komponen ke bidang (sigma_m, sigma_a).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nilai (sigma_m, sigma_a) untuk setiap komponen sebelum memilih apakah Buku 42 cukup atau perlu Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Mengetahui bahwa poros berputar murni memiliki sigma_m = 0 menghemat waktu karena tidak memerlukan koreksi Goodman. Latihan: komponen mana yang punya rasio sigma_m/sigma_a paling besar? (kunci: baut dengan preload tinggi).</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 2D.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 6.</p>
</details>
<details><summary><h3>D. Cek Cepat Luluh Siklus Pertama (Langer Static Check)</h3></summary>
<p><strong>Catatan:</strong> Memastikan tegangan puncak sigma_max = sigma_m + sigma_a tidak melampaui batas luluh S_y.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kegagalan statik diam-diam pada siklus pertama.</p>
<h4>Poin bahasan</h4><ul><li>n_y = S_y / (sigma_m + sigma_a).</li><li>Penting pada beban berfluktuasi dengan sigma_m besar.</li><li>Wajib dicek berdampingan dengan faktor aman lelah n_f.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n_y = faktor keamanan luluh siklus pertama.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu hitung n_y di samping n_f bila sigma_m != 0.</p>
<h4>Contoh &amp; latihan</h4><p>Baja S_y = 350 MPa dengan sigma_m = 250 MPa dan sigma_a = 120 MPa memberi sigma_max = 370 MPa -> langsung meluluh pada siklus pertama (n_y = 0,95)! Latihan: hitung n_y bila S_y = 400 MPa (kunci: 1,08).</p>
<h4>Batas Cakupan</h4><p>Diperdalam bersama garis Goodman di Buku 43.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 38.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12.</p>
</details>
<details><summary><h3>E. Ringkasan Batas Pengantar Bab 9</h3></summary>
<p><strong>Catatan:</strong> Menyatakan secara tegas batas Buku 42 dan serah terima ke Buku 43.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Tidak menduplikasi rumus Goodman di Buku 42.</p>
<h4>Poin bahasan</h4><ul><li>Buku 42: fokus siklus dan batas daya tahan S_e.</li><li>Buku 43: seluruh kriteria tegangan rata-rata.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta batas cakupan Buku 42 -> 43.</p>
<h4>Rumus &amp; prosedur</h4><p>Serahkan pasangan (S_e, S_ut, S_y, sigma_a, sigma_m) ke Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Satu lembar serah terima rapi mencegah pengulangan dan menjaga konsistensi proyek. Latihan: sebutkan dua kriteria utama yang akan dipelajari di Buku 43 (kunci: Goodman dan Gerber).</p>
<h4>Batas Cakupan</h4><p>Pengantar sekilas.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 10 (tegangan sisa).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12.</p>
</details>
</details>

<details><summary><h2>Bab 10: Pengaruh Tegangan Sisa Tarik dan Tekan Permukaan terhadap Umur Lelah Sekilas</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa tegangan sisa tekan memperpanjang umur lelah sementara tegangan sisa tarik memotongnya tajam.</p>
<details><summary><h3>A. Tegangan Sisa sebagai Tegangan Rata-Rata Tersembunyi</h3></summary>
<p><strong>Catatan:</strong> Memetakan sigma_sisa ke sumbu sigma_m dalam mekanisme kelelahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami efek menguntungkan shot peening dan efek merusak pengelasan tanpa stress-relief.</p>
<h4>Poin bahasan</h4><ul><li>sigma_m,eff = sigma_m,beban + sigma_sisa.</li><li>Tegangan sisa tekan (negatif) menutup retak mikro permukaan.</li><li>Tegangan sisa tarik (positif) membuka retak mikro permukaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>sigma_sisa permukaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rancang proses akhir agar permukaan kritis selalu berada di kondisi sisa tekan.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen dengan tegangan sisa tarik +150 MPa akibat pendinginan cepat berperilaku seolah memikul beban tarik konstan tambahan sebesar 150 MPa sejak awal! Latihan: mengapa retak lelah sering berawal tepat di tepi manik las? (kunci: kombinasi takik geometri dan tegangan sisa tarik las).</p>
<h4>Batas Cakupan</h4><p>Pemodelan profil tegangan sisa mendalam berada di rumpun Material/Manufaktur.</p>
<h4>Keterkaitan</h4><p>Melengkapi faktor k_f (Bab 7D) dan Bab 17 Buku 39.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 5; Dowling (2013), Sec. 9.6.</p>
</details>
<details><summary><h3>B. Manfaat Shot Peening dan Cold Rolling pada Komponen Kritis</h3></summary>
<p><strong>Catatan:</strong> Meningkatkan umur lelah tanpa mengubah dimensi makro komponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami komponen mesin mana yang paling diuntungkan oleh shot peening.</p>
<h4>Poin bahasan</h4><ul><li>Pegas koil, batang penghubung, poros engkol, dan roda gigi.</li><li>Meningkatkan batas daya tahan aktual sekitar 15% hingga 40% pada baja.</li><li>Paling efektif pada bagian bertakik dan berbeban lentur.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lapisan tegangan sisa tekan tipis (0,1–0,5 mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Cantumkan intensitas Almen dan cakupan 100% pada gambar komponen kritis.</p>
<h4>Contoh &amp; latihan</h4><p>Pegas katup mesin otomotif hampir selalu di-shot peening karena umur pakainya ratusan juta siklus pada tegangan tinggi. Latihan: mengapa shot peening kurang efektif pada beban tarik aksial murni? (kunci: karena tegangan maksimum tersebar di seluruh inti, bukan hanya permukaan).</p>
<h4>Batas Cakupan</h4><p>Detail kontrol proses di rumpun Manufaktur.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan k_f > 1 (Bab 7D).</p>
<p><strong>Sumber:</strong> SAE J443 / AMS 2430.</p>
</details>
<details><summary><h3>C. Bahaya Tegangan Sisa Tarik dari Pengelasan, Gerinda Panas, dan Pelapisan</h3></summary>
<p><strong>Catatan:</strong> Mewaspadai tiga proses manufaktur yang paling sering merusak umur lelah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan tindakan koreksi sederhana (stress relief / baking).</p>
<h4>Poin bahasan</h4><ul><li>Pengelasan tanpa PWHT meninggalkan tegangan sisa tarik mendekati S_y.</li><li>Grinding burn meninggalkan retak mikro dan tarik lokal.</li><li>Electroplating krom keras tanpa baking memicu embrittlement hidrogen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>PWHT = Post-Weld Heat Treatment.</p>
<h4>Rumus &amp; prosedur</h4><p>Hindari menempatkan lasan pada zona momen lentur maksimum bila memungkinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah poros yang dilas ulang (weld build-up) di area bahu tanpa perlakuan panas sering patah dalam beberapa minggu operasi karena tegangan sisa tarik. Latihan: sebutkan satu proses pemulihan tegangan sisa pasca-pengelasan baja.</p>
<h4>Batas Cakupan</h4><p>Detail batas sambungan las dibahas di Bab 18.</p>
<h4>Keterkaitan</h4><p>Mengarah ke Bab 18.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 11; AWS D1.1.</p>
</details>
<details><summary><h3>D. Relaksasi Tegangan Sisa akibat Beban Tinggi atau Suhu Tinggi</h3></summary>
<p><strong>Catatan:</strong> Mengingatkan bahwa tegangan sisa tekan bukan jaminan abadi bila terjadi luluh ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari ketergantungan berlebih pada shot peening di lingkungan panas.</p>
<h4>Poin bahasan</h4><ul><li>Bila sigma_beban + sigma_sisa melampaui S_y, lapisan tekan meluluh dan relaksasi.</li><li>Pada suhu tinggi (> 300–400 C untuk baja), tegangan sisa berangsur hilang.</li><li>Tidak semua peningkatan umur lelah bertahan di mesin panas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Relaksasi tegangan sisa termal/mekanis.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi batas atas beban kejut dan suhu operasi sebelum mengklaim bonus k_f > 1.</p>
<h4>Contoh &amp; latihan</h4><p>Poros yang telah di-shot peening lalu mengalami satu beban benturan keras berpotensi kehilangan sebagian perlindungan sisa tekannya. Latihan: mengapa komponen pegas di atas suhu batas relaksasinya kehilangan daya tahan?</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual.</p>
<h4>Keterkaitan</h4><p>Menjaga konservatisme desain.</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.6.</p>
</details>
<details><summary><h3>E. Ringkasan Praktis Tegangan Sisa dalam Perhitungan Awal</h3></summary>
<p><strong>Catatan:</strong> Aturan sederhana kapan boleh dan tidak boleh memakai bonus tegangan sisa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga keamanan tahap desain awal.</p>
<h4>Poin bahasan</h4><ul><li>Desain awal konservatif: setel k_f = 1,0 meski komponen di-shot peening.</li><li>Gunakan bonus hanya setelah didukung data uji komponen resmi.</li><li>Selalu terapkan penalti jika komponen mengalami pengelasan atau pelapisan krom tanpa baking.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip konservatif k_f = 1,0.</p>
<h4>Rumus &amp; prosedur</h4><p>Jadikan shot peening sebagai margin keamanan tambahan yang tak tertulis dalam desain awal.</p>
<h4>Contoh &amp; latihan</h4><p>Merancang lulus tanpa bonus shot peening lalu tetap memesan shot peening untuk produksi massal memberi keandalan lapangan yang sangat tinggi. Latihan: proses mana yang umumnya memicu penalti k_f < 1? (kunci: pengelasan tarik tanpa PWHT, pelapisan krom keras).</p>
<h4>Batas Cakupan</h4><p>Menutup pengantar tegangan sisa.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 11 (poros berputar lentur murni).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
</details>

<details><summary><h2>Bab 11: Kelelahan pada Poros Berputar dengan Lentur Murni Bolak-Balik</h2></summary>
<p><strong>Catatan:</strong> Aplikasi langsung seluruh konsep Buku 42 pada poros berputar berbeban lentur tetap (sigma_m = 0).</p>
<details><summary><h3>A. Mengapa Momen Lentur Tetap Menjadi Tegangan Bolak-Balik pada Poros Berputar</h3></summary>
<p><strong>Catatan:</strong> Memvisualisasikan serat permukaan poros berpindah dari puncak tarik ke puncak tekan tiap setengah putaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung sigma_a dari momen lentur statik M.</p>
<h4>Poin bahasan</h4><ul><li>Di puncak atas: tarik (+Mc/I); setengah putaran kemudian di bawah: tekan (-Mc/I).</li><li>Menghasilkan R = -1 sempurna (sigma_m = 0).</li><li>sigma_a = 32*M / (pi*d^3).</li></ul>
<h4>Definisi &amp; notasi</h4><p>M = momen lentur resultan konstan (N*mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung M dari resultan vektor sqrt(M_y^2 + M_z^2), lalu hitung sigma_a = 32*M/(pi*d^3).</p>
<h4>Contoh &amp; latihan</h4><p>Poros d = 30 mm menahan M = 250 N*m -> sigma_a,nom = 94,31 MPa (berputar bolak-balik penuh!). Latihan: hitung sigma_a,nom bila d diperbesar menjadi 35 mm (kunci: 59,39 MPa).</p>
<h4>Batas Cakupan</h4><p>Khusus lentur murni tanpa torsi konstan tambahan (torsi + lentur di Buku 43).</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2C.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-4.</p>
</details>
<details><summary><h3>B. Menentukan Faktor Keamanan Kelelahan Umur Tak Terhingga (n_f)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tegangan lokal K_f * sigma_a,nom terhadap batas daya tahan terkoreksi S_e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung n_f dan memverifikasi kelayakan poros berputar.</p>
<h4>Poin bahasan</h4><ul><li>n_f = S_e / (K_f * sigma_a,nom).</li><li>Umumnya target desain mesin n_f >= 1,5 hingga 2,0.</li><li>S_e dihitung menggunakan seluruh faktor Marin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>n_f = faktor keamanan kelelahan (tak berdimensi).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: hitung S_e (Marin), ambil K_f (Buku 39), hitung sigma_a,nom, lalu bagi n_f = S_e/(K_f*sigma_a,nom).</p>
<h4>Contoh &amp; latihan</h4><p>Bila S_e = 174 MPa, K_f = 1,40, dan sigma_a,nom = 94,3 MPa, maka n_f = 1,32 (< 1,5, margin tipis!). Latihan: hitung n_f bila S_e naik menjadi 220 MPa (kunci: 1,67).</p>
<h4>Batas Cakupan</h4><p>Cek juga luluh statik bila ada beban kejut sesaat.</p>
<h4>Keterkaitan</h4><p>Langsung dipakai pada studi kasus Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12; MSTECH (2026).</p>
</details>
<details><summary><h3>C. Desain Balik Diameter Poros Minimum dari Target n_f</h3></summary>
<p><strong>Catatan:</strong> Menurunkan rumus d_min = (32 * n_f * K_f * M / (pi * S_e))^(1/3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperoleh ukuran awal poros berputar dalam satu langkah.</p>
<h4>Poin bahasan</h4><ul><li>Substitusi sigma_a = 32*M/(pi*d^3) ke n_f = S_e/(K_f*sigma_a).</li><li>Karena k_b bergantung d, lakukan satu iterasi verifikasi setelah mendapat d.</li><li>Bulatkan ke ukuran bantalan standar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>d_min = diameter poros minimum (mm).</p>
<h4>Rumus &amp; prosedur</h4><p>Tebak k_b ~ 0,85 untuk hitungan awal, hitung d_min, bulatkan, lalu hitung ulang k_b dan n_f.</p>
<h4>Contoh &amp; latihan</h4><p>M = 250 N*m, K_f = 1,40, n_f = 1,80, S_e = 174 MPa memberi d_min = 33,3 mm (bulatkan ke 35 mm). Latihan: hitung d_min bila n_f diturunkan ke 1,50 (kunci: 31,3 mm).</p>
<h4>Batas Cakupan</h4><p>Asumsi K_f berubah lambat selama satu langkah iterasi.</p>
<h4>Keterkaitan</h4><p>Meringkas desain poros lentur murni.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 7-4.</p>
</details>
<details><summary><h3>D. Menentukan Umur Terbatas (Siklus) bila n_f &lt; 1</h3></summary>
<p><strong>Catatan:</strong> Menghitung sisa umur putar memakai persamaan Basquin bila tegangan melampaui S_e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan berapa jam mesin masih bertahan sebelum patah.</p>
<h4>Poin bahasan</h4><ul><li>Hitung sigma_a,lokal = K_f * sigma_a,nom.</li><li>Masukkan ke N = (sigma_a,lokal / a)^(1/b).</li><li>Konversi siklus N ke jam operasi: jam = N / (60 * rpm).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jam operasi = N / (60 * rpm).</p>
<h4>Rumus &amp; prosedur</h4><p>Hanya berlaku jika S_e < sigma_a,lokal < f * S_ut.</p>
<h4>Contoh &amp; latihan</h4><p>Jika sebuah poros berputar 1000 rpm diperkirakan patah di N = 2,5x10^5 siklus, umurnya hanya 250.000 / 60.000 = 4,17 jam! Latihan: hitung jam umur jika N = 6,0x10^5 siklus pada 500 rpm (kunci: 20,0 jam).</p>
<h4>Batas Cakupan</h4><p>Perkiraan umur sangat sensitif terhadap kecilnya selisih sigma_a.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung Bab 3C.</p>
<p><strong>Sumber:</strong> MSTECH (2026); Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>E. Poros Tidak Berputar vs Berputar: Mengapa Tidak Sama</h3></summary>
<p><strong>Catatan:</strong> Membandingkan satu titik serat kulit yang tertekan tetap vs berputar bolak-balik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah pilih mode analisis pada as roda diam (dead axle).</p>
<h4>Poin bahasan</h4><ul><li>As roda diam berbeban tetap mengalami tegangan statik (bukan R = -1).</li><li>Poros berputar berbeban tetap mengalami kelelahan penuh R = -1.</li><li>Penggunaan d_e = 0,37*d hanya untuk poros diam berbeban berayun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Live shaft (berputar) vs dead axle (diam).</p>
<h4>Rumus &amp; prosedur</h4><p>Tanyakan dahulu: apakah poros ikut berputar bersama beban lentur atau diam?</p>
<h4>Contoh &amp; latihan</h4><p>As roda sepeda diam yang memikul berat pengendara di permukaan rata dominan menerima beban statik (plus getaran jalan kecil), sedangkan poros roda kereta api yang berputar mengalami siklus lentur penuh jutaan kali! Latihan: manakah yang memiliki k_b lebih besar pada d sama, poros diam atau berputar? (kunci: poros diam, karena d_e = 0,37d).</p>
<h4>Batas Cakupan</h4><p>Melengkapi Subbab 5B.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 12 (kesalahan memakai kuat statik).</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 10.</p>
</details>
</details>

<details><summary><h2>Bab 12: Kesalahan Memakai Kuat Statik untuk Beban Jutaan Siklus</h2></summary>
<p><strong>Catatan:</strong> Membedah kesalahan paling sering dan paling merusak dalam perancangan elemen mesin: mengira aman terhadap luluh berarti aman terhadap kelelahan.</p>
<details><summary><h3>A. Fatalnya Merancang Poros Berputar Menggunakan S_y Saja</h3></summary>
<p><strong>Catatan:</strong> Membuktikan secara numerik besarnya selisih antara S_y dan S_e terkoreksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari desain poros yang patah dini walau faktor aman statiknya tampak tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Baja S_ut = 600 MPa bisa memiliki S_y = 400 MPa namun S_e hanya ~ 174 MPa.</li><li>Faktor aman statik n_y = 2,0 bisa menghasilkan n_f = 0,87 (patah!).</li><li>Sangat sering terjadi pada modifikasi bengkel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio S_e / S_y umumnya hanya 0,35 hingga 0,55 pada poros nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Wajib tambahkan cek kelelahan begitu sebuah komponen menerima > 10^3 siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Poros berputar bertegangan nominal 200 MPa pada baja S_y = 400 MPa memberi n_statik = 2,0 (terlihat aman), namun dengan S_e = 174 MPa dan K_f = 1,4, n_f aktual = 174/280 = 0,62 (pasti patah!). Latihan: hitung n_f bila tegangan diturunkan ke 100 MPa (kunci: 1,24).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh komponen logam berbeban berulang.</p>
<h4>Keterkaitan</h4><p>Menegaskan mengapa Buku 38 saja tidak cukup.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 6.</p>
</details>
<details><summary><h3>B. Melupakan Faktor Marin (Memakai S_e&#x27; Mentah)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan berapa persen over-prediction bila S_e' = 0,5*S_ut langsung dipakai tanpa k_a–k_e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah rasa aman semu pada poros kasar, besar, dan berkeandalan tinggi.</p>
<h4>Poin bahasan</h4><ul><li>S_e' diukur pada spesimen poles kecil 7,6 mm keandalan 50%.</li><li>Mengabaikan k_a, k_b, dan k_e sering melebih-lebihkan batas daya tahan hingga 1,5–2,5x!</li><li>Poros as-forged bahkan bisa kehilangan > 75% kapasitasnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio S_e' / S_e.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu kalikan minimal k_a, k_b, k_c, k_d, dan k_e sebelum menyatakan komponen tahan selamanya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada poros machined d = 30 mm baja 600 MPa keandalan 99%, S_e' = 300 MPa namun S_e = 174 MPa (over-prediction +72% jika faktor Marin dilupakan!). Latihan: hitung rasio S_e'/S_e pada contoh ini (kunci: 1,72x).</p>
<h4>Batas Cakupan</h4><p>Wajib untuk seluruh perhitungan HCF.</p>
<h4>Keterkaitan</h4><p>Menguatkan Bab 4–7.</p>
<p><strong>Sumber:</strong> MSTECH (2026); CAEFlo (2025).</p>
</details>
<details><summary><h3>C. Mengabaikan K_f pada Diskontinuitas Geometris</h3></summary>
<p><strong>Catatan:</strong> Kesalahan berpikir 'material liat tahan takik sehingga K_t boleh diabaikan'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan perilaku luluh statik (liat meredistribusi) dari kelelahan (takik selalu berbahaya).</p>
<h4>Poin bahasan</h4><ul><li>Luluh lokal hanya melindungi pada beban statik sekali.</li><li>Pada jutaan siklus, akar takik adalah pusat inisiasi retak.</li><li>Hampir 90% patah lelah poros terjadi di bahu, alur pasak, atau alur snap ring.</li></ul>
<h4>Definisi &amp; notasi</h4><p>K_f > 1 selalu merugikan umur lelah.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa setiap bahu, alur, dan lubang menggunakan Buku 39 sebelum mengevaluasi n_f.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah bahu poros tajam K_f = 2,2 memangkas kapasitas beban lelah hingga kurang dari setengahnya walau baja sangat liat. Latihan: mengapa alasan 'baja liat tahan takik' keliru untuk poros berputar? (kunci: hanya berlaku untuk beban statik tunggal, tidak untuk jutaan siklus).</p>
<h4>Batas Cakupan</h4><p>Melengkapi Subbab 1C Buku 39.</p>
<h4>Keterkaitan</h4><p>Menjaga disiplin integrasi Buku 39 dan 42.</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.8.</p>
</details>
<details><summary><h3>D. Mengasumsikan Aluminium Memiliki Batas Daya Tahan Tak Terhingga</h3></summary>
<p><strong>Catatan:</strong> Peringatan terhadap bahaya memakai S_e' = 0,5*S_ut untuk aluminium.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca ke Bab 16 untuk logam non-ferro.</p>
<h4>Poin bahasan</h4><ul><li>Aluminium terus menurun kurva S-N nya melewati 10^8 siklus.</li><li>Tidak ada garis mendatar (endurance limit) sejati.</li><li>Selalu nyatakan umur target N saat menyebutkan kekuatan lelah aluminium.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fatigue strength S_f pada N = 5x10^8 siklus.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah menulis 'S_e aluminium = 0,5*S_ut' pada lembar desain.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim 'umur tak terhingga' pada komponen aluminium dapat menyebabkan patah mendadak setelah beberapa tahun pemakaian. Latihan: pada berapa siklus kekuatan lelah aluminium umumnya dirujuk di buku Shigley? (kunci: 5x10^8 siklus).</p>
<h4>Batas Cakupan</h4><p>Diperdalam khusus di Bab 16.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 16.</p>
<p><strong>Sumber:</strong> SDC Verifier (2026); Budynas & Nisbett (2020), Table A-24.</p>
</details>
<details><summary><h3>E. Daftar Periksa Lima Kesalahan Kelelahan Sebelum Rilis Desain</h3></summary>
<p><strong>Catatan:</strong> Audit diri cepat terhadap lima jebakan klasik Bab 12.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan tidak ada desain berbeban siklik yang lolos tanpa cek lelah.</p>
<h4>Poin bahasan</h4><ul><li>Cek siklus > 10^3?</li><li>Pakai S_e (bukan S_y)?</li><li>Sudah masuk 6 faktor Marin?</li><li>Sudah masuk K_f?</li><li>Non-ferro tidak diasumsikan punya plateau S_e?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Checklist QA kelelahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Verifikasi kelima butir pada setiap poros, pegas, dan link bergerak.</p>
<h4>Contoh &amp; latihan</h4><p>Pengalaman industri membuktikan mayoritas kegagalan poros dapat dicegah hanya dengan menjawab lima pertanyaan ini sebelum produksi. Latihan: jebakan mana yang paling sering terjadi saat mengganti baja lunak ke baja kuat?</p>
<h4>Batas Cakupan</h4><p>Menutup bagian kesalahan umum.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 13 (jembatan ke Buku 43).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Bab 6.</p>
</details>
</details>

<details><summary><h2>Bab 13: Hubungan Faktor Marin dengan Kriteria Tegangan Rata-Rata Buku 43</h2></summary>
<p><strong>Catatan:</strong> Bab jembatan: bagaimana S_e terkoreksi dari Buku 42 menjadi titik jangkar vertikal pada diagram Goodman, Gerber, dan Soderberg di Buku 43.</p>
<details><summary><h3>A. S_e sebagai Titik Potong Sumbu Vertikal Diagram Goodman/Soderberg</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa seluruh diagram kriteria tegangan rata-rata bergantung pada akurasi S_e.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa kesalahan faktor Marin langsung menggeser garis aman Buku 43.</p>
<h4>Poin bahasan</h4><ul><li>Sumbu vertikal: amplitudo tegangan sigma_a (titik potong = S_e).</li><li>Sumbu horizontal: tegangan rata-rata sigma_m (titik potong = S_ut untuk Goodman, S_y untuk Soderberg).</li><li>Makin akurat S_e, makin tepat prediksi keamanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik jangkar (0, S_e) dan (S_ut, 0).</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan perhitungan Marin penuh di Buku 42 sebelum memplot titik kerja (sigma_m, sigma_a) di Buku 43.</p>
<h4>Contoh &amp; latihan</h4><p>Jika S_e terlalu optimistis sebesar 25%, seluruh garis batas Goodman bergeser naik sehingga komponen tampak aman padahal sudah berada di zona bahaya. Latihan: titik potong sumbu horizontal kriteria Modified Goodman? (kunci: S_ut).</p>
<h4>Batas Cakupan</h4><p>Persamaan desain lengkap Goodman/Gerber/ASME-Elliptic dibahas di Buku 43.</p>
<h4>Keterkaitan</h4><p>Antarmuka resmi Buku 42 ke Buku 43.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12; MSTECH (2026).</p>
</details>
<details><summary><h3>B. Menyiapkan Empat Nilai Kunci Serah Terima ke Buku 43</h3></summary>
<p><strong>Catatan:</strong> Daftar angka keluaran Buku 42 yang wajib dilampirkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjamin konsistensi antara analis batas daya tahan dan analis tegangan rata-rata.</p>
<h4>Poin bahasan</h4><ul><li>S_e terkoreksi (MPa) beserta daftar k_a–k_f.</li><li>S_ut dan S_y material.</li><li>K_f dan K_fs dari geometri takik.</li><li>Pasangan (sigma_a, sigma_m) dan (tau_a, tau_m).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Paket data antarmuka Buku 42 -> 43.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis keempat nilai kunci dalam satu tabel ringkas di akhir perhitungan poros.</p>
<h4>Contoh &amp; latihan</h4><p>Paket lengkap memungkinkan tim Buku 43 langsung menghitung n_f Goodman atau Gerber tanpa mengulang kalkulasi Marin. Latihan: nilai apa yang tetap dibutuhkan dari Buku 38/data material untuk titik sumbu horizontal Soderberg? (kunci: S_y).</p>
<h4>Batas Cakupan</h4><p>Mencegah salah salin antar-tahap.</p>
<h4>Keterkaitan</h4><p>Mendukung studi kasus Bab 14.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12.</p>
</details>
<details><summary><h3>C. Mengapa Kekeliruan k_c Tidak Boleh Diulang dalam Kriteria Multi-Sumbu</h3></summary>
<p><strong>Catatan:</strong> Penyelarasan basis tegangan ekivalen von Mises saat menggabungkan lentur dan torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari double-counting faktor 0,59 dan sqrt(3).</p>
<h4>Poin bahasan</h4><ul><li>Saat memakai sigma_a' = sqrt((K_f*sigma_a)^2 + 3*(K_fs*tau_a)^2), gunakan k_c = 1,0.</li><li>S_e tetap berbasis lentur.</li><li>Konvensi ini baku pada Shigley Eq. (6-55) & (6-56).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan bolak-balik ekivalen sigma_a' dan rata-rata ekivalen sigma_m'.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan k_c = 1,0 di awal bila sudah mengetahui ada kombinasi lentur + torsi.</p>
<h4>Contoh &amp; latihan</h4><p>Satu poros transmisi memikul M_a dan T_m secara bersamaan: pakai k_c = 1,0 pada Buku 42, lalu gabungkan ke DE-Goodman di Buku 43. Latihan: jika torsi murni tanpa lentur, nilai k_c mana yang dipakai? (kunci: 0,59).</p>
<h4>Batas Cakupan</h4><p>Detail DE-Goodman/DE-Gerber penuh di Buku 43.</p>
<h4>Keterkaitan</h4><p>Selaras dengan Subbab 4D dan 4E.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-14.</p>
</details>
<details><summary><h3>D. Sensitivitas Garis Goodman terhadap Perubahan S_e vs S_ut</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan apakah menaikkan S_e (polishing) atau S_ut lebih efektif pada komponen tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih perbaikan terbaik berdasarkan rasio sigma_a/sigma_m.</p>
<h4>Poin bahasan</h4><ul><li>Jika sigma_a dominan (poros putar): naikkan S_e (haluskan permukaan, perbesar r).</li><li>Jika sigma_m dominan (baut preload): naikkan S_ut/S_y.</li><li>Analisis cepat lewat persamaan 1/n_f = sigma_a/S_e + sigma_m/S_ut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kontribusi relatif suku sigma_a/S_e vs sigma_m/S_ut.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua pecahan pada Goodman untuk mengetahui mana yang paling memakan anggaran keamanan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sigma_a/S_e = 0,69 dan sigma_m/S_ut = 0,25 (total 0,94 -> n = 1,06), memperbaiki permukaan untuk menaikkan S_e jauh lebih berdampak daripada menaikkan S_ut sedikit. Latihan: hitung faktor aman Goodman contoh tersebut (kunci: 1/0,94 = 1,06).</p>
<h4>Batas Cakupan</h4><p>Hanya pengantar pemilihan arah optimasi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan teori ke keputusan desain.</p>
<p><strong>Sumber:</strong> MSTECH (2026); Budynas & Nisbett (2020).</p>
</details>
<details><summary><h3>E. Ringkasan Transisi Buku 42 ke Buku 43</h3></summary>
<p><strong>Catatan:</strong> Checklist kesiapan data sebelum beralih ke analisis kriteria tegangan rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup bab jembatan dengan jelas.</p>
<h4>Poin bahasan</h4><ul><li>S_e terkoreksi sudah bebas k_c ganda.</li><li>K_f sudah diterapkan sekali saja.</li><li>Luluh siklus pertama tetap wajib dicek di Buku 43.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gerbang transisi Buku 42 -> 43.</p>
<h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 43 untuk setiap beban berfluktuasi dengan sigma_m > 0.</p>
<h4>Contoh &amp; latihan</h4><p>Komponen bebas torsi dengan R = -1 dapat langsung ditutup di Buku 42 tanpa perlu masuk Buku 43. Latihan: kriteria mana yang paling konservatif antara Soderberg, Goodman, dan Gerber? (kunci: Soderberg).</p>
<h4>Batas Cakupan</h4><p>Menutup jembatan lintas buku.</p>
<h4>Keterkaitan</h4><p>Menuju studi kasus Bab 14.</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.4.</p>
</details>
</details>

<details><summary><h2>Bab 14: Studi Penutup: Umur Lelah Poros Berbahu dengan Alur Pasak</h2></summary>
<p><strong>Catatan:</strong> Studi kasus lengkap dari S_ut material, faktor Marin, K_f, hingga evaluasi faktor keamanan dan umur siklus poros transmisi.</p>
<details><summary><h3>A. Deskripsi Poros, Beban, dan Data Material</h3></summary>
<p><strong>Catatan:</strong> Menetapkan data input lengkap poros baja AISI 1045 cold-drawn yang berputar 1200 rpm.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun data awal yang bersih tanpa asumsi tersembunyi.</p>
<h4>Poin bahasan</h4><ul><li>Diameter kritis d = 35 mm, permukaan machined, suhu ruang 20 C.</li><li>Target keandalan R = 99%, momen lentur konstan M = 220 N*m.</li><li>S_ut = 690 MPa, S_y = 530 MPa, K_f bahu = 1,55 (dari Buku 39).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data input studi kasus terpadu.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh satuan dalam N, mm, dan MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Karena poros berputar dengan momen tetap M = 220 N*m, siklus tegangan bersifat bolak-balik murni R = -1 (sigma_m = 0). Latihan: hitung batas daya tahan spesimen S_e' (kunci: 0,5 * 690 = 345,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Dianggap tidak ada torsi konstan tambahan pada bahu yang dievaluasi.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, 3, 4–7, 8, dan 11.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9 & 7-4.</p>
</details>
<details><summary><h3>B. Perhitungan Lengkap Faktor Marin (k_a sampai k_f)</h3></summary>
<p><strong>Catatan:</strong> Menghitung setiap faktor koreksi satu per satu secara transparan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperoleh nilai S_e terkoreksi poros d = 35 mm.</p>
<h4>Poin bahasan</h4><ul><li>k_a (machined) = 0,798; k_b (d=35 mm) = 0,848.</li><li>k_c = 1,0 (lentur); k_d = 1,0 (20 C).</li><li>k_e (99%) = 0,814; k_f = 1,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_e = k_a * k_b * k_c * k_d * k_e * k_f * S_e'.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan keenam faktor terhadap S_e' = 345 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>S_e = 0,798 * 0,848 * 1 * 1 * 0,814 * 1 * 345 = 189,9 MPa. Poros kehilangan 45,0% dari S_e' laboratorium! Latihan: hitung ulang S_e jika permukaan bahu digerinda (k_a = 0,906) (kunci: 215,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kondisi udara kering tanpa korosi.</p>
<h4>Keterkaitan</h4><p>Input langsung untuk cek n_f di Subbab 14C.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 6-2 & 6-5.</p>
</details>
<details><summary><h3>C. Evaluasi Tegangan Lokal dan Faktor Keamanan n_f Bahu</h3></summary>
<p><strong>Catatan:</strong> Menghitung sigma_a,nom, sigma_a,lokal, dan faktor keamanan kelelahan n_f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah poros mencapai umur tak terhingga.</p>
<h4>Poin bahasan</h4><ul><li>sigma_a,nom = 32*M / (pi*d^3).</li><li>sigma_a,lokal = K_f * sigma_a,nom.</li><li>n_f = S_e / sigma_a,lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Target minimum n_f >= 1,50.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusi nilai numerik ke ketiga rumus secara berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>sigma_a,nom = 52,27 MPa; sigma_a,lokal = 81,01 MPa; n_f = 2,34 (LULUS untuk umur tak terhingga!). Latihan: cek n_f bila momen naik menjadi 300 N*m (kunci: 1,72, lulus tipis).</p>
<h4>Batas Cakupan</h4><p>Untuk beban kejut mendadak, cek pula luluh statik n_y = S_y / (K_f*sigma_a,nom).</p>
<h4>Keterkaitan</h4><p>Dibandingkan dengan zona alur pasak di Subbab 14D.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-12.</p>
</details>
<details><summary><h3>D. Evaluasi Zona Alur Pasak (K_f = 2,14 Profile End-Mill)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan keamanan zona alur pasak terhadap zona bahu pada poros yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan lokasi paling lemah bila alur pasak diletakkan di area bermomen tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Jika M di ujung alur pasak = 160 N*m dan K_f = 2,14.</li><li>sigma_a,nom = 38,02 MPa; sigma_a,lokal = 81,36 MPa.</li><li>n_f alur pasak = S_e / 81,36.</li></ul>
<h4>Definisi &amp; notasi</h4><p>K_f lentur alur pasak profile (Shigley Table 7-1).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi semua fitur takik pada poros, jangan hanya bahu utama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada M = 160 N*m di alur pasak, sigma_a,nom = 38,01 MPa dan sigma_a,lokal = 81,34 MPa -> n_f = 2,33. Latihan: hitung n_f bila alur diganti tipe sled-runner K_f = 1,60 (kunci: 3,12).</p>
<h4>Batas Cakupan</h4><p>Pengecekan torsi alur pasak dilanjutkan di Buku 43.</p>
<h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 4 Buku 39.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 7-1.</p>
</details>
<details><summary><h3>E. Skenario Beban Lebih dan Prediksi Umur Terbatas (Basquin)</h3></summary>
<p><strong>Catatan:</strong> Menghitung sisa jam operasi bila terjadi kesalahan beban membuat M melonjak ke 450 N*m.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan Basquin pada kondisi darurat.</p>
<h4>Poin bahasan</h4><ul><li>sigma_a,lokal pada M = 450 N*m = 165,7 MPa? (cek ulang eksak).</li><li>Gunakan f = 0,85 atau 0,9 untuk baja S_ut = 690 MPa.</li><li>Konversi siklus ke jam pada 1200 rpm.</li></ul>
<h4>Definisi &amp; notasi</h4><p>a = (f*S_ut)^2 / S_e; b = -(1/3)*log10(f*S_ut / S_e).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan sigma_a,lokal terhadap S_e; bila > S_e, hitung N dan jam operasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada M = 450 N*m, sigma_a,lokal = 165,7 MPa. Dengan f = 0,9 (f*S_ut = 621 MPa) dan S_e = 189,9 MPa, a = 2031, b = -0,172. Latihan: tentukan apakah pada sigma_a = 170,9 MPa poros bertahan tak terhingga (kunci: ya, < S_e).</p>
<h4>Batas Cakupan</h4><p>Pendekatan garis log-log konservatif.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 3C dan 11D.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-13) to (6-16).</p>
</details>
<details><summary><h3>F. Rekomendasi Akhir Peningkatan Umur Poros</h3></summary>
<p><strong>Catatan:</strong> Merangkum tiga langkah hemat biaya untuk menaikkan n_f dari hasil studi kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menutup studi kasus dengan daftar aksi rekayasa nyata.</p>
<h4>Poin bahasan</h4><ul><li>Gerinda area bahu untuk menaikkan k_a.</li><li>Perbesar radius fillet untuk menurunkan K_f.</li><li>Pakai alur pasak sled-runner untuk menaikkan margin ujung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prioritas optimasi kelelahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan dari modifikasi termurah tanpa mengubah ukuran bantalan.</p>
<h4>Contoh &amp; latihan</h4><p>Menggabungkan gerinda bahu (k_a naik +12%) dan perbaikan fillet (K_f turun dari 1,55 ke 1,35) mendongkrak n_f total sekitar +29% tanpa menambah massa poros! Latihan: hitung persen naik n_f untuk kombinasi 1,12 / (1,35/1,55) - 1 (kunci: +28,6%).</p>
<h4>Batas Cakupan</h4><p>Menutup studi kasus utama.</p>
<h4>Keterkaitan</h4><p>Mengarah ke latihan Bab 15.</p>
<p><strong>Sumber:</strong> Norton (2020), Bab 6.</p>
</details>
</details>

<details><summary><h2>Bab 15: Latihan Menghitung Batas Daya Tahan Terkoreksi dari Batas Daya Tahan Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Latihan terpandu langkah demi langkah untuk menguasai perhitungan faktor Marin pada tiga skenario berbeda.</p>
<details><summary><h3>A. Skenario 1: Poros Baja Machined Diameter Kecil</h3></summary>
<p><strong>Catatan:</strong> Latihan perhitungan cepat poros d = 25 mm, S_ut = 560 MPa, lentur, 20 C, R = 95%.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih ketelitian memakai eksponen pangkat k_a dan k_b.</p>
<h4>Poin bahasan</h4><ul><li>S_e' = 280 MPa.</li><li>k_a = 4,51*(560)^(-0,265); k_b = 1,24*(25)^(-0,107).</li><li>k_c = 1,0; k_d = 1,0; k_e = 0,868.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_e = k_a * k_b * k_c * k_d * k_e * S_e'.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung tiap faktor sampai 3 desimal sebelum dikalikan.</p>
<h4>Contoh &amp; latihan</h4><p>k_a = 0,843; k_b = 0,879; k_e = 0,868 -> S_e = 180,1 MPa. Latihan: hitung ulang bila R = 99% (k_e = 0,814) (kunci: 168,9 MPa).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada poros berputar lentur.</p>
<h4>Keterkaitan</h4><p>Pembanding skenario poros besar Bab 15B.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
<details><summary><h3>B. Skenario 2: Poros Besar d = 90 mm dengan Torsi Murni</h3></summary>
<p><strong>Catatan:</strong> Latihan memilih cabang rumus kedua k_b (d > 51 mm) dan k_c = 0,59.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kesalahan memakai rumus d <= 51 mm pada poros besar.</p>
<h4>Poin bahasan</h4><ul><li>S_ut = 800 MPa (ground); d = 90 mm (> 51 mm).</li><li>k_b = 1,51*(90)^(-0,157); k_c = 0,59.</li><li>R = 99% (k_e = 0,814); T = 20 C.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batas daya tahan geser S_se.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek batas d = 51 mm terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4><p>S_e' = 400 MPa; k_a = 0,895; k_b = 0,745; k_c = 0,59; k_e = 0,814 -> S_se = 128,1 MPa. Latihan: berapa S_se bila d = 55 mm? (kunci: 138,4 MPa).</p>
<h4>Batas Cakupan</h4><p>Khusus torsi murni.</p>
<h4>Keterkaitan</h4><p>Melatih cabang kedua k_b dan k_c torsi.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Eq. (6-19) & (6-25).</p>
</details>
<details><summary><h3>C. Skenario 3: Batang Tarik Aksial Suhu Tinggi 400 C</h3></summary>
<p><strong>Catatan:</strong> Latihan menyetel k_b = 1,0, k_c = 0,85, dan k_d suhu tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah penalti ukuran ganda pada batang tarik.</p>
<h4>Poin bahasan</h4><ul><li>S_ut = 700 MPa (hot-rolled).</li><li>k_b = 1,0 (aksial); k_c = 0,85; k_d (400 C) ~ 0,90.</li><li>R = 90% (k_e = 0,897).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kombinasi faktor Marin suhu tinggi aksial.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan k_d dari Tabel 6-4 Shigley.</p>
<h4>Contoh &amp; latihan</h4><p>S_e' = 350 MPa; k_a = 0,523 -> S_e = 125,6 MPa. Latihan: berapa faktor terbesar yang memangkas S_e di skenario ini? (kunci: k_a permukaan hot-rolled = 0,523).</p>
<h4>Batas Cakupan</h4><p>Cek creep di Buku 45 untuk operasi kontinu suhu tinggi.</p>
<h4>Keterkaitan</h4><p>Melengkapi latihan semua mode beban.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 6-2 & 6-4.</p>
</details>
<details><summary><h3>D. Latihan Membandingkan Efisiensi Ganti Permukaan vs Ganti Grade Baja</h3></summary>
<p><strong>Catatan:</strong> Membandingkan S_e baja 600 MPa ground vs baja 1000 MPa hot-rolled.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa permukaan halus sering mengalahkan mutu baja lebih tinggi.</p>
<h4>Poin bahasan</h4><ul><li>Baja 600 MPa ground: k_a * S_e'.</li><li>Baja 1000 MPa hot-rolled: k_a * S_e'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Produk k_a * S_e'.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung keduanya berdampingan sebelum membeli bahan baku mahal.</p>
<h4>Contoh &amp; latihan</h4><p>600 MPa ground memberi 275,2 MPa, sedangkan 1000 MPa hot-rolled hanya memberi 202,4 MPa! Latihan: berapa persen lebih tinggi baja 600 MPa ground dibanding 1000 MPa hot-rolled? (kunci: +36,0%).</p>
<h4>Batas Cakupan</h4><p>Menunjukkan nilai ekonomi finishing permukaan.</p>
<h4>Keterkaitan</h4><p>Menguatkan Subbab 6B.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table 6-2.</p>
</details>
<details><summary><h3>E. Latihan Uji Kewajaran Nilai S_e Akhir</h3></summary>
<p><strong>Catatan:</strong> Menangkap kesalahan salah hitung pangkat dengan memeriksa rasio S_e / S_ut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menolak otomatis hasil angka tidak masuk akal sebelum masuk laporan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk baja mesin umum, rasio S_e / S_ut biasanya 0,20 sampai 0,40.</li><li>Jika rasio > 0,50 -> hampir pasti ada faktor Marin terlewat.</li><li>Jika rasio < 0,10 -> cek kemungkinan salah tanda atau k_a ekstrem.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji kewajaran S_e / S_ut.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung S_e / S_ut setiap kali selesai menyelesaikan rantai faktor Marin.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh MSTECH (S_ut = 600 MPa, S_e = 174 MPa), rasio S_e/S_ut = 0,29 (sangat wajar!). Latihan: jika seseorang mendapat S_e = 380 MPa untuk baja S_ut = 600 MPa, status auditnya? (kunci: tidak mungkin/salah hitung, > 0,5*S_ut).</p>
<h4>Batas Cakupan</h4><p>Pengecualian kecil pada baja dengan perlakuan sisa tekan khusus.</p>
<h4>Keterkaitan</h4><p>Menutup latihan numerik inti.</p>
<p><strong>Sumber:</strong> MSTECH (2026).</p>
</details>
<details><summary><h3>F. Ringkasan Lembar Kerja Cepat Perhitungan Marin</h3></summary>
<p><strong>Catatan:</strong> Satu daftar langkah baku untuk ditiru pada spreadsheet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempercepat desain komponen baja berulang.</p>
<h4>Poin bahasan</h4><ul><li>Input: S_ut, d, proses, mode beban, suhu, R%.</li><li>Rumus: S_e', k_a, k_b, k_c, k_d, k_e, k_f.</li><li>Output: S_e dan rasio S_e/S_ut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Template kalkulator Marin.</p>
<h4>Rumus &amp; prosedur</h4><p>Simpan template ini sebagai lembar kerja standar tim desain.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan template teruji, risiko salah ketik eksponen negatif pada kalkulator saku dapat ditekan hingga nol. Latihan: sebutkan dua faktor Marin yang paling sering terlupa saat memakai spreadsheet lama (kunci: k_e keandalan dan cabang k_b > 51 mm).</p>
<h4>Batas Cakupan</h4><p>Khusus baja karbon dan baja paduan.</p>
<h4>Keterkaitan</h4><p>Menuju material non-ferro Bab 16.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Sec. 6-9.</p>
</details>
</details>

<details><summary><h2>Bab 16: Material Tanpa Batas Daya Tahan Jelas: Aluminium dan Kurva S-N Miring</h2></summary>
<p><strong>Catatan:</strong> Mengapa aluminium, tembaga, dan banyak paduan non-ferro tidak memiliki garis mendatar endurance limit.</p>
<details><summary><h3>A. Bentuk Kurva S-N Aluminium yang Terus Menurun</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kurva datar baja vs kurva miring tak berbatas aluminium hingga 10^9 siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bahwa desain aluminium selalu berbasis umur terbatas (finite life).</p>
<h4>Poin bahasan</h4><ul><li>Tidak ada ambang tegangan aman selamanya untuk paduan aluminium.</li><li>Kurva S-N terus melandai bahkan melewati 10^8 siklus.</li><li>Istilah yang benar adalah 'fatigue strength S_f at N cycles'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S_f(5x10^8) = kekuatan lelah acuan aluminium pada 500 juta siklus.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan target siklus N sepanjang umur mesin terlebih dahulu sebelum memilih tegangan izin aluminium.</p>
<h4>Contoh &amp; latihan</h4><p>Aluminium 6061-T6 memiliki kekuatan lelah sekitar 96–140 MPa tergantung siklus acuan (10^7 vs 5x10^8) dan kondisi uji; nilainya terus turun bila N dinaikkan. Latihan: mengapa komponen pesawat aluminium wajib memiliki jadwal inspeksi berkala? (kunci: tidak punya batas daya tahan sejati).</p>
<h4>Batas Cakupan</h4><p>Berlaku pula untuk magnesium, kuningan, dan sebagian baja tahan karat austenitik.</p>
<h4>Keterkaitan</h4><p>Menindaklanjuti peringatan Bab 12D.</p>
<p><strong>Sumber:</strong> SDC Verifier (2026); Budynas & Nisbett (2020), Table A-24.</p>
</details>
<details><summary><h3>B. Rujukan Nilai Tipikal Kekuatan Lelah Paduan Aluminium Umum</h3></summary>
<p><strong>Catatan:</strong> Angka pendekatan katalog untuk paduan teknik populer (6061-T6 dan 7075-T6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari perbedaan jauh rasio S_f / S_ut aluminium dibanding baja.</p>
<h4>Poin bahasan</h4><ul><li>6061-T6: S_ut ~ 310 MPa, S_f(5x10^8) ~ 96 MPa (rasio ~ 0,31).</li><li>7075-T6: S_ut ~ 570 MPa, S_f(5x10^8) ~ 159 MPa (rasio ~ 0,28).</li><li>Jauh di bawah aturan 0,5*S_ut milik baja!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio kelelahan aluminium ~ 0,28–0,35.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil nilai S_f resmi dari lembar data pabrikan/MMPDS/Table A-24 Shigley.</p>
<h4>Contoh &amp; latihan</h4><p>Menggunakan aturan baja 0,5*S_ut pada aluminium 7075-T6 akan menghasilkan 285 MPa padahal kekuatan lelah 5x10^8 siklusnya hanya ~159 MPa (error +79%!). Latihan: hitung rasio S_f/S_ut untuk 7075-T6 di atas (kunci: 0,279).</p>
<h4>Batas Cakupan</h4><p>Nilai dapat bervariasi antar-batch dan arah ekstrusi.</p>
<h4>Keterkaitan</h4><p>Pembanding langsung terhadap Bab 3B.</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), Table A-24; ASM Handbook Vol. 2.</p>
</details>
<details><summary><h3>C. Desain Komponen Aluminium Berbasis Target Umur N</h3></summary>
<p><strong>Catatan:</strong> Memetakan jam kerja mesin ke N siklus, lalu memverifikasi tegangan izin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjalankan prinsip safe-life pada struktur ringan.</p>
<h4>Poin bahasan</h4><ul><li>Hitung N_desain = rpm * 60 * jam.</li><li>Tambahkan faktor keamanan pada umur (misal 3x–5x siklus) atau pada tegangan.</li><li>Lakukan pengujian kupon untuk komponen keselamatan jiwa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konsep safe-life vs fail-safe.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada desain kritis aluminium, terapkan safe-life dengan inspeksi NDT periodik.</p>
<h4>Contoh &amp; latihan</h4><p>Lengan robot aluminium yang beroperasi 500 siklus/jam selama 10.000 jam menempuh 5x10^6 siklus, masih jauh di bawah 5x10^8 sehingga bisa memakai tegangan kerja lebih tinggi dari nilai acuan 5x10^8. Latihan: mana yang lebih kritis, 5x10^6 atau 5x10^8 siklus pada aluminium?</p>
<h4>Batas Cakupan</h4><p>Pendekatan damage-tolerant penuh berada di Buku 46.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2E ke desain ringan.</p>
<p><strong>Sumber:</strong> Dowling (2013), Sec. 9.5.</p>
</details>
<details><summary><h3>D. Sensitivitas Aluminium terhadap Anodisasi dan Korosi</h3></summary>
<p><strong>Catatan:</strong> Mengingatkan bahwa lapisan anodisasi keras tipis getas dapat menurunkan umur lelah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga agar pelapisan anti-karat tidak justru menjadi inisiator retak.</p>
<h4>Poin bahasan</h4><ul><li>Hard anodizing bisa memicu retak mikro getas di lapisan luar.</li><li>Pertahankan ketebalan tipis bila komponen mengalami siklus tinggi.</li><li>Tetap cegah korosi sumuran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Retak mikro lapisan oksida anodik.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kembali atau terapkan shot peening sebelum hard anodizing pada komponen dinamis aluminium.</p>
<h4>Contoh &amp; latihan</h4><p>Pelapisan anodik tebal pada braket aluminium bergetar mampu menurunkan umur lelah dibanding permukaan polos terpoles. Latihan: sebutkan manfaat utama anodisasi standar pada aluminium luar ruangan (kunci: ketahanan korosi).</p>
<h4>Batas Cakupan</h4><p>Detail kimia anodisasi di rumpun Material.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan korosi Bab 17.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 5.</p>
</details>
<details><summary><h3>E. Ringkasan Perbandingan Desain Lelah Baja vs Aluminium</h3></summary>
<p><strong>Catatan:</strong> Tabel keputusan cepat untuk memisahkan aturan baja dan aluminium.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah perpindahan mentah rumus Marin baja ke aluminium.</p>
<h4>Poin bahasan</h4><ul><li>Baja: punya plateau ~10^6 siklus, S_e' ~ 0,5*S_ut.</li><li>Aluminium: kurva terus turun, S_f(5x10^8) ~ 0,28–0,31*S_ut.</li><li>Aluminium wajib punya target umur N eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Beda filosofi ferrous vs non-ferrous.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi jenis logam sebelum memilih kurva S-N.</p>
<h4>Contoh &amp; latihan</h4><p>Memahami perbedaan mendasar ini mencegah kesalahan paling umum pada perancangan komponen ringan UAV, robotika, dan otomotif. Latihan: apakah titanium memiliki batas daya tahan? (kunci: ya, banyak paduan titanium menunjukkan plateau seperti baja).</p>
<h4>Batas Cakupan</h4><p>Menutup bahasan non-ferro.</p>
<h4>Keterkaitan</h4><p>Menuju Bab 17 (korosi dan air laut).</p>
<p><strong>Sumber:</strong> SDC Verifier (2026); Callister & Rethwisch (2020).</p>
</details>
</details>

<details><summary><h2>Bab 17: Permukaan Terkorosi dan Air Laut sebagai Perusak Batas Daya Tahan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Mengulas mengapa lingkungan korosif melenyapkan dataran batas daya tahan baja dan menuntut proteksi khusus.</p>
<details><summary><h3>A. Mekanisme Sinergi Korosi-Lelah (Corrosion Fatigue)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan serangan ganda elektrokimia dan tegangan siklik pada ujung retak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengapa efek korosi + beban siklik jauh lebih parah daripada keduanya terpisah.</p>
<h4>Poin bahasan</h4><ul><li>Lapisan oksida pelindung robek oleh regangan siklik.</li><li>Logam telanjang di ujung retak langsung teroksidasi cepat.</li><li>Baja karbon kehilangan garis mendatar endurance limit di air laut!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Corrosion fatigue = retak lelah terakselerasi lingkungan korosif.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah menggunakan S_e udara kering untuk struktur lepas pantai atau pompa air asin.</p>
<h4>Contoh &amp; latihan</h4><p>Baja karbon polos yang aman pada 200 MPa di udara kering dapat patah hanya pada 50–80 MPa di dalam air laut tanpa perlindungan. Latihan: apakah frekuensi siklus lambat memperparah korosi-lelah? (kunci: ya, karena korosi punya lebih banyak waktu bekerja tiap siklus).</p>
<h4>Batas Cakupan</h4><p>Detail laju korosi kimia berada di rumpun Ilmu Material/Kimia.</p>
<h4>Keterkaitan</h4><p>Memperdalam pengantar Bab 6D.</p>
<p><strong>Sumber:</strong> Callister & Rethwisch (2020), Sec. 8.10; DNV-RP-C203.</p>
</details>
<details><summary><h3>B. Penurunan Tajam Batas Daya Tahan pada Air Tawar vs Air Laut</h3></summary>
<p><strong>Catatan:</strong> Perbandingan kualitatif tingkat keparahan lingkungan terhadap baja karbon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kapan proteksi katodik atau cat epoksi wajib dipasang.</p>
<h4>Poin bahasan</h4><ul><li>Air tawar saja mampu memangkas batas lelah baja hingga separuhnya.</li><li>Air laut mengandung ion klorida agresif yang memicu pitting tajam.</li><li>Kenaikan suhu air mempercepat laju serangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sumuran korosi (pitting).</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan perancangan khusus berdasar kurva S-N air laut (misal standar lepas pantai DNV-RP-C203).</p>
<h4>Contoh &amp; latihan</h4><p>Poros baling-baling kapal tidak boleh memakai baja karbon polos tanpa sleeve perunggu/stainless atau proteksi katodik. Latihan: ion apa di air laut yang sangat agresif memicu pitting? (kunci: klorida).</p>
<h4>Batas Cakupan</h4><p>Standar penuh lepas pantai di DNV-RP-C203.</p>
<h4>Keterkaitan</h4><p>Menunjukkan batas validitas seluruh faktor k_a udara.</p>
<p><strong>Sumber:</strong> DNV-RP-C203 (Fatigue Design of Offshore Steel Structures).</p>
</details>
<details><summary><h3>C. Mitigasi Praktis: Proteksi Katodik, Coating, dan Pemilihan Material</h3></summary>
<p><strong>Catatan:</strong> Tiga lapis pertahanan untuk mengembalikan umur lelah di lingkungan basah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih proteksi ekonomis untuk pompa dan struktur maritim.</p>
<h4>Poin bahasan</h4><ul><li>Anoda korban seng/aluminium (proteksi katodik).</li><li>Coating epoksi/krom-nikel tahan retak tanpa celah.</li><li>Pemilihan baja tahan karat duplex atau paduan nikel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sacrificial anode (anoda korban).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan proteksi katodik aktif kontinu karena satu goresan pada cat di air laut memicu pitting cepat.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pompa air laut industri sering memakai stainless steel duplex atau pelapisan tahan korosi sekaligus mengisolasi celah air diam (crevice). Latihan: sebutkan satu risiko bila coating pelindung mengelupas di satu titik kecil saja.</p>
<h4>Batas Cakupan</h4><p>Biaya perawatan periodik perlu dihitung dalam desain.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 10.</p>
<p><strong>Sumber:</strong> ASM Handbook Vol. 13A, Corrosion.</p>
</details>
<details><summary><h3>D. Celah Sempit (Crevice) dan Air Diam sebagai Perangkap Korosi</h3></summary>
<p><strong>Catatan:</strong> Menghindari desain baut/bushing yang menahan kantong air asin di dekat takik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan lubang drainase dan seal penahan air.</p>
<h4>Poin bahasan</h4><ul><li>Air tergenang di celah hub-poros memicu crevice corrosion yang cepat.</li><li>Kombinasi celah + takik bahu sangat berbahaya.</li><li>Gunakan seal lip kedap atau gemuk anti-air.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Crevice corrosion pada antarmuka poros-hub.</p>
<h4>Rumus &amp; prosedur</h4><p>Sediakan lubang pembuangan air pada rangka luar ruangan agar tak ada genangan permanen.</p>
<h4>Contoh &amp; latihan</h4><p>Banyak poros pompa industri patah tepat di ujung dudukan sleeve karena air laut menyelinap ke celah mikro di bawah O-ring yang aus. Latihan: cara murah mencegah air tergenang di dalam profil kotak rangka luar? (kunci: las tutup rapat atau beri lubang drainase bawah).</p>
<h4>Batas Cakupan</h4><p>Aspek desain detail kelautan.</p>
<h4>Keterkaitan</h4><p>Koneksi praktis ke pemeliharaan mesin.</p>
<p><strong>Sumber:</strong> API 610, 12th ed.</p>
</details>
<details><summary><h3>E. Ringkasan Kewaspadaan Lingkungan Basah</h3></summary>
<p><strong>Catatan:</strong> Tiga rambu bahaya sebelum memakai angka S_e buku teks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah asumsi lingkungan kerja.</p>
<h4>Poin bahasan</h4><ul><li>Komponen terkena hujan/embun terus-menerus?</li><li>Kontak langsung air tawar, air laut, atau cairan asam?</li><li>Terdapat celah retensi air dekat takik?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Uji kelayakan asumsi lingkungan udara kering.</p>
<h4>Rumus &amp; prosedur</h4><p>Rujuk standar khusus (DNV/ASME) bila salah satu rambu menyala.</p>
<h4>Contoh &amp; latihan</h4><p>Jangan pernah mencampur nilai k_a kering Shigley ke dalam desain dermaga tanpa faktor reduksi lingkungan resmi. Latihan: sebutkan satu standar rujukan kelelahan lepas pantai (kunci: DNV-RP-C203).</p>
<h4>Batas Cakupan</h4><p>Menutup bahasan lingkungan korosif.</p>
<h4>Keterkaitan</h4><p>Menuju bab penutup sambungan las Bab 18.</p>
<p><strong>Sumber:</strong> DNV-RP-C203; Callister & Rethwisch (2020).</p>
</details>
</details>

<details><summary><h2>Bab 18: Batas Analisis Kelelahan Tegangan Nominal untuk Sambungan Las Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menegaskan mengapa sambungan las tidak dapat dianalisis dengan faktor Marin/S_ut biasa dan wajib memakai kelas detail FAT.</p>
<details><summary><h3>A. Mengapa Kekuatan Lelah Sambungan Las Hampir Tidak Bergantung S_ut Baja</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan paradoks bahwa las pada baja mutu tinggi punya umur lelah nyaris sama dengan baja biasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari salah pakai rumus S_e' = 0,5*S_ut untuk sambungan las.</p>
<h4>Poin bahasan</h4><ul><li>Kaki las (weld toe) mengandung takik tajam alami dan inklusi terak mikro.</li><li>Zona HAZ membawa tegangan sisa tarik mendekati S_y.</li><li>Umur didominasi perambatan retak, bukan inisiasi!</li></ul>
<h4>Definisi &amp; notasi</h4><p>Weld toe = kaki ujung las; HAZ = Heat-Affected Zone.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan pernah menghitung sambungan las dengan faktor Marin polos; gunakan kelas detail FAT (Eurocode 3 / IIW).</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan baja struktur las dari S_ut = 430 MPa ke 800 MPa hampir tidak menaikkan umur lelah sambungan fillet weld as-welded! Latihan: mengapa? (kunci: didominasi cacat mikro kaki las dan tegangan sisa tarik).</p>
<h4>Batas Cakupan</h4><p>Rincian prosedur pengelasan berada di rumpun Manufaktur.</p>
<h4>Keterkaitan</h4><p>Menegaskan batas akhir Buku 42.</p>
<p><strong>Sumber:</strong> IIW Recommendations (Hobbacher, 2016); MSTECH (2026).</p>
</details>
<details><summary><h3>B. Konsep Kelas Detail (FAT Class) pada Eurocode 3 dan IIW</h3></summary>
<p><strong>Catatan:</strong> Mengenal angka referensi rentang tegangan Delta_sigma_C pada 2 x 10^6 siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca makna praktis kategori FAT 36 hingga FAT 125.</p>
<h4>Poin bahasan</h4><ul><li>Angka FAT menyatakan rentang tegangan izin (MPa) pada N = 2x10^6 siklus.</li><li>Las butt weld rata digerinda memiliki FAT jauh lebih tinggi daripada fillet weld melintang.</li><li>Kurva S-N las memiliki kemiringan baku m = 3.</li></ul>
<h4>Definisi &amp; notasi</h4><p>FAT / Detail Category pada N = 2x10^6 siklus.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih geometri sambungan las dari tabel Eurocode 3 / IIW sesuai kategori kelas detailnya.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan las butt yang diratakan dan lolos uji radiografi dapat mencapai FAT 112–125, sedangkan pelat pengaku las sudut melintang bisa turun ke FAT 50–80. Latihan: mana yang lebih tahan lelah, las tumpul rata (butt ground) atau las sudut melintang?</p>
<h4>Batas Cakupan</h4><p>Perhitungan penuh las multi-sumbu mengikuti IIW/Eurocode 3.</p>
<h4>Keterkaitan</h4><p>Menutup pembanding terhadap komponen tak dilas Bab 1–16.</p>
<p><strong>Sumber:</strong> EN 1993-1-9 (Eurocode 3); IIW (Hobbacher, 2016).</p>
</details>
<details><summary><h3>C. Mengapa Penggerindaan Kaki Las dan PWHT Meningkatkan Umur</h3></summary>
<p><strong>Catatan:</strong> Memahami teknik pasca-las sederhana untuk menghilangkan takik dan tegangan sisa tarik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengetahui opsi perbaikan bila sambungan las gagal kelelahan.</p>
<h4>Poin bahasan</h4><ul><li>Weld toe grinding menghaluskan sudut tajam kaki las.</li><li>Peening kaki las (HFMI/UIT) menyuntikkan tegangan sisa tekan.</li><li>PWHT memangkas tegangan sisa tarik mendekati nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>HFMI = High-Frequency Mechanical Impact treatment.</p>
<h4>Rumus &amp; prosedur</h4><p>Prioritaskan menghilangkan takik kaki las sebelum menambah tebal lasan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada sambungan las rangka truk atau boom derek, memoles kaki las searah beban dapat menaikkan kapasitas lelah lebih besar daripada sekadar menambah ketebalan throat las. Latihan: sebutkan dua cacat mikro yang dihilangkan saat weld toe grinding.</p>
<h4>Batas Cakupan</h4><p>Pengantar ringkas pasca-las.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 10.</p>
<p><strong>Sumber:</strong> IIW Recommendations (2016); AWS D1.1.</p>
</details>
<details><summary><h3>D. Menghindari Sambungan Las pada Area Momen Lentur Maksimum</h3></summary>
<p><strong>Catatan:</strong> Aturan tata letak dasar agar komponen berbeban siklik tetap awet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memindahkan sambungan las ke zona tegangan nominal rendah.</p>
<h4>Poin bahasan</h4><ul><li>Las hanya dipasang di dekat tumpuan bermomen kecil bila memungkinkan.</li><li>Jangan mengelas dudukan aksesoris kecil di tengah balok berbeban tinggi.</li><li>Cegah berhenti-mulai las di sudut kritis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip penempatan las.</p>
<h4>Rumus &amp; prosedur</h4><p>Pindahkan posisi las jauh dari puncak diagram momen.</p>
<h4>Contoh &amp; latihan</h4><p>Mengelas satu braket kecil untuk klem kabel di tengah bentang poros atau boom crane bisa memangkas umur lelahnya menjadi sepersepuluh akibat efek kaki las! Latihan: mengapa klem baut lebih aman daripada klem las pada boom derek?</p>
<h4>Batas Cakupan</h4><p>Prinsip desain detail mekanikal.</p>
<h4>Keterkaitan</h4><p>Menjaga konservatisme struktur bergetar.</p>
<p><strong>Sumber:</strong> AWS D1.1; EN 1993-1-9.</p>
</details>
<details><summary><h3>E. Peta Lanjut Estafet Pengetahuan: Menuju Buku 43 dan 46</h3></summary>
<p><strong>Catatan:</strong> Menyimpulkan cakupan lengkap 18 bab Buku 42 dan mengarahkan langkah estafet berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan Buku 42 secara tepat dalam rumpun Kekuatan Material dan Teori Kegagalan.</p>
<h4>Poin bahasan</h4><ul><li>Buku 42: batas daya tahan S_e, faktor Marin, K_f, dan S-N dasar.</li><li>Buku 43: kriteria tegangan rata-rata Goodman, Gerber, Soderberg, dan beban gabungan.</li><li>Buku 45: kegagalan creep suhu tinggi.</li><li>Buku 46: mekanika retakan dan laju tumbuh retak las.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Peta lengkap seri kelelahan dan kegagalan.</p>
<h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 43 untuk setiap komponen yang memikul kombinasi sigma_a dan sigma_m > 0.</p>
<h4>Contoh &amp; latihan</h4><p>Seluruh perhitungan Marin dan K_f dari Buku 42 langsung menjadi bahan baku utama Buku 43. Latihan: buku mana yang membahas kriteria tegangan rata-rata Goodman? (kunci: Buku 43).</p>
<h4>Batas Cakupan</h4><p>Penutup seluruh cakupan Buku 42.</p>
<h4>Keterkaitan</h4><p>Membuka transisi menuju Buku 43 (Baris 50).</p>
<p><strong>Sumber:</strong> Budynas & Nisbett (2020), 11th ed.; Dowling (2013), 4th ed.</p>
</details>
</details>
