<h1>Model Diskret: Persamaan Beda dan Perubahan Bersuku</h1>

<p><strong>Cabang:</strong> 08. Matematika Terapan &nbsp;|&nbsp; <strong>Rumpun:</strong> 02. Model Pertumbuhan, Populasi, dan Perubahan &nbsp;|&nbsp; <strong>Berkas:</strong> Blueprint Buku 12.md &nbsp;|&nbsp; <strong>Struktur:</strong> 18 Bab, 92 Subbab</p>

<h2>Ringkasan Eksekutif &amp; Deskripsi Buku</h2>
<p>Buku ini membahas pemodelan dinamika waktu diskret menggunakan persamaan beda (<em>difference equations</em>) dari dasar perumusan transisi satu langkah, penyelesaian eksplisit persamaan beda linear orde satu dan orde tinggi, analisis titik tetap dan kestabilan lokal, konstruksi diagram sarang laba-laba (<em>cobweb plot</em>), sistem linear dua dimensi dan model matriks Leslie, hingga dinamika nonlinear satu dimensi (model Ricker, Beverton–Holt, logistik diskret, bifurkasi penggandaan periode, dan kekacauan Li–Yorke), model ekonomi diskret (jaring laba-laba Ezekiel dan interaksi pengganda–akselerator Samuelson), serta perbandingan sistematis terhadap persamaan diferensial biasa dan tabel iterasi teraudit dan analisis galat pembulatan.</p>

<h2>Batas Cakupan</h2>
<ul>
<li><strong>Cakupan utama Buku 12:</strong> Persamaan beda orde satu hingga orde tinggi dengan indeks waktu diskret <em>n</em> &in; {0, 1, 2, &hellip;}, dinamika iteratif, stabilitas lokal titik tetap, diagram sarang laba-laba, sistem beda linear dua dimensi, matriks Leslie, model pertumbuhan dan pemanenan diskret, model ekonomi diskret (jaring laba-laba dan Samuelson), bifurkasi penggandaan periode, serta skema diskretisasi Euler maju.</li>
<li><strong>Di luar cakupan Buku 12 (tetangga serumpun):</strong> model pertumbuhan/peluruhan kontinu (Buku 09); model populasi kontinu dan interaksi ODE (Buku 10); medan arah dan isoklin ODE planar (Buku 11); model keandalan komponen (Buku 13); model keandalan sistem dan ketahanan (Buku 14).</li>
<li><strong>Di luar cakupan Buku 12 (lintas cabang):</strong> uji kekonvergenan barisan dan deret tak hingga (Kalkulus Buku 29–34); rekursi kombinatorik murni dan fungsi pembangkit formal (Matematika Diskrit Buku 12–16); pemodelan diskret murni tanpa struktur sistem dinamik waktu (Matematika Diskrit Buku 32–35).</li>
</ul>

