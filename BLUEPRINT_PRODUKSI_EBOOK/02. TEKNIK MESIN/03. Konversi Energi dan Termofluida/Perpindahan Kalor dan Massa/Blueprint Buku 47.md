<h1>Panas di Elektronik: Heat Sink dan Manajemen Termal</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 03. Konversi Energi dan Termofluida | Kelompok Perpindahan Kalor dan Massa | Blueprint Buku 47 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Manajemen termal elektronik: sumber panas di PCB (CPU, power MOSFET, LED); heat sink (ekstrusi, stok) — desain dan seleksi; thermal interface material (pasta, pad); heat pipe dan vapor chamber pengantar; fan dan airflow management; junction-to-ambient budget; pengukuran suhu (termokopel, IR camera); reliability akibat panas (electromigration sekilas). TIDAK membahas desain elektronik dan PCB detail (milik cabang Elektronika, Semikonduktor, dan Mikroelektronika di bidang 04 KELISTRIKAN), tidak membahas pendinginan pusat data penuh (di luar cakupan seri ini), dan tidak membahas konduksi numerik (milik Buku 46 (Konversi Energi dan Termofluida)).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Bergman et al. (2017)</strong> — Theodore L. Bergman, Adrienne S. Lavine, Frank P. Incropera, dan David P. DeWitt, <em>Incropera's Principles of Heat and Mass Transfer</em>, Edisi ke-8, Wiley, 2017.</li>
<li><strong>Cengel &amp; Ghajar (2020)</strong> — Yunus A. Çengel dan Afshin J. Ghajar, <em>Heat and Mass Transfer: Fundamentals and Applications</em>, Edisi ke-6, McGraw-Hill, 2020.</li>
<li><strong>Kraus et al. (2001)</strong> — Allan D. Kraus, Abdul Aziz, dan James Welty, <em>Extended Surface Heat Transfer</em>, Wiley, 2001.</li>
<li><strong>Sergent &amp; Krum (1998)</strong> — Jerry E. Sergent dan Al Krum, <em>Thermal Management Handbook for Electronic Assemblies</em>, McGraw-Hill, 1998.</li>
<li><strong>JEDEC (2010)</strong> — JEDEC Standard, <em>JESD51-14: Transient Dual Interface Test Method for the Measurement of the Thermal Resistance Junction-to-Case of Semiconductor Devices with Heat Flow Through a Single Path</em>, JEDEC, 2010.</li>
</ul>

<h2>Daftar Bab Buku 47</h2>

