<h1>Toleransi dan Limit: Cara Mesin Mengerti Perakitan</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> Toleransi dimensi linear dan suaian (fit) berdasarkan ISO 286-1:2010 dan ISO 286-2:2010: sistem hole-basis dan shaft-basis; grade toleransi IT01-IT18; deviasi atas/bawah dan deviasi fundamental; suaian clearance, transition, dan interference; pemilihan fit untuk poros, lubang, bantalan, dan elemen transmisi; notasi gambar teknik dan ISO 2768-m; analisis tumpukan toleransi 1D (worst-case dan RSS); aturan alat ukur 1:10 dan limit gauge; serta contoh kasus terhitung. TIDAK membahas toleransi geometris GD&amp;T (milik Buku 27: GD&amp;T: Posisi, Datum, dan Profil), tidak membahas desain kekuatan poros dan tegangan Lame penuh (milik rumpun Elemen Mesin di Konstruksi dan Perancangan Mekanikal), tidak membahas ketidakpastian matematis GUM penuh (milik Buku 23), dan tidak membahas perakitan elektronik (milik bidang 04 KELISTRIKAN).</p>

<details>
<summary><h2>Bab 1: Fondasi Toleransi Dimensi dan Limit</h2></summary>
<p><em>Catatan:</em> Membangun pemahaman mengapa ukuran nominal tidak pernah tercapai sempurna dan bagaimana sistem limit ISO 286 menjaga interoperabilitas komponen.</p>
  <details>
  <summary><h3>A. Mengapa Perakitan Membutuhkan Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan variasi alami proses manufaktur terhadap kebutuhan perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran batas atas dan bawah untuk menjamin komponen dapat dirakit tanpa sortir manual.</p>
  <h4>Poin bahasan</h4><p>Variasi ukuran mesin perkakas, keausan pahat, ekspansi termal, dan konsep suku cadang mampu tukar (interchangeable).</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran nominal (N, mm) adalah acuan teoritis; batas atas (D_max/d_max); batas bawah (D_min/d_min); toleransi T = D_max - D_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan ukuran nominal N. (2) Tentukan batas atas dan bawah sesuai fungsi gerak/ikat. (3) Hitung rentang toleransi T = atas - bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah poros nominal 50 mm dibuat dengan batas 49,975 mm hingga 50,000 mm sehingga memiliki toleransi T = 0,025 mm (25 mikrometer). Latihan: jika lubang memiliki batas 50,000 mm hingga 50,030 mm, hitung toleransinya (kunci: 0,030 mm atau 30 mikrometer).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi geometris GD&T (Buku 27) atau desain kekuatan poros (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Landasan utama seluruh buku. Sumber: ISO 286-1:2010 Klausul 3.</p>
  </details>
  <details>
  <summary><h3>B. Istilah Dasar Lubang, Poros, dan Garis Nol</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fitur internal (lubang) dan eksternal (poros) menurut ISO 286.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penamaan huruf besar untuk lubang dan huruf kecil untuk poros dengan garis nol sebagai acuan deviasi.</p>
  <h4>Poin bahasan</h4><p>Fitur lubang (silinder dalam/alur), fitur poros (silinder luar/pasak), garis nol (zero line), deviasi atas/bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>ES dan EI adalah deviasi atas dan bawah lubang; es dan ei adalah deviasi atas dan bawah poros; garis nol mewakili deviasi 0 mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah fitur bersifat internal (huruf kapital) atau eksternal (huruf kecil). (2) Gambar garis nol pada nilai nominal N. (3) Plot batas atas dan bawah relatif terhadap garis nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lubang 40 H7 (+25/0 mikrometer), ES = +0,025 mm dan EI = 0 mm sehingga D_max = 40,025 mm dan D_min = 40,000 mm. Latihan: jika poros 40 g6 memiliki es = -9 mikrometer dan ei = -25 mikrometer, hitung d_max dan d_min (kunci: 39,991 mm dan 39,975 mm).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada fitur ukuran linear; tidak membahas fitur sudut atau profil bebas.</p>
  <h4>Keterkaitan</h4><p>Menjadi konvensi notasi Bab 2 hingga Bab 18. Sumber: ISO 286-1:2010 Klausul 3.1-3.2.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Deviasi dan Rentang Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi notasi ukuran plus-minus dan asimetris ke batas aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi total, ukuran maksimum, ukuran minimum, dan ukuran rata-rata secara akurat.</p>
  <h4>Poin bahasan</h4><p>Toleransi bilateral simetris (+/-), bilateral asimetris, dan unilateral (satu sisi).</p>
  <h4>Definisi &amp; notasi</h4><p>T = ES - EI (lubang) atau T = es - ei (poros); ukuran tengah M = (batas_atas + batas_bawah) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca simbol tanda positif/negatif pada deviasi. (2) Jumlahkan dengan ukuran nominal N untuk mendapat batas aktual. (3) Kurangkan batas bawah dari batas atas untuk memperoleh T.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros 25 +0,02/-0,01 mm memiliki d_max = 25,02 mm, d_min = 24,99 mm, T = 0,03 mm, dan M = 25,005 mm. Latihan: hitung T dan M untuk lubang 60 +0,04/+0,01 mm (kunci: T = 0,03 mm; M = 60,025 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akumulasi toleransi statistik RSS (lihat Bab 12).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perhitungan suaian Bab 4. Sumber: ISO 286-1:2010 Klausul 3.2.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Suhu Standar 20 Derajat Celsius</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh suhu ruang ukur terhadap akurasi ukuran linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi pemuaian termal saat benda kerja diukur di luar suhu referensi 20 derajat C.</p>
  <h4>Poin bahasan</h4><p>Suhu referensi ISO 1 yaitu 20 derajat C, koefisien muai termal baja, dan kesalahan ukur akibat suhu bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta L = alpha x L x (T - 20); alpha baja sekitar 11,5 x 10^-6 /derajat C; L dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur suhu benda kerja dan suhu alat ukur. (2) Hitung selisih suhu terhadap 20 derajat C. (3) Kalikan alpha x L x Delta T untuk mendapat koreksi panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja panjang 200 mm yang diukur pada suhu 30 derajat C (Delta T = +10 derajat C) memuai sebesar 11,5e-6 x 200 x 10 = 0,023 mm (23 mikrometer), hampir menyamai toleransi IT7. Latihan: hitung pemuaian poros aluminium (alpha = 23e-6 /derajat C) panjang 100 mm pada 25 derajat C (kunci: 0,0115 mm atau 11,5 mikrometer).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ruang metrologi atau kompensasi CMM otomatis (Buku 28).</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pembaca mengapa suhu penting sebelum membaca tabel ISO 286. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Biaya Manufaktur terhadap Ketatnya Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan grade toleransi dengan pilihan mesin dan ongkos produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lonjakan biaya pemesinan ketika toleransi dipersempit satu hingga dua tingkat IT.</p>
  <h4>Poin bahasan</h4><p>Hubungan eksponensial antara penyempitan toleransi dengan kebutuhan mesin gerinda, waktu siklus, dan tingkat scrap.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya relatif (indeks biaya), grade IT (IT5 hingga IT11), dan kemampuan proses manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi apakah fungsi perakitan benar-benar butuh IT6 atau cukup IT8. (2) Petakan kemampuan mesin yang tersedia. (3) Pilih toleransi terlonggar yang masih aman secara fungsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperketat toleransi poros dari IT9 (52 mikrometer) ke IT6 (13 mikrometer) pada diameter 30 mm memangkas toleransi menjadi 25% dan menaikkan ongkos produksi dari indeks 1,0 ke ~3,5x karena wajib proses gerinda. Latihan: jika ongkos awal Rp 40.000/unit naik 2,5x akibat spesifikasi terlalu ketat pada lot 500 unit, hitung tambahan biaya (kunci: Rp 30.000.000).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akuntansi biaya pabrik secara umum (rumpun Manajemen Operasi).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pertimbangan ekonomi pemilihan fit. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
  <details>
  <summary><h3>F. Batas Buku 26 terhadap GD&T dan Elemen Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi Buku 26 dalam seri Metrologi dan Inspeksi Teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan domain ukuran linear (ISO 286) dari toleransi geometris (ISO 1101) dan analisis kekuatan.</p>
  <h4>Poin bahasan</h4><p>Peran Buku 26 untuk ukuran & suaian, Buku 27 untuk GD&T (posisi, datum, profil), dan Buku 28 untuk CMM 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>GPS (Geometrical Product Specifications), ukuran linear (ISO 286), geometris (ISO 1101), assembly mekanik.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah masalah menyangkut jarak/diameter kawin (Buku 26). (2) Jika menyangkut kebulatan/posisi lubang, rujuk Buku 27. (3) Jika menyangkut pengukuran 3D, rujuk Buku 28.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rumah bantalan memakai 3 spesifikasi: diameter 62 H7 (Buku 26, 33,3% jumlah spec), tegak lurus bahu 0,02 mm dan posisi baut 0,1 mm (Buku 27, 66,7%). Latihan: dari 12 simbol pada gambar poros, jika 4 adalah ukuran linear dan 8 adalah GD&T, berapa persen ranah Buku 26? (kunci: 33,3%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas assembly elektronik (04 KELISTRIKAN) maupun desain poros penuh (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan memetakan transisi ke Bab 2. Sumber: ISO 286-1:2010 Klausul 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Standar ISO 286: Grade Toleransi IT</h2></summary>
<p><em>Catatan:</em> Menguraikan struktur kelas toleransi standar IT01 hingga IT18 dan cara menghitung faktor toleransi.</p>
  <details>
  <summary><h3>A. Faktor Toleransi Standar i untuk Ukuran hingga 500 mm</h3></summary>
  <p><strong>Catatan:</strong> Memahami rumus empiris ISO 286-1 untuk menghitung toleransi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor toleransi i dari rata-rata geometrik rentang ukuran nominal.</p>
  <h4>Poin bahasan</h4><p>Rumus i = 0,45 x D^(1/3) + 0,001 x D dengan D adalah rata-rata geometrik batas rentang ukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>D = akar(D1 x D2) dalam mm; i dalam mikrometer (um); berlaku untuk ukuran nominal hingga 500 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan rentang ukuran nominal (mis. 30-50 mm). (2) Hitung D = akar(D1 x D2). (3) Masukkan ke rumus i = 0,45 D^(1/3) + 0,001 D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rentang 30-50 mm, D = akar(1500) = 38,73 mm sehingga i = 0,45 x (38,73)^(1/3) + 0,001 x 38,73 = 1,522 + 0,039 = 1,561 mikrometer. Latihan: hitung D untuk rentang 50-80 mm (kunci: akar(4000) = 63,25 mm).</p>
  <h4>Batas Cakupan</h4><p>Rentang di atas 500 mm hingga 3.150 mm memakai faktor I (dibahas di Subbab 2E).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar seluruh tabel IT5-IT18 ISO 286-2. Sumber: ISO 286-1:2010 Klausul 4.1.</p>
  </details>
  <details>
  <summary><h3>B. Pengali IT5 hingga IT11 untuk Pemesinan Umum</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan faktor pengali untuk memperoleh lebar toleransi tiap grade IT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai toleransi IT6, IT7, IT8, dan IT9 dari nilai i dan membandingkannya dengan tabel ISO 286-2.</p>
  <h4>Poin bahasan</h4><p>IT5 = 7i, IT6 = 10i, IT7 = 16i, IT8 = 25i, IT9 = 40i, IT10 = 64i, IT11 = 100i.</p>
  <h4>Definisi &amp; notasi</h4><p>ITn = k_n x i (mikrometer), dengan k_n mengikuti deret bilangan pilihan Renard R5.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai i dari rentang nominal. (2) Kalikan dengan pengali grade IT yang dipilih. (3) Bulatkan sesuai aturan ISO 286-1 untuk mencocokkan nilai tabel resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rentang 30-50 mm (i = 1,561 um), IT6 = 10i = 15,61 um (dibulatkan 16 um di tabel ISO 286-2) dan IT7 = 16i = 24,98 um (dibulatkan 25 um). Latihan: hitung IT8 dan IT9 untuk i = 1,561 um sebelum pembulatan (kunci: IT8 = 39,0 um; IT9 = 62,4 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan deviasi fundamental (lihat Bab 3).</p>
  <h4>Keterkaitan</h4><p>Mempermudah verifikasi cepat angka tabel di lapangan. Sumber: ISO 286-2:2010 Tabel 1.</p>
  </details>
  <details>
  <summary><h3>C. Kelompok Penggunaan Grade IT Berdasarkan Aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan grade IT dengan fungsi alat ukur, suaian presisi, dan fabrikasi kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih grade IT yang proporsional untuk blok ukur, bantalan, kopling, dan bagian struktur.</p>
  <h4>Poin bahasan</h4><p>IT01-IT4 (alat ukur/kalibrasi), IT5-IT7 (suaian presisi), IT8-IT11 (suaian umum/longgar), IT12-IT18 (pengecoran/tempa).</p>
  <h4>Definisi &amp; notasi</h4><p>IT = International Tolerance grade; makin kecil angkanya makin sempit pita toleransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kenali fungsi komponen (kalibrasi, gerak berputar, ikat diam, atau konstruksi kasar). (2) Pilih pita grade IT yang sesuai. (3) Pastikan proses manufaktur mendukung grade tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pabrik 100 gambar mekanik, 10 komponen (10%) berupa poros presisi IT6-IT7, 65 komponen (65%) berupa lubang umum IT8-IT10, dan 25 komponen (25%) berupa bracket kasar IT12-IT14. Latihan: bila 40 fitur membutuhkan proses bubut standar (IT8-IT10) dari total 80 fitur, berapa persen yang tidak memerlukan gerinda? (kunci: 50%).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan alat ukur spesifik dibahas pada Buku 21-22.</p>
  <h4>Keterkaitan</h4><p>Menghindari over-tolerancing pada gambar teknik. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
  <details>
  <summary><h3>D. Pasangan Grade Poros dan Lubang (Aturan Satu Tingkat)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan praktis poros dibuat lebih ketat satu grade dibanding lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kombinasi klasik seperti H7/g6, H7/h6, H7/k6, dan H7/p6.</p>
  <h4>Poin bahasan</h4><p>Membubut/menggerinda diameter luar (poros) lebih mudah mencapai presisi tinggi dibanding mengebor/mereamer lubang dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi H(n)/x(n-1): lubang di grade n, poros di grade n-1 (mis. H7 dengan g6).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan grade dasar lubang (mis. H7). (2) Pilih grade poros satu tingkat lebih sempit (6). (3) Verifikasi total variasi suaian = IT_lubang + IT_poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk diameter 40 mm, pasangan H7/g6 memiliki T_lubang = 25 um dan T_poros = 16 um sehingga variasi total suaian = 41 um (lebih mudah dicapai daripada H6/g6 yang menuntut lubang 16 um). Latihan: hitung variasi total suaian pada diameter 30-50 mm untuk H8/f7 (IT8 = 39 um, IT7 = 25 um) (kunci: 64 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan torsi press-fit (lihat Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menjadi pola default pada 80% gambar perakitan industri. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Faktor Toleransi I untuk Ukuran Besar 500-3150 mm</h3></summary>
  <p><strong>Catatan:</strong> Mengenali perbedaan rumus toleransi pada komponen mesin berat berdiameter besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor toleransi I untuk diameter turbin, roda gigi besar, atau bejana.</p>
  <h4>Poin bahasan</h4><p>Rumus I = 0,004 x D + 2,1 untuk ukuran nominal 500 mm hingga 3.150 mm akibat dominasi kesalahan ukur dan termal.</p>
  <h4>Definisi &amp; notasi</h4><p>I dalam mikrometer (um); D adalah rata-rata geometrik batas rentang ukuran besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan ukuran nominal &gt; 500 mm dan &lt;= 3.150 mm. (2) Hitung D = akar(D1 x D2). (3) Masukkan ke I = 0,004 D + 2,1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rentang 500-630 mm, D = akar(315000) = 561,25 mm sehingga I = 0,004 x 561,25 + 2,1 = 4,345 um; IT7 = 16 x 4,345 = 69,5 um (dibulatkan 70 um di tabel ISO 286-2). Latihan: hitung I untuk D = 1.000 mm (kunci: 6,1 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrologi laser tracker skala besar (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman seluruh rentang ISO 286-2. Sumber: ISO 286-1:2010 Klausul 4.1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Deviasi Fundamental dan Kelas Toleransi</h2></summary>
<p><em>Catatan:</em> Mengurai arti huruf posisi pita toleransi terhadap garis nol serta cara membaca tabel deviasi ISO 286-2.</p>
  <details>
  <summary><h3>A. Arti Huruf Deviasi Fundamental Poros (a-zc)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi pita toleransi poros di bawah, menyentuh, atau di atas garis nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan poros longgar (a-g), batas nol (h), transisi (j-n), dan sesak (p-zc).</p>
  <h4>Poin bahasan</h4><p>Poros a-g memiliki es &lt; 0 (celah); poros h memiliki es = 0; poros j-n melintasi/dekat nol; poros p-zc memiliki ei &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>es = deviasi atas poros; ei = deviasi bawah poros; untuk a-h, es adalah deviasi fundamental; untuk j-zc, ei adalah deviasi fundamental.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lihat huruf kecil pada notasi poros. (2) Tentukan letak pita terhadap garis nol. (3) Gunakan huruf tersebut untuk mengambil deviasi fundamental dari tabel ISO 286-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros 50 mm, es untuk h6 = 0 um, g6 = -9 um, f7 = -25 um, sedangkan ei untuk k6 = +2 um dan p6 = +26 um. Latihan: jika poros 50 f7 memiliki es = -25 um dan IT7 = 25 um, hitung ei (kunci: ei = -25 - 25 = -50 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi ulir ISO 965.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari deviasi lubang di Subbab 3B. Sumber: ISO 286-1:2010 Klausul 4.2.</p>
  </details>
  <details>
  <summary><h3>B. Arti Huruf Deviasi Fundamental Lubang (A-ZC)</h3></summary>
  <p><strong>Catatan:</strong> Memahami simetri cermin posisi pita toleransi lubang terhadap garis nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan lubang H (EI = 0) dari lubang longgar (A-G) dan lubang sesak (P-ZC).</p>
  <h4>Poin bahasan</h4><p>Lubang A-G memiliki EI &gt; 0; lubang H memiliki EI = 0; lubang P-ZC memiliki ES &lt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>ES = deviasi atas lubang; EI = deviasi bawah lubang; hubungan dasar ES = EI + IT.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa huruf kapital pada notasi lubang. (2) Untuk H, tetapkan EI = 0 dan ES = +IT. (3) Untuk huruf lain, cari deviasi fundamental di ISO 286-2 lalu hitung pasangan deviasinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lubang 50 H7 (IT7 = 25 um), EI = 0 dan ES = +25 um. Untuk lubang 50 H8 (IT8 = 39 um), EI = 0 dan ES = +39 um. Latihan: jika lubang 50 F8 memiliki EI = +25 um dan IT8 = 39 um, hitung ES (kunci: ES = +64 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup toleransi geometris lubang (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Memudahkan pembacaan gambar hole-basis. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Simetris JS dan js</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pita toleransi simetris terhadap garis nol untuk dimensi non-kritis atau jarak pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi +/- IT/2 dari grade IT standar.</p>
  <h4>Poin bahasan</h4><p>Pada kelas JS (lubang) dan js (poros), deviasi terbagi rata di atas dan di bawah garis nol.</p>
  <h4>Definisi &amp; notasi</h4><p>ES/es = +IT/2 dan EI/ei = -IT/2 (untuk nilai IT ganjil dalam um, ISO 286 membulatkan ke bawah 0,5 um).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai IT sesuai ukuran nominal. (2) Bagi dua nilai IT tersebut. (3) Pasangkan tanda positif dan negatif secara simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 40 js6 (IT6 = 16 um), es = +8 um dan ei = -8 um. Untuk 40 js7 (IT7 = 25 um), aturan ISO membulatkan ke es = +12 um dan ei = -12 um (atau +/-12,5 um secara teoritis). Latihan: hitung es dan ei untuk 60 js8 (IT8 = 46 um) (kunci: +23 um dan -23 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak dipakai untuk suaian presisi berat yang menuntut arah celah pasti.</p>
  <h4>Keterkaitan</h4><p>Sering muncul pada jarak pusat atau panjang umum. Sumber: ISO 286-2:2010 Klausul 1.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Delta untuk Lubang K hingga N</h3></summary>
  <p><strong>Catatan:</strong> Memahami penyesuaian deviasi lubang huruf kapital dengan faktor delta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa deviasi lubang K7 tidak selalu tepat sama dengan nilai negatif poros k6.</p>
  <h4>Poin bahasan</h4><p>Pada grade IT tinggi (umumnya hingga IT8), nilai delta = IT_n - IT_(n-1) ditambahkan agar suaian pasangan tetap setara antara sistem hole-basis dan shaft-basis.</p>
  <h4>Definisi &amp; notasi</h4><p>ES_lubang = -ei_poros + Delta; dengan Delta = IT_n - IT_(n-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari ei poros dari tabel ISO 286-1. (2) Hitung Delta = IT lubang - IT poros satu tingkat di bawahnya. (3) Terapkan ES = -ei + Delta untuk mendapatkan deviasi atas lubang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rentang 30-50 mm, IT7 = 25 um dan IT6 = 16 um sehingga Delta = 25 - 16 = 9 um. Pada poros k6 (ei = +2 um), ES lubang K7 = -2 + 9 = +7 um dan EI = 7 - 25 = -18 um. Latihan: hitung Delta untuk rentang 50-80 mm bila IT7 = 30 um dan IT6 = 19 um (kunci: 11 um).</p>
  <h4>Batas Cakupan</h4><p>Untuk lubang J, K, M, N di atas IT8, aturan delta tidak lagi diterapkan.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan baca saat mengonversi shaft-basis ke hole-basis. Sumber: ISO 286-1:2010 Klausul 4.3.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Tabel ISO 286-2 Tanpa Salah Baris</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah pengecekan disiplin saat membaca batas atas/bawah dari tabel resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas eksklusif (&gt;) dan inklusif (&lt;=) pada rentang ukuran nominal.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling umum pembaca pemula adalah salah memilih baris batas tepat (mis. ukuran 50 mm masuk 30-50, bukan 50-80).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval ukuran ISO: &gt; D1 sampai &lt;= D2 (contoh: &gt; 30 hingga &lt;= 50 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek batas bawah eksklusif dan atas inklusif. (2) Pilih kolom huruf dan grade IT. (3) Konversi satuan mikrometer (um) ke milimeter (mm) dengan membagi 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Ukuran nominal tepat 50 mm wajib dibaca pada baris '&gt; 30 hingga &lt;= 50 mm' (IT7 = 25 um), bukan '&gt; 50 hingga &lt;= 80 mm' (IT7 = 30 um) yang menyebabkan selisih salah baca sebesar 5 um (+20%). Latihan: ukuran tepat 80 mm masuk baris mana? (kunci: &gt; 50 hingga &lt;= 80 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otomatisasi lookup pada perangkat lunak CAD.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat pembacaan sebelum masuk Bab 4. Sumber: ISO 286-2:2010 Tabel 2-16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tiga Jenis Suaian (Fit): Clearance, Transition, Interference</h2></summary>
<p><em>Catatan:</em> Mendefinisikan secara matematis tiga kelompok suaian mekanik dan batas ekstrem celah/sesaknya.</p>
  <details>
  <summary><h3>A. Clearance Fit (Suaian Longgar)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung celah maksimum dan minimum ketika lubang selalu lebih besar dari poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa gerak bebas atau lapisan pelumas selalu terjamin di kondisi ekstrem.</p>
  <h4>Poin bahasan</h4><p>Terjadi bila D_min &gt;= d_max sehingga celah minimum C_min &gt;= 0.</p>
  <h4>Definisi &amp; notasi</h4><p>C_max = D_max - d_min = ES - ei; C_min = D_min - d_max = EI - es.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil ES, EI lubang dan es, ei poros. (2) Hitung C_max = ES - ei. (3) Hitung C_min = EI - es dan pastikan &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 40 H7/g6: lubang (+25/0 um), poros (-9/-25 um). C_max = 25 - (-25) = +50 um dan C_min = 0 - (-9) = +9 um. Latihan: hitung C_max dan C_min untuk 40 H8/f7 dengan H8 (+39/0 um) dan f7 (-25/-50 um) (kunci: C_max = +89 um; C_min = +25 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan hidrostatik lapisan oli (Elemen Mesin).</p>
  <h4>Keterkaitan</h4><p>Dipakai pada bantalan luncur, poros geser, dan komponen mudah dibongkar. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
  <details>
  <summary><h3>B. Interference Fit (Suaian Sesak)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sesak maksimum dan minimum ketika poros selalu lebih besar dari lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ikatan permanen tanpa selip namun tidak melebihi batas luluh material hub.</p>
  <h4>Poin bahasan</h4><p>Terjadi bila d_min &gt;= D_max sehingga sesak minimum I_min &gt;= 0 (atau celah negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>I_max = d_max - D_min = es - EI; I_min = d_min - D_max = ei - ES.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil deviasi lubang dan poros. (2) Hitung I_max = es - EI. (3) Hitung I_min = ei - ES dan pastikan &gt;= 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 40 H7/p6: lubang (+25/0 um), poros (+42/+26 um). I_max = 42 - 0 = 42 um dan I_min = 26 - 25 = 1 um. Latihan: untuk 40 H7/s6 dengan s6 (+59/+43 um), hitung I_max dan I_min (kunci: I_max = 59 um; I_min = 18 um).</p>
  <h4>Batas Cakupan</h4><p>Analisis tegangan Lame untuk hub tipis dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar press-fit dan shrink-fit di Bab 8. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
  <details>
  <summary><h3>C. Transition Fit (Suaian Transisi)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis suaian yang dapat menghasilkan sedikit celah atau sedikit sesak tergantung ukuran aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran suaian transisi untuk lokasi presisi yang tetap bisa dibongkar dengan palu karet/press ringan.</p>
  <h4>Poin bahasan</h4><p>Pita lubang dan poros saling bertumpuk sehingga C_max &gt; 0 dan I_max &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>C_max = ES - ei (&gt; 0); I_max = es - EI (&gt; 0); variasi total fit = C_max + I_max = IT_lubang + IT_poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Plot kedua pita toleransi untuk memastikan saling tumpang tindih. (2) Hitung C_max = ES - ei. (3) Hitung I_max = es - EI.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 40 H7/k6: lubang (+25/0 um), poros (+18/+2 um). C_max = 25 - 2 = +23 um dan I_max = 18 - 0 = 18 um (total 41 um = 25 + 16). Latihan: untuk 40 H7/j6 dengan j6 (+11/-5 um), hitung C_max dan I_max (kunci: C_max = +30 um; I_max = 11 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk bantalan berputar bebas tanpa pelumas.</p>
  <h4>Keterkaitan</h4><p>Umum dipakai pada kopling, roda gigi, dan pasak presisi. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Variasi Fit dengan Grade Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa rentang variasi celah/sesak selalu sama dengan jumlah toleransi dua komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan identitas C_max - C_min = IT_H + IT_S untuk memeriksa ketepatan hitungan secara instan.</p>
  <h4>Poin bahasan</h4><p>Identitas pemeriksaan silang untuk clearance, interference, dan transition fit.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang fit (RF) = C_max - C_min (clearance) atau I_max - I_min (interference) atau C_max + I_max (transition) = IT_lubang + IT_poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung batas ekstrem suaian. (2) Hitung RF dari selisih kedua batas ekstrem. (3) Cocokkan dengan jumlah IT_lubang + IT_poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 H7/g6, IT7 = 25 um dan IT6 = 16 um (jumlah 41 um). Dengan C_max = 50 um dan C_min = 9 um, selisihnya tepat 50 - 9 = 41 um. Latihan: bila sebuah fit memiliki C_max = 62 um dan I_max = 18 um, berapa jumlah IT kedua komponen? (kunci: 80 um).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk toleransi kasus terburuk (worst-case), bukan statistik.</p>
  <h4>Keterkaitan</h4><p>Alat audit cepat setiap soal hitungan suaian. Sumber: ISO 286-1:2010 Klausul 5.3.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Batang Zona Toleransi untuk Visualisasi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menggambar skema zona lubang dan poros agar risiko salah tafsir hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara visual apakah pasangan bertumpuk, terpisah di atas, atau terpisah di bawah.</p>
  <h4>Poin bahasan</h4><p>Diagram batang sederhana relatif terhadap garis nol dengan skala vertikal dalam mikrometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu horizontal = komponen (lubang kiri, poros kanan); sumbu vertikal = deviasi (um) terhadap garis nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tarik garis nol horizontal. (2) Gambar kotak lubang dari EI ke ES. (3) Gambar kotak poros dari ei ke es lalu baca jarak ekstremnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak lubang 40 H7 (0 s.d. +25 um) dan poros 40 p6 (+26 s.d. +42 um) tampak terpisah jelas dengan jarak vertikal 1 um (sesak minimum) dan lebar total 42 um (sesak maksimum). Latihan: jika kotak lubang berada pada 0 s.d. +30 um dan poros pada -10 s.d. -29 um, jenis fit apa yang terbentuk dan berapa jarak celah terdekatnya? (kunci: clearance fit; C_min = 10 um).</p>
  <h4>Batas Cakupan</h4><p>Bukan gambar kerja produksi melainkan alat bantu analisis.</p>
  <h4>Keterkaitan</h4><p>Mempercepat komunikasi engineer desain dan operator bubut. Sumber: ISO 286-1:2010 Lampiran A.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sistem Hole-Basis vs Shaft-Basis</h2></summary>
<p><em>Catatan:</em> Membandingkan dua sistem pembentukan suaian dan menentukan kapan masing-masing paling hemat biaya.</p>
  <details>
  <summary><h3>A. Prinsip Sistem Hole-Basis (Basis Lubang H)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan 90% industri memilih lubang H sebagai acuan tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu alat potong standar (reamer/bor) untuk berbagai jenis suaian hanya dengan memvariasikan poros.</p>
  <h4>Poin bahasan</h4><p>Pada sistem hole-basis, EI lubang selalu 0 (huruf H), lalu jenis suaian diatur lewat huruf poros (f, g, h, k, n, p, s).</p>
  <h4>Definisi &amp; notasi</h4><p>Hole-basis: H7/g6 (clearance), H7/k6 (transition), H7/p6 (interference).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan lubang pada H7 atau H8 sesuai reamer standar. (2) Sesuaikan diameter poros dengan bubut/gerinda untuk mendapat celah atau sesak. (3) Gunakan satu set alat ukur lubang (plug gauge H7).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pabrik dengan 5 jenis suaian pada diameter 25 mm hanya membutuhkan 1 reamer 25 H7 (Rp 1,5 jt) dibanding 5 reamer berbeda jika memakai shaft-basis (Rp 7,5 jt, hemat Rp 6 jt). Latihan: bila 1 set reamer + go/no-go gauge bernilai Rp 4 jt per ukuran lubang, berapa penghematan jika 4 jenis fit memakai 1 lubang H7? (kunci: Rp 12 jt).</p>
  <h4>Batas Cakupan</h4><p>Tidak selalu optimal bila poros berupa batang baja tarik jadi (cold-drawn).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar default untuk gambar perakitan mesin. Sumber: ISO 286-1:2010 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Sistem Shaft-Basis (Basis Poros h)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali skenario teknis ketika poros h tetap lebih ekonomis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah deviasi lubang ketika satu poros panjang dipakai banyak komponen sekaligus.</p>
  <h4>Poin bahasan</h4><p>Pada sistem shaft-basis, es poros selalu 0 (huruf h), lalu jenis suaian diatur lewat huruf lubang (F, G, H, K, P).</p>
  <h4>Definisi &amp; notasi</h4><p>Shaft-basis: F8/h7 (clearance), K7/h6 (transition), P7/h6 (interference).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan poros standar h6/h9 sepanjang unit. (2) Sesuaikan lubang komponen yang dipasang pada poros tersebut (bushing, hub, pulley). (3) Verifikasi fungsi tiap titik pasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah poros utama konveyor panjang 3 meter berbahan cold-drawn 40 h9 memegang 2 bantalan (H7/h9), 1 kopling (K7/h9), dan 1 sprocket (P7/h9) tanpa perlu pembubutan bertingkat pada poros. Latihan: jika 1 poros h9 menopang 3 komponen dengan kebutuhan fit berbeda, berapa macam alat potong lubang yang dibutuhkan? (kunci: 3 macam sesuai F/H/K/P).</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk rumah mesin tunggal yang membutuhkan banyak reamer khusus.</p>
  <h4>Keterkaitan</h4><p>Komplementer dengan hole-basis pada transmisi poros panjang. Sumber: ISO 286-1:2010 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Pasangan Hole-Basis ke Shaft-Basis Setara</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan pasangan H7/g6 menjadi G7/h6 tanpa mengubah nilai celah/sesak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan prinsip kesetaraan celah dan aturan delta bila ada pada grade presisi.</p>
  <h4>Poin bahasan</h4><p>Untuk huruf a-h, G7/h6 menghasilkan celah ekstrem yang persis sama dengan H7/g6.</p>
  <h4>Definisi &amp; notasi</h4><p>H7/g6 <-> G7/h6; H8/f7 <-> F8/h7; H7/h6 <-> H7/h6.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pertahankan angka grade IT lubang dan poros. (2) Pindahkan huruf deviasi fundamental dari poros ke lubang dalam huruf kapital. (3) Cek apakah aturan delta berlaku untuk kelas J-N.</p>
  <h4>Contoh &amp; latihan</h4><p>Diameter 40 H7/g6 memberi C_max = 50 um dan C_min = 9 um; padanannya 40 G7/h6 (G7: +34/+9 um; h6: 0/-16 um) juga memberi C_max = 34 - (-16) = 50 um dan C_min = 9 - 0 = 9 um. Latihan: hitung C_max dan C_min untuk 40 F8/h7 bila F8 (+64/+25 um) dan h7 (0/-25 um) (kunci: +89 um dan +25 um, identik dengan H8/f7).</p>
  <h4>Batas Cakupan</h4><p>Pastikan mengecek tabel ISO 286-2 untuk kelas transisi/sesak karena faktor delta.</p>
  <h4>Keterkaitan</h4><p>Berguna saat pabrik mengubah desain demi ketersediaan batang h standar. Sumber: ISO 286-1:2010 Klausul 5.3.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Ekonomi Memilih Sistem Fit</h3></summary>
  <p><strong>Catatan:</strong> Membuat keputusan berbasis total biaya perkakas, waktu setup, dan volume produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya reamer tambahan terhadap biaya pemesinan bertingkat poros.</p>
  <h4>Poin bahasan</h4><p>Pada volume rendah (&lt; 20 unit) atau poros bertingkat, hole-basis menang; pada poros panjang seragam, shaft-basis menang.</p>
  <h4>Definisi &amp; notasi</h4><p>Break-even volume (Q_BEP) = Biaya_reamer_ekstra / Hemat_mesin_per_poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung selisih biaya perkakas lubang. (2) Hitung penghematan waktu bubut poros per unit. (3) Bagi kedua angka untuk menentukan titik impas jumlah produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tambahan reamer shaft-basis Rp 5 jt tetapi menghemat Rp 50 rb/unit pada poros seragam, titik impas Q_BEP = 5.000.000 / 50.000 = 100 unit. Latihan: jika biaya reamer ekstra Rp 6 jt dan hemat bubut Rp 75 rb/unit, hitung Q_BEP (kunci: 80 unit).</p>
  <h4>Batas Cakupan</h4><p>Tidak termasuk biaya desain ulang gambar lama.</p>
  <h4>Keterkaitan</h4><p>Membantu insinyur manufaktur berdialog dengan tim desain. Sumber: ISO 286-1:2010 Klausul 5.1.</p>
  </details>
  <details>
  <summary><h3>E. Audit Konsistensi Sistem Fit dalam Satu Gambar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pencampuran hole-basis dan shaft-basis tanpa alasan teknis pada satu assembly.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa seluruh tabel ukuran kawin pada gambar perakitan sebelum rilis produksi.</p>
  <h4>Poin bahasan</h4><p>Pencampuran acak meningkatkan jumlah gauge yang harus dikalibrasi di ruang kualitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konsistensi sistem (%) = (jumlah fit sistem utama / total fit gambar) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Inventaris semua pasangan fit pada gambar. (2) Tandai mana yang hole-basis dan mana yang shaft-basis. (3) Tinjau ulang setiap pengecualian shaft-basis untuk memastikan alasan fungsionalnya kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gearbox memiliki 12 pasangan fit: 10 hole-basis (H7/g6, H7/k6, H7/p6) dan 2 shaft-basis pada poros bantalan komersial; rasio konsistensi 83,3% dapat dibenarkan karena standar bantalan. Latihan: bila 14 dari 20 pasangan fit memakai hole-basis tanpa alasan khusus untuk 6 sisanya, hitung persen konsistensi awal (kunci: 70%).</p>
  <h4>Batas Cakupan</h4><p>Bantalan gelinding komersial memiliki aturan khusus (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4><p>Menutup blok konsep sistem basis. Sumber: ISO 286-1:2010 Klausul 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemilihan Suaian Pilihan (Preferred Fits) ISO</h2></summary>
<p><em>Catatan:</em> Menguasai daftar pendek suaian yang paling sering dipakai di industri agar tidak membingungkan bengkel.</p>
  <details>
  <summary><h3>A. Kelompok Suaian Longgar Pilihan (H11/c11, H9/d9, H8/f7, H7/g6)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi tiap tingkat kelonggaran mulai dari gerak kasar hingga geser presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kode fit yang pas untuk engsel, bantalan luncur, dan spindle sliding.</p>
  <h4>Poin bahasan</h4><p>H11/c11 (longgar sekali), H9/d9 (running bebas), H8/f7 (running presisi), H7/g6 (sliding pas tanpa goyang terasa).</p>
  <h4>Definisi &amp; notasi</h4><p>C_min naik berurutan dari g6 ke f7, d9, dan c11.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah komponen berputar cepat, bergeser lambat, atau terpapar debu/panas. (2) Pilih kode preferred fit terdekat. (3) Verifikasi celah minimum cukup untuk lapisan oli atau ekspansi termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter 40 mm, C_min berturut-turut: H7/g6 = 9 um, H8/f7 = 25 um, H9/d9 = 80 um, H11/c11 = 120 um (lebih dari 13x lebih longgar dibanding g6). Latihan: hitung perbandingan C_min antara H9/d9 (80 um) dan H8/f7 (25 um) (kunci: 3,2x lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Celah ekstrem untuk lingkungan suhu tinggi (&gt; 150 derajat C) perlu koreksi termal (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat pemilihan clearance fit. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Suaian Pas (Locational Clearance) H7/h6</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan H7/h6 untuk komponen yang harus tepat posisi namun bisa dilepas dengan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan H7/h6 dari H7/g6 pada aplikasi spigot, pen penepat, dan rumah tutup.</p>
  <h4>Poin bahasan</h4><p>Pada H7/h6, C_min = 0 um tepat pada batas teoritis tanpa kelonggaran tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>H7 (+IT7/0) dan h6 (0/-IT6) -> C_min = 0; C_max = IT7 + IT6.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan tidak diperlukan gerak putar kontinu berkecepatan tinggi. (2) Terapkan H7/h6 untuk pemusatan manual. (3) Jamin kebersihan permukaan agar tidak macet saat perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter 50 mm, H7/h6 memiliki C_min = 0 um dan C_max = 25 + 16 = 41 um (lebih rapat 9 um dibanding H7/g6). Latihan: hitung C_max untuk 30 H7/h6 bila IT7 = 21 um dan IT6 = 13 um (kunci: 34 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak disarankan untuk poros berputar cepat tanpa celah oli.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai pada flensa kopling dan register motor. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>C. Kelompok Suaian Transisi Pilihan (H7/k6 dan H7/n6)</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara lokasi ringan (k6) dan lokasi rapat (n6) pada komponen berbeban torsi dengan pasak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang celah vs sesak untuk pemasangan dengan palu lunak atau press ringan.</p>
  <h4>Poin bahasan</h4><p>H7/k6 hampir seimbang celah/sesak ringan; H7/n6 condong lebih sering sesak sedang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada transisi, rata-rata fit = (C_max - I_max) / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi apakah hub sering dibongkar untuk perawatan rutin. (2) Pilih H7/k6 untuk bongkar-pasang berkala dan H7/n6 untuk ikatan semi-permanen. (3) Lengkapi dengan pasak jika menyalurkan torsi besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter 40 mm, H7/k6 memiliki C_max = 23 um, I_max = 18 um (rata-rata +2,5 um celah); H7/n6 (n6: +33/+17 um) memiliki C_max = 8 um, I_max = 33 um (rata-rata -12,5 um sesak). Latihan: hitung rata-rata fit 50 H7/k6 bila C_max = 23 um dan I_max = 18 um (kunci: +2,5 um celah).</p>
  <h4>Batas Cakupan</h4><p>Tidak cukup kuat menyalurkan torsi penuh tanpa pasak.</p>
  <h4>Keterkaitan</h4><p>Dasar pemasangan gear, pulley, dan hub kopling. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Kelompok Suaian Sesak Pilihan (H7/p6, H7/s6, H7/u6)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tingkat sesak press-fit, shrink-fit sedang, dan force-fit berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari retak hub akibat pemilihan H7/u6 pada besi cor getas.</p>
  <h4>Poin bahasan</h4><p>H7/p6 (press-fit standar baja), H7/s6 (medium drive/shrink-fit), H7/u6 (force-fit berat untuk hub tebal baja).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio sesak relatif = I_max / D (dalam mm/mm atau per mil).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek ketebalan dan keuletan material hub (baja vs besi cor/aluminium). (2) Pilih p6 untuk baja sedang atau s6/u6 untuk beban berat. (3) Pastikan rasio I_max/D tidak melampaui batas luluh material.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk diameter 40 mm, I_max H7/p6 = 42 um (1,05 per mil), sedangkan H7/s6 = 59 um (1,48 per mil) dan H7/u6 (u6: +76/+60 um) = 76 um (1,90 per mil). Latihan: hitung rasio sesak per mil untuk I_max = 50 um pada diameter 50 mm (kunci: 1,0 per mil).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan radial/tangensial lengkap dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori deviasi ke metode perakitan Bab 8. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi Daftar Pendek Fit Perusahaan</h3></summary>
  <p><strong>Catatan:</strong> Memangkas variasi simbol toleransi internal guna menghemat stok reamer dan gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan 10 suaian pilihan internal pabrik.</p>
  <h4>Poin bahasan</h4><p>Sebanyak 10 kombinasi hole-basis sudah cukup melayani sekitar 90% kebutuhan desain mekanik umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi stok perkakas (%) = (lama - baru) / lama x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rekap seluruh simbol fit pada 100 gambar terbaru. (2) Pertahankan 10 kombinasi terpopuler. (3) Wajibkan persetujuan kepala desain untuk simbol di luar daftar pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Memangkas variasi fit dari 28 simbol menjadi 10 simbol standar menurunkan kebutuhan pengadaan plug/ring gauge baru sebesar 64,3% (dari 56 buah menjadi 20 buah). Latihan: jika tiap gauge butuh biaya kalibrasi Rp 400 rb/tahun, berapa penghematan tahunan akibat pemangkasan 36 gauge? (kunci: Rp 14,4 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk kontrak OEM yang mengunci spesifikasi sendiri.</p>
  <h4>Keterkaitan</h4><p>Praktik langsung efisiensi manajemen manufaktur. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Notasi Gambar Teknik dan Aturan Penulisan</h2></summary>
<p><em>Catatan:</em> Menjamin instruksi toleransi pada gambar kerja terbaca tanpa tafsir ganda oleh operator mesin dan inspektor.</p>
  <details>
  <summary><h3>A. Tiga Bentuk Penulisan Toleransi pada Gambar</h3></summary>
  <p><strong>Catatan:</strong> Menulis kode simbol ISO, nilai deviasi numerik, dan kombinasi keduanya secara baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih format notasi terbaik sesuai jenis bengkel (internal ISO vs vendor umum).</p>
  <h4>Poin bahasan</h4><p>Format 1: simbol saja (40 H7); Format 2: angka batas/deviasi saja (40 +0,025/0); Format 3: simbol + angka dalam kurung.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan penulisan ISO 286-1: ES/es selalu di atas EI/ei.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cantumkan ukuran nominal diikuti kode huruf dan angka grade. (2) Tambahkan deviasi numerik dalam tanda kurung untuk mempercepat pembacaan operator bubut. (3) Pastikan jumlah desimal konsisten (mis. 0,025 bukan 0,0250 kecuali disengaja).</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis 'dia. 40 H7 (+0,025 / 0)' memangkas waktu pencarian tabel operator rata-rata 3 menit per fitur; pada 40 fitur sehari menghemat 120 menit (2 jam/hari). Latihan: konversikan 50 g6 (-9/-25 um) ke format batas maksimum dan minimum dalam mm (kunci: 49,991 mm dan 49,975 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas notasi fitur datum dan frame GD&T (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Standar komunikasi langsung ke lantai produksi. Sumber: ISO 286-1:2010 Klausul 4.2.</p>
  </details>
  <details>
  <summary><h3>B. Notasi Pasangan Fit pada Gambar Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan simbol lubang dan poros berdampingan secara benar pada assembly drawing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan garis miring atau pecahan horizontal tanpa terbalik.</p>
  <h4>Poin bahasan</h4><p>Penulisan baku assembly: ukuran nominal diikuti simbol lubang di atas/kiri dan simbol poros di bawah/kanan (mis. 40 H7/g6).</p>
  <h4>Definisi &amp; notasi</h4><p>Lubang selalu pembilang (atas/kiri); poros selalu penyebut (bawah/kanan).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis simbol diameter dan ukuran nominal. (2) Tulis simbol lubang terlebih dahulu. (3) Pisahkan dengan garis miring atau garis datar sebelum simbol poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 gambar rakitan yang diaudit, 3 gambar terbalik menulis '40 g6/H7' (tingkat kesalahan 15%) yang berpotensi membingungkan kontraktor saat memeriksa stok reamer. Latihan: perbaiki notasi terbalik '60 k6/H7' dan sebutkan jenis fit-nya (kunci: 60 H7/k6, suaian transisi).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk assembly drawing; detail part drawing cukup menulis fitur miliknya.</p>
  <h4>Keterkaitan</h4><p>Mencegah miskomunikasi antar-departemen. Sumber: ISO 286-1:2010 Klausul 4.2.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Umum (General Tolerances) ISO 2768-m</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kepadatan gambar dengan menyerahkan dimensi non-kritis ke toleransi umum blok judul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca batas penyimpangan ISO 2768 kelas f, m, c, dan v sesuai rentang panjang.</p>
  <h4>Poin bahasan</h4><p>Dimensi tanpa toleransi eksplisit otomatis mengikuti blok judul (umumnya ISO 2768-mK).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh ISO 2768-m: &gt;6-30 mm (+/-0,2 mm); &gt;30-120 mm (+/-0,3 mm); &gt;120-400 mm (+/-0,5 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis toleransi spesifik hanya pada fitur kawin/fungsional. (2) Cantumkan 'ISO 2768-m' di blok judul gambar. (3) Latih operator memeriksa blok judul sebelum memotong benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat dengan 30 dimensi linear, hanya 6 dimensi kawin (20%) yang diberi simbol ISO 286 sedangkan 24 dimensi bebas (80%) mengikuti ISO 2768-m sehingga gambar bersih dan cepat diperiksa. Latihan: untuk panjang 80 mm tanpa toleransi khusus pada gambar ISO 2768-m, berapa batas minimum dan maksimumnya? (kunci: 79,7 mm dan 80,3 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi sudut atau ketegaklurusan ISO 2768 bagian K/L.</p>
  <h4>Keterkaitan</h4><p>Membuat gambar produksi rapi dan hemat biaya. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Over-Dimensioning dan Dimensi Ganda</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap fitur hanya memiliki satu rujukan toleransi agar tidak terjadi konflik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi rantai dimensi tertutup yang menimbulkan ketidakpastian batas.</p>
  <h4>Poin bahasan</h4><p>Over-dimensioning memaksa inspektor menebak batas mana yang harus ditaati saat pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi referensi (dalam tanda kurung) bersifat informatif dan tidak diukur sebagai kriteria lulus/gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah dimensi pada setiap sumbu. (2) Hapus atau beri kurung pada dimensi penutup rantai. (3) Sisakan dimensi fungsional paling kritis tanpa kurung.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah poros bertingkat dengan panjang total 100 +/-0,2 mm dan 3 segmen @33,3 +/-0,1 mm menciptakan konflik tumpukan +/-0,3 mm vs +/-0,2 mm (kelebihan 0,1 mm). Solusi: jadikan 1 segmen atau total sebagai dimensi referensi dalam kurung. Latihan: bila 4 segmen masing-masing +/-0,15 mm dijumlahkan, berapa total tumpukan worst-case? (kunci: +/-0,60 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis rantai dimensi 2D/3D penuh dibahas dalam Buku 27.</p>
  <h4>Keterkaitan</h4><p>Mencegah sengketa penerimaan barang dengan supplier. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Pra-Rilis Gambar Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit singkat 5 poin sebelum gambar turun ke bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keutuhan simbol, satuan, desimal, blok judul, dan suhu acuan.</p>
  <h4>Poin bahasan</h4><p>Audit 5 menit sebelum rilis menekan revisi gambar (ECN) akibat salah ketik deviasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat cacat gambar = (jumlah temuan audit / total gambar) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek pasangan huruf besar/kecil. (2) Cek konsistensi satuan mm. (3) Verifikasi seluruh fitur kawin punya notasi eksplisit dan dimensi bebas tunduk ke ISO 2768.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit pada 40 gambar baru menemukan 4 gambar lupa menulis satuan deviasi (0,025 tertulis 25) sehingga menyelamatkan potensi 4 kali scrap material senilai Rp 8 jt. Latihan: jika 3 dari 25 gambar lolos dengan kesalahan notasi, hitung tingkat kualitas rilis pertama (First Pass Yield) gambar (kunci: 22/25 x 100% = 88%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alur persetujuan PLM/PDM perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok notasi gambar. Sumber: ISO 286-1:2010 Klausul 4.2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perakitan Suaian Sesak (Press-Fit dan Shrink-Fit)</h2></summary>
<p><em>Catatan:</em> Menghitung gaya tekan, perbedaan suhu perakitan, dan menjaga keamanan proses assembling.</p>
  <details>
  <summary><h3>A. Prinsip Gaya Tekan pada Press-Fit Mekanik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi gaya perakitan untuk memilih kapasitas mesin pres hidraulik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan nilai sesak I, koefisien gesek mu, dan geometri kontak dengan gaya F.</p>
  <h4>Poin bahasan</h4><p>Gaya tekan meningkat sebanding dengan besar sesak, panjang kontak, dan kekasaran permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>F = mu x p x pi x d x L (N); p = tekanan kontak (MPa), mu ~0,12-0,15 untuk baja kering/sedikit oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan nilai I_max dari ISO 286-2. (2) Hitung tekanan kontak p. (3) Kalikan dengan luas kontak pi x d x L dan koefisien gesek mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros d = 40 mm, L = 50 mm, p = 60 MPa, dan mu = 0,15, luas kontak = pi x 40 x 50 = 6.283 mm^2 sehingga gaya tekan F = 0,15 x 60 x 6.283 = 56.549 N (~56,5 kN atau 5,8 ton). Latihan: jika L diperpanjang menjadi 75 mm pada tekanan dan gesek sama, hitung gaya tekan F (kunci: 84,8 kN).</p>
  <h4>Batas Cakupan</h4><p>Penurunan rumus tekanan kontak Lame dibahas pada Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan kapasitas mesin pres di lantai perakitan. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Suhu Pemanasan Hub untuk Shrink-Fit</h3></summary>
  <p><strong>Catatan:</strong> Menentukan suhu minimum pemanasan lubang agar komponen masuk tanpa gaya tekan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Delta T pemanasan hub berdasarkan sesak maksimum I_max ditambah celah pasang.</p>
  <h4>Poin bahasan</h4><p>Shrink-fit mencegah goresan (galling) permukaan saat pemasangan bantalan atau hub besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta T = (I_max + C_pasang) / (alpha x d); alpha baja ~11,5 x 10^-6 /derajat C.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung I_max dari pasangan fit. (2) Tambahkan celah pasang aman (mis. 0,03-0,05 mm). (3) Bagi dengan (alpha x d) untuk memperoleh kenaikan suhu Delta T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk hub baja d = 50 mm dengan I_max = 0,050 mm dan celah pasang 0,040 mm (total 0,090 mm), Delta T = 0,090 / (11,5e-6 x 50) = 156,5 derajat C; pada suhu ruang 25 derajat C maka hub dipanaskan ke 181,5 derajat C. Latihan: hitung Delta T jika I_max + C_pasang = 0,069 mm pada d = 60 mm (kunci: 100 derajat C).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan batas pemanasan maksimum bantalan (~110-120 derajat C agar seal/grease tidak rusak).</p>
  <h4>Keterkaitan</h4><p>Alternatif aman bagi press-fit beban tinggi. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>C. Pendinginan Poros (Cryogenic/Cold-Fit)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan nitrogen cair atau dry ice saat hub terlalu besar atau peka panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar penyusutan diameter poros saat didinginkan hingga -78 derajat C atau -196 derajat C.</p>
  <h4>Poin bahasan</h4><p>Cold-fit sangat berguna untuk memasukkan bushing atau liner silinder tipis ke dalam blok besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta d = alpha x d x (T_ruang - T_dingin) dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan T_dingin media (dry ice -78 derajat C atau N2 cair -196 derajat C). (2) Hitung selisih suhu terhadap suhu ruang. (3) Pastikan penyusutan melebihi I_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing baja d = 80 mm yang didinginkan dari 25 derajat C ke -78 derajat C (Delta T = 103 derajat C) menyusut sebesar 11,5e-6 x 80 x 103 = 0,095 mm (95 um), cukup untuk menutup I_max 60 um plus celah pasang 35 um. Latihan: hitung penyusutan poros baja d = 100 mm jika didinginkan sebesar Delta T = 120 derajat C (kunci: 0,138 mm).</p>
  <h4>Batas Cakupan</h4><p>Prosedur K3 penanganan cairan kriogenik dibahas di rumpun K3.</p>
  <h4>Keterkaitan</h4><p>Pelengkap teknik shrink-fit di bengkel perawatan berat. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Kekasaran Permukaan terhadap Hilangnya Sesak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan sesak efektif akibat perataan puncak kekasaran saat dirakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi selisih sesak desain terhadap sesak efektif pasca-press-fit.</p>
  <h4>Poin bahasan</h4><p>Puncak kekasaran Ra/Rz tergerus saat penekanan sehingga mengurangi ketebalan efektif material sekitar 1,2 x (Rz_lubang + Rz_poros).</p>
  <h4>Definisi &amp; notasi</h4><p>I_hilang ~ 0,6 x (Rz_1 + Rz_2) sampai 1,2 x (Rz_1 + Rz_2); I_efektif = I_desain - I_hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca nilai kekasaran Rz kedua permukaan kawin. (2) Hitung kehilangan sesak perkiraan. (3) Kurangkan dari I_min desain untuk memastikan sambungan tetap mengikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika I_min desain 20 um dan permukaan kasar memiliki Rz_1 = Rz_2 = 6 um (faktor 0,6), maka I_hilang = 0,6 x 12 = 7,2 um sehingga I_efektif tinggal 12,8 um (-36% kekuatan ikat). Latihan: hitung I_efektif bila I_min = 35 um dan I_hilang = 10 um (kunci: 25 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran kekasaran stylus/profilometer (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa gambar fit presisi selalu disertai batas Ra. Sumber: ISO 286-2:2010 Pendahuluan.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Chamfer dan Alignment Saat Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan permukaan lubang dan miringnya poros pada langkah tekan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut chamfer pengarah yang aman pada ujung poros dan lubang.</p>
  <h4>Poin bahasan</h4><p>Chamfer 15-30 derajat memandu poros masuk konsentris dan memangkas lonjakan gaya awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar chamfer minimum c (mm) umumnya 1,5-2,0 mm untuk diameter 30-80 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan ujung poros dan lubang diberi chamfer pengarah halus. (2) Oleskan pelumas tipis perakitan bila diizinkan desain. (3) Pantau kurva gaya-vs-posisi untuk mendeteksi macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan chamfer 15 derajat memangkas insiden komponen macet/baret dari 4 kasus per 50 rakitan (8%) menjadi 0 kasus (0%), menyelamatkan 4 hub senilai total Rp 6 jt. Latihan: jika dari 80 perakitan tanpa chamfer terdapat 6 baret dan tiap unit rugi Rp 800 rb, berapa total kerugian? (kunci: Rp 4,8 jt).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otomasi robot perakitan.</p>
  <h4>Keterkaitan</h4><p>Penutup praktis keselamatan perakitan sesak. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Suaian Khusus untuk Bantalan Gelinding</h2></summary>
<p><em>Catatan:</em> Menerapkan aturan pemilihan toleransi rumah dan poros bantalan berdasarkan arah beban berputar.</p>
  <details>
  <summary><h3>A. Pengaruh Arah Beban (Rotating vs Stationary Load)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan cincin mana yang wajib diberi suaian sesak agar tidak terjadi creep/berputar di dudukannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan beban putar (rotating load) dari beban diam (stationary load).</p>
  <h4>Poin bahasan</h4><p>Cincin yang menerima beban putar wajib dipasang sesak (interference/transition); cincin beban diam dipasang longgar agar mudah bergeser aksial.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban putar cincin dalam -> poros k5/m5/m6; rumah H7/J7.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah poros atau rumah yang berputar relatif terhadap arah beban radial. (2) Beri sesak pada cincin berbeban putar. (3) Beri celah ringan pada cincin berbeban diam.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor listrik 40 mm dengan beban radial diam dan poros berputar memberi beban putar pada cincin dalam sehingga memakai poros k5 (+11/+2 um) dan rumah H7 (+25/0 um). Latihan: jika 1 unit memiliki 2 bantalan dan 1 sisi dipakai sebagai sisi bebas (floating) untuk ekspansi termal, jenis fit rumah apa yang dipilih? (kunci: clearance/sliding seperti H7 atau G7).</p>
  <h4>Batas Cakupan</h4><p>Desain umur L10 bantalan dibahas pada rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Aplikasi industri paling sering dari ISO 286. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Sisi Tetap (Locating) vs Sisi Bebas (Non-Locating)</h3></summary>
  <p><strong>Catatan:</strong> Mengakomodasi pemuaian termal poros baja agar bantalan tidak terjepit aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perpanjangan aksial poros di antara dua bantalan akibat beda suhu operasi.</p>
  <h4>Poin bahasan</h4><p>Jika kedua rumah bantalan dijepit mati, pemuaian poros memicu gaya aksial besar yang merusak bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta L = alpha x L_bantalan x Delta T.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan 1 bantalan sebagai sisi tetap (axial locating). (2) Biarkan bantalan pasangan sebagai sisi bebas (geser di rumah). (3) Hitung kebutuhan gerak aksial minimum = Delta L + margin.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja dengan jarak bantalan 800 mm yang memanas 40 derajat C lebih tinggi dari casing memuai sebesar 11,5e-6 x 800 x 40 = 0,368 mm. Latihan: hitung pemuaian bila jarak bantalan 500 mm dan beda suhu 30 derajat C (kunci: 0,1725 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyejajaran poros laser (Buku 29).</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan prematur akibat salah toleransi rumah. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan Celah Dalam Bantalan Akibat Press-Fit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berkurangnya radial internal clearance (RIC) saat cincin dalam ditekan ke poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sisa celah operasi tetap positif setelah memperhitungkan sesak dan suhu.</p>
  <h4>Poin bahasan</h4><p>Sekitar 70-80% nilai sesak poros berpindah menjadi pengembangan diameter lintasan dalam bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta RIC_fit ~ 0,75 x I_efektif (untuk poros pejal baja).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan RIC awal bantalan (CN, C3, C4). (2) Hitung pengurangan akibat fit (0,75 x I_max). (3) Pastikan sisa RIC &gt; 0 setelah dikurangi efek panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan 6308 dengan RIC awal 30 um yang dipasang sesak dengan I_max = 20 um kehilangan 0,75 x 20 = 15 um, menyisakan celah 15 um sebelum faktor panas. Latihan: bila RIC awal 24 um dan I_max poros 28 um (faktor 0,75), berapa sisa RIC setelah pasang? (kunci: 24 - 21 = 3 um, sangat sempit sehingga perlu kelas C3).</p>
  <h4>Batas Cakupan</h4><p>Tabel spesifik tiap pabrikan bantalan berada di luar cakupan ISO 286.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan bantalan motor sering memakai kode C3. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Silindrisitas Pendamping Ukuran Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Mengingat bahwa ukuran diameter benar belum menjamin dudukan bantalan bebas oval/taper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan rasio sederhana antara toleransi bentuk dan toleransi ukuran dudukan.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis pabrikan bantalan: kesalahan kebulatan/silindrisitas maksimum <= 0,5 x IT ukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>T_bentuk &lt;= 0,5 x IT_diameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil IT diameter dudukan. (2) Kalikan 0,5 sebagai patokan batas bentuk. (3) Tuliskan dengan simbol GD&T yang tepat (dirujuk ke Buku 27).</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan poros 40 k6 (IT6 = 16 um) sebaiknya dijaga kebulatannya &lt;= 0,5 x 16 = 8 um (IT4-IT5 bentuk). Latihan: untuk rumah 80 H7 (IT7 = 30 um), berapa batas maksimum kesalahan kebulatan praktis? (kunci: 15 um).</p>
  <h4>Batas Cakupan</h4><p>Definisi dan cara inspeksi simbol kebulatan dibahas penuh di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 dengan Buku 27 secara alami. Sumber: ISO 286-1:2010 Pendahuluan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kerusakan Creep akibat Rumah Terlalu Longgar</h3></summary>
  <p><strong>Catatan:</strong> Mengenali konsekuensi finansial bila toleransi rumah melebar akibat keausan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas aus maksimum sebelum rumah bantalan wajib di-bush atau dilas ulang.</p>
  <h4>Poin bahasan</h4><p>Celah berlebih menyebabkan cincin luar berputar lambat, menggerus baja rumah, dan memicu getaran tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelebihan celah (%) = (C_aktual - C_max_standar) / C_max_standar x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur diameter rumah dengan bore gauge 2 arah (0 dan 90 derajat). (2) Bandingkan terhadap D_max standar. (3) Jadwalkan perbaikan bila melebihi ambang aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Rumah 80 H7 (batas atas 80,030 mm) yang aus menjadi 80,090 mm memiliki kelebihan 60 um (+200% di atas pita toleransi 30 um) sehingga wajib direkondisi. Latihan: jika rumah 50 H7 (batas atas 50,025 mm) terukur 50,050 mm, berapa mikrometer keausan melewati batas atas? (kunci: 25 um).</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengelasan ulang/metal spraying dibahas di rumpun Pengelasan.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata dampak toleransi pada keandalan mesin. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Alat Ukur dan Prinsip Aturan Emas 1:10</h2></summary>
<p><em>Catatan:</em> Menjamin ketelitian alat ukur cukup tinggi untuk memutuskan lulus/gagal suatu batas toleransi.</p>
  <details>
  <summary><h3>A. Aturan 1:10 (Resolusi Alat Ukur vs Toleransi)</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat ukur yang memiliki resolusi atau ketidakpastian minimal sepersepuluh toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan jangka sorong, mikrometer, dan bore gauge terhadap grade IT.</p>
  <h4>Poin bahasan</h4><p>Alat ukur dengan resolusi terlalu kasar menciptakan risiko salah terima (false accept) atau salah tolak (false reject).</p>
  <h4>Definisi &amp; notasi</h4><p>U_alat &lt;= T / 10 (ideal); batas bawah terima industri U_alat &lt;= T / 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung lebar toleransi T = atas - bawah. (2) Bagi T dengan 10. (3) Pilih alat ukur dengan resolusi &lt;= T/10.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros 40 g6 memiliki T = 16 um sehingga idealnya memakai alat ukur resolusi &lt;= 1,6 um (mikrometer 1 um); jangka sorong 0,02 mm (20 um) lebih besar dari toleransi itu sendiri dan tidak layak pakai. Latihan: hitung resolusi ideal untuk lubang 50 H8 (T = 39 um) (kunci: &lt;= 3,9 um, gunakan bore gauge 1-2 um).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ketidakpastian penuh GUM dibahas pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gambar desain ke ruang inspeksi. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Limit Gauge (Go / No-Go Plug dan Ring Gauge)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip Taylor untuk inspeksi cepat ratusan lubang/poros di lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan dimensi sisi Go dan No-Go serta cara kerjanya tanpa membaca angka.</p>
  <h4>Poin bahasan</h4><p>Sisi Go memeriksa kondisi material maksimum (lubang terkecil / poros terbesar); sisi No-Go memeriksa ukuran batas longgar.</p>
  <h4>Definisi &amp; notasi</h4><p>Lubang: Go = D_min (EI), No-Go = D_max (ES). Poros: Go = d_max (es), No-Go = d_min (ei).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Masukkan sisi Go (harus masuk mulus). (2) Coba sisi No-Go (harus tertahan, tidak masuk). (3) Catat lulus hanya bila kedua syarat terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi 200 lubang 30 H7 (+21/0 um) dengan Go/No-Go gauge (Go = 30,000 mm, No-Go = 30,021 mm) hanya butuh 5 detik/lubang (total 16,7 menit) dibanding 30 detik/lubang dengan bore gauge (100 menit, hemat 83,3%). Latihan: tentukan ukuran teoritis Go dan No-Go ring gauge untuk poros 40 g6 (es = -9 um, ei = -25 um) (kunci: Go = 39,991 mm; No-Go = 39,975 mm).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan toleransi keausan pembuat gauge tidak dibahas mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Standar kendali mutu cepat untuk produksi massal. Sumber: ISO 286-1:2010 Klausul 3.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Dua Titik vs Diameter Kawin (Envelope)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari perbedaan ukuran lokal dua titik dengan kelonggaran perakitan sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan bentuk lobing yang lolos dari pengukuran mikrometer dua titik.</p>
  <h4>Poin bahasan</h4><p>Dua permukaan tidak selalu silinder sempurna; bentuk 3-lobe bisa tampak bulat saat diukur dua rahang berlawanan.</p>
  <h4>Definisi &amp; notasi</h4><p>D_lokal (2 titik) vs D_kawin (ukuran silinder maksimum yang muat masuk).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur diameter pada minimal 2 bidang aksial dan 2 sudut tegak lurus (0 dan 90 derajat). (2) Bandingkan selisih maksimum sebagai indikator ovalitas. (3) Gunakan gauge silinder bila dicurigai lobing.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lubang 50 H7 (+25/0 um) terbaca 50,010 mm di 0 derajat dan 50,022 mm di 90 derajat sehingga ovalitasnya 12 um (48% dari total toleransi 25 um). Latihan: jika pembacaan dua sudut adalah 49,985 mm dan 50,005 mm, berapa selisih ovalitasnya? (kunci: 20 um).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi simbol Envelope (E) menurut ISO 14405 dibahas ringkas pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Mencegah lolosnya barang oval ke perakitan. Sumber: ISO 286-1:2010 Klausul 3.</p>
  </details>
  <details>
  <summary><h3>D. Guard Banding untuk Mengurangi Risiko Salah Terima</h3></summary>
  <p><strong>Catatan:</strong> Mempersempit batas terima inspeksi sebesar ketidakpastian alat ukur saat batas kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pita terima aman ketika ketidakpastian alat U tidak dapat diabaikan.</p>
  <h4>Poin bahasan</h4><p>Guard banding melindungi pelanggan dari menerima benda di luar batas spesifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas terima atas = USL - U; batas terima bawah = LSL + U.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan batas spesifikasi USL dan LSL. (2) Ambil nilai ketidakpastian ukur U. (3) Geser kedua batas ke arah dalam sebesar U.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 40 H7 (LSL = 40,000 mm, USL = 40,025 mm) yang diukur alat ber-U = 0,003 mm memiliki pita terima guard-banded 40,003 mm hingga 40,022 mm (lebar 19 um, menyusut 24%). Latihan: jika poros memiliki LSL = 39,975 mm, USL = 39,991 mm, dan U = 0,002 mm, hitung batas terima guard-banded (kunci: 39,977 mm hingga 39,989 mm).</p>
  <h4>Batas Cakupan</h4><p>Teori risiko produsen dan konsumen statistik dibahas di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis ketidakpastian pada inspeksi harian. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Suhu Benda Kerja Saat Pengukuran Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan suhu mesin baru selesai dibubut dari suhu kalibrasi alat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan waktu tunda pendinginan (soak time) benda kerja sebelum diukur.</p>
  <h4>Poin bahasan</h4><p>Benda kerja hangat pasca-pemesinan akan terbaca lebih besar dari ukuran aslinya pada 20 derajat C.</p>
  <h4>Definisi &amp; notasi</h4><p>T_koreksi = L_ukur - alpha x L_ukur x (T_benda - 20).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Biarkan benda kerja dingin di meja granit hingga setara suhu ruang. (2) Ukur suhu permukaan dengan termometer kontak. (3) Terapkan koreksi bila beda suhu &gt; 2 derajat C.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang aluminium 100 H7 (IT7 = 35 um) yang masih bersuhu 35 derajat C (+15 derajat C) terbaca mengembang 23e-6 x 100 x 15 = 0,0345 mm (34,5 um), nyaris sama dengan seluruh lebar toleransi 35 um. Latihan: jika poros baja 150 mm terbaca 150,020 mm pada suhu 30 derajat C (alpha = 11,5e-6), berapa ukuran koreksinya pada 20 derajat C? (kunci: 150,00275 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain HVAC laboratorium metrologi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok prinsip inspeksi praktis. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Toleransi dalam Proses Manufaktur</h2></summary>
<p><em>Catatan:</em> Memetakan kemampuan alami berbagai proses pemesinan terhadap kelas toleransi ISO 286.</p>
  <details>
  <summary><h3>A. Pemotongan Kasar: Gergaji, Plasma, dan Laser</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas toleransi wajar proses fabrikasi awal sebelum pemesinan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari penulisan grade IT7 pada gambar pelat hasil potong laser atau plasma.</p>
  <h4>Poin bahasan</h4><p>Gergaji/plasma berada pada kisaran IT13-IT16 (+/-0,5 s.d. 2 mm), laser logam tipis IT10-IT12.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang ekonomis = grade IT yang dicapai tanpa operasi pengerjaan ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi proses awal pembuatan bentuk. (2) Berikan kelonggaran pemesinan (machining allowance) 1-3 mm pada permukaan kawin. (3) Gunakan IT12+ untuk tepi bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan kelonggaran 2 mm per sisi pada pelat potong plasma berdiameter awal 46 mm menghasilkan bahan cukup untuk dibubut akhir ke 50 H7 tanpa cacat permukaan hitam. Latihan: bila diameter luar jadi 60 mm dan allowance total 4 mm, berapa diameter bahan baku minimum? (kunci: 64 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas parameter daya laser/plasma (rumpun Pemesinan).</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan desain dengan kenyataan fabrikasi awal. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
  <details>
  <summary><h3>B. Pembubutan (Turning) dan Pengefraisan (Milling)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang ekonomis proses potong konvensional dan CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan bubut/frais cukup (IT7-IT9) dan kapan wajib dilanjutkan ke gerinda.</p>
  <h4>Poin bahasan</h4><p>Bubut kasar IT10-IT11; bubut halus CNC IT7-IT8; frais umum IT8-IT10.</p>
  <h4>Definisi &amp; notasi</h4><p>IT6 biasanya butuh kondisi mesin prima, pahat tajam, dan suhu stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pisahkan operasi roughing dan finishing. (2) Pilih IT7-IT9 untuk produksi stabil tanpa gerinda. (3) Pantau keausan insert agar dimensi tidak bergeser keluar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros diameter 40 mm yang dibubut CNC dalam kondisi stabil mampu menahan T = 25 um (IT7), tetapi jika dipaksa IT5 (11 um), tingkat reject naik dari 1% ke 12%. Latihan: pada lot 200 unit, berapa tambahan unit reject jika tingkat reject naik dari 1% ke 12%? (kunci: 22 unit).</p>
  <h4>Batas Cakupan</h4><p>Kecepatan potong dan umpan CNC dibahas pada rumpun Teknologi Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menjaga keseimbangan toleransi dan produktivitas CNC. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
  <details>
  <summary><h3>C. Pengeboran (Drilling), Boring, dan Reaming</h3></summary>
  <p><strong>Catatan:</strong> Memilih urutan operasi pembuatan lubang berdasarkan kelas toleransi yang diminta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hasil bor tunggal (IT11-IT12) dari reaming (IT7-IT8) dan fine boring (IT6-IT7).</p>
  <h4>Poin bahasan</h4><p>Bor spiral cenderung melebar ukuran dan tidak bulat; lubang H7 wajib didahului bor lebih kecil lalu reamer.</p>
  <h4>Definisi &amp; notasi</h4><p>Allowance reaming umum: 0,2-0,4 mm pada diameter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bor awal 0,2-0,4 mm di bawah ukuran nominal. (2) Lakukan reaming dengan putaran lambat dan cairan pendingin. (3) Periksa hasil dengan Go/No-Go plug gauge.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuat lubang 20 H7 (20,000-20,021 mm) menggunakan bor 19,7 mm lalu reamer 20 H7 memberi efisiensi waktu 40 detik/lubang dibanding fine boring 120 detik/lubang (-66,7% waktu siklus). Latihan: jika tersedia bor awal 29,6 mm untuk lubang 30 H7, berapa besar allowance diameter untuk reamer? (kunci: 0,4 mm).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan sudut mata bor dibahas di rumpun Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa H7 begitu populer. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>D. Penggerindaan (Grinding) dan Honing untuk IT5-IT6</h3></summary>
  <p><strong>Catatan:</strong> Mencapai tingkat presisi tinggi dan kehalusan permukaan untuk suaian bantalan atau hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelonggaran gerinda pasca-perlakuan panas (heat treatment).</p>
  <h4>Poin bahasan</h4><p>Perlakuan panas menyebabkan distorsi sehingga grinding membuang 0,1-0,3 mm untuk memulihkan ukuran IT5-IT6.</p>
  <h4>Definisi &amp; notasi</h4><p>Finishing stock = 0,15-0,30 mm pada diameter setelah pengerasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sisakan stok gerinda pasca-bubut. (2) Lakukan pengerasan baja. (3) Gerinda silindris/dalam hingga ukuran IT6 dan kekasaran Ra &lt;= 0,4 um.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros 40 k6 (IT6 = 16 um) dibubut ke 40,25 mm sebelum hardening, lalu digerinda 0,25 mm sehingga ukuran tepat di 40,002-40,018 mm dengan tingkat lolos 99%. Latihan: jika lubang hidrolik akan di-honing dari 49,92 mm ke 50,00 mm, berapa mikrometer material yang dibuang? (kunci: 80 um).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan batu gerinda dibahas pada rumpun Pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan grade IT sempit dengan proses finishing. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
  <details>
  <summary><h3>E. Pengecoran dan Pencetakan Plastik (Injection Molding)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan penyusutan dan draf pada proses non-potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan IT11-IT15 untuk fitur cetak dan mengalokasikan pemesinan sekunder hanya di titik kawin.</p>
  <h4>Poin bahasan</h4><p>Plastik dan logam cor memiliki susut pendinginan yang membuat IT7 hampir mustahil tanpa pemesinan ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Shrinkage factor S (%) = (L_mold - L_part) / L_mold x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan penyusutan material (mis. 0,5% untuk baja cor, 1,5% untuk nilon). (2) Gunakan toleransi luas IT12-IT14 pada badan. (3) Proses CNC hanya pada lubang bantalan dan muka flensa.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen nilon sepanjang 100 mm dengan susut 1,5% menyusut 1,5 mm saat dingin sehingga dimensi rongga cetakan harus dibuat 101,5 mm agar hasil akhir mendekati 100 mm. Latihan: bila susut aluminium cor adalah 0,8% dan panjang produk 250 mm, berapa kelonggaran susut yang ditambahkan pada pola cetakan? (kunci: 2,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Desain cetakan penuh dibahas pada rumpun Pengecoran.</p>
  <h4>Keterkaitan</h4><p>Mencegah ekspektasi toleransi keliru pada part cetak. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Analisis Tumpukan Toleransi (Tolerance Stack-Up) Dasar</h2></summary>
<p><em>Catatan:</em> Menghitung akumulasi batas atas dan bawah pada rantai dimensi linear 1D dalam sebuah rakitan.</p>
  <details>
  <summary><h3>A. Metode Worst-Case (Kasus Terburuk) 1D</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh toleransi linear secara mutlak untuk menjamin 100% produk dapat dirakit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel loop dimensi (+) dan (-) untuk mencari celah minimum dan maksimum.</p>
  <h4>Poin bahasan</h4><p>Worst-case menjamin tidak satu pun kombinasi ekstrem gagal merakit, cocok untuk produksi berjumlah kecil atau komponen keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>C_nom = jumlah(Pos) - jumlah(Neg); T_total = jumlah(|t_i|).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar jalur loop dari titik awal ke celah target. (2) Tandai arah kanan sebagai (+) dan kiri sebagai (-). (3) Hitung nilai nominal dan jumlahkan seluruh setengah-toleransi t_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua blok masing-masing 20 +/-0,1 mm dipasang ke dalam alur 40,5 +/-0,2 mm. C_nom = 40,5 - (20 + 20) = 0,5 mm; T_total = 0,2 + 0,1 + 0,1 = 0,4 mm sehingga C_min = 0,1 mm dan C_max = 0,9 mm (100% aman). Latihan: jika ditambah blok ketiga 10 +/-0,1 mm dan alur diperlebar jadi 50,5 +/-0,2 mm, hitung C_min dan C_max (kunci: C_min = 0,0 mm; C_max = 1,0 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis tumpukan 2D/3D vektor dibahas dalam Buku 27.</p>
  <h4>Keterkaitan</h4><p>Alat wajib sebelum membekukan gambar rakitan. Sumber: ISO 286-1:2010 Klausul 5.3.</p>
  </details>
  <details>
  <summary><h3>B. Metode Statistik RSS (Root Sum Square)</h3></summary>
  <p><strong>Catatan:</strong> Melonggarkan toleransi komponen pada produksi massal dengan asumsi variasi normal independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung toleransi gabungan RSS = akar(jumlah t_i^2) dan membandingkannya dengan worst-case.</p>
  <h4>Poin bahasan</h4><p>Kecil kemungkinan semua komponen kebetulan berada tepat di batas ekstrem terburuk secara bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_RSS = akar(t_1^2 + t_2^2 + ... + t_n^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan jumlah komponen n &gt;= 4 dan produksi terkendali (Cpk &gt;= 1,33). (2) Kuadratkan tiap setengah-toleransi t_i. (3) Jumlahkan lalu tarik akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat komponen masing-masing bertoleransi +/-0,10 mm menghasilkan worst-case +/-0,40 mm, tetapi RSS = akar(4 x 0,01) = +/-0,20 mm (50% lebih kecil). Latihan: hitung T_RSS untuk 3 komponen dengan t = 0,3; 0,4; dan 0,0 mm (kunci: 0,5 mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak boleh digunakan pada volume rendah tanpa data kendali statistik (SPC).</p>
  <h4>Keterkaitan</h4><p>Menghemat biaya pemesinan pada produksi massal. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Celah Aksial Rakitan Poros dan Cincin Penahan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan loop 1D pada pemasangan snap ring atau spacer di ujung poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan lebar alur selalu mampu menampung ketebalan cincin tanpa macet.</p>
  <h4>Poin bahasan</h4><p>Aplikasi paling sering analisis 1D adalah celah aksial untuk mengunci bantalan atau roda gigi.</p>
  <h4>Definisi &amp; notasi</h4><p>C_aksial = L_alur - (L_gear + L_spacer + t_ring).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi semua elemen pada sumbu poros. (2) Susun tabel tanda (+)/(-) beserta toleransinya. (3) Pastikan C_min &gt;= 0,05 mm agar cincin mudah dipasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lebar antar-bahu poros 60,4 +/-0,1 mm menampung roda gigi 30,0 +/-0,1 mm, spacer 28,0 +/-0,05 mm, dan snap ring 2,0 +/-0,05 mm, maka C_nom = 0,4 mm dan T_worst = 0,3 mm (C_min = 0,1 mm, C_max = 0,7 mm). Latihan: hitung C_min bila lebar alur menyusut nominal menjadi 60,2 +/-0,1 mm (kunci: -0,1 mm, berisiko tidak muat).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan snap ring DIN 471 standar berada di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Contoh nyata kegunaan toleransi di luar diameter bulat. Sumber: ISO 286-1:2010 Klausul 5.3.</p>
  </details>
  <details>
  <summary><h3>D. Efek Ekspansi Termal pada Tumpukan Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan variasi dimensi ruang suhu 20 derajat C dengan selisih muai material berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyusutan celah ketika poros baja berada di dalam rumah aluminium yang panas.</p>
  <h4>Poin bahasan</h4><p>Aluminium memuai sekitar dua kali lebih besar daripada baja (23 vs 11,5 x 10^-6 /derajat C).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta C = (alpha_rumah - alpha_poros) x D x Delta T.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil koefisien muai termal rumah dan poros. (2) Hitung beda pemuaian pada suhu operasi tertinggi. (3) Tambahkan atau kurangkan terhadap C_min pada suhu 20 derajat C.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja D = 50 mm di dalam rumah aluminium pada suhu kerja 80 derajat C (Delta T = +60 derajat C) mengalami pertambahan celah (23 - 11,5)e-6 x 50 x 60 = +0,0345 mm (+34,5 um), sehingga fit awalnya H7/k6 bisa berubah longgar saat panas. Latihan: bila rumah baja dan poros aluminium sama-sama D = 50 mm pada +40 derajat C, apakah celah bertambah atau menyempit dan berapa besarnya? (kunci: menyempit 0,023 mm).</p>
  <h4>Batas Cakupan</h4><p>Analisis tegangan termal gabungan dibahas pada Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Peringatan kritis bagi desain mesin otomotif dan pompa panas. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Menyeimbangkan Ulang Toleransi (Tolerance Allocation)</h3></summary>
  <p><strong>Catatan:</strong> Membagi anggaran toleransi gabungan kembali ke komponen berdasarkan kemudahan pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melonggarkan komponen mahal dan memperketat komponen murah agar T_total tetap sama.</p>
  <h4>Poin bahasan</h4><p>Distribusi merata tidak selalu paling murah; alokasi berbobot biaya menekan total ongkos rakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>T_budget = jumlah T_i (terhadap batas C_min/C_max yang diinginkan).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan anggaran total T_budget dari kebutuhan fungsi. (2) Berikan jatah lebih besar ke proses kasar/murah. (3) Ambil sisa anggaran untuk proses CNC presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari anggaran total T_budget = 0,40 mm untuk 2 part, memberi masing-masing 0,20 mm berbiaya Rp 100 rb; mengubah menjadi 0,30 mm pada part cor kasar dan 0,10 mm pada part bubut CNC memangkas total biaya menjadi Rp 75 rb (-25%). Latihan: bila T_budget = 0,60 mm dibagi ke 3 part dengan rasio 3:2:1, berapa jatah tiap part? (kunci: 0,30 mm; 0,20 mm; 0,10 mm).</p>
  <h4>Batas Cakupan</h4><p>Optimasi non-linear multi-objektif dibahas pada riset desain lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan nilai ekonomi langsung. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Suaian pada Komponen Transmisi: Pasak, Spline, dan Pin</h2></summary>
<p><em>Catatan:</em> Menerapkan toleransi ISO 286 pada elemen pengunci torsi dan pemusat mekanik.</p>
  <details>
  <summary><h3>A. Toleransi Lebar Pasak dan Alur Pasak (N9/h9 dan P9/h9)</h3></summary>
  <p><strong>Catatan:</strong> Memilih kelas suaian alur pasak untuk beban ringan, sedang, dan bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan suaian bebas (D10/h9), normal (N9/h9), dan sesak (P9/h9) pada pasak sejajar.</p>
  <h4>Poin bahasan</h4><p>Alur pasak yang terlalu longgar memicu pukulan (fretting corrosion) saat torsi berbalik arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasak = fitur eksternal (huruf kecil h9); alur = fitur internal (huruf besar D10, N9, P9).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan arah torsi (searah vs bolak-balik). (2) Pilih N9/h9 untuk torsi searah umum atau P9/h9 untuk torsi kejut. (3) Hitung celah/sesak maksimum menggunakan ISO 286-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lebar pasak 14 mm (rentang 10-18 mm, IT9 = 43 um): batang pasak h9 (0/-43 um) berpasangan dengan alur N9 (0/-43 um) menghasilkan C_max = 43 um dan I_max = 43 um. Latihan: bila celah alur melebar menjadi +86 um akibat aus, berapa persen pertambahan terhadap IT9 (43 um)? (kunci: +100% melebihi batas).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan geser pasak berada di rumpun Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Aplikasi non-silinder dari standar ISO 286. Sumber: ISO 286-2:2010 Klausul 1.</p>
  </details>
  <details>
  <summary><h3>B. Toleransi Pen Penepat (Dowel Pin) ISO 8734</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan dowel pin terstandar m6 untuk menjaga ketepatan posisi dua pelat kawin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih lubang H7 untuk sisi tetap dan lubang M7/N7 untuk sisi sesak.</p>
  <h4>Poin bahasan</h4><p>Dowel pin memikul beban geser dan memosisikan ulang komponen saat dibongkar-pasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pin komersial umum = diameter m6; lubang pasangan H7 (mudah lepas) atau P7 (tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan 2 pin berjarak sejauh mungkin untuk mengunci rotasi. (2) Reamer lubang ke H7 pada satu sisi dan M7/P7 pada sisi pengunci. (3) Verifikasi celah/sesak terhadap m6.</p>
  <h4>Contoh &amp; latihan</h4><p>Dowel pin 10 m6 (+15/+6 um) di lubang 10 H7 (+15/0 um) memberi C_max = 9 um dan I_max = 15 um (transisi presisi yang stabil). Latihan: untuk pin 10 m6 yang sama di lubang 10 P7 (-15/-30 um? Tidak, P7 sekitar -10/-25 um), hitung I_min bila ES = -10 um dan ei = +6 um (kunci: I_min = 16 um).</p>
  <h4>Batas Cakupan</h4><p>Analisis posisi lubang 2D/3D (True Position) dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai pada cetakan (mold/die) dan fixture. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>C. Suaian Bushing Perunggu (Press-Fit Luar, Clearance Dalam)</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan pengecilan diameter dalam bushing saat ditekan ke dalam rumah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reduksi ID bushing agar celah poros akhir tidak terjepit.</p>
  <h4>Poin bahasan</h4><p>Saat bushing tipis ditekan masuk ke lubang dengan sesak I, diameter dalamnya mengecil sekitar 70-90% dari nilai I.</p>
  <h4>Definisi &amp; notasi</h4><p>Delta ID_tutup ~ 0,8 x I_luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung I_luar maksimum antara OD bushing dan rumah. (2) Kalikan 0,8 untuk menaksir pengecilan ID bushing. (3) Pastikan ID akhir pasca-press tetap memiliki celah kerja minimum terhadap poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing perunggu ID 30 mm dipasang ke rumah dengan I_luar = 35 um sehingga ID menyusut sekitar 0,8 x 35 = 28 um; jika ID awal hanya 30,020 mm maka ID akhir menjadi 29,992 mm (macet terhadap poros 30 h6). Solusi: reamer ID setelah press-fit atau beri ID awal H8/G7 lebih besar. Latihan: bila I_luar = 25 um (faktor 0,8), berapa mikrometer penyusutan ID? (kunci: 20 um).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien gesek bantalan luncur dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan instruksi 'finish ream after assembly' pada gambar. Sumber: ISO 286-1:2010 Klausul 5.2.</p>
  </details>
  <details>
  <summary><h3>D. Toleransi Dudukan Seal Oli dan O-Ring</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kompresi elastis seal tanpa merusak bibir karet saat poros masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kebutuhan toleransi kasar pada dudukan O-ring statis dan presisi pada poros rotary oil seal.</p>
  <h4>Poin bahasan</h4><p>Poros seal putar umumnya memakai h11/h9 dengan kekasaran ketat, bukan terlalu sempit namun bebas goresan spiral.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kompresi O-ring (%) = (d_cord - h_groove) / d_cord x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca katalog pabrikan seal untuk kedalaman alur dan diameter poros. (2) Verifikasi kompresi pada kondisi batas maksimum dan minimum. (3) Beri chamfer 15-20 derajat di ujung poros.</p>
  <h4>Contoh &amp; latihan</h4><p>O-ring berdiameter tali 3,00 mm di dalam alur sedalam 2,40 +/-0,05 mm memiliki kompresi nominal (3,00 - 2,40)/3,00 = 20%; pada batas terdalam 2,45 mm kompresi menjadi 18,3% (aman di rentang 15-25%). Latihan: hitung kompresi pada batas terendah alur 2,35 mm (kunci: 21,7%).</p>
  <h4>Batas Cakupan</h4><p>Kompatibilitas kimia elastomer dibahas pada rumpun Material.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung limit pada keandalan penyekatan fluida. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Suaian Roda Gigi dan Kopling pada Poros</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsentrisitas gigi agar getaran dan kebisingan transmisi tetap rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih H7/k6 atau H7/m6 untuk hub roda gigi yang terpasang di poros.</p>
  <h4>Poin bahasan</h4><p>Kelonggaran hub memicu eksentrisitas yang memperbesar error pitch dan kebisingan pada RPM tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksentrisitas maksimum akibat celah = C_max / 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan kecepatan putar dan kelas akurasi roda gigi. (2) Pilih H7/k6 untuk perakitan ringan atau H7/m6 untuk beban torsi stabil. (3) Pastikan pasak sudah diperhitungkan sebagai pengaman torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hub roda gigi memakai H7/g6 pada d = 50 mm (C_max = 50 um), poros dapat bergeser hingga 25 um dari sumbu pusat; mengganti ke H7/k6 (C_max = 23 um) memangkas eksentrisitas menjadi &lt;= 11,5 um (-54%). Latihan: berapa eksentrisitas maksimum bila C_max = 36 um? (kunci: 18 um).</p>
  <h4>Batas Cakupan</h4><p>Geometri profil gigi involut dibahas di Elemen Mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi elemen transmisi. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terintegrasi: Pemilihan dan Audit Fit</h2></summary>
<p><em>Catatan:</em> Melatih alur keputusan lengkap mulai dari pembacaan fungsi hingga keputusan terima/tolak di lantai produksi.</p>
  <details>
  <summary><h3>A. Kasus 1: Poros Pompa Sentrifugal 40 mm</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kombinasi fit untuk impeller, bantalan, dan kopling dalam satu poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel 3 pasangan fit berbeda dengan verifikasi C_max, C_min, I_max, dan I_min.</p>
  <h4>Poin bahasan</h4><p>Satu poros memuat fitur berbeban putar (bantalan), ikat presisi (kopling), dan gerak bongkar-pasang (impeller).</p>
  <h4>Definisi &amp; notasi</h4><p>Rekap rentang = batas ekstrem masing-masing pasangan (dalam um).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar semua fitur pada poros 40 mm. (2) Tetapkan kelas ISO (H7/k5 bantalan, H7/k6 kopling, H7/h6 impeller). (3) Hitung dan periksa identitas RF = IT_L + IT_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros 40 mm: impeller H7/h6 (C_max 41 um, C_min 0 um, RF 41 um); kopling H7/k6 (C_max 23 um, I_max 18 um, RF 41 um); bantalan H7/k5 (k5: +13/+2 um, C_max 23 um, I_max 13 um, RF 36 um). Latihan: hitung nilai RF bila lubang kopling dinaikkan ke H8 (IT8 = 39 um) dengan poros k6 (IT6 = 16 um) (kunci: 55 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis getaran pompa (Buku 32).</p>
  <h4>Keterkaitan</h4><p>Integrasi menyeluruh Bab 3 hingga Bab 9. Sumber: ISO 286-2:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Audit Bagian Reject dari Supplier</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan apakah lot komponen sedikit di luar batas tetap aman dirakit (use-as-is) atau ditolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak deviasi aktual terhadap C_min/I_max perakitan nyata.</p>
  <h4>Poin bahasan</h4><p>Keputusan rekayasa deviasi (MRB) mengacu pada fungsi nyata fit, bukan sekadar penolakan buta.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin fungsional tersisa = I_batas_aman - I_aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur ulang dimensi aktual dengan alat terkalibrasi (1:10). (2) Hitung suaian aktual bila dipasangkan dengan stok komponen lawan. (3) Beri keputusan terima bersyarat, rework, atau scrap.</p>
  <h4>Contoh &amp; latihan</h4><p>Lot 50 poros 40 p6 (batas +26/+42 um) tiba pada ukuran +45 um (keluar batas 3 um); bila dipasangkan dengan lubang stok yang terukur +15/+25 um (bukan 0/+25), I_max aktual = 45 - 15 = 30 um (jauh di bawah batas desain 42 um). Latihan: berapa kerugian scrap yang diselamatkan jika tiap poros senilai Rp 350 rb dapat dipakai lewat seleksi pasangan? (kunci: Rp 17,5 jt).</p>
  <h4>Batas Cakupan</h4><p>Prosedur administrasi MRB dan NCR dibahas di rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan analisis limit di operasional nyata. Sumber: ISO 286-1:2010 Klausul 5.3.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Konversi Gambar Warisan (Legacy Plus-Minus) ke ISO 286</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan gambar lama berangka desimal ke simbol ISO 286 standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan simbol huruf dan angka IT yang paling dekat tanpa mempersempit toleransi secara tidak perlu.</p>
  <h4>Poin bahasan</h4><p>Pembaruan gambar lama memudahkan pembelian suku cadang global dan penggunaan gauge standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih konversi = |batas_ISO - batas_lama|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung lebar toleransi T gambar lama. (2) Cari grade IT terdekat pada rentang nominal. (3) Pilih huruf deviasi yang meniru batas atas/bawah paling dekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Gambar lama menuliskan lubang '50,000 s.d. 50,028 mm' (T = 28 um); pada rentang 30-50 mm, IT7 = 25 um (50 H7: 50,000-50,025 mm) mendekati 89% lebar lama dan sudah memakai reamer standar. Latihan: jika gambar lama menulis '40,000 s.d. 40,040 mm', grade IT mana yang paling dekat di rentang 30-50 mm (IT7=25, IT8=39, IT9=62)? (kunci: H8, 39 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas digitalisasi ulang CAD 3D penuh.</p>
  <h4>Keterkaitan</h4><p>Praktik langsung pada perusahaan manufaktur transisi. Sumber: ISO 286-2:2010 Tabel 2.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Pengaruh Ekspansi Termal pada Perakitan Piston-Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menghitung apakah celah dingin cukup mencegah macet (seizure) saat suhu operasi naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan clearance fit ISO pada 20 derajat C dengan beda suhu operasi 120 derajat C.</p>
  <h4>Poin bahasan</h4><p>Piston aluminium memuai lebih cepat dari blok baja sehingga butuh celah dingin yang terhitung matang.</p>
  <h4>Definisi &amp; notasi</h4><p>C_panas = C_dingin - (alpha_p x d x Delta T_p - alpha_b x d x Delta T_b).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung pemuaian piston pada suhu kerja. (2) Hitung pemuaian blok silinder pada suhu kerja. (3) Kurangkan selisihnya dari C_min dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Piston aluminium (alpha = 23e-6) d = 80 mm pada Delta T = 100 derajat C memuai 0,184 mm, sedangkan blok besi cor (alpha = 11e-6) pada Delta T = 70 derajat C memuai 0,062 mm (selisih 0,122 mm); maka C_min dingin wajib &gt;= 0,150 mm agar C_panas tersisa 0,028 mm. Latihan: bila C_min dingin hanya 0,100 mm, berapa besar sesak termal yang memicu piston macet? (kunci: -0,022 mm atau sesak 22 um).</p>
  <h4>Batas Cakupan</h4><p>Desain termal mesin bakar lengkap dibahas di rumpun Konversi Energi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ISO 286 dengan rekayasa termomekanik nyata. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Menurunkan Biaya Produksi Melalui Relaksasi Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Melakukan value engineering pada gambar kerja yang terlalu ketat tanpa alasan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fitur non-kritis IT6 dan menurunkannya ke IT8/IT9 secara aman.</p>
  <h4>Poin bahasan</h4><p>Relaksasi toleransi di titik aman adalah cara tercepat memangkas biaya tanpa investasi mesin baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan tahunan = (Biaya_lama - Biaya_baru) x Volume_tahunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saring semua fitur IT5-IT6 pada BOM. (2) Uji apakah perubahan ke IT8 masih menjaga celah/kekuatan. (3) Terbitkan ECN (Engineering Change Notice) resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Melonggarkan 2 diameter non-kritis dari IT6 (Rp 85 rb/unit) ke IT8 (Rp 50 rb/unit) pada volume 1.000 unit/tahun menghemat Rp 35 jt/tahun. Latihan: jika 1 fitur diturunkan ongkosnya dari Rp 60 rb ke Rp 42 rb untuk volume 2.500 unit/tahun, berapa total penghematan tahunan? (kunci: Rp 45 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Persetujuan pelanggan wajib diperoleh sebelum mengubah komponen berlisensi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok studi kasus terintegrasi. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Pembacaan dan Desain Fit</h2></summary>
<p><em>Catatan:</em> Mengenali 5 jebakan klasik yang paling sering menyebabkan scrap, macet, atau sengketa supplier.</p>
  <details>
  <summary><h3>A. Tertukar Huruf Besar (Lubang) dan Huruf Kecil (Poros)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembalikan kode saat menyalin dari tabel ke gambar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih batas ekstrem bila kode H7 dan h7 tidak sengaja tertukar.</p>
  <h4>Poin bahasan</h4><p>Menukar huruf besar dan kecil membalik tanda deviasi sehingga fitur menjadi terlalu besar atau terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan total = |ES - es| pada nilai nominal yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek aturan kapital: lubang = Kapital, poros = kecil. (2) Tandai warna/kode di CAD saat memeriksa. (3) Lakukan review silang sebelum rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter 50 mm, poros 50 g6 (-9/-25 um) adalah 49,975-49,991 mm; bila tertukar membaca tabel lubang G6 (+9/+25 um), poros dibuat 50,009-50,025 mm (salah sebesar +34 um sehingga berubah menjadi sesak berat). Latihan: hitung besar selisih kesalahan jika poros 40 f7 (-25/-50 um) salah dibaca sebagai lubang F7 (+25/+50 um) (kunci: +75 um).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kesalahan penomoran GD&T (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Mencegah scrap massal akibat salah baca tabel. Sumber: ISO 286-1:2010 Klausul 4.2.</p>
  </details>
  <details>
  <summary><h3>B. Salah Baris Batas Rentang Ukuran (Mis. 50 mm)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka tepat pada batas atas interval selalu dibaca di baris '&lt;='.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari pergeseran grade IT akibat memasukkan ukuran tepat ke baris berikutnya.</p>
  <h4>Poin bahasan</h4><p>Tabel ISO 286-2 selalu menggunakan interval (D1, D2], yaitu &gt; D1 hingga &lt;= D2.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih salah baris pada IT7 = IT7_(baris salah) - IT7_(baris benar).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek tanda '&gt;' dan '&lt;=' pada kolom pertama tabel ISO 286-2. (2) Garis bawahi baris yang tepat sebelum menyalin angka. (3) Verifikasi ulang bila ukuran nominal kelipatan bulat (30, 50, 80, 120).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter tepat 80 mm, baris benar adalah '&gt; 50 hingga &lt;= 80' (IT7 = 30 um), bukan '&gt; 80 hingga &lt;= 120' (IT7 = 35 um, meleset +5 um atau +16,7%). Latihan: tentukan baris tabel yang benar untuk diameter tepat 120 mm (kunci: &gt; 80 hingga &lt;= 120 mm).</p>
  <h4>Batas Cakupan</h4><p>Cukup berpegang pada interval ISO 286-2 Tabel 1-16.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian dasar pembaca standar. Sumber: ISO 286-2:2010 Tabel 1.</p>
  </details>
  <details>
  <summary><h3>C. Melupakan Pengaruh Kekasaran Permukaan dan Termal</h3></summary>
  <p><strong>Catatan:</strong> Menyadari bahwa toleransi kecil IT6 tidak bermakna bila permukaan kasar atau diukur panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan batas kekasaran Ra dengan grade IT agar puncak permukaan tidak mendominasi toleransi.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis: Rz maksimum tidak boleh lebih dari 15-20% lebar toleransi IT.</p>
  <h4>Definisi &amp; notasi</h4><p>Ra_rekomendasi ~ (0,05 s.d. 0,10) x T (dalam um).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil lebar toleransi T dalam um. (2) Hitung batas kasar praktis Ra ~ 0,05 x T. (3) Tuliskan nilai Ra baku terdekat di gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang 40 H7 (T = 25 um) bila dibubut kasar hingga Ra = 3,2 um (Rz ~ 16 um) membuat kekasaran memakan 64% total pita toleransi; standar aman adalah Ra = 0,8-1,6 um. Latihan: hitung patokan Ra praktis (0,05 x T) untuk poros IT6 ber-T = 16 um (kunci: 0,8 um).</p>
  <h4>Batas Cakupan</h4><p>Definisi profil filter kekasaran dibahas pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran linear dengan tekstur permukaan. Sumber: ISO 286-2:2010 Pendahuluan.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan Alat Ukur Resolusi Tidak Memadai</h3></summary>
  <p><strong>Catatan:</strong> Menghindari keputusan terima/tolak memakai jangka sorong pada toleransi mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio ketidakpastian alat terhadap toleransi untuk membuktikan ketidaklayakan.</p>
  <h4>Poin bahasan</h4><p>Mengukur IT7 (25 um) dengan jangka sorong 0,05 mm (50 um) menghasilkan kesalahan keputusan lebih dari 30%.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketidakcukupan = Resolusi_alat / T.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek nilai resolusi terkecil pada label kalibrasi alat. (2) Bagi dengan T komponen. (3) Tolak penggunaan alat bila rasio &gt; 0,2 (atau &gt; 0,1 untuk batas ketat).</p>
  <h4>Contoh &amp; latihan</h4><p>Jangka sorong 0,02 mm (20 um) yang dipakai pada poros 30 k6 (T = 13 um) memiliki rasio 20/13 = 1,54 (154% lebih kasar dari toleransi!). Latihan: jika T = 30 um dan mikrometer digital memiliki resolusi 1 um, hitung rasionya dan apakah lolos aturan 1:10? (kunci: 1/30 = 0,033 &lt;= 0,1, lolos).</p>
  <h4>Batas Cakupan</h4><p>Analisis Gage R&R statistik lengkap dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjaga integritas inspeksi di bengkel. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>E. Over-Tolerancing Akibat Salin-Tempel Gambar Lama</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan kebiasaan memasang H7/g6 pada baut atau rangka luar yang tidak butuh presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pemborosan biaya tahunan dari kebiasaan menyalin simbol presisi tanpa analisis fungsi.</p>
  <h4>Poin bahasan</h4><p>Setiap kali simbol H7 disalin sembarangan, bengkel dipaksa melakukan reaming dan inspeksi mahal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemborosan total = jumlah_fitur_berlebih x selisih_ongkos x volume.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tanyakan: apakah fitur ini benar-benar bergerak atau memusatkan presisi? (2) Jika tidak, ubah ke ISO 2768-m atau IT11+. (3) Hapus kebutuhan reamer dan plug gauge khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak 8 lubang baut pengikat tutup plastik yang diberi 12 H7 menambah ongkos Rp 20 rb/unit; pada volume 1.000 unit/tahun hal ini membuang Rp 20 jt tanpa manfaat fungsi. Latihan: jika 5 fitur non-kritis dihemat Rp 15 rb/fitur untuk 800 unit/tahun, berapa total penghematan? (kunci: Rp 60 jt/tahun).</p>
  <h4>Batas Cakupan</h4><p>Batas lubang baut bebas mengikuti ISO 273.</p>
  <h4>Keterkaitan</h4><p>Menutup blok kesalahan umum dengan dampak finansial. Sumber: ISO 286-1:2010 Klausul 4.4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Referensi Cepat Tabel Toleransi Populer (6-120 mm)</h2></summary>
<p><em>Catatan:</em> Menyajikan tabel ringkas terverifikasi untuk rentang ukuran mekanik paling umum di bengkel.</p>
  <details>
  <summary><h3>A. Rentang Ukuran &gt; 6 hingga &lt;= 18 mm</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan nilai cepat IT6-IT8 serta deviasi lubang H dan poros g, h, k, p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data siap hitung untuk pin kecil, motor mikro, dan poros ringan.</p>
  <h4>Poin bahasan</h4><p>Dua sub-rentang ISO 286-2: &gt;6-10 mm (IT6=9, IT7=15, IT8=22 um) dan &gt;10-18 mm (IT6=11, IT7=18, IT8=27 um).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai deviasi dinyatakan dalam mikrometer (um); bagi 1.000 untuk milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan ukuran masuk sub-rentang 6-10 atau 10-18 mm. (2) Ambil ES/EI lubang dan es/ei poros. (3) Hitung C/I ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 12 H7/g6 (10-18 mm): H7 (+18/0 um), g6 (-6/-17 um) -> C_max = 35 um, C_min = 6 um (RF = 29 um = 18 + 11). Latihan: hitung C_max dan C_min untuk 8 H7/g6 (H7: +15/0 um; g6: -5/-14 um) (kunci: C_max = 29 um; C_min = 5 um).</p>
  <h4>Batas Cakupan</h4><p>Untuk ukuran &lt;= 6 mm, rujuk langsung tabel penuh ISO 286-2.</p>
  <h4>Keterkaitan</h4><p>Tabel rujukan praktis lantai bengkel. Sumber: ISO 286-2:2010 Tabel 1-2.</p>
  </details>
  <details>
  <summary><h3>B. Rentang Ukuran &gt; 18 hingga &lt;= 30 mm</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan nilai IT6-IT8 untuk bantalan kecil, kopling pompa, dan spindle ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas celah/sesak H7/g6, H7/h6, H7/k6, dan H7/p6.</p>
  <h4>Poin bahasan</h4><p>Rentang &gt;18-30 mm: IT6 = 13 um, IT7 = 21 um, IT8 = 33 um; g6 (-7/-20 um), k6 (+15/+2 um), p6 (+35/+22 um).</p>
  <h4>Definisi &amp; notasi</h4><p>ES dan EI untuk H7 = +21/0 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil angka batas dari sub-rentang 18-30 mm. (2) Pasangkan lubang H7 dengan poros pilihan. (3) Cek kesesuaian C/I dengan kebutuhan gerak atau ikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 25 H7/p6: H7 (+21/0 um) dan p6 (+35/+22 um) menghasilkan I_max = 35 um dan I_min = 1 um (RF = 34 um = 21 + 13). Latihan: hitung C_max dan I_max untuk 25 H7/k6 (k6: +15/+2 um) (kunci: C_max = 19 um; I_max = 15 um).</p>
  <h4>Batas Cakupan</h4><p>Ukuran di atas 30 mm beralih ke Subbab 16C.</p>
  <h4>Keterkaitan</h4><p>Sangat sering dipakai untuk poros motor 0,5-5 kW. Sumber: ISO 286-2:2010 Tabel 1-2.</p>
  </details>
  <details>
  <summary><h3>C. Rentang Ukuran &gt; 30 hingga &lt;= 50 mm</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan nilai IT6-IT8 untuk poros pompa sentrifugal, gearbox menengah, dan motor industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suaian untuk pasangan 30-50 mm yang menjadi ukuran contoh paling umum.</p>
  <h4>Poin bahasan</h4><p>Rentang &gt;30-50 mm: IT6 = 16 um, IT7 = 25 um, IT8 = 39 um; g6 (-9/-25 um), f7 (-25/-50 um), k6 (+18/+2 um), p6 (+42/+26 um).</p>
  <h4>Definisi &amp; notasi</h4><p>ES dan EI untuk H7 = +25/0 um; untuk H8 = +39/0 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konfirmasi ukuran &gt; 30 hingga &lt;= 50 mm. (2) Hitung C_max/C_min atau I_max/I_min. (3) Verifikasi jumlah RF = IT_lubang + IT_poros.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 H7/f7 (f7: -25/-50 um): C_max = 25 - (-50) = 75 um dan C_min = 0 - (-25) = 25 um (RF = 50 um = 25 + 25). Latihan: hitung I_max dan I_min untuk 45 H7/p6 (kunci: I_max = 42 um; I_min = 1 um).</p>
  <h4>Batas Cakupan</h4><p>Pastikan diameter tepat 50 mm tetap memakai baris ini.</p>
  <h4>Keterkaitan</h4><p>Referensi inti perhitungan Bab 4-14. Sumber: ISO 286-2:2010 Tabel 1-2.</p>
  </details>
  <details>
  <summary><h3>D. Rentang Ukuran &gt; 50 hingga &lt;= 80 mm</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan nilai IT6-IT8 untuk poros turbin kecil, hub roda gigi besar, dan rumah bantalan sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan lebar toleransi yang membesar dibanding rentang 30-50 mm.</p>
  <h4>Poin bahasan</h4><p>Rentang &gt;50-80 mm: IT6 = 19 um, IT7 = 30 um, IT8 = 46 um; g6 (-10/-29 um), k6 (+21/+2 um), p6 (+51/+32 um).</p>
  <h4>Definisi &amp; notasi</h4><p>ES dan EI untuk H7 = +30/0 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan ukuran &gt; 50 hingga &lt;= 80 mm. (2) Terapkan nilai deviasi dalam um. (3) Cek apakah alat ukur tetap memenuhi aturan 1:10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 70 H7/p6: H7 (+30/0 um) dan p6 (+51/+32 um) menghasilkan I_max = 51 um dan I_min = 2 um (RF = 49 um = 30 + 19). Latihan: hitung C_max dan C_min untuk 60 H7/g6 (kunci: C_max = 59 um; C_min = 10 um).</p>
  <h4>Batas Cakupan</h4><p>Ukuran tepat 80 mm masih berada di baris ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani komponen mesin ringan dan berat. Sumber: ISO 286-2:2010 Tabel 1-2.</p>
  </details>
  <details>
  <summary><h3>E. Rentang Ukuran &gt; 80 hingga &lt;= 120 mm</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan nilai IT6-IT8 untuk poros konveyor berat, roda gigi utama, dan flange pompa besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan nilai toleransi yang lebih lebar sambil menjaga rasio sesak per mil.</p>
  <h4>Poin bahasan</h4><p>Rentang &gt;80-120 mm: IT6 = 22 um, IT7 = 35 um, IT8 = 54 um; g6 (-12/-34 um), k6 (+25/+3 um), p6 (+59/+37 um).</p>
  <h4>Definisi &amp; notasi</h4><p>ES dan EI untuk H7 = +35/0 um.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi ukuran &gt; 80 hingga &lt;= 120 mm. (2) Periksa rasio I_max/D agar tetap sekitar 0,5-1,0 per mil untuk baja. (3) Gunakan shrink-fit jika gaya tekan terlalu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 H7/p6: I_max = 59 um (0,59 per mil) dan I_min = 2 um (RF = 57 um = 35 + 22). Latihan: hitung C_max dan C_min untuk 100 H7/g6 (kunci: C_max = 69 um; C_min = 12 um).</p>
  <h4>Batas Cakupan</h4><p>Ukuran &gt; 120 mm hingga 3.150 mm mengacu langsung pada ISO 286-2 lengkap.</p>
  <h4>Keterkaitan</h4><p>Menutup tabel cepat 6-120 mm. Sumber: ISO 286-2:2010 Tabel 1-2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Template Praktis dan Tata Kelola Toleransi</h2></summary>
<p><em>Catatan:</em> Menyediakan instrumen kerja siap pakai agar standar ISO 286 konsisten dari meja desain hingga bengkel.</p>
  <details>
  <summary><h3>A. Template 1: Tabel Pemilihan Fit pada Assembly</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh pasangan kawin dalam satu lembar kerja terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi kolom ID komponen, nominal, kode fit, deviasi, C/I ekstrem, dan metode rakit.</p>
  <h4>Poin bahasan</h4><p>Satu tabel terpadu memangkas pertanyaan berulang dari operator bubut dan tim pembelian gauge.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan template (%) = (kolom wajib terisi / total kolom) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan setiap diameter kawin. (2) Ambil deviasi dari ISO 286-2. (3) Hitung C/I ekstrem dan metode rakit (manual/press/shrink).</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lembar untuk gearbox 10 pasangan fit (8 kolom/baris = 80 sel) diisi penuh dalam 25 menit dan menghemat 3 jam rapat klarifikasi bengkel. Latihan: jika 64 dari 80 sel telah terisi saat review awal, berapa persen kelengkapan tabel? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan gambar kerja resmi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada setiap proyek desain baru. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Lembar Verifikasi Dimensi Masuk (Incoming QC)</h3></summary>
  <p><strong>Catatan:</strong> Memandu inspektor mencatat hasil ukur 2 bidang aksial dan 2 sudut tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penyimpangan terhadap batas spesifikasi dan ovalitas secara otomatis.</p>
  <h4>Poin bahasan</h4><p>Pencatatan numerik aktual memungkinkan analisis tren keausan pahat sebelum lot benar-benar gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ovalitas = |D_0 - D_90|; status LULUS bila D_min &lt;= semua bacaan &lt;= D_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur diameter di sisi depan dan belakang pada 0 dan 90 derajat. (2) Hitung nilai rata-rata dan ovalitas. (3) Catat ID alat ukur terkalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 20 poros 40 g6 yang masuk, 19 lulus dan 1 keluar batas sebesar 4 um (tingkat lolos 95%); catatan aktual membantu supplier membenahi offset pahat CNC. Latihan: jika dari 40 lubang masuk terdapat 36 lulus, hitung persentase penerimaan lot (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Peta kendali statistik X-bar R dibahas pada rumpun Pengendalian Mutu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 26 ke lantai QC. Sumber: ISO 286-1:2010 Klausul 3.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Kartu Inventaris Plug dan Ring Gauge</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan status kalibrasi dan keausan limit gauge di ruang alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak jumlah gauge aktif, jadwal kalibrasi tahunan, dan batas aus.</p>
  <h4>Poin bahasan</h4><p>Gauge aus yang tetap dipakai meloloskan komponen cacat ke jalur perakitan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan kalibrasi (%) = (gauge tepat waktu / total gauge aktif) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Beri kode unik tiap gauge sesuai ukuran dan kelas (mis. PG-40-H7-01). (2) Catat tanggal kalibrasi terakhir dan jatuh tempo. (3) Karantina gauge yang melewati batas aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 plug/ring gauge aktif, 47 terkalibrasi tepat waktu (94%) dan 3 dikarantina karena jatuh tempo minggu ini. Latihan: bila 36 dari 40 gauge lulus kalibrasi dan 4 aus ditolak, berapa persen gauge siap pakai? (kunci: 90%).</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi laboratorium ISO/IEC 17025 dibahas pada Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelusuran pengukuran jangka panjang. Sumber: ISO 286-1:2010 Klausul 3.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Formulir Permintaan Deviasi (MRB Request)</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan dokumentasi bila ada lot komponen sedikit di luar batas ISO 286.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan analisis C/I aktual sebelum insinyur menyetujui status use-as-is.</p>
  <h4>Poin bahasan</h4><p>Persetujuan deviasi tidak boleh lisan agar riwayat kualitas produk tetap terlacak.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih batas = |ukuran_aktual - batas_terdekat|.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lampirkan data ukur terverifikasi. (2) Hitung pengaruhnya terhadap komponen pasangan di stok. (3) Tanda tangani keputusan oleh desain dan QC.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan form MRB resmi menyelesaikan 10 kasus deviasi dalam rata-rata 4 jam dibanding 3 hari via email tak terstruktur (-83,3% waktu tunggu produksi). Latihan: jika produksi tertahan Rp 2 jt/jam dan form MRB mempercepat keputusan 12 jam, berapa nilai downtime yang dihindari? (kunci: Rp 24 jt).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan revisi gambar permanen (ECN).</p>
  <h4>Keterkaitan</h4><p>Mendukung operasional cepat tanpa mengorbankan mutu. Sumber: ISO 286-1:2010 Klausul 5.3.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Review Desain Toleransi 10 Poin</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa singkat untuk memastikan seluruh kaidah Buku 26 telah diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencakup pemilihan sistem basis, grade IT, notasi, kekasaran, suhu, dan ketersediaan alat ukur.</p>
  <h4>Poin bahasan</h4><p>Review 10 poin sebelum tanda tangan desain memangkas revisi gambar hingga 50%.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan (%) = (poin lulus / 10) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa konsistensi hole-basis. (2) Cek kesesuaian tabel rentang ukuran dan kekasaran Ra. (3) Pastikan resolusi alat ukur bengkel memenuhi aturan 1:10.</p>
  <h4>Contoh &amp; latihan</h4><p>Desain yang meraih skor 9/10 (90%) siap dirilis dengan catatan kecil; skor &lt; 8/10 (&lt; 80%) dikembalikan untuk perbaikan sebelum masuk bengkel. Latihan: bila baru 7 dari 10 poin terpenuhi, berapa poin tambahan yang wajib ditutup untuk mencapai ambang 90%? (kunci: 2 poin).</p>
  <h4>Batas Cakupan</h4><p>Checklist GD&T lanjutan dibahas di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Penutup operasional sebelum sintesis Buku 26. Sumber: ISO 286-1:2010 Klausul 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Jembatan ke Buku 27 (GD&T)</h2></summary>
<p><em>Catatan:</em> Menyatukan seluruh konsep ukuran linear serta menunjukkan batas alamiahnya sebelum masuk toleransi geometris.</p>
  <details>
  <summary><h3>A. Mengapa Ukuran Linear Saja Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa komponen berdiameter benar tetap dapat gagal dirakit bila bengkok atau tidak tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kasus poros lulus mikrometer 40 h6 tetapi gagal masuk lubang 40 H7 akibat kelengkungan sumbu.</p>
  <h4>Poin bahasan</h4><p>ISO 286 mengendalikan ukuran fitur individual, bukan bentuk, orientasi, atau posisi relatif antar-fitur.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan total rakitan = ukuran + deviasi geometris.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur diameter di 2 titik (lulus ISO 286). (2) Periksa apakah lubang/poros bengkok atau miring. (3) Jika tidak muat padahal diameter benar, masalah ada di toleransi geometris.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros 40 h6 panjang 100 mm yang melengkung 0,04 mm memiliki diameter efektif rakitan 40,04 mm (+40 um di atas batas maksimum), sehingga gagal masuk lubang 40 H7 (batas atas 40,025 mm) dengan defisit -15 um. Latihan: bila lubang memiliki C_max = 25 um dan poros bengkok 35 um, berapa defisit kelonggaran yang menyebabkan macet? (kunci: 10 um).</p>
  <h4>Batas Cakupan</h4><p>Seluruh simbol kebulatan, kelurusan, dan tegak lurus dibahas penuh di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Alasan teknis mengapa Buku 27 wajib dipelajari setelah Buku 26. Sumber: ISO 1101:2017 Klausul 1.</p>
  </details>
  <details>
  <summary><h3>B. Transisi dari Size Fit ke Posisi Lubang Baut (True Position)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara lubang pola baut dirakit menggunakan batas linear plus posisi geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan celah radial baut terhadap toleransi posisi diametral.</p>
  <h4>Poin bahasan</h4><p>Koordinat +/- kotak memotong sudut aman sebesar ~57% dibanding zona silinder True Position.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus fixed/floating fastener dasar: T_pos = H_min - F_max (untuk floating fastener).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan diameter lubang terkecil (H_min) dan baut terbesar (F_max). (2) Kurangkan untuk memperoleh anggaran toleransi posisi T_pos. (3) Teruskan ke bingkai Feature Control Frame (Buku 27).</p>
  <h4>Contoh &amp; latihan</h4><p>Baut M10 (F_max = 10,0 mm) di dalam lubang bebas 11,0 mm (H_min) memberi toleransi posisi diametral T_pos = 11,0 - 10,0 = 1,0 mm untuk perakitan floating fastener. Latihan: hitung T_pos jika baut M12 (F_max = 12,0 mm) memakai lubang bebas 13,2 mm (H_min) (kunci: 1,2 mm).</p>
  <h4>Batas Cakupan</h4><p>Modifier MMC/LMC dan bonus tolerance dibahas lengkap di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 dengan inti GD&T. Sumber: ASME Y14.5-2018; ISO 1101:2017.</p>
  </details>
  <details>
  <summary><h3>C. Peta Kaitan ke Elemen Mesin dan Pengujian CMM (Buku 28)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur kerja utuh dari perancangan kekuatan, penetapan fit, GD&T, hingga pengukuran 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada langkah terlewat antara departemen desain, produksi, dan inspeksi.</p>
  <h4>Poin bahasan</h4><p>Rantai teknik mesin: Elemen Mesin -> ISO 286 (Buku 26) -> GD&T (Buku 27) -> CMM 3D (Buku 28).</p>
  <h4>Definisi &amp; notasi</h4><p>Integrasi lintas 4 tahap siklus produk (% selesai = tahap tuntas / 4 x 100%).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung dimensi kekuatan (Elemen Mesin). (2) Tetapkan toleransi ukuran dan fit (Buku 26). (3) Tambahkan datum dan toleransi geometris (Buku 27) lalu verifikasi via CMM (Buku 28).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah rumah pompa baru memiliki 20 fitur kritis: seluruh 20 fitur (100%) melewati verifikasi Buku 26 (diameter), 16 fitur (80%) memerlukan kontrol posisi Buku 27, dan 10 fitur (50%) diukur otomatis di CMM Buku 28. Latihan: jika 12 dari 24 fitur gambar masuk inspeksi CMM, berapa persen cakupan CMM? (kunci: 50%).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman otomatis CMM (di luar cakupan Buku 26).</p>
  <h4>Keterkaitan</h4><p>Menempatkan Buku 26 secara utuh dalam seri teknik mesin. Sumber: ISO 10360-2:2009; ISO 286-1:2010.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Komprehensif Penutup Buku 26</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan kalkulasi deviasi, jenis fit, konversi basis, dan toleransi suhu dalam satu kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal terpadu tanpa membuka tabel lebih dari 1 kali.</p>
  <h4>Poin bahasan</h4><p>Simulasi pemeriksaan kesiapan pembaca sebelum melangkah ke proyek industri nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor penguasaan (%) = (jawaban benar / total butir soal) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca ukuran 50 H7/p6 dan 50 H8/f7 dari tabel cepat Bab 16C. (2) Hitung C/I ekstrem dan RF masing-masing. (3) Cek perubahan celah pada suhu kerja 40 derajat C untuk rumah aluminium.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 H7/p6 (IT7=25, IT6=16, p6=+42/+26 um): I_max = 42 um, I_min = 1 um, RF = 41 um. Pada 50 H8/f7 (IT8=39, IT7=25, f7=-25/-50 um): C_max = 89 um, C_min = 25 um, RF = 64 um. Latihan: hitung skor kelulusan bila pembaca menjawab benar 9 dari 10 butir (kunci: 90%, lulus).</p>
  <h4>Batas Cakupan</h4><p>Soal posisi dan datum GD&T dimulai pada Buku 27.</p>
  <h4>Keterkaitan</h4><p>Uji mandiri akhir seluruh isi Buku 26. Sumber: ISO 286-2:2010 Tabel 1-2.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Sebelum Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi 5 kompetensi inti Buku 26 sudah dikuasai dengan mantap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring kesiapan pembaca dalam membaca tabel ISO 286, menghitung C/I, memilih sistem basis, menulis notasi, dan menilai alat ukur.</p>
  <h4>Poin bahasan</h4><p>Pembaca yang menguasai 5 kompetensi ini akan mudah memahami konsep MMC/LMC dan virtual condition di Buku 27.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan = (kompetensi terpenuhi / 5) x 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji diri membaca baris rentang 30-50 mm dan 50-80 mm. (2) Uji diri menghitung C/I untuk H7/g6, H7/k6, dan H7/p6. (3) Pastikan aturan 1:10 dipahami untuk memilih mikrometer vs jangka sorong.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang pembaca yang menguasai 5 dari 5 kompetensi (100%) siap langsung memasuki Buku 27; bila baru 3/5 (60%), ulangi Bab 3, Bab 4, dan Bab 6 terlebih dahulu. Latihan: bila 4 dari 5 kompetensi sudah tuntas, berapa persen kesiapan saat ini? (kunci: 80%).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Buku 26.</p>
  <h4>Keterkaitan</h4><p>Transisi mulus ke Blueprint Buku 27. Sumber: ISO 286-1:2010; ISO 1101:2017.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>International Organization for Standardization. (2010).</strong> <em>ISO 286-1:2010: Geometrical product specifications (GPS) - ISO code system for tolerances on linear sizes - Part 1: Basis of tolerances, deviations and fits</em>. Geneva: ISO. <a href="https://www.scribd.com/document/445000532/BS-EN-ISO-286-1-2010-ISO-pdf">https://www.scribd.com/document/445000532/BS-EN-ISO-286-1-2010-ISO-pdf</a></li>
  <li><strong>International Organization for Standardization. (2010).</strong> <em>ISO 286-2:2010: Geometrical product specifications (GPS) - ISO code system for tolerances on linear sizes - Part 2: Tables of standard tolerance classes and limit deviations for holes and shafts</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/33743/2cd152ad5eb249d292637be10d157ff8/SIST-EN-ISO-286-2-2010.pdf">https://cdn.standards.iteh.ai/samples/33743/2cd152ad5eb249d292637be10d157ff8/SIST-EN-ISO-286-2-2010.pdf</a></li>
  <li><strong>International Organization for Standardization. (2017).</strong> <em>ISO 1101:2017: Geometrical product specifications (GPS) - Geometrical tolerancing - Tolerances of form, orientation, location and run-out</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/66777/accb9f85e8b64f108b5b205a0471539c/ISO-1101-2017.pdf">https://cdn.standards.iteh.ai/samples/66777/accb9f85e8b64f108b5b205a0471539c/ISO-1101-2017.pdf</a></li>
  <li><strong>American Society of Mechanical Engineers. (2018).</strong> <em>ASME Y14.5-2018: Dimensioning and Tolerancing</em> (ringkasan teknis Mitutoyo). <a href="https://www.mitutoyo.com/webfoo/wp-content/uploads/ASME_Y14.5-2018_Salsbury.pdf">https://www.mitutoyo.com/webfoo/wp-content/uploads/ASME_Y14.5-2018_Salsbury.pdf</a></li>
  <li><strong>International Organization for Standardization. (2009).</strong> <em>ISO 10360-2:2009: Geometrical product specifications (GPS) - Acceptance and reverification tests for coordinate measuring machines (CMM) - Part 2: CMMs used for measuring linear dimensions</em>. Geneva: ISO. <a href="https://cdn.standards.iteh.ai/samples/40954/baad7453cc18425894e6d3ae50aed66d/ISO-10360-2-2009.pdf">https://cdn.standards.iteh.ai/samples/40954/baad7453cc18425894e6d3ae50aed66d/ISO-10360-2-2009.pdf</a></li>
</ol>