<h2>Daftar Bab Buku 12</h2>
<ol>
<li>Bab 1: Gagasan persamaan beda dan perubahan diskret (5 subbab)</li>
<li>Bab 2: Persamaan beda linear orde satu (5 subbab)</li>
<li>Bab 3: Menyelesaikan persamaan beda orde satu secara tertutup (6 subbab)</li>
<li>Bab 4: Persamaan beda linear orde dua homogen (5 subbab)</li>
<li>Bab 5: Akar karakteristik dan klasifikasi perilaku (5 subbab)</li>
<li>Bab 6: Persamaan beda tak homogen dan solusi khusus (5 subbab)</li>
<li>Bab 7: Titik keseimbangan dan kestabilan barisan (5 subbab)</li>
<li>Bab 8: Model populasi diskret: Malthus, logistik, Beverton–Holt, dan Ricker (6 subbab)</li>
<li>Bab 9: Konstruksi tabel suku, galat pembulatan, dan verifikasi iterasi (5 subbab)</li>
<li>Bab 10: Osilasi, diagram sarang laba-laba (cobweb), dan siklus periodik (5 subbab)</li>
<li>Bab 11: Kesalahan umum dan jebakan analisis persamaan beda (5 subbab)</li>
<li>Bab 12: Laboratorium soal persamaan beda orde satu (5 subbab)</li>
<li>Bab 13: Laboratorium soal persamaan beda orde dua (5 subbab)</li>
<li>Bab 14: Pemodelan simpanan bertahap, anuitas, dan pelunasan utang (5 subbab)</li>
<li>Bab 15: Menaksir perilaku asimtotik dan suku jauh (5 subbab)</li>
<li>Bab 16: Model diskret untuk perencanaan ekonomi dan persediaan (5 subbab)</li>
<li>Bab 17: Kopling orde satu dan dua serta pengantar sistem matriks dua tahap (5 subbab)</li>
<li>Bab 18: Kajian kasus panen bergilir dan strategi kuota berkelanjutan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan persamaan beda dan perubahan diskret</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan cara memodelkan kuantitas yang berubah pada titik waktu diskret n = 0, 1, 2, ... menggunakan nilai sebelumnya, membedakan perubahan beda maju dari persamaan rekursif biasa, dan menekankan verifikasi numerik bertahap sebelum melangkah ke solusi tertutup.</p>
<details>
<summary><h3>A. Nilai keadaan saat ini bergantung pada nilai sebelumnya</h3></summary>
<p><strong>Brief:</strong> Menelaah ketergantungan kausal satu langkah antara x_{n+1} dan x_n.</p>
<h4>Tujuan</h4>
<p>Merumuskan hubungan transisi satu periode antara nilai keadaan masa depan dan nilai keadaan sekarang dalam konteks data diskret harian, bulanan, atau tahunan.</p>
<h4>Poin bahasan</h4>
<p>Transisi keadaan diskret x_{n+1} = F(x_n); identifikasi indeks waktu n sebagai bilangan cacah; pembedaan variabel keadaan dari parameter konstan; verifikasi syarat awal x_0 agar barisan terdefinisi tunggal.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Barisan real (x_n)_{n≥0}; indeks waktu diskret n in {0, 1, 2, ...}; fungsi transisi F: D → D dengan domain D subset R; syarat awal x_0 in D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemodelan: (1) tetapkan satuan waktu dan arti fisis x_n; (2) tulis aturan perubahan Δx_n = x_{n+1} - x_n; (3) susun ulang menjadi bentuk eksplisit x_{n+1} = x_n + Δx_n; (4) periksa apakah x_{n+1} tetap berada dalam domain D.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: volume air waduk (dalam ribuan m^3) berkurang 5% setiap hari akibat penguapan lalu ditambah pasokan tetap 200 m^3 (0,2 ribu m^3). Dari x_0 = 4,0 diperoleh x_1 = 0,95(4,0) + 0,2 = 4,0 dan tetap stasioner. Latihan: susun persamaan beda jika pasokan harian naik menjadi 0,5 ribu m^3, lalu hitung x_1, x_2, dan x_3 dari x_0 = 4,0.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas ketergantungan satu langkah tanpa mengklasifikasikan sifat linear/nonlinear maupun menyelesaikan bentuk tertutup. Barisan tak hingga dan uji konvergensi deret diserahkan ke Calculus Buku 29–34.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pintu masuk menuju operator beda maju pada subbab 1B dan klasifikasi persamaan beda orde satu pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara x_n (nilai pada akhir periode ke-n) dengan Δx_n (perubahan selama periode ke-n ke n+1) sehingga rumus melompat satu indeks.</p>
</details>
<details>
<summary><h3>B. Operator beda maju dan selisih berurutan</h3></summary>
<p><strong>Brief:</strong> Memperkenalkan notasi operator Δ dan sifat linearitasnya pada barisan diskret.</p>
<h4>Tujuan</h4>
<p>Menghitung beda maju orde pertama dan kedua dari tabel pengamatan diskret serta menafsirkan tanda Δx_n terhadap arah dan kelengkungan perubahan.</p>
<h4>Poin bahasan</h4>
<p>Definisi operator beda maju Δx_n = x_{n+1} - x_n; beda kedua Δ^2 x_n = x_{n+2} - 2x_{n+1} + x_n; linearitas Δ(αx_n + βy_n) = αΔx_n + βΔy_n; konversi timbal balik antara bentuk beda dan bentuk rekursif.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator beda maju Δ; operator geser E dengan E x_n = x_{n+1}; identitas operator Δ = E - I dan E = I + Δ; beda orde tinggi Δ^k x_n = (E - I)^k x_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk tabel (n, x_n): (1) hitung kolom Δx_n = x_{n+1} - x_n; (2) hitung Δ^2 x_n = Δx_{n+1} - Δx_n; (3) uji pola konstan: jika Δ^k x_n konstan tak nol, data konsisten dengan polinomial derajat k dalam n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk barisan x_n = (2, 5, 10, 17, 26), diperoleh Δx_n = (3, 5, 7, 9) dan Δ^2 x_n = (2, 2, 2), menandakan pola kuadratik x_n = n^2 + 2n + 2. Latihan: hitung Δx_n dan Δ^2 x_n untuk (1, 4, 11, 22, 37), lalu tentukan rumus eksplisit polinomial derajat dua yang sesuai.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas beda mundur, beda pusat, maupun galat pemotongan turunan numerik yang lebih mendalam di metode numerik.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan bahasa notasi Δ untuk persamaan beda orde satu (Bab 2) dan orde dua (Bab 4).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung Δ^2 x_n sebagai (x_{n+1} - x_n)^2 alih-alih Δ(Δx_n) = x_{n+2} - 2x_{n+1} + x_n.</p>
</details>
<details>
<summary><h3>C. Studi awal tabungan bulanan berbunga majemuk</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan aturan bunga periodik dan setoran tetap ke dalam persamaan beda konkret.</p>
<h4>Tujuan</h4>
<p>Membangun persamaan beda saldo tabungan bulanan dengan bunga nominal tahunan yang dibagi per bulan dan membedakan waktu setoran di awal vs akhir periode.</p>
<h4>Poin bahasan</h4>
<p>Konversi bunga tahunan i menjadi suku bunga bulanan r = i/12; saldo awal P_0; perbedaan model setoran akhir periode P_{n+1} = (1+r)P_n + d dengan setoran awal periode P_{n+1} = (1+r)(P_n + d); pembacaan pertumbuhan saldo dalam tabel 6 bulan pertama.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Saldo akhir bulan ke-n dinyatakan P_n (Rp); suku bunga efektif bulanan r &gt; 0 (tak berdimensi); setoran tetap bulanan d (Rp).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tahapan konstruksi: (1) tetapkan konvensi waktu (t=0 saat pembukaan); (2) terapkan bunga atas saldo yang mengendap selama bulan tersebut; (3) tambahkan setoran d pada momen yang disepakati; (4) verifikasi tiga iterasi pertama secara manual.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan P_0 = Rp1.000.000, r = 0,005 (0,5%/bulan), dan setoran akhir bulan d = Rp200.000, diperoleh P_1 = Rp1.205.000, P_2 = Rp1.411.025, P_3 = Rp1.618.080,13. Latihan: ubah aturan menjadi setoran awal bulan, hitung P_1 sampai P_3, dan tentukan selisih saldo pada akhir bulan ke-3.</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjadi ilustrasi pemodelan awal; penurunan rumus tertutup anuitas dan jadwal amortisasi penuh dibahas khusus pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan persamaan beda linear tak homogen orde satu pada Bab 3 dan studi kasus simpanan bertahap Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan bunga ke setoran yang baru masuk di akhir bulan, atau lupa membagi bunga tahunan dengan 12.</p>
</details>
<details>
<summary><h3>D. Membedakan model diskret dan model kontinu</h3></summary>
<p><strong>Brief:</strong> Membandingkan kapan fenomena lebih tepat ditulis sebagai persamaan beda dibanding ODE.</p>
<h4>Tujuan</h4>
<p>Menentukan kriteria pemilihan model waktu diskret versus waktu kontinu berdasarkan mekanisme pencatatan data, siklus biologis, dan interval kebijakan.</p>
<h4>Poin bahasan</h4>
<p>Karakteristik generasi tak tumpang tindih (serangga musiman, panen tahunan) dan keputusan keuangan periodik; hubungan aproksimasi Euler maju x_{n+1} = x_n + h f(x_n) terhadap dx/dt = f(x); fenomena baru pada sistem diskret seperti lompatan tanda/osilasi orde satu.</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); May (1976).</p>
<h4>Definisi &amp; notasi</h4>
<p>Langkah waktu h &gt; 0 (satuan waktu per periode); laju sesaat dx/dt; laju diskret Δx_n / h; ketidaksamaan perilaku ketika h diperbesar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Daftar periksa pemilihan model: (1) periksa apakah peristiwa terjadi serentak per musim atau terus-menerus; (2) periksa frekuensi pelaporan data; (3) uji apakah diskretisasi Euler menghasilkan artefak negatif bila h terlalu besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: model peluruhan dx/dt = -0,8x dengan h = 1 memberi x_{n+1} = (1 - 0,8)x_n = 0,2x_n (monoton turun), tetapi dengan h = 3,125 memberi x_{n+1} = -1,5x_n (berosilasi tak stabil dan melompat negatif, berbeda dari ODE). Latihan: tentukan batas maksimum h agar diskretisasi Euler dx/dt = -0,4x tetap positif dan monoton.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas penyelesaian analitik ODE karena hal tersebut menjadi cakupan Buku 09 (pertumbuhan/peluruhan) dan Buku 11 (medan arah).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pengetahuan dari Buku 09 dan Buku 10 dengan seluruh kerangka diskret pada Buku 12.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua sifat kualitatif ODE otomatis berlaku pada persamaan beda hasil diskretisasi dengan langkah h sembarang.</p>
</details>
<details>
<summary><h3>E. Memeriksa kewajaran, dimensi, dan orde persamaan beda</h3></summary>
<p><strong>Brief:</strong> Menetapkan protokol verifikasi awal terhadap perumusan persamaan beda sebelum perhitungan panjang.</p>
<h4>Tujuan</h4>
<p>Menentukan orde persamaan beda, mengidentifikasi apakah persamaan bersifat linear, homogen, dan otonom, serta memeriksa konsistensi satuan tiap suku.</p>
<h4>Poin bahasan</h4>
<p>Definisi orde k = indeks maksimum dikurangi indeks minimum (misal x_{n+2} dan x_n berorde 2); pembedaan otonom vs tak otonom; linear vs nonlinear; syarat jumlah kondisi awal sebanyak k; analisis dimensi tiap suku penjumlahan.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan umum F(n, x_n, x_{n+1}, ..., x_{n+k}) = 0; orde k in N; banyak syarat awal yang diperlukan = k nilai berurutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur audit persamaan: (1) cek selisih indeks tertinggi dan terendah untuk menetapkan k; (2) pastikan semua suku di kedua ruas bersatuan sama; (3) periksa keberadaan pangkat/perkalian antar-x_{n+j} (uji linearitas); (4) periksa suku bebas g(n) (uji homogenitas).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: persamaan x_{n+3} - 0,7 x_{n+1} = 12 memiliki selisih indeks 3 - 1 = 2 sehingga berorde 2 (bukan 3!), linear, berkoefisien konstan, dan tak homogen. Latihan: klasifikasikan orde, linearitas, otonomi, dan homogenitas dari y_{n+2} = 0,5 y_{n+1} y_n + 3n.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas perancangan rekursi kombinatorik ataupun Master Theorem yang dibahas pada cabang Matematika Diskrit Buku 12–16.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat wajib sebelum memasuki klasifikasi orde satu (Bab 2) dan orde dua (Bab 4).</p>
<h4>Kesalahan umum</h4>
<p>Mengira orde persamaan ditentukan oleh indeks tertinggi (misal x_{n+3} langsung disebut orde 3) padahal indeks terendahnya adalah x_{n+1}.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Persamaan beda linear orde satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada persamaan beda linear orde satu berbentuk x_{n+1} = a_n x_n + g_n, baik koefisien konstan maupun berubah terhadap n, serta prinsip superposisi dan eksistensi solusi tunggal.</p>
<details>
<summary><h3>A. Bentuk baku dan klasifikasi koefisien</h3></summary>
<p><strong>Brief:</strong> Mengenali bentuk kanonik persamaan beda linear orde satu beserta parameter pembentuknya.</p>
<h4>Tujuan</h4>
<p>Mengubah berbagai bentuk aljabar (bentuk Δ, bentuk rasio, atau bentuk selisih tak rapi) ke bentuk baku x_{n+1} = a_n x_n + g_n dan membedakan koefisien konstan vs tak konstan.</p>
<h4>Poin bahasan</h4>
<p>Bentuk baku x_{n+1} = a_n x_n + g_n; kasus homogen (g_n = 0) dan tak homogen (g_n ≠ 0); syarat a_n ≠ 0 agar persamaan sungguh orde satu; identifikasi koefisien pengali a_n dan suku paksa g_n.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>a_n sebagai faktor multiplikatif per periode; g_n sebagai suku aditif (injeksi/penarikan); kondisi awal x_0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasi: (1) pindahkan semua suku yang memuat x_{n+1} ke ruas kiri; (2) bagi kedua ruas dengan koefisien x_{n+1} (pastikan tak nol); (3) kelompokkan koefisien x_n sebagai a_n dan sisa suku bebas sebagai g_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: 2x_{n+1} - 3x_n = 4n - 6 diubah menjadi x_{n+1} = 1,5 x_n + (2n - 3), jadi a_n = 1,5 (konstan) dan g_n = 2n - 3 (tak konstan). Latihan: normalisasikan (n+1)x_{n+1} = n x_n + 5 menjadi bentuk baku dan tentukan a_n serta g_n untuk n ≥ 0.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas identifikasi dan normalisasi; algoritma pencarian rumus tertutup berada di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan klasifikasi dari Bab 1E ke kasus khusus orde satu.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa apakah koefisien x_{n+1} dapat bernilai nol pada suatu indeks n tertentu sehingga pembagian menjadi tidak sah.</p>
</details>
<details>
<summary><h3>B. Teorema eksistensi dan ketunggalan solusi</h3></summary>
<p><strong>Brief:</strong> Membuktikan secara induktif bahwa satu syarat awal menjamin tepat satu barisan solusi.</p>
<h4>Tujuan</h4>
<p>Menyatakan dan menerapkan syarat domain agar iterasi x_{n+1} = a_n x_n + g_n dapat dijalankan terus-menerus tanpa singularitas maupun percabangan.</p>
<h4>Poin bahasan</h4>
<p>Prinsip induksi matematika pada iterasi maju; perbandingan iterasi maju (memerlukan a_n sembarang) dengan iterasi mundur (memerlukan a_n ≠ 0); ruang solusi satu dimensi untuk kasus homogen.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Teorema eksistensi-ketunggalan: diberikan x_{n_0} = c dan barisan terdefinisi a_n, g_n untuk semua n ≥ n_0, terdapat tepat satu barisan (x_n)_{n≥n_0} yang memenuhi x_{n+1} = a_n x_n + g_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti konstruktif: (1) basis n = n_0 menetapkan x_{n_0} = c; (2) langkah induksi menentukan x_{n+1} secara tunggal dari x_n; (3) ketunggalan diperoleh karena dua solusi dengan nilai awal sama selalu sama pada n+1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x_{n+1} = 0,5 x_n + 4 dengan x_0 = 2, solusi tunggal memberikan x_1 = 5, x_2 = 6,5, dan x_3 = 7,25; jika diminta mundur ke x_{-1} maka harus dipakai a = 0,5 ≠ 0 sehingga x_{-1} = (2-4)/0,5 = -4. Latihan: tunjukkan mengapa x_{n+1} = 0·x_n + 7 tidak memiliki invers mundur tunggal.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teorema eksistensi Picard–Lindelöf untuk persamaan diferensial kontinu.</p>
<h4>Keterkaitan</h4>
<p>Menjamin validitas solusi umum berparameter satu konstanta bebas C pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua barisan berbeda dapat memiliki x_0 yang sama pada persamaan beda linear orde satu yang terdefinisi penuh.</p>
</details>
<details>
<summary><h3>C. Dinamika pertumbuhan geometrik homogen x_{n+1} = a x_n</h3></summary>
<p><strong>Brief:</strong> Menganalisis seluruh rezim kualitatif dari persamaan homogen berkoefisien konstan orde satu.</p>
<h4>Tujuan</h4>
<p>Mengklasifikasikan perilaku barisan x_n = a^n x_0 untuk tujuh kasus parameter a: a &gt; 1, a = 1, 0 &lt; a &lt; 1, a = 0, -1 &lt; a &lt; 0, a = -1, dan a &lt; -1.</p>
<h4>Poin bahasan</h4>
<p>Solusi tertutup x_n = a^n x_0; sifat monoton vs berganti tanda (alternating); konvergensi ke nol vs divergensi tak terbatas vs osilasi period-2; peran tanda x_0 hanya sebagai pencerminan skala.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio pengali a in R; nilai awal x_0 ≠ 0; nilai mutlak |a| sebagai penentu stabilitas terhadap titik asal 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Klasifikasi cepat: (1) periksa tanda a (a &gt; 0 monoton, a &lt; 0 berganti tanda); (2) periksa besar |a| (|a| &lt; 1 menuju 0, |a| = 1 magnitudo tetap, |a| &gt; 1 membesar tanpa batas).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: bandingkan a = 0,8 (x_0 = 10 → 8, 6,4, 5,12, ...) dengan a = -0,8 (10 → -8, 6,4, -5,12, ...) dan a = -1,2 (10 → -12, 14,4, -17,28, ...). Latihan: tentukan semua nilai a sehingga |x_4 / x_0| = 16 dan x_n berganti tanda tiap langkah.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup analisis nonlinear atau osilasi akibat keterlambatan waktu orde dua (Bab 5 &amp; 10).</p>
<h4>Keterkaitan</h4>
<p>Menjadi batu bata utama solusi homogen pada Bab 3 dan analisis linearisasi di sekitar titik tetap Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan kasus a = -1 (periodik 2: x_0, -x_0, x_0, ...) dengan kasus menuju nol atau menyebutnya divergen tak terbatas.</p>
</details>
<details>
<summary><h3>D. Prinsip superposisi pada persamaan linear orde satu</h3></summary>
<p><strong>Brief:</strong> Menjelaskan struktur aljabar solusi umum sebagai jumlah solusi homogen dan satu solusi khusus.</p>
<h4>Tujuan</h4>
<p>Memecah masalah linear tak homogen x_{n+1} = a_n x_n + g_n menjadi submasalah homogen dan submasalah khusus, lalu menggabungkan keduanya secara sah.</p>
<h4>Poin bahasan</h4>
<p>Struktur x_n = x_n^(h) + x_n^(p); penjumlahan respon terhadap dua suku paksa g_n^(1) + g_n^(2); pembuktian mengapa prinsip superposisi gagal pada persamaan nonlinear seperti x_{n+1} = r x_n (1 - x_n).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator linear L(x_n) = x_{n+1} - a_n x_n; solusi homogen L(x_n^(h)) = 0; solusi khusus L(x_n^(p)) = g_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur superposisi: (1) jika L(x^(1)) = g^(1) dan L(x^(2)) = g^(2), maka L(x^(1) + x^(2)) = g^(1) + g^(2); (2) bentuk solusi umum x_n = C x_n^(h) + x_n^(p); (3) terapkan x_0 baru setelah penggabungan selesai untuk mencari C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x_{n+1} - 2x_n = 3 + 2^n, pecah menjadi paksa 3 (solusi khusus -3) dan paksa 2^n (solusi khusus n·2^{n-1}), sehingga x_n = C·2^n - 3 + n·2^{n-1}. Latihan: uji dengan x_0 = 1 untuk menemukan C dan verifikasi x_1 dan x_2 langsung dari persamaan awal.</p>
<h4>Batas Cakupan</h4>
<p>Penerapan lengkap metode koefisien tak tentu untuk berbagai bentuk g_n dibahas sistematis pada Bab 3 dan Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan aljabar linear dasar ke analisis persamaan beda orde satu maupun orde dua (Bab 4 &amp; 6).</p>
<h4>Kesalahan umum</h4>
<p>Menentukan konstanta C dari syarat awal x_0 hanya menggunakan x_n^(h) sebelum menambahkan solusi khusus x_n^(p).</p>
</details>
<details>
<summary><h3>E. Pemodelan perubahan persentase tetap dan inflasi diskret</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan masalah laju pertumbuhan/penyusutan persentase bertahap ke persamaan linear orde satu.</p>
<h4>Tujuan</h4>
<p>Memodelkan efek ganda seperti kenaikan harga persentase tahunan ditambah subsidi nominal, atau penyusutan inventaris ditambah pengisian ulang tetap.</p>
<h4>Poin bahasan</h4>
<p>Hubungan tingkat perubahan persentase p% per periode dengan faktor pengali a = 1 + p/100 (naik) atau a = 1 - p/100 (turun); pembedaan pertumbuhan relatif vs perubahan absolut; efek pembulatan persen majemuk.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Laju persentase r (desimal); faktor pertumbuhan/peluruhan a = 1 ± r; suku penyesuaian tetap b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah pemodelan: (1) ubah persen ke desimal; (2) nyatakan nilai baru setelah persentase sebagai (1 ± r)x_n; (3) tambahkan/kurangkan suku tetap b; (4) cek makna batas saat n membesar (apakah ada nilai kesetimbangan b/(1-a)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: kadar obat dalam darah turun 25% tiap 6 jam dan diberi dosis baru 40 mg tiap 6 jam: C_{n+1} = 0,75 C_n + 40. Dari C_0 = 0, diperoleh C_1 = 40 mg, C_2 = 70 mg, C_3 = 92,5 mg, menuju batas tunak C* = 40 / 0,25 = 160 mg. Latihan: hitung C_1 hingga C_4 jika dosis diturunkan menjadi 30 mg dan pasien memiliki C_0 = 80 mg.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model farmakokinetik multi-kompartemen maupun infus kontinu (cakupan buku pemodelan kesehatan).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi kesetimbangan untuk Bab 7 dan optimasi simpanan bertahap Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap dua kali penurunan 10% setara dengan penurunan 20%, padahal faktor pengalinya 0,9^2 = 0,81 (turun 19%).</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Menyelesaikan persamaan beda orde satu secara tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan perangkat lengkap mencari rumus eksplisit x_n untuk persamaan beda linear orde satu, mulai dari iterasi maju (unrolling), rumus umum koefisien konstan, variasi konstanta koefisien berubah, hingga transformasi Riccati/linearisasi khusus.</p>
<details>
<summary><h3>A. Metode iterasi berulang (unrolling) dari kondisi awal</h3></summary>
<p><strong>Brief:</strong> Menemukan pola solusi tertutup dengan mengekspansi suku-suku awal secara terstruktur.</p>
<h4>Tujuan</h4>
<p>Melakukan ekspansi simbolik 3–4 langkah dari x_0, merangkum jumlah deret geometri hingga, dan membuktikan kebenaran rumus dugaan menggunakan induksi.</p>
<h4>Poin bahasan</h4>
<p>Ekspansi mundur dari x_n ke x_0; penjumlahan parsial geometri ∑_{k=0}^{n-1} a^k = (1 - a^n)/(1 - a) untuk a ≠ 1 dan n untuk a = 1; kewajiban pembuktian induksi agar pola bukan sekadar tebakan.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jumlah hingga geometri S_n(a) = (1 - a^n)/(1 - a) untuk a ≠ 1; suku ke-n eksplisit x_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah unrolling: (1) tulis x_1, x_2, x_3 tanpa menyederhanakan perkalian dulu; (2) kenali pola koefisien x_0 dan deret suku paksa; (3) jumlahkan deret hingga; (4) substitusi kembali ke persamaan awal untuk verifikasi identitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+1} = 3x_n + 2 dengan x_0 = 1 menghasilkan x_1 = 3(1)+2, x_2 = 3^2(1)+2(3+1), ..., x_n = 3^n + 2(3^n - 1)/2 = 2·3^n - 1. Uji n=0: 2(1)-1=1; n=2: 2(9)-1=17 = 3(5)+2. Latihan: gunakan unrolling untuk x_{n+1} = 0,5 x_n + 6 dengan x_0 = 4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode fungsi pembangkit maupun Master Theorem (cabang Matematika Diskrit Buku 12–16).</p>
<h4>Keterkaitan</h4>
<p>Memberi dasar intuitif untuk rumus umum koefisien konstan pada subbab 3B.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menyederhanakan angka tiap langkah saat unrolling sehingga pola jumlah geometri menjadi tersembunyi.</p>
</details>
<details>
<summary><h3>B. Rumus tertutup umum kasus koefisien konstan</h3></summary>
<p><strong>Brief:</strong> Menurunkan dan memakai rumus langsung untuk x_{n+1} = a x_n + b dengan pemisahan kasus a = 1 dan a ≠ 1.</p>
<h4>Tujuan</h4>
<p>Menghitung suku ke-n dalam satu langkah untuk berbagai tanda a dan b tanpa harus mengulang ekspansi iterasi tiap kali.</p>
<h4>Poin bahasan</h4>
<p>Kasus a ≠ 1: x_n = a^n (x_0 - x*) + x* dengan titik tetap x* = b / (1 - a); kasus degenerasi a = 1: barisan aritmetika x_n = x_0 + n b; tafsir geometrik sebagai peluruhan/pertumbuhan simpangan dari x*.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Titik tetap x* = b/(1 - a) untuk a ≠ 1; simpangan deviasi u_n = x_n - x* yang memenuhi persamaan homogen u_{n+1} = a u_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur cepat: (1) periksa apakah a = 1; (2) jika a = 1, pakai x_n = x_0 + nb; (3) jika a ≠ 1, hitung x* = b/(1-a), lalu substitusi ke x_n = a^n(x_0 - x*) + x*; (4) verifikasi di n = 0 dan n = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+1} = 0,6 x_n + 12 dengan x_0 = 50 → x* = 12 / (1 - 0,6) = 30, jadi x_n = 30 + 20(0,6)^n. Pada n = 3 diperoleh x_3 = 30 + 20(0,216) = 34,32. Latihan: selesaikan x_{n+1} = -0,5 x_n + 9 dengan x_0 = 2 dan hitung x_4.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku khusus bila a dan b konstan terhadap n; suku paksa bergantung n ditangani di subbab 3C dan Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Digunakan langsung sebagai rumus dasar pada Bab 7 (keseimbangan) dan Bab 14 (tabungan &amp; pinjaman).</p>
<h4>Kesalahan umum</h4>
<p>Membagi dengan (1 - a) saat a = 1 sehingga terjadi pembagian dengan nol.</p>
</details>
<details>
<summary><h3>C. Solusi tertutup suku paksa bergantung waktu g(n)</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan x_{n+1} = a x_n + g(n) untuk suku paksa polinomial, eksponensial, dan kombinasinya.</p>
<h4>Tujuan</h4>
<p>Menentukan bentuk uji solusi khusus (ansatz) termasuk kasus resonansi ketika suku paksa sebanding dengan solusi homogen a^n.</p>
<h4>Poin bahasan</h4>
<p>Bentuk uji polinomial derajat m untuk g(n) polinomial; bentuk uji A r^n untuk g(n) = c r^n dengan r ≠ a; aturan resonansi A n a^n ketika r = a; kasus jumlah beberapa fungsi dasar melalui superposisi.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Solusi umum x_n = C a^n + x_n^(p); pengali resonansi n jika r = a; koefisien tak tentu A, B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Algoritma koefisien tak tentu: (1) tulis solusi homogen C a^n; (2) pilih ansatz x_n^(p) sesuai g(n); (3) jika ansatz beririsan dengan a^n, kalikan dengan n; (4) substitusi ke persamaan, samakan koefisien sejenis; (5) cari C dari x_0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+1} - 2x_n = 3·2^n dengan x_0 = 5. Karena resonansi (r = a = 2), uji x_n^(p) = A n 2^n → A(n+1)2^{n+1} - 2A n 2^n = 2A 2^n = 3·2^n → A = 3/2. Jadi x_n = C·2^n + (3/2) n 2^n; dari x_0 = 5 didapat C = 5. Latihan: selesaikan x_{n+1} - 3x_n = 4n dengan x_0 = 1.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup kasus umum transformasi Z atau fungsi pembangkit penuh (dibahas ringkas sebagai catatan perbandingan).</p>
<h4>Keterkaitan</h4>
<p>Menjadi versi orde satu dari metode umum persamaan tak homogen pada Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalikan ansatz dengan faktor n pada kasus resonansi r = a, sehingga menghasilkan kontradiksi 0 = c.</p>
</details>
<details>
<summary><h3>D. Koefisien berubah terhadap indeks: rumus produk-jumlah</h3></summary>
<p><strong>Brief:</strong> Menurunkan solusi umum persamaan linear orde satu tak otonom x_{n+1} = a_n x_n + g_n.</p>
<h4>Tujuan</h4>
<p>Menggunakan faktor pengali (integrating/summing factor) untuk mereduksi persamaan koefisien berubah menjadi selisih teleskopik.</p>
<h4>Poin bahasan</h4>
<p>Notasi produk ∏_{j=0}^{n-1} a_j (produk kosong = 1); faktor jumlah μ_n = 1 / ∏_{j=0}^{n-1} a_j untuk a_j ≠ 0; reduksi Δ(μ_n x_n) = μ_{n+1} g_n; kasus faktorial seperti (n+1)x_{n+1} = n x_n + g_n.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Produk kosong ∏_{j=0}^{-1} a_j = 1; faktor jumlah μ_n; penjumlahan teleskopik ∑_{k=0}^{n-1} Δ(μ_k x_k) = μ_n x_n - μ_0 x_0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) pastikan a_j ≠ 0 pada rentang indeks; (2) bentuk μ_n = (∏_{j=0}^{n-1} a_j)^{-1}; (3) kalikan persamaan dengan μ_{n+1}; (4) jumlahkan dari k = 0 sampai n-1; (5) selesaikan untuk x_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+1} = ((n+1)/(n+2)) x_n + 1/(n+2) dengan x_0 = 0. Kalikan (n+2): (n+2)x_{n+1} - (n+1)x_n = 1. Jumlahkan dari k=0..n-1: (n+1)x_n - 1·x_0 = n, jadi x_n = n/(n+1). Uji n=1: 1/2 = (1/2)(0) + 1/2. Latihan: selesaikan x_{n+1} = (n+1)x_n + (n+1)! dengan x_0 = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas masalah nilai batas kontinu atau persamaan diferensial linear orde satu (faktor integrasi ODE).</p>
<h4>Keterkaitan</h4>
<p>Memperluas cakupan Bab 2A dan menjadi dasar untuk model populasi berparameter musiman.</p>
<h4>Kesalahan umum</h4>
<p>Salah menyamakan indeks μ_n dan μ_{n+1} ketika mengalikan ruas kanan g_n.</p>
</details>
<details>
<summary><h3>E. Substitusi reduksi persamaan nonlinear khusus ke linear</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan kelas khusus persamaan nonlinear orde satu melalui transformasi variabel.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi persamaan bertipe Bernoulli diskret, pangkat multiplikatif, atau fraksional linear (Riccati sederhana) dan mengubahnya menjadi persamaan linear orde satu.</p>
<h4>Poin bahasan</h4>
<p>Transformasi logaritma y_n = ln x_n untuk x_{n+1} = c x_n^p (dengan x_n &gt; 0); transformasi resiprokal y_n = 1/x_n untuk persamaan Beverton–Holt x_{n+1} = R x_n / (1 + α x_n); transformasi homogenisasi rasional Riccati x_{n+1} = (a x_n + b)/(c x_n + d).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Variabel transformasi y_n; domain sah (x_n &gt; 0 untuk log, x_n ≠ 0 untuk resiprokal); pemetaan balik x_n dari y_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur transformasi: (1) uji apakah pola sesuai logaritma atau resiprokal; (2) periksa syarat domain agar tidak terjadi ln(≤0) atau bagi nol; (3) selesaikan persamaan linear dalam y_n; (4) transformasikan kembali ke x_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: model Beverton–Holt x_{n+1} = 2x_n / (1 + 0,5 x_n) dengan x_0 = 1. Ambil y_n = 1/x_n: y_{n+1} = 0,5 y_n + 0,25 dengan y_0 = 1. Titik tetap y* = 0,5, jadi y_n = 0,5 + 0,5(0,5)^n = (1 + 0,5^n)/2, maka x_n = 2/(1 + 0,5^n). Latihan: selesaikan x_{n+1} = 3 x_n^2 (x_0 = 1/3) memakai y_n = ln x_n.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk kelas terintegralkan eksak; peta logistik umum x_{n+1} = r x_n(1-x_n) tidak dapat dilinearkan secara global (dibahas di Bab 8 &amp; 10).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan penyelesaian eksak model Beverton–Holt yang kembali diulas pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan syarat domain seperti x_n = 0 sebelum mengambil resiprokal y_n = 1/x_n.</p>
</details>
<details>
<summary><h3>F. Verifikasi aljabar dan numerik terhadap solusi tertutup</h3></summary>
<p><strong>Brief:</strong> Membangun kebiasaan memeriksa setiap solusi tertutup sebelum dipakai untuk prediksi.</p>
<h4>Tujuan</h4>
<p>Menguji rumus eksplisit melalui dua lapis cek: substitusi simbolik ke persamaan beda asli dan cek silang numerik pada tiga indeks awal plus satu indeks menengah.</p>
<h4>Poin bahasan</h4>
<p>Validasi syarat awal x_0; substitusi x_n dan x_{n+1} ke ruas kiri dan kanan; identifikasi galat tanda atau pergeseran indeks (off-by-one); perbandingan terhadap iterasi langsung.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Residu verifikasi R_n = x_{n+1}^(rumus) - a_n x_n^(rumus) - g_n; target R_n = 0 identik untuk semua n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Checklist validasi: (1) masukkan n = 0 pada rumus tertutup dan pastikan cocok dengan x_0; (2) hitung x_1, x_2, x_3 secara rekursif; (3) cocokkan dengan rumus tertutup; (4) sederhanakan residu simbolik R_n dan pastikan nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk kandidat x_n = 2·3^n - 1 pada x_{n+1} = 3x_n + 2, substitusi memberi R_n = (2·3^{n+1}-1) - 3(2·3^n-1) - 2 = (6·3^n - 1) - (6·3^n - 3) - 2 = 0 identik. Latihan: temukan letak kesalahan pada kandidat x_n = 4(0,5)^n + 8 untuk x_{n+1} = 0,5 x_n + 6 dengan x_0 = 12.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pembuktian formal dengan perangkat lunak komputer aljabar.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup Bab 3 sekaligus standar kontrol mutu bagi seluruh bab latihan (Bab 12–13).</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa kecocokan pada n = 0 dan n = 1, padahal kesalahan faktor eksponensial kadang baru terlihat pada n = 2.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Persamaan beda linear orde dua homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat persamaan beda dari orde satu ke orde dua homogen berkoefisien konstan x_{n+2} + p x_{n+1} + q x_n = 0, menjelaskan peran dua kondisi awal, kebebasan linear via determinan Casoratian, dan metode akar karakteristik.</p>
<details>
<summary><h3>A. Bentuk baku dan makna dua kondisi awal</h3></summary>
<p><strong>Brief:</strong> Menghubungkan persamaan beda orde dua dengan kebutuhan informasi dua langkah masa lalu.</p>
<h4>Tujuan</h4>
<p>Menyatakan persamaan beda linear orde dua homogen dalam bentuk baku dan menjelaskan mengapa nilai x_0 saja tidak cukup menentukan barisan.</p>
<h4>Poin bahasan</h4>
<p>Bentuk baku x_{n+2} + p x_{n+1} + q x_n = 0 dengan syarat q ≠ 0 agar sungguh berorde dua; contoh klasik ketergantungan dua periode (lagged demand, deret Fibonacci); kebutuhan tepat dua kondisi awal (x_0, x_1).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien real konstan p, q dengan q ≠ 0; kondisi awal (x_0, x_1) in R^2; ruang solusi berdimensi 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasi: (1) pastikan koefisien x_{n+2} bernilai 1; (2) periksa q ≠ 0 (bila q = 0 persamaan merosot menjadi orde satu dalam y_n = x_{n+1}); (3) pastikan tersedia dua nilai awal berurutan x_0 dan x_1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 5x_{n+1} + 6x_n = 0 dengan x_0 = 2 dan x_1 = 5 memberikan x_2 = 5(5) - 6(2) = 13, x_3 = 5(13) - 6(5) = 35. Latihan: tentukan x_2, x_3, x_4 jika x_0 = 1 dan x_1 = 3, lalu bandingkan dengan kasus q = 0.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada koefisien konstan homogen; suku paksa tak homogen dibahas pada Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep orde dari Bab 1E dan 2A menuju persamaan berdimensi solusi dua.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap x_0 dan x_2 selalu dapat dipakai sebagai pengganti (x_0, x_1) tanpa mengecek kemungkinan nilai determinan nol.</p>
</details>
<details>
<summary><h3>B. Independensi linear solusi dan Casoratian</h3></summary>
<p><strong>Brief:</strong> Menguji apakah dua solusi membentuk basis ruang solusi persamaan beda orde dua.</p>
<h4>Tujuan</h4>
<p>Menghitung determinan Casoratian dua barisan untuk membedakan pasangan solusi bebas linear dari pasangan yang sekadar kelipatan skalar.</p>
<h4>Poin bahasan</h4>
<p>Analogi diskret dari Wronskian; definisi Casoratian W(n) = det [[u_n, v_n], [u_{n+1}, v_{n+1}]]; teorema Abel diskret W(n) = q^n W(0) (karena q ≠ 0, bebas linear di n = 0 menjamin bebas linear di semua n).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Casoratian W(n) = u_n v_{n+1} - v_n u_{n+1}; syarat basis W(0) ≠ 0; kombinasi linear x_n = c_1 u_n + c_2 v_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji basis: (1) verifikasi u_n dan v_n masing-masing memenuhi persamaan homogen; (2) hitung W(0) = u_0 v_1 - v_0 u_1; (3) jika W(0) ≠ 0, maka {u_n, v_n} adalah himpunan fundamental solusi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk u_n = 2^n dan v_n = 3^n, W(0) = 1·3 - 1·2 = 1 ≠ 0 sehingga keduanya bebas linear; untuk u_n = 2^n dan v_n = n 2^n, W(0) = 1·2 - 0·1 = 2 ≠ 0. Latihan: hitung W(0) dan W(2) bagi pasangan u_n = 4^n, v_n = (-1)^n dan cocokkan dengan rumus q^n W(0) pada persamaan dengan q = -4.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas Casoratian orde tinggi n &gt; 2 secara mendalam maupun teori sistem matriks umum.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan formal mengapa akar kembar memerlukan faktor pengali n pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menguji kebebasan linear dengan membandingkan nilai u_0 dan v_0 saja tanpa memeriksa suku n = 1.</p>
</details>
<details>
<summary><h3>C. Substitusi eksponensial dan persamaan karakteristik</h3></summary>
<p><strong>Brief:</strong> Menurunkan persamaan kuadratik karakteristik dari ansatz x_n = λ^n.</p>
<h4>Tujuan</h4>
<p>Menyusun persamaan karakteristik λ^2 + pλ + q = 0 dan menghitung diskriminan D = p^2 - 4q sebagai penentu sifat akar.</p>
<h4>Poin bahasan</h4>
<p>Substitusi x_n = λ^n (λ ≠ 0) menghasilkan faktor λ^n(λ^2 + pλ + q) = 0; syarat λ ≠ 0 terpenuhi karena q ≠ 0; hubungan Vieta λ_1 + λ_2 = -p dan λ_1 λ_2 = q.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Akar karakteristik λ_1, λ_2; diskriminan D = p^2 - 4q; tiga kasus: D &gt; 0 (real berbeda), D = 0 (real kembar), D &lt; 0 (kompleks konjugat).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) ganti x_{n+2}, x_{n+1}, x_n berturut-turut dengan λ^2, λ, 1; (2) pastikan q ≠ 0 sehingga λ = 0 bukan akar; (3) hitung D = p^2 - 4q; (4) cari kedua akar λ_1, λ_2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 5x_{n+1} + 6x_n = 0 memberi λ^2 - 5λ + 6 = (λ - 2)(λ - 3) = 0, jadi D = 25 - 24 = 1 &gt; 0 dengan akar real berbeda λ_1 = 2, λ_2 = 3. Latihan: susun persamaan karakteristik dan hitung diskriminan untuk x_{n+2} - 4x_{n+1} + 4x_n = 0 dan x_{n+2} - 2x_{n+1} + 2x_n = 0.</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi detail perilaku setiap rezim akar dibahas secara menyeluruh pada Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aljabar kuadratik sekolah dengan sistem dinamik diskret.</p>
<h4>Kesalahan umum</h4>
<p>Lupa tanda negatif ketika memindahkan p x_{n+1} dan q x_n dari ruas kanan ke ruas kiri sebelum membentuk λ^2 + pλ + q = 0.</p>
</details>
<details>
<summary><h3>D. Menentukan konstanta integrasi dari syarat awal</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan sistem linear 2×2 untuk mencari koefisien c_1 dan c_2 dari (x_0, x_1).</p>
<h4>Tujuan</h4>
<p>Menghitung c_1 dan c_2 secara tepat untuk kasus akar real berbeda maupun akar kembar, lalu memverifikasi x_2.</p>
<h4>Poin bahasan</h4>
<p>Sistem c_1 u_0 + c_2 v_0 = x_0 dan c_1 u_1 + c_2 v_1 = x_1; determinan sistem persis sama dengan Casoratian W(0); pemeriksaan balik terhadap x_2 rekursif.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor konstanta (c_1, c_2); sistem linear 2×2; matriks Casoratian awal M_0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) tulis solusi umum x_n = c_1 u_n + c_2 v_n; (2) masukkan n = 0 dan n = 1; (3) selesaikan sistem 2×2 dengan eliminasi atau aturan Cramer; (4) cek kesesuaian x_2 dari rumus dan dari persamaan beda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x_{n+2} - 5x_{n+1} + 6x_n = 0 dengan x_0 = 2, x_1 = 5: c_1 + c_2 = 2 dan 2c_1 + 3c_2 = 5 → c_1 = 1, c_2 = 1 → x_n = 2^n + 3^n. Cek x_2: 4 + 9 = 13. Latihan: cari c_1, c_2 jika x_0 = 3 dan x_1 = 7, lalu verifikasi x_2.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk dua kondisi awal berurutan; kasus kondisi batas terpisah (x_0 dan x_N) tidak menjadi fokus utama buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan secara konkret persoalan orde dua yang dirumuskan di subbab 4A–4C.</p>
<h4>Kesalahan umum</h4>
<p>Menukar nilai c_1 dan c_2 saat menuliskan kembali bentuk x_n = c_1 λ_1^n + c_2 λ_2^n.</p>
</details>
<details>
<summary><h3>E. Analogi dan perbedaan dengan persamaan diferensial orde dua</h3></summary>
<p><strong>Brief:</strong> Memperjelas perbedaan makna posisi akar karakteristik di bidang kompleks antara diskret dan kontinu.</p>
<h4>Tujuan</h4>
<p>Membandingkan syarat kestabilan Re(λ) &lt; 0 pada ODE dengan syarat kestabilan |λ| &lt; 1 pada persamaan beda, serta perbedaan peran akar negatif.</p>
<h4>Poin bahasan</h4>
<p>Pada ODE e^{λt}: kestabilan ditentukan oleh sumbu imajiner (Re(λ) &lt; 0); pada persamaan beda λ^n: kestabilan ditentukan oleh lingkaran satuan (|λ| &lt; 1); akar real negatif memicu osilasi bolak-balik tanda pada diskret tetapi tidak muncul dari e^{λt} real.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Lingkaran satuan |λ| &lt; 1 (stabil asimtotik pada diskret); setengah bidang kiri Re(λ) &lt; 0 (stabil pada kontinu).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tabel perbandingan cepat: (1) λ = 0,5 → diskret menuju 0 (stabil), kontinu tumbuh (tak stabil); (2) λ = -0,5 → diskret osilasi menuju 0 (stabil), kontinu meluruh monoton (stabil); (3) λ = 1,1 → keduanya tumbuh tak terbatas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: persamaan x_{n+2} - 0,25 x_n = 0 memiliki akar λ = ±0,5; karena |±0,5| = 0,5 &lt; 1 maka semua solusi menuju 0 sambil berosilasi. Sebaliknya, pada ODE y'' - 0,25 y = 0, akar λ = +0,5 membuat solusi tumbuh eksponensial. Latihan: klasifikasikan kestabilan pasangan akar (0,8; -0,9) di dunia diskret vs kontinu.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan rinci mengenai kestabilan titik tetap sistem nonlinear diserahkan ke Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Mencegah transfer intuisi ODE yang salah ke dunia diskret.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap akar λ = -2 stabil pada persamaan beda hanya karena nilainya negatif (&lt; 0).</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Akar karakteristik dan klasifikasi perilaku</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas ketiga kasus akar karakteristik persamaan orde dua—real berbeda, real kembar, dan kompleks konjugat—serta memetakan wilayah kestabilan segitiga di bidang parameter (p, q).</p>
<details>
<summary><h3>A. Kasus dua akar real berbeda (D &gt; 0)</h3></summary>
<p><strong>Brief:</strong> Menganalisis bentuk solusi dan dominansi akar terbesar secara magnitudo pada kasus D &gt; 0.</p>
<h4>Tujuan</h4>
<p>Menulis solusi umum x_n = c_1 λ_1^n + c_2 λ_2^n dan menentukan perilaku jangka panjang dari akar dominan.</p>
<h4>Poin bahasan</h4>
<p>Syarat D = p^2 - 4q &gt; 0; definisi akar dominan (|λ_1| &gt; |λ_2|); perilaku rasio x_{n+1}/x_n → λ_1 jika c_1 ≠ 0; efek kedua akar negatif vs bertanda campuran.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Akar real λ_1 ≠ λ_2; akar dominan λ_dom dengan |λ_dom| = max(|λ_1|, |λ_2|).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis perilaku: (1) cari λ_1, λ_2; (2) bandingkan nilai mutlaknya; (3) jika |λ_1| &lt; 1 dan |λ_2| &lt; 1 solusi menuju 0; (4) jika salah satu |λ_i| &gt; 1 dan koefisiennya tak nol, solusi tumbuh mengikuti λ_i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 0,2 x_{n+1} - 0,15 x_n = 0 memiliki akar λ_1 = 0,5 dan λ_2 = -0,3. Karena keduanya di dalam lingkaran satuan, x_n → 0; untuk n besar dan c_1 ≠ 0, tanda akan mengikuti akar dominan 0,5 (monoton). Latihan: selesaikan kasus x_0 = 1, x_1 = 0,5 dan periksa apakah komponen (-0,3)^n hilang.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup kasus khusus batas |λ_1| = |λ_2| dengan tanda berlawanan (dibahas sekilas di subbab 5D).</p>
<h4>Keterkaitan</h4>
<p>Memperluas subbab 4C dengan analisis rezim jangka panjang.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap akar yang paling besar secara aljabar (misal +0,2) selalu mendominasi akar negatif lebih besar mutlaknya (misal -0,9).</p>
</details>
<details>
<summary><h3>B. Kasus akar real kembar (D = 0)</h3></summary>
<p><strong>Brief:</strong> Menurunkan solusi kedua n λ^n dan menafsirkan pertumbuhan polinomial-eksponensial.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan persamaan beda dengan diskriminan nol dan menguji kestabilannya pada batas |λ| &lt; 1 vs |λ| = 1.</p>
<h4>Poin bahasan</h4>
<p>Akar ganda λ = -p/2; pembuktian bahwa v_n = n λ^n adalah solusi kedua yang bebas linear dari u_n = λ^n; sifat limit n λ^n → 0 untuk semua |λ| &lt; 1 namun tumbuh linear untuk λ = 1 dan berosilasi tumbuh untuk λ = -1.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Solusi umum x_n = (c_1 + c_2 n) λ^n; Casoratian W(n) = λ^{2n+1} ≠ 0 untuk λ ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penyelesaian: (1) pastikan D = p^2 - 4q = 0; (2) hitung λ = -p/2; (3) tulis x_n = (c_1 + c_2 n) λ^n; (4) gunakan x_0 → c_1 dan x_1 → (c_1 + c_2)λ untuk menentukan c_1 dan c_2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - x_{n+1} + 0,25 x_n = 0 memiliki D = 1 - 1 = 0 dan λ = 0,5, sehingga x_n = (c_1 + c_2 n)(0,5)^n. Untuk x_0 = 4, x_1 = 3 didapat c_1 = 4 dan (4 + c_2)(0,5) = 3 → c_2 = 2, jadi x_n = (4 + 2n)(0,5)^n. Latihan: tentukan nilai maksimum barisan tersebut dan cek limitnya saat n → tak hingga.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas blok Jordan untuk orde ≥ 3 (ranah aljabar linear lanjutan).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kasus degenerasi dari metode substitusi Bab 4C.</p>
<h4>Kesalahan umum</h4>
<p>Menulis solusi umum akar kembar hanya sebagai x_n = c_1 λ^n + c_2 λ^n yang sebenarnya gagal membentuk basis.</p>
</details>
<details>
<summary><h3>C. Kasus akar kompleks konjugat (D &lt; 0) dan osilasi teredam</h3></summary>
<p><strong>Brief:</strong> Mengubah akar kompleks α ± iβ ke bentuk polar r e^{±iθ} untuk menghasilkan solusi real osilatori.</p>
<h4>Tujuan</h4>
<p>Menghitung modulus r, sudut argumen θ, dan periode semu T = 2π/θ untuk mengklasifikasikan osilasi teredam, tetap, atau membesar.</p>
<h4>Poin bahasan</h4>
<p>Modulus r = √(α^2 + β^2) = √q; sudut θ = atan2(β, α) dalam (0, π); bentuk real x_n = r^n (A cos(nθ) + B sin(nθ)) atau C r^n cos(nθ - φ); hubungan r &lt; 1 (teredam), r = 1 (periodik/kuasi-periodik), r &gt; 1 (meledak).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasangan akar konjugat λ = r(cos θ ± i sin θ); modulus r = √q &gt; 0; sudut fase θ in (0, π) radian; frekuensi angular diskret θ rad/langkah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur polar: (1) hitung α = -p/2 dan β = √(4q - p^2)/2; (2) hitung r = √q; (3) tentukan θ dengan memperhatikan kuadran tanda α (kuadran II bila α &lt; 0); (4) terapkan x_0 = A dan x_1 = r(A cos θ + B sin θ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - x_{n+1} + x_n = 0 memberi α = 0,5, β = √3/2, r = 1, θ = π/3 (60°). Solusi umum x_n = A cos(nπ/3) + B sin(nπ/3) bersifat periodik tepat dengan periode 6. Latihan: ubah x_{n+2} + 0,5 x_n = 0 ke bentuk polar dan hitung x_0 sampai x_4 untuk x_0 = 2, x_1 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas transformasi Fourier diskret maupun analisis spektral sinyal.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan matematis langsung menuju model osilasi ekonomi Samuelson (Bab 16) dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan arctan(β/α) tanpa koreksi +π ketika α &lt; 0 sehingga sudut θ keliru kuadran.</p>
</details>
<details>
<summary><h3>D. Segitiga kestabilan dalam bidang parameter (p, q)</h3></summary>
<p><strong>Brief:</strong> Menentukan syarat perlu dan cukup agar kedua akar karakteristik berada di dalam lingkaran satuan |λ| &lt; 1.</p>
<h4>Tujuan</h4>
<p>Menerapkan tiga ketidaksamaan sederhana (kriteria Schur–Cohn orde dua) tanpa perlu menghitung akar kuadrat atau sudut kompleks.</p>
<h4>Poin bahasan</h4>
<p>Syarat perlu dan cukup kestabilan asimtotik untuk x_{n+2} + p x_{n+1} + q x_n = 0: (1) q &lt; 1, (2) 1 + p + q &gt; 0, (3) 1 - p + q &gt; 0 (atau diringkas |p| &lt; 1 + q &lt; 2). Makna geometrik tiga sisi segitiga di bidang (p, q).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Samuelson (1939).</p>
<h4>Definisi &amp; notasi</h4>
<p>Segitiga kestabilan S = {(p, q) in R^2 : |p| &lt; 1 + q &lt; 2}; parabola batas diskriminan D = p^2 - 4q = 0 yang membelah osilasi kompleks dari real.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji cepat tanpa mencari akar: (1) cek q &lt; 1; (2) cek 1 + p + q &gt; 0; (3) cek 1 - p + q &gt; 0; jika ketiga syarat terpenuhi, semua solusi menuju 0. Jika salah satu &gt; berubah menjadi =, sistem berada pada batas kestabilan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: uji x_{n+2} - 1,2 x_{n+1} + 0,5 x_n = 0 (p = -1,2; q = 0,5). Cek: (1) q = 0,5 &lt; 1 (ya); (2) 1 - 1,2 + 0,5 = 0,3 &gt; 0 (ya); (3) 1 + 1,2 + 0,5 = 2,7 &gt; 0 (ya). Karena D = 1,44 - 2 = -0,56 &lt; 0, sistem berosilasi teredam stabil. Latihan: tentukan selang nilai α agar x_{n+2} - α x_{n+1} + 0,8 x_n = 0 stabil.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kriteria Jury umum untuk polinomial derajat ≥ 3.</p>
<h4>Keterkaitan</h4>
<p>Dipakai ulang langsung untuk memetakan wilayah siklus bisnis Samuelson pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Hanya memeriksa q &lt; 1 dan lupa memeriksa syarat 1 + p + q &gt; 0 serta 1 - p + q &gt; 0.</p>
</details>
<details>
<summary><h3>E. Rekonstruksi koefisien dari pola barisan yang diamati</h3></summary>
<p><strong>Brief:</strong> Memecahkan masalah invers: menemukan persamaan beda orde dua dari perilaku dan data awal.</p>
<h4>Tujuan</h4>
<p>Membangun persamaan beda dari pasangan akar yang diinginkan (misal osilasi periode 4) atau dari empat suku berurutan data.</p>
<h4>Poin bahasan</h4>
<p>Konstruksi melalui Vieta: p = -(λ_1 + λ_2) dan q = λ_1 λ_2; penentuan p, q dari empat suku berurutan x_0, x_1, x_2, x_3 dengan menyelesaikan sistem linear 2×2; uji kecocokan suku kelima.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Relasi Vieta p = -2r cos θ, q = r^2 untuk akar kompleks; matriks data Hankel 2×2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur identifikasi parameter: (1) dari akar target, bentuk (λ - λ_1)(λ - λ_2) = 0; (2) dari data, tulis x_2 = -p x_1 - q x_0 dan x_3 = -p x_2 - q x_1; (3) selesaikan untuk p dan q; (4) validasi terhadap x_4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk merancang barisan dengan osilasi tetap periode 4 (θ = π/2, r = 1), diperoleh p = -2 cos(π/2) = 0 dan q = 1, yakni x_{n+2} + x_n = 0. Latihan: cari persamaan beda orde dua yang membangkitkan barisan 1, 2, 5, 12, 29 (bilangan Pell), lalu cek suku ke-5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas identifikasi sistem stokastik AR(2) berbasis estimasi kemungkinan maksimum (ranah statistika deret waktu).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi kalibrasi parameter untuk kajian kasus Bab 16 dan 18.</p>
<h4>Kesalahan umum</h4>
<p>Menerima p dan q dari 4 suku pertama tanpa mengecek apakah suku ke-5 konsisten dengan model homogen orde dua.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Persamaan beda tak homogen dan solusi khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyelesaikan persamaan beda linear orde satu dan dua ketika hadir suku paksa eksternal g(n), mencakup metode koefisien tak tentu, kasus resonansi ganda, serta variasi parameter.</p>
<details>
<summary><h3>A. Prinsip dekomposisi solusi homogen dan khusus</h3></summary>
<p><strong>Brief:</strong> Memastikan struktur solusi umum x_n = x_n^(h) + x_n^(p) diterapkan tanpa celah.</p>
<h4>Tujuan</h4>
<p>Memverifikasi bahwa setiap dua solusi khusus berbeda hanya oleh sebuah solusi homogen, sehingga penambahan satu solusi khusus sudah cukup.</p>
<h4>Poin bahasan</h4>
<p>Pembuktian L(x^(1) - x^(2)) = g(n) - g(n) = 0; arti fisis x_n^(h) sebagai respons transien (bila stabil) dan x_n^(p) sebagai respons tunak/terpaksa (steady-state forcing response).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator beda linear orde dua L[x_n] = x_{n+2} + p x_{n+1} + q x_n; suku paksa g(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutan kerja baku: (1) selesaikan L[x_n^(h)] = 0 terlebih dahulu untuk mengetahui akar λ_1, λ_2; (2) cari satu solusi khusus x_n^(p) dari L[x_n^(p)] = g(n); (3) gabungkan x_n = x_n^(h) + x_n^(p); (4) baru gunakan (x_0, x_1) untuk mencari c_1, c_2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x_{n+2} - 3x_{n+1} + 2x_n = 4, solusi homogennya c_1 + c_2 2^n dan salah satu solusi khususnya -4n (uji: -4(n+2)+12(n+1)-8n = 4). Maka x_n = c_1 + c_2 2^n - 4n. Latihan: cari c_1 dan c_2 untuk x_0 = 3, x_1 = 1 dan verifikasi x_2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada persamaan linear; suku paksa pada sistem nonlinear tidak memenuhi prinsip dekomposisi ini.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan teori homogen (Bab 4–5) dengan metode konstruksi x_n^(p) di subbab 6B–6E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan syarat awal untuk menentukan c_1 dan c_2 pada x_n^(h) sebelum menambahkan x_n^(p).</p>
</details>
<details>
<summary><h3>B. Metode koefisien tak tentu untuk suku konstan dan polinomial</h3></summary>
<p><strong>Brief:</strong> Menentukan solusi khusus bila g(n) berupa konstanta atau polinomial berderajat d.</p>
<h4>Tujuan</h4>
<p>Mengenali kapan ansatz polinomial harus dikalikan n atau n^2 akibat kehadiran akar karakteristik λ = 1.</p>
<h4>Poin bahasan</h4>
<p>Aturan resonansi akar λ = 1: jika 1 bukan akar karakteristik pakai polinomial derajat d; jika 1 akar tunggal pakai n × P_d(n); jika 1 akar ganda pakai n^2 × P_d(n).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial uji P_d(n) = A_d n^d + ... + A_0; multiplisitas s in {0, 1, 2} dari akar λ = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) cek apakah λ = 1 memenuhi 1 + p + q = 0 (dan 2 + p = 0 untuk multiplisitas 2); (2) bentuk ansatz n^s P_d(n); (3) substitusi ke L[x_n] = g(n) lalu samakan koefisien tiap pangkat n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 2x_{n+1} + x_n = 6 memiliki λ = 1 sebagai akar ganda (s = 2), jadi uji x_n^(p) = A n^2. Substitusi memberi A[(n+2)^2 - 2(n+1)^2 + n^2] = 2A = 6 → A = 3, maka x_n^(p) = 3n^2. Latihan: cari solusi khusus untuk x_{n+2} - 4x_{n+1} + 3x_n = 4n - 2 (periksa multiplisitas λ = 1).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas kasus g(n) yang bukan bentuk kombinasi polinomial-eksponensial-trigonometrik (ditangani di subbab 6E).</p>
<h4>Keterkaitan</h4>
<p>Menjadi alat utama untuk mencari keseimbangan pendapatan Samuelson pada Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba ansatz konstanta A saat 1 + p + q = 0 sehingga semua suku A saling meniadakan.</p>
</details>
<details>
<summary><h3>C. Metode koefisien tak tentu untuk suku eksponensial</h3></summary>
<p><strong>Brief:</strong> Menentukan solusi khusus untuk g(n) = K r^n beserta kasus resonansi tunggal dan ganda.</p>
<h4>Tujuan</h4>
<p>Mengenali irisan basis eksponensial r dengan akar karakteristik λ_1, λ_2 serta menyelesaikan koefisien secara aljabar bersih.</p>
<h4>Poin bahasan</h4>
<p>Ansatz x_n^(p) = A r^n bila r ≠ λ_1, λ_2; A n r^n bila r akar tunggal; A n^2 r^n bila r akar ganda. Penafsiran fisika/ekonomi resonansi ketika laju paksa menyamai laju alami sistem.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Basis eksponensial r ≠ 0; multiplisitas s in {0, 1, 2} dari r dalam polinomial karakteristik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah cepat untuk s = 0: substitusi A r^n memberi A = K / (r^2 + p r + q). Untuk s = 1 atau 2, substitusi langsung n^s r^n dan kumpulkan koefisien pangkat tertinggi yang tidak saling menghapus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 5x_{n+1} + 6x_n = 5·4^n (r = 4, bukan akar). Langsung: A = 5 / (16 - 20 + 6) = 5/2, jadi x_n^(p) = (5/2) 4^n. Jika g(n) = 5·2^n (r = 2 akar tunggal), uji A n 2^n → 2A(-1) 2^n = 5·2^n → A = -5/2. Latihan: cari solusi khusus x_{n+2} - 4x_{n+1} + 4x_n = 8·2^n.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada basis eksponensial r yang konstan; laju berubah-ubah diserahkan ke variasi parameter (6E).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi subbab 6B dalam keluarga metode operator annihilator.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membagi dengan (r^2 + pr + q) dan keliru mengalikannya dengan r^2.</p>
</details>
<details>
<summary><h3>D. Suku paksa periodik (sinus dan kosinus diskret)</h3></summary>
<p><strong>Brief:</strong> Menangani sinyal gangguan musiman seperti A cos(ωn) + B sin(ωn).</p>
<h4>Tujuan</h4>
<p>Menyusun ansatz kombinasi sinus-kosinus lengkap dan memeriksa resonansi kompleks terhadap akar e^{±iω}.</p>
<h4>Poin bahasan</h4>
<p>Identitas penjumlahan sudut cos(ω(n+k)) = cos(ωn)cos(kω) - sin(ωn)sin(kω); kewajiban menyertakan kedua suku A cos(ωn) + B sin(ωn) meskipun g(n) hanya memuat salah satunya; catatan resonansi bila e^{±iω} akar karakteristik.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Frekuensi diskret ω in (0, π); pasangan ansatz A cos(ωn) + B sin(ωn).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) periksa apakah r = 1 dan θ = ω adalah akar karakteristik; (2) tulis ansatz A cos(ωn) + B sin(ωn) (kalikan n jika resonan); (3) uraikan menggunakan identitas sudut; (4) samakan koefisien cos(ωn) dan sin(ωn) menjadi sistem 2×2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} + 0,25 x_n = 5 cos(πn/2). Karena cos(π(n+2)/2) = -cos(πn/2), substitusikan x_n^(p) = A cos(πn/2): (-A + 0,25A)cos(πn/2) = 5cos(πn/2) → A = -20/3. Latihan: selesaikan solusi khusus x_{n+1} - 0,5 x_n = 2 cos(πn/2) dengan ansatz lengkap A cos(πn/2) + B sin(πn/2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas dekomposisi deret Fourier untuk fungsi periodik sembarang.</p>
<h4>Keterkaitan</h4>
<p>Mendukung analisis respon musiman dan siklus fluktuasi eksternal pada Bab 10 dan 16.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menebak ansatz A cos(ωn) tanpa B sin(ωn) untuk persamaan yang memiliki suku geseran ganjil x_{n+1}.</p>
</details>
<details>
<summary><h3>E. Metode variasi parameter diskret untuk g(n) umum</h3></summary>
<p><strong>Brief:</strong> Menyelesaikan persamaan tak homogen dengan suku paksa sebarang seperti 1/n atau √n.</p>
<h4>Tujuan</h4>
<p>Menerapkan rumus variasi parameter menggunakan himpunan solusi fundamental {u_n, v_n} dan Casoratian W(n+1).</p>
<h4>Poin bahasan</h4>
<p>Turunan sistem: Δc_{1,n} u_{n+1} + Δc_{2,n} v_{n+1} = 0 dan Δc_{1,n} u_{n+2} + Δc_{2,n} v_{n+2} = g(n); rumus eksplisit Δc_{1,n} = -v_{n+1} g(n)/W(n+1) dan Δc_{2,n} = u_{n+1} g(n)/W(n+1).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi pengali berubah c_{1,n}, c_{2,n}; Casoratian W(n+1) = u_{n+1} v_{n+2} - v_{n+1} u_{n+2}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) pastikan {u_n, v_n} bebas linear; (2) hitung W(n+1); (3) hitung Δc_{1,n} dan Δc_{2,n}; (4) jumlahkan secara teleskopik untuk memperoleh c_{1,n} dan c_{2,n}; (5) susun x_n^(p) = c_{1,n} u_n + c_{2,n} v_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 3x_{n+1} + 2x_n = 1/(n+1) dengan u_n = 1, v_n = 2^n → W(n+1) = 2^{n+1}. Didapat Δc_{1,n} = -1/(n+1) dan Δc_{2,n} = 1/((n+1)2^{n+1}), yang segera dapat dinyatakan sebagai jumlah parsial hingga dari k=0 sampai n-1. Latihan: turunkan Δc_{1,n} dan Δc_{2,n} untuk g(n) = 2^n / (n+2).</p>
<h4>Batas Cakupan</h4>
<p>Hanya disajikan dalam bentuk jumlah hingga; penaksiran bentuk asimtotik jumlah parsial non-elementer berada di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menutup celah keterbatasan metode koefisien tak tentu pada subbab 6B–6D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan W(n) alih-alih W(n+1) pada penyebut rumus variasi parameter diskret.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Titik keseimbangan dan kestabilan barisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengalihkan fokus dari pencarian rumus eksplisit ke analisis kualitatif sistem otonom x_{n+1} = f(x_n): menentukan titik tetap, menguji kestabilan lokal lewat turunan f'(x*), serta menganalisis batas kestabilan dan ketahanan basin tarik.</p>
<details>
<summary><h3>A. Mencari titik tetap (equilibrium) sistem otonom</h3></summary>
<p><strong>Brief:</strong> Menemukan nilai konstan x* yang tidak berubah di bawah pemetaan f.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan persamaan aljabar x* = f(x*) dan memastikan setiap akar berada di dalam domain fisis/biologis yang sah.</p>
<h4>Poin bahasan</h4>
<p>Definisi titik tetap x* memenuhi f(x*) = x*; penafsiran geometrik sebagai perpotongan kurva y = f(x) dengan garis identitas y = x; pemisahan titik tetap trivial (x* = 0) dan non-trivial (x* &gt; 0).</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta otonom x_{n+1} = f(x_n); himpunan titik tetap E = {x* in D : f(x*) = x*}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) ganti baik x_{n+1} maupun x_n dengan x*; (2) selesaikan persamaan aljabar atau transendental f(x*) - x* = 0; (3) buang solusi di luar domain (misal populasi negatif).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk model logistik diskret x_{n+1} = 2,5 x_n (1 - x_n), persamaan x* = 2,5 x*(1 - x*) memberi x* = 0 atau x* = 1 - 1/2,5 = 0,6. Keduanya berada di [0, 1]. Latihan: cari seluruh titik tetap non-negatif dari model Ricker x_{n+1} = x_n exp(1,5 - 0,5 x_n).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peta skalar satu dimensi; titik keseimbangan sistem ODE dua dimensi dibahas di Buku 10–11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi titik pangkal uji kestabilan lokal pada subbab 7B–7D.</p>
<h4>Kesalahan umum</h4>
<p>Membagi kedua ruas dengan x* tanpa terlebih dahulu mencatat x* = 0 sebagai titik tetap yang sah.</p>
</details>
<details>
<summary><h3>B. Linearisasi lokal dan uji turunan pertama</h3></summary>
<p><strong>Brief:</strong> Menentukan stabilitas lokal titik tetap hiperbolik menggunakan nilai |f'(x*)|.</p>
<h4>Tujuan</h4>
<p>Mengeksekusi deret Taylor orde satu di sekitar x* untuk menyimpulkan apakah gangguan kecil ε_n meluruh, membesar, atau berosilasi.</p>
<h4>Poin bahasan</h4>
<p>Definisi gangguan ε_n = x_n - x* sehingga ε_{n+1} ≈ f'(x*) ε_n; klasifikasi stabil asimtotik lokal bila |f'(x*)| &lt; 1 dan tak stabil bila |f'(x*)| &gt; 1; tanda f'(x*) menentukan monoton (f' &gt; 0) vs osilasi berganti tanda (f' &lt; 0) di sekitar x*.</p>
<p><strong>Sumber:</strong> May (1976); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pengali kestabilan (multiplier) μ = f'(x*); kondisi hiperbolik |μ| ≠ 1; empat pola: 0 &lt; μ &lt; 1, -1 &lt; μ &lt; 0, μ &gt; 1, μ &lt; -1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) pastikan f terdiferensial di x*; (2) hitung f'(x); (3) evaluasi μ = f'(x*); (4) tarik kesimpulan kestabilan dan pola pendekatannya berdasarkan |μ| dan tanda μ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x_{n+1} = 2,5 x_n(1 - x_n), turunan f'(x) = 2,5(1 - 2x). Di x* = 0: f'(0) = 2,5 &gt; 1 (tak stabil monoton). Di x* = 0,6: f'(0,6) = 2,5(1 - 1,2) = -0,5, karena |-0,5| &lt; 1 maka stabil asimtotik dengan pendekatan osilasi teredam. Latihan: uji kestabilan lokal kedua titik tetap pada f(x) = 3,2 x(1 - x).</p>
<h4>Batas Cakupan</h4>
<p>Tidak dapat menentukan perilaku tepat pada kasus non-hiperbolik |f'(x*)| = 1 (dibahas pada subbab 7C).</p>
<h4>Keterkaitan</h4>
<p>Menggeneralisasi sifat pengali konstan Bab 2C ke sistem nonlinear.</p>
<h4>Kesalahan umum</h4>
<p>Menarik kesimpulan stabil lokal hanya karena f'(x*) &lt; 0 tanpa memeriksa apakah f'(x*) &gt; -1.</p>
</details>
<details>
<summary><h3>C. Kasus kritis non-hiperbolik (|f'(x*)| = 1)</h3></summary>
<p><strong>Brief:</strong> Mengenali mengapa linearisasi gagal pada titik bifurkasi f'(x*) = ±1.</p>
<h4>Tujuan</h4>
<p>Memeriksa suku orde lebih tinggi (turunan kedua dan komposisi f^2) untuk menentukan stabilitas titik tetap kritis.</p>
<h4>Poin bahasan</h4>
<p>Kasus f'(x*) = 1: jika f''(x*) ≠ 0 titik tetap bersifat semi-stabil (menarik dari satu sisi, menolak dari sisi lain); kasus f'(x*) = -1: periksa turunan peta komposisi g(x) = f(f(x)) di x* (awal bifurkasi period-doubling).</p>
<p><strong>Sumber:</strong> Elaydi (2005); May (1976).</p>
<h4>Definisi &amp; notasi</h4>
<p>Peta iterasi kedua f^(2)(x) = f(f(x)); aturan rantai (f^(2))'(x*) = [f'(x*)]^2 = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur evaluasi kritis: (1) bila f'(x*) = 1, hitung x_{n+1} - x_n di kiri dan kanan x* untuk uji semi-stabilitas; (2) bila f'(x*) = -1, evaluasi tanda perubahan di iterasi kedua f(f(x)) - x dekat x*.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x_{n+1} = x_n + x_n^2, x* = 0 memiliki f'(0) = 1. Untuk x &gt; 0 nilai naik menjauhi 0; untuk x &lt; 0 kecil nilai naik menuju 0, jadi x* = 0 semi-stabil. Pada logistik r = 3, f'(2/3) = -1, dan analisis f^(2) menunjukkan stabilitas lemah menuju 2/3. Latihan: selidiki stabilitas x* = 0 pada x_{n+1} = x_n - x_n^3.</p>
<h4>Batas Cakupan</h4>
<p>Teori bifurkasi normal-form lengkap melampaui cakupan pengantar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan transisi mulus menuju osilasi period-2 di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan titik tetap dengan |f'(x*)| = 1 otomatis netral/periodik seperti kasus linear murni tanpa mengecek suku nonlinear.</p>
</details>
<details>
<summary><h3>D. Stabilitas global dan daerah tarik (basin of attraction)</h3></summary>
<p><strong>Brief:</strong> Membedakan stabilitas lokal untuk gangguan kecil dari daerah tarik global seluruh domain.</p>
<h4>Tujuan</h4>
<p>Menentukan interval nilai awal x_0 yang benar-benar menuju x* serta mengenali batas pelarian ke tak hingga atau kepunahan.</p>
<h4>Poin bahasan</h4>
<p>Definisi basin of attraction B(x*) = {x_0 in D : lim f^n(x_0) = x*}; contoh peta logistik di mana x_0 &gt; 1 menyebabkan divergensi ke -tak hingga; teorema Banach pemetaan kontraksi pada interval invarian tertutup.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Daerah tarik B(x*); konstanta Lipschitz/kontraksi L = sup_{x in I} |f'(x)| &lt; 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji kontraksi: (1) cari interval tertutup I yang invarian f(I) subset I; (2) hitung sup |f'(x)| pada I; (3) jika nilainya L &lt; 1, terdapat tepat satu titik tetap di I dan semua x_0 in I konvergen kepadanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = 0,5(x + 2/x) (metode Newton untuk √2) pada interval I = [1, 2], f(I) subset [1, 2] dan |f'(x)| = |0,5 - 1/x^2| ≤ 0,5 &lt; 1, sehingga setiap x_0 in [1, 2] konvergen global ke √2 ≈ 1,4142. Latihan: tentukan basin tarik dari x* = 0 dan x* = 1 untuk x_{n+1} = x_n^2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas fungsi Lyapunov umum untuk sistem dimensi tinggi.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi uji lokal Bab 7B dengan jaminan jangkauan prediksi nyata.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan semua populasi awal akan menuju x* hanya karena |f'(x*)| &lt; 1 tanpa mengecek batas invarian.</p>
</details>
<details>
<summary><h3>E. Titik tetap dan kestabilan pada sistem linear orde dua</h3></summary>
<p><strong>Brief:</strong> Menghubungkan konsep keseimbangan diskret ke persamaan beda orde dua otonom.</p>
<h4>Tujuan</h4>
<p>Mencari titik tetap x* = x_{n+2} = x_{n+1} = x_n pada persamaan tak homogen berkoefisien konstan dan menguji kestabilannya dengan segitiga (p, q).</p>
<h4>Poin bahasan</h4>
<p>Persamaan x_{n+2} + p x_{n+1} + q x_n = b memiliki titik tetap tunggal x* = b / (1 + p + q) selama 1 + p + q ≠ 0; pergeseran variabel u_n = x_n - x* mengembalikan persamaan menjadi homogen murni sehingga berlaku syarat segitiga Bab 5D.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Keseimbangan x* = b/(1 + p + q); simpangan u_n = x_n - x*; kondisi stabil |p| &lt; 1 + q &lt; 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) hitung 1 + p + q; (2) jika tak nol, hitung x* = b/(1 + p + q); (3) periksa segitiga kestabilan pada (p, q); (4) tulis solusi umum x_n = x* + u_n^(h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 0,8 x_{n+1} + 0,2 x_n = 8 memberi x* = 8 / (1 - 0,8 + 0,2) = 8 / 0,4 = 20. Cek kestabilan: q = 0,2 &lt; 1, 1+p+q = 0,4 &gt; 0, 1-p+q = 2,0 &gt; 0, maka x* = 20 stabil asimtotik. Latihan: cari keseimbangan dan tentukan kestabilan untuk x_{n+2} - 1,1 x_{n+1} + 0,4 x_n = 6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas stabilitas matriks Jacobian sistem nonlinear 2×2 secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Mempersatukan materi Bab 5D, Bab 6B, dan Bab 7 untuk aplikasi ekonomi Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung x* sebagai b/(1 - p - q) akibat salah tanda saat memindahkan suku ke satu ruas.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Model populasi diskret: Malthus, logistik, Beverton–Holt, dan Ricker</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas empat model populasi diskret paling berpengaruh untuk spesies bergenerasi terpisah, membandingkan asumsi kompetisi sumber daya (scramble vs contest), serta menunjukkan perbedaan tajam perilaku dinamiknya.</p>
<details>
<summary><h3>A. Model pertumbuhan geometrik Malthus diskret</h3></summary>
<p><strong>Brief:</strong> Memodelkan populasi tanpa hambatan daya dukung pada lingkungan tak terbatas.</p>
<h4>Tujuan</h4>
<p>Menghitung laju pertumbuhan per kapita λ dan waktu penggandaan populasi dalam satuan generasi.</p>
<h4>Poin bahasan</h4>
<p>Persamaan N_{n+1} = λ N_n = (1 + r) N_n dengan λ = lahir + bertahan; solusi tertutup N_n = λ^n N_0; waktu penggandaan T_2 = ln 2 / ln λ untuk λ &gt; 1; keterbatasan eksponensial tak terbatas.</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Ukuran populasi N_n ≥ 0; faktor pertumbuhan diskret λ = 1 + r &gt; 0; waktu ganda T_2 (generasi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tahapan: (1) estimasi λ = N_{n+1}/N_n dari dua pengamatan; (2) proyeksi N_n = λ^n N_0; (3) hitung T_2 = ln 2 / ln λ; (4) evaluasi batas realistis sumber daya sebelum mengklaim prediksi jangka panjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: koloni serangga berawal dari N_0 = 120 dengan faktor reproduksi λ = 1,25 per generasi. Maka N_4 = 120(1,25)^4 = 292,97 ≈ 293 ekor, dan T_2 = ln 2 / ln 1,25 ≈ 3,11 generasi. Latihan: jika populasi turun 15% per tahun dari 800 ekor, tentukan waktu paruhnya.</p>
<h4>Batas Cakupan</h4>
<p>Bukan model kontinu dN/dt = rN (dibahas di Buku 09); tidak memasukkan efek kepadatan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi titik acuan nol-kepadatan bagi tiga model terbatas kepadatan pada subbab 8B–8D.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan λ = 0,25 dengan pertumbuhan 25% padahal seharusnya λ = 1,25.</p>
</details>
<details>
<summary><h3>B. Model logistik diskret May dan batasan domain</h3></summary>
<p><strong>Brief:</strong> Menganalisis bentuk kuadratik diskret paling terkenal serta anomali populasi negatif bila laju terlalu besar.</p>
<h4>Tujuan</h4>
<p>Menormalisasi populasi terhadap daya dukung dan memeriksa syarat invarian domain [0, 1] pada N_{n+1} = r N_n (1 - N_n/K).</p>
<h4>Poin bahasan</h4>
<p>Bentuk standar x_{n+1} = r x_n (1 - x_n) dengan x_n = N_n / K; nilai maksimum fungsi f(1/2) = r/4; syarat agar [0, 1] tetap invarian adalah 0 ≤ r ≤ 4; titik tetap positif x* = 1 - 1/r stabil untuk 1 &lt; r &lt; 3.</p>
<p><strong>Sumber:</strong> May (1976); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Populasi ternormalisasi x_n in [0, 1]; parameter pertumbuhan r in [0, 4]; daya dukung K &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur evaluasi: (1) normalisasi x_0 = N_0/K; (2) periksa 0 ≤ r ≤ 4 agar x_n tidak keluar ke negatif; (3) evaluasi titik tetap x* = 1 - 1/r dan f'(x*) = 2 - r; (4) tafsirkan kestabilan (1 &lt; r &lt; 2 monoton, 2 &lt; r &lt; 3 osilasi teredam, r &gt; 3 tak stabil).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk r = 2,8 dan x_0 = 0,2 diperoleh x_1 = 0,448, x_2 = 0,6924, x_3 = 0,5963 menuju x* = 1 - 1/2,8 ≈ 0,6429 secara osilasi teredam karena f'(x*) = 2 - 2,8 = -0,8. Latihan: hitung x_1 dan x_2 untuk r = 4,2 dan x_0 = 0,5 lalu jelaskan arti fisis nilai x_2 yang muncul.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model logistik kontinu Verhulst (Buku 10); fokus osilasi dan chaos r &gt; 3 dibahas lanjut di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan contoh bifurkasi period-doubling pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan r &gt; 4 pada simulasi populasi tanpa pembatasan max(0, ·) sehingga populasi menjadi negatif lalu meledak ke -∞.</p>
</details>
<details>
<summary><h3>C. Model Beverton–Holt (kompetisi kontes / saturasi monoton)</h3></summary>
<p><strong>Brief:</strong> Memodelkan populasi perikanan dengan perekrutan terbatas asimtotik tanpa pernah melewati nol.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan model Beverton–Holt secara eksak melalui substitusi resiprokal dan membuktikan tidak adanya osilasi.</p>
<h4>Poin bahasan</h4>
<p>Persamaan N_{n+1} = R_0 N_n / (1 + (R_0 - 1) N_n / K) dengan R_0 &gt; 1; fungsi meningkat monoton sehingga f'(N) &gt; 0 untuk semua N ≥ 0; daya dukung K stabil global tanpa osilasi maupun chaos; analogi diskret paling setia dari logistik kontinu.</p>
<p><strong>Sumber:</strong> Beverton &amp; Holt (1957); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Laju reproduksi dasar R_0 &gt; 0; daya dukung K &gt; 0; koefisien kepadatan α = (R_0 - 1)/K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penyelesaian eksak: (1) substitusi u_n = 1/N_n; (2) bentuk linear u_{n+1} = (1/R_0) u_n + α/R_0; (3) selesaikan u_n dengan rumus Bab 3B; (4) balikkan N_n = 1/u_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: stok ikan dengan R_0 = 3 dan K = 1.000 memenuhi N_{n+1} = 3N_n / (1 + 0,002 N_n). Dari N_0 = 200 didapat N_1 = 600/1,4 ≈ 428,6, N_2 ≈ 692,3, N_3 ≈ 871,0 (selalu naik mulus menuju 1.000). Latihan: turunkan rumus eksplisit N_n untuk contoh tersebut dan verifikasi N_2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model biomassa kontinu perikanan berbasis umur (yield-per-recruit penuh).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan transformasi resiprokal dari Bab 3E pada ekologi nyata.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Beverton–Holt dapat menghasilkan osilasi period-2 ketika R_0 diperbesar sangat tinggi.</p>
</details>
<details>
<summary><h3>D. Model Ricker (kompetisi perebutan / overkompensasi)</h3></summary>
<p><strong>Brief:</strong> Memodelkan populasi dengan mortalitas kanibalisme atau kepadatan berlebih sehingga menghasilkan kurva berpunuk.</p>
<h4>Tujuan</h4>
<p>Mencari titik tetap dan batas kestabilan parameter r pada N_{n+1} = N_n exp(r(1 - N_n/K)).</p>
<h4>Poin bahasan</h4>
<p>Bentuk baku N_{n+1} = N_n exp(r(1 - N_n/K)) dengan r &gt; 0; jaminan N_n &gt; 0 untuk semua N_0 &gt; 0; puncak fungsi pada N = K/r; turunan di titik tetap K bernilai f'(K) = 1 - r sehingga K stabil asimtotik untuk 0 &lt; r &lt; 2 dan berosilasi/chaotic untuk r &gt; 2.</p>
<p><strong>Sumber:</strong> Ricker (1954); May (1976).</p>
<h4>Definisi &amp; notasi</h4>
<p>Laju pertumbuhan intrinsik r &gt; 0; daya dukung K &gt; 0; titik tetap positif N* = K; ambang osilasi r = 1 dan ambang ketidakstabilan r = 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah analisis: (1) pastikan N_0 &gt; 0; (2) periksa f'(K) = 1 - r; (3) klasifikasikan rezim: 0 &lt; r &lt; 1 (monoton menuju K), 1 &lt; r &lt; 2 (osilasi teredam menuju K), r &gt; 2 (siklus/chaos).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk r = 1,8 dan K = 500, f'(500) = 1 - 1,8 = -0,8 (stabil osilasi). Dari N_0 = 800 didapat N_1 = 800 exp(1,8(1 - 1,6)) = 800 e^{-1,08} ≈ 271,7. Latihan: hitung N_1 dan N_2 untuk r = 2,5, K = 500, N_0 = 800 lalu bandingkan dengan kasus r = 1,8.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulas metode statistik pemasangan kurva stock-recruitment pada data empiris tangkapan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi spektrum model kompetisi dari Beverton–Holt (8C) dan logistik diskret (8B).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan syarat kestabilan logistik (r &lt; 3) pada model Ricker padahal ambang kritis Ricker adalah r = 2.</p>
</details>
<details>
<summary><h3>E. Perbandingan struktural tiga model kepadatan terbatas</h3></summary>
<p><strong>Brief:</strong> Membantu pemilih model memutuskan antara logistik diskret, Beverton–Holt, dan Ricker berdasarkan data dan biologi.</p>
<h4>Tujuan</h4>
<p>Menyusun matriks perbandingan berdasarkan jaminan non-negativitas, bentuk kurva, ambang stabilitas, dan ketersediaan solusi tertutup.</p>
<h4>Poin bahasan</h4>
<p>Kriteria banding: (1) domain aman (logistik terbatas r ≤ 4; BH &amp; Ricker aman semua r &gt; 0); (2) bentuk kurva (BH monoton jenuh, Ricker &amp; logistik unimodal berpunuk); (3) ambang bifurkasi pertama (BH tak ada, Ricker r = 2, logistik r = 3); (4) solusi tertutup (BH punya eksak, lainnya numerik).</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); May (1976).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tabel perbandingan sifat f'(K), batas domain, tipe kompetisi (kontes vs perebutan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur pemilihan model: (1) amati plot N_{n+1} vs N_n; (2) bila plot rata mendekati asimtot pilih BH; (3) bila plot turun tajam di kepadatan tinggi pilih Ricker; (4) gunakan logistik diskret hanya untuk ilustrasi teoretis atau rentang kepadatan terjaga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: spesies salmon yang menggali sarang ulang saat kepadatan tinggi lebih tepat dimodelkan dengan Ricker (overkompensasi) dibandingkan Beverton–Holt. Latihan: tentukan model paling cocok jika data pengamatan menunjukkan N_t tinggi selalu disusul N_{t+1} yang tetap konstan mendekati 1.000 tanpa anjlok.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membandingkan model satu spesies deterministik; interaksi dua spesies predator–mangsa dibahas di Buku 10.</p>
<h4>Keterkaitan</h4>
<p>Mensintesis subbab 8B–8D untuk keperluan proyeksi dan kajian kasus panen Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Memilih model logistik diskret semata-mata karena bentuknya sederhana padahal data menunjukkan populasi selalu positif meski terjadi kejutan kepadatan.</p>
</details>
<details>
<summary><h3>F. Pengantar efek panen proporsional pada model populasi diskret</h3></summary>
<p><strong>Brief:</strong> Memasukkan tingkat pemanenan konstan h per generasi ke dalam persamaan beda populasi.</p>
<h4>Tujuan</h4>
<p>Menghitung pergeseran titik tetap dan penurunan daya dukung akibat pemanenan proporsional N_{n+1} = (1 - h) f(N_n).</p>
<h4>Poin bahasan</h4>
<p>Model panen proporsional sesudah reproduksi N_{n+1} = (1 - h) f(N_n) atau sebelum reproduksi f((1 - h) N_n); identifikasi ambang panen berlebih h_maks di mana titik tetap positif menyentuh nol.</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); Beverton &amp; Holt (1957).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fraksi panen h in [0, 1); titik tetap pascapanen N*_h; hasil panen lestari Y(h) = h f(N*_h).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) terapkan faktor (1 - h) sesuai urutan siklus (sebelum/sesudah bereproduksi); (2) pecahkan N*_h = (1 - h) f(N*_h); (3) cari batas h sehingga N*_h &gt; 0; (4) hitung hasil panen lestari Y = h f(N*_h).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Beverton–Holt N_{n+1} = (1 - h) · 3N_n / (1 + 0,002 N_n). Syarat N*_h &gt; 0 adalah 3(1 - h) &gt; 1 → h &lt; 2/3 ≈ 66,7%. Pada h = 0,4, diperoleh 1 + 0,002 N*_h = 1,8 → N*_h = 400 ekor dan hasil panen lestari Y = 0,4(400/0,6) ≈ 266,7 ekor. Latihan: hitung N*_h dan Y untuk h = 0,5.</p>
<h4>Batas Cakupan</h4>
<p>Optimasi jadwal panen bergilir multi-periode dan manajemen kuota diselesaikan penuh sebagai kajian kasus pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan awal antara ekologi diskret (Bab 8) dan kajian kasus akhir (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan batas panen maksimum (h_maks = 66,7%) dengan tingkat panen yang memaksimalkan hasil tangkapan (MSY).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Konstruksi tabel suku, galat pembulatan, dan verifikasi iterasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca keterampilan komputasi tangan dan lembar kerja yang rapi: membuat tabel iterasi multi-kolom, mengontrol pembulatan antara, dan mendeteksi amplifikasi galat pada sistem peka.</p>
<details>
<summary><h3>A. Merancang tabel iterasi multi-kolom yang dapat diaudit</h3></summary>
<p><strong>Brief:</strong> Menyusun format tabel iterasi yang memisahkan indeks, keadaan, perubahan, dan pemeriksaan residu.</p>
<h4>Tujuan</h4>
<p>Membangun tabel perhitungan lengkap untuk persamaan beda orde satu maupun orde dua dengan kolom cek silang.</p>
<h4>Poin bahasan</h4>
<p>Kolom baku: n, x_n, Δx_n, g(n), x_{n+1}, serta kolom pembanding rumus tertutup dan selisih absolut |x_n^(iter) - x_n^(tutup)|; penataan agar setiap baris mandiri dapat diaudit tanpa menebak.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat audit e_n = |x_n^(iter) - x_n^(tutup)|; kolom keadaan terdahulu x_{n-1} untuk orde dua.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah tata letak: (1) cantumkan header satuan dan parameter tetap di atas tabel; (2) isi baris n = 0 (dan n = 1 untuk orde dua); (3) hitung berurutan tiap kolom; (4) simpan minimal 2 digit ekstra di belakang koma selama iterasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x_{n+1} = 0,8 x_n + 4 (x_0 = 5, x* = 20), tabel menampilkan n=0: (5,000; Δ=3,000; 8,000; e=0), n=1: (8,000; Δ=2,400; 10,400; e=0), n=2: (10,400; Δ=1,920; 12,320; e=0). Latihan: lengkapi tabel hingga n = 5 dan pastikan e_5 = 0.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bahasa pemrograman spesifik atau library spreadsheet tertentu.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prosedur standar perhitungan numerik bagi Bab 12, 13, 14, dan 18.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan angka antara di setiap baris hingga 1 desimal padahal hasil akhir diminta 2 desimal akurat.</p>
</details>
<details>
<summary><h3>B. Propagasi galat pembulatan pada persamaan linear</h3></summary>
<p><strong>Brief:</strong> Menganalisis bagaimana galat kecil ε_0 di awal atau ε_n di tiap langkah terakumulasi sepanjang iterasi.</p>
<h4>Tujuan</h4>
<p>Menghitung batas atas galat mutlak sesudah n langkah untuk sistem stabil (|a| &lt; 1) vs sistem tak stabil (|a| &gt; 1).</p>
<h4>Poin bahasan</h4>
<p>Persamaan propagasi galat: e_{n+1} = a e_n + δ_n; untuk |δ_n| ≤ δ dan |a| ≠ 1 didapat batas |e_n| ≤ |a|^n |e_0| + δ (1 - |a|^n)/(1 - |a|); ketahanan sistem kontraktif vs ledakan numerik sistem divergen.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat pembulatan langkah δ; galat akumulatif e_n = x̂_n - x_n; faktor amplifikasi |a|^n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis sensitivitas: (1) hitung faktor |a|^n untuk horizon n yang dipakai; (2) bila |a| &lt; 1 galat pembulatan terbatasi oleh δ/(1-|a|); (3) bila |a| &gt; 1 tingkatkan jumlah angka signifikan sesuai n log_10 |a|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x_{n+1} = 10 x_n - 9 dengan x_0 = 1 (solusi eksak konstan 1), pembulatan awal x̂_0 = 1,001 (e_0 = 10^{-3}) meledak menjadi e_4 = 10^4 · 10^{-3} = 10 (x̂_4 = 11, galat 1.000%). Latihan: hitung batas atas |e_{10}| bila x_{n+1} = 0,5 x_n + 2, e_0 = 0, dan tiap langkah dibulatkan ke 2 desimal (δ = 0,005).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas standar titik-mengambang IEEE 754 secara mendalam (ranah Ilmu Komputer).</p>
<h4>Keterkaitan</h4>
<p>Memperjelas pentingnya stabilitas dalam komputasi praktis Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap selisih pembulatan 0,001 di langkah awal selalu tetap kecil hingga n = 20 pada semua persamaan beda.</p>
</details>
<details>
<summary><h3>C. Ketidakstabilan iterasi mundur pada persamaan orde dua</h3></summary>
<p><strong>Brief:</strong> Menunjukkan bahaya klasik menghitung solusi minor dengan membalik arah iterasi pada persamaan beda.</p>
<h4>Tujuan</h4>
<p>Menjelaskan kasus barisan (1/3)^n yang terkontaminasi oleh akar dominan 3^n saat dijalankan maju maupun sebaliknya saat dijalankan mundur.</p>
<h4>Poin bahasan</h4>
<p>Fenomena solusi dominan vs resesif/minor; persamaan x_{n+2} - (10/3)x_{n+1} + x_n = 0 memiliki akar λ_1 = 3 dan λ_2 = 1/3; galat kecil pada koefisien c_1 membuat suku 3^n mengalahkan (1/3)^n dalam beberapa langkah.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio akar |λ_dom / λ_min|; ambang kontaminasi n* saat c_1 λ_dom^{n*} ≈ c_2 λ_min^{n*}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah mitigasi: (1) periksa rasio magnitudo kedua akar karakteristik; (2) jika solusi yang dicari adalah akar terkecil, hindari iterasi maju mentah; (3) gunakan iterasi mundur (algoritma Miller) atau hitung dari rumus tertutup langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika x_0 = 1 dan x_1 = 0,3333 (galat pembulatan -1/30.000 terhadap 1/3), maka pada n = 10 suku parasit (-10^{-5})·3^{10} ≈ -0,59 jauh melampaui nilai eksak 3^{-10} ≈ 1,7×10^{-5}. Latihan: hitung n terkecil saat galat awal e_0 = 10^{-6} pada akar 3 menjadi sama besar dengan solusi sejati (1/3)^n.</p>
<h4>Batas Cakupan</h4>
<p>Algoritma komputasi fungsi Bessel lanjutan berada di luar cakupan buku terapan dasar ini.</p>
<h4>Keterkaitan</h4>
<p>Aplikasi langsung dari konsep dominansi akar pada Bab 5A.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan iterasi maju puluhan langkah pada x_{n+2} - (10/3)x_{n+1} + x_n = 0 lalu mempercayai hasilnya meski mulai melonjak.</p>
</details>
<details>
<summary><h3>D. Deteksi kesalahan indeks dan satuan lewat tabel selisih</h3></summary>
<p><strong>Brief:</strong> Menggunakan uji konsistensi internal tabel untuk menangkap kekeliruan input rumus.</p>
<h4>Tujuan</h4>
<p>Menerapkan cek rasio (untuk eksponensial), cek selisih (untuk linear), dan cek titik tetap sebagai pengaman mutu tabel.</p>
<h4>Poin bahasan</h4>
<p>Uji diagnostik: jika homogen eksponensial, rasio x_{n+1}/x_n harus konstan; jika Δx_n tiba-tiba melonjak tak wajar pada sistem halus, periksa salah ketik tanda/pangkat; pemeriksaan satuan konsisten pada seluruh kolom.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio langkah r_n = x_{n+1}/x_n; beda Δx_n; toleransi audit numerik ε_tol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tiga tes cepat: (1) cek monotonisitas atau pola ganti tanda terhadap prediksi teoritis; (2) cek nilai awal n = 0; (3) uji apakah rasio/selisih mengikuti pola yang diharapkan dari parameter a, p, q.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tabel x_{n+1} = 0,7 x_n + 6 (x_0 = 0), urutan Δx_n wajib turun geometrik dengan rasio 0,7: 6,00; 4,20; 2,94; 2,058. Bila baris ke-3 tercatat Δx = 3,94 maka langsung terdeteksi salah hitung +1,00. Latihan: audit tabel (0; 6; 10,2; 14,14; 17,0) dan temukan baris pertama yang keliru.</p>
<h4>Batas Cakupan</h4>
<p>Hanya mendiagnosis kesalahan aritmetika/transkripsi, bukan uji statistik goodness-of-fit terhadap data eksperimen.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi keterampilan audit lokal dari Bab 3F.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa ulang hanya baris terakhir tanpa mengecek perubahan kolom Δx_n dari awal.</p>
</details>
<details>
<summary><h3>E. Membandingkan efisiensi iterasi tabel vs rumus tertutup</h3></summary>
<p><strong>Brief:</strong> Menentukan secara rasional kapan memakai iterasi langkah demi langkah dan kapan memakai rumus tertutup.</p>
<h4>Tujuan</h4>
<p>Menilai kebutuhan komputasi berdasarkan nilai horizon n, sifat linear/nonlinear, serta apakah seluruh lintasan historis dibutuhkan.</p>
<h4>Poin bahasan</h4>
<p>Iterasi tabel ideal untuk model nonlinear tanpa solusi tertutup (Ricker, logistik) atau bila seluruh nilai antara n=0..12 dibutuhkan (jadwal cicilan); rumus tertutup unggul mutlak untuk n besar (n = 100 atau n = 1.000) dan analisis sensitivitas parameter.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Horizon waktu n; kompleksitas O(n) iterasi langsung vs O(1) evaluasi rumus tertutup (dengan eksponensiasi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan praktis: (1) bila butuh tabel lengkap dan n ≤ 12, iterasi langsung sering lebih ringkas; (2) bila butuh x_n untuk n ≥ 20 atau variasi parameter simbolik, gunakan rumus tertutup; (3) bila sistem nonlinear tanpa transformasi reduksi, iterasi adalah keharusan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menghitung saldo tabungan bulan ke-240 jauh lebih cepat dengan P_{240} = P_0(1+r)^{240} + d[(1+r)^{240}-1]/r daripada mengisi 240 baris tabel manual. Sebaliknya, melacak stok ikan Ricker selama 8 musim cukup pakai tabel 8 baris. Latihan: pilih metode paling tepat untuk 3 skenario: (i) x_{100} model orde dua linear; (ii) lintasan 10 tahun logistik r=3,6; (iii) jadwal angsuran 6 bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas optimasi eksponensiasi biner O(log n) yang menjadi ranah algoritma ilmu komputer.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup blok fondasi dan komputasi (Bab 1–9) sebelum beralih ke dinamika osilasi (Bab 10) dan laboratorium soal (Bab 12–13).</p>
<h4>Kesalahan umum</h4>
<p>Memaksa mencari rumus tertutup elementer untuk model Ricker atau logistik umum r = 3,5 yang memang tidak memilikinya.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Osilasi, diagram sarang laba-laba (cobweb), dan siklus periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan dinamika iterasi satu dimensi dengan diagram sarang laba-laba (cobweb), menjelaskan mekanisme siklus period-2 hingga period-3 (teorema Li–Yorke), dan mengenalkan bifurkasi penggandaan periode pada model populasi serta pasar.</p>
<details>
<summary><h3>A. Konstruksi diagram sarang laba-laba (cobweb plot)</h3></summary>
<p><strong>Brief:</strong> Melukis lintasan iterasi x_0, x_1, x_2, ... secara geometrik langsung di atas grafik y = f(x) dan y = x.</p>
<h4>Tujuan</h4>
<p>Membedakan secara visual pola tangga monoton, spiral ke dalam (osilasi teredam), dan spiral keluar (osilasi tak stabil).</p>
<h4>Poin bahasan</h4>
<p>Prosedur empat langkah cobweb: vertikal dari (x_0, 0) ke (x_0, f(x_0)), horizontal ke garis diagonal (x_1, x_1), vertikal ke (x_1, f(x_1)), ulangi; kaitan kemiringan f'(x*) negatif dengan bentuk spiral berputar.</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); May (1976).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kurva transisi y = f(x); garis identitas y = x; titik potong (x*, x*).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah menggambar: (1) plot y = x dan y = f(x) pada sumbu berskala sama; (2) tandai x_0 di sumbu mendatar; (3) tarik segmen vertikal ke kurva f lalu horizontal ke garis y = x secara bergantian; (4) beri nomor indeks 0, 1, 2, 3 pada sudut-sudutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = 1 - 0,5x dengan x_0 = 0,2: (0,2; 0,9) → (0,9; 0,9) → (0,9; 0,55) → (0,55; 0,55) → (0,55; 0,725) membentuk spiral masuk menuju x* = 2/3 ≈ 0,6667. Latihan: sketsakan 4 langkah pertama cobweb untuk f(x) = 2 - 1,2x dari x_0 = 1 dan tafsirkan kestabilannya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas diagram bidang fase ODE dua dimensi (cakupan Buku 11).</p>
<h4>Keterkaitan</h4>
<p>Memperjelas secara visual hasil aljabar kestabilan lokal Bab 7B.</p>
<h4>Kesalahan umum</h4>
<p>Menarik garis horizontal terlebih dahulu ke y = x sebelum mengenai kurva y = f(x) sehingga lintasan berjalan mundur.</p>
</details>
<details>
<summary><h3>B. Model pasar sarang laba-laba (Cobweb Theorem Ezekiel)</h3></summary>
<p><strong>Brief:</strong> Menerapkan persamaan beda harga komoditas dengan jeda produksi satu musim tanam.</p>
<h4>Tujuan</h4>
<p>Menganalisis kondisi rasio kemiringan kurva penawaran terhadap kurva permintaan yang menentukan konvergensi harga pasar.</p>
<h4>Poin bahasan</h4>
<p>Persamaan permintaan Q_t^d = a - b P_t (b &gt; 0) dan penawaran tertunda Q_t^s = c + d P_{t-1} (d &gt; 0); keseimbangan pasar menghasilkan P_t = -(d/b) P_{t-1} + (a - c)/b; tiga kasus Ezekiel (1938): d &lt; b (teredam), d = b (siklus tetap period-2), d &gt; b (meledak).</p>
<p><strong>Sumber:</strong> Ezekiel (1938); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Harga periode t dinyatakan P_t; kemiringan permintaan -b &lt; 0; kemiringan penawaran tertunda d &gt; 0; rasio elastisitas relatif d/b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis pasar: (1) samakan Q_t^d = Q_t^s; (2) nyatakan P_t dalam P_{t-1}; (3) hitung harga keseimbangan P* = (a - c)/(b + d); (4) bandingkan d dan b untuk menentukan jenis fluktuasi harga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Q_t^d = 100 - 2P_t dan Q_t^s = 10 + 1,5 P_{t-1} memberi P_t = -0,75 P_{t-1} + 45 dengan P* = 90/3,5 ≈ 25,71. Karena d/b = 0,75 &lt; 1, harga berosilasi teredam menuju 25,71. Latihan: hitung P_1 hingga P_4 dari P_0 = 20 jika d naik menjadi 2,4 (d/b = 1,2).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model ekspektasi rasional atau spekulasi stok antar-musim.</p>
<h4>Keterkaitan</h4>
<p>Merupakan contoh ekonomi paling klasik dari persamaan linear orde satu berkoefisien negatif (Bab 2C &amp; 10A).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan penawaran periode t dengan harga P_t alih-alih harga musim lalu P_{t-1}.</p>
</details>
<details>
<summary><h3>C. Titik periodik period-2 dan uji kestabilan komposisi f^(2)</h3></summary>
<p><strong>Brief:</strong> Mencari siklus dua-titik {p, q} yang memenuhi f(p) = q, f(q) = p, dan p ≠ q.</p>
<h4>Tujuan</h4>
<p>Menghitung kestabilan siklus period-2 menggunakan aturan rantai (f^(2))'(p) = f'(p) f'(q).</p>
<h4>Poin bahasan</h4>
<p>Peta iterasi kedua f^(2)(x) = f(f(x)); p dan q adalah titik tetap dari f^(2) yang bukan titik tetap f; syarat kestabilan siklus period-2 adalah |f'(p) f'(q)| &lt; 1; aplikasi pada peta logistik x_{n+1} = r x_n(1-x_n) untuk 3 &lt; r &lt; 1 + √6 ≈ 3,4495.</p>
<p><strong>Sumber:</strong> May (1976); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Siklus period-2 {p, q} dengan p ≠ q; pengali siklus μ_2 = f'(p) f'(q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur mencari period-2: (1) selesaikan f(f(x)) - x = 0; (2) faktorkan keluar akar titik tetap (f(x) - x); (3) pecahkan faktor kuadrat tersisa untuk p dan q; (4) evaluasi |f'(p) f'(q)|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada logistik r = 3,2, persamaan kuadrat siklus period-2 memberi p ≈ 0,5130 dan q ≈ 0,7995. Cek: f(0,5130) = 3,2(0,5130)(0,4870) ≈ 0,7995. Turunan f'(p)f'(q) = 3,2^2(1-2p)(1-2q) ≈ 10,24(-0,026)(-0,599) ≈ 0,159 &lt; 1 (stabil!). Latihan: verifikasi bahwa pada r = 3,5 siklus period-2 menjadi tak stabil.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pencarian analitik eksak siklus period ≥ 4 (memerlukan metode numerik).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan titik bifurkasi kritis f'(x*) = -1 dari Bab 7C.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap semua akar dari f(f(x)) = x adalah titik period-2 murni tanpa membuang titik tetap f(x) = x.</p>
</details>
<details>
<summary><h3>D. Bifurkasi penggandaan periode pada peta logistik</h3></summary>
<p><strong>Brief:</strong> Memahami jalur menuju chaos melalui kaskade siklus 1 → 2 → 4 → 8 → ... saat r ditingkatkan.</p>
<h4>Tujuan</h4>
<p>Memetakan interval parameter r utama pada peta logistik May (1976) dan membedakan osilasi periodik dari perilaku aperiodik.</p>
<h4>Poin bahasan</h4>
<p>Ringkasan rezim May (1976): 0 &lt; r &lt; 1 (punah), 1 &lt; r &lt; 3 (titik tetap tunggal stabil), 3 &lt; r &lt; 1+√6 ≈ 3,4495 (period-2 stabil), 3,4495 &lt; r &lt; 3,5441 (period-4 stabil), akumulasi Feigenbaum sekitar r_∞ ≈ 3,5699, lalu rezim chaos dengan jendela periodik seperti period-3 di r ≈ 3,83.</p>
<p><strong>Sumber:</strong> May (1976); Li &amp; Yorke (1975).</p>
<h4>Definisi &amp; notasi</h4>
<p>Parameter bifurkasi r; nilai kritis r_1 = 3, r_2 = 1+√6 ≈ 3,4495, r_∞ ≈ 3,5699.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah observasi numerik: (1) pilih nilai r tertentu dan buang 50 iterasi transien awal; (2) amati 16 suku berikutnya untuk menghitung banyaknya titik berulang berbeda; (3) ulangi pada dua nilai x_0 yang hampir sama (selisih 0,001) untuk menguji kepekaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada r = 3,9, mulai dari x_0 = 0,400 dan x̂_0 = 0,401 (selisih awal 0,001). Setelah 10 iterasi saja, kedua lintasan menyimpang drastis karena kepekaan terhadap kondisi awal. Latihan: hitung 6 suku pertama dari x_0 = 0,2 untuk r = 3,3 dan r = 3,5 lalu bedakan jumlah titik siklus yang tampak.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas bukti matematis konstanta universal Feigenbaum δ ≈ 4,6692 maupun dimensi fraktal himpunan Cantor.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8B (model logistik) dengan teori chaos pada subbab 10E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap perilaku fluktuatif tak teratur pada r = 3,9 disebabkan oleh gangguan acak eksternal, padahal sistem 100% deterministik.</p>
</details>
<details>
<summary><h3>E. Gagasan 'Period Three Implies Chaos' (Li &amp; Yorke 1975)</h3></summary>
<p><strong>Brief:</strong> Menyajikan teorema ikonik sistem dinamik satu dimensi tanpa membebani pembaca dengan bukti analisis real berat.</p>
<h4>Tujuan</h4>
<p>Memahami makna pernyataan bahwa keberadaan satu siklus period-3 menjamin hadirnya siklus dari setiap periode bilangan bulat positif.</p>
<h4>Poin bahasan</h4>
<p>Pernyataan teorema Li–Yorke (1975) untuk peta kontinu f: I → I; bila ada x_0 dengan period-3 (p &lt; q &lt; r, f(p)=q, f(q)=r, f(r)=p), maka terdapat titik periodik berperiode k untuk semua k in N serta himpunan tak terhitung titik aperiodik yang tercampur; hubungan ringkas dengan urutan Sharkovskii.</p>
<p><strong>Sumber:</strong> Li &amp; Yorke (1975); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat kontinu f pada interval I; himpunan tercampur (scrambled set) S subset I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemeriksaan aplikasi: (1) pastikan f kontinu pada interval invarian tertutup; (2) temukan apakah terdapat titik x dengan f^3(x) = x namun f(x) ≠ x; (3) simpulkan implikasi Li–Yorke (keberadaan semua periode dan chaos).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada peta tenda f(x) = 2x (x ≤ 0,5) dan 2(1-x) (x &gt; 0,5), titik x_0 = 2/9 menghasilkan lintasan 2/9 → 4/9 → 8/9 → 2/9 (period-3 tepat!), sehingga memenuhi hipotesis Li–Yorke dan memiliki titik periodik segala orde. Latihan: uji apakah x_0 = 2/7 juga merupakan titik period-3 pada peta tenda tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian lemma interval perantara dan teorema penuh Sharkovskii berada di luar ruang lingkup buku terapan ini.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup puncak analisis dinamika nonlinear satu dimensi sebelum masuk ke diagnosis kesalahan (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahwa ketiadaan period-3 berarti tidak ada chaos (padahal period-5 juga dapat memunculkan periode ganjil lebih tinggi dan chaos).</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum dan jebakan analisis persamaan beda</h2></summary>
<p><strong>Catatan:</strong> Bab diagnostik ini mengumpulkan lima sumber kekeliruan paling sering muncul saat memodelkan, menyelesaikan, dan menafsirkan persamaan beda, lengkap dengan contoh tandingan dan protokol pemeriksaan mandiri.</p>
<details>
<summary><h3>A. Salah indeks (off-by-one) pada waktu awal n = 0 vs n = 1</h3></summary>
<p><strong>Brief:</strong> Mencegah pergeseran satu periode yang mengakibatkan kesalahan total bunga, cicilan, atau populasi.</p>
<h4>Tujuan</h4>
<p>Menyelaraskan notasi cerita ('tahun pertama', 'akhir bulan ke-1', 'generasi awal') dengan indeks matematis n = 0 atau n = 1.</p>
<h4>Poin bahasan</h4>
<p>Pembedaan x_0 (keadaan mula-mula saat t = 0) dengan x_1 (keadaan sesudah satu periode berlalu); dampak salah indeks pada rumus tertutup jumlah geometri (1 - a^n)/(1 - a) vs (1 - a^{n+1})/(1 - a).</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Indeks asal n_0 in {0, 1}; jumlah periode transaksi k = n - n_0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Protokol pencegahan: (1) tulis label fisik pada n = 0 (misal 'saat membuka rekening'); (2) tulis label pada n = 1 ('tepat 1 bulan kemudian'); (3) selalu uji rumus tertutup pada n_0 terlebih dahulu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: menabung Rp100.000 di awal tiap bulan dengan bunga 1%/bulan selama 3 bulan memberi 3 kali bunga pada setoran pertama (1,01^3), bukan 2 kali. Salah memakai n_0 = 1 mengurangi satu periode bunga penuh. Latihan: cek rumus P_n = 100.000[(1,01^n - 1)/0,01] pada n = 0, 1, 2 dan nyatakan kapan setoran dilakukan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pergeseran indeks pada pemrograman array 0-based vs 1-based secara luas.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti peringatan indeks pada Bab 1C dan Bab 3F.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus n = 1 pada narasi soal yang menuntut x_0 = P_0 di awal waktu.</p>
</details>
<details>
<summary><h3>B. Lupa faktor resonansi atau mencampur homogen dengan khusus</h3></summary>
<p><strong>Brief:</strong> Menangkap kesalahan paling umum pada metode koefisien tak tentu dan penerapan syarat awal.</p>
<h4>Tujuan</h4>
<p>Mendiagnosis hasil kontradiktif seperti 0 = 5 saat substitusi ansatz dan memperbaikinya dengan pengali n atau n^2.</p>
<h4>Poin bahasan</h4>
<p>Dua kesalahan kembar: (1) gagal menaikkan derajat ansatz saat basis g(n) beririsan dengan akar karakteristik; (2) mencari c_1, c_2 dari x_0, x_1 sebelum menambahkan x_n^(p) ke x_n^(h).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Residu substitusi L[x_n^(p)] - g(n); multiplisitas resonansi s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cek dua tahap: (1) sebelum membuat ansatz, cocokkan semua basis g(n) terhadap daftar akar karakteristik {λ_i}; (2) sebelum memecahkan konstanta integrasi, pastikan solusi sudah berbentuk lengkap x_n = x_n^(h) + x_n^(p).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x_{n+1} - 3x_n = 3^n dengan x_0 = 1, menebak x_n^(p) = A·3^n menghasilkan 0 = 3^n (mustahil!). Perbaikan: pakai A n 3^n → A(3^{n+1}) = 3^n → A = 1/3, jadi x_n = C·3^n + (1/3) n 3^n, dan baru substitusi x_0 = 1 → C = 1. Latihan: perbaiki kesalahan penentuan C pada x_{n+1} - 2x_n = 4, x_0 = 5 jika siswa menulis C = 5 lalu x_n = 5·2^n - 4.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku khusus pada persamaan beda linear berkoefisien konstan (Bab 3 &amp; 6).</p>
<h4>Keterkaitan</h4>
<p>Merangkum kewaspadaan kunci dari Bab 2D, 3C, dan 6A–6C.</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan ansatz lama yang gagal dengan sekadar mengganti nilai koefisien A tanpa menambah pangkat n.</p>
</details>
<details>
<summary><h3>C. Salah mentransfer syarat kestabilan persamaan diferensial (ODE)</h3></summary>
<p><strong>Brief:</strong> Mengklarifikasi kembali jebakan menganggap akar negatif selalu stabil pada waktu diskret.</p>
<h4>Tujuan</h4>
<p>Mengidentifikasi kesalahan penafsiran tanda vs magnitudo akar karakteristik serta tanda turunan f'(x*) pada uji kestabilan.</p>
<h4>Poin bahasan</h4>
<p>Pada ODE: stabil bila Re(λ) &lt; 0; pada persamaan beda: stabil bila |λ| &lt; 1; membandingkan λ = -1,5 (stabil di ODE, meledak osilatori di diskret) dan λ = 0,5 (meledak di ODE, stabil di diskret).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Daerah stabil diskret D_1 = {λ in C : |λ| &lt; 1}; daerah stabil kontinu C_- = {λ in C : Re(λ) &lt; 0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Aturan verifikasi cepat: setiap kali menyimpulkan kestabilan persamaan beda, selalu tulis tanda nilai mutlak |λ| &lt; 1 atau |f'(x*)| &lt; 1 secara eksplisit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: seorang analis melihat f'(x*) = -1,8 &lt; 0 lalu menyimpulkan titik tetap stabil. Padahal |-1,8| = 1,8 &gt; 1, sehingga simpangan tumbuh 80% setiap langkah sambil berganti tanda! Latihan: koreksi pernyataan keliru 'x_{n+2} + 2x_{n+1} + 0,5 x_n = 0 stabil karena semua koefisiennya positif' dengan menghitung akar dan segitiga (p, q).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas metode pemetaan bilinear (Tustin) antara bidang-s dan bidang-z.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat pemisahan konseptual Bab 4E, Bab 5D, dan Bab 7B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua koefisien persamaan beda yang bernilai positif otomatis menjamin kestabilan asimtotik.</p>
</details>
<details>
<summary><h3>D. Menerapkan linearitas dan superposisi pada model nonlinear</h3></summary>
<p><strong>Brief:</strong> Menunjukkan melalui contoh tandingan bahwa jumlah dua solusi persamaan nonlinear bukan solusi.</p>
<h4>Tujuan</h4>
<p>Mencegah pemecahan masalah logistik, Ricker, atau Beverton–Holt menjadi potongan terpisah seperti persamaan linear.</p>
<h4>Poin bahasan</h4>
<p>Uji homogenitas T(cx) = cT(x) dan aditivitas T(x+y) = T(x) + T(y); gagalnya keduanya pada suku kuadrat x_n^2 atau hasil kali x_n x_{n+1}; kegagalan prinsip skala populasi awal pada model terbatas kepadatan.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator nonlinear N(x_n); selisih superposisi Δ_sup = N(x_n + y_n) - N(x_n) - N(y_n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji cepat linearitas: (1) periksa apakah jika x_0 digandakan, x_1 ikut berlipat dua; (2) bila tidak (misal r(2x)(1-2x) ≠ 2rx(1-x)), superposisi dilarang keras.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada logistik x_{n+1} = 3x_n(1 - x_n), x_0 = 0,2 memberi x_1 = 0,48 dan x_0 = 0,4 memberi x_1 = 0,72 (bukan 2×0,48 = 0,96!). Latihan: buktikan secara aljabar bahwa model Ricker N_{n+1} = N_n exp(r(1 - N_n/K)) melanggar sifat homogenitas skala.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teori linearisasi Lie atau transformasi Koopman.</p>
<h4>Keterkaitan</h4>
<p>Menegaskan batas penerapan metode Bab 2D dan Bab 6A.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua populasi awal 100 dan 200 yang masing-masing stabil menuju K = 500 dapat dijumlahkan menjadi solusi dengan populasi awal 300.</p>
</details>
<details>
<summary><h3>E. Mengabaikan domain fisis dan interpretasi negatif/pecahan</h3></summary>
<p><strong>Brief:</strong> Menetapkan pemeriksaan kewajaran hasil matematis terhadap kendala dunia nyata.</p>
<h4>Tujuan</h4>
<p>Menilai apakah akar aljabar, nilai negatif, atau angka pecahan masih masuk akal sebagai populasi, saldo utang, atau stok gudang.</p>
<h4>Poin bahasan</h4>
<p>Aturan domain: populasi N_n ≥ 0, harga P_n ≥ 0, saldo utang L_n ≥ 0 (berhenti saat lunas); pembulatan populasi ke bilangan bulat hanya di pelaporan akhir; penghentian simulasi bila terjadi stok kosong/kepunahan.</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Himpunan domain fisis D_fis; fungsi pemotong max(0, x) untuk proteksi stok non-negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Checklist interpretasi akhir: (1) cek tanda setiap suku sepanjang lintasan; (2) cek apakah titik tetap berada dalam D_fis; (3) laporkan satuan eksplisit (Rp, ekor, ton); (4) tulis kondisi berlakunya kesimpulan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika model pelunasan pinjaman menghasilkan L_{12} = -Rp150.000, artinya pinjaman lunas pada bulan ke-12 dengan cicilan terakhir Rp150.000 lebih kecil dari cicilan normal—bukan berarti bank berutang terus menerus. Latihan: tafsirkan makna dua akar keseimbangan N* = -40 dan N* = 250 pada suatu model panen ikan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup regulasi akuntansi atau aturan pembulatan resmi perbankan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pagar kendali mutu bagi seluruh bab aplikasi (Bab 14, 16, dan 18).</p>
<h4>Kesalahan umum</h4>
<p>Melaporkan hasil prediksi populasi negatif atau menyarankan nilai cicilan setelah saldo utang melewati nol.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Laboratorium soal persamaan beda orde satu</h2></summary>
<p><strong>Catatan:</strong> Bab latihan terstruktur ini menguji penguasaan metode orde satu dari tingkat dasar hingga sintesis: homogen, tak homogen konstanta, suku paksa bergantung n, koefisien berubah, dan reduksi nonlinear.</p>
<details>
<summary><h3>A. Paket latihan orde satu homogen dan pengenalan pola</h3></summary>
<p><strong>Brief:</strong> Melatih ketepatan menuliskan solusi tertutup dan mengklasifikasikan berbagai rezim nilai a.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan soal-soal x_{n+1} = a x_n beserta variasi rasio persentase naik/turun secara cepat dan akurat.</p>
<h4>Poin bahasan</h4>
<p>Latihan bertingkat dari a &gt; 1, 0 &lt; a &lt; 1, -1 &lt; a &lt; 0, hingga a &lt; -1; penentuan parameter a dari dua suku terpisah x_0 dan x_k; pemeriksaan sifat monoton vs osilasi.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio a = (x_k / x_0)^{1/k} (perhatikan ambiguitas tanda ± jika k genap).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Strategi pengerjaan: (1) identifikasi a dan x_0; (2) tulis x_n = a^n x_0; (3) klasifikasikan kestabilan dan pola tanda; (4) uji nilai k = 1 dan k = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: diberikan x_0 = 80 dan x_3 = -10 pada x_{n+1} = a x_n. Diperoleh a^3 = -1/8 → a = -0,5, sehingga x_n = 80(-0,5)^n (osilasi teredam ke 0). Latihan: (1) selesaikan x_{n+1} = 1,08 x_n, x_0 = 250 untuk x_5; (2) cari a bila x_0 = 5, x_2 = 45, dan barisan berganti tanda.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menguji persamaan linear tak homogen maupun orde dua.</p>
<h4>Keterkaitan</h4>
<p>Menguji kembali materi Bab 2C secara operasional.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil hanya akar positif a = +3 saat memecahkan a^2 = 9 padahal soal menyatakan barisan berganti tanda.</p>
</details>
<details>
<summary><h3>B. Paket latihan tak homogen koefisien konstan dan titik tetap</h3></summary>
<p><strong>Brief:</strong> Memantapkan rumus x_n = x* + a^n(x_0 - x*) serta penanganan kasus khusus a = 1.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan beragam soal x_{n+1} = a x_n + b dengan variasi nilai a positif, negatif, pecahan, dan sama dengan 1.</p>
<h4>Poin bahasan</h4>
<p>Kombinasi soal aljabar dan penafsiran titik tetap; perhitungan waktu n agar jarak ke keseimbangan |x_n - x*| &lt; ε; penekanan kasus degenerasi a = 1.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat keseimbangan |x_n - x*| = |a|^n |x_0 - x*|; ambang n ≥ ln(ε/|x_0 - x*|)/ln|a|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah kerja: (1) cek a = 1 vs a ≠ 1; (2) hitung x* = b/(1-a); (3) susun solusi tertutup; (4) gunakan logaritma bila ditanya waktu mencapai ambang ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: untuk x_{n+1} = 0,8 x_n + 20, x_0 = 200 → x* = 100, jadi x_n = 100 + 100(0,8)^n. Waktu mencapai x_n &lt; 110: 100(0,8)^n &lt; 10 → 0,8^n &lt; 0,1 → n &gt; ln(0,1)/ln(0,8) ≈ 10,32 → n = 11. Latihan: selesaikan x_{n+1} = -0,6 x_n + 32, x_0 = 10, dan hitung x_3.</p>
<h4>Batas Cakupan</h4>
<p>Berbatas pada koefisien konstan a dan b tetap.</p>
<h4>Keterkaitan</h4>
<p>Melatih secara intensif rumus utama Bab 3B dan Bab 7E.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan hasil ambang n = 10,32 ke bawah menjadi n = 10 sehingga syarat ketidaksamaan belum terpenuhi.</p>
</details>
<details>
<summary><h3>C. Paket latihan suku paksa bergantung waktu g(n) dan resonansi</h3></summary>
<p><strong>Brief:</strong> Melatih pemilihan ansatz tepat untuk g(n) polinomial, eksponensial, dan trigonometrik pada orde satu.</p>
<h4>Tujuan</h4>
<p>Mengeksekusi langkah koefisien tak tentu termasuk kasus resonansi r = a tanpa salah aljabar.</p>
<h4>Poin bahasan</h4>
<p>Latihan mencakup g(n) = 2n + 3, g(n) = 5·3^n, kasus resonansi g(n) = 4·a^n, dan gabungan superposisi g(n) = n + 2^n.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Ansatz x_n^(p); pengali resonansi n; verifikasi residu R_n = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur soal: (1) tulis solusi homogen C a^n; (2) periksa resonansi tiap suku g(n); (3) tentukan koefisien tak tentu; (4) cari C dari x_0; (5) cek x_1 dan x_2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+1} - 3x_n = 2n + 1, x_0 = 0. Uji x_n^(p) = An + B → A(n+1)+B - 3(An+B) = -2An + (A-2B) = 2n + 1 → A = -1, B = -1. Jadi x_n = C·3^n - n - 1; dari x_0 = 0 didapat C = 1 → x_n = 3^n - n - 1. Uji n=2: 9-2-1=6 = 3(1)+3. Latihan: selesaikan x_{n+1} - 2x_n = 6·2^n + 4, x_0 = 3.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas persamaan orde dua (dialihkan ke Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Menguji kemahiran metode Bab 3C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan suku konstanta B pada ansatz polinomial linear An + B ketika g(n) = 2n saja.</p>
</details>
<details>
<summary><h3>D. Paket latihan koefisien berubah terhadap n</h3></summary>
<p><strong>Brief:</strong> Melatih penggunaan faktor pengali produk-jumlah pada persamaan non-otonom orde satu.</p>
<h4>Tujuan</h4>
<p>Menyederhanakan perkalian teleskopik menjadi faktorial atau pecahan rasional bersih.</p>
<h4>Poin bahasan</h4>
<p>Soal pola (n+1)x_{n+1} = n x_n + g_n, x_{n+1} = ((n+2)/(n+1)) x_n + c, dan x_{n+1} = (n+1)x_n + (n+1)!.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Faktor jumlah μ_n; bentuk teleskopik Δ(μ_n x_n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) ubah menjadi selisih teleskopik bila memungkinkan; (2) bila tidak langsung terlihat, hitung μ_n = 1/∏ a_j; (3) jumlahkan k = 0 sampai n-1; (4) uji di n = 0, 1, 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+1} = (n+1)x_n + (n+1)!, x_0 = 0. Bagi dengan (n+1)!: x_{n+1}/(n+1)! - x_n/n! = 1. Jumlahkan dari k=0..n-1: x_n/n! - 0 = n, maka x_n = n·n!. Uji n=2: 4 = 2(1) + 2. Latihan: selesaikan (n+2)x_{n+1} = (n+1)x_n + 2 dengan x_0 = 1.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada soal dengan bentuk jumlah teleskopik yang memiliki hasil tertutup rapi.</p>
<h4>Keterkaitan</h4>
<p>Menguji penguasaan langsung Bab 3D.</p>
<h4>Kesalahan umum</h4>
<p>Salah menganggap indeks awal jumlah selalu mulai dari k = 1 padahal kondisi awal diberikan di n = 0.</p>
</details>
<details>
<summary><h3>E. Paket latihan reduksi persamaan nonlinear orde satu</h3></summary>
<p><strong>Brief:</strong> Melatih kepekaan mengenali substitusi y_n = 1/x_n dan y_n = ln x_n.</p>
<h4>Tujuan</h4>
<p>Mengubah persamaan rasional Beverton–Holt atau pangkat multiplikatif menjadi persamaan linear sederhana lalu membalikkan hasilnya.</p>
<h4>Poin bahasan</h4>
<p>Kombinasi soal Beverton–Holt, Bernoulli diskret x_{n+1} = c x_n^p, dan Riccati pecahan linear sederhana beserta pemeriksaan syarat domain tak nol/positif.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Substitusi resiprokal y_n = 1/x_n; substitusi logaritma y_n = ln x_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) tulis syarat domain (x_n &gt; 0 atau x_n ≠ 0); (2) terapkan substitusi; (3) selesaikan persamaan linear untuk y_n; (4) balikkan ke x_n dan cek x_1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+1} = x_n^2 / 4 dengan x_0 = 8. Ambil y_n = ln x_n → y_{n+1} = 2y_n - ln 4, y_0 = ln 8. Titik tetap y* = ln 4, jadi y_n = ln 4 + 2^n(ln 8 - ln 4) = ln 4 + 2^n ln 2 → x_n = 4 · 2^{2^n} = 2^{2^n + 2}. Cek n=1: x_1 = 2^4 = 16 = 8^2/4. Latihan: selesaikan x_{n+1} = 4x_n / (1 + x_n), x_0 = 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menguji persamaan logistik kuadratik umum atau Ricker (tidak dapat dilinearkan secara eksak).</p>
<h4>Keterkaitan</h4>
<p>Menguji keterampilan Bab 3E dan menyiapkan kesiapan analisis model populasi Bab 8C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalikkan kembali dari y_n ke x_n sehingga jawaban akhir yang dilaporkan adalah y_n.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Laboratorium soal persamaan beda orde dua</h2></summary>
<p><strong>Catatan:</strong> Bab latihan ini mengasah keterampilan menyelesaikan seluruh variasi persamaan beda linear orde dua: akar real berbeda, kembar, kompleks konjugat, tak homogen resonan, hingga penentuan syarat stabilitas.</p>
<details>
<summary><h3>A. Latihan orde dua akar real berbeda (D &gt; 0)</h3></summary>
<p><strong>Brief:</strong> Memantapkan pemfaktoran karakteristik, penentuan c_1, c_2, dan prediksi rasio jangka panjang.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan berbagai persamaan orde dua berakar real berbeda termasuk satu akar negatif.</p>
<h4>Poin bahasan</h4>
<p>Persamaan berakar bulat dan pecahan; penentuan perilaku x_n / x_{n-1} saat n → ∞; verifikasi nilai x_2 dan x_3 terhadap iterasi langsung.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Solusi x_n = c_1 λ_1^n + c_2 λ_2^n; sistem 2×2 penentu (c_1, c_2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur: (1) tulis persamaan karakteristik; (2) faktorkan; (3) tulis solusi umum; (4) terapkan x_0 dan x_1; (5) cek x_2 dan x_3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+2} - x_{n+1} - 6x_n = 0, x_0 = 1, x_1 = 8. Akar λ_1 = 3, λ_2 = -2. Sistem c_1 + c_2 = 1 dan 3c_1 - 2c_2 = 8 memberi c_1 = 2, c_2 = -1, jadi x_n = 2·3^n - (-2)^n. Cek x_2: 18 - 4 = 14 = 8 + 6(1). Latihan: selesaikan x_{n+2} - 0,5 x_{n+1} - 0,5 x_n = 0, x_0 = 4, x_1 = 1.</p>
<h4>Batas Cakupan</h4>
<p>Khusus kasus D &gt; 0 homogen.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan Bab 4C, 4D, dan 5A secara menyeluruh.</p>
<h4>Kesalahan umum</h4>
<p>Salah mengaplikasikan tanda (-2)^n sehingga menuliskannya sebagai -2^n untuk n genap.</p>
</details>
<details>
<summary><h3>B. Latihan orde dua akar real kembar (D = 0)</h3></summary>
<p><strong>Brief:</strong> Melatih penggunaan basis {λ^n, n λ^n} dan evaluasi limit untuk |λ| &lt; 1.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan soal akar kembar homogen beserta penentuan titik puncak sementara barisan sebelum meluruh ke nol.</p>
<h4>Poin bahasan</h4>
<p>Latihan mencakup λ positif (0,5; 2; 1) dan λ negatif (-0,5; -1); pembuktian numerik mengapa n(0,5)^n tetap menuju 0 meski faktor n tumbuh.</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Solusi x_n = (c_1 + c_2 n) λ^n; rumus turunan kontinu untuk menaksir puncak fungsi (c_1 + c_2 t) λ^t.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) konfirmasi D = 0; (2) hitung λ = -p/2; (3) masukkan n = 0 → c_1 dan n = 1 → (c_1 + c_2)λ; (4) verifikasi x_2 dan x_3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+2} + 6x_{n+1} + 9x_n = 0, x_0 = 1, x_1 = 0 → D = 36-36 = 0, λ = -3. Didapat c_1 = 1 dan -3(1 + c_2) = 0 → c_2 = -1, jadi x_n = (1 - n)(-3)^n. Cek x_2: (1-2)(9) = -9 = -6(0) - 9(1). Latihan: selesaikan x_{n+2} - 1,6 x_{n+1} + 0,64 x_n = 0, x_0 = 2, x_1 = 4.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk kasus homogen D = 0.</p>
<h4>Keterkaitan</h4>
<p>Menguji penerapan langsung Bab 5B.</p>
<h4>Kesalahan umum</h4>
<p>Menulis x_1 = c_1 + c_2 tanpa mengalikan faktor λ.</p>
</details>
<details>
<summary><h3>C. Latihan orde dua akar kompleks konjugat (D &lt; 0)</h3></summary>
<p><strong>Brief:</strong> Melatih konversi akar kompleks ke bentuk polar real r^n(A cos(nθ) + B sin(nθ)).</p>
<h4>Tujuan</h4>
<p>Menentukan modulus r, sudut θ dalam radian, periode semu, dan konstanta A, B dari syarat awal.</p>
<h4>Poin bahasan</h4>
<p>Variasi kuadran I (α &gt; 0) dan kuadran II (α &lt; 0) dengan sudut istimewa π/6, π/4, π/3, π/2, 2π/3, 3π/4; verifikasi sifat periodik murni saat r = 1.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Modulus r = √q; argumen θ in (0, π); konstanta A = x_0, B = (x_1/r - A cos θ)/sin θ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) hitung α = -p/2, β = √(4q - p^2)/2; (2) r = √q; (3) tentukan θ kuadran yang benar; (4) cari A, B; (5) cek x_2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+2} + √2 x_{n+1} + x_n = 0, x_0 = 1, x_1 = 0 → α = -√2/2, β = √2/2 → r = 1, θ = 3π/4 (kuadran II!). Maka A = 1 dan 0 = -√2/2 + B(√2/2) → B = 1. Cek x_2: cos(3π/2)+sin(3π/2) = -1 = -√2(0)-1. Latihan: selesaikan x_{n+2} - x_{n+1} + 0,5 x_n = 0, x_0 = 2, x_1 = 1.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mencakup transformasi Z untuk sinyal kompleks.</p>
<h4>Keterkaitan</h4>
<p>Memantapkan penguasaan penuh Bab 5C.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil sudut θ = π/4 padahal bagian real α negatif sehingga seharusnya θ = 3π/4.</p>
</details>
<details>
<summary><h3>D. Latihan orde dua tak homogen dengan kasus resonansi</h3></summary>
<p><strong>Brief:</strong> Menguji pemilihan ansatz tepat untuk kombinasi konstanta, polinomial, dan eksponensial pada orde dua.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan masalah nilai awal lengkap untuk kasus non-resonan, resonansi tunggal, dan resonansi ganda.</p>
<h4>Poin bahasan</h4>
<p>Soal paksa g(n) konstan saat 1+p+q=0, g(n) = c·λ_1^n (resonansi tunggal), dan g(n) = c·λ^n saat akar kembar λ_1 = λ_2 = λ (resonansi ganda n^2 λ^n).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Multiplisitas s in {0, 1, 2}; solusi umum x_n = x_n^(h) + x_n^(p).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Alur wajib: (1) cari akar karakteristik dulu; (2) tentukan multiplisitas s; (3) hitung solusi khusus x_n^(p); (4) gabungkan; (5) baru pecahkan c_1, c_2 dari (x_0, x_1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: x_{n+2} - 2x_{n+1} + x_n = 2, x_0 = 1, x_1 = 4. Akar ganda λ = 1 (s = 2) → x_n^(p) = A n^2 → 2A = 2 → A = 1. Jadi x_n = c_1 + c_2 n + n^2. Dari x_0 = 1 → c_1 = 1; x_1 = 4 → 1 + c_2 + 1 = 4 → c_2 = 2. Cek x_2: 1+4+4=9 = 2(4)-1+2. Latihan: selesaikan x_{n+2} - 4x_{n+1} + 4x_n = 4·2^n, x_0 = 0, x_1 = 2.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada metode koefisien tak tentu.</p>
<h4>Keterkaitan</h4>
<p>Menguji secara langsung sintesis Bab 6A–6C.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengalikan ansatz dengan n saat akar λ = 1 merupakan akar kembar (seharusnya n^2).</p>
</details>
<details>
<summary><h3>E. Latihan penentuan rentang parameter kestabilan (p, q)</h3></summary>
<p><strong>Brief:</strong> Melatih penggunaan segitiga kestabilan untuk merancang sistem yang stabil tanpa menghitung akar.</p>
<h4>Tujuan</h4>
<p>Menentukan selang parameter bebas k atau α agar persamaan beda orde dua selalu menuju keseimbangan.</p>
<h4>Poin bahasan</h4>
<p>Penerapan tiga pertidaksamaan q &lt; 1, 1+p+q &gt; 0, 1-p+q &gt; 0 pada koefisien berparameter k; pemetaan irisan selang stabilitas dan penentuan batas osilasi kompleks D &lt; 0.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Samuelson (1939).</p>
<h4>Definisi &amp; notasi</h4>
<p>Irisan himpunan parameter S_k; batas diskriminan D(k) = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) susun tiga pertidaksamaan dalam parameter k; (2) cari himpunan penyelesaian masing-masing; (3) ambil irisan ketiganya; (4) tambahkan syarat D(k) &lt; 0 bila soal meminta osilasi teredam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terpecahkan: cari rentang k agar x_{n+2} - k x_{n+1} + 0,5 k x_n = 0 stabil. Syarat: (1) 0,5k &lt; 1 → k &lt; 2; (2) 1 - k + 0,5k &gt; 0 → k &lt; 2; (3) 1 + k + 0,5k &gt; 0 → k &gt; -2/3. Jadi rentang stabilnya adalah -2/3 &lt; k &lt; 2. Latihan: tentukan rentang α agar x_{n+2} - 2α x_{n+1} + α^2 x_n = 0 stabil asimtotik.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada persamaan linear orde dua berkoefisien konstan.</p>
<h4>Keterkaitan</h4>
<p>Menutup blok laboratorium Bab 12–13 dan menguatkan Bab 5D untuk model Samuelson Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengambil irisan dari ketiga ketidaksamaan dan hanya melaporkan salah satu batas saja.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Pemodelan simpanan bertahap, anuitas, dan pelunasan utang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan seluruh teori persamaan beda linear orde satu ke dalam instrumen keuangan rumah tangga dan proyek: nilai masa depan tabungan rutin, amortisasi pinjaman bunga efektif, dana pensiun, serta analisis perubahan suku bunga.</p>
<details>
<summary><h3>A. Nilai masa depan tabungan rutin (ordinary annuity)</h3></summary>
<p><strong>Brief:</strong> Menurunkan rumus nilai akhir simpanan bertahap langsung dari solusi tertutup persamaan beda.</p>
<h4>Tujuan</h4>
<p>Menghitung saldo akhir n periode untuk setoran akhir periode (ordinary annuity) maupun setoran awal periode (annuity due).</p>
<h4>Poin bahasan</h4>
<p>Persamaan P_{n+1} = (1+r)P_n + d dengan P_0 = 0 menghasilkan P_n = d[(1+r)^n - 1]/r; perbandingan dengan annuity due yang dikalikan faktor (1+r); pemisahan porsi pokok setoran n·d dari bunga majemuk.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setoran per periode d (Rp); suku bunga per periode r &gt; 0; banyak periode n; saldo akhir P_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah hitung: (1) samakan satuan periode bunga dan setoran; (2) gunakan rumus P_n = d[(1+r)^n - 1]/r untuk setoran akhir bulan; (3) kalikan (1+r) bila setoran di awal bulan; (4) hitung total bunga = P_n - n·d.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: setoran akhir bulan d = Rp500.000 selama n = 24 bulan dengan bunga efektif r = 0,005/bulan memberi P_{24} = 500.000[(1,005^{24} - 1)/0,005] ≈ Rp12.715.978 (pokok Rp12.000.000, bunga Rp715.978). Latihan: hitung saldo akhir jika setoran dilakukan di awal bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan pajak bunga tabungan, biaya admin bulanan, atau fluktuasi suku bunga pasar.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan ilustrasi awal Bab 1C dengan rumus tertutup Bab 3B.</p>
<h4>Kesalahan umum</h4>
<p>Membagi suku bunga tahunan 6% dengan 12 menjadi 0,5% tetapi lupa mengalikan jumlah tahun 2 menjadi 24 bulan.</p>
</details>
<details>
<summary><h3>B. Menentukan target setoran bulanan (sinking fund)</h3></summary>
<p><strong>Brief:</strong> Membalik rumus nilai masa depan untuk menemukan besar setoran rutin d dari target dana F.</p>
<h4>Tujuan</h4>
<p>Menghitung besar tabungan tetap tiap periode agar tujuan finansial tercapai tepat pada periode ke-n.</p>
<h4>Poin bahasan</h4>
<p>Penyelesaian balik d = F·r / [(1+r)^n - 1] untuk setoran akhir periode; pengaruh langsung panjang horizon n terhadap beban setoran bulanan (efek bunga majemuk).</p>
<p><strong>Sumber:</strong> Goldberg (1958); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Target dana F (Rp); setoran wajib d (Rp/periode); faktor dana pelunasan r / [(1+r)^n - 1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) tetapkan target F, bunga r, dan horizon n; (2) hitung faktor (1+r)^n - 1; (3) bagi F·r dengan faktor tersebut; (4) verifikasi dengan memasukkan d kembali ke rumus nilai masa depan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: target dana F = Rp20.000.000 dalam n = 36 bulan dengan r = 0,005/bulan menuntut setoran akhir bulan d = 20.000.000(0,005)/(1,005^{36} - 1) ≈ Rp508.439/bulan. Latihan: hitung setoran yang diperlukan jika horizon diperpanjang menjadi 48 bulan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas portofolio investasi berisiko dengan imbal hasil acak (ranah probabilitas/keuangan kuantitatif).</p>
<h4>Keterkaitan</h4>
<p>Aplikasi invers langsung dari subbab 14A.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung d secara kasar sebagai F/n lalu mengabaikan kontribusi bunga majemuk.</p>
</details>
<details>
<summary><h3>C. Pelunasan utang dan rumus cicilan tetap (amortisasi)</h3></summary>
<p><strong>Brief:</strong> Memodelkan sisa pokok pinjaman L_n sebagai persamaan beda linear orde satu dengan penarikan cicilan c.</p>
<h4>Tujuan</h4>
<p>Menurunkan rumus angsuran tetap c agar utang tepat nol pada periode ke-n serta menyusun tabel pemisahan bunga dan pokok.</p>
<h4>Poin bahasan</h4>
<p>Persamaan L_{n+1} = (1+r)L_n - c dengan L_0 = pokok awal; syarat pelunasan L_n = 0 memberi c = L_0 r(1+r)^n / [(1+r)^n - 1] = L_0 r / [1 - (1+r)^{-n}]; syarat minimum c &gt; r L_0 agar utang pernah berkurang.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pokok pinjaman awal L_0; sisa pokok L_n; angsuran tetap c; komponen bunga B_n = r L_{n-1}; komponen pokok K_n = c - B_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah amortisasi: (1) hitung angsuran c; (2) pada tiap bulan n, hitung bunga r L_{n-1}; (3) hitung pengurangan pokok c - B_n; (4) perbarui L_n = L_{n-1} - K_n; (5) pastikan L_N = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pinjaman L_0 = Rp10.000.000, r = 0,01/bulan, n = 12 bulan memberi c = 10.000.000(0,01)/(1 - 1,01^{-12}) ≈ Rp888.488/bulan. Bulan 1: bunga Rp100.000, pokok Rp788.488, sisa Rp9.211.512. Latihan: susun baris bulan ke-2 dan hitung total bunga selama 12 bulan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sistem bunga efektif (anuitas), bukan bunga flat/tetap ataupun skema denda keterlambatan.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan titik tetap tak stabil L* = c/r sebagai batas ambang kegagalan pelunasan (Bab 7B).</p>
<h4>Kesalahan umum</h4>
<p>Membayar angsuran c = r L_0 dan mengira utang akan lunas secara perlahan padahal sisa pokok tetap konstan selamanya.</p>
</details>
<details>
<summary><h3>D. Dana pensiun dan penarikan berkala berkelanjutan</h3></summary>
<p><strong>Brief:</strong> Menganalisis fase penarikan (drawdown) ketika akun masih menghasilkan bunga sekaligus ditarik tetap.</p>
<h4>Tujuan</h4>
<p>Menghitung lama waktu dana bertahan sebelum habis serta besar penarikan maksimum lestari (perpetuitas).</p>
<h4>Poin bahasan</h4>
<p>Persamaan B_{n+1} = (1+r)B_n - w; titik tetap B* = w/r (tak stabil!): bila w &lt; r B_0 saldo terus tumbuh, bila w = r B_0 saldo lestari selamanya, bila w &gt; r B_0 saldo habis dalam N = -ln(1 - r B_0/w)/ln(1+r) periode.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Modal awal pensiun B_0; penarikan tetap w per periode; umur dana N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis ketahanan dana: (1) hitung bunga periode pertama r B_0; (2) bandingkan w terhadap r B_0; (3) bila w &gt; r B_0 hitung waktu habis N menggunakan rumus logaritma.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: modal pensiun B_0 = Rp500.000.000 dengan bunga r = 0,005/bulan (bunga awal Rp2.500.000/bulan). Jika penarikan w = Rp4.000.000/bulan, dana habis dalam N = -ln(1 - 2.500.000/4.000.000)/ln(1,005) ≈ 196,6 bulan (≈16,4 tahun). Latihan: hitung umur dana jika w dinaikkan menjadi Rp5.000.000/bulan.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan tingkat bunga nominal konstan tanpa penyesuaian inflasi pengeluaran.</p>
<h4>Keterkaitan</h4>
<p>Merupakan contoh konkret titik tetap tak stabil (repeller) yang dianalisis pada Bab 2C &amp; 7B.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung umur dana sebagai B_0 / w = 125 bulan tanpa memperhitungkan bunga yang terus bekerja selama fase penarikan.</p>
</details>
<details>
<summary><h3>E. Efek perubahan setoran bertumbuh secara geometrik</h3></summary>
<p><strong>Brief:</strong> Memperluas model tabungan ketika setoran rutin naik mengikuti laju inflasi atau kenaikan gaji g.</p>
<h4>Tujuan</h4>
<p>Menyelesaikan persamaan beda tak homogen P_{n+1} = (1+r)P_n + d_0 (1+g)^n dengan memisahkan kasus g ≠ r dan g = r.</p>
<h4>Poin bahasan</h4>
<p>Kasus g ≠ r: P_n = d_0 [(1+r)^n - (1+g)^n] / (r - g); kasus resonansi g = r: P_n = n d_0 (1+r)^{n-1}. Hubungan langsung dengan kasus resonansi suku paksa eksponensial Bab 3C.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setoran pertama d_0; laju pertumbuhan setoran g; suku bunga r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) periksa apakah g = r; (2) bila g ≠ r pakai selisih eksponensial dibagi (r - g); (3) bila g = r pakai rumus resonansi n d_0 (1+r)^{n-1}; (4) cek di n = 1 dan n = 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: setoran akhir bulan naik 0,5%/bulan (g = 0,005) sama persis dengan bunga r = 0,005, dimulai dari d_0 = Rp1.000.000 selama n = 12 bulan. Dengan rumus resonansi: P_{12} = 12(1.000.000)(1,005)^{11} ≈ Rp12.676.750. Latihan: hitung P_{12} jika g = 0,003 ≠ r = 0,005.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas model setoran bertumbuh acak atau penyesuaian pajak penghasilan.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan aplikasi nyata kasus resonansi dari Bab 3C di dunia keuangan.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan g = r ke rumus [(1+r)^n - (1+g)^n]/(r - g) sehingga terjadi pembagian 0/0.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Menaksir perilaku asimtotik dan suku jauh</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan teknik menaksir orde kebesaran dan bentuk sederhana suku x_n untuk n sangat besar tanpa menghitung seluruh suku antara, memakai dominansi akar, ekuivalensi asimtotik, dan kecepatan konvergensi.</p>
<details>
<summary><h3>A. Notasi asimtotik (~) dan suku dominan</h3></summary>
<p><strong>Brief:</strong> Membedakan suku penentu jangka panjang dari suku transien yang memudar cepat.</p>
<h4>Tujuan</h4>
<p>Menyederhanakan solusi tertutup multi-suku ke bentuk ekuivalen asimtotik x_n ~ C λ_dom^n saat n → ∞.</p>
<h4>Poin bahasan</h4>
<p>Definisi x_n ~ y_n jika lim_{n→∞} x_n / y_n = 1; pengabaian suku b^n dibanding a^n ketika |b| &lt; |a|; contoh rasio Fibonacci F_{n+1}/F_n → φ = (1+√5)/2 ≈ 1,6180.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Relasi ekuivalensi asimtotik ~; akar dominan λ_dom; rasio emas φ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah reduksi: (1) tulis solusi tertutup lengkap; (2) tentukan suku dengan basis mutlak terbesar |λ_i|; (3) pastikan koefisien suku tersebut tak nol; (4) bagi seluruh ekspresi dengan suku dominan dan ambil limit n → ∞.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk x_n = 3·2^n - 5(-1)^n + 7n(0,5)^n, karena |2| &gt; |-1| &gt; |0,5| maka x_n ~ 3·2^n. Pada n = 10, suku utama 3.072 hanya berselisih 0,16% dari nilai total 3.067,07. Latihan: tentukan bentuk asimtotik dari x_n = 4(0,8)^n - 2(-0,9)^n + 10 dan taksir x_{20}.</p>
<h4>Batas Cakupan</h4>
<p>Berbeda dari notasi Big-O algoritma komputer (Matematika Diskrit); di sini fokus pada koefisien konstan eksak.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan alat analisis jangka panjang dari Bab 5A dan Bab 6.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan koefisien nol pada suku dominan sehingga salah mengira suku 0·3^n tetap mendominasi 2^n.</p>
</details>
<details>
<summary><h3>B. Menaksir suku jauh via rasio akar karakteristik</h3></summary>
<p><strong>Brief:</strong> Mengukur laju pertumbuhan efektif suku-suku jauh tanpa harus mengevaluasi seluruh kombinasi linear.</p>
<h4>Tujuan</h4>
<p>Menghitung faktor perlipatan per periode x_{n+1}/x_n untuk n besar dan menaksir waktu pencapaian target ambang M.</p>
<h4>Poin bahasan</h4>
<p>Untuk persamaan linear orde dua berakar real dominan λ_1 (|λ_1| &gt; |λ_2|), rasio x_{n+1}/x_n konvergen ke λ_1; rumus taksiran n ≈ ln(M/|c_1|) / ln|λ_1| ketika suku minor diabaikan.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Rasio asimtotik ρ = lim |x_{n+1}/x_n|; galat relatif akibat pengabaian suku minor ≈ |(c_2/c_1)(λ_2/λ_1)^n|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur taksiran: (1) periksa syarat |λ_1| &gt; |λ_2| dan c_1 ≠ 0; (2) abaikan suku minor untuk n cukup besar; (3) gunakan logaritma untuk memperkirakan n saat |x_n| ≥ M; (4) verifikasi ukuran relatif suku minor di n tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada x_n = 0,5·3^n + 10·1^n, taksiran n agar x_n ≥ 10.000 memberi 0,5·3^n ≈ 10.000 → 3^n ≈ 20.000 → n ≈ ln(20.000)/ln 3 ≈ 9,01 → n = 10. Cek suku minor di n = 10: 10 dibanding 29.524,5 (hanya 0,034%). Latihan: taksir n terkecil agar x_n = 2·4^n - 5·2^n melampaui 10^6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak berlaku langsung ketika kedua akar kompleks memiliki modulus sama (rasio terus berosilasi).</p>
<h4>Keterkaitan</h4>
<p>Aplikasi langsung subbab 15A untuk perencanaan target skala besar.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan aproksimasi suku dominan pada n kecil (n = 1 atau 2) saat suku minor justru masih lebih besar.</p>
</details>
<details>
<summary><h3>C. Laju konvergensi menuju titik keseimbangan (linear vs kuadratik)</h3></summary>
<p><strong>Brief:</strong> Membandingkan seberapa cepat galat e_n = |x_n - x*| mengecil pada iterasi persamaan beda.</p>
<h4>Tujuan</h4>
<p>Menghitung orde konvergensi dan faktor asimtotik |f'(x*)| serta membedakan kasus |f'(x*)| = 0 (superlinear/kuadratik).</p>
<h4>Poin bahasan</h4>
<p>Konvergensi linear (|f'(x*)| = μ in (0,1)): jumlah digit akurat bertambah tetap ~log_{10}(1/μ) tiap langkah; konvergensi kuadratik (f'(x*) = 0, f''(x*) ≠ 0): jumlah digit akurat berlipat dua tiap langkah (contoh: metode Newton).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Galat e_n = |x_n - x*|; rasio konvergensi linear μ = lim e_{n+1}/e_n; waktu paruh galat T_{1/2} = ln 2 / ln(1/μ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis laju: (1) hitung f'(x*); (2) bila 0 &lt; |f'(x*)| &lt; 1 hitung jumlah langkah untuk mengecilkan galat 10× yaitu 1/log_{10}(1/μ); (3) bila f'(x*) = 0 evaluasi f''(x*)/2 untuk melihat konvergensi kuadratik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada f(x) = 0,5 x + 1 (x* = 2), μ = 0,5 sehingga galat mengecil separuh tiap langkah (butuh ~3,32 langkah per digit desimal). Bandingkan dengan Newton f(x) = 0,5(x + 4/x) menuju 2 yang memiliki f'(2) = 0 dan galat e_{n+1} ≈ e_n^2/4 (dari 0,1 ke 0,0025 ke 1,5×10^{-6}). Latihan: hitung berapa langkah agar galat e_0 = 1 turun di bawah 10^{-4} pada x_{n+1} = 0,9 x_n + 2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teorema konvergensi umum analisis numerik lanjut (orde p &gt; 2 atau metode secant penuh).</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan analisis turunan Bab 7B dengan efisiensi praktis pencarian solusi.</p>
<h4>Kesalahan umum</h4>
<p>Menyatakan dua metode sama-sama 'konvergen' tanpa membedakan laju 0,9^n vs 0,1^n vs kuadratik.</p>
</details>
<details>
<summary><h3>D. Waktu paruh dan waktu relaksasi transien</h3></summary>
<p><strong>Brief:</strong> Menerjemahkan akar stabil λ ke ukuran waktu intuitif bagi pengambil keputusan.</p>
<h4>Tujuan</h4>
<p>Menghitung waktu paruh T_{1/2} dan waktu relaksasi 95% (T_{95}) untuk sistem orde satu maupun orde dua stabil.</p>
<h4>Poin bahasan</h4>
<p>Definisi waktu paruh |λ|^{T_{1/2}} = 0,5 → T_{1/2} = ln 2 / (-ln|λ|); waktu menuju 95% keseimbangan |λ|^{T_{95}} = 0,05 → T_{95} = ln 20 / (-ln|λ|) ≈ 4,32 T_{1/2}; peran akar dominan terdekat lingkaran satuan pada orde dua.</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Waktu paruh T_{1/2} (periode); waktu relaksasi 95% T_{95} (periode); akar paling lambat meluruh λ_dom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) identifikasi |λ_dom| &lt; 1; (2) hitung -ln|λ_dom|; (3) hitung T_{1/2} = 0,6931 / (-ln|λ_dom|) dan T_{95} = 2,9957 / (-ln|λ_dom|); (4) bulatkan ke atas ke periode bulat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: jika suatu sistem ekonomi memiliki akar dominan r = 0,8, maka T_{1/2} = ln 2 / (-ln 0,8) ≈ 3,11 periode dan T_{95} = ln 20 / (-ln 0,8) ≈ 13,43 → butuh 14 periode agar guncangan mereda 95%. Latihan: hitung T_{1/2} dan T_{95} untuk sistem dengan akar dominan -0,9.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk sistem stabil asimtotik (|λ_dom| &lt; 1).</p>
<h4>Keterkaitan</h4>
<p>Memberikan ukuran waktu operasional yang bermanfaat bagi Bab 16 dan 18.</p>
<h4>Kesalahan umum</h4>
<p>Memakai akar terkecil (paling cepat mati) alih-alih akar terbesar mutlaknya (paling lambat mati) untuk menghitung waktu relaksasi.</p>
</details>
<details>
<summary><h3>E. Jebakan mengabaikan transien terlalu dini</h3></summary>
<p><strong>Brief:</strong> Memperingatkan kasus di mana suku minor tumbuh sementara (overshoot) sebelum akhirnya mati.</p>
<h4>Tujuan</h4>
<p>Menguji nilai awal beberapa langkah pada kasus akar kembar n λ^n atau akar kompleks untuk mendeteksi lonjakan transien.</p>
<h4>Poin bahasan</h4>
<p>Meski semua akar berada di dalam lingkaran satuan (|λ| &lt; 1), barisan dapat melonjak jauh melebihi x_0 sebelum meluruh menuju nol (contoh: x_n = 100 n (0,8)^n memuncak di n ≈ 4–5 pada nilai ~164 sebelum turun!).</p>
<p><strong>Sumber:</strong> Kelley &amp; Peterson (2000); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Amplitudo puncak transien M_trans = max_{n≥0} |x_n|; rasio overshoot M_trans / |x_0|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur audit transien: (1) hitung nilai x_n untuk n = 0..10 secara eksplisit; (2) catat nilai maksimumnya; (3) bila melampaui batas kapasitas fisis/anggaran meski stabil asimtotik, catat sebagai risiko transien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: barisan x_n = (1 + 2n)(0,8)^n dimulai dari x_0 = 1, tetapi naik menjadi x_1 = 2,4, x_2 = 3,2, x_3 = 3,584, x_4 = 3,686 (puncak 3,69× nilai awal!) baru kemudian turun menuju 0. Latihan: cari indeks n puncak dari x_n = n(0,75)^n.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teori pseudospektra matriks non-normal tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi analisis asimtotik Bab 15A–15D dengan kewaspadaan jangka pendek.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan sistem aman dari kelebihan kapasitas hanya karena limit n → ∞ bernilai nol.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Model diskret untuk perencanaan ekonomi dan persediaan</h2></summary>
<p><strong>Catatan:</strong> Bab terapan ini menerapkan persamaan beda linear orde satu dan dua pada masalah klasik makroekonomi dan operasional: model pengganda-akselerator Samuelson (1939), pengendalian persediaan gudang, serta pemulusan eksponensial permintaan.</p>
<details>
<summary><h3>A. Model pengganda-akselerator Samuelson (1939)</h3></summary>
<p><strong>Brief:</strong> Membangun persamaan beda linear orde dua untuk pendapatan nasional akibat interaksi konsumsi dan investasi.</p>
<h4>Tujuan</h4>
<p>Menurunkan Y_t = α(1 + β)Y_{t-1} - αβ Y_{t-2} + G_t dan menghitung pendapatan keseimbangan jangka panjang.</p>
<h4>Poin bahasan</h4>
<p>Komponen model Samuelson (1939): konsumsi C_t = α Y_{t-1} (0 &lt; α &lt; 1), investasi terinduksi I_t = β(C_t - C_{t-1}) (β &gt; 0), belanja pemerintah tetap G_t = G; keseimbangan Y* = G/(1 - α) (pengganda Keynes).</p>
<p><strong>Sumber:</strong> Samuelson (1939); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pendapatan nasional Y_t; kecenderungan mengonsumsi marjinal α (MPC); koefisien akselerator β.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Penurunan: (1) substitusi C_t dan C_{t-1} ke I_t = αβ(Y_{t-1} - Y_{t-2}); (2) masukkan ke identitas Y_t = C_t + I_t + G; (3) susun ke bentuk baku Y_t - α(1+β)Y_{t-1} + αβ Y_{t-2} = G; (4) cari Y* = G/(1-α).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk α = 0,5, β = 1, dan G = 1 diperoleh Y_t = Y_{t-1} - 0,5 Y_{t-2} + 1 (contoh klasik Tabel 1 Samuelson 1939!) dengan Y* = 2. Dari Y_0 = 0, Y_1 = 1 didapat Y_2 = 2, Y_3 = 2,5, Y_4 = 2,5, Y_5 = 2,25, Y_6 = 2,0 (osilasi teredam menuju 2!). Latihan: hitung Y_2 hingga Y_5 bila β dinaikkan menjadi 2.</p>
<h4>Batas Cakupan</h4>
<p>Model linier tertutup tanpa sektor luar negeri, suku bunga, maupun batas kapasitas penuh produksi.</p>
<h4>Keterkaitan</h4>
<p>Aplikasi langsung persamaan beda tak homogen orde dua dari Bab 4–6.</p>
<h4>Kesalahan umum</h4>
<p>Menuliskan I_t = β(Y_t - Y_{t-1}) sehingga mengubah struktur jeda waktu asli model Samuelson.</p>
</details>
<details>
<summary><h3>B. Peta wilayah rezim siklus bisnis pada bidang (α, β)</h3></summary>
<p><strong>Brief:</strong> Menerapkan segitiga kestabilan Bab 5D untuk mengklasifikasikan empat wilayah dinamik Samuelson (1939).</p>
<h4>Tujuan</h4>
<p>Membedakan wilayah monoton stabil, osilasi teredam, osilasi meledak, dan pertumbuhan eksponensial murni.</p>
<h4>Poin bahasan</h4>
<p>Dengan p = -α(1+β) dan q = αβ: syarat stabil adalah αβ &lt; 1 (batas utama antara osilasi teredam dan meledak!); batas diskriminan D = α^2(1+β)^2 - 4αβ = 0 memberi α = 4β/(1+β)^2 sebagai pemisah real vs kompleks.</p>
<p><strong>Sumber:</strong> Samuelson (1939); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat stabil αβ &lt; 1; parabola batas osilasi α = 4β/(1+β)^2; empat wilayah A, B, C, D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah klasifikasi: (1) hitung nilai αβ; (2) hitung D = α^2(1+β)^2 - 4αβ; (3) jika αβ &lt; 1 dan D &lt; 0 → osilasi teredam; (4) jika αβ &gt; 1 dan D &lt; 0 → osilasi meledak; (5) jika D ≥ 0 → monoton/eksponensial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk α = 0,5 dan β = 1: αβ = 0,5 &lt; 1 dan D = 1 - 2 = -1 &lt; 0 → wilayah osilasi teredam (r = √0,5 ≈ 0,7071). Untuk α = 0,5 dan β = 3: αβ = 1,5 &gt; 1 dan D = 4 - 6 = -2 &lt; 0 → osilasi meledak (r = √1,5 ≈ 1,2247). Latihan: tentukan nilai kritis β agar α = 0,8 tepat berada di batas osilasi stabil/tak stabil.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas modifikasi nonlinier batas atas/bawah Hicks (ceiling and floor).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan secara konkret segitiga kestabilan Bab 5D ke teori makroekonomi.</p>
<h4>Kesalahan umum</h4>
<p>Mengira selama 0 &lt; α &lt; 1 sistem selalu stabil berapa pun besarnya akselerator β.</p>
</details>
<details>
<summary><h3>C. Model pengendalian persediaan dan efek jeda pemesanan</h3></summary>
<p><strong>Brief:</strong> Memodelkan tingkat stok gudang S_t ketika pemesanan ulang baru tiba setelah jeda satu atau dua periode.</p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana aturan pengisian ulang agresif justru memicu ayunan stok (bullwhip-like oscillation).</p>
<h4>Poin bahasan</h4>
<p>Persamaan neraca stok S_{t+1} = S_t - D_t + Q_{t-L}; kebijakan pemesanan proporsional Q_t = γ(S_target - S_t); untuk jeda L = 0 didapat orde satu stabil 0 &lt; γ &lt; 2, sedangkan jeda L = 1 menghasilkan orde dua S_{t+2} - S_{t+1} + γ S_t = γ S_target - D.</p>
<p><strong>Sumber:</strong> Goldberg (1958); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Stok akhir S_t; target stok S_target; permintaan tetap D; faktor koreksi pemesanan γ &gt; 0; waktu tunggu L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Analisis: (1) susun neraca stok dengan jeda L; (2) substitusikan aturan Q_t; (3) uji segitiga kestabilan untuk menemukan batas maksimum γ sebelum stok berosilasi liar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada kasus L = 1, p = -1 dan q = γ. Syarat segitiga kestabilan Bab 5D menuntut γ &lt; 1, 1-1+γ &gt; 0 (selalu), dan 1+1+γ &gt; 0 (selalu) → batas stabil adalah 0 &lt; γ &lt; 1! Pada γ = 0,5 stok berosilasi teredam menuju target; pada γ = 1,2 stok berayun meledak. Latihan: hitung batas atas γ agar sistem tetap stabil tanpa berosilasi (D ≥ 0).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas permintaan stokastik atau model EOQ kontinu (ranah riset operasi/manajemen rantai pasok).</p>
<h4>Keterkaitan</h4>
<p>Aplikasi langsung teori kestabilan orde dua pada perencanaan logistik.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan waktu tunggu L = 1 sehingga menaikkan γ di atas 1 karena mengira model tetap stabil seperti orde satu.</p>
</details>
<details>
<summary><h3>D. Pemulusan eksponensial (exponential smoothing) sebagai persamaan beda</h3></summary>
<p><strong>Brief:</strong> Mengenali rumus prakiraan permintaan F_{t+1} = α D_t + (1 - α) F_t sebagai filter linear orde satu.</p>
<h4>Tujuan</h4>
<p>Mengekspansi bobot historis geometrik dan membandingkan trade-off antara responsivitas dan kestabilan.</p>
<h4>Poin bahasan</h4>
<p>Bentuk standar F_{t+1} = (1 - α)F_t + α D_t dengan 0 &lt; α &lt; 1; ekspansi menunjukkan rata-rata tertimbang eksponensial α ∑ (1-α)^k D_{t-k}; usia rata-rata data (1 - α)/α; kasus lonjakan mendadak (step change).</p>
<p><strong>Sumber:</strong> Goldberg (1958); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Prakiraan F_t; permintaan aktual D_t; koefisien pemulusan α in (0, 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tahapan evaluasi: (1) tetapkan α (kecil = halus/lambat; besar = responsif/peka derau); (2) hitung iteratif F_{t+1}; (3) hitung respons terhadap lompatan tetap D_t = D_baru untuk melihat kecepatan penyesuaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan F_0 = 100, α = 0,3, dan permintaan melonjak tetap ke D = 200, diperoleh F_1 = 130, F_2 = 151, F_3 = 165,7, F_4 = 175,99 (jarak tersisa selalu 0,7× sebelumnya). Latihan: bandingkan jumlah periode agar prakiraan mencapai 190 ketika α = 0,3 vs α = 0,6.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas pemulusan ganda Holt atau musiman Holt–Winters (ranah peramalan statistika).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan konsep waktu relaksasi Bab 15D ke prakiraan bisnis praktis.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap α = 0,9 selalu lebih akurat daripada α = 0,2 meski data permintaan penuh fluktuasi acak sementara.</p>
</details>
<details>
<summary><h3>E. Analisis sensitivitas kebijakan dan batasan model linear</h3></summary>
<p><strong>Brief:</strong> Menguji ketahanan kesimpulan perencanaan ketika parameter ekonomi bergeser sedikit.</p>
<h4>Tujuan</h4>
<p>Menghitung perubahan keseimbangan Y* dan margin kestabilan terhadap variasi parameter α dan β.</p>
<h4>Poin bahasan</h4>
<p>Sensitivitas ∂Y*/∂α = G/(1-α)^2 yang sangat peka saat α mendekati 1; risiko keluar dari segitiga kestabilan bila kebijakan menaikkan β mendekati 1/α; diskusi batas model linear (tidak ada kendala non-negativitas, sumber daya tak terbatas).</p>
<p><strong>Sumber:</strong> Samuelson (1939); Goldberg (1958).</p>
<h4>Definisi &amp; notasi</h4>
<p>Margin kestabilan m = 1 - αβ; elastisitas keseimbangan terhadap α.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah uji sensitivitas: (1) geser parameter utama ±10%; (2) hitung ulang keseimbangan dan akar karakteristik; (3) periksa apakah rezim perilaku berpindah (misal dari teredam ke meledak).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada α = 0,8, β = 1,1 (αβ = 0,88 stabil, Y* = 5G), kenaikan kecil β sebesar 15% menjadi 1,265 membuat αβ = 1,012 &gt; 1 sehingga rezim berubah menjadi osilasi meledak! Latihan: hitung persen perubahan Y* saat α naik 10% dari 0,8 ke 0,88.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas simulasi Monte Carlo probabilistik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi evaluasi kritis sebelum melangkah ke sistem berinteraksi dua variabel (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan satu titik parameter terbaik tanpa melaporkan seberapa dekat sistem ke batas ketidakstabilan αβ = 1.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Kopling orde satu dan dua serta pengantar sistem matriks dua tahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani persamaan beda skalar orde dua dengan sistem dua variabel orde satu berbentuk v_{n+1} = M v_n, termasuk contoh model populasi berstruktur umur dua tahap (juvenil–dewasa) ala Leslie (1945).</p>
<details>
<summary><h3>A. Mengubah persamaan beda orde dua ke sistem orde satu</h3></summary>
<p><strong>Brief:</strong> Menulis ulang persamaan skalar x_{n+2} + p x_{n+1} + q x_n = 0 sebagai sistem vektor 2×2.</p>
<h4>Tujuan</h4>
<p>Membentuk matriks pendamping (companion matrix) dan memverifikasi bahwa nilai eigennya persis sama dengan akar karakteristik.</p>
<h4>Poin bahasan</h4>
<p>Substitusi variabel keadaan y_n = x_{n+1} sehingga x_{n+1} = y_n dan y_{n+1} = -q x_n - p y_n; matriks pendamping C = [[0, 1], [-q, -p]]; polinomial karakteristik det(C - λI) = λ^2 + pλ + q = 0.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor keadaan v_n = [x_n, x_{n+1}]^T; matriks pendamping C berukuran 2×2; nilai eigen λ_1, λ_2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah konversi: (1) definisikan v_n = [x_n, y_n]^T dengan y_n = x_{n+1}; (2) susun dua persamaan orde satu; (3) baca koefisiennya ke baris matriks C; (4) cek det(C - λI) = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: x_{n+2} - 5x_{n+1} + 6x_n = 0 menjadi v_{n+1} = [[0, 1], [-6, 5]] v_n. Cek determinan: det[[-λ, 1], [-6, 5-λ]] = λ^2 - 5λ + 6 = 0 → λ = 2, 3 (identik!). Latihan: ubah x_{n+2} + 0,5 x_{n+1} - 0,25 x_n = 0 ke bentuk matriks 2×2.</p>
<h4>Batas Cakupan</h4>
<p>Hanya sampai sistem 2×2; teori matriks umum n×n berada di ranah Aljabar Linear.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan sudut pandang skalar (Bab 4–5) dengan sudut pandang vektor pada subbab 17B–17E.</p>
<h4>Kesalahan umum</h4>
<p>Menukar posisi -p dan -q di baris kedua matriks pendamping sehingga polinomial karakteristik berubah.</p>
</details>
<details>
<summary><h3>B. Model populasi dua tahap (juvenil–dewasa) Leslie</h3></summary>
<p><strong>Brief:</strong> Memodelkan populasi yang memiliki perbedaan laju sintasan dan reproduksi antara kelompok umur muda dan dewasa.</p>
<h4>Tujuan</h4>
<p>Menyusun matriks proyeksi 2×2 Leslie dan menjalankan iterasi dua hingga empat langkah.</p>
<h4>Poin bahasan</h4>
<p>Variabel J_n (juvenil) dan A_n (dewasa); persamaan J_{n+1} = F A_n dan A_{n+1} = s_1 J_n + s_2 A_n (atau hanya s_1 J_n bila dewasa mati sesudah reproduksi); matriks Leslie L = [[0, F], [s_1, s_2]]; referensi rintisan Leslie (1945).</p>
<p><strong>Sumber:</strong> Leslie (1945); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fekunditas F &gt; 0; sintasan juvenil ke dewasa s_1 in (0, 1]; sintasan dewasa s_2 in [0, 1); vektor populasi v_n = [J_n, A_n]^T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) tetapkan batasan umur kedua kelas; (2) isi baris pertama dengan kesuburan per individu; (3) isi baris kedua dengan peluang bertahan hidup; (4) kalikan L v_n berulang kali untuk proyeksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: spesies burung dengan F = 2, s_1 = 0,4, s_2 = 0,5 memberi L = [[0, 2], [0,4; 0,5]]. Dari v_0 = [10, 10]^T diperoleh v_1 = [20, 9]^T, v_2 = [18, 12,5]^T. Latihan: hitung v_3 dan rasio jumlah total populasi N_3/N_2.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas matriks Leslie berorde m &gt; 2 atau elastisitas penuh (ranah demografi ekologi lanjut).</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan sistem matriks 2×2 dari subbab 17A pada biologi populasi.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan nilai fekunditas &gt; 0 pada kelompok juvenil yang secara biologis belum matang bereproduksi.</p>
</details>
<details>
<summary><h3>C. Reduksi sistem terkopel ke persamaan orde dua tunggal</h3></summary>
<p><strong>Brief:</strong> Mengeliminasi salah satu variabel dalam sistem dua persamaan linear untuk menyelesaikannya dengan alat Bab 4–6.</p>
<h4>Tujuan</h4>
<p>Mengubah sistem x_{n+1} = ax_n + by_n, y_{n+1} = cx_n + dy_n menjadi persamaan orde dua tunggal dalam x_n.</p>
<h4>Poin bahasan</h4>
<p>Langkah eliminasi: geser persamaan pertama ke x_{n+2} = a x_{n+1} + b y_{n+1}, substitusikan y_{n+1} dan b y_n = x_{n+1} - a x_n, menghasilkan x_{n+2} - (a+d)x_{n+1} + (ad - bc)x_n = 0 (koefisien langsung terkait trace dan determinan matriks!).</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Trace tr(M) = a + d; determinan det(M) = ad - bc; syarat b ≠ 0 untuk eliminasi y_n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah cepat: (1) hitung tr(M) dan det(M); (2) tulis x_{n+2} - tr(M)x_{n+1} + det(M)x_n = 0; (3) selesaikan x_n dengan syarat awal x_0 dan x_1 = a x_0 + b y_0; (4) cari y_n dari persamaan pertama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk L = [[0, 2], [0,4; 0,5]], tr(L) = 0,5 dan det(L) = -0,8, sehingga J_{n+2} - 0,5 J_{n+1} - 0,8 J_n = 0 dengan akar λ = (0,5 ± √3,45)/2 ≈ 1,1787 dan -0,6787. Latihan: eliminasi A_n untuk mendapatkan persamaan orde dua khusus dalam A_n dan cek apakah persamaan karakteristiknya sama.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk sistem linear 2×2 berkoefisien konstan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan secara langsung struktur Bab 4–5 dengan matriks 2×2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menurunkan x_1 = a x_0 + b y_0 sebagai syarat awal kedua sebelum mencari c_1 dan c_2.</p>
</details>
<details>
<summary><h3>D. Laju pertumbuhan asimtotik dan distribusi umur stabil</h3></summary>
<p><strong>Brief:</strong> Memahami makna nilai eigen dominan λ_1 dan vektor eigen kanan pada model populasi dua tahap.</p>
<h4>Tujuan</h4>
<p>Menghitung proporsi jangka panjang juvenil vs dewasa serta memprediksi apakah populasi tumbuh (λ_1 &gt; 1) atau punah (λ_1 &lt; 1).</p>
<h4>Poin bahasan</h4>
<p>Dari contoh subbab 17C, λ_1 ≈ 1,1787 &gt; 1 (populasi tumbuh ~17,87% per periode di jangka panjang) dan |λ_2| = 0,6787 &lt; 1; vektor eigen memenuhi L w = λ_1 w memberi rasio stabil J/A = F/λ_1.</p>
<p><strong>Sumber:</strong> Leslie (1945); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai eigen dominan λ_1 &gt; 0; vektor distribusi umur stabil w = [J*, A*]^T yang dinormalisasi ke 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) cari λ_1 terbesar mutlaknya; (2) pecahkan F A* = λ_1 J* untuk perbandingan J*:A*; (3) normalisasi J*/(J*+A*) dan A*/(J*+A*) ke persentase.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan F = 2 dan λ_1 = 1,1787, rasio J/A = 2 / 1,1787 ≈ 1,6968, jadi dalam jangka panjang komposisi stabil terdiri dari ~62,9% juvenil dan ~37,1% dewasa. Latihan: hitung komposisi umur stabil jika sintasan dewasa s_2 turun menjadi 0 (populasi semelparous).</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas teorema Perron–Frobenius umum untuk matriks tak negatif besar.</p>
<h4>Keterkaitan</h4>
<p>Memperluas konsep dominansi akar Bab 5A dan Bab 15A ke sistem populasi berstruktur.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung pertumbuhan jangka panjang menggunakan rata-rata sederhana dari laju awal N_1/N_0 sebelum struktur umur sempat stabil.</p>
</details>
<details>
<summary><h3>E. Stabilitas sistem terkopel menggunakan uji trace–determinan</h3></summary>
<p><strong>Brief:</strong> Menyusun kriteria cepat kestabilan titik asal pada sistem 2×2 langsung dari tr(M) dan det(M).</p>
<h4>Tujuan</h4>
<p>Menerjemahkan segitiga kestabilan Bab 5D (p = -tr, q = det) untuk sistem matriks dua variabel.</p>
<h4>Poin bahasan</h4>
<p>Syarat perlu dan cukup kestabilan asimtotik v_n → 0 pada v_{n+1} = M v_n: |tr(M)| &lt; 1 + det(M) &lt; 2, yakni: (1) det(M) &lt; 1, (2) 1 - tr(M) + det(M) &gt; 0, (3) 1 + tr(M) + det(M) &gt; 0.</p>
<p><strong>Sumber:</strong> Elaydi (2005); Kelley &amp; Peterson (2000).</p>
<h4>Definisi &amp; notasi</h4>
<p>Trace τ = tr(M); determinan Δ_M = det(M); segitiga kestabilan di bidang (τ, Δ_M).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji cepat: (1) hitung τ = a + d dan Δ_M = ad - bc; (2) uji tiga ketidaksamaan; (3) periksa τ^2 - 4Δ_M &lt; 0 bila ingin mengetahui apakah konvergensi bersifat spiral osilatori.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk matriks pengurangan polusi dua danau M = [[0,6, 0,2], [0,1, 0,5]]: τ = 1,1 dan Δ_M = 0,30 - 0,02 = 0,28. Cek: Δ_M = 0,28 &lt; 1 (ya), 1 - 1,1 + 0,28 = 0,18 &gt; 0 (ya), 1 + 1,1 + 0,28 = 2,38 &gt; 0 (ya) → stabil asimtotik! Latihan: tentukan batas maksimum parameter k agar M = [[0,5, k], [0,4, 0,5]] tetap stabil.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku khusus sistem linear 2×2; stabilitas lokal sistem nonlinear 2×2 menggunakan Jacobian dibahas lebih lanjut di buku dinamika lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 17 dengan penyatuan penuh segitiga Bab 5D ke bahasa matriks.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan syarat ODE (tr &lt; 0 dan det &gt; 0) pada sistem matriks diskret.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus panen bergilir dan strategi kuota berkelanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab puncak ini mengintegrasikan seluruh perkakas buku—perumusan model diskret, titik tetap, kestabilan lokal, tabel iterasi teraudit, analisis sensitivitas, serta batas domain—ke dalam satu kajian kasus pengelolaan panen bergilir dua musim pada stok ikan.</p>
<details>
<summary><h3>A. Merumuskan model stok ikan dan skenario panen bergilir</h3></summary>
<p><strong>Brief:</strong> Menetapkan parameter biologis stok ikan dan membandingkan tiga skenario pemanenan: tetap, proporsional, dan bergilir (istirahat satu musim).</p>
<h4>Tujuan</h4>
<p>Menerjemahkan aturan operasi panen bergilir (buka-tutup musim) ke dalam peta komposisi dua-langkah N_{n+2} = F(N_n).</p>
<h4>Poin bahasan</h4>
<p>Model dasar Beverton–Holt N_{n+1} = 3N_n / (1 + 0,002 N_n) dengan K = 1.000 ekor; skenario S1 (panen kuota tetap Q), S2 (panen proporsional h tiap musim), S3 (panen bergilir: panen fraksi h pada musim genap, istirahat h = 0 pada musim ganjil).</p>
<p><strong>Sumber:</strong> Beverton &amp; Holt (1957); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Stok akhir musim N_n (ekor); fraksi panen h in (0, 1); kuota tetap Q (ekor/musim); peta komposisi g(N) = (1-h) f(f(N)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tahapan perumusan: (1) definisikan urutan reproduksi lalu panen; (2) tulis persamaan skenario S1, S2, dan S3; (3) nyatakan rentang domain aman N_n &gt; 0; (4) rumuskan metrik perbandingan (total hasil 2 musim, stok minimum, ketahanan terhadap kejut).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada S3 tanpa panen (h = 0) dari N_0 = 500: f(500) = 1500/2 = 750, lalu f(750) = 2250/2,5 = 900. Jika dipanen h = 0,4 di musim kedua maka N_2 = 0,6(900) = 540 dan panen 360 ekor. Latihan: hitung N_1, N_2, dan panen musim ke-2 jika N_0 = 400 dan h = 0,5.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan faktor cuaca stokastik, biaya operasional kapal, maupun struktur umur multi-kelas ikan.</p>
<h4>Keterkaitan</h4>
<p>Mensintesis pemodelan Beverton–Holt (Bab 8C) dan efek panen awal (Bab 8F).</p>
<h4>Kesalahan umum</h4>
<p>Mengira rata-rata panen per musim dari skenario bergilir S3 otomatis sama dengan panen proporsional setengahnya h/2 setiap musim.</p>
</details>
<details>
<summary><h3>B. Menghitung titik keseimbangan dan ambang keruntuhan kuota tetap (S1)</h3></summary>
<p><strong>Brief:</strong> Mencari dua titik tetap pada skenario kuota tetap dan mengidentifikasi batas panen berlebih (bifurkasi lipat/saddle-node).</p>
<h4>Tujuan</h4>
<p>Menghitung kuota maksimum lestari Q_maks dan membedakan titik tetap stabil atas dari ambang kritis bawah.</p>
<h4>Poin bahasan</h4>
<p>Persamaan N* = 3N*/(1 + 0,002 N*) - Q disusun ulang menjadi kuadratik 0,002 (N*)^2 - (2 - 0,002 Q) N* + Q = 0; syarat diskriminan ≥ 0 menentukan Q_maks = (√3 - 1)^2 / 0,002 ≈ 267,95 ekor/musim (pada N* ≈ 366 ekor).</p>
<p><strong>Sumber:</strong> Edelstein-Keshet (1988/2005); Beverton &amp; Holt (1957).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kuota tetap Q; kuota maksimum Q_maks; titik tetap atas N*_atas (stabil) dan titik tetap bawah N*_bawah (tak stabil, ambang kepunahan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) ubah persamaan keseimbangan menjadi kuadratik dalam N*; (2) hitung diskriminan D(Q) = 0 untuk mencari Q_maks; (3) pilih Q &lt; Q_maks untuk menghitung N*_atas dan N*_bawah; (4) jelaskan bahaya jika stok jatuh di bawah N*_bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada Q = 250 ekor/musim, persamaan menjadi 0,002(N*)^2 - 1,5 N* + 250 = 0 → (N*)^2 - 750 N* + 125.000 = 0 → N*_atas = 500 ekor dan N*_bawah = 250 ekor! Bila stok turun ke 240 ekor, kuota tetap 250 mendorong populasi runtuh ke nol. Latihan: hitung kedua titik tetap untuk Q = 200 ekor/musim.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan penyesuaian kuota adaptif berbasis pengamatan biomassa.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan pencarian titik tetap dan basin tarik Bab 7A &amp; 7D pada kasus krisis nyata.</p>
<h4>Kesalahan umum</h4>
<p>Hanya melaporkan satu akar positif terbesar N*_atas = 500 dan melupakan keberadaan ambang bahaya N*_bawah = 250.</p>
</details>
<details>
<summary><h3>C. Optimasi panen proporsional tahunan (S2) sebagai pembanding</h3></summary>
<p><strong>Brief:</strong> Menurunkan fraksi panen h* yang memaksimalkan hasil tangkapan lestari (MSY) pada skenario panen setiap musim.</p>
<h4>Tujuan</h4>
<p>Menghitung N*_{h*}, Y_maks, dan membandingkan kestabilannya terhadap skenario kuota tetap S1.</p>
<h4>Poin bahasan</h4>
<p>Dari Bab 8F, N*_h = 500(3(1-h) - 1) = 500(2 - 3h) dan hasil lestari Y(h) = h f(N*_h) = h N*_h / (1-h) = 500 h (2 - 3h)/(1 - h); turunan dY/dh = 0 memberi 1 - h* = √(1/3) ≈ 0,5774 → h* ≈ 42,26%, N*_{h*} ≈ 366 ekor, dan Y_maks ≈ 267,95 ekor/musim (tepat sama dengan Q_maks!).</p>
<p><strong>Sumber:</strong> Beverton &amp; Holt (1957); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fraksi panen optimal h* = 1 - 1/√3 ≈ 42,26%; stok optimal N*_{h*} ≈ 366 ekor; hasil lestari Y_maks ≈ 267,95 ekor/musim.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah optimasi: (1) nyatakan Y sebagai fungsi satu variabel h; (2) diferensialkan dY/dh = 0 pada domain (0, 2/3); (3) periksa bahwa S2 memiliki basin tarik global (tidak ada ambang runtuh N*_bawah seperti S1!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada h = 0,40 (dekat optimal), N*_h = 500(0,8) = 400 ekor dan Y = 0,4(400/0,6) ≈ 266,7 ekor/musim (99,5% dari Y_maks dengan margin aman besar!). Latihan: hitung N*_h dan Y untuk h = 0,55 dan bandingkan penurunan hasil terhadap h = 0,40.</p>
<h4>Batas Cakupan</h4>
<p>Tidak memasukkan fungsi keuntungan ekonomi yang bergantung biaya upaya tangkap (Gordon–Schaefer penuh).</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan analisis pengantar Bab 8F dan memberi tolok ukur kuantitatif untuk S3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira hasil tangkapan maksimum Y_maks pada S2 lebih besar daripada Q_maks pada S1, padahal secara matematis keduanya sama persis (bedanya terletak pada risiko keruntuhan!).</p>
</details>
<details>
<summary><h3>D. Analisis siklus dua musim pada panen bergilir (S3)</h3></summary>
<p><strong>Brief:</strong> Menghitung keseimbangan siklus period-2 dan total hasil dua musim pada kebijakan buka-tutup.</p>
<h4>Tujuan</h4>
<p>Menguji strategi panen bergilir menggunakan komposisi peta g(N) = (1 - h) f(f(N)) dan membandingkan rata-rata hasil per musim.</p>
<h4>Poin bahasan</h4>
<p>Komposisi dua langkah Beverton–Holt tanpa panen adalah f(f(N)) = 9N / (1 + 0,008 N); panen bergilir memberi titik tetap siklus N*_0 = (9(1-h) - 1) / 0,008 = 125(8 - 9h) (valid selama h &lt; 8/9 ≈ 88,9%); hasil per siklus 2 musim Y_2(h) = h N*_0 / (1-h).</p>
<p><strong>Sumber:</strong> Beverton &amp; Holt (1957); Elaydi (2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Fraksi panen musim buka h in (0, 8/9); stok awal pascapanen N*_0; hasil per musim rata-rata Y_avg(h) = Y_2(h) / 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur: (1) turunkan f(f(N)) secara aljabar; (2) terapkan faktor (1-h) pada musim panen; (3) selesaikan titik tetap g(N*_0) = N*_0; (4) hitung rata-rata panen per musim Y_avg = (1/2) h f(f(N*_0)); (5) maksimalkan dY_avg/dh = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: pada h = 2/3 (≈ 66,7%, yang akan mematikan populasi di S2!), di S3 stok pascapanen tetap lestari N*_0 = 125(8 - 6) = 250 ekor, pulih ke f(f(250)) = 750 ekor, lalu dipanen 500 ekor (rata-rata 250 ekor/musim!). Turunan optimal S3 memberi 1 - h* = 1/3 → h* = 66,7%, N*_0 = 250 ekor, Y_avg,maks = 250 ekor/musim. Latihan: verifikasi N_1 = f(250) dan N_2 = (1/3)f(N_1) = 250 secara langsung.</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan keunggulan praktis panen bergilir di lapangan seperti pemulihan habitat dan penurunan biaya operasi musim tutup.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan peta komposisi f^(2) dari Bab 10C ke evaluasi kebijakan publik.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membagi hasil panen satu siklus Y_2 = 500 ekor dengan 2 ketika membandingkannya dengan hasil per musim S2 (267,95 ekor/musim).</p>
</details>
<details>
<summary><h3>E. Tabel simulasi audit, uji kejut lingkungan, dan rekomendasi</h3></summary>
<p><strong>Brief:</strong> Menyusun tabel perbandingan menyeluruh S1 vs S2 vs S3 selama 6 musim termasuk skenario kejut penurunan stok 50%.</p>
<h4>Tujuan</h4>
<p>Mensintesis bukti numerik menjadi rekomendasi kebijakan yang jujur atas trade-off hasil vs ketahanan.</p>
<h4>Poin bahasan</h4>
<p>Simulasi 6 musim teraudit dari N_0 = 500 dan dari guncangan N_0 = 200; perbandingan S1 (Q = 250), S2 (h = 0,40), dan S3 (h = 0,60 bergilir): S1 runtuh pada kejut 200 (200 &lt; N*_bawah = 250), S2 pulih mulus ke 400 dengan hasil 266,7/musim, S3 pulih mulus dengan rata-rata ~245,6/musim dan waktu istirahat 1 musim.</p>
<p><strong>Sumber:</strong> Beverton &amp; Holt (1957); Edelstein-Keshet (1988/2005).</p>
<h4>Definisi &amp; notasi</h4>
<p>Metrik evaluasi: Y_avg (ekor/musim), stok minimum N_min, status pemulihan pascakejut (ya/tidak), kompleksitas operasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah penyusunan laporan akhir: (1) bangun tabel 6 baris dengan kolom cek untuk tiap skenario; (2) jalankan uji kejut N_0 = 200; (3) rangkum trade-off dalam satu tabel keputusan; (4) nyatakan asumsi dan batas berlakunya rekomendasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh hasil simulasi kejut N_0 = 200: pada S1 (Q=250), f(200) = 600/1,4 ≈ 428,6 → setelah panen 250 sisa 178,6 → 144,7 → 86,7 → -28,3 (punah). Pada S2 (h=0,40), f(200) ≈ 428,6 → sisa 257,1 → 305,7 → 341,5 (pulih kuat menuju 400!). Latihan: lengkapkan simulasi S3 (h=0,60) selama 4 musim dari N_0 = 200 dan tafsirkan ketahanannya.</p>
<h4>Batas Cakupan</h4>
<p>Rekomendasi hanya sah di bawah asumsi parameter Beverton–Holt tetap; data empiris lokal wajib dipakai sebelum penerapan kebijakan nyata.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penutup komprehensif seluruh Blueprint Buku 12 sekaligus jembatan ke topik analisis keandalan komponen pada Buku 13.</p>
<h4>Kesalahan umum</h4>
<p>Memilih skenario kuota tetap S1 semata-mata karena angka hasilnya tampak paling stabil tanpa menguji skenario kejut populasi.</p>
</details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Beverton, R. J. H., &amp; Holt, S. J. (1957). <em>On the Dynamics of Exploited Fish Populations</em> (Fishery Investigations Series II, Vol. 19). London: H. M. Stationery Office. (Cetak ulang: Springer, 2012, ISBN 978-94-011-2106-4).</li>
<li>Edelstein-Keshet, L. (1988/2005). <em>Mathematical Models in Biology</em> (Classics in Applied Mathematics, Vol. 46). Philadelphia: SIAM.</li>
<li>Elaydi, S. N. (2005). <em>An Introduction to Difference Equations</em> (3rd ed.). New York: Springer. ISBN 978-0-387-23059-7.</li>
<li>Ezekiel, M. (1938). The cobweb theorem. <em>The Quarterly Journal of Economics</em>, 52(2), 255–280.</li>
<li>Goldberg, S. (1958/1986). <em>Introduction to Difference Equations: With Illustrative Examples from Economics, Psychology, and Sociology</em>. New York: Wiley / Dover Publications. ISBN 978-0-486-65084-5.</li>
<li>Kelley, W. G., &amp; Peterson, A. C. (2000/2001). <em>Difference Equations: An Introduction with Applications</em> (2nd ed.). San Diego: Academic Press. ISBN 978-0-12-403330-6.</li>
<li>Leslie, P. H. (1945). On the use of matrices in certain population mathematics. <em>Biometrika</em>, 33(3), 183–212. https://doi.org/10.1093/biomet/33.3.183</li>
<li>Li, T.-Y., &amp; Yorke, J. A. (1975). Period three implies chaos. <em>The American Mathematical Monthly</em>, 82(10), 985–992. https://doi.org/10.1080/00029890.1975.11994008</li>
<li>May, R. M. (1976). Simple mathematical models with very complicated dynamics. <em>Nature</em>, 261(5560), 459–467.</li>
<li>Ricker, W. E. (1954). Stock and recruitment. <em>Journal of the Fisheries Research Board of Canada</em>, 11(5), 559–623. https://doi.org/10.1139/f54-039</li>
<li>Samuelson, P. A. (1939). Interactions between the multiplier analysis and the principle of acceleration. <em>The Review of Economics and Statistics</em>, 21(2), 75–78. https://doi.org/10.2307/1927758</li>
</ol>