<details>
<summary><h2>Bab 1: Sumber Panas di Elektronik dan Anggaran Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan asal disipasi daya pada CPU, MOSFET, dan LED serta hukum Ohm termal untuk menyusun anggaran suhu <em>junction-to-ambient</em>.</p>
<details>
<summary><h3>A. Disipasi Daya pada CPU, MOSFET, dan LED</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengidentifikasi mekanisme pembangkitan panas pada tiga kelas komponen elektronik paling umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi mekanisme pembangkitan panas pada tiga kelas komponen elektronik paling umum.</p>
<h4>Poin bahasan</h4><p>Pada <strong>CPU/SoC</strong>, panas berasal dari daya dinamis switching (<code>C V² f</code>) dan daya bocor statis. Pada <strong>power MOSFET</strong>, rugi total mencakup rugi konduksi (<code>I² R_DS(on)</code>) dan rugi switching. Pada <strong>LED</strong>, hanya sebagian daya listrik menjadi cahaya, sisanya (<code>60–80%</code>) menjadi panas di <em>junction</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_tot = P_konduksi + P_switching</code>; untuk LED: <code>P_panas = (1 − η_optik) · P_listrik</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca rugi daya maksimum dari datasheet komponen. 2. Hitung pada kondisi suhu kasus terpanas (karena <code>R_DS(on)</code> naik saat panas). 3. Tambahkan margin keselamatan <code>15–20%</code>.</p>
<h4>Contoh &amp; latihan</h4><p>MOSFET mengalirkan <code>I = 10 A</code> dengan <code>R_DS(on) = 0,02 Ω</code> dan rugi switching <code>1,5 W</code>: <code>P_tot = 10²(0,02) + 1,5 = 3,5 W</code>. Latihan: hitung <code>P_panas</code> LED <code>5 W</code> dengan efisiensi optik <code>35%</code>. Jawaban: <code>3,25 W</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada taksiran beban panas termal; desain rangkaian PCB dan kendali PWM dibahas di bidang Kelistrikan.</p>
<h4>Keterkaitan</h4><p>Dasar seluruh perhitungan resistansi termal Bab 2–12.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nilai <code>R_DS(on)</code> pada <code>25 °C</code> untuk menghitung disipasi MOSFET saat bekerja di <code>100 °C</code>.</p>
</details>
<details>
<summary><h3>B. Analogi Resistansi Termal (Hukum Ohm Termal)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memodelkan aliran panas tunak dari chip ke udara sekitar memakai jaringan seri–paralel resistansi termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memodelkan aliran panas tunak dari chip ke udara sekitar memakai jaringan seri–paralel resistansi termal.</p>
<h4>Poin bahasan</h4><p>Sama seperti arus listrik mengalir akibat beda tegangan, laju panas <strong><code>q</code> (W)</strong> mengalir akibat beda suhu <strong><code>ΔT</code> (°C)</strong> melalui resistansi termal <strong><code>R_θ</code> (°C/W atau K/W)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔT = T_j − T_a = q · R_θ,ja</code>, dengan <code>R_θ,ja = R_θ,jc + R_θ,cs + R_θ,sa</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar jalur panas dari <em>junction</em> → <em>case</em> → TIM → <em>heat sink</em> → udara. 2. Jumlahkan seluruh <code>R_θ</code> yang tersusun seri. 3. Hitung suhu <code>T_j = T_a + q · R_θ,total</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Chip <code>q = 20 W</code> pada <code>T_a = 40 °C</code> dengan <code>R_θ,jc = 0,5 K/W</code>, <code>R_θ,cs = 0,3 K/W</code>, <code>R_θ,sa = 1,7 K/W</code>: <code>R_θ,tot = 2,5 K/W</code>, maka <code>T_j = 40 + 20 × 2,5 = 90 °C</code>. Latihan: hitung <code>T_j</code> jika <code>R_θ,sa</code> diturunkan ke <code>0,7 K/W</code>. Jawaban: <code>70 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Model tunak 1D; analisis transien pulsa daya singkat dibahas di Bab 15.</p>
<h4>Keterkaitan</h4><p>Menjadi bahasa standar seluruh buku manajemen termal elektronik.</p>
<h4>Kesalahan umum</h4><p>Menambahkan nilai <code>R_θ</code> untuk dua jalur pembuangan paralel alih-alih memakai rumus paralel <code>1/R_tot = 1/R_1 + 1/R_2</code>.</p>
</details>
<details>
<summary><h3>C. Anggaran Termal <em>Junction-to-Ambient</em> (Thermal Budget)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan nilai resistansi termal maksimum yang masih diizinkan untuk <em>heat sink</em> (<code>R_θ,sa,max</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan nilai resistansi termal maksimum yang masih diizinkan untuk <em>heat sink</em> (<code>R_θ,sa,max</code>).</p>
<h4>Poin bahasan</h4><p>Dengan menetapkan batas suhu <em>junction</em> aman (<code>T_j,max</code>, biasanya <code>15–25 °C</code> di bawah rating absolut) dan suhu udara dalam casing (<code>T_a,lokal</code>), kita dapat langsung menghitung anggaran maksimum untuk <em>heat sink</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_θ,sa,max = (T_j,max − T_a,lokal) / q − R_θ,jc − R_θ,cs</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan <code>T_j,design</code> (<code>T_j,abs − margin</code>). 2. Gunakan <code>T_a,lokal</code> di dalam casing, bukan suhu ruang luar. 3. Selesaikan <code>R_θ,sa,max</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Daya <code>q = 30 W</code>, <code>T_j,design = 100 °C</code>, <code>T_a,lokal = 45 °C</code>, <code>R_θ,jc = 0,4 K/W</code>, <code>R_θ,cs = 0,25 K/W</code>: <code>R_θ,sa,max = 55/30 − 0,65 = 1,18 K/W</code>. Latihan: hitung <code>R_θ,sa,max</code> bila <code>T_a,lokal</code> naik menjadi <code>55 °C</code>. Jawaban: <code>0,85 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk jalur konduksi utama satu arah melalui <em>case</em>.</p>
<h4>Keterkaitan</h4><p>Kriteria langsung pemilihan <em>heat sink</em> pada Bab 3–4.</p>
<h4>Kesalahan umum</h4><p>Memakai suhu ruangan <code>25 °C</code> sebagai <code>T_a</code> padahal udara di dalam boks adaptor sudah mencapai <code>50 °C</code>.</p>
</details>
<details>
<summary><h3>D. Arti Parameter <code>Ψ_JT</code> dan <code>R_θ,jc</code> dalam Datasheet</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan resistansi termal sejati (<code>R_θ,jc</code>) dari parameter korelasi karakterisasi (<code>Ψ_JT</code>) menurut standar JEDEC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan resistansi termal sejati (<code>R_θ,jc</code>) dari parameter korelasi karakterisasi (<code>Ψ_JT</code>) menurut standar JEDEC.</p>
<h4>Poin bahasan</h4><p><strong><code>R_θ,jc</code></strong> mengasumsikan seluruh panas keluar lewat satu permukaan atas menuju <em>heat sink</em>. Sebaliknya, <strong><code>Ψ_JT</code></strong> hanyalah rasio empiris <code>(T_j − T_top) / P_tot</code> yang sangat berguna untuk memperkirakan <code>T_j</code> dari pengukuran suhu permukaan atas paket.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_j = T_top + Ψ_JT · P_tot</code> (bukan menggunakan <code>R_θ,jc</code> ketika sebagian panas bocor ke PCB) (JEDEC, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan <code>R_θ,jc</code> bila hampir 100% panas dipandu lewat <em>heat sink</em> tunggal. 2. Gunakan <code>Ψ_JT</code> saat memperkirakan <code>T_j</code> dari termokopel/kamera IR di atas chip yang sudah terpasang di PCB.</p>
<h4>Contoh &amp; latihan</h4><p>Chip <code>P = 12 W</code>, <code>T_top = 78 °C</code>, datasheet menyebut <code>Ψ_JT = 0,4 K/W</code> dan <code>R_θ,jc = 2,5 K/W</code>: taksiran benar <code>T_j = 78 + 12(0,4) = 82,8 °C</code>. Latihan: berapa overestimasi suhu bila keliru memakai <code>R_θ,jc</code>? Jawaban: <code>108 °C</code> (<code>+25,2 °C</code> meleset).</p>
<h4>Batas Cakupan</h4><p>Fokus pada interpretasi standar JEDEC; tidak membahas pengujian lab dual-interface.</p>
<h4>Keterkaitan</h4><p>Menghubungkan datasheet dengan pengukuran suhu Bab 12.</p>
<h4>Kesalahan umum</h4><p>Mengalikan daya total paket dengan <code>R_θ,jc</code> untuk membaca <code>T_j</code> dari foto kamera termal IR.</p>
</details>
<details>
<summary><h3>E. Pengaruh Densitas Daya dan Hot Spot Lokal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali mengapa dua chip berdaya sama tetapi berbeda luas mati (<em>die</em>) mengalami kenaikan suhu jauh berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali mengapa dua chip berdaya sama tetapi berbeda luas mati (<em>die</em>) mengalami kenaikan suhu jauh berbeda.</p>
<h4>Poin bahasan</h4><p>Meskipun sama-sama mendisipasikan <code>10 W</code>, chip <em>die</em> kecil (<code>5 × 5 mm</code>) memiliki <strong>fluks panas <code>q&#x27;&#x27; = 40 W/cm²</code></strong>—empat kali lipat lebih padat dibandingkan chip <code>10 × 10 mm</code> (<code>10 W/cm²</code>). Fluks tinggi memicu <em>spreading resistance</em> besar.</p>
<h4>Definisi &amp; notasi</h4><p><code>q&#x27;&#x27; = q / A_die</code> (lazim dinyatakan dalam <code>W/cm²</code>) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas aktif <em>die</em> dalam <code>cm²</code>. 2. Bagi daya total dengan luas tersebut. 3. Pilih basis <em>heat sink</em> tebal, tembaga, atau <em>vapor chamber</em> bila <code>q&#x27;&#x27; &gt; 30 W/cm²</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Chip LED <code>3 W</code> pada area <code>1,5 × 1,5 mm</code> (<code>0,0225 cm²</code>): fluks panas <code>q&#x27;&#x27; = 3 / 0,0225 = 133 W/cm²</code>! Latihan: hitung <code>q&#x27;&#x27;</code> untuk prosesor <code>65 W</code> pada <em>die</em> <code>2 cm²</code>. Jawaban: <code>32,5 W/cm²</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran fluks rata-rata; pemetaan <em>hot spot</em> tingkat transistor di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan <em>spreading resistance</em> di Bab 5.</p>
<h4>Kesalahan umum</h4><p>Melihat daya total <code>3 W</code> sebagai beban kecil tanpa memeriksa ukuran <em>die</em> LED yang hanya <code>2 mm²</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Thermal Interface Material (TIM): Pasta, Pad, dan Phase-Change</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas peran krusial celah udara mikroskopis antara chip dan <em>heat sink</em> serta cara menghitung resistansi kontak <code>R_θ,cs</code>.</p>
<details>
<summary><h3>A. Mengapa Celah Udara Mikroskopis Sangat Menghambat Panas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan secara kuantitatif mengapa dua permukaan logam yang tampak rata hanya bersentuhan <code>&lt; 5%</code> luas nyatanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara kuantitatif mengapa dua permukaan logam yang tampak rata hanya bersentuhan <code>&lt; 5%</code> luas nyatanya.</p>
<h4>Poin bahasan</h4><p>Karena kekasaran permukaan mikroskopis, lebih dari <code>95%</code> ruang antarmuka terisi <strong>udara diam</strong> yang konduktivitas termalnya sangat buruk (<code>k_udara ≈ 0,026 W/m·K</code> vs aluminium <code>~200 W/m·K</code>). TIM mengisi celah udara ini untuk menurunkan <code>R_θ,cs</code> secara drastis.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_θ,cs = t_BLT / (k_TIM · A) + R_c1 + R_c2</code>, dengan <code>t_BLT</code> <em>bond line thickness</em> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Taksir atau ukur ketebalan lapisan TIM (<code>t_BLT</code>). 2. Bagi dengan hasil kali <code>k_TIM</code> dan luas kontak <code>A</code>. 3. Tambahkan resistansi kontak batas bila disediakan datasheet.</p>
<h4>Contoh &amp; latihan</h4><p>Celah udara tipis <code>t = 50 µm</code> pada chip <code>A = 4 cm²</code> (<code>0,0004 m²</code>): <code>R_udara = 5×10⁻⁵ / (0,026 × 0,0004) = 4,81 K/W</code>! Bila diisi pasta <code>k = 5 W/m·K</code>, turun menjadi <code>0,025 K/W</code> (<code>192×</code> lebih baik!). Latihan: hitung <code>R_TIM</code> jika <code>t = 100 µm</code> dan <code>k = 4 W/m·K</code>. Jawaban: <code>0,0625 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada antarmuka datar; <em>spreading</em> di dasar <em>heat sink</em> dibahas di Bab 5.</p>
<h4>Keterkaitan</h4><p>Mendasari perhitungan <code>R_θ,cs</code> pada anggaran termal Bab 1/C.</p>
<h4>Kesalahan umum</h4><p>Mengoleskan pasta termal terlalu tebal sehingga <code>t_BLT</code> membesar dan justru menaikkan resistansi termal.</p>
</details>
<details>
<summary><h3>B. Perbandingan Pasta Termal, Thermal Pad, dan PCM</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih kelas TIM paling sesuai berdasarkan konduktivitas, ketebalan celah, dan kemudahan perakitan produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih kelas TIM paling sesuai berdasarkan konduktivitas, ketebalan celah, dan kemudahan perakitan produksi.</p>
<h4>Poin bahasan</h4><p><strong>Pasta termal</strong> (<code>k = 3–12 W/m·K</code>, <code>t_BLT ≈ 20–50 µm</code>) terbaik untuk tekanan klem tinggi. <strong>Thermal pad silikon</strong> (<code>k = 1–8 W/m·K</code>, <code>t = 0,5–3 mm</code>) unggul mengisi celah tidak rata/multi-chip. <strong>Phase-change material (PCM)</strong> meleleh tipis pada <code>45–60 °C</code> dan tahan <em>pump-out</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Bandingkan nilai efektif <code>t_BLT / k_TIM</code> (satuan impedansi area <code>cm²·K/W</code>) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan toleransi ketebalan celah mekanis. 2. Hitung impedansi <code>t / k</code> untuk tiap kandidat TIM. 3. Periksa kebutuhan isolasi listrik (pad unggul bila <code>V_isol &gt; 1 kV</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Area <code>A = 2 cm²</code>: pasta <code>k = 5 W/m·K, t = 40 µm</code> → <code>R = 0,04 K/W</code>; pad <code>k = 5 W/m·K, t = 1 mm</code> → <code>R = 1,00 K/W</code> (<code>25×</code> lebih besar!). Latihan: berapa <code>k</code> pad <code>1 mm</code> yang dibutuhkan agar menyamai pasta <code>40 µm</code> (<code>k = 5</code>)? Jawaban: <code>125 W/m·K</code> (tidak realistis secara komersial).</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup <em>liquid metal</em> galinstan atau solder <em>die-attach</em> khusus ruang angkasa.</p>
<h4>Keterkaitan</h4><p>Kriteria pemilihan bahan untuk rakitan modul daya dan LED.</p>
<h4>Kesalahan umum</h4><p>Hanya membandingkan angka <code>k_TIM</code> di kemasan tanpa memperhitungkan ketebalan <code>t_BLT</code>.</p>
</details>
<details>
<summary><h3>C. Pengaruh Tekanan Klem (Mounting Pressure) pada <code>t_BLT</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana gaya pegas atau baut pengikat menurunkan resistansi antarmuka dengan menipiskan <code>t_BLT</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana gaya pegas atau baut pengikat menurunkan resistansi antarmuka dengan menipiskan <code>t_BLT</code>.</p>
<h4>Poin bahasan</h4><p>Menaikkan tekanan mekanis dari <code>10 psi</code> ke <code>50 psi</code> memeras kelebihan pasta keluar dan merapatkan titik kontak logam ke logam. Untuk <em>thermal pad</em>, kompresi ideal berkisar <strong><code>20–30%</code></strong> dari tebal awal.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_kontak = F_klem / A_kontak</code> (umumnya <code>20–50 psi</code> / <code>140–350 kPa</code> untuk pasta) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek batas gaya tekan mekanis maksimum chip/PCB. 2. Pilih pegas baut merata di keempat sudut. 3. Uji kompresi <em>thermal pad</em> agar tidak merusak solder BGA.</p>
<h4>Contoh &amp; latihan</h4><p>Empat pegas baut masing-masing memberi <code>F = 25 N</code> (<code>total 100 N</code>) pada chip <code>A = 20 × 20 mm</code> (<code>4×10⁻⁴ m²</code>): <code>P = 100 / 4×10⁻⁴ = 250 kPa</code> (<code>36 psi</code> — rentang ideal!). Latihan: hitung tekanan jika hanya dua baut <code>20 N</code> dipakai. Jawaban: <code>100 kPa</code> (<code>14,5 psi</code>).</p>
<h4>Batas Cakupan</h4><p>Fokus pada dampak termal tekanan; analisis lenturan PCB dibahas secara mekanis terpisah.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 2/A tentang ketebalan <code>t_BLT</code>.</p>
<h4>Kesalahan umum</h4><p>Mengencangkan baut sepihak secara tidak merata sehingga <em>heat sink</em> miring dan menciptakan celah udara baji.</p>
</details>
<details>
<summary><h3>D. Fenomena <em>Pump-Out</em> dan Degradasi Penuaan TIM</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa pasta termal menurun kinerjanya setelah ribuan siklus pemanasan dan pendinginan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa pasta termal menurun kinerjanya setelah ribuan siklus pemanasan dan pendinginan.</p>
<h4>Poin bahasan</h4><p>Akibat perbedaan koefisien muai termal antara silikon dan aluminium (<em>CTE mismatch</em>), pelengkungan mikroskopis terus-menerus memompa pasta keluar dari tengah <em>die</em> (<strong>pump-out</strong>), menaikkan <code>R_θ,cs</code> seiring umur pakai.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahkan faktor penuaan desain <code>R_θ,cs,EOL = 1,2–1,5 × R_θ,cs,awal</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi jumlah siklus termal sepanjang umur produk. 2. Pilih pasta berviskositas tinggi atau PCM untuk <em>bare-die</em>. 3. Masukkan margin <code>EOL</code> (<em>end-of-life</em>) dalam anggaran termal.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>R_θ,cs,awal = 0,25 K/W</code> dan faktor penuaan <code>1,4×</code>, maka desain wajib lulus uji pada <code>R_θ,cs,EOL = 0,35 K/W</code>. Pada <code>q = 40 W</code>, kenaikan suhu akhir umur sebesar <code>4 °C</code>. Latihan: hitung kenaikan suhu bila <code>q = 80 W</code>. Jawaban: <code>8 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran desain keandalan dasar; uji <em>thermal cycling</em> formal mengacu standar industri.</p>
<h4>Keterkaitan</h4><p>Menautkan antarmuka termal dengan keandalan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Memvalidasi suhu hanya pada prototipe baru tanpa memperhitungkan penurunan kualitas TIM setelah bertahun-tahun.</p>
</details>
<details>
<summary><h3>E. Isolasi Listrik pada Antarmuka Transistor Daya</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menangani kasus tab logam MOSFET/IGBT yang bertegangan tinggi namun harus dipasang ke satu <em>heat sink</em> bersama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menangani kasus tab logam MOSFET/IGBT yang bertegangan tinggi namun harus dipasang ke satu <em>heat sink</em> bersama.</p>
<h4>Poin bahasan</h4><p>Isolator mika, <em>alumina pad</em>, atau <em>sil-pad</em> mencegah korsleting ke <em>heat sink</em> arde (<em>ground</em>), tetapi menambah resistansi termal cukup besar. Pemilihannya adalah kompromi antara tegangan tembus dan <code>R_θ</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_tot,cs = R_isolator + R_pasta1 + R_pasta2</code> (bila mika memakai pasta di kedua sisi) (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan tegangan isolasi wajib (<code>V_DC</code> + lonjakan). 2. Pilih ketebalan isolator minimum yang aman. 3. Pastikan <em>thermal grease</em> diaplikasikan tipis di kedua sisi isolator keras.</p>
<h4>Contoh &amp; latihan</h4><p>Paket TO-220 memakai <em>sil-pad</em> (<code>R = 0,9 K/W</code>) pada <code>q = 15 W</code> menimbulkan lonjakan <code>ΔT = 13,5 °C</code>. Bila diganti <em>ceramic AlN pad</em> (<code>R = 0,35 K/W</code>), <code>ΔT</code> turun ke <code>5,25 °C</code>. Latihan: berapa penghematan suhu pada <code>q = 25 W</code>? Jawaban: <code>13,75 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus isolasi termal–listrik dasar; desain jarak rambat tegangan tinggi (<em>creepage</em>) di bidang Kelistrikan.</p>
<h4>Keterkaitan</h4><p>Aplikasi praktis pad/isolator Bab 2/B.</p>
<h4>Kesalahan umum</h4><p>Lupa memasang <em>bushing</em> plastik pada baut logam sehingga tetap terjadi korsleting ke tab MOSFET.</p>
</details>
<details>
<summary><h3>F. Praktik Aplikasi Pasta Termal yang Konsisten di Produksi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih metode pengolesan pasta termal (stensil, pola titik, atau X) agar bebas gelembung udara dan ketebalan seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih metode pengolesan pasta termal (stensil, pola titik, atau X) agar bebas gelembung udara dan ketebalan seragam.</p>
<h4>Poin bahasan</h4><p>Pada produksi massal, metode <strong>cetak stensil</strong> (<em>screen/stencil printing</em>) menghasilkan <code>t_BLT</code> paling seragam dan hemat bahan. Untuk perakitan manual, pola titik tengah atau tanda <code>X</code> menekan jebakan kantong udara dibanding meratakan pakai spatula tipis.</p>
<h4>Definisi &amp; notasi</h4><p>Kantong udara seluas <code>10%</code> di tengah <em>die</em> dapat menaikkan <code>R_θ,cs</code> lokal lebih dari <code>25%</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bersihkan permukaan dengan isopropil alkohol (<code>≥ 99%</code>). 2. Terapkan volume pasta sesuai perhitungan <code>A × t_target</code>. 3. Tekan <em>heat sink</em> lurus ke bawah tanpa digeser-geser miring.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk chip <code>20 × 20 mm</code> (<code>400 mm²</code>) dengan target <code>t_BLT = 50 µm</code> (<code>0,05 mm</code>), volume pasta ideal hanya <strong><code>20 mm³</code> (<code>0,02 mL</code>)</strong>! Latihan: hitung volume pasta untuk chip <code>30 × 30 mm</code> (<code>t = 40 µm</code>). Jawaban: <code>0,036 mL</code>.</p>
<h4>Batas Cakupan</h4><p>Panduan perakitan manufaktur dasar; tidak mencakup robotika <em>dispensing</em> otomatis.</p>
<h4>Keterkaitan</h4><p>Melengkapi teori ketebalan TIM Bab 2/A.</p>
<h4>Kesalahan umum</h4><p>Menaruh terlalu banyak pasta hingga meluber mengenai kaki-kaki komponen SMD di sekitar <em>die</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Dasar Perpindahan Panas pada Sirip dan Efisiensi Fin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teori permukaan diperluas (<em>extended surface</em>): mengapa sirip memperbesar luas tetapi efektivitasnya menurun bila terlalu panjang.</p>
<details>
<summary><h3>A. Parameter Sirip <code>m</code>, Efisiensi Sirip (<code>η_f</code>), dan Efektivitas (<code>ε_f</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung efisiensi dan efektivitas sebuah sirip lurus berpenampang seragam dengan pendekatan 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efisiensi dan efektivitas sebuah sirip lurus berpenampang seragam dengan pendekatan 1D.</p>
<h4>Poin bahasan</h4><p>Suhu sirip selalu turun mendekati ujungnya sehingga tidak semua luas sirip bekerja pada <code>ΔT</code> penuh. <strong>Efisiensi sirip (<code>η_f</code>)</strong> membandingkan panas aktual dengan panas ideal bila seluruh sirip bersuhu dasar <code>T_b</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>m = √(h P / (k A_c))</code>; untuk ujung adiabatik: <code>η_f = tanh(m L) / (m L)</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung parameter <code>m</code> dari <code>h</code>, keliling <code>P</code>, konduktivitas <code>k</code>, dan luas penampang <code>A_c</code>. 2. Evaluasi <code>m L</code> dan <code>η_f</code>. 3. Pastikan efektivitas <code>ε_f = q_f / (h A_c ΔT_b) ≥ 2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sirip aluminium (<code>k = 200 W/m·K</code>), tebal <code>t = 2 mm</code>, panjang <code>L = 40 mm</code>, lebar <code>w = 100 mm</code>, <code>h = 25 W/m²·K</code>: <code>m = √(2 × 25 / (200 × 0,002)) = 11,18 m⁻¹</code>, <code>mL = 0,447</code>, <code>η_f = tanh(0,447)/0,447 = 93,8%</code>. Latihan: hitung <code>η_f</code> bila sirip diganti baja tahan karat (<code>k = 16 W/m·K</code>). Jawaban: <code>m = 39,5 m⁻¹</code>, <code>η_f = 58,3%</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan 1D ujung adiabatik; koreksi ujung aktif dibahas dengan <code>L_c = L + t/2</code>.</p>
<h4>Keterkaitan</h4><p>Dasar desain seluruh <em>heat sink</em> ekstrusi Bab 4.</p>
<h4>Kesalahan umum</h4><p>Memperpanjang sirip hingga nilai <code>m L &gt; 2,5</code> padahal penambahan panas di ujungnya nyaris nol.</p>
</details>
<details>
<summary><h3>B. Efisiensi Total Array Sirip (<code>η_0</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan luas sirip (<code>A_f</code>) dan luas dasar terbuka (<code>A_b</code>) untuk menghitung kinerja total <em>heat sink</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan luas sirip (<code>A_f</code>) dan luas dasar terbuka (<code>A_b</code>) untuk menghitung kinerja total <em>heat sink</em>.</p>
<h4>Poin bahasan</h4><p>Karena dasar di antara sirip bekerja pada efisiensi <code>100%</code> sementara sirip pada <code>η_f</code>, <strong>efisiensi keseluruhan (<code>η_0</code>)</strong> menjadi rata-rata tertimbang berdasarkan luas keduanya.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_0 = 1 − (A_f / A_t)(1 − η_f)</code>, dengan <code>A_t = A_f + A_b</code>; dan <code>R_θ,sa = 1 / (η_0 h A_t)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas total sirip <code>A_f</code> dan luas celah dasar <code>A_b</code>. 2. Evaluasi <code>η_0</code> dari <code>η_f</code>. 3. Hitung resistansi termal konveksi <code>R_θ,sa</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Heat sink dengan <code>A_f = 0,08 m²</code>, <code>A_b = 0,02 m²</code> (<code>A_t = 0,10 m²</code>), <code>η_f = 0,90</code>, <code>h = 20 W/m²·K</code>: <code>η_0 = 1 − 0,8(0,1) = 0,92</code>, maka <code>R_θ,sa = 1 / (0,92 × 20 × 0,10) = 0,543 K/W</code>. Latihan: hitung <code>R_θ,sa</code> jika <code>h</code> naik ke <code>40 W/m²·K</code> (asumsi <code>η_f</code> tetap <code>0,90</code>). Jawaban: <code>0,272 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan koefisien konveksi <code>h</code> seragam di seluruh permukaan sirip.</p>
<h4>Keterkaitan</h4><p>Rumus inti estimasi awal kinerja <em>heat sink</em> Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>R_θ,sa = 1 / (h A_t)</code> tanpa memasukkan faktor koreksi efisiensi <code>η_0</code>.</p>
</details>
<details>
<summary><h3>C. Pemilihan Material Sirip: Aluminium vs Tembaga</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan konduktivitas, massa jenis, dan biaya antara aluminium (<code>6063</code>/<code>6061</code>) dan tembaga (<code>C11000</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan konduktivitas, massa jenis, dan biaya antara aluminium (<code>6063</code>/<code>6061</code>) dan tembaga (<code>C11000</code>).</p>
<h4>Poin bahasan</h4><p>Tembaga memiliki <code>k ≈ 390 W/m·K</code> (hampir <code>2×</code> aluminium <code>~200 W/m·K</code>), tetapi <strong><code>3,3×</code> lebih berat</strong> dan jauh lebih mahal. Untuk konveksi alami dengan <code>η_f &gt; 90%</code>, mengganti aluminium ke tembaga hampir tidak menurunkan <code>R_θ,sa</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Tembaga terutama unggul pada <strong>basis penyebar panas</strong> (<em>spreader</em>) dan kondisi <em>high-h</em> di mana <code>m L</code> besar (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>η_f</code> memakai aluminium. 2. Bila <code>η_f &gt; 0,90</code>, tetap pakai aluminium karena murah dan ringan. 3. Gunakan hibrida pelat tembaga + sirip aluminium bila fluks lokal sangat tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 3/A (<code>h = 25</code>, <code>L = 40 mm</code>), aluminium memberi <code>η_f = 93,8%</code> dan tembaga <code>96,8%</code>—selisih hanya <code>3%</code> dengan bobot <code>3,3×</code> lipat! Latihan: hitung massa sirip tembaga jika versi aluminiumnya seberat <code>0,3 kg</code>. Jawaban: <code>~1,0 kg</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada evaluasi termal–massa; proses <em>skiving</em>/ekstrusi dibahas di Bab 4.</p>
<h4>Keterkaitan</h4><p>Dasar keputusan desain ekonomis produk elektronik.</p>
<h4>Kesalahan umum</h4><p>Membayar mahal untuk <em>heat sink</em> tembaga penuh pada aplikasi konveksi alami berdaya rendah.</p>
</details>
<details>
<summary><h3>D. Jarak Antar-Sirip Optimum untuk Konveksi Alami</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari penumpukan sirip terlalu rapat yang justru mencekik aliran udara apung dan menyatukan lapisan batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari penumpukan sirip terlalu rapat yang justru mencekik aliran udara apung dan menyatukan lapisan batas.</p>
<h4>Poin bahasan</h4><p>Pada konveksi alami (tanpa kipas), bila jarak celah antar-sirip <code>S</code> terlalu sempit, dua lapisan batas termal dari sirip berhadapan bertemu dan mematikan gerak udara ke atas. Terdapat <strong><code>S_opt</code></strong> yang memaksimalkan total panas terbuang.</p>
<h4>Definisi &amp; notasi</h4><p>Korelasi Elenbaas untuk pelat vertikal: <code>S_opt ≈ 2,714 · L_h / Ra_L^(1/4)</code> (lazim <code>S ≈ 6–12 mm</code>) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung bilangan Rayleigh berbasis tinggi vertikal sirip <code>L_h</code>. 2. Evaluasi <code>S_opt</code> untuk celah bebas. 3. Cek bahwa <code>S</code> tidak terlalu rapat (hindari <code>&lt; 5 mm</code> di udara tenang).</p>
<h4>Contoh &amp; latihan</h4><p>Heat sink vertikal <code>L_h = 0,10 m</code> dengan <code>Ra_L = 10⁶</code>: <code>Ra_L^(1/4) = 31,6</code>, maka <code>S_opt ≈ 2,714 × 0,10 / 31,6 = 8,6 mm</code>. Latihan: bila <code>Ra_L = 1,6×10⁷</code> (<code>Ra^(1/4) = 63,2</code>), berapa <code>S_opt</code>? Jawaban: <code>4,3 mm</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk orientasi sirip vertikal; sirip miring/horizontal mengalami penurunan performa.</p>
<h4>Keterkaitan</h4><p>Membedakan aturan desain konveksi alami Bab 4 vs paksa Bab 8.</p>
<h4>Kesalahan umum</h4><p>Memasang 30 sirip berjarak <code>2 mm</code> pada aplikasi tanpa kipas dengan harapan panas makin cepat keluar.</p>
</details>
<details>
<summary><h3>E. Orientasi Sirip dan Efek Penghambatan Lapisan Batas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur penurunan kinerja <em>heat sink</em> konveksi alami ketika dipasang mendatar atau terbalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur penurunan kinerja <em>heat sink</em> konveksi alami ketika dipasang mendatar atau terbalik.</p>
<h4>Poin bahasan</h4><p>Heat sink konveksi alami selalu terbaik saat sirip berdiri <strong>vertikal</strong>. Pemasangan horizontal menghalangi saluran cerobong alami sehingga nilai <code>h</code> turun sekitar <strong><code>25–40%</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor koreksi orientasi: vertikal = <code>1,0</code>, horizontal menghadap atas = <code>0,7–0,8</code>, terbalik menghadap bawah = <code>0,5–0,6</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan orientasi kerja akhir produk. 2. Kalikan <code>h</code> konveksi alami dengan faktor koreksi orientasi. 3. Perbesar ukuran <em>heat sink</em> bila orientasi terpaksa horizontal.</p>
<h4>Contoh &amp; latihan</h4><p>Heat sink vertikal ber-rating <code>R_θ,sa = 1,0 K/W</code> dipasang menghadap atas secara horizontal (faktor <code>0,75</code>): <code>R_θ,sa</code> efektif naik menjadi <code>1,0 / 0,75 = 1,33 K/W</code>. Latihan: hitung <code>R_θ,sa</code> jika dipasang terbalik (faktor <code>0,55</code>). Jawaban: <code>1,82 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak berdampak signifikan pada aliran paksa berkecepatan tinggi (<code>v &gt; 2 m/s</code>).</p>
<h4>Keterkaitan</h4><p>Menautkan geometri sirip dengan penempatan mekanis produk.</p>
<h4>Kesalahan umum</h4><p>Mengambil nilai <code>R_θ,sa</code> katalog (diuji vertikal) untuk produk yang dipasang telungkup di langit-langit.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Desain dan Seleksi Heat Sink (Ekstrusi, Skived, dan Stok)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca memilih <em>heat sink</em> siap pakai (<em>off-the-shelf</em>) dari katalog serta memahami kompromi proses manufakturnya.</p>
<details>
<summary><h3>A. Jenis Heat Sink: Ekstrusi, Stamped, Skived, dan Bonded</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan rasio aspek sirip (<em>height-to-gap</em>) dan biaya produksi empat teknologi <em>heat sink</em> utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan rasio aspek sirip (<em>height-to-gap</em>) dan biaya produksi empat teknologi <em>heat sink</em> utama.</p>
<h4>Poin bahasan</h4><p><strong>Ekstrusi aluminium</strong> termurah namun rasio aspek terbatas (<code>≤ 10:1</code>). <strong>Stamped/folded</strong> amat ringan untuk daya rendah. <strong>Skived fin</strong> memungkinkan sirip tipis rapat tanpa sambungan lem. <strong>Bonded fin</strong> menanam sirip tinggi ke pelat dasar untuk daya besar.</p>
<h4>Definisi &amp; notasi</h4><p>Pemilihan bergantung pada kombinasi <code>R_θ,sa</code> target, ruang vertikal, dan volume produksi tahunan (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dari kandidat ekstrusi stok katalog. 2. Beralih ke <em>skived</em> atau <em>bonded</em> bila rasio tinggi/celah menuntut <code>&gt; 10:1</code>. 3. Pertimbangkan <em>die-casting</em> hanya untuk volume massal.</p>
<h4>Contoh &amp; latihan</h4><p>Target celah <code>2 mm</code> dengan tinggi sirip <code>30 mm</code> menghasilkan rasio aspek <code>15:1</code>—melampaui batas ekstrusi normal (<code>10:1</code>), sehingga wajib memakai <em>skived</em> atau <em>bonded fin</em>. Latihan: apakah sirip tinggi <code>20 mm</code> celah <code>4 mm</code> cocok diekstrusi? Jawaban: ya (rasio <code>5:1</code>).</p>
<h4>Batas Cakupan</h4><p>Tinjauan rekayasa seleksi; rincian metalurgi ekstrusi di cabang Manufaktur.</p>
<h4>Keterkaitan</h4><p>Menerapkan teori jarak sirip Bab 3 ke pilihan pasar nyata.</p>
<h4>Kesalahan umum</h4><p>Mendesain profil ekstrusi kustom berasio <code>20:1</code> yang ditolak pabrik karena cetakan patah.</p>
</details>
<details>
<summary><h3>B. Cara Membaca Kurva <code>R_θ,sa</code> vs Kecepatan Udara pada Datasheet</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerjemahkan grafik kinerja katalog <em>heat sink</em> menjadi nilai suhu nyata pada kecepatan aliran tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan grafik kinerja katalog <em>heat sink</em> menjadi nilai suhu nyata pada kecepatan aliran tertentu.</p>
<h4>Poin bahasan</h4><p>Katalog pabrikan menampilkan dua kurva utama terhadap kecepatan udara depan (<code>m/s</code> atau <code>LFM</code>): <strong><code>R_θ,sa</code> (°C/W)</strong> (makin turun saat angin kencang) dan <strong>penurunan tekanan <code>Δp</code> (Pa)</strong> (makin naik kuadratik).</p>
<h4>Definisi &amp; notasi</h4><p>Konversi praktis kecepatan udara: <code>1 m/s ≈ 197 LFM</code> (<em>linear feet per minute</em>) (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi kecepatan aliran udara lokal ke <code>m/s</code>. 2. Baca nilai <code>R_θ,sa</code> pada kurva datasheet. 3. Periksa pula <code>Δp</code> agar kipas mampu mendorong udara melewati sirip.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah <em>heat sink</em> menunjukkan <code>R_θ,sa = 2,2 K/W</code> (konveksi alami), <code>0,85 K/W</code> pada <code>1 m/s</code>, dan <code>0,55 K/W</code> pada <code>2 m/s</code>. Untuk beban <code>q = 40 W</code> (<code>T_a = 40 °C</code>), pada <code>2 m/s</code> suhu dasar <code>T_s = 40 + 40(0,55) = 62 °C</code>. Latihan: hitung <code>T_s</code> pada <code>1 m/s</code>. Jawaban: <code>74 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Nilai katalog biasanya diuji di terowongan angin ideal tanpa hambatan <em>bypass</em>.</p>
<h4>Keterkaitan</h4><p>Langsung berkaitan dengan titik kerja kipas Bab 8.</p>
<h4>Kesalahan umum</h4><p>Membaca nilai <code>R_θ,sa</code> di aliran terbuka tanpa mempertimbangkan udara yang <em>bypass</em> di samping sirip.</p>
</details>
<details>
<summary><h3>C. Radiasi Termal pada Permukaan Heat Sink Anodisasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung porsi panas yang terbuang melalui radiasi inframerah pada aplikasi tanpa kipas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung porsi panas yang terbuang melalui radiasi inframerah pada aplikasi tanpa kipas.</p>
<h4>Poin bahasan</h4><p>Pada <strong>konveksi alami</strong>, radiasi menyumbang <strong><code>15–35%</code></strong> total pembuangan panas! Aluminium mengilap polos memiliki emisivitas sangat rendah (<code>ε ≈ 0,05–0,10</code>), sedangkan <strong>anodisasi</strong> (hitam maupun bening!) menaikkan <code>ε</code> hingga <strong><code>0,80–0,88</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>q_rad = ε σ A_eff (T_s⁴ − T_surr⁴)</code>, dengan <code>σ = 5,67×10⁻⁸ W/m²·K⁴</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek apakah aliran udara bersifat alami (radiasi penting) atau paksa kencang (radiasi <code>&lt; 5%</code>). 2. Gunakan aluminium beranodisasi untuk menaikkan <code>ε</code>. 3. Ingat bahwa <em>view factor</em> antar-sirip mengurangi <code>A_eff</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat efektif <code>A_eff = 0,02 m²</code>, <code>T_s = 80 °C</code> (<code>353 K</code>), <code>T_surr = 25 °C</code> (<code>298 K</code>): polos (<code>ε = 0,08</code>) → <code>q_rad = 0,69 W</code>; anodisasi (<code>ε = 0,85</code>) → <code>q_rad = 7,35 W</code> (<code>&gt; 10×</code> lebih besar!). Latihan: mengapa anodisasi bening hampir setara hitam? Jawaban: keduanya memiliki emisivitas inframerah tinggi (~<code>0,82–0,86</code>).</p>
<h4>Batas Cakupan</h4><p>Efek radiasi hanya menonjol pada suhu operasi tinggi dan konveksi alami.</p>
<h4>Keterkaitan</h4><p>Melengkapi perhitungan konveksi murni Bab 3/B.</p>
<h4>Kesalahan umum</h4><p>Mengecat hitam <em>heat sink</em> di dalam server berkipas kencang padahal porsi radiasinya di bawah <code>3%</code>.</p>
</details>
<details>
<summary><h3>D. Koreksi Kinerja untuk Elevasi dan Kerapatan Udara Rendah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyesuaikan desain <em>heat sink</em> untuk peralatan telekomunikasi atau dirgantara di dataran tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan desain <em>heat sink</em> untuk peralatan telekomunikasi atau dirgantara di dataran tinggi.</p>
<h4>Poin bahasan</h4><p>Di ketinggian <code>h</code>, tekanan dan kerapatan udara <code>ρ</code> menurun. Karena kedua mode konveksi (alami maupun paksa) bergantung pada <code>ρ</code>, nilai <code>R_θ,sa</code> memburuk seiring bertambahnya ketinggian.</p>
<h4>Definisi &amp; notasi</h4><p>Pendekatan koreksi paksa: <code>R_θ,tinggi / R_θ,laut ≈ (ρ_laut / ρ_tinggi)^0,8</code> (untuk udara turbulen) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan ketinggian maksimum instalasi (misal <code>2000 m</code> atau <code>3000 m</code>). 2. Cari rasio densitas udara <code>ρ / ρ_0</code>. 3. Kalikan <code>R_θ,sa</code> dengan faktor penurunan kinerja.</p>
<h4>Contoh &amp; latihan</h4><p>Pada ketinggian <code>2000 m</code>, <code>ρ / ρ_0 ≈ 0,82</code>. Maka faktor koreksi = <code>(1 / 0,82)^0,8 = 1,17</code>. Heat sink <code>0,50 K/W</code> di pantai berubah menjadi <code>0,59 K/W</code> di pegunungan. Latihan: hitung kenaikan <code>ΔT</code> pada <code>q = 100 W</code>. Jawaban: naik <code>+9 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran praktis untuk ketinggian hingga <code>5000 m</code>; sistem luar angkasa tidak punya konveksi sama sekali.</p>
<h4>Keterkaitan</h4><p>Pertimbangan lingkungan lapangan bagi peralatan industri.</p>
<h4>Kesalahan umum</h4><p>Menjual catu daya berpendingin udara untuk menara di ketinggian <code>3000 m</code> memakai rating suhu permukaan laut.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Seleksi Cepat Heat Sink dari Katalog</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun urutan 5 langkah agar tidak salah memilih ukuran dan metode pemasangan <em>heat sink</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan 5 langkah agar tidak salah memilih ukuran dan metode pemasangan <em>heat sink</em>.</p>
<h4>Poin bahasan</h4><p>Lima cek wajib: (1) <code>R_θ,sa ≤ R_θ,sa,max</code> pada <code>T_a,lokal</code> dan aliran udara nyata; (2) kompatibilitas luas tapak <em>die</em>; (3) mekanisme klem/baut &amp; batas tinggi komponen sekitar; (4) arah aliran sirip sejajar kipas; dan (5) toleransi berat/getaran.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahkan cadangan kinerja <code>10–15%</code> untuk debu dan toleransi manufaktur (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung anggaran <code>R_θ,sa,max</code>. 2. Saring 3 kandidat katalog. 3. Periksa celah mekanis dan arah kipas di CAD.</p>
<h4>Contoh &amp; latihan</h4><p>Bila anggaran <code>R_θ,sa,max = 0,85 K/W</code>, pilih kandidat katalog bernilai <code>≤ 0,72 K/W</code> (margin <code>15%</code>). Latihan: cek apakah <em>heat sink</em> <code>0,80 K/W</code> aman bila debu menaikkan <code>R_θ</code> sebesar <code>15%</code>? Jawaban: tidak (<code>0,80 × 1,15 = 0,92 &gt; 0,85</code>).</p>
<h4>Batas Cakupan</h4><p>Panduan seleksi praktis; detail simulasi aliran udara dibahas di Buku 12.</p>
<h4>Keterkaitan</h4><p>Penutup seleksi <em>heat sink</em> menuju <em>spreading resistance</em> Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memilih <em>heat sink</em> hanya karena muat di papan PCB tanpa memeriksa arah hembusan kipas casing.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Resistansi Penyebaran (Spreading Resistance) pada Basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa suhu tepat di bawah chip kecil jauh lebih tinggi daripada suhu rata-rata dasar <em>heat sink</em> lebar.</p>
<details>
<summary><h3>A. Konsep Fisis Spreading Resistance (<code>R_sp</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami bottleneck konduksi 3D ketika panas dari <em>die</em> kecil menyebar ke pelat dasar <em>heat sink</em> yang jauh lebih luas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bottleneck konduksi 3D ketika panas dari <em>die</em> kecil menyebar ke pelat dasar <em>heat sink</em> yang jauh lebih luas.</p>
<h4>Poin bahasan</h4><p>Ketika panas dipaksa keluar dari area sumber <code>A_s</code> menuju tapak lebar <code>A_b</code>, garis aliran panas membengkok menyamping. Hambatan tambahan akibat penyempitan ini disebut <strong><code>R_sp</code></strong> dan tidak tercakup pada rumus 1D <code>t / (k A_b)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_tot,basis = R_1D + R_sp = t/(k A_b) + R_sp</code> (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan rasio <code>ε = √(A_s / A_b)</code>. 2. Bila <code>ε &lt; 0,5</code>, <em>spreading resistance</em> menjadi signifikan dan wajib dihitung. 3. Kurangi <code>R_sp</code> dengan menebalkan dasar atau memakai tembaga.</p>
<h4>Contoh &amp; latihan</h4><p>Chip <code>10 × 10 mm</code> (<code>A_s = 1 cm²</code>) ditaruh di atas basis aluminium <code>100 × 100 mm</code> (<code>A_b = 100 cm²</code>): rasio <code>ε = 0,1</code>, sehingga <code>R_sp</code> dapat mencapai <code>0,25–0,50 K/W</code> meski pelat dasar tebalnya hanya <code>5 mm</code>. Latihan: hitung rasio <code>ε</code> jika chip <code>20 × 20 mm</code> di basis <code>80 × 80 mm</code>. Jawaban: <code>ε = 0,25</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan analitik dasar; peta kontur 3D rinci dihitung dengan konduksi numerik Buku 46.</p>
<h4>Keterkaitan</h4><p>Melengkapi celah model 1D dari Bab 1/B dan 1/E.</p>
<h4>Kesalahan umum</h4><p>Menganggap suhu di seluruh bagian bawah <em>heat sink</em> rata-rata seragam saat menguji LED atau prosesor <em>die</em> kecil.</p>
</details>
<details>
<summary><h3>B. Rumus Taksiran Cepat Lee–Song untuk Pelat Dasar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan korelasi analitik populer untuk menghitung <code>R_sp</code> tanpa simulasi FEA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan korelasi analitik populer untuk menghitung <code>R_sp</code> tanpa simulasi FEA.</p>
<h4>Poin bahasan</h4><p>Lee dkk. menurunkan formula ringkas untuk sumber panas bundar ekuivalen (<code>r_s = √(A_s/π)</code>) di atas pelat silinder (<code>r_b = √(A_b/π)</code>) setebal <code>t</code> dengan konveksi <code>h_eff</code> di bawahnya.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_sp ≈ [Ψ_avg / (k · r_s √π)]</code>, meningkat cepat saat <code>r_s</code> mengecil dan <code>t</code> terlalu tipis (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung jari-jari ekuivalen <code>r_s</code> dan <code>r_b</code>. 2. Hitung rasio <code>ε = r_s / r_b</code> dan bilangan Biot <code>Bi = h_eff r_b / k</code>. 3. Evaluasi faktor tak berdimensi <code>Ψ_avg</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>k = 200 W/m·K</code>, <code>r_s = 0,0056 m</code> (<code>1 cm²</code>), bila <code>Ψ_avg ≈ 0,55</code>: <code>R_sp ≈ 0,55 / (200 × 0,0056 × 1,772) = 0,277 K/W</code>. Bila basis diganti tembaga (<code>k = 390</code>): <code>R_sp</code> turun drastis ke <code>~0,14 K/W</code>. Latihan: hitung kenaikan <code>T_j</code> yang dihemat tembaga pada <code>q = 50 W</code>. Jawaban: <code>~6,8 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Korelasi aproksimasi untuk sumber panas tunggal di tengah pelat.</p>
<h4>Keterkaitan</h4><p>Menjelaskan keuntungan nyata <em>copper slug</em> pada pendingin CPU.</p>
<h4>Kesalahan umum</h4><p>Menambah ketebalan basis aluminium hingga <code>30 mm</code> padahal peningkatan di atas <code>~10–12 mm</code> sudah mengalami hasil menurun.</p>
</details>
<details>
<summary><h3>C. Peran <em>Heat Spreader</em> Tembaga dan Pelat Grafit</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih strategi penyebar panas tipis untuk mengurangi <em>hot spot</em> pada perangkat genggam dan lampu LED.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih strategi penyebar panas tipis untuk mengurangi <em>hot spot</em> pada perangkat genggam dan lampu LED.</p>
<h4>Poin bahasan</h4><p>Pelat tipis <strong>tembaga</strong> (<code>k ≈ 390 W/m·K</code>) atau lembaran <strong>grafit pirolitik</strong> (<code>k_xy ≈ 1000–1700 W/m·K</code>, <code>k_z ≈ 10–20 W/m·K</code>) menyebarkan panas secara lateral untuk memperluas area efektif sebelum masuk ke sirip aluminium.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio anisotropi grafit: <code>k_in-plane / k_through-plane &gt; 50</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang <em>spreader</em> tepat di bawah <em>die</em> atau di atas <em>slug</em> LED. 2. Pastikan TIM di kedua sisi <em>spreader</em> amat tipis. 3. Manfaatkan grafit di smartphone yang tidak punya ruang tebal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada daya <code>q = 40 W</code>, mengganti bagian dasar <code>3 mm</code> aluminium (<code>R_sp = 0,30 K/W</code>) dengan tembaga (<code>R_sp = 0,16 K/W</code>) menurunkan <code>T_j</code> sebesar <code>5,6 °C</code>. Latihan: mengapa grafit buruk bila dipasang vertikal sebagai bantalan tebal? Jawaban: karena <code>k_z</code> arah tebalnya rendah (<code>10–20 W/m·K</code>).</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep anisotropi <em>spreader</em>; detail fabrikasi <em>vapor chamber</em> di Bab 7.</p>
<h4>Keterkaitan</h4><p>Menjembatani <em>spreading</em> konduksi murni menuju solusi dua fasa Bab 6–7.</p>
<h4>Kesalahan umum</h4><p>Melupakan resistansi kontak TIM tambahan ketika menyisipkan pelat tembaga terpisah ke dasar aluminium.</p>
</details>
<details>
<summary><h3>D. Posisi Chip pada Heat Sink (Tengah vs Tepi)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung peningkatan <code>R_sp</code> akibat meletakkan chip panas di sudut atau tepi <em>heat sink</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung peningkatan <code>R_sp</code> akibat meletakkan chip panas di sudut atau tepi <em>heat sink</em>.</p>
<h4>Poin bahasan</h4><p>Chip di tengah dapat menyebarkan panas ke <strong>empat arah (<code>360°</code>)</strong>. Jika diletakkan di tepi (<code>180°</code>) atau sudut (<code>90°</code>), panas terhambat batas adiabatik sehingga <strong><code>R_sp</code> dapat melonjak <code>1,5×</code> hingga <code>2,5×</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Aturan tata letak: tempatkan komponen berdaya tertinggi sedekat mungkin dengan pusat geometris dasar (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Petakan daya semua IC yang berbagi satu <em>heat sink</em>. 2. Taruh sumber panas utama di tengah basis. 3. Hindari menaruh dua komponen panas saling berdempetan.</p>
<h4>Contoh &amp; latihan</h4><p>Chip <code>20 W</code> di tengah memiliki <code>R_sp = 0,25 K/W</code> (<code>ΔT_sp = 5 °C</code>). Saat digeser ke sudut, <code>R_sp</code> naik ke <code>0,55 K/W</code> (<code>ΔT_sp = 11 °C</code> — memanas <code>+6 °C</code> tanpa biaya ekstra!). Latihan: jika tersedia dua posisi (tengah vs tepi), mana yang menurunkan <em>coupling</em> termal antar-dua chip? Jawaban: terpisah simetris mengapit tengah.</p>
<h4>Batas Cakupan</h4><p>Panduan tata letak mekanikal dasar; optimasi posisi eksak memakai solver 3D.</p>
<h4>Keterkaitan</h4><p>Berlaku pada desain <em>heat sink</em> multi-komponen PCB.</p>
<h4>Kesalahan umum</h4><p>Menaruh MOSFET daya utama di pojok <em>heat sink</em> demi merapikan rute kabel.</p>
</details>
<details>
<summary><h3>E. Kapan Harus Beralih ke Heat Pipe atau Vapor Chamber</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menetapkan ambang batas fluks panas dan jarak tempuh di mana konduksi logam padat tidak lagi mencukupi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan ambang batas fluks panas dan jarak tempuh di mana konduksi logam padat tidak lagi mencukupi.</p>
<h4>Poin bahasan</h4><p>Apabila jarak dari chip ke sirip melebihi <code>~60–100 mm</code> atau <code>R_sp</code> menyumbang lebih dari <strong><code>30%</code></strong> dari total <code>R_θ,ja</code>, konduksi padat tembaga pun sudah mulai terlalu berat dan tidak efektif—saatnya memakai <strong>heat pipe</strong> atau <strong>vapor chamber</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Konduktivitas efektif dua fasa <em>heat pipe</em> mencapai <code>k_eff ≈ 5.000–50.000 W/m·K</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kontribusi persen <code>(R_sp + R_1D) / R_θ,ja</code>. 2. Bila <code>&gt; 30%</code> atau panas harus dipindahkan jauh ke sirip samping, evaluasi <em>heat pipe</em>. 3. Cek orientasi kerja terhadap gravitasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada laptop tipis, jarak CPU ke kisi pembuangan samping mencapai <code>120 mm</code>. Batang tembaga <code>120 × 10 × 3 mm</code> memiliki <code>R_1D = 0,12 / (390 × 3×10⁻⁵) = 10,3 K/W</code> (gagal!), sedangkan <em>heat pipe</em> berukuran sama hanya <code>~0,3 K/W</code>. Latihan: hitung perbandingan kinerja keduanya. Jawaban: <code>~34×</code> lebih baik.</p>
<h4>Batas Cakupan</h4><p>Transisi konseptual menuju Bab 6–7.</p>
<h4>Keterkaitan</h4><p>Menutup keterbatasan konduksi padat Bab 1–5.</p>
<h4>Kesalahan umum</h4><p>Memakai batang aluminium panjang untuk memindahkan panas puluhan watt sejauh <code>10 cm</code> di ruang sempit.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Heat Pipe: Prinsip Kerja dan Kapasitas Angkut — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pipa panas dua fasa (<em>evaporator–adiabatic–condenser</em>) sebagai superkonduktor termal pasif bagi elektronik modern.</p>
<details>
<summary><h3>A. Siklus Dua Fasa Tertutup di Dalam Heat Pipe</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana penguapan, aliran uap cepat, kondensasi, dan pemompaan kapiler memindahkan panas dengan <code>ΔT</code> sangat kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana penguapan, aliran uap cepat, kondensasi, dan pemompaan kapiler memindahkan panas dengan <code>ΔT</code> sangat kecil.</p>
<h4>Poin bahasan</h4><p>Heat pipe adalah tabung logam tertutup berisi fluida kerja (lazimnya air pada <code>30–200 °C</code>) dan struktur sumbu (<strong>wick</strong>). Panas menguapkan cairan di <em>evaporator</em>, uap mengalir ke <em>condenser</em> untuk mengembun sambil melepas kalor laten, lalu cairan kembali lewat <strong>gaya kapiler sumbu</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>q = ṁ · h_fg</code>; beda suhu ujung-ke-ujung biasanya hanya <strong><code>ΔT ≈ 2–5 °C</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi zona panas (<em>evaporator</em>) dan zona dingin (<em>condenser</em>). 2. Jaga agar <em>condenser</em> terhubung baik ke sirip udara. 3. Pastikan tidak ada lekukan tajam yang menjepit sumbu.</p>
<h4>Contoh &amp; latihan</h4><p>Air memiliki kalor laten <code>h_fg ≈ 2400 kJ/kg</code> (<code>60 °C</code>). Untuk memindahkan <code>q = 60 W</code>, hanya dibutuhkan sirkulasi uap <code>ṁ = 60 / 2.400.000 = 0,025 g/s</code>! Latihan: hitung <code>ṁ</code> untuk <code>q = 150 W</code>. Jawaban: <code>0,0625 g/s</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar prinsip fisis; desain detail <em>micro-wick</em> pabrikan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjawab masalah jarak tempuh panas pada Bab 5/E.</p>
<h4>Kesalahan umum</h4><p>Memotong atau mengebor <em>heat pipe</em> tanpa menyadari bahwa tekanan vakum internalnya langsung hilang dan mati total.</p>
</details>
<details>
<summary><h3>B. Jenis Struktur Sumbu (Wick): Grooved, Mesh, dan Sintered</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan kemampuan melawan gravitasi dan biaya tiga struktur sumbu komersial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kemampuan melawan gravitasi dan biaya tiga struktur sumbu komersial.</p>
<h4>Poin bahasan</h4><p><strong>Axial grooved</strong> murah dan berdaya tinggi saat horizontal/terbantu gravitasi tetapi lemah melawan gravitasi. <strong>Screen mesh</strong> fleksibel untuk ditekuk. <strong>Sintered copper powder</strong> memiliki pori terkecil sehingga <strong>kuat melawan gravitasi</strong> (orientasi bebas).</p>
<h4>Definisi &amp; notasi</h4><p>Tekanan kapiler maksimum: <code>Δp_cap = 2 σ / r_eff</code> (makin kecil jari-jari pori <code>r_eff</code>, makin kuat melawan gravitasi) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa apakah <em>evaporator</em> berada di atas <em>condenser</em> (melawan gravitasi). 2. Pilih <em>sintered wick</em> bila orientasi produk dapat berbalik. 3. Gunakan <em>grooved</em> bila selalu mendatar atau <em>evaporator</em> di bawah.</p>
<h4>Contoh &amp; latihan</h4><p>Air (<code>σ = 0,066 N/m</code> pada <code>60 °C</code>): pori <em>sintered</em> <code>r_eff = 20 µm</code> memberi <code>Δp_cap = 6600 Pa</code> (mampu mengangkat air hingga <code>~0,67 m</code>!), sedangkan <em>groove</em> <code>r_eff = 200 µm</code> hanya <code>660 Pa</code>. Latihan: berapa tinggi angkat kapiler <code>groove</code>? Jawaban: <code>~6,7 cm</code>.</p>
<h4>Batas Cakupan</h4><p>Tinjauan rekayasa aplikasi; manufaktur <em>sintering</em> di cabang Material.</p>
<h4>Keterkaitan</h4><p>Penting untuk memilih <em>heat pipe</em> pada <em>tower PC</em> vs laptop.</p>
<h4>Kesalahan umum</h4><p>Memasang <em>heat pipe</em> berjenis <em>grooved</em> terbalik vertikal sehingga sumbu mengering (<em>dry-out</em>).</p>
</details>
<details>
<summary><h3>C. Batas Kerja Heat Pipe (Capillary, Boiling, Sonic, Entrainment)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali mekanisme kegagalan kapasitas daya <code>Q_max</code> yang harus dihindari saat operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali mekanisme kegagalan kapasitas daya <code>Q_max</code> yang harus dihindari saat operasi.</p>
<h4>Poin bahasan</h4><p>Pada elektronik (<code>30–120 °C</code>), batas paling sering tercapai adalah <strong>batas kapiler</strong> (<em>dry-out</em>: cairan gagal kembali cukup cepat). Efek lain meliputi <em>boiling limit</em> pada fluks ekstrem dan pembekuan saat suhu penyimpanan <code>&lt; 0 °C</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu operasikan pada <code>Q_kerja ≤ 0,70 × Q_max</code> (margin <code>30%</code> untuk penekukan dan penuaan) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek rating <code>Q_max</code> untuk diameter pipa (<code>6 mm</code> ≈ <code>30–40 W</code>, <code>8 mm</code> ≈ <code>50–70 W</code>). 2. Kurangi kapasitas <code>15–25%</code> bila pipa ditekuk atau dipipihkan (<em>flattened</em>). 3. Hitung jumlah pipa <code>n = ⌈q / (0,7 Q_max)⌉</code>.</p>
<h4>Contoh &amp; latihan</h4><p>CPU <code>q = 120 W</code> memakai <em>heat pipe</em> <code>6 mm</code> (<code>Q_max = 35 W</code> setelah tekukan): batas aman per pipa <code>0,7 × 35 = 24,5 W</code>, sehingga dibutuhkan <strong><code>5 buah heat pipe</code></strong> (bukan 4!). Latihan: berapa pipa <code>8 mm</code> (<code>Q_max = 60 W</code>) untuk <code>q = 120 W</code>? Jawaban: <code>3 buah</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas kapiler aplikasi elektronik; batas sonik ruang angkasa di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Mendasari penentuan jumlah pipa pada <em>tower cooler</em>.</p>
<h4>Kesalahan umum</h4><p>Memipihkan <em>heat pipe</em> secara berlebihan demi menghemat tinggi casing hingga saluran uap tercekik.</p>
</details>
<details>
<summary><h3>D. Pengaruh Penekukan dan Pemipihan terhadap <code>Q_max</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur penalti kapasitas daya ketika <em>heat pipe</em> dibengkokkan <code>90°</code> atau digepengkan di laptop.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur penalti kapasitas daya ketika <em>heat pipe</em> dibengkokkan <code>90°</code> atau digepengkan di laptop.</p>
<h4>Poin bahasan</h4><p>Menjaga radius tekuk minimum (<code>R_tekuk ≥ 3 × D_pipa</code>) penting agar sumbu tidak retak. Memipihkan pipa <code>6 mm</code> menjadi tebal <code>2,5 mm</code> mempersempit ruang uap sehingga <code>Q_max</code> turun <strong><code>25–40%</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_efektif = k_bend · k_flat · Q_lurus</code> (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Minimalkan jumlah tekukan <code>90°</code>. 2. Jaga <code>R_tekuk ≥ 3 D</code>. 3. Konfirmasi ulang nilai <code>Q_max</code> teruji dengan vendor bila pipa digepengkan.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>6 mm</code> lurus (<code>Q_max = 45 W</code>) diberi 2 tekukan (<code>k_bend = 0,85</code>) dan dipipihkan ke <code>3 mm</code> (<code>k_flat = 0,75</code>): <code>Q_efektif = 45 × 0,85 × 0,75 = 28,7 W</code>. Latihan: hitung sisa kapasitas bila dipakai faktor keamanan <code>0,7</code>. Jawaban: <code>20,1 W</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran awal <em>derating</em> mekanis; verifikasi akhir memakai data vendor.</p>
<h4>Keterkaitan</h4><p>Relevan untuk perancang produk portabel berketebalan tipis.</p>
<h4>Kesalahan umum</h4><p>Menghitung jumlah pipa memakai rating pipa bulat lurus padahal desain akhirnya sangat pipih.</p>
</details>
<details>
<summary><h3>E. Resistansi Termal Total Rakitan Heat Pipe</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung <code>ΔT</code> ujung-ke-ujung pada jalur pendingin berbasis <em>heat pipe</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <code>ΔT</code> ujung-ke-ujung pada jalur pendingin berbasis <em>heat pipe</em>.</p>
<h4>Poin bahasan</h4><p>Meski tubuh <em>heat pipe</em> memiliki <code>ΔT</code> kecil (<code>~2–4 °C</code>), panas tetap harus menembus <strong>blok kontak tembaga/TIM</strong> di <em>evaporator</em> dan <strong>sambungan sirip</strong> di <em>condenser</em>. Total resistansi merupakan seri keempat komponen tersebut.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_hp,tot = R_blok_evap + R_uap_sumbu + R_samb_sirip + R_sa,sirip</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan hambatan kontak blok penekan. 2. Tambahkan <code>R_hp</code> internal (<code>~0,05–0,15 K/W</code>). 3. Tambahkan resistansi konveksi sirip di zona <em>condenser</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Daya <code>q = 65 W</code>: <code>R_blok = 0,10</code>, <code>R_hp = 0,08</code>, <code>R_sirip = 0,32 K/W</code> → <code>R_tot = 0,50 K/W</code> (<code>ΔT = 32,5 °C</code>). Latihan: berapa <code>ΔT</code> murni di sepanjang <em>heat pipe</em>? Jawaban: <code>5,2 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Menekankan bahwa <em>heat pipe</em> adalah <strong>pengangkut panas</strong>, bukan pembuang panas ke udara.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembahasan <em>vapor chamber</em> Bab 7.</p>
<h4>Kesalahan umum</h4><p>Memasang <em>heat pipe</em> tanpa blok sirip <em>condenser</em> memadai lalu heran suhu chip tetap tinggi.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Vapor Chamber dan Solusi Pendinginan Tipis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas <em>vapor chamber</em> sebagai bentuk dua dimensi (pelat datar) dari <em>heat pipe</em> untuk mengatasi fluks panas ekstrem di ruang terbatas.</p>
<details>
<summary><h3>A. Konsep Vapor Chamber sebagai Heat Pipe Dua Dimensi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan cara kerja penyebaran panas planar pada <em>vapor chamber</em> dengan <em>heat pipe</em> silinder 1D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan cara kerja penyebaran panas planar pada <em>vapor chamber</em> dengan <em>heat pipe</em> silinder 1D.</p>
<h4>Poin bahasan</h4><p><strong>Vapor chamber</strong> adalah ruang rongga pipih hampa udara yang menguapkan fluida tepat di bawah <em>die</em> kecil lalu menyebarkan uap ke <strong>seluruh permukaan atas (<code>2D</code>)</strong> secara seragam. Ini memangkas <em>spreading resistance</em> secara drastis.</p>
<h4>Definisi &amp; notasi</h4><p>Ketebalan umum <em>vapor chamber</em> laptop/GPU: <code>2–5 mm</code>; versi ultra-tipis smartphone: <code>0,3–0,6 mm</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tempatkan sumber panas langsung di atas zona <em>evaporator</em> tengah. 2. Rekatkan sirip atau sasis logam pada keseluruhan muka atas <em>condenser</em>. 3. Jaga tekanan klem agar pelat tidak meleyot.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat tembaga <code>3 mm</code> (<code>80 × 80 mm</code>) memiliki <code>R_sp ≈ 0,30 K/W</code> untuk chip <code>1 cm²</code>, sementara <em>vapor chamber</em> berukuran sama menekan <code>R_sp</code> menjadi <code>~0,08 K/W</code> (<code>ΔT</code> turun <code>11 °C</code> pada <code>q = 50 W</code>). Latihan: hitung penghematan pada <code>q = 100 W</code>. Jawaban: <code>22 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar rekayasa dua fasa datar; desain pilar penyangga vakum di dalam ruang di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Pengembangan langsung <em>heat pipe</em> Bab 6 ke bidang 2D.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <em>vapor chamber</em> tanpa tekanan rata di tepi sehingga terjadi lengkungan yang merusak ketebalan TIM.</p>
</details>
<details>
<summary><h3>B. Kapan Memilih Heat Pipe vs Vapor Chamber</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun matriks keputusan cepat berdasarkan jarak angkut panas, rasio luas, dan anggaran biaya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun matriks keputusan cepat berdasarkan jarak angkut panas, rasio luas, dan anggaran biaya.</p>
<h4>Poin bahasan</h4><p>Pilih <strong>heat pipe</strong> bila panas harus <em>dipindahkan jauh</em> ke sirip samping/atas (biaya rendah). Pilih <strong>vapor chamber</strong> bila panas harus <em>disebarkan cepat</em> di dasar sempit berfluks tinggi (<code>&gt; 40 W/cm²</code>) dengan ruang tinggi terbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Pada GPU desktop dan server 1U, keduanya sering digabungkan (<em>VC base + heat pipe tower</em>) (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek apakah kendala utama adalah <em>jarak tempuh</em> atau <em>fluks lokal</em>. 2. Evaluasi anggaran biaya tooling. 3. Pilih bentuk 1D, 2D, atau hibrida.</p>
<h4>Contoh &amp; latihan</h4><p>Server 1U (tinggi total <code>&lt; 40 mm</code>) dengan CPU <code>250 W</code> memiliki fluks <code>~60 W/cm²</code> — solusi terbaiknya adalah <em>vapor chamber</em> langsung di atas <em>die</em> yang menyuplai deretan sirip tembaga tipis berkipas kencang. Latihan: mana yang lebih hemat untuk <em>remote radiator</em> berjarak <code>15 cm</code>? Jawaban: <em>heat pipe</em>.</p>
<h4>Batas Cakupan</h4><p>Panduan pemilihan arsitektur pendingin.</p>
<h4>Keterkaitan</h4><p>Menyatukan wawasan Bab 5, 6, dan 7.</p>
<h4>Kesalahan umum</h4><p>Memakai <em>vapor chamber</em> mahal untuk LED besar berfluks rendah (<code>5 W/cm²</code>) yang cukup memakai pelat aluminium.</p>
</details>
<details>
<summary><h3>C. Struktur Pilar Internal dan Ketahanan Tekanan Atmosfer</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami mengapa ruang hampa datar membutuhkan pilar penyangga agar tidak kempis ditekan udara luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mengapa ruang hampa datar membutuhkan pilar penyangga agar tidak kempis ditekan udara luar.</p>
<h4>Poin bahasan</h4><p>Karena tekanan internal pada suhu rendah jauh di bawah <code>1 atm</code>, dinding luar datar mengalami beban tekan atmosfer <strong><code>~101 kPa</code></strong>. Pilar tembaga <em>sintered</em> internal mencegah dinding kolaps sekaligus menjadi jalur balik cairan kapiler.</p>
<h4>Definisi &amp; notasi</h4><p>Beban tekan total atmosfer pada permukaan <code>A = 100 cm²</code>: <code>F ≈ 101.300 × 0,01 = 1013 N</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jangan melubangi atau membengkokkan paksa badan <em>vapor chamber</em>. 2. Pastikan baut klem hanya berada di tepi <em>flange</em> solid. 3. Ikuti batas tekanan klem datasheet.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <em>vapor chamber</em> GPU seluas <code>150 cm²</code>, tekanan udara luar setara gaya merata <code>1520 N</code> (<code>~155 kgf</code>)! Latihan: hitung gaya tekan udara pada <em>vapor chamber</em> <code>60 cm²</code>. Jawaban: <code>~608 N</code>.</p>
<h4>Batas Cakupan</h4><p>Konsep mekanika struktur dasar pendingin vakum.</p>
<h4>Keterkaitan</h4><p>Melengkapi batas desain fisik Bab 6/D.</p>
<h4>Kesalahan umum</h4><p>Mengebor lubang baut baru menembus area aktif <em>vapor chamber</em>.</p>
</details>
<details>
<summary><h3>D. Perilaku Saat Suhu Operasi Rendah dan Pembekuan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengantisipasi risiko kerusakan permanen bila air di dalam <em>vapor chamber</em>/<em>heat pipe</em> membeku saat penyimpanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengantisipasi risiko kerusakan permanen bila air di dalam <em>vapor chamber</em>/<em>heat pipe</em> membeku saat penyimpanan.</p>
<h4>Poin bahasan</h4><p>Air memuai sekitar <code>9%</code> saat membeku menjadi es. Pada pipa standar yang penuh cairan di satu ujung, es berulang kali dapat menggembungkan dinding tembaga. Untuk aplikasi luar ruangan dingin (<code>&lt; −20 °C</code>), gunakan <em>freeze-tolerant</em> atau fluida kerja lain (aseton/amonia).</p>
<h4>Definisi &amp; notasi</h4><p>Fluida kerja air ideal untuk <code>25–200 °C</code>; metanol/aseton untuk <code>−40 hingga +80 °C</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa suhu penyimpanan terendah produk (<code>T_storage,min</code>). 2. Jika <code>&lt; 0 °C</code>, konsultasikan varian <em>freeze-tolerant</em> dengan vendor. 3. Uji siklus beku–cair bila perlu.</p>
<h4>Contoh &amp; latihan</h4><p>Peralatan telekomunikasi luar ruang bersuhu penyimpanan <code>−30 °C</code> tidak boleh memakai <em>heat pipe</em> air biasa tanpa desain bebas retak. Latihan: sebutkan fluida alternatif untuk suhu dingin <code>−30 °C</code>. Jawaban: metanol atau aseton.</p>
<h4>Batas Cakupan</h4><p>Catatan keselamatan lingkungan operasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi keandalan termal Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mengirim modul elektronik berpendingin air <em>heat pipe</em> tanpa spesifikasi suhu beku ke wilayah bersalju.</p>
</details>
<details>
<summary><h3>E. Perbandingan Fluks Panas Aman: Aluminium vs Tembaga vs VC</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum rentang fluks panas praktis untuk membantu penetapan arsitektur awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum rentang fluks panas praktis untuk membantu penetapan arsitektur awal.</p>
<h4>Poin bahasan</h4><p>Sebagai panduan kasar <em>rule-of-thumb</em> konveksi udara: <strong>aluminium ekstrusi</strong> efektif hingga <code>~10–15 W/cm²</code>, <strong>tembaga padat</strong> hingga <code>~25–35 W/cm²</code>, <strong>heat pipe/VC</strong> hingga <code>~80–120 W/cm²</code>; di atas itu umumnya beralih ke <strong>liquid cooling</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai ambang bergantung pada <code>T_j,max</code> dan <code>ΔT_sa</code> yang diizinkan (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>q&#x27;&#x27; = q / A_die</code>. 2. Petakan ke rentang teknologi pendingin. 3. Lakukan verifikasi perhitungan lengkap dengan <code>R_θ,ja</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Modul IGBT <code>300 W</code> pada luas aktif <code>2,5 cm²</code> memiliki <code>q&#x27;&#x27; = 120 W/cm²</code> — sudah berada di batas atas pendinginan udara/VC sehingga <em>cold plate</em> berpendingin cairan patut dipertimbangkan. Latihan: pilih teknologi awal untuk chip <code>15 W</code> seluas <code>2 cm²</code> (<code>7,5 W/cm²</code>). Jawaban: aluminium ekstrusi sudah mencukupi.</p>
<h4>Batas Cakupan</h4><p>Panduan kasar seleksi awal; bukan batas absolut.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan penyebaran panas menuju kipas &amp; aliran udara Bab 8.</p>
<h4>Kesalahan umum</h4><p>Langsung mendesain <em>liquid cooling</em> rumit untuk beban panas rendah di bawah <code>10 W/cm²</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Kipas (Fan) dan Manajemen Aliran Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kurva kinerja kipas (<em>P–Q curve</em>), titik kerja sistem, konfigurasi seri–paralel, serta pencegahan <em>airflow bypass</em>.</p>
<details>
<summary><h3>A. Kurva Kipas (P–Q Curve) dan Impedansi Sistem</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menemukan titik operasi aktual (<code>Q_op, Δp_op</code>) dari perpotongan kurva kipas dan kurva hambatan casing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menemukan titik operasi aktual (<code>Q_op, Δp_op</code>) dari perpotongan kurva kipas dan kurva hambatan casing.</p>
<h4>Poin bahasan</h4><p>Kipas tidak pernah mengalirkan debit maksimum katalog (<code>Q_free-air</code>) saat dipasang di dalam casing. Hambatan sirip dan kisi filter menciptakan <strong>kurva impedansi sistem (<code>Δp = c · Q²</code>)</strong>; titik perpotongannya menentukan debit udara nyata.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δp_sys = c · Q²</code>; pada titik operasi: <code>Δp_kipas(Q_op) = Δp_sys(Q_op)</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Dapatkan kurva P–Q kipas dari datasheet. 2. Estimasi atau ukur kurva rugi tekanan casing/heat sink. 3. Baca titik potong sebagai <code>Q_op</code> nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas <code>Q_max = 60 CFM</code>, <code>Δp_max = 80 Pa</code> bila dihitung linear kasar bertemu kurva sistem <code>Δp = 0,04 Q²</code>: perpotongan terjadi di sekitar <strong><code>Q_op ≈ 32 CFM</code></strong> (hanya <code>~53%</code> debit bebas!). Latihan: jika filter debu menaikkan <code>c</code> dua kali lipat, apa yang terjadi pada <code>Q_op</code>? Jawaban: turun drastis mendekati <code>25 CFM</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aplikasi elektronik bertekanan rendah; desain turbin/blower industri di cabang Turbomachinery.</p>
<h4>Keterkaitan</h4><p>Menghubungkan kecepatan udara Bab 4/B dengan kipas nyata.</p>
<h4>Kesalahan umum</h4><p>Menggunakan angka <code>CFM</code> udara bebas katalog kipas untuk menghitung kenaikan suhu udara casing.</p>
</details>
<details>
<summary><h3>B. Kenaikan Suhu Udara Casing (Neraca Energi Aliran)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung debit udara minimum <code>Q_min</code> yang wajib melewati casing agar suhu buang <code>T_out</code> tidak melampaui batas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung debit udara minimum <code>Q_min</code> yang wajib melewati casing agar suhu buang <code>T_out</code> tidak melampaui batas.</p>
<h4>Poin bahasan</h4><p>Seluruh panas yang dilepas komponen di dalam boks (<code>P_total</code>) akhirnya dibawa keluar oleh aliran massa udara (<code>ṁ = ρ Q</code>). Bila <code>Q</code> terlalu kecil, suhu udara di sekitar <em>heat sink</em> hilir melonjak naik.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔT_air = P_total / (ρ c_p Q)</code>; rumus praktis SI: <strong><code>Q (m³/s) ≈ P (W) / (1100 × ΔT_air)</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan daya panas semua modul dalam casing. 2. Tetapkan batas kenaikan suhu udara <code>ΔT_air</code> (<code>10–15 °C</code>). 3. Hitung debit minimum <code>Q_min</code> (dalam <code>m³/s</code> atau <code>CFM</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Casing elektronik <code>P = 220 W</code>, target <code>ΔT_air ≤ 10 °C</code>: <code>Q_min = 220 / (1100 × 10) = 0,020 m³/s</code> (<code>≈ 42,4 CFM</code>). Latihan: hitung <code>ΔT_air</code> bila kipas aktual hanya mengalirkan <code>0,010 m³/s</code>. Jawaban: <code>20 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan udara permukaan laut (<code>ρ c_p ≈ 1100–1200 J/m³·K</code>); koreksi elevasi menurunkan <code>ρ</code>.</p>
<h4>Keterkaitan</h4><p>Melengkapi nilai <code>T_a,lokal</code> untuk anggaran termal Bab 1/C.</p>
<h4>Kesalahan umum</h4><p>Mengira kipas bertenaga kecil cukup selama <em>heat sink</em> berukuran besar meski panas terjebak di dalam boks tertutup.</p>
</details>
<details>
<summary><h3>C. Kipas Seri versus Paralel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan kapan memasang dua kipas berurutan (seri) atau berdampingan (paralel) untuk menaikkan aliran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan memasang dua kipas berurutan (seri) atau berdampingan (paralel) untuk menaikkan aliran.</p>
<h4>Poin bahasan</h4><p>Dua kipas <strong>paralel</strong> menggandakan debit udara maksimum (<code>2 Q_max</code>)—efektif untuk sistem berimpedansi <strong>rendah</strong> (casing longgar). Dua kipas <strong>seri</strong> menggandakan tekanan statis (<code>2 Δp_max</code>)—efektif untuk sistem berimpedansi <strong>tinggi</strong> (sirip rapat, filter tebal).</p>
<h4>Definisi &amp; notasi</h4><p>Pada hambatan sedang, kenaikan debit nyata umumnya hanya <code>20–45%</code>, bukan <code>100%</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa lokasi titik kerja di kurva P–Q tunggal. 2. Bila terjebak di sisi kiri kurva (tekanan tinggi), pakai seri (<em>push–pull</em>). 3. Bila di sisi kanan, pakai paralel.</p>
<h4>Contoh &amp; latihan</h4><p>Server tipis 1U dengan sirip amat rapat dan <code>Δp</code> tinggi lebih diuntungkan oleh dua kipas seri (<code>2 Δp_max</code>) daripada dua kipas paralel yang gagal menembus hambatan filter. Latihan: konfigurasi mana cocok untuk casing PC berventilasi lebar? Jawaban: paralel.</p>
<h4>Batas Cakupan</h4><p>Efek interaksi turbulensi antar-kipas menurunkan penguatan ideal <code>2×</code>.</p>
<h4>Keterkaitan</h4><p>Dasar arsitektur redundansi kipas server dan inverter.</p>
<h4>Kesalahan umum</h4><p>Memasang dua kipas identik seri di kotak terbuka dan berharap debit udara menjadi dua kali lipat.</p>
</details>
<details>
<summary><h3>D. Hukum Afinitas Kipas untuk Kendali PWM dan Kebisingan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung perubahan debit, tekanan, daya listrik, dan kebisingan ketika putaran kipas (<code>rpm</code>) diturunkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan debit, tekanan, daya listrik, dan kebisingan ketika putaran kipas (<code>rpm</code>) diturunkan.</p>
<h4>Poin bahasan</h4><p>Dengan hukum afinitas, menurunkan putaran kipas <code>20%</code> (misal via PWM) hanya memangkas debit <code>20%</code>, tetapi menurunkan <strong>daya kipas sebesar <code>49%</code></strong> dan <strong>kebisingan sekitar <code>5 dBA</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>Q ∝ N</code>, <code>Δp ∝ N²</code>, <code>P_fan ∝ N³</code>, <code>ΔL_p ≈ 50 log₁₀(N_2 / N_1)</code> dBA (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio putaran <code>r = N_2 / N_1</code>. 2. Kalikan <code>Q</code> dengan <code>r</code>, <code>Δp</code> dengan <code>r²</code>, dan <code>P</code> dengan <code>r³</code>. 3. Evaluasi penurunan kebisingan <code>ΔL_p</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas <code>3000 rpm</code>, <code>Q = 40 CFM</code>, <code>P = 6 W</code>, kebisingan <code>42 dBA</code> diturunkan ke <code>1500 rpm</code> (<code>r = 0,5</code>): <code>Q = 20 CFM</code>, <code>P = 6(0,125) = 0,75 W</code>, kebisingan turun <code>50 log₁₀(0,5) = −15 dBA</code> menjadi <strong><code>27 dBA</code></strong>. Latihan: hitung <code>Δp</code> baru bila semula <code>60 Pa</code>. Jawaban: <code>15 Pa</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada kurva impedansi sistem yang tidak berubah.</p>
<h4>Keterkaitan</h4><p>Menjelaskan efisiensi kurva kipas PWM modern.</p>
<h4>Kesalahan umum</h4><p>Mengira menurunkan tegangan kipas setengah hanya menghemat daya setengahnya.</p>
</details>
<details>
<summary><h3>E. Pencegahan <em>Airflow Bypass</em> dan Pengarah Udara (<em>Baffle</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjaga agar udara segar benar-benar melewati celah sirip <em>heat sink</em>, bukan meluncur di ruang kosong sebelahnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga agar udara segar benar-benar melewati celah sirip <em>heat sink</em>, bukan meluncur di ruang kosong sebelahnya.</p>
<h4>Poin bahasan</h4><p>Udara selalu memilih jalur <strong>berhambatan paling kecil</strong>. Jika ada celah lebar <code>10 mm</code> di atas atau samping <em>heat sink</em>, sebagian besar udara melesat melewatinya (<strong>bypass</strong>) sehingga efisiensi pendinginan anjlok tajam.</p>
<h4>Definisi &amp; notasi</h4><p>Selubung pengarah (<em>air duct / baffle</em>) sederhana dapat memangkas <code>R_θ,sa</code> hingga <strong><code>30–50%</code></strong> tanpa mengganti kipas (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa jarak bebas antara ujung sirip dan dinding penutup casing. 2. Pasang <em>baffle</em> busa/plastik untuk menutup celah samping. 3. Pastikan ventilasi buang sejajar arah sirip.</p>
<h4>Contoh &amp; latihan</h4><p>Casing dengan <em>bypass</em> parah memaksa <code>70%</code> udara lolos lewat samping sehingga <em>heat sink</em> hanya menerima <code>0,3 Q</code>. Setelah dipasang <em>baffle</em>, kecepatan udara antar-sirip naik <code>3×</code> dan <code>R_θ,sa</code> turun hampir separuhnya! Latihan: hitung dampak kecepatan udara <code>3×</code> pada <code>h ∝ v^0,6</code>. Jawaban: <code>h</code> naik <code>~1,93×</code>.</p>
<h4>Batas Cakupan</h4><p>Praktik desain casing mekanikal; validasi detail via CFD Buku 12.</p>
<h4>Keterkaitan</h4><p>Menutup optimasi aliran udara menuju pengantar pendinginan cair Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menambah ukuran kipas besar tanpa menutup celah <em>bypass</em> lebar di sisi <em>heat sink</em>.</p>
</details>
<details>
<summary><h3>F. Pengaruh Filter Debu terhadap Titik Kerja Kipas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung penurunan debit udara casing saat filter debu mulai terisi partikel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penurunan debit udara casing saat filter debu mulai terisi partikel.</p>
<h4>Poin bahasan</h4><p>Filter debu halus menambah rugi tekanan besar bahkan saat <strong>masih bersih</strong>, dan rugi tersebut dapat meningkat <code>2–3×</code> saat kotor. Hal ini menggeser titik kerja <code>(Q, Δp)</code> ke kiri pada kurva P–Q kipas.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δp_total = Δp_heatsink + Δp_filter</code> (dijumlahkan seri pada tiap nilai <code>Q</code>) (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tambahkan kurva <code>Δp_filter</code> (kondisi kotor) ke kurva impedansi sistem. 2. Baca ulang <code>Q_op</code> baru. 3. Pastikan <code>T_j</code> tetap aman pada kondisi filter kotor.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas casing yang mengalirkan <code>40 CFM</code> tanpa filter turun menjadi <code>28 CFM</code> dengan filter bersih (<code>−30%</code>), dan anjlok ke <code>20 CFM</code> saat filter berdebu (<code>−50%</code>!). Latihan: hitung kenaikan <code>ΔT_air</code> saat <code>Q</code> turun separuh dari <code>40</code> ke <code>20 CFM</code>. Jawaban: <code>ΔT_air</code> menjadi <strong><code>2×</code> lipat</strong>.</p>
<h4>Batas Cakupan</h4><p>Wajib diperiksa pada peralatan pabrik, server, dan telekomunikasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi kurva impedansi Bab 8/A.</p>
<h4>Kesalahan umum</h4><p>Merancang sistem berfilter rapat hanya memakai debit pengujian tanpa filter terpasang.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Pendinginan Alami Casing Tertutup (Sealed Enclosure)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani perangkat luar ruang (IP65/IP67) yang tidak boleh memiliki kipas terbuka sehingga mengandalkan konduksi ke dinding casing.</p>
<details>
<summary><h3>A. Neraca Panas Casing Tertutup Tanpa Ventilasi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung suhu udara internal rata-rata di dalam boks IP65 yang membuang panas lewat dinding luar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung suhu udara internal rata-rata di dalam boks IP65 yang membuang panas lewat dinding luar.</p>
<h4>Poin bahasan</h4><p>Pada boks tertutup tanpa lubang udara, panas berpindah bertahap: komponen → udara dalam → dinding dalam → dinding luar → lingkungan lewat <strong>konveksi alami luar + radiasi</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔT_env = P_total / [(h_o + h_rad) · A_luar]</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas permukaan luar aktif casing <code>A_luar</code> (abaikan sisi bawah yang menempel lantai). 2. Gunakan <code>h_tot = h_o + h_rad ≈ 8–12 W/m²·K</code> (udara luar tenang). 3. Selesaikan kenaikan suhu dinding <code>ΔT_wall</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Boks logam luar <code>A_luar = 0,5 m²</code> mendisipasikan <code>P = 50 W</code> dengan <code>h_tot = 10 W/m²·K</code>: <code>ΔT_wall = 50 / (10 × 0,5) = 10 °C</code>. Jika <code>T_amb = 40 °C</code>, dinding bersuhu <code>50 °C</code> dan udara dalam sekitar <code>58–65 °C</code>. Latihan: hitung <code>ΔT_wall</code> jika boks plastik terisolasi (<code>h_eff = 6 W/m²·K</code>). Jawaban: <code>16,7 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan suhu rata-rata homogen; tidak memperhitungkan stratifikasi vertikal di dalam boks.</p>
<h4>Keterkaitan</h4><p>Melengkapi anggaran termal Bab 1/C untuk perangkat luar ruang.</p>
<h4>Kesalahan umum</h4><p>Mengira daya <code>50 W</code> di dalam boks plastik kecil dapat dingin tanpa jalur konduksi ke luar.</p>
</details>
<details>
<summary><h3>B. Kipasa Pengaduk Internal (<em>Internal Stirring Fan</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan bagaimana kipas kecil di dalam boks tertutup memangkas <em>hot spot</em> dengan meratakan suhu udara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana kipas kecil di dalam boks tertutup memangkas <em>hot spot</em> dengan meratakan suhu udara.</p>
<h4>Poin bahasan</h4><p>Meski tidak membawa udara luar masuk, kipas pengaduk internal menaikkan koefisien konveksi <strong>dinding dalam</strong> (<code>h_in</code>) serta permukaan komponen panas, menghilangkan kantong udara panas di atap boks.</p>
<h4>Definisi &amp; notasi</h4><p>Kipas internal menurunkan <code>ΔT</code> udara-ke-dinding dalam hingga <strong><code>40–60%</code></strong> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung selisih suhu udara-ke-dinding <code>ΔT_in</code>. 2. Tambahkan daya listrik kipas itu sendiri ke <code>P_total</code>. 3. Arahkan aliran ke komponen terpanas dan dinding aluminium.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>P_komponen = 80 W</code> dan kipas pengaduk <code>4 W</code>, total panas menjadi <code>84 W</code>, namun <code>ΔT</code> lokal chip turun dari <code>30 °C</code> menjadi <code>16 °C</code> (untung bersih <code>14 °C</code>!). Latihan: apakah kipas pengaduk menurunkan suhu <em>dinding luar</em>? Jawaban: tidak, justru sedikit naik akibat tambahan <code>4 W</code>.</p>
<h4>Batas Cakupan</h4><p>Berguna bila dinding casing konduktif; kurang efektif pada boks plastik tebal.</p>
<h4>Keterkaitan</h4><p>Variasi manajemen aliran udara Bab 8.</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan daya listrik kipas pengaduk ke dalam neraca panas boks tertutup.</p>
</details>
<details>
<summary><h3>C. Penggunaan Dinding Casing Aluminium sebagai Heat Sink</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyatukan <em>heat sink</em> dengan struktur sasis luar (<em>die-cast enclosure</em>) untuk memaksimalkan efisiensi IP67.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan <em>heat sink</em> dengan struktur sasis luar (<em>die-cast enclosure</em>) untuk memaksimalkan efisiensi IP67.</p>
<h4>Poin bahasan</h4><p>Menempelkan komponen panas langsung ke dinding aluminium dalam (via <em>thermal pad</em> atau blok penghubung) memotong jalur udara dalam yang beresistansi tinggi, sehingga panas langsung tersebar ke udara luar.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_θ,tot = R_jc + R_TIM + R_dinding + R_luar</code> (memotong dua hambatan konveksi internal!) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rancang <em>boss</em> atau tonjolan aluminium pada dinding dalam agar jarak ke MOSFET/LED pendek. 2. Gunakan <em>thermal pad</em> untuk toleransi celah cetak. 3. Tambahkan sirip di dinding luar.</p>
<h4>Contoh &amp; latihan</h4><p>Jalur udara dalam memberi <code>R_in = 1,2 K/W</code>. Menempelkan langsung ke dinding luar memakai <em>thermal pad</em> <code>0,2 K/W</code> memangkas suhu chip sebesar <strong><code>20 °C</code></strong> pada <code>q = 20 W</code>! Latihan: berapa penghematan pada <code>q = 35 W</code>? Jawaban: <code>35 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Desain mekanis sangat umum pada driver LED jalanan dan inverter motor luar ruang.</p>
<h4>Keterkaitan</h4><p>Sinergi Bab 2 (TIM) dan Bab 4 (sirip).</p>
<h4>Kesalahan umum</h4><p>Membiarkan celah udara <code>3 mm</code> antara PCB panas dan boks aluminium IP67 yang sudah mahal.</p>
</details>
<details>
<summary><h3>D. Beban Panas Radiasi Matahari pada Casing Luar Ruang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memasukkan tambahan panas serapan surya (<code>q_solar</code>) ke dalam anggaran termal peralatan luar ruangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasukkan tambahan panas serapan surya (<code>q_solar</code>) ke dalam anggaran termal peralatan luar ruangan.</p>
<h4>Poin bahasan</h4><p>Di bawah terik matahari siang (<code>G_solar ≈ 800–1000 W/m²</code>), boks berwarna hitam menyerap panas surya ratusan watt per meter persegi—jauh lebih besar daripada panas elektronik di dalamnya!</p>
<h4>Definisi &amp; notasi</h4><p><code>q_solar = α_s · G_solar · A_proyeksi</code>; cat putih (<code>α_s ≈ 0,25</code>) vs hitam (<code>α_s ≈ 0,90</code>) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas penampang atas dan samping yang terpapar matahari (<code>A_proj</code>). 2. Gunakan warna terang atau pelindung (<em>solar shield</em>). 3. Jumlahkan <code>q_solar</code> ke <code>P_total</code> saat desain.</p>
<h4>Contoh &amp; latihan</h4><p>Boks luar ruang <code>A_proj = 0,25 m²</code>, <code>G = 900 W/m²</code>: boks hitam (<code>α_s = 0,90</code>) menyerap <strong><code>202,5 W</code></strong>! Boks putih (<code>α_s = 0,25</code>) hanya <strong><code>56,3 W</code></strong> (hemat <code>146 W</code>!). Latihan: hitung selisih suhu kasar pada <code>h_tot A_luar = 10 W/K</code>. Jawaban: <code>14,6 °C</code> lebih dingin.</p>
<h4>Batas Cakupan</h4><p>Tergantung garis lintang dan waktu paparan; pertimbangkan <em>solar shield</em> berventilasi.</p>
<h4>Keterkaitan</h4><p>Koreksi penting untuk desain luar ruang Bab 9/A.</p>
<h4>Kesalahan umum</h4><p>Mengecat hitam boks panel surya/telekomunikasi yang terjemur matahari demi estetika.</p>
</details>
<details>
<summary><h3>E. Strategi Pemasangan <em>Solar Shield</em> (Pelindung Panas Ganda)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan pelat atap tipis berjarak untuk memblokir radiasi matahari langsung sebelum menyentuh casing utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan pelat atap tipis berjarak untuk memblokir radiasi matahari langsung sebelum menyentuh casing utama.</p>
<h4>Poin bahasan</h4><p>Dengan memasang lembaran logam terang berjarak <code>20–40 mm</code> di atas atap casing, panas surya diserap pelat luar lalu terbawa angin melalui celah udara cerobong sehingga dinding casing utama tetap teduh.</p>
<h4>Definisi &amp; notasi</h4><p>Efektivitas pelindung surya mengurangi beban panas masuk hingga <strong><code>60–80%</code></strong> (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang pelat berjarak terbuka di semua sisi agar udara hangat bebas mengalir. 2. Pastikan permukaan bawah pelat beremisivitas rendah. 3. Hindari baut konduktif pendek yang memindahkan panas langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Dari beban surya <code>200 W</code> pada boks gelap, <em>solar shield</em> putih memotong panas yang mencapai casing utama menjadi di bawah <code>50 W</code>—seringkali menyelamatkan peralatan dari <em>thermal shutdown</em>. Latihan: mengapa jarak celah harus minimal <code>20 mm</code>? Jawaban: agar aliran udara alami dapat membuang panas pelat luar.</p>
<h4>Batas Cakupan</h4><p>Solusi pasif sederhana tanpa listrik.</p>
<h4>Keterkaitan</h4><p>Menutup pembahasan casing tertutup menuju manajemen transien &amp; pengukuran Bab 10–12.</p>
<h4>Kesalahan umum</h4><p>Menempelkan pelindung surya rapat ke dinding atap tanpa menyisakan celah udara konveksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: PCB sebagai Heat Sink dan Jalur Termal Via</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara memanfaatkan lapisan tembaga PCB (<code>1 oz</code>, <code>2 oz</code>) dan <em>thermal vias</em> untuk mendinginkan komponen SMD seperti QFN, DPAK, dan LED.</p>
<details>
<summary><h3>A. Konduktivitas Lateral Lapisan Tembaga PCB</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kontribusi lapisan tembaga tipis dalam menyebarkan panas di atas substrat FR-4 yang bersifat isolator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kontribusi lapisan tembaga tipis dalam menyebarkan panas di atas substrat FR-4 yang bersifat isolator.</p>
<h4>Poin bahasan</h4><p>Substrat FR-4 memiliki konduktivitas amat rendah (<code>k_FR4 ≈ 0,3 W/m·K</code>), tetapi lapisan tembaga <code>1 oz</code> (tebal <code>35 µm</code>, <code>k ≈ 390 W/m·K</code>) bertindak sebagai penyebar panas lateral yang efektif bila dituang cukup luas (<em>copper pour</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Tebal standar: <code>1 oz = 35 µm</code>, <code>2 oz = 70 µm</code>; resistansi persegi <code>R_□ = 1 / (k · t)</code> (<code>1 oz ≈ 73 K/W</code> per persegi) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Perluas area tuangan tembaga terhubung <em>thermal pad</em> komponen. 2. Gunakan <code>2 oz</code> untuk papan daya tinggi. 3. Hindari memutus tuangan tembaga dengan jalur sinyal panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Menaikkan tembaga dari <code>1 oz</code> (<code>35 µm</code>) ke <code>2 oz</code> (<code>70 µm</code>) memotong resistansi lateral setengahnya (<code>73 → 36,6 K/W</code> per persegi) sehingga <em>R_θ,ja</em> IC QFN dapat turun <code>5–10 K/W</code>. Latihan: hitung ketebalan tembaga <code>4 oz</code>. Jawaban: <code>140 µm</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada peran termal tembaga PCB; tata letak sinyal PCB dibahas di bidang Kelistrikan.</p>
<h4>Keterkaitan</h4><p>Melengkapi jalur pendinginan alternatif selain <em>heat sink</em> atas Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mengandalkan area FR-4 telanjang di bawah LED SMD berdaya tinggi.</p>
</details>
<details>
<summary><h3>B. Desain Array <em>Thermal Vias</em> Menembus PCB</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung resistansi termal paralel sekelompok <em>plated through-hole</em> kecil di bawah <em>exposed pad</em> IC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung resistansi termal paralel sekelompok <em>plated through-hole</em> kecil di bawah <em>exposed pad</em> IC.</p>
<h4>Poin bahasan</h4><p>Satu <em>thermal via</em> berongga (<code>d = 0,3 mm</code>, lapis tembaga <code>25 µm</code>, tebal PCB <code>1,6 mm</code>) memiliki resistansi tinggi (<code>~160 K/W</code>). Namun <strong>array <code>4 × 4 = 16</code> via paralel</strong> langsung memangkas hambatan menembus PCB menjadi hanya <strong><code>~10 K/W</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>R_via = L / (k_Cu · A_Cu)</code>; untuk <code>N</code> via paralel: <code>R_array = R_via / N</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas cincin tembaga satu via <code>A_Cu = π(d_out² − d_in²)/4</code>. 2. Hitung <code>R_via</code> untuk tebal PCB <code>L</code>. 3. Bagi dengan jumlah via <code>N</code> yang muat di <em>thermal pad</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Via <code>d_out = 0,3 mm</code>, tebal dinding <code>25 µm</code> (<code>A_Cu ≈ 2,16×10⁻⁸ m²</code>), <code>L = 1,6 mm</code>: <code>R_via = 0,0016 / (390 × 2,16×10⁻⁸) = 190 K/W</code>. Array <code>25 via</code> paralel menghasilkan <code>R_array = 190 / 25 = 7,6 K/W</code>. Latihan: hitung <code>R_array</code> untuk <code>16 via</code>. Jawaban: <code>11,9 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Belum termasuk pengurangan kecil bila via diisi solder atau <em>conductive epoxy</em>.</p>
<h4>Keterkaitan</h4><p>Dasar desain <em>pad</em> termal QFN, DPAK, dan LED.</p>
<h4>Kesalahan umum</h4><p>Hanya menaruh 2–3 <em>thermal via</em> di bawah MOSFET daya tinggi yang membutuhkan &gt; 12 via.</p>
</details>
<details>
<summary><h3>C. Efek <em>Solder Mask</em> dan <em>Thermal Relief</em> pada Pad</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari hambatan termal tidak sengaja akibat pola <em>thermal relief</em> di kaki atau <em>pad</em> pendingin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari hambatan termal tidak sengaja akibat pola <em>thermal relief</em> di kaki atau <em>pad</em> pendingin.</p>
<h4>Poin bahasan</h4><p>Pola <strong>thermal relief</strong> (jari-jari tipis) memudahkan penyolderan manual tetapi <strong>melipatgandakan resistansi termal</strong> keluar dari <em>pad</em> IC. Untuk <em>ground/thermal pad</em> daya tinggi, sambungkan secara penuh (<em>solid flood</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Koneksi penuh dapat memangkas <code>R_θ,spread</code> lokal sekitar <code>20–40%</code> dibanding pola <em>spoke</em> tipis (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan koneksi penuh (<em>direct connect</em>) pada <em>thermal pad</em> komponen daya. 2. Pastikan perakitan <em>reflow</em> mampu menangani beban panas pad tersebut. 3. Gunakan <em>soldermask</em> terbuka bila perlu kontak pasta/timah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada MOSFET <code>5 W</code> dengan <code>R_θ,sp = 6 K/W</code>, menghapus <em>thermal relief</em> tipis menurunkan <code>R_θ</code> ke <code>~4 K/W</code> sehingga suhu <em>junction</em> turun <code>10 °C</code>. Latihan: berapa penurunan suhu bila daya <code>8 W</code>? Jawaban: <code>16 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada proses perakitan <em>reflow</em>; untuk solder tangan sesuaikan kemampuan solder.</p>
<h4>Keterkaitan</h4><p>Detail praktis layout yang menguatkan Bab 10/A–B.</p>
<h4>Kesalahan umum</h4><p>Membiarkan aturan CAD otomatis memasang <em>thermal relief</em> tipis pada semua <em>via</em> pendingin.</p>
</details>
<details>
<summary><h3>D. Pendinginan Dua Sisi PCB (Metal-Core / IMS)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali papan <strong>MCPCB/IMS</strong> (<em>insulated metal substrate</em>) yang mengganti FR-4 dengan pelat aluminium penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali papan <strong>MCPCB/IMS</strong> (<em>insulated metal substrate</em>) yang mengganti FR-4 dengan pelat aluminium penuh.</p>
<h4>Poin bahasan</h4><p>Pada lampu LED daya tinggi dan <em>driver</em> motor, papan <strong>MCPCB</strong> memakai dielektrik tipis (<code>50–150 µm</code>, <code>k = 1–3 W/m·K</code>) di atas pelat dasar aluminium <code>1,5 mm</code>. Hambatan vertikalnya amat kecil dibandingkan FR-4.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_diel = t_diel / (k_diel · A_pad)</code> (jauh di bawah FR-4 <code>1,6 mm</code>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah PCB FR-4 + <em>thermal vias</em> sudah tidak sanggup memenuhi <code>R_θ</code>. 2. Pilih MCPCB dengan <code>k_diel</code> sesuai anggaran fluks. 3. Pasang pelat aluminium MCPCB langsung ke <em>heat sink</em> memakai TIM.</p>
<h4>Contoh &amp; latihan</h4><p>Dielektrik MCPCB <code>t = 100 µm</code>, <code>k = 2 W/m·K</code> pada area <code>A = 1 cm²</code> (<code>10⁻⁴ m²</code>): <code>R_diel = 0,0001 / (2 × 10⁻⁴) = 0,50 K/W</code>—bandungkan dengan FR-4 <code>1,6 mm</code> tanpa via (<code>53 K/W</code>, <strong>100× lebih buruk</strong>!). Latihan: hitung <code>R_diel</code> bila <code>k = 4 W/m·K</code>. Jawaban: <code>0,25 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar struktur MCPCB; tidak membahas desain sirkuit multi-layer rumit.</p>
<h4>Keterkaitan</h4><p>Menghubungkan PCB LED Bab 1/A dengan antarmuka TIM Bab 2.</p>
<h4>Kesalahan umum</h4><p>Memasang lampu LED <code>20 W</code> pada FR-4 satu lapis lalu heran LED cepat redup dan rusak.</p>
</details>
<details>
<summary><h3>E. Menaksir Resistansi <code>R_θ,ja</code> Efektif dari Luas Tembaga</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan kurva referensi JEDEC untuk menaksir penurunan <code>R_θ,ja</code> seiring pelebaran luas <em>copper pad</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kurva referensi JEDEC untuk menaksir penurunan <code>R_θ,ja</code> seiring pelebaran luas <em>copper pad</em>.</p>
<h4>Poin bahasan</h4><p>Banyak datasheet IC QFN/SOT-223 hanya menampilkan <code>R_θ,ja</code> untuk satu ukuran pad kecil. Melebarkan area tembaga dari <code>1 cm²</code> ke <code>6 cm²</code> dapat memangkas <code>R_θ,ja</code> secara signifikan, namun saturasi mulai terasa di atas <code>~10–15 cm²</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai <code>R_θ,ja</code> datasheet diuji pada papan standar JEDEC 2s2p (4 lapis) atau 1s0p (JEDEC, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca kondisi papan uji datasheet (<code>1s0p</code> vs <code>2s2p</code>). 2. Bandingkan luas tembaga papan nyata Anda. 3. Terapkan koreksi konservatif atau uji prototipe.</p>
<h4>Contoh &amp; latihan</h4><p>IC SOT-223 memiliki <code>R_θ,ja ≈ 120 K/W</code> pada pad minimum, turun ke <code>~60 K/W</code> pada area <code>6 cm²</code>, dan mendekati batas bawah <code>~45 K/W</code> pada <code>15 cm²</code>. Latihan: hitung kenaikan <code>T_j</code> untuk <code>P = 1,5 W</code> pada pad <code>6 cm²</code>. Jawaban: <code>+90 °C</code> di atas <code>T_a</code>.</p>
<h4>Batas Cakupan</h4><p>Untuk beban di atas <code>2–3 W</code> per IC, pertimbangkan <em>heat sink</em> tambahan.</p>
<h4>Keterkaitan</h4><p>Menautkan standar JEDEC Bab 1/D ke desain papan PCB.</p>
<h4>Kesalahan umum</h4><p>Menggunakan angka <code>R_θ,ja</code> papan 4-lapis <code>2s2p</code> datasheet untuk memprediksi papan 1-lapis murah.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Pengantar Pendinginan Cair (Liquid Cooling &amp; Cold Plate)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kapan pendinginan udara gagal dan bagaimana menghitung debit cairan serta ukuran dasar <em>cold plate</em>.</p>
<details>
<summary><h3>A. Keunggulan Kalor Jenis Air Dibanding Udara</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan secara kuantitatif mengapa air mampu menyerap panas ribuan kali lebih baik per satuan volume dibanding udara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan secara kuantitatif mengapa air mampu menyerap panas ribuan kali lebih baik per satuan volume dibanding udara.</p>
<h4>Poin bahasan</h4><p>Nilai <strong><code>ρ · c_p</code></strong> air (<code>~4,18 MJ/m³·K</code>) sekitar <strong><code>3500×</code> lebih besar</strong> daripada udara (<code>~1,2 kJ/m³·K</code>). Oleh karena itu, selang air kecil sudah cukup membawa kilowatt panas dengan kenaikan suhu amat rendah.</p>
<h4>Definisi &amp; notasi</h4><p><code>q = ṁ c_p ΔT = ρ c_p Q ΔT</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan beban panas <code>q</code> dan kenaikan suhu cairan <code>ΔT_liq</code> (<code>3–8 °C</code>). 2. Hitung debit <code>Q = q / (ρ c_p ΔT)</code>. 3. Konversi ke liter per menit (<code>LPM = Q × 60.000</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Beban server <code>q = 500 W</code> dengan kenaikan suhu air <code>ΔT = 5 °C</code>: hanya butuh <code>Q = 500 / (4.180.000 × 5) = 2,39×10⁻⁵ m³/s</code> (<strong><code>1,43 LPM</code></strong>!). Latihan: berapa debit udara untuk <code>ΔT = 5 °C</code> sama? Jawaban: <code>~0,083 m³/s</code> (<code>176 CFM</code>).</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep dasar; perancangan jaringan <em>chiller</em> penuh di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menjawab batas atas fluks udara pada Bab 7/E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan debit air raksasa padahal <code>1–2 LPM</code> sudah cukup untuk beban ratusan watt.</p>
</details>
<details>
<summary><h3>B. Struktur Dasar <em>Cold Plate</em> dan Saluran Pendingin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami arsitektur pelat dingin berbasis pipa tembaga tertanam vs kanal <em>micro-channel</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami arsitektur pelat dingin berbasis pipa tembaga tertanam vs kanal <em>micro-channel</em>.</p>
<h4>Poin bahasan</h4><p><strong>Tubed cold plate</strong> (pipa tembaga di alur aluminium) murah dan cocok untuk modul daya besar. <strong>Micro-channel cold plate</strong> memiliki sirip kanal sangat halus (<code>0,2–0,8 mm</code>) di bawah <em>die</em> sehingga memangkas <code>R_θ</code> hingga <code>&lt; 0,05 K/W</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_tot,cp = R_TIM + R_konduksi_dasar + R_konveksi_kanal + R_kalor_air</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan fluks panas maksimum <code>q&#x27;&#x27;</code>. 2. Pilih <em>tubed</em> untuk <code>q&#x27;&#x27; &lt; 50 W/cm²</code> atau <em>micro-channel</em> untuk <code>&gt; 80 W/cm²</code>. 3. Pastikan kompatibilitas material terhadap korosi (hindari mencampur tembaga dan aluminium tanpa inhibitor!).</p>
<h4>Contoh &amp; latihan</h4><p>Cold plate dengan <code>R_cp = 0,06 K/W</code> (pada <code>2 LPM</code>) mendinginkan modul <code>300 W</code> dengan air masuk <code>T_in = 35 °C</code>: suhu permukaan atas hanya <code>T_s = 35 + 300(0,06) = 53 °C</code>! Latihan: hitung <code>T_s</code> jika <code>q = 500 W</code>. Jawaban: <code>65 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar pendingin cair satu fasa; pendinginan mendidih (<em>two-phase</em>) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi komparasi teknologi pada Bab 7/E.</p>
<h4>Kesalahan umum</h4><p>Mencampur radiator aluminium dengan blok tembaga memakai air murni tanpa inhibitor sehingga memicu korosi galvanik.</p>
</details>
<details>
<summary><h3>C. Pemilihan Cairan Pendingin: Air, Glikol, dan Dielektrik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan kapasitas panas, viskositas, titik beku, dan risiko kebocoran tiga kelompok fluida kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan kapasitas panas, viskositas, titik beku, dan risiko kebocoran tiga kelompok fluida kerja.</p>
<h4>Poin bahasan</h4><p><strong>Air deionisasi</strong> punya kinerja termal terbaik tetapi konduktif bila tercemar dan membeku di <code>0 °C</code>. <strong>Campuran air–etilen glikol (EGW 50/50)</strong> menurunkan titik beku ke <code>−37 °C</code> namun memangkas <code>c_p</code> sekitar <code>15%</code>. <strong>Fluida dielektrik</strong> aman terhadap korsleting tetapi kinerja <code>c_p</code> jauh lebih rendah.</p>
<h4>Definisi &amp; notasi</h4><p>Korosi dan pembentukan lumut wajib dicegah memakai <em>inhibitor</em> dan <em>biocide</em> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek syarat titik beku terendah (<code>T_min</code>). 2. Evaluasi risiko kebocoran terhadap tegangan elektronik. 3. Hitung ulang debit <code>Q</code> sesuai nilai <code>c_p</code> fluida terpilih.</p>
<h4>Contoh &amp; latihan</h4><p>Mengganti air murni (<code>c_p = 4180 J/kg·K</code>) ke EGW 50/50 (<code>c_p ≈ 3400 J/kg·K</code>) pada daya <code>500 W</code> dan <code>ΔT = 5 °C</code> menaikkan kebutuhan laju massa sekitar <code>23%</code> (dari <code>0,024 kg/s</code> ke <code>0,029 kg/s</code>). Latihan: sebutkan alasan utama EGW tetap dipakai di mobil listrik. Jawaban: perlindungan beku dan anti-korosi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup pendinginan imersi penuh pusat data.</p>
<h4>Keterkaitan</h4><p>Penting dalam memilih fluida loop tertutup AIO.</p>
<h4>Kesalahan umum</h4><p>Mengisi sistem pendingin aluminium–tembaga memakai air keran biasa yang penuh mineral.</p>
</details>
<details>
<summary><h3>D. Loop Pembuangan Akhir: Pompa dan Radiator</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyadari bahwa cairan hanya memindahkan panas, sedangkan <strong>radiator udara</strong> tetap membuang seluruh panas tersebut ke ruangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyadari bahwa cairan hanya memindahkan panas, sedangkan <strong>radiator udara</strong> tetap membuang seluruh panas tersebut ke ruangan.</p>
<h4>Poin bahasan</h4><p>Sama seperti <em>heat pipe</em>, <em>cold plate</em> harus terhubung ke pompa dan radiator. Ukuran radiator ditentukan oleh anggaran <code>ΔT = T_water,in − T_amb</code> dan kapasitas kipas radiator.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_pump = Q · Δp_loop / η_pump</code> (umumnya hanya beberapa watt pada loop elektronik kecil) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jumlahkan rugi tekanan <code>Δp</code> dari <em>cold plate</em>, selang, <em>fitting</em>, dan radiator. 2. Pastikan pompa memenuhi titik kerja <code>(Q, Δp)</code>. 3. Rancang radiator agar <code>T_water</code> tetap aman di bawah batas maksimum pompa (<code>~60 °C</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Loop <code>Q = 2 LPM</code> (<code>3,33×10⁻⁵ m³/s</code>), rugi total <code>Δp = 30 kPa</code>, efisiensi pompa <code>η = 0,25</code>: daya listrik pompa hanya <code>P = (3,33×10⁻⁵ × 30.000) / 0,25 = 4,0 W</code>. Latihan: hitung kenaikan <code>P</code> bila <code>Δp = 60 kPa</code>. Jawaban: <code>8,0 W</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada neraca daya loop kecil; radiator otomotif penuh dibahas di Buku 48.</p>
<h4>Keterkaitan</h4><p>Menyatukan konsep aliran pipa dengan pembuangan panas akhir.</p>
<h4>Kesalahan umum</h4><p>Melupakan daya pompa dan ukuran radiator saat membandingkan volume pendingin cair vs <em>air cooler</em>.</p>
</details>
<details>
<summary><h3>E. Strategi Pencegahan Kebocoran dan Keamanan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali langkah desain dasar untuk menekan risiko kebocoran cairan di atas papan elektronik mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali langkah desain dasar untuk menekan risiko kebocoran cairan di atas papan elektronik mahal.</p>
<h4>Poin bahasan</h4><p>Gunakan sambungan <strong>quick-disconnect non-spill</strong>, klem pipa berpengunci positif, rute selang menjauh dari tegangan tinggi, serta sensor kebocoran atau tekanan diferensial di sistem kritis.</p>
<h4>Definisi &amp; notasi</h4><p>Uji tekan pabrik (<em>proof pressure</em>) umumnya <code>1,5–2×</code> tekanan operasi maksimum (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pisahkan area sambungan selang dari atas papan PCB utama bila memungkinkan. 2. Lakukan uji tekan <code>100%</code> unit sebelum dikirim. 3. Rancang pemutus daya darurat bila suhu/aliran jatuh.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tekanan kerja loop tertutup <code>0,5 bar</code>, uji tekan awal dilakukan pada <code>1,0 bar</code> selama <code>30 menit</code> tanpa penurunan tekanan terukur. Latihan: sebutkan manfaat <em>quick-disconnect</em> tanpa tetes. Jawaban: perawatan modul tanpa menguras cairan seluruh sistem.</p>
<h4>Batas Cakupan</h4><p>Praktik keselamatan mekanikal dasar.</p>
<h4>Keterkaitan</h4><p>Menutup pengantar <em>liquid cooling</em> menuju pengukuran suhu Bab 12.</p>
<h4>Kesalahan umum</h4><p>Menggunakan sambungan selang tekan biasa (<em>barb</em>) tanpa klem logam pada pompa bergetar.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Pengukuran Suhu Elektronik: Termokopel dan Kamera IR</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pengukuran suhu akurat agar hasil uji prototipe tidak bias oleh emisivitas palsu atau kehilangan panas kabel.</p>
<details>
<summary><h3>A. Pemasangan Termokopel yang Benar pada Komponen Kecil</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mencegah kesalahan baca negatif (<code>−5 hingga −15 °C</code>) akibat panas yang bocor merambat keluar lewat kabel termokopel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kesalahan baca negatif (<code>−5 hingga −15 °C</code>) akibat panas yang bocor merambat keluar lewat kabel termokopel.</p>
<h4>Poin bahasan</h4><p>Kabel termokopel terbuat dari logam yang jauh lebih konduktif daripada plastik paket IC. Jika kawatnya tebal dan langsung tegak lurus ke udara, ia bertindak seperti <em>mini heat sink</em> (<strong>stem conduction error</strong>) yang mendinginkan titik ukur.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan kawat halus <strong>AWG 36–40</strong> (Tipe K atau T) dan tempelkan <strong><code>10–20 mm</code></strong> awal kawat sejajar permukaan sebelum naik (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bersihkan permukaan komponen dari debu/minyak. 2. Rekatkan ujung <em>bead</em> memakai <em>epoxy</em> termal tipis atau pita Kapton kuat. 3. Arahkan kawat menempel sejajar permukaan panas (<em>isothermal routing</em>).</p>
<h4>Contoh &amp; latihan</h4><p>Termokopel AWG 24 tebal pada paket SOT-23 kecil dapat terbaca <code>68 °C</code> padahal suhu asli <code>82 °C</code> (<code>−14 °C</code> galat!). Menggantinya ke AWG 38 mengurangi galat di bawah <code>2 °C</code>. Latihan: tipe termokopel mana yang populer untuk suhu <code>−40 hingga +150 °C</code> berakurasi tinggi? Jawaban: Tipe T (<code>±0,5 °C</code>).</p>
<h4>Batas Cakupan</h4><p>Fokus pada eksperimen elektronik; kalibrasi metrologi standar berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Validasi nyata dari estimasi Bab 1/D.</p>
<h4>Kesalahan umum</h4><p>Menempelkan termokopel tebal dengan selotip kantor biasa yang langsung lepas saat memanas.</p>
</details>
<details>
<summary><h3>B. Kesalahan Emisivitas pada Kamera Termal (IR Camera)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa logam mengilap tampak dingin di kamera IR dan cara mengatasinya dalam 10 detik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa logam mengilap tampak dingin di kamera IR dan cara mengatasinya dalam 10 detik.</p>
<h4>Poin bahasan</h4><p>Kamera inframerah mengukur <strong>energi radiasi yang dipancarkan + dipantulkan</strong>. Logam aluminium polos (<code>ε ≈ 0,08</code>) memantulkan suhu ruangan (<code>25 °C</code>) sehingga terbaca keliru dingin meski suhu aslinya sudah <code>90 °C</code>!</p>
<h4>Definisi &amp; notasi</h4><p>Tempelkan sepotong <strong>pita listrik hitam matte</strong> (<code>ε ≈ 0,95</code>) atau cat tipis matte di titik ukur, lalu setel kamera ke <code>ε = 0,95</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan tidak mengarahkan kamera tegak lurus ke cermin/logam mengilap. 2. Tempelkan pita hitam kecil sebagai target referensi. 3. Bandingkan bacaan IR di pita hitam dengan termokopel referensi.</p>
<h4>Contoh &amp; latihan</h4><p>Heat sink aluminium polos bersuhu nyata <code>85 °C</code> (<code>ε = 0,1</code>) di ruang <code>25 °C</code> dapat terbaca kamera IR (disetel <code>ε = 0,95</code>) hanya sekitar <strong><code>31 °C</code></strong> (<code>−54 °C</code> galat!). Latihan: bagaimana cara cepat memverifikasi emisivitas permukaan misterius? Jawaban: tempelkan pita hitam <code>ε = 0,95</code> di sebelahnya dan cocokkan suhunya.</p>
<h4>Batas Cakupan</h4><p>Resolusi spasial kamera IR dibatasi oleh ukuran piksel (<em>IFOV</em>) untuk <em>hot spot</em> sub-milimeter.</p>
<h4>Keterkaitan</h4><p>Menghubungkan konsep emisivitas Bab 4/C dengan diagnostik visual.</p>
<h4>Kesalahan umum</h4><p>Mengambil kesimpulan komponen aman dingin dari foto kamera IR yang mengarah ke permukaan tembaga mengilap.</p>
</details>
<details>
<summary><h3>C. Penggunaan Sensor Suhu Internal (<em>Thermal Diode</em> / NTC)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan pembacaan sensor <em>on-die</em> CPU/IGBT terhadap termistor NTC yang ditempel di PCB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan pembacaan sensor <em>on-die</em> CPU/IGBT terhadap termistor NTC yang ditempel di PCB.</p>
<h4>Poin bahasan</h4><p>Sensor <em>on-die</em> mengukur suhu <strong>terdekat dengan titik terpanas silikon</strong> dengan respons milidetik, sehingga cocok untuk pemicu <em>thermal throttling</em>. Termistor NTC di dekat <em>pad</em> baik untuk memantau tren suhu papan yang lambat.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_die ≈ T_NTC + P · R_θ,die-to-NTC</code> (wajib dikalibrasi saat prototipe diuji) (JEDEC, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Aktifkan pembacaan <em>thermal diode</em> internal untuk proteksi cepat. 2. Gunakan NTC pada beberapa zona casing untuk kendali kurva kipas PWM. 3. Kalibrasi selisih <code>T_die − T_NTC</code> pada daya penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah NTC berjarak <code>5 mm</code> dari <em>pad</em> MOSFET daya membaca <code>62 °C</code>, sementara suhu <em>junction</em> aktualnya sudah <code>96 °C</code> (<code>ΔT = 34 °C</code>). Latihan: apakah aman memasang ambang <em>shutdown</em> NTC pada <code>90 °C</code>? Jawaban: tidak, karena <code>T_j</code> akan mencapai <code>124 °C</code> sebelum mati.</p>
<h4>Batas Cakupan</h4><p>Khusus pemetaan sensor desain; pemrograman ADC dibahas di Buku 60.</p>
<h4>Keterkaitan</h4><p>Jembatan antara desain perangkat keras dan kendali kipas.</p>
<h4>Kesalahan umum</h4><p>Menganggap suhu bacaan NTC di sebelah chip sama persis dengan <code>T_j</code> di dalam chip.</p>
</details>
<details>
<summary><h3>D. Uji <em>Steady-State</em> dan Kriteria Kestabilan Termal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan berapa lama pengujian harus dijalankan hingga suhu tidak lagi naik (<em>thermal soak</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan berapa lama pengujian harus dijalankan hingga suhu tidak lagi naik (<em>thermal soak</em>).</p>
<h4>Poin bahasan</h4><p>Boks elektronik tertutup memiliki konstanta waktu termal besar (<code>15–60 menit</code>). Pengujian yang dihentikan pada menit ke-10 sering kali melewatkan kenaikan <code>10–20 °C</code> berikutnya menuju suhu tunak sejati.</p>
<h4>Definisi &amp; notasi</h4><p>Standar uji praktis: <em>steady-state</em> tercapai ketika perubahan suhu <strong><code>ΔT &lt; 1 °C</code> dalam <code>10 menit</code> berturut-turut</strong> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Jalankan beban maksimum kontinu sejak kondisi dingin. 2. Rekam grafik <code>T(t)</code> tiap <code>1–5 detik</code>. 3. Pastikan semua komponen memenuhi kriteria <code>&lt; 1 °C / 10 menit</code> sebelum mencatat hasil akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Perangkat adaptor daya naik ke <code>65 °C</code> dalam <code>10 menit</code>, <code>78 °C</code> dalam <code>30 menit</code>, dan mendatar di <code>82 °C</code> pada menit ke-<code>55</code>. Menghentikan uji di menit ke-<code>15</code> akan menghasilkan kesalahan <code>~12 °C</code>. Latihan: sebutkan manfaat mengecek kurva <code>T(t)</code> untuk mendeteksi konstanta waktu. Jawaban: memastikan uji tidak dihentikan terlalu dini.</p>
<h4>Batas Cakupan</h4><p>Prosedur verifikasi laboratorium dasar.</p>
<h4>Keterkaitan</h4><p>Berpasangan dengan analisis transien Bab 15.</p>
<h4>Kesalahan umum</h4><p>Menyatakan lolos uji termal hanya setelah beban dinyalakan selama <code>5 menit</code>.</p>
</details>
<details>
<summary><h3>E. Mengukur Kecepatan Udara dengan Anemometer Kawat Panas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan kecepatan aliran lokal di depan <em>heat sink</em> untuk memvalidasi asumsi kurva datasheet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kecepatan aliran lokal di depan <em>heat sink</em> untuk memvalidasi asumsi kurva datasheet.</p>
<h4>Poin bahasan</h4><p><strong>Hot-wire anemometer</strong> memiliki probe ramping sehingga dapat diselipkan di sela sirip atau dekat kisi masuk tanpa banyak mengganggu aliran (berbeda dari baling-baling besar).</p>
<h4>Definisi &amp; notasi</h4><p>Konversi kecepatan ke debit: <code>Q = v_avg × A_penampang</code> (ambil rata-rata grid <code>3 × 3</code> titik) (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur kecepatan udara di minimal <code>4–9</code> titik merata pada bukaan masuk. 2. Ambil nilai rata-rata untuk dibandingkan dengan kurva P–Q kipas. 3. Pastikan aliran lurus mengenai sirip.</p>
<h4>Contoh &amp; latihan</h4><p>Bukaan masuk <code>0,10 × 0,10 m</code> (<code>0,01 m²</code>) dengan kecepatan rata-rata <code>1,5 m/s</code>: <code>Q = 0,015 m³/s</code> (<code>31,8 CFM</code>). Latihan: hitung <code>ΔT</code> udara casing bila daya <code>150 W</code> (<code>ρ c_p = 1100</code>). Jawaban: <code>9,1 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Mengukur aliran udara rata-rata; pemetaan turbulensi rinci di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Verifikasi lapangan terhadap perhitungan kipas Bab 8/B.</p>
<h4>Kesalahan umum</h4><p>Mengukur hanya satu titik tepat di tengah kipas lalu mengalikannya dengan luas penuh (bias tinggi).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Aplikasi Spesifik: Pendinginan LED Daya Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep resistansi seri, <em>spreading</em>, dan MCPCB pada modul pencahayaan LED berumur panjang.</p>
<details>
<summary><h3>A. Neraca Daya Listrik ke Cahaya dan Panas pada LED</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung beban panas sejati pada LED dengan mengurangkan daya optik radiasi cahaya tampak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung beban panas sejati pada LED dengan mengurangkan daya optik radiasi cahaya tampak.</p>
<h4>Poin bahasan</h4><p>Berbeda dari lampu pijar yang membuang panas lewat radiasi inframerah ke depan, <strong>LED tidak memancarkan IR ke depan</strong>; hampir seluruh sisa daya listrik (<code>60–75%</code>) wajib dibuang lewat konduksi <em>pad</em> belakang menuju <em>heat sink</em>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_panas = V_f · I_f · (1 − η_WPE)</code>, dengan <code>η_WPE</code> efisiensi konversi listrik-ke-cahaya (<em>wall-plug efficiency</em>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ambil <code>V_f</code> dan <code>I_f</code> dari kondisi operasi. 2. Tentukan <code>η_WPE</code> (LED putih modern umumnya <code>30–45%</code>). 3. Hitung <code>P_panas</code> untuk anggaran termal.</p>
<h4>Contoh &amp; latihan</h4><p>Lampu sorot LED <code>100 W</code> dengan <code>η_WPE = 40%</code>: panas yang harus dibuang ke <em>heat sink</em> sebesar <strong><code>60 W</code></strong> (bukan <code>100 W</code>, tetapi juga bukan <code>0 W</code>!). Latihan: hitung <code>P_panas</code> untuk array LED <code>50 W</code> dengan <code>η_WPE = 30%</code>. Jawaban: <code>35 W</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus manajemen termal modul LED; optik lensa di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung Bab 1/A.</p>
<h4>Kesalahan umum</h4><p>Mengira lampu LED &#x27;dingin&#x27; sehingga tidak memerlukan <em>heat sink</em> aluminium.</p>
</details>
<details>
<summary><h3>B. Pengaruh Suhu <em>Junction</em> terhadap Umur Pakai (L70) dan Warna</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghubungkan kenaikan suhu LED dengan penurunan kecerahan (<em>lumen depreciation</em>) dan pergeseran warna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan kenaikan suhu LED dengan penurunan kecerahan (<em>lumen depreciation</em>) dan pergeseran warna.</p>
<h4>Poin bahasan</h4><p>Setiap kenaikan suhu <em>junction</em> sebesar <strong><code>10 °C</code></strong> dapat memangkas umur pakai <strong>L70</strong> (waktu hingga terang turun ke <code>70%</code>) hampir <strong>setengahnya</strong>, sekaligus menurunkan keluaran lumen sesaat (<em>droop</em>) dan menggeser warna putih ke kebiruan.</p>
<h4>Definisi &amp; notasi</h4><p>Target umum desain komersial: <code>T_j ≤ 85 °C</code> untuk mencapai umur L70 <code>&gt; 50.000 jam</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca grafik <code>L70</code> vs <code>T_s</code> (biasanya TM-21) di datasheet LED. 2. Tetapkan batas suhu <em>solder point</em> <code>T_s</code> agar lulus target umur garansi. 3. Rancang <em>heat sink</em> sesuai batas tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah LED ber-rating <code>L70 = 50.000 jam</code> pada <code>T_s = 85 °C</code> hanya bertahan sekitar <code>25.000 jam</code> saat beroperasi panas di <code>105 °C</code>. Latihan: bila lampu menyala <code>10 jam/hari</code>, berapa tahun setara <code>50.000 jam</code>? Jawaban: <code>~13,7 tahun</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran tren umur pakai berdasarkan data uji TM-21.</p>
<h4>Keterkaitan</h4><p>Menghubungkan desain termal dengan keandalan Bab 16.</p>
<h4>Kesalahan umum</h4><p>Mendesain lampu jalanan LED hanya agar tidak langsung mati di <code>T_j = 125 °C</code> tanpa memeriksa umur L70.</p>
</details>
<details>
<summary><h3>C. Tata Letak Array LED untuk Menghindari Saling Memanaskan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan jarak minimum antar-chip LED agar fluks panas lokal tersebar merata di atas <em>heat sink</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jarak minimum antar-chip LED agar fluks panas lokal tersebar merata di atas <em>heat sink</em>.</p>
<h4>Poin bahasan</h4><p>Menempatkan puluhan LED berdaya tinggi amat rapat pada satu <em>cluster</em> menciptakan fluks panas sangat tinggi (<code>&gt; 50 W/cm²</code>) dan suhu pusat melonjak tajam. Menyebarkannya merata menurunkan <code>R_sp</code> secara drastis.</p>
<h4>Definisi &amp; notasi</h4><p>Spasi pusat-ke-pusat ideal untuk papan MCPCB umumnya <code>≥ 3–4 ×</code> lebar paket LED (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bandingkan desain <em>COB</em> (<em>chip-on-board</em> padat) vs papan SMD tersebar. 2. Sebar SMD di atas area aluminium yang luas. 3. Gunakan pasta/pad berkinerja tinggi di bawah COB.</p>
<h4>Contoh &amp; latihan</h4><p>Pada total panas <code>40 W</code>, menyebarkan 20 LED SMD di atas pelat <code>150 × 150 mm</code> dapat menurunkan <code>T_j</code> sebesar <code>12–18 °C</code> dibandingkan satu modul COB <code>15 × 15 mm</code> pada <em>heat sink</em> yang sama. Latihan: mengapa COB tetap dipilih di lampu sorot? Jawaban: karena kebutuhan optik sumber titik (<em>point source</em>) untuk fokus lensa.</p>
<h4>Batas Cakupan</h4><p>Kompromi antara desain optik dan termal.</p>
<h4>Keterkaitan</h4><p>Penerapan <em>spreading resistance</em> Bab 5.</p>
<h4>Kesalahan umum</h4><p>Memaksa memasang <em>cluster</em> COB padat tanpa mempertebal basis tembaga/<em>heat sink</em>.</p>
</details>
<details>
<summary><h3>D. Pemilihan <em>Heat Sink</em> Bintang dan Lampu Jalan IP66</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyesuaikan geometri sirip untuk menahan debu, sarang serangga, dan air hujan sambil tetap efektif mendinginkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyesuaikan geometri sirip untuk menahan debu, sarang serangga, dan air hujan sambil tetap efektif mendinginkan.</p>
<h4>Poin bahasan</h4><p>Sirip lampu luar ruang harus <strong>terbuka vertikal</strong> dengan celah cukup lebar (<code>≥ 8–10 mm</code>) agar debu dan daun tidak menyumbat saluran udara apung alami.</p>
<h4>Definisi &amp; notasi</h4><p>Tambahkan faktor penurunan <code>15–25%</code> pada <code>R_θ,sa</code> akibat penumpukan debu luar ruang (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rancang sirip mengalir vertikal sejajar gravitasi (efek bilas air hujan). 2. Perlebar jarak sirip agar mudah dibersihkan alami. 3. Integrasikan <em>driver</em> terpisah agar tidak memanaskan papan LED.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>R_θ,sa</code> bersih adalah <code>0,80 K/W</code>, faktor kotoran debu <code>20%</code> menaikkannya menjadi <code>0,96 K/W</code> (<code>+9,6 °C</code> pada <code>60 W</code>). Latihan: bagaimana cara sederhana mencegah panas <em>driver</em> masuk ke LED? Jawaban: taruh <em>driver</em> di ruang belakang terpisah berjarak udara.</p>
<h4>Batas Cakupan</h4><p>Aplikasi lapangan sistem pencahayaan luar ruang.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 3 (jarak sirip) dan Bab 9 (IP66 tertutup).</p>
<h4>Kesalahan umum</h4><p>Memakai sirip rapat ala <em>cooler</em> CPU untuk lampu taman luar ruang yang cepat tersumbat lumut dan debu.</p>
</details>
<details>
<summary><h3>E. Evaluasi Efisiensi Termal Driver LED di Dalam Rumah Lampu</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung panas tambahan dari rangkaian catu daya <em>driver</em> agar tidak melewati batas suhu kapasitor elektrolit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung panas tambahan dari rangkaian catu daya <em>driver</em> agar tidak melewati batas suhu kapasitor elektrolit.</p>
<h4>Poin bahasan</h4><p>Komponen terlemah pada <em>driver</em> LED biasanya adalah <strong>kapasitor elektrolit</strong>, bukan MOSFET-nya. Setiap kenaikan <code>10 °C</code> di atas suhu rating kapasitor memotong umur pakainya hingga separuhnya (aturan Arrhenius).</p>
<h4>Definisi &amp; notasi</h4><p><code>P_driver = P_LED_in · (1 / η_driver − 1)</code> (umumnya <code>η ≈ 85–92%</code>) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung daya rugi <em>driver</em> dari efisiensinya. 2. Jauhkan kapasitor elektrolit dari transformator/MOSFET panas. 3. Verifikasi <code>T_cap</code> terhadap rating umur (<code>105 °C / 5000 jam</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Driver ber-efisiensi <code>90%</code> menyuplai lampu <code>90 W</code> menarik <code>100 W</code> dari jaringan dan melepas panas <strong><code>10 W</code></strong> di dalam boks. Bila kapasitor <code>105 °C / 5000 jam</code> bekerja di <code>75 °C</code> (<code>30 °C</code> lebih dingin), umurnya berlipat <code>2³ = 8×</code> menjadi <strong><code>40.000 jam</code></strong>. Latihan: hitung rugi panas jika <code>η = 80%</code>. Jawaban: <code>22,5 W</code>.</p>
<h4>Batas Cakupan</h4><p>Ringkasan termal <em>driver</em> dasar; desain rangkaian PFC di bidang Kelistrikan.</p>
<h4>Keterkaitan</h4><p>Terkait langsung dengan keandalan Arrhenius Bab 16.</p>
<h4>Kesalahan umum</h4><p>Merancang <em>heat sink</em> LED amat dingin sementara kapasitor <em>driver</em> terkurung panas hingga cepat kering.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Aplikasi Spesifik: Power MOSFET, IGBT, dan CPU/GPU</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tantangan termal semikonduktor daya (<em>switching</em> cepat) dan prosesor modern (<em>throttling</em> dinamis).</p>
<details>
<summary><h3>A. Analisis Termal Paket TO-220, TO-247, dan D2PAK</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung batas daya aman tiga paket transistor daya terpopuler berdasarkan resistansi <code>R_θ,jc</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung batas daya aman tiga paket transistor daya terpopuler berdasarkan resistansi <code>R_θ,jc</code>.</p>
<h4>Poin bahasan</h4><p>Paket <strong>TO-247</strong> memiliki tab belakang lebih luas dan <code>R_θ,jc</code> jauh lebih rendah dibanding <strong>TO-220</strong> sehingga sanggup menyalurkan daya jauh lebih besar ke <em>heat sink</em>. <strong>D2PAK</strong> mengandalkan penyolderan langsung ke tembaga PCB.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_max,praktis = (T_j,design − T_c) / R_θ,jc</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca <code>R_θ,jc</code> maksimum (bukan <em>typical</em>) di datasheet. 2. Tetapkan <code>T_c</code> realistis setelah memperhitungkan TIM dan <em>heat sink</em>. 3. Jangan pernah memakai angka <code>P_D</code> pada <code>T_c = 25 °C</code>!</p>
<h4>Contoh &amp; latihan</h4><p>MOSFET <code>T_j,design = 125 °C</code>, <code>R_θ,jc = 1,0 K/W</code>: pada <code>T_c = 25 °C</code> (tidak realistis!) terlihat mampu <code>100 W</code>, tetapi pada <code>T_c = 85 °C</code> nyatanya hanya <strong><code>40 W</code></strong>. Latihan: hitung <code>P_max</code> bila <code>R_θ,jc = 0,4 K/W</code> (TO-247) pada <code>T_c = 85 °C</code>. Jawaban: <code>100 W</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas termal tunak; batas <em>Safe Operating Area</em> (SOA) tegangan–arus di bidang Kelistrikan.</p>
<h4>Keterkaitan</h4><p>Penerapan hukum Ohm termal Bab 1/B–C.</p>
<h4>Kesalahan umum</h4><p>Membeli MOSFET berlabel <code>150 W</code> di halaman depan datasheet tanpa menyadari angka itu hanya berlaku bila casing ditahan di <code>25 °C</code>.</p>
</details>
<details>
<summary><h3>B. Membagi Beban Panas dengan Memparalel Transistor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana membagi arus ke <code>2</code> MOSFET paralel menurunkan rugi panas total hingga setengahnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana membagi arus ke <code>2</code> MOSFET paralel menurunkan rugi panas total hingga setengahnya.</p>
<h4>Poin bahasan</h4><p>Karena rugi konduksi sebanding dengan <strong><code>I² R_DS(on)</code></strong>, membagi arus <code>I</code> ke dua MOSFET paralel membuat tiap transistor hanya membawa <code>I/2</code> sehingga rugi per perangkat menjadi <strong><code>1/4</code></strong> dan total rugi konduksi turun <strong><code>50%</code></strong>!</p>
<h4>Definisi &amp; notasi</h4><p><code>P_tot,N = (I / N)² R_DS(on) · N = P_tot,1 / N</code> (untuk arus terbagi merata) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek keseimbangan pembagian arus (MOSFET memiliki koefisien suhu positif sehingga <em>self-balancing</em>). 2. Jarakkan pemasangan di <em>heat sink</em> agar <em>spreading</em> tidak bertumpuk. 3. Hitung ulang suhu <em>junction</em> tiap perangkat.</p>
<h4>Contoh &amp; latihan</h4><p>Satu MOSFET mengalirkan <code>20 A</code> (<code>R = 0,02 Ω</code>) melepas <code>8 W</code>. Dua MOSFET paralel masing-masing <code>10 A</code> hanya melepas <code>2 W/buah</code> (<strong>total <code>4 W</code></strong>, hemat setengah!). Latihan: berapa total rugi konduksi untuk <code>4</code> MOSFET paralel? Jawaban: <code>2 W</code> (<code>0,5 W/buah</code>).</p>
<h4>Batas Cakupan</h4><p>Khusus rugi konduksi statis; rugi <em>switching</em> tetap sebanding dengan total kapasitansi <em>gate</em>.</p>
<h4>Keterkaitan</h4><p>Strategi efektif menurunkan <code>ΔT</code> tanpa memperbesar <em>heat sink</em>.</p>
<h4>Kesalahan umum</h4><p>Mengira memparalel 2 MOSFET tetap melepas panas total <code>8 W</code>.</p>
</details>
<details>
<summary><h3>C. Konsep <em>Thermal Throttling</em> dan TDP pada CPU Modern</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan <em>Thermal Design Power</em> (TDP) rata-rata dari lonjakan daya sesaat (<em>PL2 / Turbo Boost</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan <em>Thermal Design Power</em> (TDP) rata-rata dari lonjakan daya sesaat (<em>PL2 / Turbo Boost</em>).</p>
<h4>Poin bahasan</h4><p>CPU dan GPU modern dapat menyedot daya sesaat <strong><code>1,5–2,5×</code> di atas TDP</strong> selama beberapa detik hingga suhu <em>junction</em> mendekati batas (<code>95–105 °C</code>). Saat batas tercapai, chip otomatis menurunkan frekuensi (<strong>throttling</strong>) demi mencegah kerusakan.</p>
<h4>Definisi &amp; notasi</h4><p>Rancang sistem pendingin agar menahan beban penuh stabil pada <strong><code>T_j ≤ T_throttle − 10 °C</code></strong> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi baik daya kontinu (PL1/TDP) maupun lonjakan pendek (PL2). 2. Gunakan kapasitas termal blok tembaga untuk menyerap pulsa pendek. 3. Pastikan <em>airflow</em> mampu membuang PL1 terus-menerus.</p>
<h4>Contoh &amp; latihan</h4><p>Prosesor TDP <code>65 W</code> melonjak <code>130 W</code> selama <code>10 detik</code>: massa blok tembaga <code>200 g</code> (<code>C_th = 0,2 × 385 = 77 J/K</code>) mampu menyerap energi <code>1300 J</code> dengan kenaikan hanya <code>ΔT ≈ 16,9 °C</code> sebelum kipas berputar penuh. Latihan: berapa kenaikan suhu jika blok hanya <code>100 g</code>? Jawaban: <code>~33,8 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Menjelaskan perilaku beban dinamis prosesor modern.</p>
<h4>Keterkaitan</h4><p>Jembatan ke analisis transien Bab 15.</p>
<h4>Kesalahan umum</h4><p>Hanya merancang pendingin untuk TDP rata-rata rendah sehingga sistem sering <em>throttle</em> saat beban puncak.</p>
</details>
<details>
<summary><h3>D. Peran <em>Integrated Heat Spreader</em> (IHS) pada Prosesor</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan dua lapisan TIM pada CPU desktop (<em>die-to-IHS</em> dan <em>IHS-to-cooler</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dua lapisan TIM pada CPU desktop (<em>die-to-IHS</em> dan <em>IHS-to-cooler</em>).</p>
<h4>Poin bahasan</h4><p>Di balik tutup logam nikel CPU (<strong>IHS</strong>), terdapat lapisan pasta atau solder (<strong>STIM</strong>) yang menyalurkan panas dari <em>die</em> silikon kecil ke permukaan atas datar yang kokoh. Ini melindungi <em>die</em> dari retak sekaligus memperluas area kontak.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_θ,jc,tot = R_die-TIM1 + R_IHS + R_spread_IHS</code> (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan ukuran alas <em>cooler</em> menutupi penuh muka atas IHS. 2. Gunakan pasta termal berkinerja tinggi di antara IHS dan <em>cooler</em> (<em>TIM2</em>). 3. Hindari tekanan klem melampaui spesifikasi soket.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>TIM1</code> (internal) menyumbang <code>0,10 K/W</code>, <code>IHS</code> <code>0,05 K/W</code>, dan <code>TIM2</code> (luar) <code>0,08 K/W</code>, maka pada CPU <code>150 W</code> selisih <code>T_j − T_cooler</code> mencapai <code>34,5 °C</code>. Latihan: berapa penurunan <code>T_j</code> bila <code>TIM2</code> diperbaiki menjadi <code>0,04 K/W</code>? Jawaban: <code>6,0 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Arsitektur kemasan prosesor konsumen; proses <em>delidding</em> di luar cakupan desain standar.</p>
<h4>Keterkaitan</h4><p>Melengkapi pembahasan TIM Bab 2 dan <em>spreading</em> Bab 5.</p>
<h4>Kesalahan umum</h4><p>Membeli <em>cooler</em> raksasa tanpa sadar bahwa <code>TIM1</code> internal tetap menjadi penghambat utama pada <em>die</em> kecil.</p>
</details>
<details>
<summary><h3>E. Keseimbangan Termal Multi-Chip (CPU + VRM + Memori)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjaga agar udara buang panas dari <em>heat sink</em> CPU tidak memanggang komponen VRM dan kapasitor di dekatnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjaga agar udara buang panas dari <em>heat sink</em> CPU tidak memanggang komponen VRM dan kapasitor di dekatnya.</p>
<h4>Poin bahasan</h4><p>Pada tata letak berurutan, komponen di sisi hilir menerima udara yang <strong>sudah dipanaskan</strong> oleh komponen hulu (<code>T_a,hilir = T_a,in + ΔT_hulu</code>). Pengaturan jalur aliran mencegah kegagalan komponen pendukung.</p>
<h4>Definisi &amp; notasi</h4><p><code>T_j,hilir = (T_a,in + P_hulu / (ρ c_p Q)) + P_hilir · R_θ,ja</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Susun komponen terpanas atau paling toleran panas di bagian hilir. 2. Taruh kapasitor elektrolit dan sensor peka suhu di zona udara segar hulu. 3. Pastikan VRM tetap teraliri hembusan angin.</p>
<h4>Contoh &amp; latihan</h4><p>CPU <code>100 W</code> di hulu memanaskan aliran <code>Q = 0,01 m³/s</code> sebesar <code>ΔT = 100 / 11 = 9,1 °C</code>. VRM di belakangnya pun mulai dari udara <code>49,1 °C</code> alih-alih <code>40 °C</code>! Latihan: berapa <code>ΔT</code> pra-pemanasan jika <code>Q</code> dinaikkan menjadi <code>0,02 m³/s</code>? Jawaban: <code>4,55 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Prinsip tata letak termal level sistem.</p>
<h4>Keterkaitan</h4><p>Penerapan neraca energi casing Bab 8/B.</p>
<h4>Kesalahan umum</h4><p>Hanya memantau suhu CPU sambil melupakan VRM dan SSD NVMe di hilir udara panas.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Manajemen Termal Transien dan Pulsa Daya Singkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kapasitas termal (<code>C_th</code>) dan impedansi termal transien (<code>Z_θ(t)</code>) untuk menangani beban berdenyut (<em>pulsed power</em>).</p>
<details>
<summary><h3>A. Kapasitas Termal (<code>C_th</code>) dan Konstanta Waktu (<code>τ_th</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis mengapa komponen berdaya tinggi tetap dingin jika hanya menyala sebentar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis mengapa komponen berdaya tinggi tetap dingin jika hanya menyala sebentar.</p>
<h4>Poin bahasan</h4><p>Sama seperti kapasitor listrik menyimpan muatan, massa logam memiliki <strong>kapasitas termal <code>C_th = m · c_p</code> (J/K)</strong>. Selama pulsa singkat (<code>t ≪ τ_th</code>), suhu naik perlahan sesuai <strong><code>ΔT(t) = q R_θ (1 − e^(−t/τ_th))</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>τ_th = R_θ · C_th = R_θ · m · c_p</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kapasitas termal <code>C_th</code> dari massa dan kalor jenis logam (<code>Al ≈ 900</code>, <code>Cu ≈ 385 J/kg·K</code>). 2. Kalikan <code>R_θ</code> dan <code>C_th</code> untuk memperoleh <code>τ_th</code>. 3. Evaluasi <code>ΔT(t)</code> untuk durasi pulsa <code>t</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Heat sink aluminium <code>m = 0,5 kg</code> (<code>C_th = 450 J/K</code>) dengan <code>R_θ,sa = 1,0 K/W</code> memiliki <code>τ_th = 450 s</code> (<code>7,5 menit</code>). Untuk pulsa <code>q = 100 W</code> selama <code>t = 10 s</code>, suhu hanya naik <code>ΔT = 100(1 − e^(−10/450)) = 2,2 °C</code>! Latihan: hitung <code>ΔT</code> pada <code>t = 450 s</code>. Jawaban: <code>63,2 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Model <em>lumped capacitance</em> berlaku saat <code>Bi &lt; 0,1</code>.</p>
<h4>Keterkaitan</h4><p>Menjelaskan konsep penyerapan lonjakan daya CPU Bab 14/C.</p>
<h4>Kesalahan umum</h4><p>Mendesain <em>heat sink</em> raksasa untuk motor <em>actuator</em> yang hanya bekerja <code>5 detik</code> tiap <code>10 menit</code>.</p>
</details>
<details>
<summary><h3>B. Kurva Impedansi Termal Transien <code>Z_θ,jc(t)</code> Datasheet</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membaca kurva log–log <code>Z_θ(t)</code> untuk memprediksi puncak suhu <em>junction</em> selama pulsa milidetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca kurva log–log <code>Z_θ(t)</code> untuk memprediksi puncak suhu <em>junction</em> selama pulsa milidetik.</p>
<h4>Poin bahasan</h4><p>Pada pulsa sangat singkat (<code>10 µs – 10 ms</code>), panas bahkan belum sempat keluar meninggalkan <em>die</em> silikon! Oleh karena itu, <strong><code>Z_θ,jc(t)</code></strong> jauh lebih kecil daripada resistansi tunak <code>R_θ,jc</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk pulsa berulang dengan <em>duty cycle</em> <code>D</code>: <code>T_j,peak = T_c + P_pulse · Z_θ(t_p, D)</code> (JEDEC, 2010).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan lebar pulsa <code>t_p</code> dan <em>duty cycle</em> <code>D = t_p / T_periode</code>. 2. Baca nilai <code>Z_θ</code> di kurva datasheet. 3. Hitung puncak <code>T_j</code> untuk memastikan tidak melampaui rating absolut.</p>
<h4>Contoh &amp; latihan</h4><p>MOSFET (<code>R_θ,jc = 1,0 K/W</code>) menerima pulsa tunggal <code>t_p = 1 ms</code> di mana datasheet menunjukkan <code>Z_θ = 0,12 K/W</code>. Ia sanggup menahan pulsa <code>500 W</code> dengan lonjakan hanya <code>ΔT = 60 °C</code>! Latihan: hitung <code>ΔT</code> jika pulsa berlangsung kontinu (steady). Jawaban: <code>500 °C</code> (terbakar seketika!).</p>
<h4>Batas Cakupan</h4><p>Khusus pulsa pendek; pada <code>t &gt; 1 s</code>, peran <em>heat sink</em> mulai dominan.</p>
<h4>Keterkaitan</h4><p>Melengkapi verifikasi rating MOSFET Bab 14/A.</p>
<h4>Kesalahan umum</h4><p>Mengira kemampuan pulsa tinggi berarti MOSFET mampu menahan daya yang sama secara kontinu.</p>
</details>
<details>
<summary><h3>C. Model Jaringan RC Termal (Cauer dan Foster)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami dua cara memodelkan jalur panas transien bertingkat (silikon → paket → <em>heat sink</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami dua cara memodelkan jalur panas transien bertingkat (silikon → paket → <em>heat sink</em>).</p>
<h4>Poin bahasan</h4><p>Model <strong>Foster</strong> berupa rangkaian RC seri hasil <em>curve fitting</em> kurva <code>Z_θ(t)</code> datasheet (mudah dihitung, tidak selalu mencerminkan titik fisik). Model <strong>Cauer</strong> berupa tangga RC ke <em>ground</em> yang mewakili massa termal tiap lapisan fisik.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap simpul memiliki konstanta waktu berbeda: <em>die</em> (<code>~ms</code>), paket (<code>~0,1–1 s</code>), <em>heat sink</em> (<code>~menit</code>) (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan model Foster untuk memprediksi <code>T_j(t)</code> dari satu paket tertutup. 2. Gunakan model Cauer saat menyambung model chip ke model <em>heat sink</em> eksternal.</p>
<h4>Contoh &amp; latihan</h4><p>Menyambung model Foster chip langsung ke <em>heat sink</em> eksternal memberi kesalahan transien; ubah dulu ke bentuk Cauer agar simpul <code>T_case</code> terwakili secara fisis. Latihan: sebutkan lapisan mana yang punya <code>τ</code> terbesar. Jawaban: <em>heat sink</em> (ratusan detik).</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual pemodelan rangkaian termal; simulasi SPICE rinci di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Diperdalam oleh metode numerik Buku 46.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan nilai <code>C_th</code> dari chip langsung ke nilai <code>R_θ</code> <em>heat sink</em> tanpa pemisahan lapisan.</p>
</details>
<details>
<summary><h3>D. Pemanfaatan <em>Phase Change Material</em> (PCM) Penyerap Pulsa</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan kalor laten lebur parafin/garam hidrat untuk meredam lonjakan suhu tanpa kipas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kalor laten lebur parafin/garam hidrat untuk meredam lonjakan suhu tanpa kipas.</p>
<h4>Poin bahasan</h4><p>Ketika daya berdenyut melampaui kapasitas pendingin alami sementara, kantong <strong>PCM</strong> meleleh pada suhu tetap (<code>50–65 °C</code>), menyerap ratusan joule per gram tanpa menaikkan suhu komponen secara tajam.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_serap = m_PCM · h_latent</code> (parafin memiliki <code>h_latent ≈ 180–220 kJ/kg</code>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung total energi pulsa berlebih <code>E = (P_peak − P_avg) · t_peak</code>. 2. Bagi <code>E</code> dengan <code>h_latent</code> untuk mendapatkan massa PCM. 3. Pastikan ada waktu jeda cukup agar PCM membeku kembali.</p>
<h4>Contoh &amp; latihan</h4><p>Pulsa berlebih <code>50 W</code> selama <code>2 menit</code> (<code>6000 J</code>) dapat diserap sempurna oleh hanya <code>m = 6000 / 200.000 = 30 gram</code> parafin pada suhu konstan <code>~55 °C</code>! Latihan: hitung massa PCM untuk menyerap <code>12.000 J</code>. Jawaban: <code>60 gram</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya bekerja untuk beban intermiten; tidak menolong beban tinggi kontinu 24/7.</p>
<h4>Keterkaitan</h4><p>Aplikasi transien kreatif bagi peralatan portabel/taktis.</p>
<h4>Kesalahan umum</h4><p>Memakai PCM untuk pendinginan beban penuh tanpa jeda sehingga seluruh PCM cair dan kehilangan fungsi.</p>
</details>
<details>
<summary><h3>E. Strategi Kendali Kipas dengan Histeresis</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memanfaatkan inersia termal <em>heat sink</em> untuk mencegah kipas hidup–mati berulang kali (<em>hunting</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan inersia termal <em>heat sink</em> untuk mencegah kipas hidup–mati berulang kali (<em>hunting</em>).</p>
<h4>Poin bahasan</h4><p>Karena suhu merambat lambat, pengatur kipas wajib memasang <strong>pita histeresis (<code>5–8 °C</code>)</strong>: misalnya menyalakan kipas di <code>65 °C</code> dan baru mematikannya kembali setelah suhu turun di bawah <code>57 °C</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Histeresis mencegah keausan bantalan kipas dan suara berisik naik-turun (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan ambang nyala <code>T_on</code>. 2. Setel ambang mati <code>T_off = T_on − 6 °C</code>. 3. Tambahkan <em>ramp</em> PWM bertahap untuk kenyamanan akustik.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>T_on = 65 °C</code> dan <code>T_off = 58 °C</code> (<code>7 °C</code> pita aman), kipas bekerja tenang selama beberapa menit lalu mati rapi tanpa berkedip-kedip setiap <code>2 detik</code>. Latihan: apa efek pita histeresis yang hanya <code>0,5 °C</code>? Jawaban: kipas langsung berosilasi nyala–mati.</p>
<h4>Batas Cakupan</h4><p>Menghubungkan termal transien dengan algoritma kendali kipas.</p>
<h4>Keterkaitan</h4><p>Sinergi Bab 8/D dan teori kendali.</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu nilai ambang suhu tunggal untuk menyalakan dan mematikan kipas.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Keandalan Akibat Panas (Thermal Reliability &amp; Electromigration)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa suhu berlebih merusak chip meski tidak terbakar seketika, termasuk konsep <em>electromigration</em> dan model Arrhenius.</p>
<details>
<summary><h3>A. Model Arrhenius dan Aturan &#x27;10 °C&#x27;</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung percepatan laju kegagalan semikonduktor dan kapasitor akibat kenaikan suhu operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung percepatan laju kegagalan semikonduktor dan kapasitor akibat kenaikan suhu operasi.</p>
<h4>Poin bahasan</h4><p>Sebagian besar mekanisme kerusakan kimia dan difusi mengikuti <strong>persamaan Arrhenius</strong>: laju kegagalan melonjak eksponensial terhadap suhu absolut <code>T (K)</code>. Secara kasar, tiap kenaikan <code>10 °C</code> memangkas umur komponen <strong><code>~50%</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>AF = exp[(E_a / k_B)(1/T_use − 1/T_stress)]</code>, dengan <code>k_B = 8,617×10⁻⁵ eV/K</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi suhu ke kelvin (<code>T = °C + 273,15</code>). 2. Masukkan energi aktivasi <code>E_a</code> (<code>~0,7 eV</code> untuk silikon umum). 3. Hitung faktor percepatan kegagalan <code>AF</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>E_a = 0,7 eV</code>, menaikkan suhu operasi dari <code>75 °C</code> (<code>348 K</code>) ke <code>95 °C</code> (<code>368 K</code>) menghasilkan <strong><code>AF ≈ 3,55×</code></strong>—laju kerusakan tiga setengah kali lebih cepat! Latihan: hitung <code>AF</code> kira-kira menggunakan aturan <code>10 °C</code> (<code>2^2</code>). Jawaban: <code>~4×</code> (sejalan).</p>
<h4>Batas Cakupan</h4><p>Pengantar keandalan fisika; statistika Weibull penuh dibahas di cabang Keandalan.</p>
<h4>Keterkaitan</h4><p>Menyokong alasan pemberian margin suhu Bab 1/C.</p>
<h4>Kesalahan umum</h4><p>Menjalankan chip terus-menerus tepat di batas <code>T_j,abs = 125 °C</code> dengan anggapan aman selama tidak langsung mati.</p>
</details>
<details>
<summary><h3>B. Mekanisme <em>Electromigration</em> — Pengantar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami bagaimana arus rapat tinggi plus suhu tinggi mendorong atom logam interkoneksi hingga jalur putus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana arus rapat tinggi plus suhu tinggi mendorong atom logam interkoneksi hingga jalur putus.</p>
<h4>Poin bahasan</h4><p><strong>Electromigration (EM)</strong> terjadi ketika &#x27;angin elektron&#x27; berkerapatan arus tinggi memindahkan atom tembaga/aluminium pada jalur sempit IC. Atom yang hilang membentuk <strong>rongga</strong> (<em>void</em>) penyebab sirkuit putus (<em>open</em>) dan tumpukannya memicu korsleting (<em>hillock</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Persamaan Black: <code>MTTF = A · J^(−n) · exp(E_a / (k_B T))</code> (umumnya <code>n ≈ 1,1–2</code>) (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan rapat arus <code>J</code> sesuai batas <em>layout</em> silikon. 2. Jaga suhu <code>T_j</code> serendah mungkin karena suku eksponensial amat dominan. 3. Pahami mengapa <em>overclocking</em> bertegangan tinggi mempercepat kematian chip.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>E_a = 0,7 eV</code>, menurunkan suhu <em>junction</em> hanya <code>15 °C</code> (dari <code>95 °C</code> ke <code>80 °C</code>) memperpanjang <code>MTTF</code> akibat <em>electromigration</em> lebih dari <strong><code>2,7×</code> lipat</strong>! Latihan: variabel mana yang paling mudah dikendalikan insinyur termal dalam persamaan Black? Jawaban: suhu <code>T</code>.</p>
<h4>Batas Cakupan</h4><p>Penjelasan sekilas fisik tingkat dasar; desain interkoneksi IC di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjelaskan dampak fisik kenaikan <code>T_j</code> pada prosesor modern.</p>
<h4>Kesalahan umum</h4><p>Mengira <em>electromigration</em> hanya dipicu oleh arus tanpa memperhitungkan peran suhu.</p>
</details>
<details>
<summary><h3>C. Kelelahan Solder Akibat Siklus Termal (<em>Thermal Cycling</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan retaknya bola solder BGA akibat perbedaan muai termal antara chip silikon dan papan PCB.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan retaknya bola solder BGA akibat perbedaan muai termal antara chip silikon dan papan PCB.</p>
<h4>Poin bahasan</h4><p>Silikon memiliki koefisien muai <code>CTE ≈ 2,6 ppm/K</code>, sedangkan PCB FR-4 <code>CTE ≈ 15–18 ppm/K</code>. Setiap kali perangkat memanas dan mendingin (<code>ΔT_cycle</code>), sambungan solder menerima regangan geser berulang hingga akhirnya retak lelah (<em>solder fatigue</em>).</p>
<h4>Definisi &amp; notasi</h4><p>Model Coffin–Manson yang disederhanakan: umur siklus <strong><code>N_f ∝ (ΔT_cycle)^(−q)</code></strong> (<code>q ≈ 1,9–2,5</code>) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Perkecil rentang ayunan suhu <code>ΔT_cycle</code> (misal jaga <code>T_j</code> lebih stabil). 2. Kurangi jumlah siklus <em>power-on/off</em> ekstrem. 3. Gunakan <em>underfill</em> pada BGA besar di lingkungan keras.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>q = 2</code>, memangkas ayunan suhu <code>ΔT_cycle</code> dari <code>80 °C</code> ke <code>40 °C</code> (faktor <code>0,5</code>) memperpanjang umur sambungan solder hingga <strong><code>4×</code> lipat</strong> (<code>0,5⁻² = 4</code>). Latihan: hitung kenaikan umur bila <code>ΔT_cycle</code> turun dari <code>60 °C</code> ke <code>30 °C</code>. Jawaban: <code>4×</code>.</p>
<h4>Batas Cakupan</h4><p>Tinjauan kualitatif–kuantitatif dasar; analisis tegangan mekanis FEA di cabang Konstruksi.</p>
<h4>Keterkaitan</h4><p>Menghubungkan stabilitas suhu Bab 15/E dengan keawetan mekanis.</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek suhu puncak tanpa peduli berapa besar ayunan suhu bolak-balik tiap hari.</p>
</details>
<details>
<summary><h3>D. Efek Degradasi Debu dan Kegagalan Kipas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali mengapa kipas hampir selalu menjadi komponen mekanis pertama yang gagal pada sistem pendingin aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali mengapa kipas hampir selalu menjadi komponen mekanis pertama yang gagal pada sistem pendingin aktif.</p>
<h4>Poin bahasan</h4><p>Umur bantalan kipas (<em>sleeve bearing</em> vs <em>ball bearing</em>) juga menurun tajam saat suhu udara masuk naik. Penumpukan debu di kisi sirip memperburuk <code>R_θ,sa</code> sekaligus meningkatkan beban bantalan kipas.</p>
<h4>Definisi &amp; notasi</h4><p>Bantalan <em>double ball bearing</em> dapat bertahan <code>&gt; 50.000 jam</code> pada <code>40 °C</code>, namun turun signifikan di <code>65 °C</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pasang filter debu yang mudah dibersihkan atau jadwal perawatan rutin. 2. Gunakan sinyal <em>tachometer</em> kipas untuk mendeteksi kipas macet lebih dini. 3. Terapkan desain <em>fail-safe</em> (<em>throttling</em>/<em>shutdown</em>) jika kipas mati.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas yang dirancang <code>L10 = 40.000 jam</code> pada <code>40 °C</code> turun menjadi sekitar <code>15.000 jam</code> jika terjebak di udara <code>65 °C</code>. Latihan: sebutkan keuntungan memasang kipas di sisi <em>intake</em> (udara segar) dibanding <em>exhaust</em> panas. Jawaban: kipas bekerja lebih dingin sehingga umurnya lebih panjang.</p>
<h4>Batas Cakupan</h4><p>Praktik keandalan operasional sistem aktif.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 8 (manajemen kipas).</p>
<h4>Kesalahan umum</h4><p>Merancang sistem tertutup tanpa alarm <em>tachometer</em> sehingga chip mati saat kipas macet.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Desain Termal untuk Umur Panjang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merangkum lima prinsip desain termal yang langsung memperpanjang keandalan produk di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum lima prinsip desain termal yang langsung memperpanjang keandalan produk di lapangan.</p>
<h4>Poin bahasan</h4><p>Lima kebiasaan terbaik: (1) targetkan <code>T_j</code> minimal <code>15–25 °C</code> di bawah batas absolut; (2) pakai margin <code>EOL</code> untuk TIM dan debu; (3) lindungi kapasitor elektrolit dari panas; (4) jaga udara keluar tidak memanaskan komponen hilir; dan (5) uji <em>steady-state</em> penuh di suhu ruang terburuk.</p>
<h4>Definisi &amp; notasi</h4><p>Kepatuhan lima poin ini mencegah mayoritas klaim garansi kegagalan termal (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Audit tiap komponen kritis terhadap batas <em>derating</em>. 2. Catat margin suhu terendah (<em>worst-case margin</em>). 3. Dokumentasikan dalam laporan desain.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah inverter industri yang diaudit dengan margin <code>20 °C</code> dan filter debu mudah lepas mencatat penurunan kegagalan lapangan tahunan dari <code>6%</code> menjadi <code>&lt; 0,8%</code>. Latihan: komponen mana yang wajib dicek selain silikon semikonduktor? Jawaban: kapasitor elektrolit, baterai, dan bantalan kipas.</p>
<h4>Batas Cakupan</h4><p>Rangkuman praktis keandalan termal.</p>
<h4>Keterkaitan</h4><p>Menyiapkan studi kasus terpadu Bab 17.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan desain ke produksi hanya berdasarkan uji meja terbuka <code>22 °C</code> tanpa margin.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus Terpadu: Perancangan Sistem Pendingin Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntun pembaca menyelesaikan dua perhitungan desain manajemen termal utuh dari spesifikasi daya hingga pemilihan komponen.</p>
<details>
<summary><h3>A. Studi Kasus 1: Pendingin MOSFET Inverter 200 W</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Merancang <em>heat sink</em> ekstrusi aluminium untuk 4 MOSFET paralel berdaya rugi total <code>60 W</code> di dalam panel industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang <em>heat sink</em> ekstrusi aluminium untuk 4 MOSFET paralel berdaya rugi total <code>60 W</code> di dalam panel industri.</p>
<h4>Poin bahasan</h4><p>Spesifikasi: <code>4</code> MOSFET (masing-masing <code>15 W</code>, <code>R_θ,jc = 0,8 K/W</code>), isolator <em>AlN pad</em> (<code>R_θ,cs = 0,35 K/W</code>), <code>T_j,design = 105 °C</code>, dan suhu udara dalam panel <code>T_a,lokal = 50 °C</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Perhitungan jalur tunggal menuju dasar <em>heat sink</em> bersama: <code>ΔT_sa = T_j − T_a − q_i (R_jc + R_cs)</code> (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung penurunan suhu pada satu MOSFET (<code>q_i = 15 W</code>). 2. Cari suhu dasar <em>heat sink</em> maksimum <code>T_s,max</code>. 3. Bagi <code>(T_s,max − T_a)</code> dengan total daya <code>60 W</code> untuk memperoleh <code>R_θ,sa,max</code>.</p>
<h4>Contoh &amp; latihan</h4><p><code>ΔT_jc+cs = 15 × (0,8 + 0,35) = 17,25 °C</code>. Maka <code>T_s,max = 105 − 17,25 = 87,75 °C</code>. Anggaran <em>heat sink</em> bersama: <code>R_θ,sa,max = (87,75 − 50) / 60 = 0,629 K/W</code>. Dengan margin debu <code>15%</code>, pilih <em>heat sink</em> katalog <strong><code>≤ 0,53 K/W</code></strong> (misal berkipas kecil <code>1,5 m/s</code>). Latihan: hitung <code>R_θ,sa,max</code> jika <code>T_a</code> naik ke <code>55 °C</code>. Jawaban: <code>0,546 K/W</code>.</p>
<h4>Batas Cakupan</h4><p>Asumsi <em>spreading</em> seragam pada basis tebal; jarak antar-MOSFET minimal <code>20 mm</code>.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 1, 2, 4, dan 14.</p>
<h4>Kesalahan umum</h4><p>Membagi <code>R_θ,jc</code> dengan <code>4</code> padahal daya totalnya pun <code>4×</code> (hasilnya sama hanya jika paralel simetris; lebih aman hitung per MOSFET dulu).</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Pendingin Lampu Sorot LED 80 W Luar Ruang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi <em>heat sink</em> konveksi alami beranodisasi untuk lampu taman IP66 di bawah iklim tropis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi <em>heat sink</em> konveksi alami beranodisasi untuk lampu taman IP66 di bawah iklim tropis.</p>
<h4>Poin bahasan</h4><p>Spesifikasi: <code>P_listrik = 80 W</code> (<code>η_WPE = 40%</code> → <code>P_panas = 48 W</code>), MCPCB (<code>R = 0,2 K/W</code> total), <code>T_s,max = 80 °C</code> (demi L70 <code>&gt; 50.000 jam</code>), <code>T_a = 40 °C</code> siang/sore.</p>
<h4>Definisi &amp; notasi</h4><p>Masukkan faktor kotoran debu <code>20%</code> untuk aplikasi luar ruang (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>P_panas</code>. 2. Hitung <code>R_θ,sa,max</code> sebelum dan sesudah margin debu <code>20%</code>. 3. Verifikasi apakah sirip anodisasi vertikal mampu mencapainya tanpa kipas.</p>
<h4>Contoh &amp; latihan</h4><p><code>T_hs,max = 80 − 48(0,2) = 70,4 °C</code>. <code>R_θ,sa,max = (70,4 − 40) / 48 = 0,633 K/W</code>. Dengan margin debu <code>20%</code>, butuh katalog bersih <strong><code>≤ 0,51 K/W</code></strong> (misal <em>heat sink</em> aluminium anodisasi berdiameter <code>200 mm</code>, sirip terbuka <code>10 mm</code>). Latihan: hitung suhu <code>T_s</code> jika <em>heat sink</em> dipilih <code>0,50 K/W</code> dalam kondisi bersih. Jawaban: <code>73,6 °C</code>.</p>
<h4>Batas Cakupan</h4><p>Pengabaian radiasi surya langsung bila lampu menyala hanya pada malam hari.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 3, 4, 10, dan 13.</p>
<h4>Kesalahan umum</h4><p>Mendesain lampu malam dengan mengasumsikan <code>T_a = 20 °C</code> padahal kotak dipasang di kota tropis panas.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Validasi Prototipe &amp; Revisi Baffle</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana uji suhu laboratorium menemukan <em>airflow bypass</em> dan menyelamatkan desain tanpa mengganti <em>heat sink</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana uji suhu laboratorium menemukan <em>airflow bypass</em> dan menyelamatkan desain tanpa mengganti <em>heat sink</em>.</p>
<h4>Poin bahasan</h4><p>Sebuah prototipe catu daya <code>150 W</code> mencatat suhu MOSFET <code>118 °C</code> (<code>+13 °C</code> di atas target <code>105 °C</code>) saat diuji dalam casing tertutup, meski hitungan katalog <em>heat sink</em> seharusnya cukup.</p>
<h4>Definisi &amp; notasi</h4><p>Pengukuran anemometer kawat panas di antara sirip mengungkapkan kecepatan aktual hanya <code>0,4 m/s</code>, bukan <code>1,5 m/s</code> (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lakukan uji <em>thermal soak</em> dan catat <code>T_s</code> aktual. 2. Ukur kecepatan udara di celah sirip. 3. Tambahkan <em>baffle</em> plastik murah untuk menutup celah <code>15 mm</code> di atas sirip.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah <em>baffle</em> dipasang, kecepatan udara antar-sirip naik dari <code>0,4</code> menjadi <code>1,4 m/s</code>, <code>R_θ,sa</code> turun dari <code>0,95</code> ke <code>0,56 K/W</code>, dan suhu MOSFET turun drastis ke <strong><code>96 °C</code></strong> (<code>−22 °C</code>!). Latihan: berapa biaya perbaikan <em>baffle</em> dibanding mengganti ke <em>heat sink</em> tembaga? Jawaban: jauh lebih murah dan lebih ringan.</p>
<h4>Batas Cakupan</h4><p>Pembelajaran diagnostik praktis dari pengujian.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 8/E dan Bab 12.</p>
<h4>Kesalahan umum</h4><p>Langsung mengganti kipas dan <em>heat sink</em> lebih mahal sebelum menyelidiki jalur aliran udara nyata.</p>
</details>
<details>
<summary><h3>D. Audit Sensitivitas terhadap Perubahan <code>R_θ,cs</code> (TIM)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan dampak penebalan pasta termal atau kesalahan pemasangan klem pada kedua studi kasus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan dampak penebalan pasta termal atau kesalahan pemasangan klem pada kedua studi kasus.</p>
<h4>Poin bahasan</h4><p>Dengan melakukan uji sensitivitas sederhana (<code>±50%</code> pada <code>R_θ,cs</code>), desainer dapat mengetahui apakah antarmuka TIM merupakan titik paling rentan terhadap variasi perakitan pabrik.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΔT_sens = q · ΔR_θ,cs</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kenaikan suhu bila <code>R_θ,cs</code> memburuk <code>50%</code> akibat aplikasi pasta tidak merata. 2. Bandingkan dengan sisa margin suhu desain.</p>
<h4>Contoh &amp; latihan</h4><p>Pada MOSFET <code>15 W</code> dengan <code>R_θ,cs = 0,35 K/W</code>, kenaikan <code>50%</code> (<code>+0,175 K/W</code>) hanya menaikkan <code>T_j</code> sebesar <code>+2,6 °C</code>. Namun pada CPU <code>150 W</code> dengan <code>R_θ,cs = 0,15 K/W</code>, kenaikan <code>50%</code> langsung melompatkan <code>T_j</code> sebesar <strong><code>+11,3 °C</code></strong>. Latihan: komponen mana yang lebih butuh kendali ketat proses oles TIM? Jawaban: CPU berdaya tinggi.</p>
<h4>Batas Cakupan</h4><p>Metode evaluasi risiko manufaktur dasar.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 2/D dengan kendali mutu produksi.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan toleransi perakitan pasta termal pada produksi massal.</p>
</details>
<details>
<summary><h3>E. Skrip Ringkas Kalkulator Anggaran Termal Python</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengotomasi seluruh perhitungan <code>R_θ,ja</code>, <code>R_θ,sa,max</code>, <code>ΔT_air</code>, dan margin keamanan dalam satu fungsi Python.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengotomasi seluruh perhitungan <code>R_θ,ja</code>, <code>R_θ,sa,max</code>, <code>ΔT_air</code>, dan margin keamanan dalam satu fungsi Python.</p>
<h4>Poin bahasan</h4><p>Skrip singkat menerima <code>q</code>, <code>T_j_max</code>, <code>T_a</code>, <code>R_jc</code>, <code>R_cs</code>, serta faktor margin, lalu otomatis menghitung <code>R_sa_max</code>, suhu <em>case</em>, suhu <em>heat sink</em>, dan kebutuhan debit udara casing.</p>
<h4>Definisi &amp; notasi</h4><p>Otomasi ini memastikan tidak ada kesalahan satuan atau penjumlahan seri/paralel (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan input komponen dan batas lingkungan. 2. Jalankan perhitungan <code>R_sa_max</code> dengan margin <code>15%</code>. 3. Tambahkan asersi <code>assert R_sa_max &gt; 0</code> (jika gagal, sistem mustahil didinginkan pasif/udara pada batas itu).</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>q = 200 W</code>, <code>T_j = 100 °C</code>, <code>T_a = 50 °C</code>, <code>R_jc = 0,3 K/W</code>, <code>R_cs = 0,1 K/W</code>, skrip langsung memicu <code>assert</code> karena <code>(50/200) − 0,4 = −0,15 K/W &lt; 0</code>—membuktikan mustahil meski <em>heat sink</em> ideal <code>0 K/W</code>! Latihan: berapa <code>T_a</code> maksimum agar <code>R_sa_max &gt; 0</code>? Jawaban: <code>&lt; 20 °C</code> (atau wajib paralel chip).</p>
<h4>Batas Cakupan</h4><p>Alat bantu komputasi ringan untuk insinyur desain.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh rumus Buku 47.</p>
<h4>Kesalahan umum</h4><p>Mencoba mencari <em>heat sink</em> lebih besar ketika anggaran <code>R_sa_max</code> sebenarnya sudah bernilai negatif.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Kesalahan Klasik, dan Peta Jalan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum kerangka keputusan pendinginan elektronik dan menautkan pembaca menuju studi kasus termal skala besar (Buku 48).</p>
<details>
<summary><h3>A. Matriks Keputusan Teknologi Pendinginan Elektronik</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memilih cepat antara PCB tembaga, ekstrusi alami, ekstrusi berkipas, <em>heat pipe</em>/VC, dan <em>liquid cooling</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih cepat antara PCB tembaga, ekstrusi alami, ekstrusi berkipas, <em>heat pipe</em>/VC, dan <em>liquid cooling</em>.</p>
<h4>Poin bahasan</h4><p>Pemetaan ringkas: <code>&lt; 3 W</code> → <strong>PCB tembaga + via</strong>; <code>3–25 W</code> (<code>&lt; 15 W/cm²</code>) → <strong>ekstrusi alami</strong>; <code>25–150 W</code> → <strong>ekstrusi/skived berkipas</strong>; <code>&gt; 40 W/cm²</code> atau ruang sempit → <strong>heat pipe/VC</strong>; <code>&gt; 100 W/cm²</code> atau daya ratusan watt kompak → <strong>liquid cooling</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu pilih teknologi paling sederhana dan paling pasif yang masih lulus margin suhu <code>EOL</code> (Sergent &amp; Krum, 1998).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung daya <code>q</code> dan fluks <code>q&#x27;&#x27;</code>. 2. Cek batas ruang mekanis dan kebisingan. 3. Pilih arsitektur paling sederhana yang lulus <code>R_θ,sa,max</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Power supply LED <code>30 W</code> di luar ruang cocok memakai boks aluminium anodisasi pasif; sedangkan CPU <em>workstation</em> <code>250 W</code> cocok memakai <em>tower heat pipe</em> ganda atau AIO <em>liquid cooler</em>. Latihan: pilih solusi awal untuk regulator linier <code>1,5 W</code>. Jawaban: <em>copper pour</em> PCB + <em>thermal vias</em>.</p>
<h4>Batas Cakupan</h4><p>Panduan seleksi awal menyeluruh.</p>
<h4>Keterkaitan</h4><p>Merangkum seluruh Bab 1–17.</p>
<h4>Kesalahan umum</h4><p>Langsung memilih kipas berisik atau <em>liquid cooling</em> mahal sebelum menguji solusi pasif sederhana.</p>
</details>
<details>
<summary><h3>B. Daftar Tujuh Kesalahan Manajemen Termal Teratas</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghindari tujuh jebakan yang paling sering menyebabkan perangkat elektronik gagal di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghindari tujuh jebakan yang paling sering menyebabkan perangkat elektronik gagal di lapangan.</p>
<h4>Poin bahasan</h4><p>Ketujuh kesalahan: (1) memakai <code>T_a = 25 °C</code> ruang luar; (2) mengoles pasta terlalu tebal; (3) melupakan <em>spreading resistance</em>; (4) mengabaikan <em>airflow bypass</em>; (5) memakai <code>CFM</code> udara bebas kipas; (6) salah emisivitas logam di kamera IR; dan (7) tidak menguji <em>thermal soak</em> penuh.</p>
<h4>Definisi &amp; notasi</h4><p>Audit tujuh poin ini wajib dilakukan sebelum tahap <em>design freeze</em> produk (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Periksa setiap angka asumsi input di laporan termal. 2. Konfirmasi langsung dengan termokopel AWG tipis + pita hitam IR. 3. Catat nilai <em>worst-case</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Menggabungkan kesalahan <code>T_a</code> (<code>−15 °C</code>) dan <em>bypass</em> (<code>+15 °C</code>) mudah menciptakan selisih <code>30 °C</code> antara simulasi optimistis dan produk nyata. Latihan: mana kesalahan paling sering terjadi saat mengukur suhu <em>heat sink</em> aluminium polos? Jawaban: salah pengaturan emisivitas kamera IR.</p>
<h4>Batas Cakupan</h4><p>Ringkasan pencegahan galat sistemik.</p>
<h4>Keterkaitan</h4><p>Konsolidasi catatan kesalahan Bab 1–17.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu kali pembacaan cepat kamera IR sudah cukup sebagai bukti kelulusan termal.</p>
</details>
<details>
<summary><h3>C. Batas Cakupan Buku 47 dan Hubungan dengan Buku Lain</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menegaskan batas cakupan terhadap cabang Kelistrikan dan buku tetangga di Cabang Konversi Energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan batas cakupan terhadap cabang Kelistrikan dan buku tetangga di Cabang Konversi Energi.</p>
<h4>Poin bahasan</h4><p>Buku 47 <strong>tidak</strong> membahas desain skematik/PCB sinyal (Cabang Elektronika, Bidang 04), pendinginan pusat data penuh, maupun analisis numerik konduksi 3D (Buku 46). Fokus penuhnya adalah <strong>manajemen termal tingkat komponen dan casing</strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Alur belajar terkait: Buku 42 (Penukar Panas) / Buku 46 (Konduksi Numerik) ↔ <strong>Buku 47 (Panas di Elektronik)</strong> → Buku 48 (Studi Kasus Termal Besar) (Cengel &amp; Ghajar, 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Rujuk Buku 46 saat membutuhkan peta suhu 3D dengan FDM/FEA. 2. Rujuk Buku 48 saat beralih ke radiator kendaraan dan <em>heat exchanger</em> pabrik.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengevaluasi distribusi suhu <em>hot spot</em> tak seragam di dalam <em>die</em> 16-inti, gunakan pendekatan kisi numerik Buku 46. Latihan: buku mana yang membahas radiator mobil dan <em>cooling tower</em>? Jawaban: <strong>Buku 48</strong>.</p>
<h4>Batas Cakupan</h4><p>Navigasi resmi seri Termofluida.</p>
<h4>Keterkaitan</h4><p>Transisi langsung menuju Buku 48.</p>
<h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah distribusi <em>hot spot</em> 3D kompleks hanya dengan rumus 1D.</p>
</details>
<details>
<summary><h3>D. Tren Pendinginan Elektronik Modern</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali arah teknologi masa depan seiring lonjakan daya chip AI dan kendaraan listrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali arah teknologi masa depan seiring lonjakan daya chip AI dan kendaraan listrik.</p>
<h4>Poin bahasan</h4><p>Peningkatan densitas daya hingga <code>&gt; 100 W/cm²</code> mendorong adopsi <strong>direct-to-chip liquid cooling</strong>, <strong>two-phase immersion cooling</strong>, serta material antarmuka <em>liquid metal</em> dan grafit sintetis ultra-tinggi.</p>
<h4>Definisi &amp; notasi</h4><p>Konsep dasar resistansi seri (<code>R_jc + R_cs + R_sa</code>) tetap menjadi tolok ukur universal bahkan pada teknologi mutakhir (Kraus et al., 2001).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi bottleneck terbesar (<code>R_jc</code>, <code>R_cs</code>, atau <code>R_sa</code>) pada teknologi baru. 2. Evaluasi apakah biaya dan kerumitan pemeliharaan sebanding dengan penurunan <code>ΔT</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada server AI <code>1000 W/chip</code>, udara paksa sudah kewalahan sehingga <em>cold plate</em> air langsung memangkas kebutuhan daya kipas fasilitas sekaligus menurunkan <code>T_j</code> puluhan derajat. Latihan: hambatan mana yang makin dominan ketika <code>R_sa</code> sudah sangat kecil? Jawaban: <code>R_jc</code> dan <code>R_cs</code> (antarmuka TIM).</p>
<h4>Batas Cakupan</h4><p>Wawasan singkat tren industri masa kini.</p>
<h4>Keterkaitan</h4><p>Menempatkan ilmu dasar Buku 47 dalam konteks masa depan.</p>
<h4>Kesalahan umum</h4><p>Mengira hukum Ohm termal sudah usang karena munculnya teknologi pendingin baru.</p>
</details>
<details>
<summary><h3>E. Proyek Akhir: Audit Termal Lengkap Perangkat Pilihan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengajak pembaca membuat satu laporan audit termal utuh untuk modul elektronik nyata (router, inverter, atau lampu LED).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengajak pembaca membuat satu laporan audit termal utuh untuk modul elektronik nyata (router, inverter, atau lampu LED).</p>
<h4>Poin bahasan</h4><p>Susun laporan 2–3 halaman berisi: daftar sumber panas &amp; daya, sketsa jalur termal seri/paralel, anggaran <code>R_θ,sa,max</code> dengan margin <code>15%</code>, seleksi kandidat <em>heat sink</em>/TIM, serta rencana verifikasi termokopel/IR <em>steady-state</em>.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan akhir memenuhi kriteria industri: margin <code>T_j ≥ 15 °C</code>, koreksi <code>EOL</code> TIM, dan validasi <code>assert R_sa_max &gt; 0</code> (Bergman et al., 2017).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kumpulkan datasheet komponen utama. 2. Susun tabel anggaran termal dan cek dengan skrip Python Bab 17/E. 3. Lakukan uji prototipe minimal hingga <code>ΔT &lt; 1 °C / 10 menit</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh target verifikasi proyek router <code>25 W</code> di boks plastik <code>T_a = 45 °C</code>: temukan <em>heat sink</em> internal atau <em>spreader</em> agar <code>T_j</code> SoC tetap di bawah <code>90 °C</code>. Latihan: sebutkan dua cara menurunkan <code>T_j</code> tanpa menambah kipas. Jawaban: perluas tuangan tembaga/pad ke boks logam atau pakai aluminium anodisasi vertikal.</p>
<h4>Batas Cakupan</h4><p>Evaluasi pencapaian akhir buku.</p>
<h4>Keterkaitan</h4><p>Menutup tuntas Blueprint Buku 47.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan rancangan proyek akhir tanpa mencantumkan asumsi suhu lingkungan <code>T_a,lokal</code>.</p>
</details>
</details>
