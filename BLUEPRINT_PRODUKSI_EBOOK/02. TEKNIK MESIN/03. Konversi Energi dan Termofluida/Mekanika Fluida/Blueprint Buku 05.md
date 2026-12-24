<h1>Momentum Aliran: Gaya pada Nozel, Turbin, dan Sudut Defleksi</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 03. Konversi Energi dan Termofluida | Kelompok Mekanika Fluida | Blueprint Buku 05 | Cakupan 18 bab, 92 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Persamaan momentum aliran: volume kendali dan Reynolds transport theorem tingkat pengantar; gaya pada fitting, nozel, dan belokan pipa; gaya pada baling-baling dan pelat (jet impingement); dasar aksi dorong (thrust) roket dan jet — pengantar; aplikasi pada turbin dan pelat deflektor; analisis jet pada pelton sekilas. TIDAK membahas detail mesin turbin dan kompresor (milik rumpun Turbin, Pompa, dan Kompresor), tidak membahas roket dan propulsi penuh (di luar cakupan seri ini), dan tidak membahas aerodinamika pesawat penuh (di luar cakupan seri ini).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>White (2016)</strong> — Frank M. White, <em>Fluid Mechanics</em>, Edisi ke-8, McGraw-Hill, 2016.</li>
<li><strong>Cengel &amp; Cimbala (2018)</strong> — Yunus A. Çengel dan John M. Cimbala, <em>Fluid Mechanics: Fundamentals and Applications</em>, Edisi ke-4, McGraw-Hill, 2018.</li>
<li><strong>Munson et al. (2013)</strong> — Bruce R. Munson, Alric P. Rothmayer, Theodore H. Okiishi, dan Wade W. Huebsch, <em>Fundamentals of Fluid Mechanics</em>, Edisi ke-7, Wiley, 2013.</li>
<li><strong>Fox et al. (2020)</strong> — Philip J. Pritchard, Robert W. Fox, Alan T. McDonald, dan John W. Mitchell, <em>Fox and McDonald's Introduction to Fluid Mechanics</em>, Edisi ke-10, Wiley, 2020.</li>
</ul>

<h2>Daftar Bab Buku 05</h2>

<details>
<summary><h2>Bab 1: Konsep Dasar Momentum Fluida dan Volume Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi perbedaan pendekatan sistem massa tetap dan volume kendali tetap untuk analisis gaya aliran.</p>
<details>
<summary><h3>A. Sistem Massa Tetap versus Volume Kendali</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membedakan sudut pandang Lagrangian (sistem) dan Eulerian (volume kendali) dalam menganalisis fluida mengalir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan sudut pandang Lagrangian (sistem) dan Eulerian (volume kendali) dalam menganalisis fluida mengalir.</p>
<h4>Poin bahasan</h4><p>Dalam mekanika benda tegar kita mengikuti massa tetap <code>m</code> (<em>system</em>). Pada aliran kontinu yang menembus pipa atau nozel, jauh lebih praktis menetapkan batas ruang imajiner (<strong>volume kendali</strong>, <em>control volume</em>, CV) dengan permukaan kendali (<em>control surface</em>, CS) tempat massa masuk dan keluar.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem: <code>m = konstan</code>; volume kendali: <code>dm_CV/dt = ṁ_in − ṁ_out</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi aliran masuk dan keluar. 2. Gambar batas CV memotong tepat di penampang aliran dan di titik gaya yang ingin dihitung. 3. Pastikan semua gaya luar pada CS tercakup.</p>
<h4>Contoh &amp; latihan</h4><p>Aliran air <code>Q = 0,02 m³/s</code> (<code>ρ = 1000 kg/m³</code>) menembus tangki steady → <code>ṁ_in = ṁ_out = 20 kg/s</code>. Latihan: hitung <code>ṁ</code> untuk minyak (<code>ρ = 850 kg/m³</code>) pada <code>Q = 0,04 m³/s</code>. Jawaban: <code>34 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep CV untuk persamaan momentum; tidak membahas penurunan termodinamika entropi.</p>
<h4>Keterkaitan</h4><p>Menyambung hukum kekekalan massa dan Bernoulli dari Buku 01–04.</p>
<h4>Kesalahan umum</h4><p>Menggambar CV yang hanya melingkupi separuh dinding nozel sehingga gaya reaksi baut terlewat.</p>
</details>
<details>
<summary><h3>B. Teorema Transpor Reynolds untuk Momentum Linier</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan bentuk integral persamaan momentum linier dari hukum kedua Newton melalui Teorema Transpor Reynolds (RTT).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan bentuk integral persamaan momentum linier dari hukum kedua Newton melalui Teorema Transpor Reynolds (RTT).</p>
<h4>Poin bahasan</h4><p>RTT menghubungkan laju perubahan momentum sistem <code>d(mV)/dt</code> dengan jumlah dua suku CV: laju penyimpanan momentum di dalam CV dan <strong>fluks momentum neto</strong> yang menembus permukaan kendali CS.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF = d/dt ∫_CV (ρ V) d∀ + ∫_CS (ρ V)(V_r · n̂) dA</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan sumbu koordinat <code>x, y, z</code>. 2. Evaluasi suku tak tunak bila aliran berubah terhadap waktu. 3. Evaluasi <code>ṁ·V</code> untuk tiap celah masuk (tanda negatif) dan keluar (tanda positif).</p>
<h4>Contoh &amp; latihan</h4><p>Pada kondisi steady satu masuk–satu keluar dengan kecepatan seragam: <code>ΣF = ṁ(V_out − V_in)</code>. Jika <code>ṁ = 10 kg/s</code>, <code>V_in = 2 m/s</code>, <code>V_out = 10 m/s</code> (sumbu <code>+x</code>), maka <code>ΣF_x = 10 × (10 − 2) = +80 N</code>. Latihan: hitung <code>ΣF_x</code> bila <code>V_out = 6 m/s</code>. Jawaban: <code>+40 N</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk CV tetap atau bergerak berkecepatan konstan; CV berakselerasi dibahas di Bab 12.</p>
<h4>Keterkaitan</h4><p>Menjadi rumus induk bagi seluruh Bab 2 hingga Bab 16.</p>
<h4>Kesalahan umum</h4><p>Menukar urutan vektor menjadi <code>V_in − V_out</code> sehingga tanda gaya reaksi menjadi terbalik.</p>
</details>
<details>
<summary><h3>C. Persamaan Momentum untuk Aliran Tunak (Steady)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyederhanakan persamaan RTT pada kondisi tunak dengan penampang aliran seragam satu dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyederhanakan persamaan RTT pada kondisi tunak dengan penampang aliran seragam satu dimensi.</p>
<h4>Poin bahasan</h4><p>Saat aliran tunak (<code>∂/∂t = 0</code>), suku integral volume CV lenyap. Seluruh gaya eksternal pada CV seimbang tepat dengan selisih laju aliran momentum keluar dikurangi masuk: <code>ΣF = Σ(ṁ_out V_out) − Σ(ṁ_in V_in)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF_x = Σ(β ṁ V_x)_out − Σ(β ṁ V_x)_in</code> dengan <code>β</code> faktor koreksi fluks momentum (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Verifikasi kondisi tunak. 2. Hitung <code>ṁ = ρ A V</code> pada setiap lubang. 3. Proyeksikan vektor kecepatan ke sumbu <code>x</code> dan <code>y</code> dengan tanda sesuai arah koordinat.</p>
<h4>Contoh &amp; latihan</h4><p>Air (<code>ṁ = 5 kg/s</code>) masuk mendatar <code>+x</code> dengan <code>V_in = 4 m/s</code> dan keluar tegak lurus <code>+y</code> dengan <code>V_out = 4 m/s</code>: <code>ΣF_x = 0 − 5(4) = −20 N</code>, <code>ΣF_y = 5(4) − 0 = +20 N</code>. Latihan: hitung resultan gaya neto. Jawaban: <code>28,3 N</code>.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada profil kecepatan rata-rata <code>β ≈ 1</code>; koreksi <code>β</code> dibahas khusus di subbab berikut.</p>
<h4>Keterkaitan</h4><p>Dasar langsung perhitungan gaya fitting dan belokan Bab 3–4.</p>
<h4>Kesalahan umum</h4><p>Memasukkan nilai laju <code>|V|</code> tanpa memproyeksikan tanda <code>+</code> atau <code>−</code> terhadap sumbu acuan.</p>
</details>
<details>
<summary><h3>D. Faktor Koreksi Fluks Momentum (β)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengoreksi galat penggunaan kecepatan rata-rata ketika profil kecepatan pipa bersifat laminar parabolik atau turbulen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengoreksi galat penggunaan kecepatan rata-rata ketika profil kecepatan pipa bersifat laminar parabolik atau turbulen.</p>
<h4>Poin bahasan</h4><p>Karena momentum berbanding lurus dengan <code>V²</code>, integral rata-rata <code>∫ V² dA</code> selalu lebih besar dari <code>V_avg² · A</code>. <strong>Faktor koreksi <code>β</code></strong> menampung selisih tersebut agar persamaan satu dimensi tetap eksak.</p>
<h4>Definisi &amp; notasi</h4><p><code>β = (1 / A) ∫ (u / V_avg)² dA</code>; nilai baku: <strong><code>β = 4/3 ≈ 1,333</code></strong> (laminar pipa) dan <strong><code>β ≈ 1,01–1,04</code></strong> (turbulen) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek rezim aliran menggunakan bilangan Reynolds. 2. Pilih <code>β = 4/3</code> untuk laminar penuh atau <code>β ≈ 1,02</code> untuk turbulen penuh. 3. Kalikan tiap suku <code>ṁ V</code> dengan <code>β</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Aliran laminar <code>ṁ = 2 kg/s</code>, <code>V_avg = 3 m/s</code>: tanpa koreksi <code>ṁV = 6 N</code>, dengan <code>β = 4/3</code> menjadi <code>(4/3) × 6 = 8 N</code> (galat 25% bila diabaikan). Latihan: hitung galat persen bila profil turbulen <code>β = 1,02</code> diaproksimasi <code>1,0</code>. Jawaban: <code>1,96%</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk aliran dalam pipa berprofil simetri; perhitungan profil kecepatan detail dibahas di Buku 07.</p>
<h4>Keterkaitan</h4><p>Melengkapi keakuratan persamaan momentum tunak pada aliran viskos.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <code>β = 4/3</code> untuk aliran air berkecepatan tinggi di pipa turbulen.</p>
</details>
<details>
<summary><h3>E. Klasifikasi Gaya Eksternal pada Permukaan Kendali</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengidentifikasi dengan tepat gaya badan dan gaya permukaan yang muncul pada ruas kiri persamaan momentum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi dengan tepat gaya badan dan gaya permukaan yang muncul pada ruas kiri persamaan momentum.</p>
<h4>Poin bahasan</h4><p>Ruas kiri <code>ΣF</code> mencakup <strong>gaya badan</strong> (berat fluida <code>W = m_CV g</code> di dalam CV) dan <strong>gaya permukaan</strong>: gaya tekanan terukur (<code>p_g A</code>) pada bukaan aliran serta gaya reaksi dinding/baut (<code>R_x, R_y</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF = F_tekanan + F_reaksi + W_CV</code>, dengan tekanan atmosfer <code>p_atm</code> dikurangkan di seluruh CS agar saling meniadakan (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gunakan tekanan <em>gauge</em> di seluruh penampang potong. 2. Gambar vektor <code>p_g A</code> selalu <strong>menekan masuk</strong> ke dalam CV. 3. Tambahkan berat fluida <code>W</code> bila sumbu vertikal aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel mendatar memotong udara bebas: <code>p_1,g = 200 kPa</code> pada <code>A_1 = 0,01 m²</code> → gaya tekan masuk <code>F_p1 = 2000 N</code>; di keluaran bebas <code>p_2,g = 0</code> → <code>F_p2 = 0 N</code>. Latihan: hitung <code>F_p1</code> jika <code>p_1,g = 350 kPa</code> dan <code>A_1 = 0,02 m²</code>. Jawaban: <code>7000 N</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada komponen gaya pada fluida; gaya yang bekerja pada struktur adalah lawan tanda (<code>−R</code>).</p>
<h4>Keterkaitan</h4><p>Mendasari analisis angkur dan baut flensa pada Bab 2–4.</p>
<h4>Kesalahan umum</h4><p>Memakai tekanan absolut pada bukaan masuk sementara melupakan tekanan atmosfer di luar dinding pipa.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Aliran Lurus dan Gaya pada Reduser serta Ekspansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan momentum satu dimensi untuk menghitung gaya aksial pada pipa lurus, penyempitan (reduser), dan pelebaran mendadak.</p>
<details>
<summary><h3>A. Gaya Aksial pada Pipa Lurus Horisontal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung gaya gesek dinding yang menahan tekanan jatuh di sepanjang pipa lurus berpenampang konstan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya gesek dinding yang menahan tekanan jatuh di sepanjang pipa lurus berpenampang konstan.</p>
<h4>Poin bahasan</h4><p>Pada pipa lurus berdiameter tetap (<code>V_1 = V_2</code>), perubahan momentum bernilai nol. Akibatnya, penurunan tekanan akibat gesekan sepanjang pipa <code>L</code> tepat diimbangi oleh gaya geser dinding terhadap fluida.</p>
<h4>Definisi &amp; notasi</h4><p><code>(p_1 − p_2) A = τ_w · π D L</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan CV di dalam dinding pipa sepanjang <code>L</code>. 2. Karena <code>V_1 = V_2</code>, set <code>ΣF_x = 0</code>. 3. Selesaikan gaya dinding <code>F_dinding = (p_1 − p_2) A</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>D = 0,1 m</code> (<code>A = 0,007854 m²</code>), <code>L = 10 m</code>, <code>Δp = 50 kPa</code>: gaya geser total <code>F_geser = 50000 × 0,007854 = 392,7 N</code>, sehingga <code>τ_w = 392,7 / (π × 0,1 × 10) = 125 Pa</code>. Latihan: hitung <code>τ_w</code> bila <code>Δp = 20 kPa</code>. Jawaban: <code>50 Pa</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus pipa berdiameter tetap; perubahan diameter dibahas di subbab berikutnya.</p>
<h4>Keterkaitan</h4><p>Jembatan awal menuju faktor gesekan Darcy pada Buku 07.</p>
<h4>Kesalahan umum</h4><p>Menambahkan gaya tekanan keluar mengarah ke kanan padahal tekanan selalu menekan masuk ke CV.</p>
</details>
<details>
<summary><h3>B. Gaya pada Reduser Pipa Konvergen</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan gaya tarik atau tekan pada baut flensa penghubung ketika diameter pipa mengecil dari <code>D_1</code> ke <code>D_2</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gaya tarik atau tekan pada baut flensa penghubung ketika diameter pipa mengecil dari <code>D_1</code> ke <code>D_2</code>.</p>
<h4>Poin bahasan</h4><p>Pada reduser, kecepatan naik (<code>V_2 &gt; V_1</code>) sehingga suku fluks momentum positif dan tekanan statis turun (Bernoulli). Gaya angkur <code>R_x</code> diperlukan agar sambungan flensa tidak terlepas.</p>
<h4>Definisi &amp; notasi</h4><p><code>p_1 A_1 − p_2 A_2 + R_x = ṁ(V_2 − V_1)</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cari <code>V_1, V_2</code> dari kontinuitas <code>Q = A_1 V_1 = A_2 V_2</code>. 2. Hitung <code>p_2</code> lewat persamaan Bernoulli bila belum diketahui. 3. Selesaikan <code>R_x</code> (gaya fluida oleh reduser); gaya pada reduser = <code>−R_x</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>Q = 0,05 m³/s</code> masuk <code>A_1 = 0,02 m²</code> (<code>V_1 = 2,5 m/s</code>, <code>p_1 = 150 kPa</code>) ke <code>A_2 = 0,01 m²</code> (<code>V_2 = 5 m/s</code>, <code>p_2 = 140,6 kPa</code>): <code>R_x = 50(5 − 2,5) − (3000 − 1406) = −1469 N</code> (ke kiri pada fluida; fluida mendorong reduser <strong><code>+1469 N</code> ke kanan</strong>). Latihan: hitung gaya bila <code>Q = 0</code> statis. Jawaban: <code>1500 N</code> ke kanan (asumsi <code>p_1 = p_2 = 150 kPa</code>).</p>
<h4>Batas Cakupan</h4><p>Mengabaikan gesekan lokal minor pada dinding kerucut pendek.</p>
<h4>Keterkaitan</h4><p>Diperluas untuk nozel yang membuang ke atmosfer pada Bab 3.</p>
<h4>Kesalahan umum</h4><p>Salah menafsirkan arah <code>R_x</code>: gaya pada fluida selalu berlawanan dengan gaya pada sambungan pipa.</p>
</details>
<details>
<summary><h3>C. Analisis Pelebaran Mendadak (Persamaan Borda–Carnot)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan kehilangan energi akibat ekspansi mendadak dengan menggabungkan persamaan momentum dan energi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan kehilangan energi akibat ekspansi mendadak dengan menggabungkan persamaan momentum dan energi.</p>
<h4>Poin bahasan</h4><p>Berbeda dari reduser halus, pelebaran mendadak memicu pusaran separasi yang mendisipasi energi sehingga Bernoulli ideal gagal. Namun, persamaan momentum pada CV tepat di hilir lompatan tetap berlaku akurat.</p>
<h4>Definisi &amp; notasi</h4><p><code>h_L = (V_1 − V_2)² / (2g) = [1 − (A_1 / A_2)]² · V_1² / (2g)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Asumsikan tekanan pada bidang bahu annular sama dengan <code>p_1</code>. 2. Terapkan momentum antara bagian 1 dan 2: <code>(p_1 − p_2) A_2 = ṁ(V_2 − V_1)</code>. 3. Bandingkan dengan Bernoulli untuk mendapatkan <code>h_L</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air mengalir dari <code>D_1 = 0,1 m</code> (<code>V_1 = 4 m/s</code>) ke <code>D_2 = 0,2 m</code> (<code>V_2 = 1 m/s</code>, rasio luas <code>A_1/A_2 = 0,25</code>): <code>h_L = (4 − 1)² / (2 × 9,81) = 0,459 m</code>. Latihan: hitung <code>h_L</code> bila <code>D_2</code> menjadi sangat besar (tangki). Jawaban: <code>0,815 m</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penurunan momentum untuk ekspansi; katalog lengkap rugi minor ada di Buku 08.</p>
<h4>Keterkaitan</h4><p>Contoh klasik sinergi momentum dan energi.</p>
<h4>Kesalahan umum</h4><p>Menerapkan persamaan Bernoulli ideal tanpa suku <code>h_L</code> untuk menghitung <code>p_2</code> pada ekspansi mendadak.</p>
</details>
<details>
<summary><h3>D. Gaya Reaksi pada Pelat Penutup Ujung Pipa</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung beban hidrostatik dan dinamis saat ujung pipa tertutup atau mengalami penutupan katup mendadak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung beban hidrostatik dan dinamis saat ujung pipa tertutup atau mengalami penutupan katup mendadak.</p>
<h4>Poin bahasan</h4><p>Apabila aliran dihentikan seluruhnya pada ujung buntu, tekanan total bertambah mendekati tekanan stagnasi. Gaya yang harus ditahan baut penutup mencakup tekanan statis plus momentum masuk yang terhenti.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_baut = p_1 A_1 + ṁ V_1</code> (arah aliran dihentikan total <code>V_2 = 0</code>) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan tekanan operasi <code>p_1</code> sebelum ujung pipa. 2. Jumlahkan gaya tekanan <code>p_1 A_1</code> dan fluks momentum <code>ṁ V_1</code>. 3. Tambahkan faktor keamanan desain baut.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>D = 0,15 m</code> (<code>A = 0,01767 m²</code>) menahan air <code>p_1 = 200 kPa</code> yang terhenti dari <code>V_1 = 3 m/s</code> (<code>ṁ = 53,0 kg/s</code>): <code>F = 3534 + 53,0 × 3 = 3693 N</code>. Latihan: hitung persentase kontribusi momentum terhadap gaya total. Jawaban: <code>4,3%</code>.</p>
<h4>Batas Cakupan</h4><p>Kondisi kuasi-statik; gelombang kejut transien <em>water hammer</em> berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis gaya pada blok angkur Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menghitung kekuatan baut hanya dari tekanan statis tanpa mempertimbangkan lonjakan dinamis.</p>
</details>
<details>
<summary><h3>E. Keseimbangan Gaya pada Katup Sebagian Tertutup</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan gaya aksial neto yang diderita badan katup saat mencekik aliran pipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gaya aksial neto yang diderita badan katup saat mencekik aliran pipa.</p>
<h4>Poin bahasan</h4><p>Katup yang dicekik menciptakan penurunan tekanan besar (<code>Δp</code>) akibat rugi energi gesek dan turbulensi. Karena luas masuk dan keluar sama (<code>V_1 = V_2</code>), gaya pada badan katup sepenuhnya sebanding dengan <code>Δp · A</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_katup = (p_1 − p_2) A</code> searah aliran (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur tekanan hulu <code>p_1</code> dan hilir <code>p_2</code> katup. 2. Kalikan <code>Δp</code> dengan luas penampang dalam pipa. 3. Rancang tumpuan pipa untuk menahan gaya dorong tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Katup pada pipa <code>D = 0,2 m</code> (<code>A = 0,03142 m²</code>) mengalami <code>p_1 = 400 kPa</code> dan <code>p_2 = 120 kPa</code>: <code>F_katup = 280000 × 0,03142 = 8796 N</code>. Latihan: hitung <code>F_katup</code> saat katup terbuka penuh dengan <code>Δp = 5 kPa</code>. Jawaban: <code>157 N</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk katup berpenampang masuk dan keluar sama; efek kavitasi dibahas terpisah.</p>
<h4>Keterkaitan</h4><p>Menghubungkan penurunan tekanan katup dengan gaya struktural.</p>
<h4>Kesalahan umum</h4><p>Mengira gaya dorong katup kecil karena kecepatan rata-rata pipa masuk dan keluar sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Gaya pada Nozel dan Semburan Bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis nozel pemadam kebakaran, nozel turbin, dan nosel berujung bebas yang memancarkan fluida ke tekanan atmosfer.</p>
<details>
<summary><h3>A. Gaya Tarik atau Tekan Baut pada Nozel Mendatar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan apakah baut flensa nozel mengalami tegangan tarik (<em>tension</em>) atau tekan (<em>compression</em>) saat beroperasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah baut flensa nozel mengalami tegangan tarik (<em>tension</em>) atau tekan (<em>compression</em>) saat beroperasi.</p>
<h4>Poin bahasan</h4><p>Nozel mempercepat air menuju tekanan keluar nol (<em>gauge</em>). Persamaan momentum menunjukkan flensa nozel selalu mengalami <strong>gaya tarik ke depan</strong> searah pancaran karena <code>p_1 A_1</code> selalu melampaui <code>ṁ(V_2 − V_1)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_x = ṁ(V_2 − V_1) − p_1 A_1</code>; untuk <code>V_2 ≫ V_1</code> dan <code>p_1 = ρ(V_2² − V_1²)/2</code>, baut selalu tertarik menahan nozel agar tidak terpental ke belakang (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_1</code> dan <code>V_2</code> dari debit <code>Q</code>. 2. Hitung tekanan gauge hulu <code>p_1</code> dari Bernoulli. 3. Hitung gaya baut <code>R_x</code> berikut arah tariknya.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel pemadam <code>D_1 = 0,1 m</code> (<code>A_1 = 0,007854 m²</code>), <code>D_2 = 0,03 m</code> (<code>A_2 = 0,000707 m²</code>), <code>Q = 0,02 m³/s</code>: <code>V_1 = 2,55 m/s</code>, <code>V_2 = 28,3 m/s</code>, <code>p_1 = 397 kPa</code>. <code>R_x = 20(28,3 − 2,55) − 397000(0,007854) = −2603 N</code> (baut <strong>menahan ke kiri</strong> <code>2603 N</code>, terbebani tarik). Latihan: hitung gaya yang harus ditahan tangan pemadam jika <code>D_2 = 0,025 m</code>. Jawaban (pada debit tetap <code>Q = 0,02 m³/s</code>, <code>V_2 = 40,74 m/s</code>, <code>p_1 = 826,8 kPa</code>): <code>R_x = 20(40,74 − 2,55) − 826.800(0,007854) = −5730 N</code> (tarik <code>5730 N</code>).</p>
<h4>Batas Cakupan</h4><p>Fluida inkompresibel; nozel gas supersonik dibahas pada Buku 10–11.</p>
<h4>Keterkaitan</h4><p>Aplikasi langsung dari reduser Bab 2/B dengan <code>p_2,g = 0</code>.</p>
<h4>Kesalahan umum</h4><p>Mengira nozel hanya mendorong operator sebesar <code>ṁ V_2</code> padahal gaya tekan <code>p_1 A_1</code> jauh lebih besar.</p>
</details>
<details>
<summary><h3>B. Pengaruh Kehilangan Energi Internal Nozel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur koreksi gaya nozel ketika efisiensi atau koefisien kecepatan nozel <code>C_v &lt; 1</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur koreksi gaya nozel ketika efisiensi atau koefisien kecepatan nozel <code>C_v &lt; 1</code>.</p>
<h4>Poin bahasan</h4><p>Gesekan dinding nozel menurunkan kecepatan keluar aktual menjadi <code>V_2 = C_v √(2 p_1/ρ + V_1²)</code>. Dengan tekanan hulu <code>p_1</code> tetap, gesekan kecil justru sedikit memperkecil debit dan gaya pancar.</p>
<h4>Definisi &amp; notasi</h4><p>Koefisien kecepatan <code>C_v = V_2,aktual / V_2,ideal</code> (lazim <code>0,95–0,99</code> untuk nozel halus) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan ideal <code>V_2,id</code> via Bernoulli. 2. Kalikan dengan <code>C_v</code> untuk memperoleh <code>V_2,akt</code>. 3. Hitung ulang debit <code>Q = A_2 V_2,akt</code> dan gaya baut <code>R_x</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>p_1 = 400 kPa</code> (<code>V_1</code> kecil), <code>V_2,id = 28,28 m/s</code>. Dengan <code>C_v = 0,96</code>, <code>V_2,akt = 27,15 m/s</code> (penurunan kecepatan <code>4%</code>, penurunan fluks momentum sekitar <code>8%</code>). Latihan: hitung <code>V_2,akt</code> bila <code>C_v = 0,92</code>. Jawaban: <code>26,02 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup atomisasi tetesan akibat tegangan permukaan.</p>
<h4>Keterkaitan</h4><p>Menghubungkan idealisasi Bernoulli dengan performa nozel nyata.</p>
<h4>Kesalahan umum</h4><p>Melupakan bahwa perubahan <code>V_2</code> menurunkan baik suku <code>ṁ</code> maupun faktor <code>V_2</code> secara kuadratik.</p>
</details>
<details>
<summary><h3>C. Nozel Kemiringan Sudut Vertikal dan Efek Berat Fluida</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kedua komponen gaya reaksi (<code>R_x, R_y</code>) pada nozel yang mengarah miring ke atas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kedua komponen gaya reaksi (<code>R_x, R_y</code>) pada nozel yang mengarah miring ke atas.</p>
<h4>Poin bahasan</h4><p>Ketika sumbu pancaran membentuk sudut <code>θ</code> terhadap bidang datar, momentum keluar terurai ke sumbu <code>x</code> (<code>ṁ V_2 cos θ</code>) dan sumbu <code>y</code> (<code>ṁ V_2 sin θ</code>). Gaya angkat vertikal <code>R_y</code> turut dikoreksi oleh berat air <code>W_CV</code> di dalam kerucut nozel.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_x = ṁ(V_2 cos θ − V_1) − p_1 A_1</code>; <code>R_y = ṁ V_2 sin θ + W_CV</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Urai vektor kecepatan keluar ke komponen <code>x</code> dan <code>y</code>. 2. Tambahkan massa fluida dalam nozel <code>W_CV = ρ g ∀_CV</code>. 3. Hitung resultan gaya <code>R = √(R_x² + R_y²)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>ṁ = 15 kg/s</code>, <code>V_1 = 2 m/s</code>, <code>V_2 = 20 m/s</code>, sudut <code>θ = 30°</code>, <code>W_CV = 40 N</code>, <code>p_1 A_1 = 1500 N</code>: <code>R_x = 15(17,32 − 2) − 1500 = −1270 N</code>, <code>R_y = 15(10) + 40 = +190 N</code>. Latihan: hitung besar resultan <code>R</code>. Jawaban: <code>1284 N</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan hambatan udara terhadap semburan setelah keluar dari mulut nozel.</p>
<h4>Keterkaitan</h4><p>Menjembatani analisis 1D Bab 2 menuju belokan 2D Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menambahkan berat <code>W_CV</code> ke arah sumbu <code>+y</code> dengan tanda terbalik.</p>
</details>
<details>
<summary><h3>D. Daya Kinetik Semburan Bebas (Jet Power)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung daya mekanik yang terkandung di dalam aliran fluida berkecepatan tinggi keluar nozel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung daya mekanik yang terkandung di dalam aliran fluida berkecepatan tinggi keluar nozel.</p>
<h4>Poin bahasan</h4><p>Energi kinetik per satuan waktu yang dibawa semburan bebas disebut <strong>daya jet (<code>P_jet</code>)</strong>. Daya ini berbanding lurus dengan <code>V_2³</code>, sehingga sedikit peningkatan kecepatan melipatgandakan daya secara drastis.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_jet = ½ ṁ V_2² = ½ ρ A_2 V_2³</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan keluar <code>V_2</code> dari debit dan luas ujung nozel. 2. Hitung laju massa <code>ṁ = ρ A_2 V_2</code>. 3. Evaluasi <code>P_jet = ½ ṁ V_2²</code> dalam watt.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel <code>A_2 = 0,001 m²</code> memancarkan air pada <code>V_2 = 30 m/s</code> (<code>ṁ = 30 kg/s</code>): <code>P_jet = 0,5 × 30 × 900 = 13.500 W</code> (<code>13,5 kW</code>). Latihan: berapa <code>P_jet</code> jika <code>V_2</code> digandakan menjadi <code>60 m/s</code>? Jawaban: <code>108 kW</code> (<code>8×</code> lebih besar).</p>
<h4>Batas Cakupan</h4><p>Berlaku pada tekanan keluar atmosferik konstan; daya turbin penuh dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4><p>Dasar efisiensi konversi energi pada roda Pelton.</p>
<h4>Kesalahan umum</h4><p>Mengira daya jet hanya berbanding lurus dengan kuadrat kecepatan alih-alih pangkat tiga.</p>
</details>
<details>
<summary><h3>E. Nozel Berpengarah Ganda dan Pembagi Aliran</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis keseimbangan gaya pada sambungan T atau cabang Y yang membelah debit menjadi dua semburan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis keseimbangan gaya pada sambungan T atau cabang Y yang membelah debit menjadi dua semburan.</p>
<h4>Poin bahasan</h4><p>Persamaan momentum tetap berlaku langsung dengan menjumlahkan seluruh suku keluar: <code>ΣF = ṁ_2 V_2 + ṁ_3 V_3 − ṁ_1 V_1</code>. Pada konfigurasi simetris, komponen gaya lateral saling meniadakan.</p>
<h4>Definisi &amp; notasi</h4><p><code>ṁ_1 = ṁ_2 + ṁ_3</code>; <code>ΣF_y = ṁ_2 V_2 sin θ_2 − ṁ_3 V_3 sin θ_3</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Terapkan kekekalan massa untuk mencari pembagian <code>ṁ_2</code> dan <code>ṁ_3</code>. 2. Evaluasi suku <code>x</code> dan <code>y</code> untuk tiap cabang. 3. Periksa simetri gaya.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan Y simetris (<code>θ = ±45°</code>), <code>ṁ_1 = 20 kg/s</code> terbagi rata (<code>10 kg/s</code> tiap cabang) dengan <code>V_2 = V_3 = 15 m/s</code>, <code>V_1 = 5 m/s</code>: <code>ΣF_y = 0</code>, <code>ΣF_x = 2 × 10 × 15 cos 45° − 20 × 5 = +112,1 N</code> (dikurangi gaya tekan hulu <code>p_1 A_1</code>). Latihan: hitung <code>ΣF_y</code> jika debit cabang atas <code>12 kg/s</code> dan bawah <code>8 kg/s</code>. Jawaban: <code>+42,4 N</code>.</p>
<h4>Batas Cakupan</h4><p>Rasio pembagian debit ditentukan oleh geometri/tekanan cabang.</p>
<h4>Keterkaitan</h4><p>Memperluas penerapan volume kendali multi-keluaran.</p>
<h4>Kesalahan umum</h4><p>Lupa menjaga kekekalan massa ketika membagi laju aliran pada cabang tidak simetris.</p>
</details>
<details>
<summary><h3>F. Contoh Terpadu Desain Nozel dan Gaya Dudukan Tangan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyatukan perhitungan Bernoulli, debit, kecepatan keluar, dan gaya tarik baut pada satu kasus nozel industri lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan perhitungan Bernoulli, debit, kecepatan keluar, dan gaya tarik baut pada satu kasus nozel industri lengkap.</p>
<h4>Poin bahasan</h4><p>Perhitungan terpadu nozel dimulai dari penentuan luas ujung <code>A_2</code>, debit aktual <code>Q</code> dengan koefisien <code>C_v</code>, lalu tekanan gauge hulu <code>p_1</code> untuk akhirnya menghasilkan gaya reaksi flensa total.</p>
<h4>Definisi &amp; notasi</h4><p>Ketelitian tinggi memerlukan pemakaian faktor <code>C_v</code> baik pada kecepatan maupun gaya fluks momentum (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_2 = C_v √(2p_1/ρ + V_1²)</code>. 2. Hitung <code>ṁ = ρ A_2 V_2</code>. 3. Evaluasi <code>R_x = ṁ(V_2 − V_1) − p_1 A_1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel <code>D_1 = 0,08 m</code>, <code>D_2 = 0,025 m</code>, <code>p_1 = 350 kPa</code>, <code>C_v = 0,97</code>: <code>V_2 = 25,8 m/s</code>, <code>ṁ = 12,7 kg/s</code>, <code>V_1 = 2,52 m/s</code>, <code>R_x = 12,7(25,8 − 2,52) − 350000(0,00503) = −1465 N</code> (baut tertarik <code>1465 N</code>). Latihan: hitung gaya dorong keluar bila <code>C_v = 1,0</code>. Jawaban: naik sekitar <code>18 N</code>.</p>
<h4>Batas Cakupan</h4><p>Menutup analisis nozel inkompresibel; tidak mencakup efek kompresibilitas gas.</p>
<h4>Keterkaitan</h4><p>Sintesis subbab 3/A hingga 3/E.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>R_x</code> menggunakan kecepatan keluar <code>V_2</code> tanpa mengurangkan <code>V_1</code> pada suku momentum.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Gaya pada Belokan Pipa dan Blok Angkur</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis perubahan arah momentum pada belokan pipa 90° dan sudut sembarang untuk perencanaan blok beton penahan (thrust block).</p>
<details>
<summary><h3>A. Belokan Pipa Horizontal 90°</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan gaya reaksi <code>R_x</code> dan <code>R_y</code> pada siku pipa (<em>elbow</em>) mendatar yang membelokkan aliran tegak lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gaya reaksi <code>R_x</code> dan <code>R_y</code> pada siku pipa (<em>elbow</em>) mendatar yang membelokkan aliran tegak lurus.</p>
<h4>Poin bahasan</h4><p>Pada siku 90°, seluruh momentum masuk <code>ṁ V_1</code> di sumbu <code>+x</code> dihentikan dan digantikan oleh momentum keluar <code>ṁ V_2</code> di sumbu <code>+y</code>. Blok angkur harus menahan baik gaya momentum maupun gaya tekanan statis di kedua flensa.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_x = −p_1 A_1 − ṁ V_1</code>; <code>R_y = p_2 A_2 + ṁ V_2</code> (pada arah reaksi terhadap fluida) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar CV melingkupi siku dan fluida di dalamnya. 2. Masukkan <code>p_1 A_1</code> (<code>+x</code>) dan <code>p_2 A_2</code> (<code>−y</code>). 3. Selesaikan <code>R_x, R_y</code>, lalu balik tanda untuk gaya pada blok angkur.</p>
<h4>Contoh &amp; latihan</h4><p>Siku 90° berpenampang konstan <code>A = 0,02 m²</code>, <code>Q = 0,06 m³/s</code> (<code>V = 3 m/s</code>, <code>ṁ = 60 kg/s</code>), <code>p_1 = p_2 = 100 kPa</code>: <code>R_x = −2000 − 180 = −2180 N</code>, <code>R_y = 2000 + 180 = +2180 N</code> (fluida mendorong siku ke kanan-bawah sebesar <strong><code>3083 N</code></strong> pada sudut <code>−45°</code>). Latihan: hitung besar gaya total saat aliran dihentikan (<code>Q = 0</code>, <code>p = 100 kPa</code>). Jawaban: <code>2828 N</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus belokan bidang horizontal; efek gravitasi dibahas pada subbab 4/D.</p>
<h4>Keterkaitan</h4><p>Penerapan langsung untuk merancang penahan pipa air bersih dan pendingin.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan gaya tekan <code>p_1 A_1</code> dan <code>p_2 A_2</code> pada sambungan siku bertekanan tinggi.</p>
</details>
<details>
<summary><h3>B. Belokan Sudut Sembarang (Elbow θ)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan rumus gaya resultan untuk belokan berdiameter seragam dengan sudut defleksi <code>θ</code> sembarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan rumus gaya resultan untuk belokan berdiameter seragam dengan sudut defleksi <code>θ</code> sembarang.</p>
<h4>Poin bahasan</h4><p>Untuk belokan berdiameter tetap (<code>V_1 = V_2</code>, <code>p_1 ≈ p_2</code>), gaya resultan yang bekerja pada siku selalu mengarah tepat di garis bagi sudut luar dan bernilai sebanding dengan <code>2 sin(θ/2)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_siku = 2 (p A + ṁ V) sin(θ / 2)</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan sudut belokan <code>θ</code> (misal <code>45°</code>, <code>60°</code>, <code>120°</code>, atau <code>180°</code>). 2. Evaluasi faktor <code>2 sin(θ/2)</code>. 3. Kalikan dengan <code>(p A + ṁ V)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>p A + ṁ V = 5000 N</code>: sudut <code>45°</code> → <code>2 × 5000 × sin 22,5° = 3827 N</code>; sudut <code>90°</code> → <code>7071 N</code>; sudut <code>180°</code> (<em>U-bend</em>) → <code>10.000 N</code>. Latihan: hitung gaya pada belokan <code>60°</code>. Jawaban: <code>5000 N</code>.</p>
<h4>Batas Cakupan</h4><p>Mengasumsikan kerugian tekanan lokal sepanjang siku diabaikan.</p>
<h4>Keterkaitan</h4><p>Generalisasi rumus siku 90° Bab 4/A.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>sin θ</code> alih-alih <code>2 sin(θ/2)</code> sehingga pada belokan <code>180°</code> diperoleh gaya nol.</p>
</details>
<details>
<summary><h3>C. Belokan Berkurang Diameter (Reducing Elbow)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung gaya pada siku yang sekaligus menyempitkan penampang dari <code>D_1</code> ke <code>D_2</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya pada siku yang sekaligus menyempitkan penampang dari <code>D_1</code> ke <code>D_2</code>.</p>
<h4>Poin bahasan</h4><p>Pada <em>reducing elbow</em>, kecepatan keluar lebih tinggi dan tekanan statis keluar turun. Akibatnya, kedua persamaan sumbu <code>x</code> dan <code>y</code> harus dievaluasi terpisah dengan nilai <code>p_1, A_1, V_1</code> dan <code>p_2, A_2, V_2</code> masing-masing.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_x = ṁ(V_2 cos θ − V_1) − p_1 A_1 + p_2 A_2 cos θ</code>; <code>R_y = ṁ V_2 sin θ + p_2 A_2 sin θ</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_1</code> dan <code>V_2</code> dari debit <code>Q</code>. 2. Cari <code>p_2</code> melalui Bernoulli. 3. Substitusikan ke persamaan komponen <code>x</code> dan <code>y</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Siku 90° menyempit: <code>A_1 = 0,04 m²</code>, <code>A_2 = 0,01 m²</code>, <code>Q = 0,08 m³/s</code> (<code>V_1 = 2 m/s</code>, <code>V_2 = 8 m/s</code>), <code>p_1 = 150 kPa</code> → <code>p_2 = 120 kPa</code>: <code>R_x = −80(2) − 6000 = −6160 N</code>, <code>R_y = 80(8) + 1200 = +1840 N</code>. Latihan: hitung sudut arah dorong fluida pada siku. Jawaban: sekitar <code>−16,6°</code> dari <code>+x</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan kehilangan minor dalam lekukan pendek.</p>
<h4>Keterkaitan</h4><p>Menggabungkan reduser Bab 2/B dan belokan Bab 4/A.</p>
<h4>Kesalahan umum</h4><p>Menyamakan nilai <code>p_2</code> dengan <code>p_1</code> ketika kecepatan berubah empat kali lipat.</p>
</details>
<details>
<summary><h3>D. Belokan Vertikal dengan Koreksi Berat Fluida</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memasukkan gaya berat air di dalam pipa siku tegak ketika aliran berbelok dari horizontal ke vertikal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasukkan gaya berat air di dalam pipa siku tegak ketika aliran berbelok dari horizontal ke vertikal.</p>
<h4>Poin bahasan</h4><p>Pada instalasi pipa berdiameter besar (<code>D &gt; 0,5 m</code>), volume air di dalam belokan menyumbang beban vertikal ratusan hingga ribuan newton yang menambah gaya tekan ke bawah pada tumpuan beton.</p>
<h4>Definisi &amp; notasi</h4><p><code>R_y = ṁ V_2 + p_2 A_2 + W_CV</code>, dengan <code>W_CV = ρ g ∀_belokan</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung volume internal siku (<code>∀ ≈ A · L_busur</code>). 2. Hitung berat fluida <code>W_CV</code>. 3. Tambahkan <code>W_CV</code> pada komponen vertikal persamaan momentum.</p>
<h4>Contoh &amp; latihan</h4><p>Siku vertikal 90° naik (<code>D = 0,5 m</code>, <code>∀ = 0,15 m³</code>, <code>W_CV = 1472 N</code>), <code>ṁ V_2 + p_2 A_2 = 12.000 N</code>: reaksi vertikal yang menahan fluida menjadi <code>R_y = 13.472 N</code> ke atas (penopang menanggung <code>13,47 kN</code> ke bawah). Latihan: bagaimana perubahan <code>R_y</code> bila siku mengarah turun? Jawaban: tanda <code>ṁ V_2</code> berbalik arah.</p>
<h4>Batas Cakupan</h4><p>Berat struktur pipa baja dapat ditambahkan terpisah bila tidak masuk ke dalam CV fluida.</p>
<h4>Keterkaitan</h4><p>Melengkapi verifikasi struktur pipa pembangkit dan pompa.</p>
<h4>Kesalahan umum</h4><p>Melupakan <code>W_CV</code> pada belokan berdiameter besar sehingga pondasi dirancang kurang kuat.</p>
</details>
<details>
<summary><h3>E. Konsep Dasar Desain Blok Angkur (Thrust Block)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerjemahkan gaya resultan fluida menjadi dimensi massa beton penahan yang aman terhadap geser tanah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan gaya resultan fluida menjadi dimensi massa beton penahan yang aman terhadap geser tanah.</p>
<h4>Poin bahasan</h4><p>Blok beton angkur harus menahan gaya <code>F_siku</code> melalui kombinasi <strong>gesekan alas tanah</strong> (<code>μ N</code>) dan <strong>tekanan tanah pasif</strong>. Faktor keamanan minimum lazimnya <code>SF ≥ 1,5</code> hingga <code>2,0</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>SF = (μ · W_beton) / F_siku ≥ 1,5</code> (pendekatan dasar tanpa tekanan pasif samping) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya <code>F_siku</code> pada tekanan uji hidrostatik maksimum. 2. Bagi <code>F_siku</code> dengan koefisien gesek tanah <code>μ</code> lalu kalikan <code>SF</code>. 3. Tentukan volume beton dari <code>ρ_beton ≈ 2400 kg/m³</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Gaya horizontal <code>F_siku = 18 kN</code>, <code>μ = 0,5</code>, <code>SF = 1,5</code>: <code>W_beton = (1,5 × 18000) / 0,5 = 54.000 N</code> (<code>∀ ≈ 2,29 m³</code> beton). Latihan: hitung volume beton yang diperlukan bila tekanan pasif tanah memikul <code>8 kN</code> beban lateral (sisa beban gesekan alas = <code>10 kN</code>). Jawaban: <code>W_beton = (1,5 × 10.000)/0,5 = 30.000 N</code> → <code>1,27 m³</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan dasar mekanika fluida; rincian geoteknik dinding penahan berada di bidang Teknik Sipil.</p>
<h4>Keterkaitan</h4><p>Menutup aplikasi pipa Bab 2–4 menuju tumbukan jet bebas Bab 5.</p>
<h4>Kesalahan umum</h4><p>Mendesain blok angkur hanya memakai tekanan kerja normal tanpa memperhitungkan tekanan uji.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Tumbukan Jet Bebas pada Pelat Diam (Jet Impingement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis gaya impak yang ditimbulkan semburan bebas ketika menghantam pelat datar, pelat miring, dan sudu lengkung yang diam.</p>
<details>
<summary><h3>A. Jet Menumbuk Pelat Datar Tegak Lurus</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan gaya dorong maksimum dari jet bebas yang seluruh momentum aksialnya dibelokkan <code>90°</code> sejajar pelat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan gaya dorong maksimum dari jet bebas yang seluruh momentum aksialnya dibelokkan <code>90°</code> sejajar pelat.</p>
<h4>Poin bahasan</h4><p>Ketika jet menumbuk pelat datar tegak lurus di udara bebas, tekanan di seluruh batas luar jet sama dengan atmosfer (<code>p_g = 0</code>). Seluruh laju momentum <code>ṁ V</code> berubah menjadi gaya dorong normal terhadap pelat.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_x = ṁ V = ρ A V²</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan sumbu <code>x</code> searah jet masuk. 2. Karena aliran menyebar tegak lurus di sepanjang pelat, <code>V_out,x = 0</code>. 3. Hitung gaya pelat <code>F_x = ρ A V²</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jet air <code>D = 0,04 m</code> (<code>A = 0,001257 m²</code>) melaju <code>V = 20 m/s</code> (<code>ṁ = 25,13 kg/s</code>): <code>F_x = 25,13 × 20 = 502,7 N</code>. Latihan: hitung <code>F_x</code> bila kecepatan naik menjadi <code>30 m/s</code>. Jawaban: <code>1131 N</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan kehilangan akibat percikan balik dan gesekan permukaan pelat.</p>
<h4>Keterkaitan</h4><p>Fondasi perhitungan gaya tumbukan jet pada Bab 6–8.</p>
<h4>Kesalahan umum</h4><p>Menambahkan suku tekanan <code>p A</code> padahal jet bebas seluruhnya berada pada tekanan atmosfer.</p>
</details>
<details>
<summary><h3>B. Jet Menumbuk Pelat Datar Miring Bersudut θ</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung gaya normal pada pelat dan pembagian debit ke kedua sisi pelat datar yang miring.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya normal pada pelat dan pembagian debit ke kedua sisi pelat datar yang miring.</p>
<h4>Poin bahasan</h4><p>Jet yang menumbuk pelat licin miring bersudut <code>θ</code> tidak mengalami gaya tangensial. Seluruh gaya hanya bekerja tegak lurus permukaan pelat sebesar <code>ṁ V sin θ</code>, sedangkan debit terbagi tak simetris demi menjaga keseimbangan momentum sejajar pelat.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_n = ṁ V sin θ</code>; pembagian debit: <code>Q_1/Q = (1 + cos θ)/2</code> dan <code>Q_2/Q = (1 − cos θ)/2</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Putar sumbu koordinat sejajar (<code>t</code>) dan tegak lurus (<code>n</code>) pelat. 2. Hitung <code>F_n = ṁ V sin θ</code>. 3. Set <code>ΣF_t = 0</code> untuk memperoleh <code>Q_1</code> dan <code>Q_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jet <code>ṁ = 10 kg/s</code>, <code>V = 15 m/s</code> menumbuk pelat bersudut <code>θ = 60°</code>: <code>F_n = 10 × 15 × sin 60° = 129,9 N</code>. Pembagian debit: <code>75%</code> ke sisi landai (<code>7,5 kg/s</code>) dan <code>25%</code> ke sisi curam (<code>2,5 kg/s</code>). Latihan: cek rasio debit saat <code>θ = 90°</code>. Jawaban: <code>50% / 50%</code>.</p>
<h4>Batas Cakupan</h4><p>Pelat dianggap sangat licin dan cukup luas sehingga aliran keluar sejajar permukaan.</p>
<h4>Keterkaitan</h4><p>Mengembangkan tumbukan tegak lurus Bab 5/A ke orientasi miring.</p>
<h4>Kesalahan umum</h4><p>Menghitung <code>Q_1</code> dan <code>Q_2</code> selalu sama besar meski pelat miring.</p>
</details>
<details>
<summary><h3>C. Jet pada Sudu Lengkung Diam (Defleksi θ)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana pembelokan arah jet hingga <code>180°</code> melipatgandakan gaya dorong hingga dua kali lipat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana pembelokan arah jet hingga <code>180°</code> melipatgandakan gaya dorong hingga dua kali lipat.</p>
<h4>Poin bahasan</h4><p>Ketika jet masuk mendatar dan dibelokkan balik sebesar sudut <code>θ</code> oleh sudu lengkung licin (<code>V_2 ≈ V_1</code>), komponen kecepatan keluar menjadi <code>V cos θ</code>. Perubahan momentum total mencapai maksimum pada <code>θ = 180°</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_x = ṁ V (1 − cos θ)</code>; <code>F_y = −ṁ V sin θ</code> (gaya pada sudu: <code>F_x</code> searah jet) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan sudut defleksi total <code>θ</code> dari arah jet awal (<code>90°</code> pelat datar, <code>180°</code> mangkok setengah lingkaran). 2. Masukkan faktor <code>(1 − cos θ)</code>. 3. Hitung gaya <code>x</code> dan <code>y</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>ṁ = 10 kg/s</code>, <code>V = 20 m/s</code>: pelat datar (<code>θ = 90°</code>) → <code>F_x = 200 N</code>; mangkok <code>180°</code> → <code>F_x = 10 × 20 × (1 − (−1)) = 400 N</code> (<code>2×</code> lipat!). Latihan: hitung <code>F_x</code> untuk sudu defleksi <code>150°</code>. Jawaban: <code>373,2 N</code>.</p>
<h4>Batas Cakupan</h4><p>Menyiapkan analisis mangkok roda Pelton pada Bab 8.</p>
<h4>Keterkaitan</h4><p>Konsep kunci mengapa turbin impuls menggunakan bentuk mangkok lengkung balik.</p>
<h4>Kesalahan umum</h4><p>Mengira sudut defleksi <code>θ</code> adalah sudut lengkungan dalam <code>180° − θ</code>.</p>
</details>
<details>
<summary><h3>D. Pengaruh Gesekan pada Permukaan Sudu Lengkung</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memasukkan koefisien kecepatan gesekan <code>k = V_2 / V_1</code> untuk menghitung penurunan gaya pada sudu nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memasukkan koefisien kecepatan gesekan <code>k = V_2 / V_1</code> untuk menghitung penurunan gaya pada sudu nyata.</p>
<h4>Poin bahasan</h4><p>Pada sudu nyata, gesekan menurunkan kecepatan keluar menjadi <code>V_2 = k V_1</code> (umumnya <code>k = 0,85–0,95</code>). Gaya dorong aksial pun berkurang sebanding dengan faktor <code>(1 − k cos θ)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_x = ṁ V_1 (1 − k cos θ)</code> dengan <code>k = V_2 / V_1 ≤ 1</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan koefisien gesekan kecepatan <code>k</code>. 2. Evaluasi <code>V_2 = k V_1</code>. 3. Hitung gaya dorong <code>F_x</code> dan bandingkan terhadap kasus ideal <code>k = 1</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Mangkok <code>180°</code> dengan <code>ṁ = 10 kg/s</code>, <code>V_1 = 20 m/s</code>, <code>k = 0,9</code>: <code>F_x = 200 × (1 + 0,9) = 380 N</code> (turun <code>5%</code> dari <code>400 N</code>). Latihan: hitung penurunan persen jika <code>θ = 165°</code> dan <code>k = 0,85</code>. Jawaban: <code>F_x = 364,2 N</code> (turun <code>8,95%</code> dari <code>400 N</code>, atau turun <code>7,5%</code> dari kasus ideal <code>θ = 165°, k = 1</code> sebesar <code>393,2 N</code>).</p>
<h4>Batas Cakupan</h4><p>Memodelkan rugi gesekan permukaan secara ringkas 1D.</p>
<h4>Keterkaitan</h4><p>Diperluas ke sudu bergerak di Bab 6 dan Pelton Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira gesekan meningkatkan gaya dorong karena menghambat fluida pada sudu lengkung balik.</p>
</details>
<details>
<summary><h3>E. Perhitungan Momen Torsi pada Lengan Berengsel</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan persamaan momentum dengan prinsip torsi untuk menghitung gaya penahan pelat yang dapat berayun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan persamaan momentum dengan prinsip torsi untuk menghitung gaya penahan pelat yang dapat berayun.</p>
<h4>Poin bahasan</h4><p>Pada uji laboratorium dampak jet atau katup ayun, titik tumpu engsel menahan momen akibat gaya jet <code>F_x · L_jet</code>. Untuk menahan pelat agar tetap tegak lurus, gaya pegas atau pemberat di ujung lengan harus menyeimbangkan momen tersebut.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣM_engsel = 0 → F_penahan · L_p = F_jet · L_jet</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya jet <code>F_jet</code> pada titik tumbukan. 2. Ukur jarak tegak lurus dari engsel ke sumbu jet (<code>L_jet</code>). 3. Selesaikan gaya penahan atau sudut kesetimbangan <code>φ</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat vertikal berengsel di atas (<code>L_jet = 0,3 m</code>), berat pelat <code>W = 20 N</code> di tengah (<code>0,25 m</code>). Jet <code>F_jet = 10 N</code> menumbuk mendatar → sudut ayun kesetimbangan: <code>tan φ = (10 × 0,3) / (20 × 0,25) = 0,6 → φ = 31,0°</code>. Latihan: berapa <code>F_jet</code> agar pelat miring <code>30°</code>? Jawaban: <code>F_jet = (20 × 0,25 × tan 30°) / 0,3 = 9,62 N</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis kesetimbangan statis pelat diam; osilasi dinamis di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Dasar eksperimen pengukuran gaya impak jet di laboratorium mekanika fluida.</p>
<h4>Kesalahan umum</h4><p>Mengukur jarak <code>L_jet</code> sepanjang permukaan pelat yang miring tanpa mengalikannya dengan <code>cos φ</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Sudu Bergerak dan Konsep Kecepatan Relatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi jembatan utama menuju turbin impuls dengan beralih dari pelat diam ke sudu yang bergerak pada kecepatan <code>U</code>.</p>
<details>
<summary><h3>A. Konsep Kecepatan Relatif pada Sudu Tunggal Bergerak</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan volume kendali yang ikut bergerak bersama sudu pada kecepatan konstan <code>U</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan volume kendali yang ikut bergerak bersama sudu pada kecepatan konstan <code>U</code>.</p>
<h4>Poin bahasan</h4><p>Saat sebuah sudu tunggal lari menjauh dengan kecepatan <code>U</code> searah jet <code>V</code>, jet tampak menghantam sudu dengan <strong>kecepatan relatif <code>V_r = V − U</code></strong>. Jumlah fluida yang benar-benar mencapai sudu pun berkurang menjadi <code>ṁ_r = ρ A (V − U)</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_x = ρ A (V − U)² (1 − cos θ)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan CV bergerak berkecepatan <code>U</code> (tetap inersial karena <code>U</code> konstan). 2. Ganti <code>V</code> masuk menjadi <code>V_r = V − U</code>. 3. Ganti <code>ṁ</code> menjadi <code>ṁ_r = ρ A V_r</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jet <code>ρ A = 0,5 kg/m</code>, <code>V = 30 m/s</code>, sudu datar tunggal <code>θ = 90°</code> bergerak <code>U = 10 m/s</code>: <code>V_r = 20 m/s</code>, <code>F_x = 0,5 × 20² = 200 N</code> (turun tajam dari <code>450 N</code> saat diam). Latihan: hitung <code>F_x</code> bila <code>U = 20 m/s</code>. Jawaban: <code>50 N</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus satu sudu terisolasi; rangkaian sudu penuh dibahas pada subbab 6/B.</p>
<h4>Keterkaitan</h4><p>Kunci transisi menuju prinsip turbin Bab 8.</p>
<h4>Kesalahan umum</h4><p>Tetap memakai debit penuh <code>ρ A V</code> untuk satu sudu tunggal yang sedang menjauh.</p>
</details>
<details>
<summary><h3>B. Perbedaan Sudu Tunggal versus Rangkaian Sudu (Seri)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan mengapa roda turbin berderet sudu mampu memanfaatkan seluruh debit jet <code>ṁ = ρ A V</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa roda turbin berderet sudu mampu memanfaatkan seluruh debit jet <code>ṁ = ρ A V</code>.</p>
<h4>Poin bahasan</h4><p>Pada <strong>rangkaian sudu penuh</strong> (seperti roda turbin), setiap kali satu sudu bergeser menjauh, sudu berikutnya segera menempati posisi tepat di depan nozel. Oleh karena itu, laju massa total yang ditumbuk tetap <strong><code>ṁ = ρ A V</code></strong> penuh.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_x = ρ A V (V − U) (1 − cos θ)</code> (untuk deretan sudu) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Bedakan apakah soal menyebut satu pelat tunggal atau roda/rangkaian sudu. 2. Untuk rangkaian sudu, pakai <code>ṁ = ρ A V</code>. 3. Pertahankan perubahan kecepatan relatif <code>(V − U)(1 − cos θ)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Menggunakan data subbab 6/A (<code>ρ A = 0,5 kg/m</code>, <code>V = 30 m/s</code>, <code>U = 10 m/s</code>, <code>θ = 90°</code>): untuk rangkaian sudu, <code>F_x = 0,5 × 30 × 20 = 300 N</code> (<code>50%</code> lebih besar dibanding sudu tunggal). Latihan: bandingkan <code>F_x</code> saat <code>U = 15 m/s</code>. Jawaban: <code>225 N</code> (seri) vs <code>112,5 N</code> (tunggal).</p>
<h4>Batas Cakupan</h4><p>Mengabaikan gangguan percikan antara sudu bersebelahan.</p>
<h4>Keterkaitan</h4><p>Landasan langsung persamaan daya roda Pelton Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus <code>(V − U)²</code> pada perhitungan roda turbin berpenggerak penuh.</p>
</details>
<details>
<summary><h3>C. Daya Poros dan Rasio Kecepatan Optimal (<code>U / V = 0,5</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan secara kalkulus bahwa efisiensi pemindahan daya mencapai puncak ketika kecepatan sudu separuh kecepatan jet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan secara kalkulus bahwa efisiensi pemindahan daya mencapai puncak ketika kecepatan sudu separuh kecepatan jet.</p>
<h4>Poin bahasan</h4><p>Daya mekanik yang diterima rangkaian sudu adalah <code>P = F_x · U = ṁ U (V − U)(1 − cos θ)</code>. Dengan menurunkan <code>dP/dU = 0</code>, diperoleh titik optimum universal <strong><code>U_opt = V / 2</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_max = ¼ ṁ V² (1 − cos θ)</code>; pada <code>θ = 180°</code>, <code>P_max = ½ ṁ V²</code> (efisiensi ideal <code>100%</code>) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tulis fungsi <code>P(U)</code>. 2. Set <code>dP/dU = 0</code> → <code>V − 2U = 0</code>. 3. Evaluasi <code>P_max</code> dan bandingkan dengan daya jet <code>½ ṁ V²</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jet <code>ṁ = 20 kg/s</code>, <code>V = 40 m/s</code> (<code>P_jet = 16 kW</code>), mangkok <code>180°</code>: pada <code>U = 20 m/s</code>, <code>P_max = 16 kW</code> (100% ideal); pada <code>U = 10 m/s</code>, <code>P = 12 kW</code> (75%). Latihan: hitung efisiensi ideal untuk pelat datar bergerak (<code>θ = 90°</code>) pada <code>U = V/2</code>. Jawaban: <code>50%</code>.</p>
<h4>Batas Cakupan</h4><p>Dalam praktik turbin Pelton, rasio kecepatan optimum sedikit turun menjadi <code>0,45–0,47</code> akibat rugi gesekan dan <em>windage</em>.</p>
<h4>Keterkaitan</h4><p>Menjelaskan konsep inti efisiensi impuls Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira daya terbesar terjadi saat <code>U</code> mendekati <code>V</code> atau saat <code>U = 0</code>.</p>
</details>
<details>
<summary><h3>D. Segitiga Kecepatan untuk Jet Masuk Miring</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan penjumlahan vektor <code>V = U + V_r</code> ketika arah pancaran jet membentuk sudut <code>α</code> terhadap arah gerak sudu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan penjumlahan vektor <code>V = U + V_r</code> ketika arah pancaran jet membentuk sudut <code>α</code> terhadap arah gerak sudu.</p>
<h4>Poin bahasan</h4><p>Dalam mesin fluida nyata, jet jarang tepat sejajar arah gerak sudu. Vektor kecepatan absolut masuk <code>V_1</code> diurai menjadi kecepatan sudu <code>U</code> dan <strong>kecepatan relatif <code>V_r1</code></strong> agar fluida masuk mulus tanpa tumbukan kejut.</p>
<h4>Definisi &amp; notasi</h4><p><code>V_1 = U + V_r1</code>, <code>V_2 = U + V_r2</code>; persamaan Euler: <code>P = ṁ U (V_1x − V_2x)</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Gambar segitiga vektor masuk (<code>V_1, U, V_r1</code>). 2. Gunakan sudut sudu untuk menggambar <code>V_r2</code>. 3. Hitung proyeksi tangensial <code>V_1x − V_2x</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Rangkaian sudu <code>U = 12 m/s</code>, jet masuk <code>V_1 = 30 m/s</code> bersudut <code>α = 30°</code> (<code>V_1x = 25,98 m/s</code>). Jika komponen tangensial keluar <code>V_2x = 2 m/s</code> dengan <code>ṁ = 10 kg/s</code>, maka <code>P = 10 × 12 × (25,98 − 2) = 2878 W</code>. Latihan: hitung daya bila <code>V_2x = 0</code> (keluar tepat tegak lurus). Jawaban: <code>3118 W</code>.</p>
<h4>Batas Cakupan</h4><p>Analisis segitiga kecepatan dasar 2D; desain lengkap sudu Francis/Kaplan di rumpun Turbin.</p>
<h4>Keterkaitan</h4><p>Menyiapkan intuisi aliran keluar mulus pada mesin rotodinamik.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan magnitudo <code>|V_1| − |U|</code> secara skalar padahal sudut <code>α ≠ 0</code>.</p>
</details>
<details>
<summary><h3>E. Efisiensi Kinetik dan Kecepatan Sisa Keluar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan makna fisis efisiensi maksimum: seluruh energi kinetik masuk habis ketika kecepatan absolut keluar mendekati nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan makna fisis efisiensi maksimum: seluruh energi kinetik masuk habis ketika kecepatan absolut keluar mendekati nol.</p>
<h4>Poin bahasan</h4><p>Untuk sudu <code>180°</code> ideal yang bergerak <code>U = V/2</code>, kecepatan relatif <code>V_r = V/2</code> berbalik arah menjadi <code>−V/2</code>. Ketika dijumlahkan kembali dengan <code>U = +V/2</code>, kecepatan absolut keluar <strong><code>V_2 = 0</code></strong>—fluida jatuh diam tanpa sisa energi.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_h = P_poros / P_jet = 1 − (V_2 / V_1)²</code> (untuk sudu ideal tanpa rugi gesek) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan absolut keluar <code>V_2 = U − k V_r cos β</code>. 2. Evaluasi energi kinetik terbuang <code>½ ṁ V_2²</code>. 3. Hitung efisiensi <code>η_h</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Jet <code>V_1 = 40 m/s</code>, sudu <code>180°</code> dengan <code>U = 20 m/s</code>: <code>V_r = 20 m/s</code>, maka <code>V_2 = 20 − 20 = 0 m/s</code> → <code>η_h = 100%</code>. Jika <code>U = 10 m/s</code>: <code>V_r = 30 m/s</code>, <code>V_2 = 10 − 30 = −20 m/s</code> → <code>η_h = 1 − (20/40)² = 75%</code>. Latihan: cek <code>η_h</code> jika <code>U = 30 m/s</code>. Jawaban: <code>75%</code>.</p>
<h4>Batas Cakupan</h4><p>Konsep energi sisa teoritis; mengabaikan kebutuhan buang air bebas di rumah turbin.</p>
<h4>Keterkaitan</h4><p>Menutup prinsip sudu bergerak menuju propulsi Bab 7 dan Pelton Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira sudut <code>θ = 180°</code> selalu efisien meski rasio <code>U/V</code> jauh dari <code>0,5</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Dasar Aksi Dorong (Thrust) Jet dan Roket — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan gaya dorong untuk mesin jet penghirup udara (<em>air-breathing</em>) dan roket pembawa propelan mandiri.</p>
<details>
<summary><h3>A. Gaya Dorong Mesin Jet (Turbojet Pengantar)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menurunkan persamaan <em>thrust</em> dengan memperhitungkan laju massa udara masuk <code>ṁ_a</code> dan bahan bakar <code>ṁ_f</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan persamaan <em>thrust</em> dengan memperhitungkan laju massa udara masuk <code>ṁ_a</code> dan bahan bakar <code>ṁ_f</code>.</p>
<h4>Poin bahasan</h4><p>Volume kendali yang melingkupi mesin jet menerima udara berkecepatan <code>V_0</code> dan menyemburkan gas buang panas berkecepatan <code>V_e</code>. Bila tekanan keluar tidak tepat sama dengan tekanan lingkungan, suku <code>(p_e − p_0) A_e</code> ikut menyumbang dorongan.</p>
<h4>Definisi &amp; notasi</h4><p><code>T = (ṁ_a + ṁ_f) V_e − ṁ_a V_0 + (p_e − p_0) A_e</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan CV ikut terbang bersama mesin (kecepatan udara masuk = <code>V_0</code>). 2. Abaikan <code>ṁ_f</code> bila <code>ṁ_f ≪ ṁ_a</code> untuk taksiran cepat. 3. Masukkan suku koreksi tekanan bila nozel tidak <em>perfectly expanded</em>.</p>
<h4>Contoh &amp; latihan</h4><p>Turbojet terbang <code>V_0 = 250 m/s</code>, <code>ṁ_a = 60 kg/s</code>, <code>ṁ_f = 1,2 kg/s</code>, <code>V_e = 650 m/s</code>, <code>p_e = p_0</code>: <code>T = 61,2(650) − 60(250) = 24.780 N</code> (<code>24,8 kN</code>). Latihan: hitung <code>T</code> bila tambahan <code>(p_e − p_0) A_e = 1500 N</code>. Jawaban: <code>26,3 kN</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar konsep momentum; siklus termodinamika Brayton lengkap berada di rumpun Termodinamika.</p>
<h4>Keterkaitan</h4><p>Aplikasi elegan RTT dalam kerangka acuan bergerak konstan.</p>
<h4>Kesalahan umum</h4><p>Melupakan suku momentum udara masuk <code>−ṁ_a V_0</code> saat menghitung dorongan pesawat yang sedang terbang.</p>
</details>
<details>
<summary><h3>B. Gaya Dorong Roket Sederhana (Tanpa Udara Masuk)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis gaya dorong roket yang membawa seluruh oksidator dan bahan bakarnya sendiri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis gaya dorong roket yang membawa seluruh oksidator dan bahan bakarnya sendiri.</p>
<h4>Poin bahasan</h4><p>Karena tidak menghirup udara luar (<code>ṁ_a = 0</code>), gaya dorong roket sepenuhnya berasal dari semburan gas buang <code>ṁ_e V_e</code> ditambah selisih tekanan di bibir nozel <code>(p_e − p_0) A_e</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T = ṁ_e V_e + (p_e − p_0) A_e</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur laju aliran massa propelan <code>ṁ_e</code>. 2. Evaluasi kecepatan efektif keluar <code>V_e</code>. 3. Koreksi selisih tekanan lingkungan <code>p_0</code> (di ruang hampa <code>p_0 = 0</code>).</p>
<h4>Contoh &amp; latihan</h4><p>Roket mengeluarkan <code>ṁ_e = 25 kg/s</code> pada <code>V_e = 2800 m/s</code>, <code>A_e = 0,2 m²</code>, <code>p_e = 100 kPa</code>: di permukaan laut (<code>p_0 = 101,3 kPa</code>) → <code>T = 70.000 − 260 = 69.740 N</code>; di ruang hampa (<code>p_0 = 0</code>) → <code>T = 70.000 + 20.000 = 90.000 N</code>. Latihan: berapa kenaikan dorongan di hampa? Jawaban: <code>+20,26 kN</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar tingkat dasar; tidak membahas desain kontur nozel de Laval atau stabilitas terbang.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa roket tetap bekerja di ruang hampa tanpa udara dorong.</p>
<h4>Kesalahan umum</h4><p>Mengira roket mendorong udara di belakangnya agar dapat bergerak maju.</p>
</details>
<details>
<summary><h3>C. Impuls Spesifik (<code>I_sp</code>) sebagai Tolok Ukur Efisiensi</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami definisi impuls spesifik untuk membandingkan kinerja propelan atau mesin roket berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami definisi impuls spesifik untuk membandingkan kinerja propelan atau mesin roket berbeda.</p>
<h4>Poin bahasan</h4><p><strong>Impuls spesifik (<code>I_sp</code>)</strong> menyatakan gaya dorong yang dihasilkan per satuan berat propelan yang dibakar per detik (satuan: detik <code>s</code>). Makin tinggi <code>I_sp</code>, makin irit propelan mesin tersebut.</p>
<h4>Definisi &amp; notasi</h4><p><code>I_sp = T / (ṁ_e g_0) = V_eff / g_0</code> dengan <code>g_0 = 9,81 m/s²</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan buang efektif <code>V_eff = T / ṁ_e</code>. 2. Bagi <code>V_eff</code> dengan gravitasi standar <code>9,81 m/s²</code>. 3. Bandingkan hasil antar-jenis propelan.</p>
<h4>Contoh &amp; latihan</h4><p>Mesin roket dengan <code>T = 90 kN</code> dan <code>ṁ_e = 25 kg/s</code>: <code>V_eff = 3600 m/s</code> → <code>I_sp = 3600 / 9,81 = 367 s</code>. Latihan: hitung <code>ṁ_e</code> untuk mesin <code>T = 450 kN</code> dengan <code>I_sp = 310 s</code>. Jawaban: <code>148 kg/s</code>.</p>
<h4>Batas Cakupan</h4><p>Konsep dasar propulsi; bukan panduan lengkap misi luar angkasa.</p>
<h4>Keterkaitan</h4><p>Metrik standar industri yang melengkapi persamaan thrust Bab 7/B.</p>
<h4>Kesalahan umum</h4><p>Membagi <code>T</code> dengan laju massa <code>ṁ</code> tanpa mengalikan <code>g_0</code> sehingga satuan menjadi <code>m/s</code> alih-alih <code>s</code>.</p>
</details>
<details>
<summary><h3>D. Efisiensi Propulsif Pesawat Jet</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan mengapa rasio kecepatan buang terhadap kecepatan terbang (<code>V_e / V_0</code>) menentukan kehematan bahan bakar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan mengapa rasio kecepatan buang terhadap kecepatan terbang (<code>V_e / V_0</code>) menentukan kehematan bahan bakar.</p>
<h4>Poin bahasan</h4><p><strong>Efisiensi propulsif (<code>η_p</code>)</strong> mengukur seberapa besar daya dorong berguna <code>T · V_0</code> dibandingkan total energi kinetik yang ditambahkan ke aliran udara. Mendekati <code>100%</code> ketika <code>V_e</code> hanya sedikit lebih tinggi dari <code>V_0</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η_p ≈ 2 / (1 + V_e / V_0)</code> (saat <code>ṁ_f ≪ ṁ_a</code> dan <code>p_e = p_0</code>) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung rasio <code>V_e / V_0</code>. 2. Substitusikan ke rumus <code>η_p</code>. 3. Amati keunggulan mesin <em>high-bypass turbofan</em> (<code>V_e</code> rendah, <code>ṁ_a</code> besar).</p>
<h4>Contoh &amp; latihan</h4><p>Pesawat terbang <code>V_0 = 250 m/s</code>: mesin turbojet (<code>V_e = 650 m/s</code>) → <code>η_p = 2 / (1 + 2,6) = 55,6%</code>; mesin turbofan (<code>V_e = 350 m/s</code>) → <code>η_p = 2 / (1 + 1,4) = 83,3%</code>. Latihan: berapa <code>η_p</code> jika <code>V_e = 500 m/s</code>? Jawaban: <code>66,7%</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya mengevaluasi efisiensi propulsif, tidak mencakup efisiensi termal ruang bakar.</p>
<h4>Keterkaitan</h4><p>Menghubungkan momentum fluida dengan evolusi mesin pesawat modern.</p>
<h4>Kesalahan umum</h4><p>Mengira mempercepat udara sedikit dengan kecepatan buang amat tinggi jauh lebih efisien daripada menggerakkan massa udara besar.</p>
</details>
<details>
<summary><h3>E. Konsep Persamaan Roket Tsiolkovsky — Pengantar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengaitkan gaya dorong massa berubah dengan perubahan kecepatan akhir (<code>Δv</code>) sebuah roket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan gaya dorong massa berubah dengan perubahan kecepatan akhir (<code>Δv</code>) sebuah roket.</p>
<h4>Poin bahasan</h4><p>Karena massa roket terus berkurang saat propelan terbakar, integrasi hukum Newton pada CV berakselerasi menghasilkan hubungan logaritmik antara <strong><code>Δv</code></strong>, kecepatan efektif <code>V_eff</code>, dan rasio massa awal terhadap massa akhir (<code>m_0 / m_f</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>Δv = V_eff · ln(m_0 / m_f)</code> (abaikan gravitasi &amp; drag udara) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan <code>m_0</code> (total awal) dan <code>m_f</code> (kosong + muatan). 2. Evaluasi <code>ln(m_0 / m_f)</code>. 3. Kalikan dengan <code>V_eff</code> untuk memperoleh <code>Δv</code> ideal.</p>
<h4>Contoh &amp; latihan</h4><p>Roket ideal <code>V_eff = 3000 m/s</code>, <code>m_0 = 1000 kg</code>, <code>m_f = 250 kg</code> (<code>m_0/m_f = 4</code>): <code>Δv = 3000 × ln(4) = 4159 m/s</code>. Latihan: hitung <code>Δv</code> jika rasio massa dinaikkan menjadi <code>5</code>. Jawaban: <code>4828 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya pengantar konseptual; trajektori atmosfer dan propulsi roket penuh di luar cakupan seri ini.</p>
<h4>Keterkaitan</h4><p>Menutup pengantar propulsi menuju aplikasi turbin Pelton Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengasumsikan massa roket konstan (<code>a = T / m_0</code>) untuk menghitung kecepatan akhir.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Analisis Jet pada Turbin Pelton — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan prinsip momentum sudu bergerak pada roda turbin impuls Pelton secara ringkas sebagai studi kasus energi terbarukan.</p>
<details>
<summary><h3>A. Konstruksi Mangkok Pembelah Jet (Splitter Bucket)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan alasan geometris mengapa mangkok Pelton membelah jet menjadi dua aliran simetris berlawanan arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alasan geometris mengapa mangkok Pelton membelah jet menjadi dua aliran simetris berlawanan arah.</p>
<h4>Poin bahasan</h4><p>Jet tunggal berkecepatan tinggi menghantam punggung pembelah (<em>splitter</em>) tepat di tengah mangkok, lalu terbelah rata ke kiri dan kanan sehingga <strong>gaya aksial pada poros saling meniadakan</strong> dan bantalan terbebas dari beban dorong samping.</p>
<h4>Definisi &amp; notasi</h4><p>Sudut defleksi total lazimnya <strong><code>θ ≈ 165°–170°</code></strong> (bukan <code>180°</code> penuh agar air buangan tidak menghantam punggung mangkok berikutnya) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sudut keluar mangkok (<code>β_2 ≈ 10°–15°</code>). 2. Hitung sudut defleksi <code>θ = 180° − β_2</code>. 3. Verifikasi keseimbangan gaya aksial kiri dan kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>β_2 = 15°</code>, maka <code>θ = 165°</code> dan <code>1 − cos 165° = 1,966</code> (nyaris sama dengan ideal <code>2,0</code>, hanya turun <code>1,7%</code>). Latihan: hitung faktor <code>(1 − cos θ)</code> untuk <code>β_2 = 20°</code>. Jawaban: <code>1,940</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar geometris dasar; desain mekanis terperinci roda turbin berada di rumpun Turbin, Pompa, dan Kompresor.</p>
<h4>Keterkaitan</h4><p>Penerapan nyata sudu bergerak Bab 6.</p>
<h4>Kesalahan umum</h4><p>Merancang sudut defleksi tepat <code>180°</code> tanpa menyisakan celah buang sehingga air memercik balik mengenai mangkok lain.</p>
</details>
<details>
<summary><h3>B. Persamaan Daya Poros dan Torsi Roda Pelton</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung torsi dan daya mekanik yang dihasilkan oleh roda Pelton berjari-jari rata-rata <code>R</code> pada putaran <code>ω</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung torsi dan daya mekanik yang dihasilkan oleh roda Pelton berjari-jari rata-rata <code>R</code> pada putaran <code>ω</code>.</p>
<h4>Poin bahasan</h4><p>Dengan kecepatan tangensial mangkok <code>U = ω R</code>, persamaan momentum dengan faktor gesekan <code>k</code> langsung menghasilkan torsi poros <code>T = F_x R</code> dan daya <code>P = T ω</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>P = ṁ U (V_1 − U)(1 + k cos β_2)</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_1 = C_v √(2 g H_net)</code>. 2. Hitung <code>U = π D N / 60</code>. 3. Substitusikan ke rumus daya <code>P</code> berikut nilai <code>k</code> dan <code>β_2</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Turbin Pelton <code>H_net = 200 m</code>, <code>C_v = 0,98</code> → <code>V_1 = 61,4 m/s</code>, <code>ṁ = 50 kg/s</code>, <code>U = 28 m/s</code>, <code>k = 0,9</code>, <code>β_2 = 15°</code>: <code>P = 50 × 28 × (61,4 − 28) × (1 + 0,9 × 0,966) = 87,4 kW</code>. Latihan: hitung efisiensi hidrolik <code>η_h</code> terhadap <code>P_jet = ½ ṁ V_1²</code> (<code>94,2 kW</code>). Jawaban: <code>92,8%</code>.</p>
<h4>Batas Cakupan</h4><p>Hanya analisis momentum jet ideal; tidak membahas rugi bantalan dan <em>windage</em> rumah turbin.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 3 (nozel), Bab 5 (defleksi), dan Bab 6 (sudu bergerak).</p>
<h4>Kesalahan umum</h4><p>Memakai <code>U = ω D</code> alih-alih <code>U = ω R = ω D/2</code>.</p>
</details>
<details>
<summary><h3>C. Kecepatan Lari Maksimum (<em>Runaway Speed</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan batas putaran roda Pelton saat beban generator terputus mendadak sehingga torsi poros menjadi nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas putaran roda Pelton saat beban generator terputus mendadak sehingga torsi poros menjadi nol.</p>
<h4>Poin bahasan</h4><p>Pada kondisi tanpa beban (<code>T = 0</code>), roda dipercepat oleh jet hingga kecepatan mangkok <code>U</code> menyamai kecepatan jet <code>V_1</code> (secara ideal). Desain poros dan mangkok wajib aman terhadap lonjakan putaran tersebut.</p>
<h4>Definisi &amp; notasi</h4><p><code>U_runaway ≈ 1,8 × U_opt ≈ 0,85–0,95 V_1</code> (dengan hambatan udara) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung putaran operasi normal <code>N_op</code> pada <code>U/V_1 ≈ 0,46</code>. 2. Taksir <code>N_runaway ≈ 1,85 × N_op</code>. 3. Periksa batas tegangan sentrifugal mangkok.</p>
<h4>Contoh &amp; latihan</h4><p>Jika operasi nominal <code>N = 600 rpm</code> pada <code>U = 28 m/s</code> (<code>V_1 = 61,4 m/s</code>), maka taksiran kecepatan lari aman berada di sekitar <code>N_runaway ≈ 1110 rpm</code>. Latihan: hitung kecepatan tangensial ideal saat <code>T = 0</code> tanpa gesekan udara. Jawaban: <code>61,4 m/s</code> (<code>N ≈ 1316 rpm</code>).</p>
<h4>Batas Cakupan</h4><p>Taksiran pengantar keselamatan mekanis roda impuls.</p>
<h4>Keterkaitan</h4><p>Penting dalam perencanaan pengaman <em>deflector</em> darurat.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan kondisi lepas beban sehingga komponen retak saat generator mengalami <em>trip</em>.</p>
</details>
<details>
<summary><h3>D. Penggunaan Pelat Deflektor untuk Pengendalian Cepat</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan peran pelat deflektor untuk membelokkan jet menjauh dari mangkok tanpa menutup katup tombak mendadak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran pelat deflektor untuk membelokkan jet menjauh dari mangkok tanpa menutup katup tombak mendadak.</p>
<h4>Poin bahasan</h4><p>Menutup katup pipa pesat (<em>penstock</em>) sepanjang ratusan meter dalam hitungan detik dapat memicu lonjakan tekanan fatal. <strong>Pelat deflektor</strong> segera membelokkan momentum jet keluar dari roda sambil memberi waktu katup menutup perlahan.</p>
<h4>Definisi &amp; notasi</h4><p>Gaya pada deflektor mengikuti persamaan pelat miring <code>F_n = ṁ V_1 sin θ_def</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Aktifkan deflektor ketika sensor mendeteksi putaran berlebih. 2. Deflektor menyimpangkan jet <code>θ_def</code> dari garis mangkok. 3. Tutup jarum nozel secara bertahap.</p>
<h4>Contoh &amp; latihan</h4><p>Jet <code>ṁ = 50 kg/s</code>, <code>V_1 = 60 m/s</code> dibelokkan oleh deflektor bersudut <code>θ_def = 30°</code>: gaya normal sesaat pada lengan deflektor <code>F_n = 50 × 60 × 0,5 = 1500 N</code>. Latihan: hitung <code>F_n</code> bila <code>θ_def = 45°</code>. Jawaban: <code>2121 N</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup sistem kendali gubernur hidrolik lengkap.</p>
<h4>Keterkaitan</h4><p>Menghubungkan pelat miring Bab 5/B dengan operasi turbin nyata.</p>
<h4>Kesalahan umum</h4><p>Menutup katup utama seketika saat beban listrik hilang alih-alih memakai deflektor.</p>
</details>
<details>
<summary><h3>E. Rasio Jet terhadap Diameter Roda (<code>D / d</code>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali batasan geometris antara ukuran roda Pelton dan diameter pancaran jet agar seluruh mangkok menerima aliran optimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali batasan geometris antara ukuran roda Pelton dan diameter pancaran jet agar seluruh mangkok menerima aliran optimal.</p>
<h4>Poin bahasan</h4><p>Jumlah mangkok ideal roda Pelton berkisar pada rumus empiris <code>Z ≈ 15 + D / (2d)</code>. Umumnya rasio diameter <code>D / d</code> dijaga antara <code>10</code> hingga <code>20</code> untuk menghindari tabrakan jet dengan aliran buangan.</p>
<h4>Definisi &amp; notasi</h4><p><code>Z = 15 + 0,5 (D / d)</code> (rentang umum <code>D / d = 10–20</code>) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan diameter jet <code>d</code> dari debit <code>Q</code> dan <code>V_1</code>. 2. Pilih <code>D</code> sesuai putaran generator dan rasio <code>10–20</code>. 3. Hitung jumlah mangkok <code>Z</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Roda <code>D = 1,2 m</code> dengan jet <code>d = 0,08 m</code> → <code>D / d = 15</code>, sehingga jumlah mangkok perkiraan <code>Z = 15 + 0,5(15) = 22,5</code> (dibulatkan <strong><code>23 mangkok</code></strong>). Latihan: hitung <code>Z</code> jika <code>D / d = 12</code>. Jawaban: <code>21 mangkok</code>.</p>
<h4>Batas Cakupan</h4><p>Panduan empiris pengantar saja; optimasi CFD sudu dibahas di Buku 12.</p>
<h4>Keterkaitan</h4><p>Melengkapi gambaran awal desain pembangkit mikrohidro.</p>
<h4>Kesalahan umum</h4><p>Memakai terlalu sedikit mangkok sehingga sebagian energi jet lolos di sela tanpa menumbuk.</p>
</details>
<details>
<summary><h3>F. Turbin Pelton Multi-Nozel (Dua hingga Enam Pancaran)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan keuntungan membagi debit besar ke beberapa nozel agar diameter roda tetap kompak pada putaran generator standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan keuntungan membagi debit besar ke beberapa nozel agar diameter roda tetap kompak pada putaran generator standar.</p>
<h4>Poin bahasan</h4><p>Jika satu nozel tunggal menuntut diameter jet <code>d</code> terlalu besar (melanggar rasio <code>D/d ≥ 10</code>), debit total <code>Q</code> dibagi rata ke <strong><code>n</code> buah nozel</strong> (<code>n = 2, 4, atau 6</code>) yang ditempatkan simetris mengelilingi roda.</p>
<h4>Definisi &amp; notasi</h4><p><code>Q_i = Q / n</code>, <code>d_i = d / √n</code>, sedangkan daya total tetap <code>P_total = n · P_i</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung diameter jet tunggal <code>d</code>. 2. Bila <code>D/d &lt; 10</code>, pilih jumlah nozel <code>n = 2</code> atau <code>4</code>. 3. Hitung ulang <code>d_i = d / √n</code> dan pastikan <code>D/d_i ≥ 10</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Debit <code>Q = 0,16 m³/s</code> pada <code>V_1 = 50 m/s</code>: 1 nozel membutuhkan <code>d = 63,8 mm</code>; jika dibagi <code>n = 4</code> nozel, tiap nozel cukup berdiameter <code>d_i = 31,9 mm</code> sehingga roda <code>D = 0,6 m</code> tetap memenuhi <code>D/d_i = 18,8</code>! Latihan: hitung <code>d_i</code> untuk <code>n = 2</code> nozel. Jawaban: <code>45,1 mm</code>.</p>
<h4>Batas Cakupan</h4><p>Konfigurasi dasar multi-nozel; kontrol penyalaan sekuensial berada di rumpun Turbin.</p>
<h4>Keterkaitan</h4><p>Melengkapi subbab 8/E tentang rasio <code>D/d</code>.</p>
<h4>Kesalahan umum</h4><p>Membagi diameter jet secara langsung dengan <code>n</code> alih-alih <code>√n</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Momentum Sudut (Moment of Momentum) — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan momentum linier ke bentuk rotasional untuk menganalisis penyemprot taman berputar dan pompa/turbin radial dasar.</p>
<details>
<summary><h3>A. Penurunan Persamaan Momentum Sudut pada CV</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengubah hukum kekekalan momentum linier menjadi persamaan torsi poros melalui perkalian silang lengan momen <code>r × V</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah hukum kekekalan momentum linier menjadi persamaan torsi poros melalui perkalian silang lengan momen <code>r × V</code>.</p>
<h4>Poin bahasan</h4><p>Untuk menghitung torsi bersih <code>ΣT</code> yang bekerja pada perangkat berputar di sekitar sumbu tetap, kalikan silang vektor posisi <code>r</code> dengan setiap suku gaya dan fluks momentum.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣT_z = Σ(ṁ r V_θ)_out − Σ(ṁ r V_θ)_in</code> (kondisi aliran tunak) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan sumbu putar <code>z</code> dan arah torsi positif (kaidah tangan kanan). 2. Ukur jari-jari <code>r</code> dari sumbu ke bukaan masuk dan keluar. 3. Ambil hanya komponen kecepatan <strong>tangensial <code>V_θ</code></strong>.</p>
<h4>Contoh &amp; latihan</h4><p>Air <code>ṁ = 4 kg/s</code> masuk radial (<code>V_θ,in = 0</code>) ke rotor dan keluar tangensial pada <code>r_out = 0,2 m</code> dengan <code>V_θ,out = 5 m/s</code>: <code>ΣT_z = 4 × 0,2 × 5 = 4,0 N·m</code>. Latihan: hitung torsi jika <code>r_out = 0,3 m</code>. Jawaban: <code>6,0 N·m</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar tingkat dasar; rancangan pompa sentrifugal penuh dibahas di rumpun Turbin, Pompa, dan Kompresor.</p>
<h4>Keterkaitan</h4><p>Dasar persamaan Euler turbomesin pada subbab 9/C.</p>
<h4>Kesalahan umum</h4><p>Mengalikan jari-jari <code>r</code> dengan komponen kecepatan radial <code>V_r</code> alih-alih komponen tangensial <code>V_θ</code>.</p>
</details>
<details>
<summary><h3>B. Analisis Penyemprot Taman Berputar (<em>Lawn Sprinkler</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung putaran bebas dan torsi penahan pada lengan penyemprot berputar berujung nozel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung putaran bebas dan torsi penahan pada lengan penyemprot berputar berujung nozel.</p>
<h4>Poin bahasan</h4><p>Ketika lengan ditahan diam, air keluar pada kecepatan penuh <code>V_jet</code> menghasilkan torsi statis maksimum. Saat dibiarkan berputar bebas tanpa gesekan, lengan berakselerasi hingga kecepatan absolut tangensial keluar mencapai nol (<code>V_θ,out = 0</code>).</p>
<h4>Definisi &amp; notasi</h4><p><code>ω_bebas = V_jet / R</code> (untuk bukaan tangensial murni tanpa gesekan bantalan) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan keluar relatif terhadap lengan <code>V_r = Q / (n · A_nozel)</code>. 2. Tentukan komponen tangensial absolut <code>V_θ = V_r cos α − ω R</code>. 3. Selesaikan <code>T = 0</code> untuk <code>ω_bebas</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Penyemprot 2 lengan (<code>R = 0,25 m</code>, <code>Q = 0,001 m³/s</code>, <code>A_nozel = 5×10⁻⁵ m²</code>, tangensial): <code>V_r = 10 m/s</code>. Torsi tahan diam: <code>T_diam = 1 × 0,25 × 10 = 2,5 N·m</code>. Putaran bebas: <code>ω = 10 / 0,25 = 40 rad/s</code> (<code>382 rpm</code>). Latihan: hitung torsi pada <code>ω = 20 rad/s</code>. Jawaban: <code>1,25 N·m</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan gesekan poros dan hambatan udara luar.</p>
<h4>Keterkaitan</h4><p>Contoh paling intuitif penerapan momentum sudut.</p>
<h4>Kesalahan umum</h4><p>Melupakan pengurangan kecepatan ujung lengan <code>ω R</code> ketika menghitung kecepatan absolut keluar <code>V_θ</code>.</p>
</details>
<details>
<summary><h3>C. Persamaan Euler untuk Pompa dan Turbin Dasar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengungkap hubungan langsung antara torsi hidrolik, daya poros, dan perubahan momen kecepatan pada impeler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengungkap hubungan langsung antara torsi hidrolik, daya poros, dan perubahan momen kecepatan pada impeler.</p>
<h4>Poin bahasan</h4><p>Dengan mengalikan persamaan torsi Euler oleh kecepatan sudut <code>ω</code>, diperoleh <strong>persamaan Euler turbomesin</strong>: daya poros sebanding dengan selisih perkalian <code>U V_θ</code> di sisi keluar dan masuk.</p>
<h4>Definisi &amp; notasi</h4><p><code>P_poros = ṁ (U_2 V_θ2 − U_1 V_θ1)</code> (positif untuk pompa; terbalik untuk turbin) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan tangensial rotor <code>U_1 = ω r_1</code> dan <code>U_2 = ω r_2</code>. 2. Tentukan <code>V_θ1</code> dan <code>V_θ2</code> dari segitiga kecepatan. 3. Hitung daya <code>P</code> dan head Euler <code>H_E = P / (ṁ g)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Impeler pompa <code>ṁ = 20 kg/s</code>, masuk tanpa <em>swirl</em> (<code>V_θ1 = 0</code>), keluar <code>U_2 = 15 m/s</code>, <code>V_θ2 = 10 m/s</code>: <code>P = 20 × (15 × 10 − 0) = 3000 W</code> (<code>3 kW</code>), head teoritis <code>H_E = 3000 / (20 × 9,81) = 15,3 m</code>. Latihan: hitung <code>P</code> jika <code>V_θ2 = 12 m/s</code>. Jawaban: <code>3,6 kW</code>.</p>
<h4>Batas Cakupan</h4><p>Teori ideal tanpa kebocoran atau rugi gesekan disk.</p>
<h4>Keterkaitan</h4><p>Jembatan konseptual menuju buku pompa sentrifugal dan kompresor.</p>
<h4>Kesalahan umum</h4><p>Tertukar tanda daya keluar versus masuk saat berpindah dari soal pompa ke soal turbin.</p>
</details>
<details>
<summary><h3>D. Gaya Puntir pada Siku Pipa di Luar Bidang</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis momen torsi yang diterima sambungan flensa apabila siku pipa membelok keluar dari bidang pusat poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis momen torsi yang diterima sambungan flensa apabila siku pipa membelok keluar dari bidang pusat poros.</p>
<h4>Poin bahasan</h4><p>Selain gaya linier <code>R_x, R_y</code>, fluks momentum yang bekerja dengan lengan offset <code>L</code> menimbulkan momen puntir (<code>torque</code>) signifikan pada baut pengikat flensa pangkal.</p>
<h4>Definisi &amp; notasi</h4><p><code>M_flensa = L × (p_2 A_2 + ṁ V_2)</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung vektor gaya total pada bukaan ujung pipa. 2. Ukur jarak lengan tegak lurus <code>L</code> dari titik baut flensa ke sumbu bukaan keluar. 3. Kalikan untuk mengecek kapasitas baut terhadap lentur/puntir.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa keluar mendatar pada jarak lengan <code>L = 0,8 m</code> dari baut pangkal dengan gaya total <code>p_2 A_2 + ṁ V_2 = 2500 N</code>: momen pada flensa <code>M = 0,8 × 2500 = 2000 N·m</code>. Latihan: hitung <code>M</code> jika panjang lengan dikurangi menjadi <code>0,5 m</code>. Jawaban: <code>1250 N·m</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada beban momen statis akibat aliran; analisis tegangan baut ada di Buku Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Melengkapi verifikasi sambungan pipa Bab 4.</p>
<h4>Kesalahan umum</h4><p>Mendesain flensa hanya untuk menahan gaya geser tanpa memeriksa momen lentur akibat lengan offset.</p>
</details>
<details>
<summary><h3>E. Rangkuman Aplikasi Momentum Sudut pada Rekayasa</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan hubungan antara kecepatan tangensial, jari-jari, dan konversi energi pada sistem putar industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan hubungan antara kecepatan tangensial, jari-jari, dan konversi energi pada sistem putar industri.</p>
<h4>Poin bahasan</h4><p>Mulai dari penyemprot pertanian, baling-baling pendingin, hingga impeler pompa raksasa, seluruhnya tunduk pada satu hukum kekekalan yang sama: torsi selalu timbul ketika momen kecepatan tangensial <code>r V_θ</code> berubah.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δ(r V_θ) = T / ṁ</code> (prinsip universal seluruh mesin rotodinamik) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi sumbu putar. 2. Bandingkan <code>r V_θ</code> masuk dan keluar. 3. Simpulkan apakah energi mengalir <em>dari</em> fluida ke poros (turbin) atau <em>ke</em> fluida dari poros (pompa).</p>
<h4>Contoh &amp; latihan</h4><p>Bila <code>r_1 = 0,1 m, V_θ1 = 0</code> dan <code>r_2 = 0,2 m, V_θ2 = 8 m/s</code>, maka energi spesifik bertambah <code>Δ(rV_θ) = +1,6 m²/s</code> (peran pompa). Latihan: sebutkan tanda <code>Δ(rV_θ)</code> untuk turbin Francis. Jawaban: negatif (energi berpindah ke poros).</p>
<h4>Batas Cakupan</h4><p>Penutup pengantar momentum sudut sebelum studi aliran tak tunak Bab 10.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 9 dengan momentum linier Bab 1–6.</p>
<h4>Kesalahan umum</h4><p>Mengira energi hanya berubah saat magnitudo <code>|V|</code> berubah tanpa melihat perubahan jari-jari <code>r</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Momentum Aliran Tak Tunak (Unsteady) Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaktifkan kembali suku turunan waktu <code>d/dt</code> pada RTT untuk menganalisis akselerasi kolom air dalam pipa dan pengisian tangki.</p>
<details>
<summary><h3>A. Suku Penyimpanan Momentum Lokal pada Volume Kendali</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memahami makna fisis integral <code>d/dt ∫_CV (ρ V) d∀</code> ketika laju aliran berubah terhadap waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami makna fisis integral <code>d/dt ∫_CV (ρ V) d∀</code> ketika laju aliran berubah terhadap waktu.</p>
<h4>Poin bahasan</h4><p>Pada aliran tak tunak, sebagian gaya tekanan eksternal habis dipakai untuk <strong>mempercepat massa fluida</strong> di dalam pipa (<code>m_CV · dV/dt</code>) sebelum kecepatan tunak tercapai.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF_x = d(ρ A L V)/dt + (ṁ V)_out − (ṁ V)_in</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi panjang kolom fluida <code>L</code> di dalam CV. 2. Nyatakan laju perubahan kecepatan <code>dV/dt</code>. 3. Tambahkan suku inersia <code>ρ A L (dV/dt)</code> pada ruas kanan.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>L = 20 m</code>, <code>A = 0,01 m²</code> penuh air (<code>m_CV = 200 kg</code>) dipercepat <code>a = 1,5 m/s²</code>: gaya inersia tambahan <code>F_in = 200 × 1,5 = 300 N</code> (<code>Δp = 30 kPa</code>). Latihan: hitung <code>Δp</code> bila <code>L = 50 m</code>. Jawaban: <code>75 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus aliran tak tunak inkompresibel kolom kaku; gelombang akustik kompresibel di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi penurunan RTT Bab 1/B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan massa fluida di dalam pipa panjang saat katup dibuka atau pompa baru dinyalakan.</p>
</details>
<details>
<summary><h3>B. Akselerasi Kolom Fluida Saat Katup Dibuka</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan waktu yang dibutuhkan air dari tangki untuk mencapai <code>90%</code> kecepatan tunaknya ketika katup dibuka mendadak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan waktu yang dibutuhkan air dari tangki untuk mencapai <code>90%</code> kecepatan tunaknya ketika katup dibuka mendadak.</p>
<h4>Poin bahasan</h4><p>Selisih head tangki <code>H</code> dengan rugi gesek mendorong kolom air <code>L</code> hingga kecepatan mendekati nilai tunak <code>V_ss</code> mengikuti kurva asimtotik tangen hiperbolik <code>tanh()</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>L/g · dV/dt = H − (1 + K_L + f L/D) V²/(2g)</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan tunak <code>V_ss</code> dari head <code>H</code>. 2. Nyatakan konstanta waktu inersia <code>t_c = L V_ss / (2 g H)</code>. 3. Gunakan fungsi <code>tanh(t / t_c)</code> untuk melacak <code>V(t)</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki <code>H = 5 m</code>, pipa <code>L = 30 m</code> (abaikan rugi minor, <code>V_ss = √(2gH) = 9,90 m/s</code>): <code>t_c = (30 × 9,90)/(2 × 9,81 × 5) = 3,03 s</code>. Waktu mencapai <code>90% V_ss</code> (<code>arctanh(0,9) = 1,472</code>): <code>t = 4,46 s</code>. Latihan: hitung <code>t</code> jika <code>L</code> digandakan jadi <code>60 m</code>. Jawaban: <code>8,92 s</code>.</p>
<h4>Batas Cakupan</h4><p>Model pipa kaku 1D sederhana; tidak termasuk elastisitas dinding pipa.</p>
<h4>Keterkaitan</h4><p>Contoh klasik penyelesaian PDB nonlinier dari momentum tak tunak.</p>
<h4>Kesalahan umum</h4><p>Mengira aliran langsung melompat ke kecepatan tunak pada <code>t = 0</code> seketika katup terbuka.</p>
</details>
<details>
<summary><h3>C. Gaya pada Tangki Berjalan Selama Pengisian Air</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung gaya vertikal yang dibaca timbangan ketika jet air jatuh bebas mengisi tangki kosong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya vertikal yang dibaca timbangan ketika jet air jatuh bebas mengisi tangki kosong.</p>
<h4>Poin bahasan</h4><p>Selain berat air yang sudah terkumpul <code>W(t)</code>, timbangan juga menahan <strong>laju momentum jatuh</strong> <code>ṁ V_impact</code> dari aliran air yang menumbuk permukaan air di dalam tangki.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_timbangan(t) = W_tangki + ṁ g t + ṁ V_impact</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung kecepatan tumbukan jet <code>V_impact = √(V_0² + 2 g h)</code>. 2. Tambahkan suku berat akumulasi <code>ρ Q g t</code>. 3. Tambahkan suku impak <code>ṁ V_impact</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Tangki kosong <code>20 N</code> diisi air <code>ṁ = 2 kg/s</code> yang menumbuk pada <code>V_impact = 5 m/s</code> selama <code>t = 10 s</code>: <code>W_air = 2 × 9,81 × 10 = 196,2 N</code>, impak = <code>2 × 5 = 10 N</code>, sehingga bacaan timbangan <strong><code>226,2 N</code></strong>. Latihan: hitung lonjakan bacaan sesaat pada <code>t = 0+</code>. Jawaban: <code>30 N</code>.</p>
<h4>Batas Cakupan</h4><p>Permukaan air diasumsikan tidak naik drastis dibanding tinggi jatuh <code>h</code>.</p>
<h4>Keterkaitan</h4><p>Menghubungkan gaya impak Bab 5/A dengan massa berubah.</p>
<h4>Kesalahan umum</h4><p>Hanya menjumlahkan berat statis <code>W(t)</code> tanpa suku tumbukan <code>ṁ V_impact</code>.</p>
</details>
<details>
<summary><h3>D. Taksiran Cepat Lonjakan Tekanan Saat Penutupan Katup</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengenali mekanisme dasar munculnya tekanan berlebih ketika momentum pipa dihentikan terlalu cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali mekanisme dasar munculnya tekanan berlebih ketika momentum pipa dihentikan terlalu cepat.</p>
<h4>Poin bahasan</h4><p>Menutup katup dalam waktu <code>Δt</code> memaksa perubahan momentum <code>m_CV · V</code> berhenti seketika, menimbulkan gaya rata-rata <code>F ≈ ρ A L V / Δt</code>. Makin pendek <code>Δt</code>, makin berbahaya lonjakan tekanan yang muncul.</p>
<h4>Definisi &amp; notasi</h4><p><code>Δp_rata ≈ ρ L V / Δt</code> (pendekatan pipa kaku; batas atas akustik <code>Δp_max = ρ c V</code>) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung laju perlambatan <code>V / Δt</code>. 2. Evaluasi <code>Δp_rata</code>. 3. Periksa batas tekanan pipa dan perpanjang <code>Δt</code> bila berlebih.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <code>L = 100 m</code>, air <code>V = 2 m/s</code>, katup ditutup dalam <code>Δt = 2 s</code>: <code>Δp_rata = 1000 × 100 × 2 / 2 = 100 kPa</code>. Jika ditutup <code>0,2 s</code>, lonjakan naik <code>10×</code> menjadi <code>1000 kPa</code>. Latihan: hitung <code>Δp_rata</code> untuk <code>Δt = 5 s</code>. Jawaban: <code>40 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran dasar pipa kaku; analisis <em>water hammer</em> elastis penuh di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menjelaskan alasan operasional katup pipa pesat harus ditutup perlahan.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rumus pipa kaku untuk <code>Δt → 0</code> sehingga menghasilkan tekanan tak berhingga.</p>
</details>
<details>
<summary><h3>E. Osilasi Kolom Cairan pada Manometer Pipa-U</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan momentum tak tunak untuk menemukan periode ayunan alami cairan di dalam tabung U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan momentum tak tunak untuk menemukan periode ayunan alami cairan di dalam tabung U.</p>
<h4>Poin bahasan</h4><p>Saat permukaan cairan pipa-U disimpangkan <code>z</code> dari kesetimbangan, selisih berat kolom <code>2 ρ g A z</code> memicu gaya pemulih yang mengayunkan seluruh panjang kolom fluida <code>L</code> layaknya sistem pegas–massa.</p>
<h4>Definisi &amp; notasi</h4><p><code>ω_n = √(2 g / L)</code> dan periode <code>T = 2π √(L / 2g)</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur panjang total kolom cairan <code>L</code> di dalam pipa-U. 2. Evaluasi <code>ω_n = √(2 g / L)</code>. 3. Hitung periode ayunan <code>T = 2π / ω_n</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Manometer U berisi air sepanjang total <code>L = 0,8 m</code>: <code>ω_n = √(19,62 / 0,8) = 4,95 rad/s</code> → periode <code>T = 2π / 4,95 = 1,27 s</code>. Latihan: hitung <code>T</code> bila panjang kolom menjadi <code>1,8 m</code>. Jawaban: <code>1,90 s</code>.</p>
<h4>Batas Cakupan</h4><p>Mengabaikan redaman gesekan viskos dinding tabung.</p>
<h4>Keterkaitan</h4><p>Aplikasi elegan RTT tak tunak dengan kesamaan getaran harmonik.</p>
<h4>Kesalahan umum</h4><p>Memakai tinggi satu kaki <code>L/2</code> dalam rumus tanpa faktor <code>2</code> dari kedua sisi kolom.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Analisis Integral vs Diferensial dan Hukum Kekekalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan persamaan momentum integral (CV) berdampingan dengan persamaan Bernoulli dan persamaan energi untuk memecahkan masalah gabungan.</p>
<details>
<summary><h3>A. Sinergi Persamaan Kontinuitas, Bernoulli, dan Momentum</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun alur kerja standar tiga langkah untuk memecahkan hampir seluruh soal gaya pipa bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alur kerja standar tiga langkah untuk memecahkan hampir seluruh soal gaya pipa bertekanan.</p>
<h4>Poin bahasan</h4><p>Persamaan momentum sendiri sering memiliki dua besaran tak diketahui (<code>R_x</code> dan <code>p_2</code>). <strong>Kontinuitas</strong> menyumbang <code>V_2</code>, <strong>Bernoulli</strong> menyumbang <code>p_2</code>, dan barulah <strong>momentum</strong> mengunci nilai gaya reaksi <code>R_x</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Tiga persamaan kunci: <code>A_1 V_1 = A_2 V_2</code>; <code>p_1/ρg + V_1²/2g = p_2/ρg + V_2²/2g</code>; <code>ΣF = ṁ(V_2 − V_1)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selesaikan kecepatan dari kontinuitas. 2. Selesaikan tekanan dari Bernoulli. 3. Selesaikan gaya reaksi dari persamaan momentum.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>Q = 0,04 m³/s</code>, <code>A_1 = 0,02 m²</code>, <code>A_2 = 0,01 m²</code>: (1) <code>V_1 = 2 m/s, V_2 = 4 m/s</code>; (2) bila <code>p_1 = 100 kPa</code>, maka <code>p_2 = 100 − 6 = 94 kPa</code>; (3) substitusi ke momentum untuk <code>R_x</code>. Latihan: cek apakah tekanan turun saat pipa menyempit. Jawaban: ya, sebesar <code>6 kPa</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk fluida inkompresibel, inviscid (tanpa rugi minor) di antara penampang 1 dan 2.</p>
<h4>Keterkaitan</h4><p>Rangkuman metode baku pemecahan soal Bab 2–4.</p>
<h4>Kesalahan umum</h4><p>Langsung menerapkan Bernoulli pada daerah separasi atau tumbukan jet yang kehilangan banyak energi.</p>
</details>
<details>
<summary><h3>B. Kapan Energi Mekanik Tidak Kekal tetapi Momentum Kekal</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengidentifikasi fenomena lokal seperti loncatan hidrolik (<em>hydraulic jump</em>) dan ekspansi mendadak tempat momentum tetap eksak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi fenomena lokal seperti loncatan hidrolik (<em>hydraulic jump</em>) dan ekspansi mendadak tempat momentum tetap eksak.</p>
<h4>Poin bahasan</h4><p>Pusaran turbulen menghancurkan energi mekanik menjadi panas (<code>h_L &gt; 0</code>), namun <strong>momentum linier total</strong> tetap kekal karena tidak ada gaya luar tambahan yang tercipta oleh gesekan internal fluida.</p>
<h4>Definisi &amp; notasi</h4><p>Pada <em>hydraulic jump</em>: <code>y_2 / y_1 = ½ (−1 + √(1 + 8 Fr_1²))</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung bilangan Froude hulu <code>Fr_1 = V_1 / √(g y_1)</code>. 2. Pastikan aliran superkritis (<code>Fr_1 &gt; 1</code>). 3. Hitung kedalaman konjugat <code>y_2</code> dari persamaan momentum.</p>
<h4>Contoh &amp; latihan</h4><p>Saluran terbuka air dangkal <code>y_1 = 0,2 m</code>, <code>V_1 = 4 m/s</code>: <code>Fr_1 = 4 / √(1,962) = 2,86</code> (superkritis). Maka <code>y_2 = 0,1 (−1 + √(1 + 8 × 8,16)) = 0,715 m</code>. Latihan: hitung kecepatan hilir <code>V_2 = V_1 y_1 / y_2</code>. Jawaban: <code>1,12 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Fokus pada momentum loncatan; rincian aliran saluran terbuka ada di Buku Teknik Sipil.</p>
<h4>Keterkaitan</h4><p>Melengkapi contoh Borda–Carnot Bab 2/C.</p>
<h4>Kesalahan umum</h4><p>Mencoba mencari <code>y_2</code> pada loncatan hidrolik menggunakan persamaan Bernoulli tanpa suku kehilangan energi.</p>
</details>
<details>
<summary><h3>C. Perhitungan Gaya Hambat Benda Menggunakan Metode Jejak (<em>Wake</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan gaya <em>drag</em> sebuah silinder atau airfoil di terowongan angin dari pengukuran profil kecepatan di belakang benda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan gaya <em>drag</em> sebuah silinder atau airfoil di terowongan angin dari pengukuran profil kecepatan di belakang benda.</p>
<h4>Poin bahasan</h4><p>Alih-alih memasang timbangan di benda, gaya hambat total <code>F_D</code> dapat dihitung secara langsung dengan mengintegrasikan <strong>defisit momentum</strong> pada lapisan jejak (<em>wake</em>) di hilir benda.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_D = ρ ∫ u (U_∞ − u) dA</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan CV persegi besar yang memotong aliran bebas hulu (<code>U_∞</code>) dan bidang ukur hilir (<code>u(y)</code>). 2. Terapkan kekekalan massa untuk memperhitungkan aliran keluar samping. 3. Integrasikan defisit momentum.</p>
<h4>Contoh &amp; latihan</h4><p>Silinder di udara (<code>ρ = 1,2 kg/m³</code>, <code>U_∞ = 20 m/s</code>, lebar <code>b = 1 m</code>) memiliki defisit rata-rata berbentuk persegi <code>u = 12 m/s</code> selebar <code>h = 0,15 m</code>: <code>F_D = 1,2 × 12 × (20 − 12) × 0,15 = 17,3 N</code>. Latihan: hitung <code>C_D</code> jika diameter silinder <code>0,1 m</code>. Jawaban: <code>C_D = 0,72</code>.</p>
<h4>Batas Cakupan</h4><p>Metode integral momentum jejak; lapisan batas detail dibahas pada Buku 09.</p>
<h4>Keterkaitan</h4><p>Menghubungkan momentum fluida dengan eksperimen aerodinamika.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan fluida yang terdorong keluar ke sisi atas/bawah CV ketika menurunkan rumus jejak.</p>
</details>
<details>
<summary><h3>D. Hubungan Persamaan Momentum Integral dan Navier–Stokes</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memosisikan volume kendali terbatas (CV) sebagai bentuk integral dari persamaan diferensial Navier–Stokes.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memosisikan volume kendali terbatas (CV) sebagai bentuk integral dari persamaan diferensial Navier–Stokes.</p>
<h4>Poin bahasan</h4><p>Persamaan <strong>Navier–Stokes</strong> merupakan neraca momentum yang diterapkan pada elemen fluida infinitesimal (<code>dx dy dz</code>). Mengintegrasikan persamaan tersebut pada volume berhingga mengembalikan tepat persamaan CV RTT.</p>
<h4>Definisi &amp; notasi</h4><p><code>ρ (∂V/∂t + V·∇V) = −∇p + ρg + μ∇²V</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kenali kegunaan CV (cukup tahu kondisi masuk–keluar untuk gaya global). 2. Kenali kegunaan diferensial (mencari medan kecepatan dan tekanan rinci di tiap titik).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menghitung gaya baut siku pipa 90°, CV integral selesai dalam 3 baris aljabar, sedangkan simulasi Navier–Stokes (CFD) memerlukan jutaan sel komputasi. Latihan: sebutkan satu kasus yang <em>wajib</em> memakai bentuk diferensial/CFD. Jawaban: prediksi titik separasi atau distribusi tegangan geser lokal.</p>
<h4>Batas Cakupan</h4><p>Pengantar hubungan makro–mikro; CFD mendalam dibahas pada Buku 12.</p>
<h4>Keterkaitan</h4><p>Menempatkan Buku 05 dalam peta besar seri Mekanika Fluida.</p>
<h4>Kesalahan umum</h4><p>Menghabiskan waktu membangun simulasi CFD berat untuk soal gaya reaksi siku pipa sederhana.</p>
</details>
<details>
<summary><h3>E. Validasi Dimensi dan Konvensi Satuan SI</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memastikan setiap suku pada persamaan momentum konsisten bersatuan gaya (newton, <code>kg·m/s²</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan setiap suku pada persamaan momentum konsisten bersatuan gaya (newton, <code>kg·m/s²</code>).</p>
<h4>Poin bahasan</h4><p>Tiga suku utama <code>p A</code>, <code>ṁ V</code>, dan <code>ρ g ∀</code> wajib memiliki dimensi identik <strong><code>[M L T⁻²]</code></strong>. Pengecekan dimensi cepat menangkap kesalahan konversi <code>kPa</code> ke <code>Pa</code> atau <code>L/s</code> ke <code>m³/s</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>[p A] = Pa·m² = N</code>; <code>[ṁ V] = (kg/s)(m/s) = N</code>; <code>[ρ g ∀] = (kg/m³)(m/s²)(m³) = N</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Konversi seluruh tekanan ke <code>Pa</code> (<code>×1000</code> dari kPa, <code>×10⁵</code> dari bar). 2. Konversi debit ke <code>m³/s</code> (<code>÷1000</code> dari L/s). 3. Periksa setiap suku menghasilkan <code>N</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Kesalahan lupa mengonversi <code>p = 200 kPa</code> menjadi <code>200.000 Pa</code> membuat gaya tekan terbaca <code>2 N</code> alih-alih <code>2000 N</code> (meleset faktor <code>1000×</code>). Latihan: konversi <code>150 L/min</code> menjadi <code>m³/s</code>. Jawaban: <code>0,0025 m³/s</code>.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh perhitungan rekayasa fluida Buku 05–12.</p>
<h4>Keterkaitan</h4><p>Persiapan konsep analisis dimensi formal pada Buku 06.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan <code>kPa</code> pada suku <code>p A</code> dengan satuan <code>N</code> pada suku <code>ṁ V</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kerangka Acuan Bergerak dan Berakselerasi — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menerapkan persamaan momentum ketika volume kendali bergerak berkecepatan konstan maupun mengalami percepatan <code>a_CV</code>.</p>
<details>
<summary><h3>A. CV Bergerak Berkecepatan Konstan (Inersial)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung gaya dengan tetap berada di kerangka inersial ketika kendaraan atau sudu bergerak pada laju konstan <code>U</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya dengan tetap berada di kerangka inersial ketika kendaraan atau sudu bergerak pada laju konstan <code>U</code>.</p>
<h4>Poin bahasan</h4><p>Selama kecepatan CV konstan (<code>a_CV = 0</code>), tidak ada gaya fiktif yang muncul. Cukup ganti seluruh vektor kecepatan fluida dengan <strong>kecepatan relatif terhadap CV (<code>V_r = V − V_CV</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF = ∫_CS ρ V_r (V_r · n̂) dA</code> (valid untuk semua <code>V_CV = konstan</code>) (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kurangi setiap vektor kecepatan absolut dengan vektor <code>V_CV</code>. 2. Hitung <code>ṁ_r = ρ A V_r</code>. 3. Selesaikan gaya reaksi seperti kasus CV diam.</p>
<h4>Contoh &amp; latihan</h4><p>Kereta pemadam bergerak <code>+10 m/s</code> sambil menyemprotkan air ke belakang pada <code>V_r = −25 m/s</code> (<code>ṁ_r = 20 kg/s</code>): gaya dorong reaktif ke depan <code>F = 20 × 25 = 500 N</code>. Latihan: hitung kecepatan absolut air terhadap tanah. Jawaban: <code>−15 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Khusus kerangka bergerak seragam; percepatan <code>a_CV ≠ 0</code> dibahas di subbab 12/B.</p>
<h4>Keterkaitan</h4><p>Dasar teoretis bagi sudu bergerak Bab 6 dan turbojet Bab 7.</p>
<h4>Kesalahan umum</h4><p>Mencampur kecepatan absolut di satu bukaan dan kecepatan relatif di bukaan lainnya dalam satu persamaan.</p>
</details>
<details>
<summary><h3>B. CV Berakselerasi Linear (Non-Inersial)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menambahkan suku koreksi percepatan <code>−m_CV · a_CV</code> ketika CV ikut melaju dipercepat bersama roket atau kereta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menambahkan suku koreksi percepatan <code>−m_CV · a_CV</code> ketika CV ikut melaju dipercepat bersama roket atau kereta.</p>
<h4>Poin bahasan</h4><p>Dalam kerangka acuan yang berakselerasi sebesar <code>a_CV</code>, hukum kedua Newton menuntut pengurangan suku percepatan kerangka terhadap seluruh massa di dalam CV.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF − ∫_CV ρ a_CV d∀ = d/dt ∫_CV ρ V_r d∀ + ∫_CS ρ V_r (V_r · n̂) dA</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi total massa di dalam CV (<code>m_struktur + m_fluida</code>). 2. Evaluasi suku gaya dorong fluida <code>ṁ_r V_r</code>. 3. Selesaikan percepatan sesaat <code>a_CV</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Troli bermassa total <code>500 kg</code> didorong semburan belakang <code>ṁ_e = 5 kg/s</code>, <code>V_r = 40 m/s</code>: <code>a_CV = (5 × 40) / 500 = 0,4 m/s²</code>. Latihan: hitung <code>a_CV</code> bila massa troli turun menjadi <code>400 kg</code>. Jawaban: <code>0,5 m/s²</code>.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada gerak translasi lurus; percepatan Coriolis/sentrifugal di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menjelaskan dinamika awal peluncuran roket Bab 7/E.</p>
<h4>Kesalahan umum</h4><p>Melupakan massa bahan bakar sisa yang masih berada di dalam tangki saat menghitung <code>a_CV</code>.</p>
</details>
<details>
<summary><h3>C. Pendorong Jet Air pada Perahu Kecil (<em>Watercraft</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis gaya dorong dan efisiensi propulsi perahu berpompa jet air.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis gaya dorong dan efisiensi propulsi perahu berpompa jet air.</p>
<h4>Poin bahasan</h4><p>Perahu menghisap air dari haluan (kecepatan relatif masuk <code>V_boat</code>) dan memompakannya keluar lewat nozel buritan pada kecepatan relatif <code>V_j</code>. Dorongan neto muncul karena <code>V_j &gt; V_boat</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>T = ṁ (V_j − V_boat)</code> (dengan <code>ṁ = ρ A_j V_j</code>) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung debit <code>Q = A_j V_j</code> melalui nozel buritan. 2. Hitung selisih kecepatan <code>(V_j − V_boat)</code>. 3. Evaluasi dorongan neto <code>T</code> dan daya dorong berguna <code>P_u = T · V_boat</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Perahu melaju <code>V_boat = 10 m/s</code>, menghisap lalu membuang air <code>Q = 0,2 m³/s</code> (<code>ṁ = 200 kg/s</code>) dengan <code>V_j = 25 m/s</code>: <code>T = 200(25 − 10) = 3000 N</code>, daya berguna <code>P_u = 30 kW</code>. Latihan: hitung efisiensi propulsif <code>2/(1 + V_j/V_boat)</code>. Jawaban: <code>57,1%</code>.</p>
<h4>Batas Cakupan</h4><p>Abaikan hambatan lambung untuk perhitungan dorongan murni.</p>
<h4>Keterkaitan</h4><p>Aplikasi sipil–kelautan dari konsep turbojet Bab 7/A.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>V_j</code> tunggal tanpa mengurangkan <code>V_boat</code> ketika menghitung dorongan perahu berjalan.</p>
</details>
<details>
<summary><h3>D. Gerak Mobil Berbasis Semprotan Air vs Udara</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan gaya dorong jet fluida berbeda densitas pada debit volumetrik yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan gaya dorong jet fluida berbeda densitas pada debit volumetrik yang sama.</p>
<h4>Poin bahasan</h4><p>Pada kecepatan nozel <code>V</code> dan luas <code>A</code> yang sama, gaya dorong <code>ρ A V²</code> berbanding lurus dengan <strong>densitas fluida <code>ρ</code></strong>. Karena air <code>~830×</code> lebih padat daripada udara, jet air berdiameter kecil menghasilkan gaya sangat besar.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_air / F_udara = ρ_air / ρ_udara ≈ 998 / 1,2 ≈ 832</code> (pada <code>A</code> dan <code>V</code> identik) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Pastikan luas dan kecepatan pancaran dibandingkan setara. 2. Hitung rasio massa jenis <code>ρ</code>. 3. Tunjukkan pengaruhnya terhadap gaya dorong dan daya jet.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel <code>A = 0,002 m²</code>, <code>V = 20 m/s</code>: udara (<code>ρ = 1,2 kg/m³</code>) → <code>F = 0,96 N</code>; air (<code>ρ = 1000 kg/m³</code>) → <code>F = 800 N</code>. Latihan: berapa kecepatan jet udara agar menyamai gaya <code>800 N</code> tersebut? Jawaban: <code>577 m/s</code> (supersonik!).</p>
<h4>Batas Cakupan</h4><p>Asumsi aliran inkompresibel sebagai pembanding konseptual.</p>
<h4>Keterkaitan</h4><p>Memperkuat intuisi pengaruh <code>ρ</code> dalam desain sistem propulsi.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan besar gaya dorong hanya bergantung pada kecepatan pancaran tanpa melihat densitas.</p>
</details>
<details>
<summary><h3>E. Baling-Baling dan Teori Momentum Cakram Aktuator</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan model <em>actuator disk</em> untuk menurunkan daya minimum ideal bagi baling-baling atau rotor helikopter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan model <em>actuator disk</em> untuk menurunkan daya minimum ideal bagi baling-baling atau rotor helikopter.</p>
<h4>Poin bahasan</h4><p>Baling-baling dimodelkan sebagai cakram tipis berluas <code>A</code> yang menaikkan tekanan secara tiba-tiba dan mempercepat udara dari <code>V_0</code> menjadi <code>V_slip</code> melalui kecepatan rata-rata <code>V_d = (V_0 + V_slip)/2</code> di cakram.</p>
<h4>Definisi &amp; notasi</h4><p><code>T = ρ A V_d (V_slip − V_0)</code>; pada kondisi melayang (<em>hover</em> <code>V_0 = 0</code>): <code>P_min = T √(T / (2 ρ A))</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tentukan beban dorong <code>T</code> (sama dengan berat helikopter saat <em>hover</em>). 2. Hitung luas sapuan rotor <code>A = π R²</code>. 3. Evaluasi <code>P_min</code> dan kecepatan imbas <code>v_i = √(T / (2 ρ A))</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Drone <code>m = 2 kg</code> (<code>T = 19,62 N</code>) memiliki total luas sapuan 4 rotor <code>A = 0,25 m²</code> di udara <code>ρ = 1,2 kg/m³</code>: <code>v_i = √(19,62 / 0,6) = 5,72 m/s</code>, daya melayang ideal minimum <code>P_min = 19,62 × 5,72 = 112 W</code>. Latihan: berapa <code>P_min</code> jika luas rotor digandakan jadi <code>0,5 m²</code>? Jawaban: <code>79,3 W</code> (lebih hemat <code>29%</code>).</p>
<h4>Batas Cakupan</h4><p>Teori momentum ideal Rankine–Froude; tidak termasuk rugi profil bilah (<em>blade element</em>).</p>
<h4>Keterkaitan</h4><p>Aplikasi menakjubkan persamaan momentum pada aerodinamika helikopter &amp; drone.</p>
<h4>Kesalahan umum</h4><p>Menghitung kecepatan udara keluar di bawah rotor sama dengan <code>v_i</code> alih-alih <code>2 v_i</code>.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Aplikasi Momentum pada Sistem Pendingin dan Pemadam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji prinsip momentum pada dua bidang utilitas industri yang akrab: sistem pemadam kebakaran dan menara/kipas pendingin.</p>
<details>
<summary><h3>A. Gaya Balik (<em>Recoil</em>) pada Selang dan Monitor Pemadam</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung beban fisik yang harus ditahan operator pemadam kebakaran atau dudukan <em>fire monitor</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung beban fisik yang harus ditahan operator pemadam kebakaran atau dudukan <em>fire monitor</em>.</p>
<h4>Poin bahasan</h4><p>Karena air dipancarkan pada debit dan kecepatan tinggi, nozel memberikan gaya dorong balik sebesar <strong><code>F_recoil = ṁ V_exit</code></strong> (bila dihitung dari CV di ujung bebas nozel).</p>
<h4>Definisi &amp; notasi</h4><p><code>F_recoil ≈ 2 A_nozel p_nozel</code> (pendekatan praktis industri untuk <code>V_2 = √(2p/ρ)</code>) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Ukur tekanan operasi nozel <code>p_n</code> dan diameter ujung <code>d_n</code>. 2. Evaluasi <code>A_n = π d_n² / 4</code>. 3. Gunakan rumus praktis <code>F_recoil ≈ 2 A_n p_n</code> (atau tepat via Bab 3/A).</p>
<h4>Contoh &amp; latihan</h4><p>Nozel <code>d = 0,038 m</code> (<code>A = 0,001134 m²</code>) pada tekanan <code>p = 600 kPa</code>: <code>F_recoil ≈ 2 × 0,001134 × 600.000 = 1361 N</code> (setara mengangkat <code>139 kg</code>!). Latihan: mengapa monitor tetap dipasang pada truk? Jawaban: karena gaya balik melampaui kekuatan dua operator berdiri.</p>
<h4>Batas Cakupan</h4><p>Pendekatan aliran bebas horizontal; tidak termasuk gaya gesek sepanjang selang.</p>
<h4>Keterkaitan</h4><p>Aplikasi keselamatan kerja langsung dari Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan luas penampang pangkal selang alih-alih luas ujung nozel pada rumus praktis <code>2 A p</code>.</p>
</details>
<details>
<summary><h3>B. Gaya Dorong pada Kipas Saluran (<em>Ducted Fan</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menganalisis kenaikan tekanan dan gaya dorong yang disumbang selubung (<em>shroud</em>) pada kipas pendingin industri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis kenaikan tekanan dan gaya dorong yang disumbang selubung (<em>shroud</em>) pada kipas pendingin industri.</p>
<h4>Poin bahasan</h4><p>Kipas berdiameter <code>D</code> di dalam saluran lurus menciptakan lompatan tekanan <code>Δp_kipas</code> yang harus ditahan oleh dudukan motor terhadap struktur saluran.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_dudukan = Δp_kipas · A_saluran</code> (karena <code>V_in = V_out</code> di dalam saluran seragam) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi luas saluran <code>A</code>. 2. Ukur beda tekanan statis sebelum dan sesudah kipas (<code>Δp</code>). 3. Kalikan untuk beban aksial bantalan motor.</p>
<h4>Contoh &amp; latihan</h4><p>Kipas saluran <code>D = 0,8 m</code> (<code>A = 0,503 m²</code>) menghasilkan <code>Δp = 400 Pa</code>: gaya aksial ke belakang pada dudukan motor <code>F = 400 × 0,503 = 201 N</code>. Latihan: hitung gaya bila <code>Δp = 750 Pa</code>. Jawaban: <code>377 N</code>.</p>
<h4>Batas Cakupan</h4><p>Aliran dianggap seragam dan inkompresibel (kenaikan tekanan udara rendah <code>&lt; 2 kPa</code>).</p>
<h4>Keterkaitan</h4><p>Penerapan kebalikan dari katup Bab 2/E.</p>
<h4>Kesalahan umum</h4><p>Menerapkan rumus jet bebas tanpa memperhitungkan beda tekanan statis di dalam saluran.</p>
</details>
<details>
<summary><h3>C. Pancaran Pemotong Air Bertekanan Tinggi (<em>Waterjet</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung kecepatan semburan dan gaya impak pada mesin <em>waterjet cutter</em> skala manufaktur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kecepatan semburan dan gaya impak pada mesin <em>waterjet cutter</em> skala manufaktur.</p>
<h4>Poin bahasan</h4><p>Pada tekanan pompa <code>p = 300–400 MPa</code> melalui orifis intan <code>d ≈ 0,1–0,3 mm</code>, air keluar mendekati kecepatan supersonik di udara dan memusatkan seluruh momentumnya pada luas mikroskopis.</p>
<h4>Definisi &amp; notasi</h4><p><code>V_jet ≈ √(2 p / ρ)</code> dan <code>F_impak ≈ 2 p A_orifis</code> (asumsi ideal inkompresibel) (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung luas orifis <code>A = π d² / 4</code>. 2. Taksir <code>V_jet</code> dari tekanan pompa. 3. Hitung gaya impak pada benda kerja untuk merancang klem meja.</p>
<h4>Contoh &amp; latihan</h4><p>Waterjet <code>p = 300 MPa</code>, <code>d = 0,2 mm</code> (<code>A = 3,14×10⁻⁸ m²</code>): <code>V_jet ≈ 775 m/s</code> (sebenarnya sedikit turun karena kompresibilitas), <code>F_impak ≈ 2 × 3×10⁸ × 3,14×10⁻⁸ = 18,8 N</code>. Latihan: hitung tekanan kontak rata-rata pada area impak. Jawaban: sangat tinggi (~<code>600 MPa</code>).</p>
<h4>Batas Cakupan</h4><p>Taksiran ideal; pada <code>p &gt; 100 MPa</code>, efek kompresibilitas air menurunkan <code>V_jet</code> aktual.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kontras antara gaya total kecil dan tekanan lokal ekstrem.</p>
<h4>Kesalahan umum</h4><p>Menolak efektivitas <em>waterjet</em> karena mengira gaya total <code>19 N</code> terlalu kecil untuk memotong baja.</p>
</details>
<details>
<summary><h3>D. Pembersih Tekanan Tinggi (<em>Pressure Washer</em>)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membandingkan sudut semprot kipas <code>0°</code>, <code>15°</code>, dan <code>40°</code> berdasarkan kerapatan momentum tumbukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan sudut semprot kipas <code>0°</code>, <code>15°</code>, dan <code>40°</code> berdasarkan kerapatan momentum tumbukan.</p>
<h4>Poin bahasan</h4><p>Gaya total jet tetap sekitar <code>ṁ V</code>, namun ketika nozel melebar membentuk kipas, luas area tumbukan membesar sehingga <strong>tekanan impak</strong> per milimeter persegi turun drastis.</p>
<h4>Definisi &amp; notasi</h4><p><code>p_impak ≈ F_n / A_tumbuk</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya total <code>F = ṁ V cos θ_rata</code>. 2. Taksir luas jejak semprotan <code>A_tumbuk</code> pada jarak kerja tertentu. 3. Bandingkan tekanan efektif untuk tiap sudut nozel.</p>
<h4>Contoh &amp; latihan</h4><p>Semburan <code>F = 30 N</code> pada area <code>0°</code> (<code>A = 10 mm²</code>) menghasilkan <code>3 MPa</code> (bisa merusak cat kayu). Saat dilebarkan ke <code>40°</code> (<code>A = 300 mm²</code>), tekanan turun <code>30×</code> menjadi <code>0,1 MPa</code>. Latihan: hitung tekanan pada <code>A = 50 mm²</code>. Jawaban: <code>0,6 MPa</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan rata-rata distribusi tekanan tumbukan jet.</p>
<h4>Keterkaitan</h4><p>Penerapan praktis konsep tekanan impak dari Bab 5/A.</p>
<h4>Kesalahan umum</h4><p>Menempatkan ujung nozel <code>0°</code> terlalu dekat ke permukaan lunak tanpa memperhitungkan konsentrasi momentum.</p>
</details>
<details>
<summary><h3>E. Sistem Tirai Air dan Pendinginan Semprot</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menaksir debit semburan dan gaya reaksi pada pipa <em>header</em> berlubang banyak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menaksir debit semburan dan gaya reaksi pada pipa <em>header</em> berlubang banyak.</p>
<h4>Poin bahasan</h4><p>Pipa <em>header</em> pendingin atau pemadam dilengkapi <code>N</code> nozel identik. Gaya dorong balik total ke belakang pada gantungan pipa sama dengan jumlah seluruh reaksi nozel individu.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_total = Σ F_i = N · (ṁ_i V_exit)</code> (bila aliran keluar seragam di seluruh nozel) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya reaksi satu nozel tunggal. 2. Kalikan dengan jumlah nozel <code>N</code>. 3. Pastikan dudukan pipa mampu menahan beban lateral tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa <em>header</em> berisi <code>N = 12</code> nozel, masing-masing memancarkan <code>ṁ_i = 0,8 kg/s</code> pada <code>V = 12 m/s</code>: gaya total <code>F = 12 × 0,8 × 12 = 115,2 N</code>. Latihan: hitung <code>F_total</code> bila tekanan dinaikkan sehingga <code>V = 18 m/s</code> (<code>ṁ_i = 1,2 kg/s</code>). Jawaban: <code>259,2 N</code>.</p>
<h4>Batas Cakupan</h4><p>Asumsi distribusi tekanan merata sepanjang <em>header</em> tanpa rugi gesek dominan.</p>
<h4>Keterkaitan</h4><p>Menutup rangkaian studi kasus aplikasi harian.</p>
<h4>Kesalahan umum</h4><p>Hanya merancang gantungan pipa untuk menahan berat mati pipa tanpa menghitung reaksi pancaran.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Teknik Penyelesaian Kasus Kompleks dan Strategi Volume Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca memilih batas volume kendali yang paling sederhana serta menyelesaikan masalah pipa bercabang dan sambungan multi-arah.</p>
<details>
<summary><h3>A. Aturan Emas Memilih Batas Volume Kendali (CV)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyusun empat aturan pemilihan permukaan kendali agar persamaan momentum sesingkat dan sebersih mungkin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun empat aturan pemilihan permukaan kendali agar persamaan momentum sesingkat dan sebersih mungkin.</p>
<h4>Poin bahasan</h4><p>Pilih CV yang: (1) memotong aliran tegak lurus pada profil seragam; (2) memotong tepat pada baut/tumpuan yang gayanya dicari; (3) berada di udara atmosfer (<code>p_g = 0</code>) bila mungkin; dan (4) menghindari daerah pusaran lokal.</p>
<h4>Definisi &amp; notasi</h4><p>Kualitas pemilihan CV menentukan jumlah besaran tak diketahui dalam sistem aljabar (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Lingkari fluida sekaligus potongan padat bila ingin mencari gaya baut luar. 2. Pisahkan CV hanya pada fluida bila ingin mencari gaya gesek dinding dalam. 3. Periksa semua sisi apakah terkena <code>p_g</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menghitung gaya angkur pada siku 90° berflensa, memilih CV yang memotong baut angkur langsung memunculkan <code>R_x, R_y</code> tanpa perlu mengintegralkan tekanan sepanjang dinding lengkung dalam siku. Latihan: di mana sebaiknya CV memotong aliran keluar nozel? Jawaban: tepat di bidang mulut nozel tempat <code>p_g = 0</code>.</p>
<h4>Batas Cakupan</h4><p>Panduan metodologi pemodelan; berlaku di seluruh Buku 05.</p>
<h4>Keterkaitan</h4><p>Merangkum strategi kerja Bab 1–13.</p>
<h4>Kesalahan umum</h4><p>Menggambar CV melengkung mengikuti kontur dalam siku sehingga harus mengintegralkan distribusi tekanan tak diketahui.</p>
</details>
<details>
<summary><h3>B. Gaya pada Sambungan T dan Silang Multi-Arah</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan penjumlahan vektor multi-cabang pada sambungan pipa empat arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan penjumlahan vektor multi-cabang pada sambungan pipa empat arah.</p>
<h4>Poin bahasan</h4><p>Persamaan momentum 2D tetap linear dan aditif: jumlahkan seluruh gaya tekanan masuk pada keempat bukaan, kurangkan momentum masuk, dan tambahkan momentum keluar.</p>
<h4>Definisi &amp; notasi</h4><p><code>Σ(p_in A_in n̂_in) + R = Σ(ṁ_out V_out) − Σ(ṁ_in V_in)</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat tabel kecil berisi kolom: lubang, <code>ṁ</code>, <code>p_g A</code>, <code>V_x</code>, <code>V_y</code>, arah masuk/keluar. 2. Jumlahkan kolom <code>x</code> dan kolom <code>y</code> terpisah. 3. Hitung resultan <code>R</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan T (<code>1</code> masuk <code>+x</code>, <code>2</code> keluar <code>+x</code>, <code>3</code> keluar <code>+y</code>), <code>A = 0,01 m²</code> sama semua, <code>p_1 = p_2 = p_3 = 100 kPa</code>, <code>ṁ_1 = 20 kg/s</code>, <code>ṁ_2 = 12 kg/s</code>, <code>ṁ_3 = 8 kg/s</code>: <code>R_x = 12(1,2) − 20(2) − (1000 − 1000) = −25,6 N</code>; <code>R_y = 8(0,8) + 1000 = +1006,4 N</code>. Latihan: periksa kekekalan massa <code>ṁ_1 = ṁ_2 + ṁ_3</code>. Jawaban: <code>20 = 12 + 8</code> (sesuai).</p>
<h4>Batas Cakupan</h4><p>Khusus bidang datar 2D; cabang 3D menambah komponen sumbu <code>z</code> dengan prosedur sama.</p>
<h4>Keterkaitan</h4><p>Memperluas cabang Y Bab 3/E ke sistem distribusi rumit.</p>
<h4>Kesalahan umum</h4><p>Lupa membalik tanda tekanan masuk ketika satu cabang berbalik arah menjadi keluaran.</p>
</details>
<details>
<summary><h3>C. Analisis Siku Bertingkat dan Penentuan Momen Tumpuan</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan beberapa segmen belokan dalam satu CV besar untuk mencari reaksi pondasi tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan beberapa segmen belokan dalam satu CV besar untuk mencari reaksi pondasi tunggal.</p>
<h4>Poin bahasan</h4><p>Keunggulan metode volume kendali adalah kemampuan <strong>menelan seluruh kerumitan internal</strong>. Untuk mencari reaksi baut alas rangka pipa bertingkat, cukup tarik satu kotak CV besar melingkupi keseluruhan rangka.</p>
<h4>Definisi &amp; notasi</h4><p><code>ΣF_eksternal = (ṁ V)_keluar_akhir − (ṁ V)_masuk_awal</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tarik kotak CV besar mencakup semua belokan perantara. 2. Abaikan gaya internal antar-flensa di dalam CV. 3. Masukkan hanya bukaan awal masuk dan akhir keluar.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa berkelok-kelok naik lalu balik <code>180°</code> dan keluar kembali pada arah berlawanan (<code>V_1 = +4 m/s</code>, <code>V_2 = −4 m/s</code>, <code>ṁ = 25 kg/s</code>, <code>p_1 = p_2 = 100 kPa</code>, <code>A = 0,00625 m²</code>): <code>R_x = 25(−4 − 4) − 2(625) = −1450 N</code> (fluida mendorong rangka <code>1450 N</code> ke <code>+x</code>). Latihan: apakah belokan tengah mengubah gaya total rangka? Jawaban: tidak, hanya gaya internalnya.</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk gaya global pondasi; tidak memberi gaya lokal di tiap flensa dalam.</p>
<h4>Keterkaitan</h4><p>Menunjukkan efisiensi luar biasa pendekatan CV menyeluruh.</p>
<h4>Kesalahan umum</h4><p>Menghitung satu per satu lima belokan berurutan padahal soal hanya menanyakan gaya pondasi utama.</p>
</details>
<details>
<summary><h3>D. Aliran Menyimpang dengan Kehilangan Gesekan Terukur</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggunakan nilai penurunan tekanan terukur (<code>Δp_meas</code>) bersama persamaan momentum tanpa perlu mengasumsikan aliran ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan nilai penurunan tekanan terukur (<code>Δp_meas</code>) bersama persamaan momentum tanpa perlu mengasumsikan aliran ideal.</p>
<h4>Poin bahasan</h4><p>Dalam sistem pabrik nyata, pengukur tekanan dipasang tepat di hulu dan hilir peralatan. Memasukkan langsung bacaan <strong><code>p_1</code> dan <code>p_2</code> terukur</strong> ke persamaan momentum otomatis menangkap seluruh rugi gesek dan turbulensi.</p>
<h4>Definisi &amp; notasi</h4><p>Tidak diperlukan asumsi Bernoulli bila <code>p_1</code> dan <code>p_2</code> diketahui langsung dari <em>pressure gauge</em> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Baca tekanan gauge <code>p_1</code> dan <code>p_2</code> dari instrumen. 2. Ukur debit <code>Q</code> lewat <em>flowmeter</em>. 3. Hitung gaya <code>R_x, R_y</code> langsung dari persamaan momentum.</p>
<h4>Contoh &amp; latihan</h4><p>Siku 90° (<code>A = 0,02 m²</code>, <code>Q = 0,04 m³/s</code>, <code>V = 2 m/s</code>) mencatat <code>p_1 = 220 kPa</code> dan <code>p_2 = 195 kPa</code> (terdapat rugi gesek <code>25 kPa</code>): <code>R_x = −4400 − 80 = −4480 N</code>, <code>R_y = 3900 + 80 = +3980 N</code>. Latihan: bandingkan dengan hitungan ideal <code>p_2 = 220 kPa</code>. Jawaban: selisih <code>R_y</code> sebesar <code>500 N</code>.</p>
<h4>Batas Cakupan</h4><p>Akurasi bergantung pada ketepatan kalibrasi instrumen tekanan.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori buku teks dengan pengukuran lapangan.</p>
<h4>Kesalahan umum</h4><p>Tetap menimpa nilai <code>p_2</code> terukur memakai hasil Bernoulli ideal.</p>
</details>
<details>
<summary><h3>E. Pemeriksaan Mandiri: 5 Langkah Audit Hitungan Momentum</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyediakan daftar periksa singkat guna menangkap kesalahan tanda, satuan, dan geometri sebelum menyerahkan hasil desain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan daftar periksa singkat guna menangkap kesalahan tanda, satuan, dan geometri sebelum menyerahkan hasil desain.</p>
<h4>Poin bahasan</h4><p>Lima pertanyaan audit wajib: (1) Apakah CV tertutup rapat? (2) Apakah tekanan <em>gauge</em> dipakai konsisten? (3) Apakah arah <code>p A</code> menekan <em>masuk</em> CV? (4) Apakah semua kecepatan diproyeksikan dengan tanda? (5) Apakah gaya pada struktur adalah lawan tanda <code>R</code>?</p>
<h4>Definisi &amp; notasi</h4><p>Kepatuhan 5 langkah audit mengurangi kesalahan tanda gaya hingga mendekati nol (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cek satuan (semua dalam <code>N</code>). 2. Cek batas ekstrem (<code>Q = 0</code> harus kembali ke gaya hidrostatik murni!). 3. Cek kewajaran arah fisik dorongan air.</p>
<h4>Contoh &amp; latihan</h4><p>Uji batas <code>Q = 0</code> pada belokan 90°: bila rumus memberi <code>R_x = −p_1 A_1</code>, berarti tanda tekanan sudah benar. Jika memberi <code>0</code>, pasti ada kesalahan konsep. Latihan: uji batas <code>θ = 0°</code> pada rumus siku <code>2(pA + ṁV) sin(θ/2)</code>. Jawaban: <code>0 N</code> (lurus tanpa dorongan).</p>
<h4>Batas Cakupan</h4><p>Prosedur kendali mutu analisis rekayasa.</p>
<h4>Keterkaitan</h4><p>Menyiapkan transisi menuju uji komputasi Bab 15.</p>
<h4>Kesalahan umum</h4><p>Langsung menerima angka keluaran tanpa memeriksa kewajaran arah dorong air.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pendekatan Komputasi Sederhana dengan Python</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pemanfaatan skrip Python sederhana untuk mengotomasi evaluasi sensitivitas sudut belokan, rasio kecepatan sudu, dan gaya nozel.</p>
<details>
<summary><h3>A. Skrip Parameterik Gaya Belokan terhadap Sudut <code>θ</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memetakan kurva gaya total <code>F_siku(θ)</code> dari <code>0°</code> hingga <code>180°</code> untuk pemilihan blok angkur cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan kurva gaya total <code>F_siku(θ)</code> dari <code>0°</code> hingga <code>180°</code> untuk pemilihan blok angkur cepat.</p>
<h4>Poin bahasan</h4><p>Dengan menghitung rumus <code>2(pA + ṁV) sin(θ/2)</code> pada larik <code>np.linspace(0, 180, 181)</code>, insinyur langsung memperoleh grafik lonjakan beban untuk semua ukuran siku standar (<code>15°, 30°, 45°, 60°, 90°, 180°</code>).</p>
<h4>Definisi &amp; notasi</h4><p>Implementasi Python memakai fungsi <code>np.sin(np.deg2rad(theta / 2))</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan <code>p, D, Q, rho</code>. 2. Hitung <code>A, V, m_dot</code>. 3. Evaluasi array gaya terhadap <code>theta</code> dan simpan tabel ringkas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>p = 200 kPa</code>, <code>D = 0,2 m</code>, <code>Q = 0,05 m³/s</code>: <code>pA = 6283 N</code>, <code>ṁV = 79,6 N</code>, sehingga <code>F_siku(45°) = 4868 N</code>, <code>F_siku(90°) = 8999 N</code>, <code>F_siku(180°) = 12.725 N</code>. Latihan: ubah <code>D</code> jadi <code>0,15 m</code> dan amati kenaikan kontribusi <code>ṁV</code>. Jawaban: <code>ṁV</code> naik menjadi <code>141,5 N</code>.</p>
<h4>Batas Cakupan</h4><p>Skrip perhitungan aljabar 1D/2D; bukan simulasi CFD.</p>
<h4>Keterkaitan</h4><p>Mempercepat evaluasi tabel desain Bab 4.</p>
<h4>Kesalahan umum</h4><p>Memasukkan sudut dalam derajat langsung ke <code>np.sin()</code> tanpa konversi <code>np.deg2rad()</code>.</p>
</details>
<details>
<summary><h3>B. Optimasi Numerik Daya Sudu Turbin dengan Berbagai Nilai <code>k</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memvisualisasikan bagaimana rugi gesekan mangkok <code>k &lt; 1</code> menggeser puncak daya dan efisiensi roda Pelton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memvisualisasikan bagaimana rugi gesekan mangkok <code>k &lt; 1</code> menggeser puncak daya dan efisiensi roda Pelton.</p>
<h4>Poin bahasan</h4><p>Plot kurva efisiensi <code>η(U/V_1)</code> terhadap rasio <code>U/V_1 ∈ [0, 1]</code> untuk beberapa nilai <code>k = 1,0; 0,9; 0,8</code> memperlihatkan kurva parabolik simetris dengan puncak di <code>U/V_1 = 0,5</code>.</p>
<h4>Definisi &amp; notasi</h4><p><code>η = 2 (U/V_1)(1 − U/V_1)(1 + k cos β_2)</code> (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Buat array <code>r = np.linspace(0, 1, 101)</code>. 2. Plot <code>η</code> untuk <code>k = 1,0, 0,9, 0,8</code> pada <code>β_2 = 15°</code>. 3. Cetak nilai <code>η_max</code> dan lokasinya.</p>
<h4>Contoh &amp; latihan</h4><p>Pada <code>β_2 = 15°</code>, <code>U/V_1 = 0,5</code>: untuk <code>k = 1,0</code> → <code>η = 98,3%</code>; untuk <code>k = 0,9</code> → <code>η = 93,5%</code>; untuk <code>k = 0,8</code> → <code>η = 88,6%</code>. Latihan: berapa <code>η</code> pada <code>k = 0,9</code> bila <code>U/V_1 = 0,4</code>? Jawaban: <code>89,7%</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak memasukkan rugi <em>windage</em> dan gesekan bantalan.</p>
<h4>Keterkaitan</h4><p>Memperkuat pemahaman Bab 6/C dan Bab 8/B.</p>
<h4>Kesalahan umum</h4><p>Mengira titik optimum bergeser jauh ke <code>U/V_1 = 0,8</code> ketika gesekan mangkok diperbesar.</p>
</details>
<details>
<summary><h3>C. Simulasi Numerik Akselerasi Pipa Tak Tunak (Euler/RK4)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyelesaikan PDB nonlinier kolom fluida <code>dV/dt = (g/L)[H − C_loss V²/(2g)]</code> secara numerik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan PDB nonlinier kolom fluida <code>dV/dt = (g/L)[H − C_loss V²/(2g)]</code> secara numerik.</p>
<h4>Poin bahasan</h4><p>Metode <strong>Runge–Kutta orde 4 (RK4)</strong> atau <code>scipy.integrate.solve_ivp()</code> memudahkan simulasi penyalaan aliran bahkan ketika rugi gesek atau katup berubah sebagai fungsi waktu.</p>
<h4>Definisi &amp; notasi</h4><p>Bandingkan kurva numerik dengan solusi analitik <code>tanh()</code> dari Bab 10/B untuk memvalidasi langkah waktu <code>Δt</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Definisikan fungsi <code>dVdt(t, V)</code>. 2. Jalankan integrasi <code>t = 0</code> hingga <code>20 s</code>. 3. Catat waktu naik <code>90%</code> dan lonjakan tekanan maksimum.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <code>H = 5 m, L = 30 m</code>, RK4 dengan <code>Δt = 0,1 s</code> menghasilkan <code>V(4,46 s) = 8,91 m/s</code> (cocok <code>100%</code> dengan <code>90% V_ss</code> analitik <code>8,91 m/s</code>). Latihan: tambahkan koefisien <code>K_L = 2,0</code> dan amati penurunan <code>V_ss</code>. Jawaban: <code>V_ss</code> turun menjadi <code>5,72 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Model pipa kaku 1D; simulasi gelombang tekanan akustik berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Otomasi solusi numerik Bab 10/B.</p>
<h4>Kesalahan umum</h4><p>Memilih langkah waktu <code>Δt</code> terlalu besar pada metode Euler sehingga solusi berosilasi tak stabil.</p>
</details>
<details>
<summary><h3>D. Kalkulator Gaya Monitor Pemadam dan Tabel Baut</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menggabungkan persamaan nozel, Bernoulli, dan momen untuk menghitung beban tarik baut pangkal secara instan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan persamaan nozel, Bernoulli, dan momen untuk menghitung beban tarik baut pangkal secara instan.</p>
<h4>Poin bahasan</h4><p>Skrip singkat menerima <code>p_1</code>, <code>D_1</code>, <code>D_2</code>, dan tinggi dudukan <code>h</code>, lalu otomatis mencetak <code>V_2</code>, debit <code>Q</code>, gaya reaksi <code>R_x</code>, dan momen lentur baut <code>M = R_x · h</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Output diverifikasi terhadap batas tegangan tarik izin baut <code>σ_izin</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Masukkan dimensi dan tekanan pompa. 2. Hitung <code>R_x</code> dan <code>M</code>. 3. Bagi beban per baut untuk pengecekan keamanan awal.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel <code>p_1 = 500 kPa</code>, <code>D_1 = 0,1 m</code>, <code>D_2 = 0,035 m</code>, tinggi <code>h = 0,6 m</code>: <code>V_2 = 31,6 m/s</code>, <code>Q = 0,0304 m³/s</code>, <code>V_1 = 3,87 m/s</code>, <code>R_x = 30,4(31,6 − 3,87) − 500.000(0,007854) = −3084 N</code> (<code>3,08 kN</code>), momen <code>M = 3084 × 0,6 = 1850 N·m</code>. Latihan: hitung gaya tarik per baut jika baut berjarak <code>0,15 m</code> (2 baut tertarik). Jawaban: <code>1850 / (2 × 0,15) = 6167 N/baut</code>.</p>
<h4>Batas Cakupan</h4><p>Taksiran awal beban hidraulis; analisis kelelahan baut penuh di Elemen Mesin.</p>
<h4>Keterkaitan</h4><p>Menyatukan materi Bab 3 dan Bab 9/D.</p>
<h4>Kesalahan umum</h4><p>Lupa memperhitungkan tinggi lengan momen <code>h</code> saat memilih diameter baut dudukan.</p>
</details>
<details>
<summary><h3>E. Integrasi Pengecekan Dimensi Otomatis dalam Skrip</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menerapkan pengujian asersi sederhana agar setiap perhitungan fluida terbebas dari salah konversi unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan pengujian asersi sederhana agar setiap perhitungan fluida terbebas dari salah konversi unit.</p>
<h4>Poin bahasan</h4><p>Menambahkan baris pemeriksaan <code>assert</code> untuk batas fisis (seperti <code>Q &gt;= 0</code>, <code>p_abs &gt; 0</code>, <code>eta &lt;= 1.0</code>) serta menyimpan satuan di nama variabel (<code>p_Pa</code>, <code>Q_m3s</code>, <code>D_m</code>) sangat menekan risiko kesalahan manusia.</p>
<h4>Definisi &amp; notasi</h4><p>Konvensi penamaan variabel bersatuan melindungi konsistensi dimensi SI sepanjang proyek (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Cantumkan suffix satuan pada seluruh variabel input. 2. Tambahkan <code>assert</code> untuk kekekalan massa dan rentang efisiensi. 3. Cetak ringkasan input–output.</p>
<h4>Contoh &amp; latihan</h4><p>Penggunaan <code>p_kPa = 200</code> diikuti <code>p_Pa = p_kPa * 1000</code> mencegah kekeliruan faktor <code>1000×</code> yang sering merusak perhitungan gaya nozel. Latihan: tuliskan satu baris <code>assert</code> untuk mengecek <code>ṁ_in = ṁ_out</code>. Jawaban: <code>assert abs(m_in - m_out) &lt; 1e-6</code>.</p>
<h4>Batas Cakupan</h4><p>Praktik rekayasa perangkat lunak dasar untuk komputasi fluida.</p>
<h4>Keterkaitan</h4><p>Melengkapi kebiasaan audit Bab 14/E.</p>
<h4>Kesalahan umum</h4><p>Menggunakan nama variabel generik seperti <code>x, p, q</code> tanpa keterangan satuan.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Sistem Pipa dan Semprotan Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua studi kasus berhitungan lengkap dari awal hingga akhir untuk mengintegrasikan seluruh konsep Buku 05.</p>
<details>
<summary><h3>A. Studi Kasus 1: Analisis Gaya Total Pipa Cabang Pembangkit</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menghitung gaya reaksi lengkap dan momen pada <em>manifold</em> pendingin pembangkit bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung gaya reaksi lengkap dan momen pada <em>manifold</em> pendingin pembangkit bertekanan.</p>
<h4>Poin bahasan</h4><p>Sebuah <em>manifold</em> mendatar (<code>D_1 = 0,4 m</code>) membelokkan <code>40%</code> debit ke cabang samping <code>90°</code> (<code>D_3 = 0,25 m</code>) dan meneruskan <code>60%</code> sisanya lurus (<code>D_2 = 0,3 m</code>). Seluruh gaya dihitung bertahap lewat kontinuitas, Bernoulli, dan momentum.</p>
<h4>Definisi &amp; notasi</h4><p>Verifikasi silang dilakukan dengan memeriksa batas tekanan statis ketika katup keluaran ditutup (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_1, V_2, V_3</code> dari debit total <code>Q = 0,3 m³/s</code>. 2. Hitung <code>p_2</code> dan <code>p_3</code> dari <code>p_1 = 250 kPa</code>. 3. Hitung <code>R_x</code>, <code>R_y</code>, dan resultan <code>R</code>.</p>
<h4>Contoh &amp; latihan</h4><p><code>V_1 = 2,39 m/s</code>, <code>V_2 = 2,55 m/s</code>, <code>V_3 = 2,44 m/s</code>. Karena kecepatan hampir sama, <code>p_2 ≈ 249,6 kPa</code>, <code>p_3 ≈ 249,9 kPa</code>. <code>R_x = 180(2,55) − 300(2,39) − 31416 + 17643 = −14.031 N</code>; <code>R_y = 120(2,44) + 12267 = +12.560 N</code> (resultan <strong><code>18,8 kN</code></strong>). Latihan: berapa persen porsi tekanan statis pada <code>R_y</code>? Jawaban: <code>97,7%</code>.</p>
<h4>Batas Cakupan</h4><p>Studi kasus 2D tanpa memperhitungkan berat air dalam <em>manifold</em>.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 2, 4, 11, dan 14.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan dominansi tekanan statis <code>p A</code> pada pipa berdiameter besar dan berkecepatan sedang.</p>
</details>
<details>
<summary><h3>B. Studi Kasus 2: Pengujian Gaya dan Daya Turbin Mikrohidro</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengevaluasi kinerja instalasi mikrohidro desa dari elevasi terjun hingga daya listrik perkiraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kinerja instalasi mikrohidro desa dari elevasi terjun hingga daya listrik perkiraan.</p>
<h4>Poin bahasan</h4><p>Air dari bak penenang pada <code>H_gross = 80 m</code> dialirkan pipa pesat dengan rugi <code>h_L = 8 m</code> (<code>H_net = 72 m</code>) ke satu nozel Pelton (<code>C_v = 0,97</code>, <code>Q = 0,04 m³/s</code>). Roda berdiameter <code>D = 0,8 m</code> diputar pada <code>N = 450 rpm</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Rangkaian hitung mencakup kecepatan jet <code>V_1</code>, diameter nozel <code>d</code>, kecepatan mangkok <code>U</code>, daya hidrolik, dan daya poros (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>V_1 = C_v √(2g H_net)</code>. 2. Hitung <code>U = π D N / 60</code> dan cek rasio <code>U / V_1</code>. 3. Hitung daya poros <code>P_poros</code> (<code>k = 0,9</code>, <code>β_2 = 15°</code>).</p>
<h4>Contoh &amp; latihan</h4><p><code>V_1 = 0,97 √(2 × 9,81 × 72) = 36,46 m/s</code>, <code>U = 18,85 m/s</code> (<code>U/V_1 = 0,517</code>, dekat optimum!). Daya jet <code>P_jet = 26,6 kW</code>; daya poros <code>P_poros = 40 × 18,85 × (36,46 − 18,85) × 1,869 = 24,8 kW</code> (<code>η_h = 93,2%</code>). Latihan: hitung diameter nozel <code>d</code>. Jawaban: <code>37,4 mm</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup efisiensi generator listrik (~<code>90%</code>) dan rugi transmisi kabel.</p>
<h4>Keterkaitan</h4><p>Sintesis Bab 3, 6, dan 8.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>H_gross = 80 m</code> langsung ke rumus <code>V_1</code> tanpa mengurangkan rugi pipa <code>h_L</code>.</p>
</details>
<details>
<summary><h3>C. Studi Kasus 3: Evaluasi Dorongan dan Efisiensi Sistem <em>Drone</em></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menentukan batas waktu terbang melayang (<em>hover</em>) berdasarkan energi baterai dan teori cakram aktuator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas waktu terbang melayang (<em>hover</em>) berdasarkan energi baterai dan teori cakram aktuator.</p>
<h4>Poin bahasan</h4><p>Dengan mengaitkan berat total drone <code>W</code>, luas sapuan rotor <code>A</code>, dan daya listrik baterai <code>P_bat</code>, insinyur dapat memprediksi kebutuhan daya ideal sebelum membangun prototipe.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor mutu (<em>figure of merit</em>, <code>FM ≈ 0,6–0,75</code>) mengoreksi daya ideal <code>P_min</code> menjadi daya poros nyata (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung daya melayang ideal <code>P_min = W √(W / (2 ρ A))</code>. 2. Bagi dengan <code>FM</code> dan efisiensi motor <code>η_m</code>. 3. Bagi kapasitas energi baterai <code>Wh</code> dengan daya aktual.</p>
<h4>Contoh &amp; latihan</h4><p>Drone <code>W = 30 N</code>, <code>A = 0,4 m²</code>, <code>ρ = 1,2 kg/m³</code>, <code>FM = 0,65</code>, <code>η_m = 0,8</code>: <code>P_min = 30 × √(30 / 0,96) = 167,7 W</code>. Daya baterai nyata <code>P_bat = 167,7 / (0,65 × 0,8) = 322,5 W</code>. Baterai <code>100 Wh</code> memberi waktu <em>hover</em> <strong><code>18,6 menit</code></strong>. Latihan: hitung waktu bila berat ditambah muatan <code>10 N</code>. Jawaban: <code>12,1 menit</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan awal aerodinamika rotor; tidak termasuk angin samping atau manuver.</p>
<h4>Keterkaitan</h4><p>Memperluas aplikasi cakram aktuator Bab 12/E.</p>
<h4>Kesalahan umum</h4><p>Mengharapkan waktu terbang nyata menyamai daya ideal <code>P_min</code> tanpa membagi dengan <code>FM</code> dan <code>η_m</code>.</p>
</details>
<details>
<summary><h3>D. Analisis Sensitivitas terhadap Kesalahan Ukur Debit</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur dampak galat <code>±5%</code> pada pembacaan <em>flowmeter</em> terhadap ketelitian hitungan gaya momentum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur dampak galat <code>±5%</code> pada pembacaan <em>flowmeter</em> terhadap ketelitian hitungan gaya momentum.</p>
<h4>Poin bahasan</h4><p>Karena suku <code>ṁ V = ρ Q² / A</code> bergantung pada <strong>kuadrat debit</strong>, galat pengukuran <code>±5%</code> pada <code>Q</code> langsung merambat menjadi galat sekitar <strong><code>±10%</code></strong> pada gaya momentum.</p>
<h4>Definisi &amp; notasi</h4><p>Perambatan ketidakpastian: <code>δ(ṁV)/(ṁV) ≈ 2 · (δQ / Q)</code> (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung nilai nominal <code>ṁV</code>. 2. Evaluasi ulang pada <code>0,95 Q</code> dan <code>1,05 Q</code>. 3. Bandingkan selisih persen terhadap porsi gaya tekanan statis.</p>
<h4>Contoh &amp; latihan</h4><p>Jika <code>Q = 0,10 m³/s ± 5%</code> (<code>ṁV = 1000 N</code> nominal), rentang gaya momentum adalah <code>902,5 N</code> hingga <code>1102,5 N</code> (<code>±10%</code>). Namun bila gaya tekanan statis <code>pA = 9000 N</code>, maka gaya total hanya bergeser <code>±1%</code>. Latihan: berapa galat gaya jet bebas bila <code>Q</code> meleset <code>+10%</code>? Jawaban: <code>+21%</code>.</p>
<h4>Batas Cakupan</h4><p>Pendekatan sensitivitas linier orde satu.</p>
<h4>Keterkaitan</h4><p>Menyokong kebiasaan rekayasa eksperimental menuju Buku 06.</p>
<h4>Kesalahan umum</h4><p>Menganggap ketidakpastian <code>5%</code> pada debit hanya menghasilkan ketidakpastian <code>5%</code> pada gaya impak jet.</p>
</details>
<details>
<summary><h3>E. Rangkuman Pelajaran Penting dari Ketiga Studi Kasus</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menarik benang merah keputusan desain yang berulang di berbagai industri termofluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menarik benang merah keputusan desain yang berulang di berbagai industri termofluida.</p>
<h4>Poin bahasan</h4><p>Tiga pola dominan: (1) pada pipa bertekanan, <strong>gaya statis <code>p A</code></strong> sering mendominasi; (2) pada jet bebas, <strong>kecepatan <code>V²</code></strong> dan daya <code>V³</code> menjadi raja; dan (3) pada mesin putar, <strong>kecepatan relatif <code>U/V</code></strong> mengunci efisiensi.</p>
<h4>Definisi &amp; notasi</h4><p>Ringkasan operasional terintegrasi untuk referensi cepat insinyur lapangan (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kelas sistem (pipa bertekanan / jet bebas / mesin putar). 2. Fokuskan ketelitian pada variabel dominan kelas tersebut. 3. Jalankan audit 5 langkah Bab 14/E.</p>
<h4>Contoh &amp; latihan</h4><p>Mengetahui kelas sistem dalam 10 detik menghindarkan insinyur dari kesalahan fatal seperti mengabaikan <code>p A</code> pada pipa besar atau mengabaikan <code>U</code> pada roda Pelton. Latihan: klasifikasikan kasus <em>waterjet</em> dan <em>manifold</em> pembangkit. Jawaban: <em>waterjet</em> = jet bebas; <em>manifold</em> = pipa bertekanan.</p>
<h4>Batas Cakupan</h4><p>Sintesis seluruh aplikasi Buku 05.</p>
<h4>Keterkaitan</h4><p>Pengantar penutup menuju Bab 17–18.</p>
<h4>Kesalahan umum</h4><p>Menghafal puluhan rumus khusus tanpa memahami satu prinsip dasar yang menyatukannya.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Jebakan Umum dan Koreksi Analisis Momentum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan audit diagnostik berhitung terhadap kesalahan analisis momentum yang paling sering ditemukan di praktik teknik.</p>
<details>
<summary><h3>A. Kasus Diagnostik 1: Salah Memasukkan Tekanan Absolut</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Memperlihatkan lonjakan kesalahan ribuan newton akibat memakai tekanan absolut di bukaan masuk tetapi melupakan <code>p_atm</code> di luar pipa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan lonjakan kesalahan ribuan newton akibat memakai tekanan absolut di bukaan masuk tetapi melupakan <code>p_atm</code> di luar pipa.</p>
<h4>Poin bahasan</h4><p>Memasukkan <code>p_1,abs = 201,3 kPa</code> tanpa mengurangkan <code>p_atm = 101,3 kPa</code> pada sisi luar dinding CV secara fiktif menciptakan gaya dorong tambahan sebesar <code>p_atm · A</code> yang sebenarnya sudah dinetralkan udara sekitar.</p>
<h4>Definisi &amp; notasi</h4><p>Selalu gunakan tekanan <em>gauge</em> <code>p_g = p_abs − p_atm</code> pada seluruh penampang terbuka ke atmosfer (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung contoh keliru memakai <code>p_abs</code>. 2. Hitung ulang memakai <code>p_g</code>. 3. Amati selisih sebesar <code>101,3 kPa × A</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Nozel <code>A_1 = 0,01 m²</code>, <code>p_1,g = 100 kPa</code>: hitungan keliru <code>p_1,abs A_1 = 2013 N</code>; hitungan benar <code>p_1,g A_1 = 1000 N</code> (meleset <code>+1013 N</code>!). Latihan: berapa galat bila <code>A_1 = 0,05 m²</code>? Jawaban: <code>+5065 N</code>.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bila salah satu sisi dinding benar-benar berada di ruang hampa (<code>p_luar = 0</code>).</p>
<h4>Keterkaitan</h4><p>Audit terhadap kesalahan Bab 1/E.</p>
<h4>Kesalahan umum</h4><p>Memakai <code>p_1,abs</code> di mulut masuk sementara mengeset <code>p_2 = 0</code> di mulut keluar bebas.</p>
</details>
<details>
<summary><h3>B. Kasus Diagnostik 2: Mengira Gaya pada Siku Hanya Berasal dari <code>ṁ V</code></h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Membuktikan secara kuantitatif bahaya melupakan suku tekanan statis pada siku pipa air bertekanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan secara kuantitatif bahaya melupakan suku tekanan statis pada siku pipa air bertekanan.</p>
<h4>Poin bahasan</h4><p>Pada banyak instalasi air kota (<code>V = 2 m/s</code>, <code>p = 300 kPa</code>), energi kinetik <code>½ ρ V²</code> hanya <code>2 kPa</code>—kurang dari <code>1%</code> tekanan statis. Melupakan <code>p A</code> membuat blok angkur beton hancur.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio suku <code>p A / (ṁ V) = p / (ρ V²)</code> mengukur dominansi tekanan statis (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>ṁ V</code> saja. 2. Hitung <code>p A</code> saja. 3. Hitung rasio keduanya untuk melihat kesalahan bila <code>p A</code> dibuang.</p>
<h4>Contoh &amp; latihan</h4><p>Siku 90° (<code>D = 0,3 m</code>, <code>A = 0,0707 m²</code>), <code>p = 300 kPa</code>, <code>V = 2 m/s</code>: <code>p A = 21.206 N</code>, <code>ṁ V = 283 N</code>! Mengabaikan <code>p A</code> hanya menangkap <code>1,3%</code> beban nyata. Latihan: pada kecepatan berapa <code>ṁ V</code> menyamai <code>p A</code> (<code>p = 300 kPa</code>)? Jawaban: <code>V = 17,3 m/s</code>.</p>
<h4>Batas Cakupan</h4><p>Kasus khusus pipa bertekanan; tidak berlaku untuk semburan bebas di udara.</p>
<h4>Keterkaitan</h4><p>Audit terhadap kesalahan Bab 4/A.</p>
<h4>Kesalahan umum</h4><p>Mengira momentum fluida selalu lebih besar daripada tekanan statis di dalam pipa.</p>
</details>
<details>
<summary><h3>C. Kasus Diagnostik 3: Salah Tanda Reaksi <code>R_x</code> vs Gaya pada Struktur</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menjelaskan secara jelas perbedaan antara gaya yang dikerjakan <em>struktur pada fluida</em> (<code>R_x</code>) dan gaya yang dikerjakan <em>fluida pada struktur</em> (<code>−R_x</code>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan secara jelas perbedaan antara gaya yang dikerjakan <em>struktur pada fluida</em> (<code>R_x</code>) dan gaya yang dikerjakan <em>fluida pada struktur</em> (<code>−R_x</code>).</p>
<h4>Poin bahasan</h4><p>Hukum ketiga Newton memastikan kedua gaya sama besar tetapi <strong>berlawanan arah</strong>. Jika persamaan momentum pada fluida menghasilkan <code>R_x = −2000 N</code> (ke kiri), maka fluida sebenarnya mendorong flensa <strong><code>+2000 N</code> ke kanan</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>F_pada_benda = −R_pada_fluida</code> (hukum aksi–reaksi Newton III) (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Selesaikan <code>R_x, R_y</code> sebagai gaya pada CV fluida. 2. Gambar panah reaksi di atas diagram bebas benda padat dengan arah <strong>terbalik</strong>. 3. Nyatakan arah fisik eksplisit (kiri/kanan/atas/bawah).</p>
<h4>Contoh &amp; latihan</h4><p>Pada reduser horizontal, <code>R_x = −1469 N</code> artinya baut menahan air ke kiri; sebaliknya air mendorong kerucut reduser ke kanan sebesar <code>+1469 N</code>. Latihan: bila <code>R_y = +1200 N</code> pada belokan vertikal, ke arah mana belokan menekan pondasi? Jawaban: ke bawah <code>1200 N</code>.</p>
<h4>Batas Cakupan</h4><p>Wajib dilakukan pada setiap laporan desain mekanikal.</p>
<h4>Keterkaitan</h4><p>Audit terhadap kesalahan Bab 2–4.</p>
<h4>Kesalahan umum</h4><p>Memberikan tanda panah beban yang terbalik kepada tim insinyur sipil perancang pondasi.</p>
</details>
<details>
<summary><h3>D. Kasus Diagnostik 4: Memakai <code>(V − U)²</code> untuk Roda Turbin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengukur besarnya galat daya ketika rumus sudu tunggal keliru dipakai pada roda Pelton penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur besarnya galat daya ketika rumus sudu tunggal keliru dipakai pada roda Pelton penuh.</p>
<h4>Poin bahasan</h4><p>Karena laju massa pada roda berderet sudu tetap <code>ṁ = ρ A V</code> (bukan <code>ρ A (V − U)</code>), penggunaan rumus sudu tunggal memotong prediksi daya poros sebesar tepat <strong>separuh</strong> pada titik optimum <code>U = V/2</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Rasio daya: <code>P_tunggal / P_seri = (V − U) / V = 1 − U/V</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung <code>P_seri</code> pada <code>U = V/2</code>. 2. Hitung <code>P_tunggal</code> pada <code>U = V/2</code>. 3. Bandingkan efisiensinya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <code>ṁ = 20 kg/s</code>, <code>V = 40 m/s</code>, mangkok <code>180°</code> pada <code>U = 20 m/s</code>: <code>P_seri = 16 kW</code> (<code>100%</code>), sedangkan <code>P_tunggal = 8 kW</code> (<code>50%</code> — meleset jauh!). Latihan: hitung rasio pada <code>U/V = 0,4</code>. Jawaban: <code>0,60</code>.</p>
<h4>Batas Cakupan</h4><p>Membedakan eksperimen satu pelat bergerak dengan mesin rotodinamik nyata.</p>
<h4>Keterkaitan</h4><p>Audit terhadap kesalahan Bab 6/B.</p>
<h4>Kesalahan umum</h4><p>Mencampur rumus sudu tunggal dan deretan sudu saat mengerjakan soal turbin impuls.</p>
</details>
<details>
<summary><h3>E. Kasus Diagnostik 5: Memakai <code>β = 1</code> pada Aliran Laminar Pipa</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan galat <code>25%</code> pada fluks momentum akibat mengabaikan profil parabolik laminar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan galat <code>25%</code> pada fluks momentum akibat mengabaikan profil parabolik laminar.</p>
<h4>Poin bahasan</h4><p>Pada aliran laminar penuh di pipa (<code>Re &lt; 2300</code>), kecepatan puncak di sumbu pipa mencapai <code>2 V_avg</code>. Karena momentum bergantung pada <code>u²</code>, menganggap kecepatan rata-rata seragam membuat fluks momentum terbaca hanya <code>3/4</code> dari nilai aslinya.</p>
<h4>Definisi &amp; notasi</h4><p><code>β_laminar = 4/3 = 1,333</code> sehingga galat bila memakai <code>β = 1</code> adalah <code>(1 − 3/4) = 25%</code> (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Hitung bilangan Reynolds terlebih dahulu. 2. Gunakan <code>β = 4/3</code> bila laminar penuh. 3. Gunakan <code>β ≈ 1,02</code> bila turbulen penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Minyak kental <code>ṁ = 12 kg/s</code>, <code>V_avg = 1,5 m/s</code> (laminar): fluks momentum sejati = <code>(4/3) × 12 × 1,5 = 24 N</code>, sedangkan hitungan keliru (<code>β = 1</code>) memberi <code>18 N</code> (kurang <code>6 N</code> atau <code>25%</code>). Latihan: cek galat untuk <code>ṁ = 8 kg/s</code>, <code>V = 2 m/s</code>. Jawaban: <code>5,33 N</code> (<code>25%</code>).</p>
<h4>Batas Cakupan</h4><p>Relevan untuk oli pelumas dan cairan polimer kental; untuk air turbulen koreksi sangat kecil.</p>
<h4>Keterkaitan</h4><p>Audit terhadap kesalahan Bab 1/D.</p>
<h4>Kesalahan umum</h4><p>Mengira asumsi kecepatan seragam selalu akurat untuk seluruh rezim aliran pipa.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Peta Jalan, dan Transisi ke Buku 06</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh peta konsep momentum fluida dan mengarahkan pembaca menuju Analisis Dimensi dan Kesamaan (Buku 06).</p>
<details>
<summary><h3>A. Peta Konsep Terpadu Persamaan Momentum Fluida</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menyatukan seluruh variasi rumus di Buku 05 ke dalam satu persamaan induk RTT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatukan seluruh variasi rumus di Buku 05 ke dalam satu persamaan induk RTT.</p>
<h4>Poin bahasan</h4><p>Mulai dari gaya reduser, belokan, tumbukan pelat, roda Pelton, propulsi jet/roket, hingga kolom tak tunak, seluruhnya merupakan kasus khusus penyederhanaan satu persamaan induk <strong><code>ΣF = d/dt ∫ ρ V d∀ + ∫ ρ V (V_r · n̂) dA</code></strong>.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap penyederhanaan (tunak, 1D, <code>β = 1</code>, <code>p_g = 0</code>, inersial) tercatat jelas sebagai syarat berlakunya rumus turunannya (White, 2016).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Mulai dari persamaan induk RTT. 2. Coret suku yang bernilai nol sesuai kondisi fisik soal. 3. Selesaikan gaya atau torsi yang dicari.</p>
<h4>Contoh &amp; latihan</h4><p>Bila soal adalah pipa lurus steady, coret suku <code>d/dt</code> dan ubah integral menjadi <code>ṁ(V_2 − V_1)</code>. Bila roket hampa, coret <code>ṁ_in</code> dan <code>p_0</code>. Latihan: suku mana yang dicoret untuk analisis <em>hydraulic jump</em>? Jawaban: suku <code>d/dt</code> dan gaya gesek dasar pendek.</p>
<h4>Batas Cakupan</h4><p>Sintesis puncak Buku 05.</p>
<h4>Keterkaitan</h4><p>Merangkum Bab 1–17 dalam satu kerangka mental.</p>
<h4>Kesalahan umum</h4><p>Menghafal 15 rumus terpisah tanpa tahu asumsi mana yang mengaktifkan masing-masing rumus.</p>
</details>
<details>
<summary><h3>B. Daftar Periksa Kompetensi Insinyur Fluida Dasar</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menilai kesiapan pembaca dalam menganalisis gaya aliran sebelum melangkah ke eksperimen skala dan analisis dimensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kesiapan pembaca dalam menganalisis gaya aliran sebelum melangkah ke eksperimen skala dan analisis dimensi.</p>
<h4>Poin bahasan</h4><p>Pembaca dianggap menguasai Buku 05 bila mampu memilih CV tepat, menghitung gaya siku/nozel berikut arah baut, mengevaluasi daya sudu bergerak <code>U/V</code>, menerapkan momentum sudut dasar, serta lolos audit 5 langkah.</p>
<h4>Definisi &amp; notasi</h4><p>Standar kompetensi selaras dengan kurikulum dasar Mekanika Fluida teknik mesin (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Kerjakan 1 soal pipa bercabang 2D. 2. Kerjakan 1 soal roda Pelton dengan <code>k &lt; 1</code>. 3. Validasi kedua hasil memakai skrip Python Bab 15.</p>
<h4>Contoh &amp; latihan</h4><p>Kemampuan memecahkan dua kelas soal tersebut secara mandiri membuktikan penguasaan konsep inti momentum fluida. Latihan: sebutkan batas beban desain minimum <em>thrust block</em>. Jawaban: <code>SF ≥ 1,5</code> pada tekanan uji hidrostatik.</p>
<h4>Batas Cakupan</h4><p>Evaluasi mandiri akhir buku.</p>
<h4>Keterkaitan</h4><p>Menyiapkan dasar menuju pengujian model di Buku 06.</p>
<h4>Kesalahan umum</h4><p>Langsung melanjutkan ke bab lanjutan tanpa menuntaskan latihan hitungan tanda gaya.</p>
</details>
<details>
<summary><h3>C. Batas Validitas Buku 05 dan Arah Buku Selanjutnya</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menegaskan batas cakupan buku ini terhadap rumpun lanjutan di Cabang Konversi Energi dan Termofluida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan batas cakupan buku ini terhadap rumpun lanjutan di Cabang Konversi Energi dan Termofluida.</p>
<h4>Poin bahasan</h4><p>Buku 05 <strong>tidak</strong> membahas penurunan teori mesin turbin/kompresor penuh (milik rumpun <em>Turbin, Pompa, dan Kompresor</em>), propulsi roket supersonik, ataupun aerodinamika pesawat penuh. Seluruhnya membutuhkan bekal analisis dimensi, aliran pipa, dan lapisan batas.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan belajar direkomendasikan: Buku 05 (Momentum) → <strong>Buku 06 (Analisis Dimensi)</strong> → Buku 07–08 (Aliran Pipa &amp; Rugi Minor) → Buku 09 (Lapisan Batas) (Munson et al., 2013).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Catat topik di luar cakupan yang Anda perlukan untuk proyek. 2. Rujuk buku lanjutan yang tepat pada peta seri.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk merancang jaringan pipa pendingin lengkap, setelah menghitung gaya belokan di Buku 05 Anda perlu menuju Buku 07 (gesekan pipa) dan Buku 08 (rugi minor katup/siku). Latihan: buku mana yang membahas bilangan Reynolds dan Buckingham Pi? Jawaban: <strong>Buku 06</strong>.</p>
<h4>Batas Cakupan</h4><p>Navigasi resmi seri Termofluida.</p>
<h4>Keterkaitan</h4><p>Transisi langsung ke Buku 06.</p>
<h4>Kesalahan umum</h4><p>Mencoba menguji model skala kecil pompa/kapal tanpa memahami kesamaan dinamis Buku 06.</p>
</details>
<details>
<summary><h3>D. Jembatan Konseptual Menuju Bilangan Tak Berdimensi (Buku 06)</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Menunjukkan bagaimana persamaan momentum sendiri melahirkan bilangan Reynolds, Froude, Euler, dan Mach.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bagaimana persamaan momentum sendiri melahirkan bilangan Reynolds, Froude, Euler, dan Mach.</p>
<h4>Poin bahasan</h4><p>Apabila persamaan Navier–Stokes (bentuk diferensial momentum) dibagi dengan gaya inersia <code>ρ V² / L</code>, rasio antar-gaya otomatis muncul sebagai <strong>bilangan tak berdimensi</strong>: gaya tekanan/inersia = <strong>Euler (<code>Eu</code>)</strong>, inersia/viskos = <strong>Reynolds (<code>Re</code>)</strong>, dan inersia/gravitasi = <strong>Froude (<code>Fr</code>)</strong>.</p>
<h4>Definisi &amp; notasi</h4><p><code>Eu = Δp / (ρ V²)</code>; <code>Re = ρ V L / μ</code>; <code>Fr = V / √(g L)</code> (Fox et al., 2020).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Identifikasi dua gaya utama dalam masalah Anda. 2. Bentuk rasio tanpa satuan kedua gaya tersebut. 3. Gunakan rasio itu untuk membandingkan model laboratorium dan prototipe nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kasus diagnostik 2 (siku <code>p = 300 kPa</code>, <code>V = 2 m/s</code>), nilai bilangan Euler <code>Eu = 300000 / (1000 × 4) = 75</code> (<code>≫ 1</code>), membuktikan seketika bahwa gaya tekanan jauh mendominasi momentum! Latihan: hitung <code>Eu</code> bila <code>p = 4 kPa</code> dan <code>V = 2 m/s</code>. Jawaban: <code>Eu = 1</code>.</p>
<h4>Batas Cakupan</h4><p>Pengantar konseptual jembatan ke Buku 06.</p>
<h4>Keterkaitan</h4><p>Menautkan langsung momentum Buku 05 dengan Buckingham Pi Buku 06.</p>
<h4>Kesalahan umum</h4><p>Menganggap bilangan tak berdimensi sebagai angka hafalan tanpa kaitan dengan rasio gaya momentum.</p>
</details>
<details>
<summary><h3>E. Proyek Mini Akhir: Desain Penyangga Nozel dan Evaluasi Turbin</h3></summary>
<p><strong>Catatan:</strong> Fokus bahasan: Mengajak pembaca merampungkan satu paket laporan teknis singkat yang mengintegrasikan perhitungan manual dan verifikasi skrip.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengajak pembaca merampungkan satu paket laporan teknis singkat yang mengintegrasikan perhitungan manual dan verifikasi skrip.</p>
<h4>Poin bahasan</h4><p>Rancang satu unit uji laboratorium mini berisi: pipa masuk <code>D_1 = 0,1 m</code>, belokan <code>90°</code>, nozel <code>D_2 = 0,03 m</code>, dan roda uji sudu lengkung <code>165°</code>. Hitung lengkap gaya angkur siku, daya jet, serta kurva efisiensi roda terhadap <code>U/V_1</code>.</p>
<h4>Definisi &amp; notasi</h4><p>Laporan akhir memenuhi kriteria audit: diagram CV jelas, konversi satuan SI penuh, uji batas <code>Q = 0</code>, dan verifikasi Python (Cengel &amp; Cimbala, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>1. Tetapkan tekanan pasok <code>p_1 = 300 kPa</code>. 2. Hitung gaya <code>R_x, R_y</code> pada siku dan baut nozel. 3. Plot kurva <code>P(U)</code> untuk roda uji pada <code>k = 0,9</code>.</p>
<h4>Contoh &amp; latihan</h4><p>Sebagai patokan cek: dengan <code>p_1 = 300 kPa</code> dan <code>D_2 = 0,03 m</code>, kecepatan jet ideal mendekati <code>V_2 ≈ 24,5 m/s</code> (<code>Q ≈ 0,0173 m³/s</code>) dan daya jet <code>P_jet ≈ 5,2 kW</code>. Latihan: hitung putaran optimum roda bila diameter <code>D = 0,4 m</code>. Jawaban: sekitar <code>585 rpm</code>.</p>
<h4>Batas Cakupan</h4><p>Evaluasi proyek penutup Buku 05.</p>
<h4>Keterkaitan</h4><p>Menutup tuntas Blueprint Buku 05.</p>
<h4>Kesalahan umum</h4><p>Menyerahkan laporan proyek akhir tanpa menggambar diagram benda bebas dan batas volume kendali.</p>
</details>
</details>
